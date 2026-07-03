from flask import Blueprint, render_template

from models import AuditLog
from routes.helpers import roles_required


audit_bp = Blueprint("audit", __name__, url_prefix="/audit-logs")


@audit_bp.route("/")
@roles_required("Admin")
def index():
    logs = AuditLog.query.order_by(AuditLog.created_at.desc()).limit(200).all()
    return render_template("audit/index.html", logs=logs)
