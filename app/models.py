
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash

# Create database object
db = SQLAlchemy()


# ==========================================
# TABLE 1: USERS
# ==========================================

class User(db.Model):

    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    full_name = db.Column(db.String(80), nullable=False)

    email = db.Column(db.String(120), unique=True, nullable=False, index=True)

    password_hash = db.Column(db.String(255), nullable=False)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


# ==========================================
# TABLE 2: PROGRAMMING LANGUAGES
# ==========================================

class Language(db.Model):

    __tablename__ = "languages"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(50), unique=True, nullable=False)

    slug = db.Column(db.String(50), unique=True, nullable=False)

    questions = db.relationship(
        "Question",
        backref="language",
        lazy=True,
        cascade="all, delete-orphan"
    )


# ==========================================
# TABLE 3: MCQ QUESTIONS
# ==========================================

class Question(db.Model):

    __tablename__ = "questions"

    id = db.Column(db.Integer, primary_key=True)

    language_id = db.Column(
        db.Integer,
        db.ForeignKey("languages.id"),
        nullable=False
    )

    question_text = db.Column(db.Text, nullable=False)

    option_a = db.Column(db.String(255), nullable=False)
    option_b = db.Column(db.String(255), nullable=False)
    option_c = db.Column(db.String(255), nullable=False)
    option_d = db.Column(db.String(255), nullable=False)

    correct_option = db.Column(db.String(1), nullable=False)

    difficulty = db.Column(db.String(20), nullable=False)

