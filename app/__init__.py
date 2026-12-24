import os

from flask import Flask
from app.models import db


def create_app():

    app = Flask(__name__)

    app.config["SECRET_KEY"] = os.environ.get(
        "SECRET_KEY",
        "change-this-secret-key"
    )

    os.makedirs(app.instance_path, exist_ok=True)

    # Render uses Neon PostgreSQL.
    # Local computer continues using SQLite.
    database_url = os.environ.get("DATABASE_URL")

    if database_url:
        # Use the Psycopg 3 driver with SQLAlchemy.
        if database_url.startswith("postgres://"):
            database_url = database_url.replace(
                "postgres://",
                "postgresql+psycopg://",
                1
            )
        elif database_url.startswith("postgresql://"):
            database_url = database_url.replace(
                "postgresql://",
                "postgresql+psycopg://",
                1
            )

        app.config["SQLALCHEMY_DATABASE_URI"] = database_url

    else:
        app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///assessment.db"

    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    from app.routes import main
    app.register_blueprint(main)

    with app.app_context():
        db.create_all()

    return app
    