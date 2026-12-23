
from app import create_app
from app.models import db, Language, Question

app = create_app()

# Sample MCQs for all five programming languages
questions = [

    # PYTHON
    {
        "language": "python",
        "question": "Which keyword is used to define a function in Python?",
        "options": ["function", "def", "fun", "define"],
        "correct": "B",
        "difficulty": "Easy"
    },
    {
        "language": "python",
        "question": "Which data type stores True or False values?",
        "options": ["int", "str", "bool", "float"],
        "correct": "C",
        "difficulty": "Easy"
    },
    {
        "language": "python",
        "question": "Which symbol is used for comments in Python?",
        "options": ["//", "#", "/*", "<!--"],
        "correct": "B",
        "difficulty": "Easy"
    },

    # C++
    {
        "language": "cpp",
        "question": "Which object is commonly used to display output in C++?",
        "options": ["cin", "cout", "print", "output"],
        "correct": "B",
        "difficulty": "Easy"
    },
    {
        "language": "cpp",
        "question": "Which header is commonly used for cout and cin?",
        "options": ["<stdio.h>", "<string>", "<iostream>", "<math.h>"],
        "correct": "C",
        "difficulty": "Easy"
    },
    {
        "language": "cpp",
        "question": "Which symbol ends most C++ statements?",
        "options": [".", ":", ";", ","],
        "correct": "C",
        "difficulty": "Easy"
    },

    # JAVA
    {
        "language": "java",
        "question": "Which keyword is used to create a class in Java?",
        "options": ["class", "create", "struct", "object"],
        "correct": "A",
        "difficulty": "Easy"
    },
    {
        "language": "java",
        "question": "Which method is the usual entry point of a Java application?",
        "options": ["start()", "run()", "main()", "execute()"],
        "correct": "C",
        "difficulty": "Easy"
    },
    {
        "language": "java",
        "question": "Which keyword is used to inherit a class in Java?",
        "options": ["implements", "extends", "inherits", "super"],
        "correct": "B",
        "difficulty": "Easy"
    },

    # JAVASCRIPT
    {
        "language": "javascript",
        "question": "Which keyword declares a block-scoped variable that can be reassigned?",
        "options": ["const", "let", "static", "define"],
        "correct": "B",
        "difficulty": "Easy"
    },
    {
        "language": "javascript",
        "question": "Which method selects an HTML element by its ID?",
        "options": [
            "document.getElementById()",
            "document.getClass()",
            "document.selectId()",
            "document.find()"
        ],
        "correct": "A",
        "difficulty": "Easy"
    },
    {
        "language": "javascript",
        "question": "Which operator checks strict equality in JavaScript?",
        "options": ["=", "==", "===", "!="],
        "correct": "C",
        "difficulty": "Easy"
    },

    # C#
    {
        "language": "csharp",
        "question": "Which keyword is used to define a class in C#?",
        "options": ["class", "ClassName", "define", "structclass"],
        "correct": "A",
        "difficulty": "Easy"
    },
    {
        "language": "csharp",
        "question": "Which method is commonly used to print text to the console in C#?",
        "options": [
            "Console.WriteLine()",
            "print()",
            "System.Print()",
            "Console.Display()"
        ],
        "correct": "A",
        "difficulty": "Easy"
    },
    {
        "language": "csharp",
        "question": "Which keyword declares an integer variable in C#?",
        "options": ["string", "int", "bool", "char"],
        "correct": "B",
        "difficulty": "Easy"
    }
]


# Add questions to the database
with app.app_context():

    added_count = 0

    for item in questions:

        # Find the language using its slug
        language = Language.query.filter_by(
            slug=item["language"]
        ).first()

        if language is None:
            print(f"Language not found: {item['language']}")
            continue

        # Prevent duplicate questions
        existing_question = Question.query.filter_by(
            language_id=language.id,
            question_text=item["question"]
        ).first()

        if existing_question:
            continue

        # Create a new question
        new_question = Question(
            language_id=language.id,
            question_text=item["question"],
            option_a=item["options"][0],
            option_b=item["options"][1],
            option_c=item["options"][2],
            option_d=item["options"][3],
            correct_option=item["correct"],
            difficulty=item["difficulty"]
        )

        db.session.add(new_question)
        added_count += 1

    # Save all questions
    db.session.commit()

    print(f"\nSuccessfully added {added_count} questions!")

    # Display question count for each language
    print("\nQuestion count:")

    for language in Language.query.all():
        count = Question.query.filter_by(
            language_id=language.id
        ).count()

        print(f"{language.name}: {count} questions")

