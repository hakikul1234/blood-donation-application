import os
from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager

from config import config
from database.db import init_db
from routes.auth import auth_bp
from routes.donor import donor_bp
from routes.recipient import recipient_bp
from routes.hospital import hospital_bp
from routes.admin import admin_bp


def create_app(config_name=None):
    """Create and configure the Flask application."""

    if config_name is None:
        config_name = os.getenv("FLASK_ENV", "development")

    app = Flask(__name__)

    # Load configuration
    app.config.from_object(config[config_name])

    # Initialize database
    init_db(app)

    # Initialize JWT
    JWTManager(app)

    # Configure CORS
    CORS(
        app,
        resources={
            r"/api/*": {
                "origins": app.config.get("CORS_ORIGINS", "*")
            }
        }
    )

    # Register Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(donor_bp)
    app.register_blueprint(recipient_bp)
    app.register_blueprint(hospital_bp)
    app.register_blueprint(admin_bp)

    # Error Handlers
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            "success": False,
            "message": "Resource not found",
            "data": None
        }), 404

    @app.errorhandler(500)
    def server_error(error):
        return jsonify({
            "success": False,
            "message": "Internal server error",
            "data": None
        }), 500

    # Health Check
    @app.route("/api/health", methods=["GET"])
    def health_check():
        return jsonify({
            "success": True,
            "message": "Server is running",
            "data": None
        }), 200

    return app


# =====================================================
# WSGI application (Required for Gunicorn/Render)
# =====================================================
app = create_app()


# =====================================================
# Run locally
# =====================================================
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", 5000)),
        debug=os.getenv("FLASK_ENV", "development") == "development"
    )