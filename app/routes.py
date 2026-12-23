
from flask import (
    Blueprint,
    render_template,
    request,
    session,
    redirect,
    url_for,
    flash
)

from app.models import db, User, Language, Question


main = Blueprint("main", __name__)


# ==========================================
# HELPER: CHECK LOGIN
# ==========================================

def get_logged_in_user():

    user_id = session.get("user_id")

    if not user_id:
        return None

    return db.session.get(User, user_id)


# ==========================================
# 1. HOME PAGE
# ==========================================

@main.route("/")
def home():

    languages = Language.query.order_by(Language.id).all()

    return render_template(
        "index.html",
        languages=languages
    )


# ==========================================
# 2. SIGNUP
# ==========================================

@main.route("/signup", methods=["GET", "POST"])
def signup():

    if get_logged_in_user():
        return redirect(url_for("main.dashboard"))

    if request.method == "POST":

        full_name = request.form.get(
            "full_name", ""
        ).strip()

        email = request.form.get(
            "email", ""
        ).strip().lower()

        password = request.form.get("password", "")

        confirm_password = request.form.get(
            "confirm_password", ""
        )

        if not full_name or not email or not password or not confirm_password:

            flash("Please fill in all fields.", "error")

            return redirect(url_for("main.signup"))

        if len(full_name) > 80:

            flash("Name must be 80 characters or less.", "error")

            return redirect(url_for("main.signup"))

        if len(email) > 120 or "@" not in email:

            flash("Please enter a valid email address.", "error")

            return redirect(url_for("main.signup"))

        if len(password) < 8:

            flash("Password must be at least 8 characters.", "error")

            return redirect(url_for("main.signup"))

        if password != confirm_password:

            flash("Passwords do not match.", "error")

            return redirect(url_for("main.signup"))

        # Check existing account

        existing_user = User.query.filter_by(
            email=email
        ).first()

        if existing_user:

            flash(
                "An account with this email already exists. Please login.",
                "error"
            )

            return redirect(url_for("main.login"))

        # Create new account

        new_user = User(
            full_name=full_name,
            email=email
        )

        new_user.set_password(password)

        db.session.add(new_user)

        db.session.commit()

        flash(
            "Account created successfully! Please login.",
            "success"
        )

        return redirect(url_for("main.login"))

    return render_template("signup.html")


# ==========================================
# 3. LOGIN
# ==========================================

@main.route("/login", methods=["GET", "POST"])
def login():

    if get_logged_in_user():

        return redirect(url_for("main.dashboard"))

    if request.method == "POST":

        email = request.form.get(
            "email", ""
        ).strip().lower()

        password = request.form.get("password", "")

        user = User.query.filter_by(
            email=email
        ).first()

        if user and user.check_password(password):

            session.clear()

            session["user_id"] = user.id

            return redirect(url_for("main.dashboard"))

        flash(
            "Incorrect email or password.",
            "error"
        )

        return redirect(url_for("main.login"))

    return render_template("login.html")


# ==========================================
# 4. LOGOUT
# ==========================================

@main.route("/logout", methods=["GET"])
def logout():

    session.clear()

    flash(
        "You have been logged out.",
        "success"
    )

    return redirect(url_for("main.login"))


# ==========================================
# 5. USER DASHBOARD
# ==========================================

@main.route("/dashboard")
def dashboard():

    user = get_logged_in_user()

    if not user:

        return redirect(url_for("main.login"))

    languages = Language.query.order_by(
        Language.id
    ).all()

    return render_template(
        "dashboard.html",
        user=user,
        languages=languages
    )


# ==========================================
# 6. SELECT LANGUAGE
# ==========================================

@main.route("/quiz/<slug>")
def quiz(slug):

    user = get_logged_in_user()

    if not user:

        return redirect(url_for("main.login"))

    language = Language.query.filter_by(
        slug=slug
    ).first_or_404()

    # Start a fresh quiz

    session["student_name"] = user.full_name

    session["selected_language"] = slug

    session["quiz_answers"] = {}

    session["quiz_index"] = 0

    session.pop("quiz_feedback", None)

    return redirect(
        url_for("main.take_quiz", slug=slug)
    )


# ==========================================
# 7. TAKE QUIZ - 100 QUESTIONS
# ==========================================

@main.route("/take-quiz/<slug>", methods=["GET", "POST"])
def take_quiz(slug):

    user = get_logged_in_user()

    if not user:

        return redirect(url_for("main.login"))

    language = Language.query.filter_by(
        slug=slug
    ).first_or_404()

    if session.get("selected_language") != slug:

        return redirect(url_for("main.dashboard"))

    student_name = user.full_name

    # Load questions

    questions = Question.query.filter_by(
        language_id=language.id
    ).order_by(
        Question.id
    ).all()

    if len(questions) < 100:

        return (
            f"Only {len(questions)} questions are available. "
            "100 questions are required."
        ), 400

    questions = questions[:100]

    total_questions = len(questions)

    options_map = {
        "A": "option_a",
        "B": "option_b",
        "C": "option_c",
        "D": "option_d"
    }

    saved_answers = dict(
        session.get("quiz_answers", {})
    )

    current_index = session.get(
        "quiz_index", 0
    )

    if not isinstance(current_index, int):

        return redirect(url_for("main.dashboard"))

    if current_index < 0 or current_index >= total_questions:

        return redirect(url_for("main.dashboard"))

    current_question = questions[current_index]

    question_id = str(current_question.id)

    # ======================================
    # HANDLE POST ACTIONS
    # ======================================

    if request.method == "POST":

        action = request.form.get("action", "")

        # ----------------------------------
        # CHECK ANSWER
        # ----------------------------------

        if action == "answer":

            if question_id in saved_answers:

                return redirect(
                    url_for("main.take_quiz", slug=slug)
                )

            selected_answer = request.form.get(
                "answer", ""
            ).strip().upper()

            if selected_answer not in options_map:

                return redirect(
                    url_for("main.take_quiz", slug=slug)
                )

            correct_answer = (
                current_question.correct_option or ""
            ).strip().upper()

            is_correct = (
                selected_answer == correct_answer
            )

            saved_answers[question_id] = selected_answer

            session["quiz_answers"] = saved_answers

            correct_text = "Not available"

            if correct_answer in options_map:

                correct_text = getattr(
                    current_question,
                    options_map[correct_answer]
                )

            selected_text = getattr(
                current_question,
                options_map[selected_answer]
            )

            session["quiz_feedback"] = {

                "is_correct": is_correct,

                "selected_answer": selected_answer,

                "selected_text": selected_text,

                "correct_answer": correct_answer,

                "correct_text": correct_text

            }

            session.modified = True

            return redirect(
                url_for("main.take_quiz", slug=slug)
            )

        # ----------------------------------
        # NEXT QUESTION
        # ----------------------------------

        elif action == "next":

            if question_id not in saved_answers:

                return redirect(
                    url_for("main.take_quiz", slug=slug)
                )

            if current_index < total_questions - 1:

                session["quiz_index"] = current_index + 1

                session.pop("quiz_feedback", None)

                session.modified = True

            return redirect(
                url_for("main.take_quiz", slug=slug)
            )

        # ----------------------------------
        # FINISH QUIZ
        # ----------------------------------

        elif action == "finish":

            if len(saved_answers) < total_questions:

                return redirect(
                    url_for("main.take_quiz", slug=slug)
                )

            score = 0

            wrong_answers = []

            for question in questions:

                q_id = str(question.id)

                selected_answer = saved_answers.get(
                    q_id, ""
                ).strip().upper()

                correct_answer = (
                    question.correct_option or ""
                ).strip().upper()

                if selected_answer == correct_answer:

                    score += 1

                else:

                    selected_text = "Not answered"

                    if selected_answer in options_map:

                        selected_text = getattr(
                            question,
                            options_map[selected_answer]
                        )

                    correct_text = "Not available"

                    if correct_answer in options_map:

                        correct_text = getattr(
                            question,
                            options_map[correct_answer]
                        )

                    wrong_answers.append({

                        "question": question.question_text,

                        "selected": selected_text,

                        "correct": correct_text,

                        "selected_answer": selected_text,

                        "correct_answer": correct_text

                    })

            total = total_questions

            percentage = round(
                (score / total) * 100, 2
            )

            passed = percentage >= 70

            # Clear quiz session data

            session.pop("quiz_answers", None)

            session.pop("quiz_index", None)

            session.pop("quiz_feedback", None)

            session.pop("selected_language", None)

            session.pop("student_name", None)

            return render_template(
                "result.html",
                language=language,
                student_name=student_name,
                score=score,
                total=total,
                percentage=percentage,
                passed=passed,
                wrong_answers=wrong_answers
            )

        else:

            return "Invalid action", 400

    # ======================================
    # DISPLAY CURRENT QUESTION
    # ======================================

    feedback = session.get("quiz_feedback")

    answered = question_id in saved_answers

    return render_template(
        "quiz.html",
        language=language,
        question=current_question,
        questions=[current_question],
        student_name=student_name,
        current_index=current_index,
        question_number=current_index + 1,
        total_questions=total_questions,
        saved_answers=saved_answers,
        answered=answered,
        feedback=feedback,
        part=None,
        start_number=current_index + 1,
        review=False
    )

