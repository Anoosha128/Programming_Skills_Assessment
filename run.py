
from app import create_app
from app.models import db, Language

app = create_app()

# Create database tables
with app.app_context():

    db.create_all()

    # Add programming languages only if they do not exist
    languages = [
        {"name": "Python", "slug": "python"},
        {"name": "C++", "slug": "cpp"},
        {"name": "Java", "slug": "java"},
        {"name": "JavaScript", "slug": "javascript"},
        {"name": "C#", "slug": "csharp"}
    ]

    for item in languages:

        existing_language = Language.query.filter_by(
            slug=item["slug"]
        ).first()

        if existing_language is None:

            new_language = Language(
                name=item["name"],
                slug=item["slug"]
            )

            db.session.add(new_language)

    db.session.commit()


if __name__ == "__main__":
    app.run(debug=True)

