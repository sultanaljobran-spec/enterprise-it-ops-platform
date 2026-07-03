from io import BytesIO

import pandas as pd
from flask import Blueprint, render_template, request, send_file

from models import Application, Asset, Ticket
from routes.helpers import format_hours, login_required, roles_required


reports_bp = Blueprint("reports", __name__, url_prefix="/reports")


def tickets_to_rows(tickets):
    rows = []
    for ticket in tickets:
        resolution_hours = None
        if ticket.resolved_at:
            resolution_hours = round((ticket.resolved_at - ticket.created_at).total_seconds() / 3600, 2)
        rows.append(
            {
                "Ticket ID": ticket.id,
                "Title": ticket.title,
                "Category": ticket.category,
                "Priority": ticket.priority,
                "Status": ticket.status,
                "Created By": ticket.created_by.name,
                "Assigned To": ticket.assigned_to.name if ticket.assigned_to else "Unassigned",
                "Application": ticket.application.name if ticket.application else "",
                "Asset": ticket.asset.asset_tag if ticket.asset else "",
                "Created At": ticket.created_at,
                "Due Date": ticket.due_date,
                "Resolved At": ticket.resolved_at,
                "SLA Status": ticket.sla_status(),
                "Resolution Hours": resolution_hours,
            }
        )
    return rows


def excel_response(rows, filename):
    output = BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        pd.DataFrame(rows).to_excel(writer, index=False, sheet_name="Report")
    output.seek(0)
    return send_file(
        output,
        as_attachment=True,
        download_name=filename,
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )


@reports_bp.route("/")
@roles_required("Manager")
def index():
    report_type = request.args.get("type", "ticket-summary")
    tickets = Ticket.query.order_by(Ticket.created_at.desc()).all()
    applications = Application.query.order_by(Application.name).all()
    assets = Asset.query.order_by(Asset.asset_tag).all()

    avg_hours = None
    resolved = [t for t in tickets if t.resolved_at]
    if resolved:
        avg_hours = sum((t.resolved_at - t.created_at).total_seconds() / 3600 for t in resolved) / len(resolved)

    return render_template(
        "reports/index.html",
        report_type=report_type,
        tickets=tickets,
        applications=applications,
        assets=assets,
        avg_resolution=format_hours(avg_hours),
    )


@reports_bp.route("/export/<report_type>")
@roles_required("Manager")
def export(report_type):
    tickets = Ticket.query.order_by(Ticket.created_at.desc()).all()
    if report_type == "ticket-summary":
        rows = tickets_to_rows(tickets)
    elif report_type == "sla-performance":
        rows = [
            {
                "Ticket ID": t.id,
                "Title": t.title,
                "Priority": t.priority,
                "Status": t.status,
                "Due Date": t.due_date,
                "Resolved At": t.resolved_at,
                "SLA Status": t.sla_status(),
            }
            for t in tickets
        ]
    elif report_type == "application-incidents":
        rows = [
            {
                "Application": app.name,
                "Department": app.department.name if app.department else "",
                "Criticality": app.criticality,
                "Status": app.status,
                "Related Tickets": len(app.tickets),
                "Open Tickets": len([t for t in app.tickets if t.status not in ["Resolved", "Closed"]]),
            }
            for app in Application.query.order_by(Application.name).all()
        ]
    elif report_type == "asset-inventory":
        rows = [
            {
                "Asset Tag": asset.asset_tag,
                "Name": asset.name,
                "Type": asset.asset_type,
                "Assigned User": asset.assigned_user.name if asset.assigned_user else "",
                "Department": asset.department.name if asset.department else "",
                "Status": asset.status,
                "Criticality": asset.criticality,
                "Warranty Expiry": asset.warranty_expiry,
            }
            for asset in Asset.query.order_by(Asset.asset_tag).all()
        ]
    else:
        rows = []
    return excel_response(rows, f"{report_type}.xlsx")
