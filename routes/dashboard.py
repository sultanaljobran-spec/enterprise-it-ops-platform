from collections import Counter, defaultdict

from flask import Blueprint, render_template
from sqlalchemy import func

from models import Asset, Ticket
from routes.helpers import current_user, format_hours, login_required


dashboard_bp = Blueprint("dashboard", __name__, url_prefix="/dashboard")


@dashboard_bp.route("/")
@login_required
def index():
    user = current_user()
    query = Ticket.query
    dashboard_scope = "Global system view"
    dashboard_subtitle = "Operational KPIs across tickets, applications, assets, and SLA performance."
    if user.role == "Employee":
        query = query.filter_by(created_by_id=user.id)
        dashboard_scope = "My ticket view"
        dashboard_subtitle = "Your open requests, SLA status, and recent support activity."
        chart_section_title = "My Ticket Activity"
        chart_section_subtitle = "Overview of your submitted requests and SLA status."
    elif user.role == "IT Support Agent":
        query = query.filter_by(assigned_to_id=user.id)
        dashboard_scope = "Assigned support queue"
        dashboard_subtitle = "Tickets assigned to you, overdue work, and current SLA pressure."
        chart_section_title = "My Support Workload"
        chart_section_subtitle = "Charts based on tickets assigned to you and current SLA pressure."
    elif user.role == "Manager":
        dashboard_scope = "Management view"
        dashboard_subtitle = "Global service health, SLA performance, and reporting indicators."
        chart_section_title = "Management Service Overview"
        chart_section_subtitle = "Service health, SLA performance, and reporting indicators."
    else:
        chart_section_title = "System Performance Overview"
        chart_section_subtitle = "Global operational charts across tickets, applications, assets, and SLA performance."

    tickets = query.all()
    resolved = [t for t in tickets if t.status in ["Resolved", "Closed"] and t.resolved_at]
    open_tickets = [t for t in tickets if t.status not in ["Resolved", "Closed"]]
    overdue_tickets = [t for t in open_tickets if t.is_sla_breached()]
    avg_hours = None
    if resolved:
        avg_hours = sum((t.resolved_at - t.created_at).total_seconds() / 3600 for t in resolved) / len(resolved)

    monthly = defaultdict(int)
    for ticket in tickets:
        monthly[ticket.created_at.strftime("%Y-%m")] += 1

    app_incidents = Counter()
    for ticket in tickets:
        if ticket.application:
            app_incidents[ticket.application.name] += 1

    if user.role == "Employee":
        charts = [
            {"id": "statusChart", "title": "My Tickets by Status", "data": dict(Counter(t.status for t in tickets)), "type": "bar"},
            {"id": "priorityChart", "title": "My Tickets by Priority", "data": dict(Counter(t.priority for t in tickets)), "type": "bar"},
        ]
    elif user.role == "IT Support Agent":
        charts = [
            {"id": "statusChart", "title": "Assigned Tickets by Status", "data": dict(Counter(t.status for t in tickets)), "type": "bar"},
            {"id": "priorityChart", "title": "Assigned Tickets by Priority", "data": dict(Counter(t.priority for t in tickets)), "type": "bar"},
            {"id": "categoryChart", "title": "Assigned Tickets by Category", "data": dict(Counter(t.category for t in tickets)), "type": "bar"},
            {"id": "monthlyChart", "title": "Monthly Assigned Ticket Trend", "data": dict(sorted(monthly.items())), "type": "line"},
        ]
    else:
        charts = [
            {"id": "statusChart", "title": "Tickets by Status", "data": dict(Counter(t.status for t in tickets)), "type": "bar"},
            {"id": "priorityChart", "title": "Tickets by Priority", "data": dict(Counter(t.priority for t in tickets)), "type": "bar"},
            {"id": "categoryChart", "title": "Tickets by Category", "data": dict(Counter(t.category for t in tickets)), "type": "bar"},
            {"id": "monthlyChart", "title": "Monthly Ticket Trend", "data": dict(sorted(monthly.items())), "type": "line"},
            {"id": "appsChart", "title": "Applications with Most Incidents", "data": dict(app_incidents.most_common(5)), "type": "bar"},
        ]

    if user.role == "Admin":
        assets_by_status = dict(
            Asset.query.with_entities(Asset.status, func.count(Asset.id)).group_by(Asset.status).all()
        )
        charts.append({"id": "assetsChart", "title": "Assets by Status", "data": assets_by_status, "type": "bar"})

    if user.role == "Employee":
        kpi_cards = [
            {"label": "My Tickets", "value": len(tickets), "note": "All requests", "icon": "MT"},
            {"label": "My Open Tickets", "value": len(open_tickets), "note": "Still active", "icon": "OP"},
            {"label": "Resolved", "value": len(resolved), "note": "Completed requests", "icon": "RS"},
            {"label": "SLA Breaches", "value": len(overdue_tickets), "note": "My overdue items", "icon": "SL"},
        ]
        quick_actions = [
            {"label": "Open My Tickets", "url": "tickets.list_tickets", "style": "outline-primary"},
            {"label": "Create New Ticket", "url": "tickets.create_ticket", "style": "primary"},
        ]
    elif user.role == "IT Support Agent":
        kpi_cards = [
            {"label": "Assigned Tickets", "value": len(tickets), "note": "Your workload", "icon": "AT"},
            {"label": "Open Assigned", "value": len(open_tickets), "note": "Needs action", "icon": "OA"},
            {"label": "Overdue Assigned", "value": len(overdue_tickets), "note": "Past SLA", "icon": "OD"},
            {"label": "Critical Assigned", "value": len([t for t in tickets if t.priority == "Critical"]), "note": "Highest urgency", "icon": "CR"},
            {"label": "Resolved", "value": len(resolved), "note": "Closed workload", "icon": "RS"},
            {"label": "Avg Resolution", "value": format_hours(avg_hours), "note": "Resolved tickets", "icon": "AR"},
        ]
        quick_actions = [
            {"label": "Open Assigned Tickets", "url": "tickets.list_tickets", "style": "outline-primary"},
            {"label": "View Overdue Tickets", "url": "tickets.overdue", "style": "outline-danger"},
        ]
    else:
        kpi_cards = [
            {"label": "Total Tickets", "value": len(tickets), "note": "All records", "icon": "TT"},
            {"label": "Open Tickets", "value": len(open_tickets), "note": "Active work", "icon": "OP"},
            {"label": "Resolved Tickets", "value": len(resolved), "note": "Completed work", "icon": "RS"},
            {"label": "Critical Tickets", "value": len([t for t in tickets if t.priority == "Critical"]), "note": "Highest urgency", "icon": "CR"},
            {"label": "SLA Breaches", "value": len([t for t in tickets if t.is_sla_breached()]), "note": "Late or overdue", "icon": "SL"},
            {"label": "Avg Resolution", "value": format_hours(avg_hours), "note": "Resolved tickets", "icon": "AR"},
        ]
        if user.role == "Manager":
            quick_actions = [
                {"label": "Open Reports", "url": "reports.index", "style": "primary"},
                {"label": "Review Ticket Queue", "url": "tickets.list_tickets", "style": "outline-primary"},
            ]
        else:
            quick_actions = [
                {"label": "Open Ticket Queue", "url": "tickets.list_tickets", "style": "outline-primary"},
                {"label": "Open Reports", "url": "reports.index", "style": "primary"},
                {"label": "Review Audit Logs", "url": "audit.index", "style": "outline-secondary"},
            ]

    recent_tickets = sorted(tickets, key=lambda ticket: ticket.created_at, reverse=True)[:5]
    return render_template(
        "dashboard.html",
        kpi_cards=kpi_cards,
        charts=charts,
        dashboard_scope=dashboard_scope,
        dashboard_subtitle=dashboard_subtitle,
        chart_section_title=chart_section_title,
        chart_section_subtitle=chart_section_subtitle,
        quick_actions=quick_actions,
        recent_tickets=recent_tickets,
        overdue_count=len(overdue_tickets),
    )
