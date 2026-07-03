from pathlib import Path

from flask import Flask, redirect, url_for

from config import Config
from models import db
from routes.assets import assets_bp
from routes.audit import audit_bp
from routes.auth import auth_bp
from routes.dashboard import dashboard_bp
from routes.applications import applications_bp
from routes.reports import reports_bp
from routes.tickets import tickets_bp
from seed import seed_database
from routes.helpers import current_user


def create_app():
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)
    Path(app.instance_path).mkdir(parents=True, exist_ok=True)

    db.init_app(app)

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(tickets_bp)
    app.register_blueprint(applications_bp)
    app.register_blueprint(assets_bp)
    app.register_blueprint(reports_bp)
    app.register_blueprint(audit_bp)

    @app.context_processor
    def inject_current_user():
        return {"current_user": current_user()}

    @app.route("/")
    def index():
        return redirect(url_for("dashboard.index"))

    @app.cli.command("init-db")
    def init_db_command():
        """Reset and seed the local SQLite database."""
        db.drop_all()
        db.create_all()
        seed_database()
        print("Database reset and seeded successfully.")

    with app.app_context():
        db.create_all()
        if not seed_database(skip_if_exists=True):
            app.logger.info("Database already contains seed data.")

    return app


if __name__ == "__main__":
    create_app().run(debug=True)
