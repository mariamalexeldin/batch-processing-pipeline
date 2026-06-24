Batch Processing Pipeline using Docker and PostgreSQL
Project Overview

This project implements a containerised batch processing pipeline for analysing taxi trip data using Docker, Python, Pandas, and PostgreSQL.

The pipeline follows an Extract–Transform–Load (ETL) workflow and consists of four independent services orchestrated using Docker Compose.

Pipeline Architecture
Raw Dataset
(train.csv)
      │
      ▼
┌──────────────────┐
│ Ingestion Service│
│   ingest.py      │
└──────────────────┘
      │
      ▼
┌──────────────────┐
│Processing Service│
│ preprocess.py    │
│ aggregate.py     │
└──────────────────┘
      │
      ▼
┌──────────────────┐
│   PostgreSQL     │
│ monthly_summary  │
└──────────────────┘
      │
      ▼
┌──────────────────┐
│ Delivery Service │
│    export.py     │
└──────────────────┘
      │
      ▼
monthly_summary.csv
Technologies Used
Technology	Purpose
Python 3.11	Data processing
Pandas	Data cleaning and aggregation
PostgreSQL 16	Relational database
SQLAlchemy	Database connectivity
Docker	Containerisation
Docker Compose	Service orchestration
Project Structure
batch-processing-pipeline/

│
├── data/
│   ├── raw/
│   │   └── train.csv
│   │
│   ├── processed/
│   │   └── cleaned_trips.csv
│   │
│   └── aggregated/
│       ├── summary.csv
│       └── monthly_summary.csv
│
├── ingestion_service/
│   ├── ingest.py
│   └── Dockerfile
│
├── processing_service/
│   ├── preprocess.py
│   ├── aggregate.py
│   └── Dockerfile
│
├── delivery_service/
│   ├── export.py
│   └── Dockerfile
│
├── postgres/
│   └── init.sql
│
├── requirements.txt
├── docker-compose.yml
└── README.md
Prerequisites

Install the following software before running the project.

Docker Desktop

Verify installation

docker --version
Docker Compose

Verify installation

docker compose version
Git (Optional)
git --version
Dataset Preparation

Create the following directory structure.

data/raw

Copy the taxi dataset into this folder.

data/raw/train.csv
Running the Project
Step 1 – Navigate to the project folder
cd D:\batch-processing-pipeline
Step 2 – Build all Docker images
docker compose build
Step 3 – Start the pipeline
docker compose up --build

Docker Compose automatically performs the following sequence.

PostgreSQL starts
Ingestion Service executes
Processing Service executes
Delivery Service executes
Results are exported
Monitoring Execution
Check running containers
docker compose ps

Expected output

postgres_db
ingestion_service
processing_service
delivery_service
Check completed containers
docker compose ps -a

Expected output

ingestion_service     Exited (0)

processing_service    Exited (0)

delivery_service      Exited (0)

postgres_db           Up (healthy)
Viewing Logs
Ingestion Service
docker compose logs ingestion_service

Expected output

Starting ingestion process...

Dataset loaded successfully

Number of rows : 1458644

Column validation successful
Processing Service
docker compose logs processing_service

Expected output

Starting preprocessing...

cleaned_trips.csv generated

Connected to PostgreSQL

Reading cleaned dataset

Creating monthly summary

Saved to PostgreSQL

summary.csv generated

Aggregation completed
Delivery Service
docker compose logs delivery_service

Expected output

Connected to PostgreSQL

monthly_summary found

Exporting aggregated results...

Export finished
Verifying Generated Files
Processed dataset
dir data\processed

Expected output

cleaned_trips.csv
Aggregated files
dir data\aggregated

Expected output

summary.csv

monthly_summary.csv
Display exported CSV
type data\aggregated\monthly_summary.csv

Expected output

month,trip_count

2016-01,229707

2016-02,238300

2016-03,256189

2016-04,251645

2016-05,248487

2016-06,234316
Verifying PostgreSQL Database

Open PostgreSQL shell.

docker exec -it postgres_db psql -U postgres -d trips_db

Display records.

SELECT * FROM monthly_summary;

Expected output

 month   | trip_count

2016-01  | 229707

2016-02  | 238300

2016-03  | 256189

2016-04  | 251645

2016-05  | 248487

2016-06  | 234316

Count records.

SELECT COUNT(*) FROM monthly_summary;

Expected output

 count
-------
 6

Exit PostgreSQL.

\q
Stopping the Pipeline
docker compose down
Outputs Produced
File	Description
cleaned_trips.csv	Cleaned trip dataset
summary.csv	Aggregated monthly statistics
monthly_summary.csv	Final exported report
monthly_summary table	PostgreSQL aggregated table
Conclusion

The project successfully demonstrates a batch ETL workflow using Docker containers and PostgreSQL. Raw taxi trip data is ingested, cleaned, aggregated, stored in a relational database, and exported into CSV format through a fully automated and reproducible pipeline.