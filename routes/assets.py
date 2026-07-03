from datetime import datetime

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from models import Asset, Department, User, db
from routes.helpers import ASSET_STATUSES, CRITICALITIES, log_audit, login_required, roles_required


assets_bp = Blueprint("assets", __name__, url_prefix="/assets")


@assets_bp.route("/")
@roles_required("IT Support Agent")
def list_assets():
    assets = Asset.query.order_by(Asset.asset_tag).all()
    return render_template("assets/list.html", assets=assets)


@assets_bp.route("/create", methods=["GET", "POST"])
@roles_required("Admin")
def create_asset():
    return save_asset()


@assets_bp.route("/<int:asset_id>/edit", methods=["GET", "POST"])
@roles_required("Admin")
def edit_asset(asset_id):
    asset = db.session.get(Asset, asset_id) or abort(404)
    return save_asset(asset)


def save_asset(asset=None):
    departments = Department.query.order_by(Department.name).all()
    users = User.query.order_by(User.name).all()
    if request.method == "POST":
        is_new = asset is None
        asset = asset or Asset()
        asset.asset_tag = request.form["asset_tag"].strip()
        asset.name = request.form["name"].strip()
        asset.asset_type = request.form["asset_type"].strip()
        asset.serial_number = request.form.get("serial_number", "").strip()
        asset.assigned_user_id = request.form.get("assigned_user_id") or None
        asset.department_id = request.form.get("department_id") or None
        asset.status = request.form["status"]
        asset.criticality = request.form["criticality"]
        warranty = request.form.get("warranty_expiry")
        asset.warranty_expiry = datetime.strptime(warranty, "%Y-%m-%d").date() if warranty else None
        db.session.add(asset)
        db.session.flush()
        log_audit("Asset created" if is_new else "Asset updated", "Asset", asset.id, asset.asset_tag)
        db.session.commit()
        flash("Asset saved successfully.", "success")
        return redirect(url_for("assets.detail", asset_id=asset.id))
    return render_template(
        "assets/form.html",
        asset=asset,
        departments=departments,
        users=users,
        statuses=ASSET_STATUSES,
        criticalities=CRITICALITIES,
    )


@assets_bp.route("/<int:asset_id>")
@roles_required("IT Support Agent")
def detail(asset_id):
    asset = db.session.get(Asset, asset_id) or abort(404)
    return render_template("assets/detail.html", asset=asset)


@assets_bp.route("/<int:asset_id>/delete", methods=["POST"])
@roles_required("Admin")
def delete_asset(asset_id):
    asset = db.session.get(Asset, asset_id) or abort(404)
    if asset.tickets:
        flash("Cannot delete an asset with related tickets.", "warning")
        return redirect(url_for("assets.detail", asset_id=asset.id))
    log_audit("Asset deleted", "Asset", asset.id, asset.asset_tag)
    db.session.delete(asset)
    db.session.commit()
    flash("Asset deleted.", "info")
    return redirect(url_for("assets.list_assets"))
