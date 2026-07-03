# Enterprise IT Operations & Application Support Platform

A standalone Flask portfolio project that simulates an enterprise IT operations desk. It covers support tickets, application incidents, asset management, SLA tracking, dashboards, reports, Excel exports, and audit logs.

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

## Demo Users

| Email | Password | Role |
| --- | --- | --- |
| admin@example.com | admin123 | Admin |
| agent@example.com | agent123 | IT Support Agent |
| employee@example.com | employee123 | Employee |
| manager@example.com | manager123 | Manager |

## How to Run Locally

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
flask --app app init-db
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

![Ticket Queue](docs/screenshots/03-admin-ticket-queue.png)

![Reports](docs/screenshots/07-admin-reports-ticket-summary.png)

### Capturing Screenshots

The Flask app must be running before executing the screenshot script.

```bash
pip install -r requirements.txt
python -m playwright install chromium
python scripts/capture_screenshots.py
```

## Interview Explanation

This project demonstrates how an IT operations platform connects ticket management with applications, assets, SLA policies, reporting, and audit trails. The code is intentionally simple: Flask blueprints organize the modules, SQLAlchemy models define relationships, helper functions handle authentication and SLA logic, and templates keep the UI easy to follow.

## Future Improvements

- User management screens
- Pagination for large tables
- Email notifications for overdue tickets
- More advanced report filters
- Attachment uploads for tickets
