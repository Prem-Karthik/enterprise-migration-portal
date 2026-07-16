# Enterprise Data Migration Portal

A full-stack **Enterprise Data Migration Portal** built using **Python, Flask, and SQLite** to automate CSV-based client data migration with enterprise software engineering practices including layered architecture, data validation, UPSERT synchronization, audit logging, backup & rollback, and migration history tracking.

---

## Overview

Organizations frequently migrate customer and operational data between legacy systems and modern applications. This project simulates a real-world enterprise migration workflow by importing client data from CSV files, validating business rules, storing clean data, isolating invalid records, and maintaining complete migration history for traceability.

---

## Features

- Secure administrator authentication
- CSV file upload and processing
- ETL (Extract, Transform, Load) workflow
- Data validation engine
- Invalid record quarantine
- SQLite database integration
- UPSERT-based duplicate prevention
- Migration job tracking
- Audit logging
- Error logging
- Database backup & rollback
- Migration history dashboard
- Layered software architecture

---

## Software Architecture

```
                    User
                      │
                      ▼
             Authentication
                      │
                      ▼
               Flask Routes
                      │
                      ▼
             Service Layer
                      │
      ┌───────────────┼───────────────┐
      ▼               ▼               ▼
 Repository      Validation      Utilities
      │               │               │
      ▼               ▼               ▼
 SQLite DB      Business Rules    Logs / Backup
```

---

## Project Structure

```
enterprise-data-migration-portal/

├── app/
│   ├── database/
│   ├── models/
│   ├── repositories/
│   ├── routes/
│   ├── services/
│   ├── validators/
│   ├── utils/
│   ├── templates/
│   └── static/
│
├── backup/
├── data/
├── logs/
├── reports/
├── tests/
│
├── requirements.txt
├── run.py
└── README.md
```

---

## Technology Stack

### Backend
- Python 3
- Flask

### Database
- SQLite

### Frontend
- HTML5
- CSS3
- Jinja2

### Concepts
- Layered Architecture
- Repository Pattern
- Service Layer
- ETL Pipeline
- Authentication
- Data Validation
- Audit Logging
- Error Handling
- Backup & Rollback
- UPSERT Synchronization

---

## ETL Workflow

```
CSV Upload
     │
     ▼
Read CSV
     │
     ▼
Validation Engine
     │
 ┌───┴────────────┐
 │                │
 ▼                ▼
Valid          Invalid
 │                │
 ▼                ▼
SQLite      Quarantine CSV
 │
 ▼
Migration History
 │
 ▼
Audit Logs
```

---

## Database Tables

### Users

| Column | Description |
|---------|-------------|
| id | Primary Key |
| username | Administrator username |
| password_hash | Hashed password |

---

### Clients

| Column | Description |
|---------|-------------|
| id | Primary Key |
| name | Client Name |
| email | Email Address |
| phone | Phone Number |

---

### Migration Jobs

| Column | Description |
|---------|-------------|
| id | Primary Key |
| filename | Uploaded CSV |
| started_at | Migration start |
| finished_at | Migration end |
| total_records | Total processed |
| successful_records | Imported |
| failed_records | Validation failed |
| status | Completed / Failed |

---

## Validation Rules

The application validates:

- Client Name
- Email Format
- Phone Number
- Duplicate Email Handling

Invalid records are automatically:

- Logged
- Quarantined
- Excluded from database insertion

---

## Enterprise Features

### Authentication

- Password hashing
- Session management
- Protected routes

### Fault Tolerance

- Automatic database backup
- Rollback on migration failure

### Audit Logging

Tracks:

- User login
- User logout
- CSV upload
- Migration started
- Migration completed
- Migration failure

### Error Logging

Stores validation and runtime errors separately.

### UPSERT

Repeated uploads update existing client information instead of creating duplicate records.

---

## Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/enterprise-data-migration-portal.git
```

Navigate to the project

```bash
cd enterprise-data-migration-portal
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python run.py
```

---

## Default Login

Username

```
admin
```

Password

```
admin123
```

---

## Sample Dataset

A sample CSV file is included inside:

```
data/sample_clients.csv
```

---

## Future Improvements

- Role-based access control
- REST API
- Docker deployment
- PostgreSQL support
- Dashboard analytics
- Email notifications
- Cloud deployment
- Unit & integration testing
- CI/CD with GitHub Actions
