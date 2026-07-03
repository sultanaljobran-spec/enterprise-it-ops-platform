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

## Technical Walkthrough

This project demonstrates a database-backed IT operations workflow built with Flask and SQLAlchemy. Business users can submit support requests, IT support agents can manage ticket assignment and resolution, managers can review service performance, and administrators can monitor audit activity across the platform.

The system connects ticket management with application support, IT asset visibility, SLA tracking, browser-based reports, Excel exports, and audit logs. This structure reflects common enterprise IT service management workflows while keeping the implementation clear, modular, and suitable for technical review.

## Business and Technical Value

The platform shows how an Information Systems solution can connect business users, IT support teams, managers, and administrators through structured workflows. It demonstrates practical use of role-based access, relational database design, SLA logic, operational dashboards, and management reporting.

From a business perspective, the system improves visibility over support requests, application incidents, asset-related issues, SLA performance, and audit history. From a technical perspective, it demonstrates Flask routing, SQLAlchemy relationships, database-backed workflows, Bootstrap UI design, Chart.js dashboards, and Excel report exports.
