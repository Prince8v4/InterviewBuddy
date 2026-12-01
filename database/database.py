import hashlib
import json
import os
import secrets
import sqlite3
import time
import re

from flask import (
    g,
    has_app_context
)


# ============================================================
# DATABASE CONFIGURATION
# ============================================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATABASE = os.path.join(BASE_DIR, "database", "interviewbuddy.db")


# ============================================================
# GET DATABASE CONNECTION
# ============================================================

def get_db():

    # Flask application context
    if has_app_context():

        if "db" not in g:

            g.db = sqlite3.connect(
                DATABASE
            )

            g.db.row_factory = sqlite3.Row

        return g.db

    # Normal Python context
    connection = sqlite3.connect(
        DATABASE
    )

    connection.row_factory = sqlite3.Row

    return connection


# ============================================================
# CLOSE DATABASE
# ============================================================

def close_db(e=None):

    if has_app_context():

        db = g.pop(
            "db",
            None
        )

        if db is not None:

            db.close()


# ============================================================
# INITIALIZE DATABASE
# ============================================================

def init_db():

    connection = get_db()

    # ========================================================
    # USERS TABLE
    # ========================================================

    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS users (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL,

            email TEXT NOT NULL UNIQUE,

            password TEXT NOT NULL,

            created_at TIMESTAMP
                DEFAULT CURRENT_TIMESTAMP
        )
        """
    )


    # ========================================================
    # INTERVIEWS TABLE
    # ========================================================

    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS interviews (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            user_id INTEGER NOT NULL,

            role TEXT NOT NULL,

            skills TEXT NOT NULL,

            experience TEXT NOT NULL,

            interview_type TEXT NOT NULL,

            difficulty TEXT NOT NULL,

            total_questions INTEGER DEFAULT 0,

            completed_at TIMESTAMP
                DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY (
                user_id
            )
            REFERENCES users (id)
        )
        """
    )


    # ========================================================
    # INTERVIEW RESPONSES TABLE
    # ========================================================

    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS interview_responses (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            interview_id INTEGER NOT NULL,

            question TEXT NOT NULL,

            question_type TEXT,

            answer TEXT,

            score INTEGER,

            rating TEXT,

            feedback TEXT,

            strengths TEXT,

            weaknesses TEXT,

            missing_points TEXT,

            improvement_tips TEXT,

            ideal_answer TEXT,

            FOREIGN KEY (
                interview_id
            )
            REFERENCES interviews (id)
        )
        """
    )


    # ========================================================
    # PASSWORD RESET TOKENS TABLE
    # ========================================================

    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS password_reset_tokens (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            email TEXT NOT NULL,

            token TEXT NOT NULL UNIQUE,

            expires_at INTEGER NOT NULL,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS interview_drafts (
            id TEXT PRIMARY KEY,
            user_id INTEGER NOT NULL REFERENCES users(id),
            answered INTEGER NOT NULL,
            data TEXT NOT NULL,
            updated_at INTEGER NOT NULL
        )
        """
    )

    # ========================================================
    # DATABASE MIGRATION
    #
    # This is important if the old database already exists.
    #
    # CREATE TABLE IF NOT EXISTS does NOT add new columns
    # to an existing table.
    #
    # Therefore we check and add missing columns.
    # ========================================================

    existing_columns = {

        row["name"]

        for row in connection.execute(
            "PRAGMA table_info(interview_responses)"
        ).fetchall()

    }


    new_columns = {

        "score": "INTEGER",

        "rating": "TEXT",

        "feedback": "TEXT",

        "strengths": "TEXT",

        "weaknesses": "TEXT",

        "missing_points": "TEXT",

        "improvement_tips": "TEXT",

        "ideal_answer": "TEXT"
    }


    for column_name, column_type in new_columns.items():

        if column_name not in existing_columns:

            connection.execute(
                f"""
                ALTER TABLE interview_responses
                ADD COLUMN {column_name} {column_type}
                """
            )


    # ========================================================
    # COMMIT
    # ========================================================

    connection.commit()


    # ========================================================
    # CLOSE CONNECTION IF OUTSIDE FLASK
    # ========================================================

    if not has_app_context():

        connection.close()


# ============================================================
# SAVE INTERVIEW
# ============================================================

def save_interview(
    user_id,
    interview_data,
    *,
    commit=True
):

    connection = get_db()


    # ========================================================
    # INTERVIEW INFORMATION
    # ========================================================

    role = interview_data.get(
        "role",
        ""
    )

    skills = interview_data.get(
        "skills",
        ""
    )

    experience = interview_data.get(
        "experience",
        ""
    )

    interview_type = interview_data.get(
        "interview_type",
        ""
    )

    difficulty = interview_data.get(
        "difficulty",
        ""
    )

    questions = interview_data.get(
        "questions",
        []
    )

    answers = interview_data.get(
        "answers",
        []
    )


    # ========================================================
    # INSERT INTERVIEW
    # ========================================================

    cursor = connection.execute(
        """
        INSERT INTO interviews (

            user_id,

            role,

            skills,

            experience,

            interview_type,

            difficulty,

            total_questions

        )

        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,

        (

            user_id,

            role,

            skills,

            experience,

            interview_type,

            difficulty,

            len(questions)

        )
    )


    interview_id = cursor.lastrowid


    # ========================================================
    # INSERT ANSWERS + AI EVALUATION
    # ========================================================

    for item in answers:

        question = item.get(
            "question",
            ""
        )

        question_type = item.get(
            "type",
            ""
        )

        answer = item.get(
            "answer",
            ""
        )

        evaluation = item.get(
            "evaluation",
            {}
        )


        if not isinstance(
            evaluation,
            dict
        ):

            evaluation = {}


        # ----------------------------------------------------
        # SCORE
        # ----------------------------------------------------

        score = evaluation.get(
            "score"
        )


        try:

            if score is not None:

                score = int(
                    float(score)
                )

        except (
            TypeError,
            ValueError
        ):

            score = None


        # ----------------------------------------------------
        # RATING
        # ----------------------------------------------------

        rating = evaluation.get(
            "rating",
            ""
        )


        # ----------------------------------------------------
        # FEEDBACK
        # ----------------------------------------------------

        feedback = evaluation.get(
            "feedback",
            ""
        )


        # ----------------------------------------------------
        # LIST DATA
        # ----------------------------------------------------

        strengths = evaluation.get(
            "strengths",
            []
        )

        weaknesses = evaluation.get(
            "weaknesses",
            []
        )

        missing_points = evaluation.get(
            "missing_points",
            []
        )

        improvement_tips = evaluation.get(
            "improvement_tips",
            []
        )


        # ----------------------------------------------------
        # IDEAL ANSWER
        # ----------------------------------------------------

        ideal_answer = evaluation.get(
            "ideal_answer",
            ""
        )


        # ----------------------------------------------------
        # SAVE RESPONSE
        # ----------------------------------------------------

        connection.execute(
            """
            INSERT INTO interview_responses (

                interview_id,

                question,

                question_type,

                answer,

                score,

                rating,

                feedback,

                strengths,

                weaknesses,

                missing_points,

                improvement_tips,

                ideal_answer

            )

            VALUES (
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?,
                ?
            )
            """,

            (

                interview_id,

                question,

                question_type,

                answer,

                score,

                rating,

                feedback,

                json.dumps(
                    strengths,
                    ensure_ascii=False
                ),

                json.dumps(
                    weaknesses,
                    ensure_ascii=False
                ),

                json.dumps(
                    missing_points,
                    ensure_ascii=False
                ),

                json.dumps(
                    improvement_tips,
                    ensure_ascii=False
                ),

                ideal_answer

            )
        )


    # ========================================================
    # COMMIT
    # ========================================================

    if commit:
        connection.commit()


    return interview_id


def create_interview_draft(user_id, interview_data, previous_id=None):
    connection = get_db()
    draft_id = secrets.token_urlsafe(24)
    now = int(time.time())
    with connection:
        connection.execute("DELETE FROM interview_drafts WHERE updated_at < ?", (now - 31 * 86400,))
        if previous_id:
            connection.execute(
                "DELETE FROM interview_drafts WHERE id = ? AND user_id = ?",
                (previous_id, user_id)
            )
        connection.execute(
            "INSERT INTO interview_drafts (id, user_id, answered, data, updated_at) VALUES (?, ?, ?, ?, ?)",
            (draft_id, user_id, interview_data["current_question"], json.dumps(interview_data), now)
        )
    return draft_id


def get_interview_draft(user_id, draft_id):
    row = get_db().execute(
        "SELECT data FROM interview_drafts WHERE id = ? AND user_id = ?",
        (draft_id, user_id)
    ).fetchone()
    return json.loads(row["data"]) if row else None


def get_resumable_interview_draft(user_id):
    """Find the newest unfinished draft owned by this user."""
    rows = get_db().execute(
        "SELECT id, data FROM interview_drafts WHERE user_id = ? AND updated_at >= ? ORDER BY updated_at DESC LIMIT 20",
        (user_id, int(time.time()) - 31 * 86400),
    ).fetchall()
    for row in rows:
        data = json.loads(row["data"])
        if data.get("questions") and not data.get("saved_in_db") and (
            data.get("current_question", 0) < len(data["questions"])
        ):
            return {"id": row["id"], "data": data}
    return None


def save_pending_answer(user_id, draft_id, question_number, answer):
    """Persist the current answer without advancing or evaluating the interview."""
    connection = get_db()
    with connection:
        connection.execute("BEGIN IMMEDIATE")
        row = connection.execute(
            "SELECT answered, data FROM interview_drafts WHERE id = ? AND user_id = ?",
            (draft_id, user_id),
        ).fetchone()
        if not row or row["answered"] + 1 != question_number:
            return False
        data = json.loads(row["data"])
        if data.get("saved_in_db") or data.get("current_question") != row["answered"]:
            return False
        data["pending_answer"] = answer
        updated = connection.execute(
            "UPDATE interview_drafts SET data = ?, updated_at = ? WHERE id = ? AND user_id = ? AND answered = ?",
            (json.dumps(data), int(time.time()), draft_id, user_id, row["answered"]),
        )
    return updated.rowcount == 1


def advance_interview_draft(user_id, draft_id, interview_data):
    connection = get_db()
    answered = interview_data["current_question"]
    with connection:
        updated = connection.execute(
            """
            UPDATE interview_drafts SET answered = ?, data = ?, updated_at = ?
            WHERE id = ? AND user_id = ? AND answered = ?
            """,
            (answered, json.dumps(interview_data), int(time.time()), draft_id, user_id, answered - 1)
        )
    return updated.rowcount == 1


def complete_interview_draft(user_id, draft_id, report):
    connection = get_db()
    with connection:
        connection.execute("BEGIN IMMEDIATE")
        interview_data = get_interview_draft(user_id, draft_id)
        if not interview_data or not interview_data["questions"] or (
            len(interview_data["answers"]) != len(interview_data["questions"])
        ):
            return None

        if not interview_data.get("saved_in_db"):
            interview_data["interview_id"] = save_interview(user_id, interview_data, commit=False)
            interview_data["saved_in_db"] = True
        interview_data.setdefault("report", report)
        connection.execute(
            "UPDATE interview_drafts SET data = ?, updated_at = ? WHERE id = ? AND user_id = ?",
            (json.dumps(interview_data), int(time.time()), draft_id, user_id)
        )
        return interview_data


# ============================================================
# GET USER STATISTICS
# ============================================================

def get_user_stats(user_id):

    connection = get_db()


    # ========================================================
    # TOTAL INTERVIEWS
    # ========================================================

    total_interviews = connection.execute(
        """
        SELECT COUNT(*) AS total
        FROM interviews
        WHERE user_id = ?
        """,
        (user_id,)
    ).fetchone()["total"]


    # ========================================================
    # RECENT INTERVIEWS
    # ========================================================

    recent_interviews = connection.execute(
        """
        SELECT *

        FROM interviews

        WHERE user_id = ?

        ORDER BY completed_at DESC, id DESC

        LIMIT 5
        """,
        (user_id,)
    ).fetchall()


    # ========================================================
    # ALL INTERVIEWS
    # ========================================================

    all_interviews = connection.execute(
        """
        SELECT *

        FROM interviews

        WHERE user_id = ?

        ORDER BY completed_at DESC, id DESC
        """,
        (user_id,)
    ).fetchall()


    scored_interviews = connection.execute(
        """
        SELECT i.id, i.role, i.skills, i.completed_at,
               AVG(ir.score) AS average_score, COUNT(ir.score) AS answered
        FROM interviews i
        JOIN interview_responses ir ON ir.interview_id = i.id
        WHERE i.user_id = ? AND ir.score BETWEEN 0 AND 100
        GROUP BY i.id
        ORDER BY i.completed_at, i.id
        """,
        (user_id,)
    ).fetchall()
    skill_history = {}
    for interview in scored_interviews:
        for raw_skill in re.split(r"[,;|/\n]+", interview["skills"]):
            skill = raw_skill.strip()
            if skill:
                skill_history.setdefault(skill.casefold(), {"name": skill, "scores": []})[
                    "scores"
                ].append(round(interview["average_score"]))

    skill_progress = [
        {
            "name": item["name"],
            "sessions": len(item["scores"]),
            "average": round(sum(item["scores"]) / len(item["scores"])),
            "change": item["scores"][-1] - item["scores"][-2]
            if len(item["scores"]) > 1 else None,
        }
        for item in skill_history.values()
    ]
    skill_progress.sort(key=lambda item: (-item["sessions"], item["name"].casefold()))
    focus_skill = min(skill_progress, key=lambda item: item["average"]) if skill_progress else None
    if focus_skill and all(
        item["average"] == focus_skill["average"] for item in skill_progress
    ):
        focus_skill = None
    if focus_skill:
        for interview in all_interviews:
            selected = [skill.strip().casefold() for skill in re.split(r"[,;|/\n]+", interview["skills"])]
            if focus_skill["name"].casefold() in selected:
                focus_skill["practice_profile"] = {
                    "role": interview["role"],
                    "experience": interview["experience"],
                    "interview_type": interview["interview_type"],
                    "difficulty": interview["difficulty"],
                }
                break
    recent_scores = [
        {
            "id": row["id"],
            "role": row["role"],
            "score": round(row["average_score"]),
            "completed_at": row["completed_at"],
        }
        for row in scored_interviews[-6:]
    ]

    return {

        "total_interviews":
            total_interviews,

        "recent_interviews":
            recent_interviews,

        "all_interviews":
            all_interviews,
        "active_roles": len({row["role"].casefold() for row in all_interviews}),
        "questions_answered": sum(row["answered"] for row in scored_interviews),
        "average_score": (
            round(sum(row["average_score"] * row["answered"] for row in scored_interviews)
                  / sum(row["answered"] for row in scored_interviews))
            if scored_interviews else 0
        ),
        "skill_progress": skill_progress,
        "recent_scores": recent_scores,
        "focus_skill": focus_skill,
    }


def get_saved_interview(user_id, interview_id):
    connection = get_db()
    interview = connection.execute(
        "SELECT * FROM interviews WHERE id = ? AND user_id = ?",
        (interview_id, user_id)
    ).fetchone()
    if not interview:
        return None

    rows = connection.execute(
        "SELECT * FROM interview_responses WHERE interview_id = ? ORDER BY id",
        (interview_id,)
    ).fetchall()
    answers = []
    for row in rows:
        answers.append({
            "question": row["question"],
            "type": row["question_type"],
            "answer": row["answer"],
            "evaluation": {
                "score": row["score"],
                "rating": row["rating"],
                "feedback": row["feedback"],
                "strengths": json.loads(row["strengths"] or "[]"),
                "weaknesses": json.loads(row["weaknesses"] or "[]"),
                "missing_points": json.loads(row["missing_points"] or "[]"),
                "improvement_tips": json.loads(row["improvement_tips"] or "[]"),
                "ideal_answer": row["ideal_answer"],
            },
        })
    return {
        "role": interview["role"],
        "skills": interview["skills"],
        "experience": interview["experience"],
        "interview_type": interview["interview_type"],
        "difficulty": interview["difficulty"],
        "questions": [item["question"] for item in answers],
        "answers": answers,
    }


# ============================================================
# GET PAST QUESTIONS FOR A USER (PREVENTS REPEATED QUESTIONS)
# ============================================================
# [NOTE FOR BEGINNERS / STUDENTS]:
# This function looks into the database history to find all questions
# this candidate was already asked in past interviews.
# We then give this list to the AI so the AI NEVER asks the same question twice!
# ============================================================

def get_user_past_questions(user_id, limit=50):
    """
    Retrieve questions previously asked to this user.
    Used by the AI Question Generator to avoid repeating questions.
    """
    connection = get_db()

    rows = connection.execute(
        """
        SELECT ir.question
        FROM interview_responses ir
        JOIN interviews i ON ir.interview_id = i.id
        WHERE i.user_id = ?
        ORDER BY i.completed_at DESC
        LIMIT ?
        """,
        (user_id, limit)
    ).fetchall()

    # Extract just the question text into a clean Python list
    past_questions = [
        row["question"].strip()
        for row in rows
        if row["question"] and row["question"].strip()
    ]

    return past_questions


# ============================================================
# DIRECT EXECUTION ENTRY POINT
# ============================================================

# ============================================================
# PASSWORD RESET FUNCTIONS
# ============================================================

def create_password_reset_token(email):
    """Generate a one-time password reset token for the user's email."""
    connection = get_db()
    token = secrets.token_urlsafe(32)
    now = int(time.time())
    with connection:
        connection.execute("DELETE FROM password_reset_tokens WHERE expires_at <= ?", (now,))
        connection.execute(
            "INSERT INTO password_reset_tokens (email, token, expires_at) VALUES (?, ?, ?)",
            (email, _reset_token_digest(token), now + 600)
        )
    return token


def _reset_token_digest(token):
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def revoke_password_reset_token(email, token):
    connection = get_db()
    with connection:
        connection.execute(
            "DELETE FROM password_reset_tokens WHERE email = ? AND token = ?",
            (email, _reset_token_digest(token))
        )


def verify_password_reset_token(email, token):
    return bool(email and token and get_db().execute(
        "SELECT 1 FROM password_reset_tokens WHERE email = ? AND token = ? AND expires_at > ?",
        (email, _reset_token_digest(token), int(time.time()))
    ).fetchone())


def reset_user_password(email, token, new_password):
    """Consume a valid reset token and update the password in one transaction."""
    from werkzeug.security import generate_password_hash

    connection = get_db()
    hashed_password = generate_password_hash(new_password)
    with connection:
        consumed = connection.execute(
            "DELETE FROM password_reset_tokens WHERE email = ? AND token = ? AND expires_at > ?",
            (email, _reset_token_digest(token), int(time.time()))
        )
        if not consumed.rowcount:
            return False
        updated = connection.execute(
            "UPDATE users SET password = ? WHERE email = ?", (hashed_password, email)
        )
        connection.execute("DELETE FROM password_reset_tokens WHERE email = ?", (email,))
    return updated.rowcount == 1


if __name__ == "__main__":
    init_db()
    print("Database initialized successfully.")
