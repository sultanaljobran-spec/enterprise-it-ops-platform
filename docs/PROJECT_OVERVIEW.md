# Enterprise IT Operations & Application Support Platform

## Project Goal

Build a portfolio-ready enterprise IT operations platform that simulates how IT teams manage support tickets, application incidents, IT assets, SLA tracking, dashboards, audit logs, and management reports.

## Business Problem

Enterprise IT teams need structured workflows to receive employee support requests, assign issues to support agents, track business application incidents, manage IT assets, monitor SLA performance, and provide management reporting.

## Target Users

- Employee: creates support tickets and tracks their own requests.
- IT Support Agent: manages assigned tickets, updates ticket progress, comments on issues, and records resolutions.
- Manager: reviews dashboards and reports to monitor service health and SLA performance.
- Admin: manages operational records and reviews audit visibility across the platform.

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

Can access the full platform, including dashboards, tickets, applications, assets, reports, and audit logs.

### IT Support Agent

Can view and manage assigned tickets, update ticket status, add comments, add resolution notes, and view applications/assets.

### Employee

Can create tickets and view their own tickets.

### Manager

Can view dashboards, ticket queues, and management reports.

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

| Email | Password | Role |
| --- | --- | --- |
| admin@example.com | admin123 | Admin |
| agent@example.com | agent123 | IT Support Agent |
| employee@example.com | employee123 | Employee |
| manager@example.com | manager123 | Manager |

## Interview Explanation

This project demonstrates practical IT operations workflows through a database-backed Flask application. It shows how business users submit support requests, how support agents manage ticket assignment and resolution, how managers review service performance, and how administrators maintain audit visibility.

The platform connects ticket management with application support, asset visibility, SLA tracking, reporting, and audit logs. These features reflect common enterprise IT service management concepts while keeping the implementation clear enough to explain in a technical interview.

## How to Present This Project

This project simulates an enterprise IT operations platform used by IT teams to manage support tickets, application incidents, assets, SLA performance, reports, and audit logs. It demonstrates how information systems connect business users, support agents, managers, and administrators through structured workflows and database-backed reporting.
