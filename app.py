"""
Flappy Bird - Flask Application Entry Point

Production-grade Flask application
PostgreSQL + SQLAlchemy + Flask-Migrate
"""

import os
import logging

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from dotenv import load_dotenv

# Load environment variables from .env (development only)
load_dotenv()

# ------------------------------------------------------------------
# Extensions
# ------------------------------------------------------------------

db = SQLAlchemy()
migrate = Migrate()


# ------------------------------------------------------------------
# Application Factory
# ------------------------------------------------------------------

def create_app(config_name=None):
    """
    Application Factory Pattern

    Allows:
    - Multiple app instances
    - Easier testing
    - Cleaner architecture
    """

    app = Flask(__name__)

    # --------------------------------------------------------------
    # Load Configuration
    # --------------------------------------------------------------

    config_name = config_name or os.getenv(
        "FLASK_ENV",
        "production"
    )

    if config_name == "development":
        app.config.from_object("config.DevelopmentConfig")

    elif config_name == "testing":
        app.config.from_object("config.TestingConfig")

    else:
        app.config.from_object("config.ProductionConfig")

    # --------------------------------------------------------------
    # Logging
    # --------------------------------------------------------------

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s : %(message)s"
    )

    app.logger.setLevel(logging.INFO)

    # --------------------------------------------------------------
    # Initialize Extensions
    # --------------------------------------------------------------

    db.init_app(app)
    migrate.init_app(app, db)

    # --------------------------------------------------------------
    # Register Blueprints
    # --------------------------------------------------------------

    from routes import main_bp, api_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(api_bp, url_prefix="/api")

    # --------------------------------------------------------------
    # Health Endpoint
    # --------------------------------------------------------------

    @app.route("/ping")
    def ping():
        return {"status": "ok"}, 200

    # --------------------------------------------------------------
    # Flask Shell
    # --------------------------------------------------------------

    @app.shell_context_processor
    def make_shell_context():

        from models import User
        from models import Score
        from models import GameSession

        return {
            "db": db,
            "User": User,
            "Score": Score,
            "GameSession": GameSession,
        }

    app.logger.info(
        f"Flappy Bird started in '{config_name}' mode"
    )

    return app


# ------------------------------------------------------------------
# Create Application
# ------------------------------------------------------------------

app = create_app()


# ------------------------------------------------------------------
# Local Development Entry Point
# ------------------------------------------------------------------

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", 5000)),
        debug=os.getenv(
            "FLASK_DEBUG",
            "false"
        ).lower() == "true",
    )