from datetime import datetime, timedelta

from werkzeug.security import generate_password_hash

from models import (
    Application,
    Asset,
    AuditLog,
    Department,
    SLAPolicy,
    Ticket,
    TicketComment,
    TicketHistory,
    User,
    db,
)


def seed_database(skip_if_exists=False):
    if skip_if_exists and User.query.first():
        return False

    departments = {
        name: Department(name=name)
        for name in ["IT", "Finance", "Human Resources", "Operations", "Sales"]
    }
    db.session.add_all(departments.values())
    db.session.flush()

    users = {
        "admin": User(
            name="Amina Admin",
            email="admin@example.com",
            password_hash=generate_password_hash("admin123"),
            role="Admin",
            department=departments["IT"],
        ),
        "agent": User(
            name="Omar Support",
            email="agent@example.com",
            password_hash=generate_password_hash("agent123"),
            role="IT Support Agent",
            department=departments["IT"],
        ),
        "employee": User(
            name="Sara Employee",
            email="employee@example.com",
            password_hash=generate_password_hash("employee123"),
            role="Employee",
            department=departments["Finance"],
        ),
        "manager": User(
            name="Noura Manager",
            email="manager@example.com",
            password_hash=generate_password_hash("manager123"),
            role="Manager",
            department=departments["Operations"],
        ),
    }
    db.session.add_all(users.values())

    db.session.add_all(
        [
            SLAPolicy(priority="Critical", resolution_hours=4),
            SLAPolicy(priority="High", resolution_hours=8),
            SLAPolicy(priority="Medium", resolution_hours=24),
            SLAPolicy(priority="Low", resolution_hours=48),
        ]
    )
    db.session.flush()

    applications = [
        Application(
            name="ERP Finance",
            department=departments["Finance"],
            business_owner="Finance Director",
            technical_owner="IT Applications Team",
            criticality="Critical",
            status="Active",
            support_notes="Month-end close system. Prioritize payroll and invoice issues.",
        ),
        Application(
            name="HR Self Service",
            department=departments["Human Resources"],
            business_owner="HR Manager",
            technical_owner="IT Applications Team",
            criticality="High",
            status="Active",
            support_notes="Used for leave, payslips, and profile updates.",
        ),
        Application(
            name="Sales CRM",
            department=departments["Sales"],
            business_owner="Sales Operations",
            technical_owner="CRM Administrator",
            criticality="Medium",
            status="Active",
            support_notes="Integrates with email and reporting tools.",
        ),
    ]
    db.session.add_all(applications)

    today = datetime.now().date()
    assets = [
        Asset(
            asset_tag="LAP-1001",
            name="Dell Latitude 7440",
            asset_type="Laptop",
            serial_number="DL7440-1001",
            assigned_user=users["employee"],
            department=departments["Finance"],
            status="In Use",
            criticality="Medium",
            warranty_expiry=today + timedelta(days=420),
        ),
        Asset(
            asset_tag="SRV-2001",
            name="Application Server VM",
            asset_type="Server",
            serial_number="VM-APP-2001",
            department=departments["IT"],
            status="In Use",
            criticality="Critical",
            warranty_expiry=today + timedelta(days=730),
        ),
        Asset(
            asset_tag="PRN-3001",
            name="Finance Floor Printer",
            asset_type="Printer",
            serial_number="HP-PRN-3001",
            department=departments["Finance"],
            status="Under Repair",
            criticality="Low",
            warranty_expiry=today + timedelta(days=90),
        ),
    ]
    db.session.add_all(assets)
    db.session.flush()

    now = datetime.now()
    tickets = [
        Ticket(
            title="ERP invoice approval error",
            description="Approvers receive a validation error when opening pending invoices.",
            category="Business Application",
            priority="Critical",
            status="In Progress",
            created_by=users["employee"],
            assigned_to=users["agent"],
            application=applications[0],
            created_at=now - timedelta(hours=2),
            due_date=now + timedelta(hours=2),
        ),
        Ticket(
            title="Laptop battery draining quickly",
            description="Battery drops below 20 percent after one hour of use.",
            category="Hardware",
            priority="Medium",
            status="Open",
            created_by=users["employee"],
            assigned_to=users["agent"],
            asset=assets[0],
            created_at=now - timedelta(hours=5),
            due_date=now + timedelta(hours=19),
        ),
        Ticket(
            title="CRM dashboard export failed",
            description="Sales manager cannot export weekly dashboard to Excel.",
            category="Software",
            priority="High",
            status="Resolved",
            created_by=users["manager"],
            assigned_to=users["agent"],
            application=applications[2],
            created_at=now - timedelta(days=3),
            due_date=now - timedelta(days=2, hours=16),
            resolved_at=now - timedelta(days=2, hours=18),
            resolution_notes="Reconnected the reporting service account and verified export.",
        ),
        Ticket(
            title="Printer unavailable on finance floor",
            description="Shared printer is offline for all finance users.",
            category="Hardware",
            priority="Low",
            status="Open",
            created_by=users["employee"],
            assigned_to=users["agent"],
            asset=assets[2],
            created_at=now - timedelta(days=4),
            due_date=now - timedelta(days=2),
        ),
        Ticket(
            title="New employee access request",
            description="New finance analyst needs ERP Finance and HR Self Service access.",
            category="Access Request",
            priority="Medium",
            status="Waiting for User",
            created_by=users["manager"],
            assigned_to=users["agent"],
            application=applications[0],
            created_at=now - timedelta(hours=18),
            due_date=now + timedelta(hours=6),
        ),
        Ticket(
            title="VPN connection drops intermittently",
            description="Remote users report VPN disconnects during afternoon peak hours.",
            category="Network",
            priority="High",
            status="In Progress",
            created_by=users["manager"],
            assigned_to=users["agent"],
            asset=assets[1],
            created_at=now - timedelta(hours=10),
            due_date=now - timedelta(hours=2),
        ),
        Ticket(
            title="Suspicious email reported",
            description="Employee received a phishing email pretending to be from payroll.",
            category="Security Concern",
            priority="Critical",
            status="Closed",
            created_by=users["employee"],
            assigned_to=users["agent"],
            created_at=now - timedelta(days=1, hours=3),
            due_date=now - timedelta(hours=23),
            resolved_at=now - timedelta(hours=22),
            resolution_notes="Blocked sender, removed email from mailbox, and shared awareness note.",
        ),
        Ticket(
            title="HR Self Service password reset loop",
            description="Password reset link sends users back to the login page.",
            category="Business Application",
            priority="High",
            status="Resolved",
            created_by=users["employee"],
            assigned_to=users["agent"],
            application=applications[1],
            created_at=now - timedelta(days=2, hours=4),
            due_date=now - timedelta(days=1, hours=20),
            resolved_at=now - timedelta(days=1, hours=22),
            resolution_notes="Cleared stale SSO session configuration and verified reset flow.",
        ),
        Ticket(
            title="Server disk usage warning",
            description="Monitoring alert shows application server disk usage above threshold.",
            category="Software",
            priority="Critical",
            status="Open",
            created_by=users["manager"],
            assigned_to=users["agent"],
            asset=assets[1],
            created_at=now - timedelta(hours=6),
            due_date=now - timedelta(hours=2),
        ),
        Ticket(
            title="Sales CRM mobile sync delayed",
            description="Sales team reports customer updates are delayed on mobile devices.",
            category="Business Application",
            priority="Low",
            status="Open",
            created_by=users["manager"],
            application=applications[2],
            created_at=now - timedelta(hours=12),
            due_date=now + timedelta(hours=36),
        ),
    ]
    db.session.add_all(tickets)
    db.session.flush()

    db.session.add_all(
        [
            TicketComment(
                ticket=tickets[0],
                author=users["agent"],
                comment="Checking recent ERP workflow deployment and approval rules.",
            ),
            TicketComment(
                ticket=tickets[1],
                author=users["employee"],
                comment="Issue is worse during video meetings.",
            ),
            TicketComment(
                ticket=tickets[4],
                author=users["agent"],
                comment="Waiting for manager confirmation on exact access groups.",
            ),
            TicketComment(
                ticket=tickets[5],
                author=users["agent"],
                comment="Reviewing firewall session logs and ISP circuit events.",
            ),
            TicketComment(
                ticket=tickets[8],
                author=users["agent"],
                comment="Disk cleanup plan prepared. Need approval before removing archived logs.",
            ),
            TicketHistory(
                ticket=tickets[0],
                changed_by=users["agent"],
                field_name="status",
                old_value="Open",
                new_value="In Progress",
            ),
            TicketHistory(
                ticket=tickets[2],
                changed_by=users["agent"],
                field_name="status",
                old_value="In Progress",
                new_value="Resolved",
            ),
            TicketHistory(
                ticket=tickets[4],
                changed_by=users["agent"],
                field_name="status",
                old_value="Open",
                new_value="Waiting for User",
            ),
            TicketHistory(
                ticket=tickets[5],
                changed_by=users["agent"],
                field_name="priority",
                old_value="Medium",
                new_value="High",
            ),
            TicketHistory(
                ticket=tickets[6],
                changed_by=users["agent"],
                field_name="status",
                old_value="Resolved",
                new_value="Closed",
            ),
            TicketHistory(
                ticket=tickets[7],
                changed_by=users["agent"],
                field_name="status",
                old_value="In Progress",
                new_value="Resolved",
            ),
            AuditLog(
                user=users["admin"],
                action="Database seeded",
                entity_type="System",
                details="Created demo departments, users, applications, assets, tickets, comments, history, and SLA policies.",
            ),
            AuditLog(
                user=users["agent"],
                action="Ticket resolved",
                entity_type="Ticket",
                entity_id=tickets[6].id,
                details="Suspicious email reported",
            ),
            AuditLog(
                user=users["agent"],
                action="Ticket priority changed",
                entity_type="Ticket",
                entity_id=tickets[5].id,
                details="VPN connection drops intermittently",
            ),
        ]
    )

    db.session.commit()
    return True
