# Enterprise IT Operations & Application Support Platform

A standalone Flask portfolio project that simulates an enterprise IT operations desk. It covers support tickets, application incidents, asset management, SLA tracking, dashboards, reports, Excel exports, and audit logs.

## Project Status

Portfolio-ready MVP. The application is designed for local demonstration, GitHub review, technical demonstration and project walkthrough. It includes seeded demo data, role-based workflows, screenshots, and documentation, while keeping the codebase beginner-friendly and easy to explain.

## Business Problem

IT teams need a simple way to track employee issues, assign support work, monitor business applications and assets, and report on SLA performance for management.

## Solution Summary

This project provides a complete local MVP with role-based access, seeded demo data, operational workflows, management dashboards, and downloadable Excel reports.

## Key Features

- Session-based login with Admin, IT Support Agent, Employee, and Manager roles
- Ticket creation, search, filtering, assignment, comments, resolution notes, history, and audit logging
- SLA due-date calculation and breach detection
- Application registry with related incident tickets
- IT asset inventory with related support tickets
- Dashboard KPI cards and Chart.js charts
- Browser reports and Excel exports using Pandas/openpyxl
- Admin audit log page
- Database reset and seed command

## User Roles

- Admin: access everything and manage applications/assets.
- IT Support Agent: manage assigned or unassigned tickets and view applications/assets.
- Employee: create tickets and view their own tickets.
- Manager: view dashboard and reports.

## Tech Stack

Python, Flask, SQLite, SQLAlchemy, Bootstrap, Chart.js, Pandas, openpyxl, Werkzeug password hashing.

## Database Entities

User, Department, Ticket, TicketComment, TicketHistory, Application, Asset, SLAPolicy, and AuditLog.

## Dashboard KPIs

Total Tickets, Open Tickets, Resolved Tickets, Critical Tickets, SLA Breaches, and Average Resolution Time.

## Reports

- Ticket Summary Report
- SLA Performance Report
- Application Incident Report
- Asset Inventory Report

Each report includes an Excel export button.

## Project Documentation

- [Project Overview](docs/PROJECT_OVERVIEW.md)
- [Screenshots Documentation](docs/SCREENSHOTS.md)

## Demo Users

| Email | Password | Role |
| --- | --- | --- |
| admin@example.com | admin123 | Admin |
| agent@example.com | agent123 | IT Support Agent |
| employee@example.com | employee123 | Employee |
| manager@example.com | manager123 | Manager |

## Security Note

The demo credentials are included for portfolio review only. This project is not production-ready without additional hardening such as stronger secret management, CSRF protection, input validation, HTTPS, production database configuration, password policy enforcement, audit retention controls, and deployment security review.

## How to Run Locally

### Windows PowerShell

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m flask --app app init-db
python app.py
```

Optional PowerShell execution policy fix if virtual environment activation is blocked:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m flask --app app init-db
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

## Reset the Database

```bash
flask --app app init-db
```

The SQLite database is stored in `instance/enterprise_ops.db`.

## Screenshots

For a detailed walkthrough of all user roles and platform modules, see:

[View Screenshots Documentation](docs/SCREENSHOTS.md)

### Preview

![Admin Dashboard](docs/screenshots/02-admin-dashboard.png)

Admin Dashboard: global operational KPIs, role-based charts, SLA visibility, and quick access to management workflows.

![Ticket Queue](docs/screenshots/03-admin-ticket-queue.png)

Ticket Queue: searchable support tickets with status, priority, assignment, due dates, and SLA indicators.

![Reports](docs/screenshots/07-admin-reports-ticket-summary.png)

Reports: management-ready ticket summary data with browser viewing and Excel export support.

### Capturing Screenshots

The Flask app must be running before executing the screenshot script.

```bash
pip install -r requirements.txt
python -m playwright install chromium
python scripts/capture_screenshots.py
```

## Technical Overview

This project demonstrates how an IT operations platform connects ticket management with applications, assets, SLA policies, reporting, and audit trails. The code is intentionally simple: Flask blueprints organize the modules, SQLAlchemy models define relationships, helper functions handle authentication and SLA logic, and templates keep the UI easy to follow.

## Future Improvements

- User management screens
- Pagination for large tables
- Email notifications for overdue tickets
- More advanced report filters
- Attachment uploads for tickets
