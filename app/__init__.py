from flask import Flask

from app.database.database_manager import DatabaseManager

from app.routes.auth_routes import auth_bp
from app.routes.dashboard_routes import dashboard_bp
from app.routes.migration_routes import migration_bp


def create_app():

    app = Flask(__name__)

    app.config["SECRET_KEY"] = "enterprise-secret-key"

    # Initialize database
    database = DatabaseManager()
    database.initialize_database()

    # Register routes
    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(migration_bp)

    return app