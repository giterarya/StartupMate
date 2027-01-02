import re
import uuid
from fastapi.responses import FileResponse
from pathlib import Path
from sqlalchemy.exc import IntegrityError
from fastapi import (
    FastAPI, Depends, HTTPException, status,
    UploadFile, File
)
from sqlalchemy.orm import Session
from api.dependencies import require_company_admin
from api.database import engine, Base
from api import models
from api.schemas import (
    UserCreate, UserLogin, UserResponse, TokenResponse,
    CompanyCreate, CompanyResponse
)
from api.dependencies import get_db, get_current_user
from api.security import (
    hash_password,
    verify_password,
    create_access_token
)

app = FastAPI(
    title="StartupMate API",
    description="AI-powered startup intelligence platform",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {
        "message": "Welcome to StartupMate!",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "StartupMate"
    }


@app.post(
    "/auth/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def register(user: UserCreate, db: Session = Depends(get_db)):

    existing_user = db.query(models.User).filter(
        models.User.email == user.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    new_user = models.User(
        email=user.email,
        hashed_password=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


@app.post("/auth/login", response_model=TokenResponse)
def login(user: UserLogin, db: Session = Depends(get_db)):

    existing_user = db.query(models.User).filter(
        models.User.email == user.email
    ).first()

    if not existing_user or not verify_password(
        user.password,
        existing_user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Incorrect email or password"
        )

    if not existing_user.is_active:
        raise HTTPException(
            status_code=403,
            detail="Account is inactive"
        )

    access_token = create_access_token(
        {"sub": str(existing_user.id)}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

@app.get("/auth/me", response_model=UserResponse)
def get_my_profile(
    current_user: models.User = Depends(get_current_user)
):
    return current_user


@app.post("/companies", response_model=CompanyResponse, status_code=201)
def create_company(
    company: CompanyCreate,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    slug = re.sub(r"[^a-z0-9]+", "-", company.name.lower()).strip("-")

    existing = db.query(models.Company).filter(
        models.Company.slug == slug
    ).first()

    if existing:
        slug = f"{slug}-{current_user.id}"

    new_company = models.Company(
        name=company.name,
        slug=slug
    )

    db.add(new_company)
    db.flush()

    membership = models.Membership(
        user_id=current_user.id,
        company_id=new_company.id,
        role="owner"
    )

    db.add(membership)

    try:
        db.commit()
        db.refresh(new_company)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Could not create workspace. Please try again."
        )

    return new_company


@app.get("/companies", response_model=list[CompanyResponse])
def get_my_companies(
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    memberships = db.query(models.Membership).filter(
        models.Membership.user_id == current_user.id
    ).all()

    companies = []

    for membership in memberships:
        company = db.query(models.Company).filter(
            models.Company.id == membership.company_id
        ).first()

        if company:
            companies.append(company)

    return companies

@app.get("/companies/{company_id}/admin")
def get_company_admin_details(
    company_id: int,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    membership = require_company_admin(
        company_id, current_user, db
    )

    company = db.query(models.Company).filter(
        models.Company.id == company_id
    ).first()

    return {
        "company_id": company.id,
        "company_name": company.name,
        "your_role": membership.role,
        "message": "Admin access granted"
    }

@app.post("/companies/{company_id}/documents/upload")
async def upload_document(
    company_id: int,
    file: UploadFile = File(...),
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    allowed_extensions = {".pdf", ".txt", ".csv", ".md"}
    max_size = 10 * 1024 * 1024  # 10 MB

    # Check company membership
    membership = db.query(models.Membership).filter(
        models.Membership.company_id == company_id,
        models.Membership.user_id == current_user.id
    ).first()

    if not membership:
        raise HTTPException(
            status_code=403,
            detail="You are not a member of this company"
        )

    # Validate file extension
    original_filename = Path(file.filename or "").name
    extension = Path(original_filename).suffix.lower()

    if extension not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail="Unsupported file type"
        )

    # Generate a unique server-side filename
    stored_filename = f"{uuid.uuid4().hex}{extension}"

    upload_dir = Path(__file__).resolve().parent.parent / "storage" / "uploads"
    upload_dir.mkdir(parents=True, exist_ok=True)

    file_path = upload_dir / stored_filename
    file_size = 0

    try:
        with file_path.open("wb") as buffer:
            while chunk := await file.read(1024 * 1024):
                file_size += len(chunk)

                if file_size > max_size:
                    raise HTTPException(
                        status_code=413,
                        detail="File exceeds the 10 MB limit"
                    )

                buffer.write(chunk)

        if file_size == 0:
            raise HTTPException(
                status_code=400,
                detail="Empty files are not allowed"
            )

        document = models.Document(
            company_id=company_id,
            uploaded_by=current_user.id,
            filename=original_filename,
            stored_filename=stored_filename,
            content_type=file.content_type or "application/octet-stream",
            file_size=file_size
        )

        db.add(document)
        db.commit()
        db.refresh(document)

        return {
            "message": "Document uploaded successfully",
            "document_id": document.id,
            "filename": document.filename,
            "company_id": document.company_id,
            "file_size": document.file_size
        }

    except Exception:
        if file_path.exists():
            file_path.unlink()
        db.rollback()
        raise

    finally:
        await file.close()

@app.get("/companies/{company_id}/documents")
def list_documents(
    company_id: int,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Verify company membership
    membership = db.query(models.Membership).filter(
        models.Membership.company_id == company_id,
        models.Membership.user_id == current_user.id
    ).first()

    if not membership:
        raise HTTPException(
            status_code=403,
            detail="You are not a member of this company"
        )

    documents = db.query(models.Document).filter(
        models.Document.company_id == company_id
    ).order_by(models.Document.created_at.desc()).all()

    return documents

@app.get("/companies/{company_id}/documents/{document_id}/download")
def download_document(
    company_id: int,
    document_id: int,
    current_user: models.User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Verify company membership
    membership = db.query(models.Membership).filter(
        models.Membership.company_id == company_id,
        models.Membership.user_id == current_user.id
    ).first()

    if not membership:
        raise HTTPException(
            status_code=403,
            detail="You are not a member of this company"
        )

    # Find document
    document = db.query(models.Document).filter(
        models.Document.id == document_id,
        models.Document.company_id == company_id
    ).first()

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    # Locate stored file
    upload_dir = Path(__file__).resolve().parent.parent / "storage" / "uploads"
    file_path = upload_dir / document.stored_filename

    if not file_path.is_file():
        raise HTTPException(
            status_code=404,
            detail="Stored file not found"
        )

    return FileResponse(
        path=file_path,
        filename=document.filename,
        media_type=document.content_type
    )
