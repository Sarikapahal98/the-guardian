from flask import Flask

from app.extensions import db
from config import Config


def create_app(config_class=Config):
    """Build and configure one Flask app instance (application factory)."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Attach the unattached db tool to THIS app (the "insert the SIM" step)
    db.init_app(app)

    return app
