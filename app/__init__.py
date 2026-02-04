"""
Flask Application Factory
"""
from flask import Flask
from app.config import Config


def create_app(config_class=Config):
    """
    Application factory pattern for creating Flask app instances
    """
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Register blueprints
    from app.routes import main
    app.register_blueprint(main)
    
    return app
