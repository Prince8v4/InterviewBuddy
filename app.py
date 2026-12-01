import os
import secrets
import smtplib

from flask import Flask, abort, render_template, request, redirect, session, send_from_directory, jsonify

from services.question_generator import (
    INTERVIEW_TYPES,
    generate_questions,
    evaluate_answer,
    validate_coding_skills
)

from services.email_service import reset_email_configured, send_reset_link_email
from services.report_view import build_report_view

from database.database import (
    init_db,
    get_db,
    close_db,
    create_interview_draft,
    get_interview_draft,
    get_resumable_interview_draft,
    save_pending_answer,
    advance_interview_draft,
    complete_interview_draft,
    get_saved_interview,
    get_user_stats,
    get_user_past_questions,
    create_password_reset_token,
    revoke_password_reset_token,
    verify_password_reset_token,
    reset_user_password
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

# ============================================================
# FLASK APP
# ============================================================

app = Flask(__name__)
app.jinja_env.globals["build_report_view"] = build_report_view

configured_secret = os.getenv("SECRET_KEY")
app.config.update(
    SECRET_KEY=(
        configured_secret
        if configured_secret and configured_secret != "interviewbuddy-secure-dev-key-change-in-production"
        else secrets.token_hex(32)
    ),
    SESSION_COOKIE_SECURE=os.getenv("APP_URL", "").lower().startswith("https://"),
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_HTTPONLY=True,
)


@app.teardown_appcontext
def teardown_db(e=None):
    close_db(e)


@app.after_request
def protect_password_reset_response(response):
    if request.endpoint in {"forgot_password", "reset_password"}:
        response.headers["Cache-Control"] = "no-store"
        response.headers["Referrer-Policy"] = "no-referrer"
    return response


# ============================================================
# FAVICON ROUTES
# ============================================================

@app.route("/favicon.ico")
def favicon():
    return send_from_directory(
        os.path.join(app.root_path, "static"),
        "favicon.ico",
        mimetype="image/vnd.microsoft.icon"
    )


@app.route("/favicon.png")
def favicon_png():
    return send_from_directory(
        os.path.join(app.root_path, "static"),
        "favicon.png",
        mimetype="image/png"
    )


# ============================================================
# HOME
# ============================================================

@app.route("/")
def home():

    return render_template("index.html")


@app.route("/demo/report")
def demo_report():
    questions = [
        (
            "Technical",
            "How would you diagnose a slow SQL query in a Flask application?",
            "I would measure the slow endpoint, inspect EXPLAIN ANALYZE, check index use, "
            "and compare latency before and after a targeted change.",
            82,
            "Clear diagnostic sequence and a measurable verification step.",
            "I would also check query count for an ORM N+1 problem.",
            "Measure the endpoint and query count, inspect EXPLAIN ANALYZE for scans, "
            "check indexes and N+1 queries, then verify latency and write cost under load.",
        ),
        (
            "Behavioral",
            "Tell me about a time you received critical feedback on your code.",
            "During a class project, a teammate found my API errors unclear. I added "
            "consistent error messages and asked the team to review them again.",
            76,
            "Shows ownership and a concrete response to feedback.",
            "Add the outcome for users or teammates.",
            "Describe the situation and your responsibility, explain your own changes, "
            "then give a specific result and what you learned.",
        ),
        (
            "Situational",
            "A database outage interrupts the interview platform. What do you do first?",
            "I would confirm the impact, alert the team, pause risky writes, check "
            "database health, and communicate a recovery update.",
            79,
            "Prioritizes triage, containment, and communication.",
            "Explain how you would confirm recovery.",
            "Confirm the scope, assign an incident lead, protect data, restore the "
            "database using the safest available path, and verify service and data integrity.",
        ),
    ]
    answers = []
    for kind, question, answer, score, feedback, weakness, ideal in questions:
        answers.append({
            "type": kind,
            "question": question,
            "answer": answer,
            "evaluation": {
                "score": score,
                "rating": "Very Good" if score >= 80 else "Good",
                "feedback": feedback,
                "strengths": [feedback],
                "weaknesses": [weakness],
                "missing_points": [weakness],
                "improvement_tips": [weakness],
                "ideal_answer": ideal,
            },
        })
    interview = {
        "role": "Backend Developer",
        "skills": "Python, SQL",
        "experience": "Junior",
        "interview_type": "Mixed",
        "difficulty": "Medium",
        "answers": answers,
        "report": {
            "average_score": round(sum(item["evaluation"]["score"] for item in answers) / len(answers)),
            "overall_rating": "Good",
            "evaluated_questions": len(answers),
            "total_questions": len(answers),
        },
    }
    return render_template("interview_complete.html", interview=interview, is_demo=True)


# ============================================================
# REGISTER
# ============================================================

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form.get(
            "name",
            ""
        ).strip()

        email = request.form.get(
            "email",
            ""
        ).strip().lower()

        password = request.form.get(
            "password",
            ""
        )

        # Validate fields
        if not name or not email or not password:

            return render_template(
                "register.html",
                error="Please fill in all fields."
            )

        # Validate password
        if len(password) < 6:

            return render_template(
                "register.html",
                error="Password must be at least 6 characters."
            )

        connection = get_db()

        # Check existing user
        existing_user = connection.execute(
            "SELECT id FROM users WHERE email = ?",
            (email,)
        ).fetchone()

        if existing_user:

            return render_template(
                "register.html",
                error="An account with this email already exists."
            )

        # Hash password
        hashed_password = generate_password_hash(
            password
        )

        # Create user
        connection.execute(
            """
            INSERT INTO users (name, email, password)
            VALUES (?, ?, ?)
            """,
            (
                name,
                email,
                hashed_password
            )
        )

        connection.commit()

        return redirect("/login")

    return render_template("register.html")


# ============================================================
# LOGIN
# ============================================================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get(
            "email",
            ""
        ).strip().lower()

        password = request.form.get(
            "password",
            ""
        )

        connection = get_db()

        user = connection.execute(
            "SELECT * FROM users WHERE email = ?",
            (email,)
        ).fetchone()

        if user and check_password_hash(
            user["password"],
            password
        ):

            session.clear()
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]

            return redirect("/dashboard")

        return render_template(
            "login.html",
            error="Invalid email or password."
        )

    return render_template("login.html")


# ============================================================
# DASHBOARD
# ============================================================

@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect("/login")

    user_stats = get_user_stats(
        session["user_id"]
    )
    resume_draft = get_resumable_interview_draft(session["user_id"])

    return render_template(
        "dashboard.html",
        stats=user_stats,
        resume_draft=resume_draft,
        current_page="dashboard"
    )


# ============================================================
# INTERVIEW HISTORY
# ============================================================

@app.route("/interviews")
def interviews_history():

    if "user_id" not in session:
        return redirect("/login")

    user_stats = get_user_stats(
        session["user_id"]
    )

    return render_template(
        "dashboard.html",
        stats=user_stats,
        current_page="interviews"
    )


# ============================================================
# PERFORMANCE
# ============================================================

@app.route("/performance")
def performance_view():

    if "user_id" not in session:
        return redirect("/login")

    user_stats = get_user_stats(
        session["user_id"]
    )

    return render_template(
        "dashboard.html",
        stats=user_stats,
        current_page="performance"
    )


# ============================================================
# INTERVIEW SETUP
# ============================================================

def current_interview():
    user_id = session["user_id"]
    draft_id = session.get("interview_draft_id")
    if draft_id:
        draft = get_interview_draft(user_id, draft_id)
        if draft:
            return draft
        session.pop("interview_draft_id", None)

    resume = get_resumable_interview_draft(user_id)
    if resume:
        session["interview_draft_id"] = resume["id"]
        return resume["data"]

    # Move in-progress interviews from older cookies signed with a configured key.
    legacy = session.get("interview")
    if legacy:
        if len(legacy["answers"]) < len(legacy["questions"]):
            legacy["saved_in_db"] = False
            legacy.pop("interview_id", None)
        session["interview_draft_id"] = create_interview_draft(user_id, legacy)
        session.pop("interview", None)
    return legacy


@app.route(
    "/interview/setup",
    methods=["GET", "POST"]
)
def interview_setup():

    if "user_id" not in session:
        return redirect("/login")

    # --------------------------------------------------------
    # CREATE INTERVIEW
    # --------------------------------------------------------

    if request.method == "POST":

        role = request.form.get(
            "role",
            ""
        ).strip()

        custom_role = request.form.get(
            "custom_role",
            ""
        ).strip()

        skills = request.form.get(
            "skills",
            ""
        ).strip()

        experience = request.form.get(
            "experience",
            ""
        ).strip()

        interview_type = request.form.get(
            "interview_type",
            ""
        ).strip()

        difficulty = request.form.get(
            "difficulty",
            ""
        ).strip()

        # ====================================================
        # NUMBER OF QUESTIONS (PRESET OR CUSTOM)
        # ====================================================
        # [NOTE FOR BEGINNERS / STUDENTS]:
        # Here we check how many questions the user wants.
        # They can pick a preset (10, 15, 25) or type a custom number!
        # ====================================================
        preset_num = request.form.get(
            "num_questions",
            "10"
        ).strip()

        custom_num = request.form.get(
            "custom_num_questions",
            ""
        ).strip()

        raw_num = custom_num if custom_num else preset_num

        try:
            num_questions = int(raw_num)
            if num_questions < 5:
                return render_template(
                    "interview_setup.html",
                    error="Minimum number of questions is 5.",
                    form_data=request.form
                )
            if num_questions > 30:
                return render_template(
                    "interview_setup.html",
                    error="Maximum number of questions is 30.",
                    form_data=request.form
                )
        except (TypeError, ValueError):
            return render_template(
                "interview_setup.html",
                error="Please enter a valid number of questions (between 5 and 30).",
                form_data=request.form
            )

        # Use custom role if provided
        if custom_role:
            role = custom_role

        # ----------------------------------------------------
        # VALIDATION
        # ----------------------------------------------------

        if not role:

            return render_template(
                "interview_setup.html",
                error="Please select or enter a job role.",
                form_data=request.form
            )

        if not skills:

            return render_template(
                "interview_setup.html",
                error="Please enter at least one coding or technical skill.",
                form_data=request.form
            )

        is_valid_skills, matched_skills, skill_error = validate_coding_skills(skills)

        if not is_valid_skills:

            return render_template(
                "interview_setup.html",
                error=skill_error,
                form_data=request.form
            )

        if not experience:

            return render_template(
                "interview_setup.html",
                error="Please select your experience level.",
                form_data=request.form
            )

        if interview_type not in INTERVIEW_TYPES:

            return render_template(
                "interview_setup.html",
                error="Please select an interview type.",
                form_data=request.form
            )

        if not difficulty:

            return render_template(
                "interview_setup.html",
                error="Please select a difficulty.",
                form_data=request.form
            )

        # ----------------------------------------------------
        # GET PAST QUESTIONS (PREVENT REPETITION)
        # ----------------------------------------------------
        # [NOTE FOR BEGINNERS / STUDENTS]:
        # We fetch previously answered questions from the database for this user.
        # This prevents the AI from asking the exact same questions on retakes!
        # ----------------------------------------------------
        past_questions = get_user_past_questions(
            session["user_id"],
            limit=40
        )

        # ----------------------------------------------------
        # GENERATE QUESTIONS
        # ----------------------------------------------------

        questions = generate_questions(
            role=role,
            skills=skills,
            experience=experience,
            interview_type=interview_type,
            difficulty=difficulty,
            num_questions=num_questions,
            previous_questions=past_questions
        )

        # ----------------------------------------------------
        # STORE INTERVIEW
        # ----------------------------------------------------

        interview_data = {

            "role": role,

            "skills": skills,

            "experience": experience,

            "interview_type": interview_type,

            "difficulty": difficulty,

            "num_questions": len(questions),

            "questions": questions,

            "current_question": 0,

            "answers": [],

            "saved_in_db": False
        }

        session["interview_draft_id"] = create_interview_draft(
            session["user_id"], interview_data, session.get("interview_draft_id")
        )
        session.pop("interview", None)

        return redirect("/interview")

    return render_template("interview_setup.html", form_data=request.args or None)


# ============================================================
# INTERVIEW ROOM
# ============================================================

@app.route("/interview/autosave", methods=["POST"])
def interview_autosave():
    if "user_id" not in session:
        return jsonify({"saved": False}), 401
    data = request.get_json(silent=True) or {}
    draft_id = session.get("interview_draft_id")
    answer = data.get("answer")
    try:
        question_number = int(data.get("question_number"))
    except (TypeError, ValueError):
        return jsonify({"saved": False}), 400
    if not draft_id or data.get("draft_id") != draft_id or not isinstance(answer, str) or len(answer) > 20000:
        return jsonify({"saved": False}), 400
    saved = save_pending_answer(session["user_id"], draft_id, question_number, answer)
    return jsonify({"saved": saved}), 200 if saved else 409

@app.route(
    "/interview",
    methods=["GET", "POST"]
)
def interview():

    if "user_id" not in session:
        return redirect("/login")

    # --------------------------------------------------------
    # GET CURRENT INTERVIEW
    # --------------------------------------------------------

    interview_data = current_interview()

    if not interview_data:
        return redirect("/interview/setup")

    questions = interview_data.get(
        "questions",
        []
    )

    current_question = interview_data.get(
        "current_question",
        0
    )

    # Safety check
    if not questions:
        return redirect("/interview/setup")

    # Prevent invalid question index
    if current_question >= len(questions):
        return redirect("/interview/complete")

    # ========================================================
    # HANDLE ANSWER
    # ========================================================

    if request.method == "POST":
        draft_id = session["interview_draft_id"]
        if (
            request.form.get("draft_id", draft_id) != draft_id
            or request.form.get("question_number", str(current_question + 1)) != str(current_question + 1)
        ):
            return redirect("/interview")

        answer = request.form.get(
            "answer",
            ""
        ).strip()

        # ----------------------------------------------------
        # VALIDATE ANSWER
        # ----------------------------------------------------

        if not answer:

            question = questions[current_question]

            return render_template(
                "interview_room.html",
                question=question,
                question_number=current_question + 1,
                total_questions=len(questions),
                interview=interview_data,
                error="Please provide an answer before continuing."
            )

        # ----------------------------------------------------
        # CURRENT QUESTION DATA
        # ----------------------------------------------------

        current_question_data = questions[
            current_question
        ]

        question_text = current_question_data.get(
            "question",
            ""
        )

        question_type = current_question_data.get(
            "type",
            interview_data.get(
                "interview_type",
                "Technical"
            )
        )

        question_difficulty = current_question_data.get(
            "difficulty",
            interview_data.get(
                "difficulty",
                "Medium"
            )
        )

        # ----------------------------------------------------
        # EVALUATE ANSWER USING GEMINI
        # ----------------------------------------------------

        try:

            print(
                "\n"
                + "=" * 60
            )

            print(
                "[InterviewBuddy AI] Evaluating answer..."
            )

            evaluation = evaluate_answer(

                role=interview_data.get(
                    "role",
                    ""
                ),

                skills=interview_data.get(
                    "skills",
                    ""
                ),

                experience=interview_data.get(
                    "experience",
                    ""
                ),

                interview_type=question_type,

                difficulty=question_difficulty,

                question=question_text,

                answer=answer
            )

            print(
                "[InterviewBuddy AI] "
                "Answer evaluation completed."
            )

            print(
                "=" * 60
            )

        except Exception as error:

            print(
                "[InterviewBuddy AI] "
                f"Evaluation error: {error}"
            )

            # Safe fallback
            evaluation = {

                "score": 0,

                "rating": "Not Evaluated",

                "feedback": (
                    "The AI evaluator could not "
                    "evaluate this answer."
                ),

                "strengths": [],

                "weaknesses": [
                    "AI evaluation was unavailable."
                ],

                "missing_points": [],

                "improvement_tips": [
                    "Try again with a more detailed answer."
                ],

                "ideal_answer": ""
            }

        # ----------------------------------------------------
        # NORMALIZE EVALUATION
        # ----------------------------------------------------

        if not isinstance(
            evaluation,
            dict
        ):
            evaluation = {}

        # Make sure all expected fields exist
        evaluation.setdefault(
            "score",
            0
        )

        evaluation.setdefault(
            "rating",
            "Not Evaluated"
        )

        evaluation.setdefault(
            "feedback",
            "No feedback available."
        )

        evaluation.setdefault(
            "strengths",
            []
        )

        evaluation.setdefault(
            "weaknesses",
            []
        )

        evaluation.setdefault(
            "missing_points",
            []
        )

        evaluation.setdefault(
            "improvement_tips",
            []
        )

        evaluation.setdefault(
            "ideal_answer",
            ""
        )

        # ----------------------------------------------------
        # SAVE ANSWER + EVALUATION
        # ----------------------------------------------------

        interview_data["answers"].append({

            "question": question_text,

            "type": question_type,

            "difficulty": question_difficulty,

            "answer": answer,

            "evaluation": evaluation
        })

        # ----------------------------------------------------
        # ADVANCE WITHOUT REVEALING EVALUATION
        # ----------------------------------------------------

        # Increment current_question to point to the next question
        interview_data.pop("pending_answer", None)
        interview_data["current_question"] = current_question + 1

        if not advance_interview_draft(session["user_id"], draft_id, interview_data):
            return redirect("/interview")

        if interview_data["current_question"] >= len(questions):
            return redirect("/interview/complete")
        return redirect("/interview")

    # ========================================================
    # DISPLAY QUESTION
    # ========================================================

    question = questions[current_question]

    return render_template(

        "interview_room.html",

        question=question,

        question_number=current_question + 1,

        total_questions=len(questions),

        interview=interview_data
    )


# ============================================================
# LEGACY RESULT URL
# ============================================================

@app.route("/interview/result")
def interview_result():

    if "user_id" not in session:
        return redirect("/login")

    interview_data = current_interview()

    if not interview_data:
        return redirect("/interview/setup")

    if interview_data.get("current_question", 0) >= len(interview_data.get("questions", [])):
        return redirect("/interview/complete")
    return redirect("/interview")


@app.route("/interview/next", methods=["POST"])
def interview_next():

    if "user_id" not in session:
        return redirect("/login")

    interview_data = current_interview()

    if not interview_data:
        return redirect("/interview/setup")

    questions = interview_data.get("questions", [])
    current_question = interview_data.get("current_question", 0)

    # Check if we've answered all questions
    if current_question >= len(questions):
        return redirect("/interview/complete")

    return redirect("/interview")


# ============================================================
# INTERVIEW COMPLETE / FINAL REPORT
# ============================================================

def summarize_interview(answers, total_questions):
    scores = []
    for item in answers:
        try:
            score = float(item.get("evaluation", {}).get("score"))
            if 0 <= score <= 100:
                scores.append(score)
        except (TypeError, ValueError):
            pass

    average = round(sum(scores) / len(scores)) if scores else 0
    if average >= 90:
        rating = "Excellent"
    elif average >= 80:
        rating = "Very Good"
    elif average >= 70:
        rating = "Good"
    elif average >= 60:
        rating = "Average"
    elif average >= 40:
        rating = "Needs Improvement"
    else:
        rating = "Needs Significant Improvement"
    return {
        "average_score": average,
        "overall_rating": rating,
        "evaluated_questions": len(scores),
        "total_questions": total_questions,
    }


@app.route("/interviews/<int:interview_id>")
def saved_interview_report(interview_id):
    if "user_id" not in session:
        return redirect("/login")
    interview_data = get_saved_interview(session["user_id"], interview_id)
    if not interview_data:
        abort(404)
    interview_data["report"] = summarize_interview(
        interview_data["answers"], len(interview_data["questions"])
    )
    return render_template("interview_complete.html", interview=interview_data)


@app.route("/interview/complete")
def interview_complete():

    if "user_id" not in session:
        return redirect("/login")

    interview_data = current_interview()

    if not interview_data:
        return redirect("/dashboard")

    questions = interview_data.get("questions", [])
    answers = interview_data.get("answers", [])
    if not questions or len(answers) != len(questions):
        return redirect("/interview")

    if interview_data.get("saved_in_db") and "report" in interview_data:
        return render_template("interview_complete.html", interview=interview_data)

    report = summarize_interview(answers, len(questions))

    # --------------------------------------------------------
    # SAVE TO DATABASE
    # --------------------------------------------------------

    interview_data = complete_interview_draft(
        session["user_id"], session["interview_draft_id"], report
    )
    if not interview_data:
        return redirect("/interview")

    # --------------------------------------------------------
    # SHOW FINAL REPORT
    # --------------------------------------------------------

    return render_template(

        "interview_complete.html",

        interview=interview_data
    )


# ============================================================
# FORGOT PASSWORD
# ============================================================

@app.route("/forgot-password", methods=["GET", "POST"])
def forgot_password():

    if request.method == "POST":

        email = request.form.get(
            "email",
            ""
        ).strip().lower()

        if not email:

            return render_template(
                "forgot_password.html",
                error="Please enter your email address."
            )

        if not reset_email_configured():
            return render_template(
                "forgot_password.html",
                error="Password reset email is currently unavailable."
            ), 503

        connection = get_db()
        user = connection.execute(
            "SELECT id FROM users WHERE email = ?",
            (email,)
        ).fetchone()

        if user:
            token = create_password_reset_token(email)
            try:
                send_reset_link_email(email, token)
            except (OSError, smtplib.SMTPException, ValueError):
                revoke_password_reset_token(email, token)
                app.logger.warning("Password reset email delivery failed.")

        return render_template(
            "forgot_password.html",
            success=True,
            message="If an account exists for that address, a reset link will be sent."
        )

    return render_template("forgot_password.html")


# ============================================================
# RESET PASSWORD
# ============================================================

@app.route("/reset-password", methods=["GET", "POST"])
def reset_password():

    fields = request.form if request.method == "POST" else request.args
    token = fields.get("token", "")
    email = fields.get("email", "")

    # Verify token
    if not verify_password_reset_token(email, token):
        return render_template(
            "reset_password.html",
            error="Invalid or expired reset token. Please request a new one."
        )

    if request.method == "POST":

        new_password = request.form.get("new_password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not new_password:

            return render_template(
                "reset_password.html",
                token=token,
                email=email,
                error="Please enter a new password."
            )

        if new_password != confirm_password:

            return render_template(
                "reset_password.html",
                token=token,
                email=email,
                error="Passwords do not match."
            )

        if len(new_password) < 6:

            return render_template(
                "reset_password.html",
                token=token,
                email=email,
                error="Password must be at least 6 characters."
            )

        if not reset_user_password(email, token, new_password):
            return render_template(
                "reset_password.html",
                error="Invalid or expired reset token. Please request a new one."
            )

        if session.get("user_id"):
            session.clear()

        return render_template(
            "reset_password.html",
            success=True,
            email=email
        )

    return render_template(
        "reset_password.html",
        token=token,
        email=email
    )


# ============================================================
# LOGOUT
# ============================================================

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")


# ============================================================
# RUN APPLICATION
# ============================================================

if __name__ == "__main__":

    init_db()

    app.run(port=int(os.getenv("FLASK_RUN_PORT", "5000")))
