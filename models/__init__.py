from datetime import datetime

from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()


class Department(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)

    users = db.relationship("User", back_populates="department")
    applications = db.relationship("Application", back_populates="department")
    assets = db.relationship("Asset", back_populates="department")

    def __repr__(self):
        return f"<Department {self.name}>"


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), nullable=False, unique=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(50), nullable=False)
    department_id = db.Column(db.Integer, db.ForeignKey("department.id"))
    is_active = db.Column(db.Boolean, default=True)

    department = db.relationship("Department", back_populates="users")
    created_tickets = db.relationship(
        "Ticket", foreign_keys="Ticket.created_by_id", back_populates="created_by"
    )
    assigned_tickets = db.relationship(
        "Ticket", foreign_keys="Ticket.assigned_to_id", back_populates="assigned_to"
    )
    comments = db.relationship("TicketComment", back_populates="author")

    def __repr__(self):
        return f"<User {self.email}>"


class SLAPolicy(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    priority = db.Column(db.String(20), nullable=False, unique=True)
    resolution_hours = db.Column(db.Integer, nullable=False)


class Application(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    department_id = db.Column(db.Integer, db.ForeignKey("department.id"))
    business_owner = db.Column(db.String(120))
    technical_owner = db.Column(db.String(120))
    criticality = db.Column(db.String(20), nullable=False, default="Medium")
    status = db.Column(db.String(30), nullable=False, default="Active")
    support_notes = db.Column(db.Text)

    department = db.relationship("Department", back_populates="applications")
    tickets = db.relationship("Ticket", back_populates="application")


class Asset(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    asset_tag = db.Column(db.String(60), nullable=False, unique=True)
    name = db.Column(db.String(120), nullable=False)
    asset_type = db.Column(db.String(60), nullable=False)
    serial_number = db.Column(db.String(120))
    assigned_user_id = db.Column(db.Integer, db.ForeignKey("user.id"))
    department_id = db.Column(db.Integer, db.ForeignKey("department.id"))
    status = db.Column(db.String(30), nullable=False, default="In Use")
    criticality = db.Column(db.String(20), nullable=False, default="Medium")
    warranty_expiry = db.Column(db.Date)

    assigned_user = db.relationship("User")
    department = db.relationship("Department", back_populates="assets")
    tickets = db.relationship("Ticket", back_populates="asset")


class Ticket(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(180), nullable=False)
    description = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(50), nullable=False)
    priority = db.Column(db.String(20), nullable=False)
    status = db.Column(db.String(30), nullable=False, default="Open")
    created_by_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    assigned_to_id = db.Column(db.Integer, db.ForeignKey("user.id"))
    application_id = db.Column(db.Integer, db.ForeignKey("application.id"))
    asset_id = db.Column(db.Integer, db.ForeignKey("asset.id"))
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(
        db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )
    due_date = db.Column(db.DateTime)
    resolved_at = db.Column(db.DateTime)
    resolution_notes = db.Column(db.Text)

    created_by = db.relationship(
        "User", foreign_keys=[created_by_id], back_populates="created_tickets"
    )
    assigned_to = db.relationship(
        "User", foreign_keys=[assigned_to_id], back_populates="assigned_tickets"
    )
    comments = db.relationship(
        "TicketComment", back_populates="ticket", cascade="all, delete-orphan"
    )
    history = db.relationship(
        "TicketHistory",
        back_populates="ticket",
        cascade="all, delete-orphan",
        order_by="TicketHistory.changed_at.desc()",
    )
    application = db.relationship("Application", back_populates="tickets")
    asset = db.relationship("Asset", back_populates="tickets")

    def is_sla_breached(self):
        if not self.due_date:
            return False
        comparison_time = self.resolved_at or datetime.utcnow()
        return comparison_time > self.due_date

    def sla_status(self):
        if self.is_sla_breached():
            return "Breached"
        if self.status in ["Resolved", "Closed"]:
            return "Met"
        return "On Track"


class TicketComment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    ticket_id = db.Column(db.Integer, db.ForeignKey("ticket.id"), nullable=False)
    author_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    comment = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    ticket = db.relationship("Ticket", back_populates="comments")
    author = db.relationship("User", back_populates="comments")


class TicketHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    ticket_id = db.Column(db.Integer, db.ForeignKey("ticket.id"), nullable=False)
    changed_by_id = db.Column(db.Integer, db.ForeignKey("user.id"))
    field_name = db.Column(db.String(50), nullable=False)
    old_value = db.Column(db.String(120))
    new_value = db.Column(db.String(120))
    changed_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    ticket = db.relationship("Ticket", back_populates="history")
    changed_by = db.relationship("User")


class AuditLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"))
    action = db.Column(db.String(120), nullable=False)
    entity_type = db.Column(db.String(60), nullable=False)
    entity_id = db.Column(db.Integer)
    details = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    user = db.relationship("User")
