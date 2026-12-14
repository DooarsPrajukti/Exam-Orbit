# Personal Exam Tracker

**Version:** 1.0.0 (Django Production-Ready Build)  
**Purpose:** Private, single-user web application for tracking competitive and government examinations, application deadlines, exam dates, shifts, answer keys, scores, and results, paired with a separate browser-encrypted **Credentials Vault**.  
**Technology:** Python + Django 5.2 + SQLite (or PostgreSQL) + HTML5 + CSS3 + Vanilla JavaScript + Web Crypto API (AES-256-GCM & PBKDF2-HMAC-SHA-256).

---

## 1. Key Features

- **Owner-Only Authentication:** Django session authentication with CSRF protection, private `@login_required` routes, object-level ownership checks, and public registration completely disabled.
- **Dashboard:** Live database-calculated KPIs (Total Examinations, Applied Examinations, Not Applied, Upcoming Examinations, Upcoming Deadlines, Tentative Examinations, Completed Examinations, Results Awaited, Results Declared), plus Upcoming 7-Day Events, Upcoming 30-Day Events, Important Deadlines, and Recent Entries.
- **Exam Tracker:** Full CRUD using immutable UUID primary keys, search (exam name, department, registration number, year), multi-criteria filters, sorting, private PDF upload validation (`%PDF-` signature + 5 MB cap), and CSV export with formula-injection neutralization.
- **Separate Encrypted Credentials Vault:** Independent Master Password, browser-side AES-256-GCM encryption + PBKDF2-HMAC-SHA-256 (310,000 iterations, random 16-byte salt and 12-byte IV per record), client-side search after unlock, Show/Hide password, Copy Login ID/Password, manual Lock, configurable inactivity auto-lock, and ciphertext-only SQLite storage.
- **Excel Import & Backup:** Idempotent management commands (`import_excel`, `import_baseline_exams`) excluding login/credential rows, plus CSV export and encrypted Vault JSON backup/restore.

## 2. Quick Start (Local Development)

1. Copy `.env.example` to `.env` and set `DJANGO_DEBUG=True` and a strong `DJANGO_SECRET_KEY`.
2. Install dependencies: `pip install -r requirements.txt`
3. Run migrations: `python manage.py migrate`
4. Create the single owner account: `python manage.py init_owner --superuser`
5. Import the 17 baseline exam records (optional): `python manage.py import_baseline_exams` (or `python manage.py import_excel "..\Form Fillup Excel.xlsx"`)
6. Run the server: `python manage.py runserver`

## 3. Documentation Index

- [Project Overview](docs/PROJECT_OVERVIEW.md)
- [Software Requirements](docs/SOFTWARE_REQUIREMENTS.md)
- [System Architecture](docs/SYSTEM_ARCHITECTURE.md)
- [Database Schema](docs/DATABASE_SCHEMA.md)
- [Algorithms](docs/ALGORITHMS.md)
- [Flowcharts](docs/FLOWCHARTS.md)
- [Security Documentation](docs/SECURITY_DOCUMENTATION.md)
- [User Manual](docs/USER_MANUAL.md)
- [Installation Guide](docs/INSTALLATION_GUIDE.md)
- [Deployment Guide](docs/DEPLOYMENT_GUIDE.md)
- [Test Report](docs/TEST_REPORT.md)
- [Changelog](docs/CHANGELOG.md)

> **Security Notice:** This is a personal tracking application, not an independently audited or certified enterprise password manager. Losing your Vault Master Password makes encrypted credentials permanently unrecoverable.
