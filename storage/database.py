
import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

# PostgreSQL configuration
DB_CONFIG = {
    "host": os.getenv("POSTGRES_HOST"),
    "database": os.getenv("POSTGRES_DB"),
    "user": os.getenv("POSTGRES_USER"),
    "password": os.getenv("POSTGRES_PASSWORD"),
    "port": int(os.getenv("POSTGRES_PORT", 5432)),
    "connect_timeout": 5
}


def get_connection():
    """Establish a PostgreSQL connection."""

    try:
        connection = psycopg2.connect(**DB_CONFIG)
        return connection

    except psycopg2.Error as error:
        print(f"Database connection failed: {error}")
        raise


def insert_event(event):
    """Insert a validated event into PostgreSQL."""

    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        query = """
            INSERT INTO events (
                event_id,
                event_type,
                event_time,
                user_id,
                product_id,
                quantity,
                unit_price,
                total_amount,
                city
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (event_id) DO NOTHING;
        """

        values = (
            event["event_id"],
            event["event_type"],
            event["event_time"],
            event["user_id"],
            event["product_id"],
            event["quantity"],
            event["unit_price"],
            event["total_amount"],
            event["city"]
        )

        cursor.execute(query, values)
        connection.commit()

        if cursor.rowcount == 1:
            print("Event successfully stored in PostgreSQL!")
        else:
            print("Duplicate event skipped.")

    except Exception as error:

        if connection is not None:
            connection.rollback()

        print(f"Event insertion failed: {error}")
        raise

    finally:

        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()
