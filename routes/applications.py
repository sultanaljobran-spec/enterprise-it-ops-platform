from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from models import Application, Department, db
from routes.helpers import APP_STATUSES, CRITICALITIES, log_audit, login_required, roles_required


applications_bp = Blueprint("applications", __name__, url_prefix="/applications")


@applications_bp.route("/")
@roles_required("IT Support Agent")
def list_applications():
    applications = Application.query.order_by(Application.name).all()
    return render_template("applications/list.html", applications=applications)


@applications_bp.route("/create", methods=["GET", "POST"])
@roles_required("Admin")
def create_application():
    return save_application()


@applications_bp.route("/<int:application_id>/edit", methods=["GET", "POST"])
@roles_required("Admin")
def edit_application(application_id):
    application = db.session.get(Application, application_id) or abort(404)
    return save_application(application)


def save_application(application=None):
    departments = Department.query.order_by(Department.name).all()
    if request.method == "POST":
        is_new = application is None
        application = application or Application()
        application.name = request.form["name"].strip()
        application.department_id = request.form.get("department_id") or None
        application.business_owner = request.form.get("business_owner", "").strip()
        application.technical_owner = request.form.get("technical_owner", "").strip()
        application.criticality = request.form["criticality"]
        application.status = request.form["status"]
        application.support_notes = request.form.get("support_notes", "").strip()
        db.session.add(application)
        db.session.flush()
        log_audit(
            "Application created" if is_new else "Application updated",
            "Application",
            application.id,
            application.name,
        )
        db.session.commit()
        flash("Application saved successfully.", "success")
        return redirect(url_for("applications.detail", application_id=application.id))
    return render_template(
        "applications/form.html",
        application=application,
        departments=departments,
        criticalities=CRITICALITIES,
        statuses=APP_STATUSES,
    )


@applications_bp.route("/<int:application_id>")
@roles_required("IT Support Agent")
def detail(application_id):
    application = db.session.get(Application, application_id) or abort(404)
    return render_template("applications/detail.html", application=application)


@applications_bp.route("/<int:application_id>/delete", methods=["POST"])
@roles_required("Admin")
def delete_application(application_id):
    application = db.session.get(Application, application_id) or abort(404)
    if application.tickets:
        flash("Cannot delete an application with related tickets.", "warning")
        return redirect(url_for("applications.detail", application_id=application.id))
    log_audit("Application deleted", "Application", application.id, application.name)
    db.session.delete(application)
    db.session.commit()
    flash("Application deleted.", "info")
    return redirect(url_for("applications.list_applications"))
