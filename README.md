# ShopStream — Real-Time E-Commerce Data Engineering & Analytics

**A real-time data engineering pipeline for streaming, storing, processing and analysing e-commerce customer activity.**

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Kafka](https://img.shields.io/badge/Apache%20Kafka-Streaming-black)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Database-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![Docker](https://img.shields.io/badge/Docker-Containerization-blue)

## Overview

ShopStream is an end-to-end e-commerce data engineering and analytics platform designed to simulate customer activity, stream events in real time, store transactional data and generate meaningful business insights.

The platform processes customer events such as product views, add-to-cart actions and purchases, allowing businesses to monitor sales performance, customer behaviour and product popularity.

## System Architecture

```text
       Python Event Generator
                |
                v
         Apache Kafka
          (Streaming)
                |
                v
       Python Kafka Consumer
                |
                v
           Validation
                |
                v
           PostgreSQL
          (Data Storage)
                |
                v
       SQL Analytics Engine
                |
                v
       Streamlit Dashboard
                |
                v
        Business Insights
```

## Technology Stack

| Technology | Responsibility |
|---|---|
| Python | Event generation and processing |
| Apache Kafka | Real-time event streaming |
| PostgreSQL | Persistent event storage |
| SQL | Business analytics and aggregations |
| Pandas | Analytical data preparation |
| Streamlit | Interactive analytics dashboard |
| Docker | Infrastructure management |
| Git & GitHub | Version control |

## Key Features

### 1. Event Generation
- Simulates e-commerce customer activity.
- Generates product views, cart additions and purchases.
- Creates structured JSON events.
- Publishes events to Kafka.
- Stores raw generated events in JSONL format.

### 2. Real-Time Data Streaming
- Uses Apache Kafka as the event streaming platform.
- Implements a Kafka producer and consumer.
- Uses manual offset commits.
- Supports duplicate-event protection.

### 3. Data Validation
- Checks required event fields.
- Validates event types and timestamps.
- Checks quantity and monetary values.
- Verifies purchase calculations.
- Rejects invalid events before database insertion.

### 4. PostgreSQL Storage
- Stores structured e-commerce events.
- Uses parameterized SQL queries.
- Handles duplicate event IDs.
- Implements transaction rollback and connection cleanup.

### 5. SQL Analytics Engine

Generates business insights including:

- Total events and purchases.
- Total revenue.
- Average order value.
- Revenue by product.
- Revenue by city.
- Product popularity.
- Top spending customers.
- Repeat customers.
- Daily revenue trends.

### 6. Streamlit Dashboard

Displays:
- Business overview and KPI metrics.
- Revenue by product and city.
- Customer analytics.
- Product performance.
- Customer activity.
- Daily revenue trends.

## Project Structure

```text
SHOPSTREAM/
│
├── analytics/
│   ├── __init__.py
│   ├── analytics_engine.py
│   └── sql_queries.py
│
├── consumer/
│   └── event_consumer.py
│
├── producer/
│   └── event_generator.py
│
├── processing/
│   └── validator.py
│
├── storage/
│   └── database.py
│
├── dashboard/
│   └── app.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── config/
├── tests/
│
├── .env.example
├── .gitignore
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.12
- Docker Desktop
- Git
- Windows, Linux or macOS

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd SHOPSTREAM
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```cmd
.venv\Scripts\activate.bat
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a template.

Configure the PostgreSQL credentials and connection settings.

Never commit your actual `.env` file or database passwords.

### 5. Start infrastructure

```bash
docker compose up -d
```

Check running containers:

```bash
docker ps
```

### 6. Start the Kafka consumer

In one terminal:

```bash
python -m consumer.event_consumer
```

### 7. Start the event producer

In another terminal:

```bash
python -m producer.event_generator
```

### 8. Launch the dashboard

In another terminal:

```bash
python -m streamlit run dashboard/app.py
```

Open the local URL displayed by Streamlit in your browser.

**Note:** PostgreSQL must have the `events` table created with the columns expected by the storage module before events can be inserted.

## Environment Configuration

The application uses environment variables for PostgreSQL configuration.

Example `.env.example`:

```env
POSTGRES_USER=shopstream_user
POSTGRES_PASSWORD=your_password_here
POSTGRES_DB=shopstream_db
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
```

## Future Improvements

Potential extensions include:

- Automated data quality testing.
- Dead-letter queue for invalid events.
- Improved retry mechanisms.
- Automated pipeline monitoring.
- Advanced dashboard filtering.
- Historical data analysis and reporting.
- Automated testing with Pytest.

## Project Objective

ShopStream demonstrates practical data engineering concepts through an end-to-end streaming and analytics workflow.

It showcases event-driven architecture, message streaming, database integration, data validation, SQL analytics and business intelligence.

---

**ShopStream — Turning E-Commerce Events into Business Insights.**