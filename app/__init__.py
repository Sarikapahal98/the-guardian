from flask import Flask

from app.extensions import db
from config import Config
from app.routing import bp as routing_bp
from app.chatbot import bp as chatbot_bp
from app.layover import bp as layover_bp


def create_app(config_class=Config):
    """Build and configure one Flask app instance (application factory)."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Attach the unattached db tool to THIS app (the "insert the SIM" step)
    db.init_app(app)

    app.register_blueprint(routing_bp)
    app.register_blueprint(chatbot_bp)
    app.register_blueprint(layover_bp)
    return app
