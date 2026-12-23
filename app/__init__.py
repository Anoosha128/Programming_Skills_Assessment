
import os

from flask import Flask
from app.models import db



def create_app():

    app = Flask(__name__)

    app.config["SECRET_KEY"] = os.environ.get(
        "SECRET_KEY",
        "change-this-secret-key"
    )

    # Create instance folder if it does not exist
    os.makedirs(app.instance_path, exist_ok=True)

    # SQLite database configuration
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///assessment.db"

    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Connect database with Flask
    db.init_app(app)

    # Register routes
    from app.routes import main
    app.register_blueprint(main)

    # Create new tables without deleting existing data
    with app.app_context():
        db.create_all()

    return app

