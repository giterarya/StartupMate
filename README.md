# ShopStream — Real-Time E-Commerce Data Engineering Pipeline

> **Status:** Work in Progress (Building Stage) — This project is currently under active development.

ShopStream is an end-to-end real-time e-commerce analytics pipeline built with **Python, Apache Kafka, PySpark, MinIO, DuckDB, Apache Airflow, Streamlit, and Docker**. It simulates live customer activity, streams events continuously, processes and stores them in a local S3-compatible data lake, runs analytical SQL queries, and surfaces live business metrics on a dashboard.

## What We Are Building

The pipeline simulates and processes continuous e-commerce customer events (product views, add-to-cart actions, orders, payments, and cancellations) to power live analytics including:

- Total orders & total revenue
- Most popular products & customer activity
- Orders per minute & revenue trends
- Failed or cancelled transactions

## System Architecture

```text
Python Event Generator
        │
        ▼
  Apache Kafka (Streaming)
        │
        ▼
  Apache Spark / PySpark (Clean, Transform & Aggregate)
        │
        ▼
  MinIO Data Lake (Parquet Format)
        │
        ▼
     DuckDB (Analytical SQL Queries)
        │
        ▼
Streamlit Dashboard (Live Business Metrics)

  * Orchestrated & monitored by Apache Airflow (data quality checks, batch jobs, periodic aggregations)
  * Services containerized with Docker
```

### Tech Stack

| Technology | Responsibility |
| --- | --- |
| **Python** | Generates and produces simulated e-commerce events |
| **Apache Kafka** | Real-time message streaming and event distribution |
| **PySpark** | Stream cleaning, transformation, and aggregation |
| **Parquet** | Columnar storage format |
| **MinIO** | Local S3-compatible data lake |
| **DuckDB** | Fast analytical SQL queries over Parquet datasets |
| **Apache Airflow** | Workflow scheduling, monitoring, and data quality checks |
| **Streamlit** | Live analytics dashboard and visualization |
| **Docker** | Runs infrastructure services together |

## Current Progress

- **Kafka Setup (`docker-compose.yml`)**: Single-node Apache Kafka (`apache/kafka:latest`) running in KRaft mode on `localhost:9092` with 3 partitions.
- **Event Producer (`producer/event_generator.py`)**: Generates simulated e-commerce events (`view_product`, `add_to_cart`, `purchase`), writes raw events to `data/raw/events.jsonl`, and publishes them to the `shopstream-events` Kafka topic.

## Project Structure

```text
SHOPSTREAM/
├── analytics/          # Analytical queries & DuckDB integration (planned)
├── config/             # Configuration files
├── consumer/           # Kafka consumers (planned)
├── dashboard/          # Streamlit live dashboard (planned)
├── data/               # Raw & processed event data
├── processing/         # PySpark stream processing jobs (planned)
├── producer/           # Python Kafka event generator (implemented)
├── storage/            # MinIO / Parquet storage layer (planned)
├── tests/              # Pipeline & data quality tests (planned)
└── docker-compose.yml  # Local Docker services
```

## Quick Start (Current Stage)

1. Start Kafka:
   ```bash
   docker compose up -d
   ```
2. Run the event generator:
   ```bash
   python producer/event_generator.py
   ```
