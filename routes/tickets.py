from datetime import datetime

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from models import Application, Asset, Ticket, TicketComment, User, db
from routes.helpers import (
    CATEGORIES,
    PRIORITIES,
    TICKET_STATUSES,
    add_history,
    calculate_due_date,
    can_view_ticket,
    current_user,
    log_audit,
    login_required,
    roles_required,
)


tickets_bp = Blueprint("tickets", __name__, url_prefix="/tickets")


def ticket_base_query(user):
    query = Ticket.query
    if user.role == "Employee":
        query = query.filter(Ticket.created_by_id == user.id)
    elif user.role == "IT Support Agent":
        query = query.filter(
            (Ticket.assigned_to_id == user.id) | (Ticket.assigned_to_id.is_(None))
        )
    return query


@tickets_bp.route("/")
@login_required
def list_tickets():
    user = current_user()
    query = ticket_base_query(user)

    search = request.args.get("search", "").strip()
    status = request.args.get("status", "")
    priority = request.args.get("priority", "")
    category = request.args.get("category", "")
    assigned_to = request.args.get("assigned_to", "")

    if search:
        like = f"%{search}%"
        query = query.filter((Ticket.title.ilike(like)) | (Ticket.description.ilike(like)))
    if status:
        query = query.filter_by(status=status)
    if priority:
        query = query.filter_by(priority=priority)
    if category:
        query = query.filter_by(category=category)
    if assigned_to:
        query = query.filter_by(assigned_to_id=int(assigned_to))

    tickets = query.order_by(Ticket.created_at.desc()).all()
    agents = User.query.filter_by(role="IT Support Agent").order_by(User.name).all()
    return render_template(
        "tickets/list.html",
        tickets=tickets,
        agents=agents,
        statuses=TICKET_STATUSES,
        priorities=PRIORITIES,
        categories=CATEGORIES,
        filters=request.args,
    )


@tickets_bp.route("/overdue")
@login_required
def overdue():
    user = current_user()
    tickets = (
        ticket_base_query(user)
        .filter(Ticket.due_date < datetime.utcnow())
        .filter(~Ticket.status.in_(["Resolved", "Closed"]))
        .order_by(Ticket.due_date.asc())
        .all()
    )
    return render_template("tickets/overdue.html", tickets=tickets)


@tickets_bp.route("/create", methods=["GET", "POST"])
@login_required
def create_ticket():
    user = current_user()
    applications = Application.query.order_by(Application.name).all()
    assets = Asset.query.order_by(Asset.asset_tag).all()
    agents = User.query.filter_by(role="IT Support Agent").order_by(User.name).all()

    if request.method == "POST":
        priority = request.form["priority"]
        assigned_to_id = request.form.get("assigned_to_id") or None
        if user.role == "Employee":
            assigned_to_id = None
        ticket = Ticket(
            title=request.form["title"].strip(),
            description=request.form["description"].strip(),
            category=request.form["category"],
            priority=priority,
            status="Open",
            created_by=user,
            assigned_to_id=assigned_to_id,
            application_id=request.form.get("application_id") or None,
            asset_id=request.form.get("asset_id") or None,
            due_date=calculate_due_date(priority),
        )
        db.session.add(ticket)
        db.session.flush()
        log_audit("Ticket created", "Ticket", ticket.id, ticket.title)
        db.session.commit()
        flash("Ticket created successfully.", "success")
        return redirect(url_for("tickets.detail", ticket_id=ticket.id))

    return render_template(
        "tickets/form.html",
        ticket=None,
        applications=applications,
        assets=assets,
        agents=agents,
        priorities=PRIORITIES,
        categories=CATEGORIES,
    )


@tickets_bp.route("/<int:ticket_id>", methods=["GET", "POST"])
@login_required
def detail(ticket_id):
    ticket = db.session.get(Ticket, ticket_id) or abort(404)
    user = current_user()
    if not can_view_ticket(user, ticket):
        abort(403)

    if request.method == "POST":
        comment = request.form.get("comment", "").strip()
        if comment:
            db.session.add(TicketComment(ticket=ticket, author=user, comment=comment))
            log_audit("Ticket commented", "Ticket", ticket.id, ticket.title)
            db.session.commit()
            flash("Comment added.", "success")
        return redirect(url_for("tickets.detail", ticket_id=ticket.id))

    agents = User.query.filter_by(role="IT Support Agent").order_by(User.name).all()
    return render_template(
        "tickets/detail.html",
        ticket=ticket,
        agents=agents,
        statuses=TICKET_STATUSES,
        priorities=PRIORITIES,
    )


@tickets_bp.route("/<int:ticket_id>/update", methods=["POST"])
@roles_required("IT Support Agent")
def update_ticket(ticket_id):
    ticket = db.session.get(Ticket, ticket_id) or abort(404)
    user = current_user()
    if user.role == "IT Support Agent" and ticket.assigned_to_id not in [None, user.id]:
        abort(403)

    old_status = ticket.status
    old_priority = ticket.priority
    old_assigned = ticket.assigned_to.name if ticket.assigned_to else None

    ticket.status = request.form["status"]
    ticket.priority = request.form["priority"]
    ticket.assigned_to_id = request.form.get("assigned_to_id") or None
    ticket.resolution_notes = request.form.get("resolution_notes", "").strip() or None
    new_assigned_user = db.session.get(User, int(ticket.assigned_to_id)) if ticket.assigned_to_id else None
    new_assigned = new_assigned_user.name if new_assigned_user else None

    if ticket.priority != old_priority:
        ticket.due_date = calculate_due_date(ticket.priority)
        add_history(ticket, "priority", old_priority, ticket.priority)
        log_audit("Ticket priority changed", "Ticket", ticket.id, f"{old_priority} to {ticket.priority}")
    if ticket.status != old_status:
        add_history(ticket, "status", old_status, ticket.status)
        log_audit("Ticket status changed", "Ticket", ticket.id, f"{old_status} to {ticket.status}")
        if ticket.status in ["Resolved", "Closed"] and not ticket.resolved_at:
            ticket.resolved_at = datetime.utcnow()
            log_audit("Ticket resolved", "Ticket", ticket.id, ticket.title)
        elif ticket.status not in ["Resolved", "Closed"]:
            ticket.resolved_at = None
    if old_assigned != new_assigned:
        add_history(ticket, "assigned agent", old_assigned, new_assigned)
        log_audit("Ticket assigned", "Ticket", ticket.id, f"{old_assigned} to {new_assigned}")

    db.session.commit()
    flash("Ticket updated successfully.", "success")
    return redirect(url_for("tickets.detail", ticket_id=ticket.id))
