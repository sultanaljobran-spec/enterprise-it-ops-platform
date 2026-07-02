# Enterprise IT Operations & Application Support Platform

## Project Goal
Build a portfolio-ready enterprise IT operations platform that simulates how IT teams manage support tickets, application incidents, IT assets, SLA tracking, dashboards, audit logs, and management reports.

## Target Users
- Employee: creates and tracks support tickets.
- IT Support Agent: manages assigned tickets and updates status.
- Manager: views dashboards and reports.
- Admin: manages users, applications, assets, tickets, SLA policies, and system data.

## Core Modules
1. Authentication and user roles
2. Ticket and incident management
3. Application support registry
4. IT asset management
5. SLA tracking
6. Dashboard and KPI reporting
7. Management reports
8. Excel export
9. Audit logs and ticket history

## Tech Stack
- Python
- Flask
- SQLite
- SQLAlchemy
- HTML
- CSS
- Bootstrap
- JavaScript
- Chart.js
- Pandas
- openpyxl
- Werkzeug password hashing

## User Roles
### Admin
Can access all pages and manage users, departments, applications, assets, tickets, SLA policies, reports, and audit logs.

### IT Support Agent
Can view and manage assigned tickets, update ticket status, add comments, add resolution notes, and view applications/assets.

### Employee
Can create tickets and view their own tickets.

### Manager
Can view dashboards and reports.

## Ticket Statuses
- Open
- In Progress
- Waiting for User
- Resolved
- Closed

## Ticket Priorities
- Low
- Medium
- High
- Critical

## Ticket Categories
- Hardware
- Software
- Network
- Access Request
- Business Application
- Security Concern

## SLA Rules
- Critical: 4 hours
- High: 8 hours
- Medium: 24 hours
- Low: 48 hours

## Main Entities
- Users
- Departments
- Tickets
- Ticket Comments
- Ticket History
- Applications
- Assets
- SLA Policies
- Audit Logs

## Dashboard KPIs
- Total Tickets
- Open Tickets
- Resolved Tickets
- Critical Tickets
- SLA Breaches
- Average Resolution Time
- Tickets by Status
- Tickets by Priority
- Tickets by Category
- Monthly Ticket Trend
- Applications with Most Incidents
- Assets by Status

## Reports
- Ticket Summary Report
- SLA Performance Report
- Application Incident Report
- Asset Inventory Report

## Demo Users
- admin@example.com / admin123 / Admin
- agent@example.com / agent123 / IT Support Agent
- employee@example.com / employee123 / Employee
- manager@example.com / manager123 / Manager

## Development Guidelines
- Keep the code clean, simple, and beginner-friendly.
- Use a clear Flask folder structure.
- Use SQLAlchemy relationships correctly.
- Use SQLite for local development.
- Use Bootstrap for a professional UI.
- Do not add React, Docker, AWS, OAuth, or advanced AI features.
- Do not depend on the old helpdesk repository.
- This must be a new standalone portfolio project.
- The project must be easy to explain in a job interview.
