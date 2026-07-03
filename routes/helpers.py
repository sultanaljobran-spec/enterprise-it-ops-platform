from datetime import datetime, timedelta
from functools import wraps

from flask import flash, redirect, session, url_for

from models import AuditLog, SLAPolicy, TicketHistory, User, db


TICKET_STATUSES = ["Open", "In Progress", "Waiting for User", "Resolved", "Closed"]
PRIORITIES = ["Low", "Medium", "High", "Critical"]
CATEGORIES = [
    "Hardware",
    "Software",
    "Network",
    "Access Request",
    "Business Application",
    "Security Concern",
]
APP_STATUSES = ["Active", "Maintenance", "Retired"]
ASSET_STATUSES = ["In Use", "In Stock", "Under Repair", "Retired"]
CRITICALITIES = ["Low", "Medium", "High", "Critical"]


def current_user():
    user_id = session.get("user_id")
    if not user_id:
        return None
    return db.session.get(User, user_id)


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not current_user():
            flash("Please log in to continue.", "warning")
            return redirect(url_for("auth.login"))
        return view(*args, **kwargs)

    return wrapped


def roles_required(*roles):
    def decorator(view):
        @wraps(view)
        def wrapped(*args, **kwargs):
            user = current_user()
            if not user:
                flash("Please log in to continue.", "warning")
                return redirect(url_for("auth.login"))
            if user.role != "Admin" and user.role not in roles:
                flash("You do not have permission to access that page.", "danger")
                return redirect(url_for("dashboard.index"))
            return view(*args, **kwargs)

        return wrapped

    return decorator


def calculate_due_date(priority):
    policy = SLAPolicy.query.filter_by(priority=priority).first()
    hours = policy.resolution_hours if policy else 24
    return datetime.utcnow() + timedelta(hours=hours)


def log_audit(action, entity_type, entity_id=None, details=None, user_id=None):
    user = current_user()
    db.session.add(
        AuditLog(
            user_id=user_id or (user.id if user else None),
            action=action,
            entity_type=entity_type,
            entity_id=entity_id,
            details=details,
        )
    )


def add_history(ticket, field_name, old_value, new_value):
    if str(old_value or "") == str(new_value or ""):
        return
    user = current_user()
    db.session.add(
        TicketHistory(
            ticket=ticket,
            changed_by_id=user.id if user else None,
            field_name=field_name,
            old_value=str(old_value or "Unassigned"),
            new_value=str(new_value or "Unassigned"),
        )
    )


def can_view_ticket(user, ticket):
    if user.role in ["Admin", "Manager"]:
        return True
    if user.role == "IT Support Agent":
        return ticket.assigned_to_id == user.id or ticket.assigned_to_id is None
    return ticket.created_by_id == user.id


def format_hours(hours):
    if hours is None:
        return "N/A"
    if hours < 1:
        return f"{round(hours * 60)} min"
    return f"{hours:.1f} hrs"
