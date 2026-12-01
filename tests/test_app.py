"""
InterviewBuddy Automated Test Suite
Covers:
- Database initialization and queries
- Technical skill guard validation
- Question generator (count, structure, anti-repetition)
- Answer evaluation (scoring, rating, gibberish penalty)
- Flask route authorization and workflow
"""

import hashlib
import json
import os
import smtplib
import tempfile
import unittest
from collections import Counter
from contextlib import ExitStack
from pathlib import Path
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

from app import app
from database import database
from database.database import init_db, get_db
from services.question_generator import (
    validate_coding_skills,
    generate_questions,
    evaluate_answer,
    _looks_like_gibberish
)
from services.report_view import build_report_view


class TestSkillGuard(unittest.TestCase):
    def test_valid_coding_skills(self):
        valid_cases = [
            "python, sql, flask",
            "react, typescript, node.js",
            "docker, kubernetes, aws",
            "c++, java, dsa",
            "c#, .net, azure"
        ]
        for skills in valid_cases:
            is_valid, matched, error = validate_coding_skills(skills)
            self.assertTrue(is_valid, f"Failed for valid skills: {skills}")
            self.assertGreater(len(matched), 0)
            self.assertIsNone(error)

    def test_invalid_non_tech_skills(self):
        invalid_cases = [
            "cooking, dancing",
            "sales, marketing, accounting",
            "gardening, painting",
            "swimming"
        ]
        for skills in invalid_cases:
            is_valid, matched, error = validate_coding_skills(skills)
            self.assertFalse(is_valid, f"Should fail for non-tech: {skills}")
            self.assertEqual(len(matched), 0)
            self.assertIsNotNone(error)


class OfflineTestCase(unittest.TestCase):
    def setUp(self):
        self.contexts = ExitStack()
        self.addCleanup(self.contexts.close)
        self.contexts.enter_context(patch("services.question_generator._get_gemini_client", return_value=None))


class TestQuestionGenerator(OfflineTestCase):
    def test_question_count_and_types(self):
        for requested_count in [5, 10, 15]:
            questions = generate_questions(
                role="Software Developer",
                skills="Python, Flask, SQL",
                experience="Fresher",
                interview_type="Mixed",
                difficulty="Medium",
                num_questions=requested_count
            )
            self.assertEqual(
                len(questions),
                requested_count,
                f"Requested {requested_count} but got {len(questions)}"
            )
            for q in questions:
                self.assertIn("question", q)
                self.assertIn("type", q)
                self.assertIn("difficulty", q)
                self.assertTrue(len(q["question"].strip()) > 10)

    def test_anti_repetition_filtering(self):
        # Generate initial questions
        q1 = generate_questions(
            role="Python Developer",
            skills="Python",
            experience="Fresher",
            interview_type="Technical",
            difficulty="Medium",
            num_questions=5
        )
        seen_questions = [item["question"] for item in q1]

        # Generate second round passing seen questions
        q2 = generate_questions(
            role="Python Developer",
            skills="Python",
            experience="Fresher",
            interview_type="Technical",
            difficulty="Medium",
            num_questions=5,
            previous_questions=seen_questions
        )
        new_questions = [item["question"].lower().strip() for item in q2]
        seen_lower = {q.lower().strip() for q in seen_questions}

        # Verify no intersection
        overlap = set(new_questions).intersection(seen_lower)
        self.assertEqual(len(overlap), 0, f"Repeated questions found: {overlap}")

    def test_offline_composition_with_full_history(self):
        for kind in ("Technical", "Behavioral", "Situational", "Mixed"):
            with self.subTest(kind=kind):
                config = ("Python Developer", "Python", "Junior", kind, "Medium")
                first = generate_questions(*config, num_questions=30)
                history = [q["question"] for q in first]
                next_ten = generate_questions(*config, num_questions=10, previous_questions=history)
                history.extend(q["question"] for q in next_ten)
                self.assertEqual(len(set(history)), 40)

                questions = generate_questions(*config, num_questions=30, previous_questions=history)
                expected = {"Technical": 18, "Behavioral": 6, "Situational": 6} if kind == "Mixed" else {kind: 30}
                self.assertEqual(Counter(q["type"] for q in questions), expected)
                self.assertEqual(len(set(history + [q["question"] for q in questions])), 70)

    def test_gemini_repeats_and_wrong_types_are_replaced_by_quota(self):
        history = [f"Previously answered question {i}?" for i in range(40)]
        fresh = "How would you design a recurring job scheduler?"
        reply = [
            {"question": " PREVIOUSLY ANSWERED QUESTION 39 ", "type": "Technical"},
            {"question": fresh, "type": "Technical"},
            {"question": fresh.upper(), "type": "Behavioral"},
            {"question": "Describe your past projects.", "type": "Mixed"},
        ]
        with (
            patch("services.question_generator._get_gemini_client", return_value=object()),
            patch("services.question_generator._generate_with_gemini", return_value=json.dumps(reply)) as generate,
        ):
            questions = generate_questions(
                "Python Developer", "Python", "Junior", "Mixed", "Medium", 5, history
            )

        self.assertIn(history[-1], generate.call_args.args[1])
        self.assertEqual(Counter(q["type"] for q in questions), {
            "Technical": 3, "Behavioral": 1, "Situational": 1,
        })
        texts = {q["question"] for q in questions}
        self.assertIn(fresh, texts)
        self.assertNotIn(fresh.upper(), texts)
        self.assertNotIn(reply[0]["question"].strip(), texts)
        self.assertNotIn(reply[-1]["question"], texts)


class TestAnswerEvaluation(OfflineTestCase):
    def test_gibberish_detection(self):
        gibberish_samples = [
            "asdfghjkl zxcvbnm",
            "qqqqqqqqqqqqqqqqq",
            "bcdfghjklmnp",
            "qwrtpsdfghjklzxcvbnm"
        ]
        for sample in gibberish_samples:
            self.assertTrue(_looks_like_gibberish(sample), f"Failed to detect gibberish: {sample}")

    def test_evaluation_schema_contract(self):
        result = evaluate_answer(
            role="Backend Developer",
            skills="Python, SQL",
            experience="Junior",
            interview_type="Technical",
            difficulty="Medium",
            question="Explain B-Tree indexing and composite index order in relational databases.",
            answer="B-Tree indexes sort keys hierarchically for O(log n) lookups. For composite indexes, columns must follow leftmost prefix order."
        )
        self.assertIsInstance(result, dict)
        self.assertIn("score", result)
        self.assertIn("rating", result)
        self.assertIn("feedback", result)
        self.assertIn("strengths", result)
        self.assertIn("weaknesses", result)
        self.assertIn("missing_points", result)
        self.assertIn("improvement_tips", result)
        self.assertIn("ideal_answer", result)
        self.assertGreaterEqual(result["score"], 0)
        self.assertLessEqual(result["score"], 100)
        self.assertNotEqual(result["rating"], "Not Evaluated")

    def test_offline_fallback_evaluation_and_model_answer(self):
        from services.question_generator import _fallback_answer_evaluation

        # Gibberish answer like "asd" should be scored as Poor (5), never crash to "Not Evaluated"
        gib_res = _fallback_answer_evaluation(
            question="How do you implement continuous integration, automated testing, and zero-downtime deployment pipelines for html applications?",
            answer="asd",
            interview_type="Technical"
        )
        self.assertEqual(gib_res["score"], 5)
        self.assertEqual(gib_res["rating"], "Poor")
        self.assertTrue(len(gib_res["ideal_answer"].strip()) > 0)

        # Valid technical answer across categories should return a structured fallback evaluation
        for q in [
            "Explain Python GIL and asyncio.",
            "How does JVM garbage collection work?",
            "How do B-Tree indexes optimize SQL queries?",
            "Describe a challenging project you led."
        ]:
            res = _fallback_answer_evaluation(
                question=q,
                answer="This mechanism handles workload isolation and performance trade-offs efficiently in production systems.",
                interview_type="Technical"
            )
            self.assertNotEqual(res["rating"], "Not Evaluated")
            self.assertTrue(len(res["ideal_answer"].strip()) > 0)

    def test_offline_evaluator_values_substance_over_repetition(self):
        from services.question_generator import _fallback_answer_evaluation

        question = (
            "How do B-Tree indexes work in relational databases, and why is "
            "composite index column order critical for query performance?"
        )
        concise = (
            "B-tree indexes keep keys sorted for logarithmic lookups. "
            "Composite indexes use a leftmost prefix, so column order should match query filters."
        )
        repetition = "Index database query performance composite column order B-tree. " * 15
        unrelated = (
            "I spent several weeks organizing meetings, preparing notes, "
            "and presenting progress to the team."
        )

        concise_score = _fallback_answer_evaluation(question, concise, "Technical")["score"]
        repeated_score = _fallback_answer_evaluation(question, repetition, "Technical")["score"]
        unrelated_score = _fallback_answer_evaluation(question, unrelated, "Technical")["score"]
        self.assertGreater(concise_score, repeated_score)
        self.assertGreater(concise_score, unrelated_score)
        self.assertLessEqual(repeated_score, 40)


class TestApplicationRoutes(OfflineTestCase):
    def setUp(self):
        super().setUp()
        path = Path(self.contexts.enter_context(tempfile.TemporaryDirectory())) / "interviewbuddy.sqlite3"
        self.contexts.enter_context(patch.object(database, "DATABASE", path))
        self.contexts.enter_context(patch.dict(app.config, {
            "TESTING": True, "SECRET_KEY": "test-secret-key", "SESSION_COOKIE_SECURE": False,
        }))
        self.client = app.test_client()
        init_db()

    def register_candidate(self, email="candidate@example.com"):
        return self.client.post("/register", data={
            "name": "Alex Candidate", "email": email, "password": "securePassword123",
        }, follow_redirects=True)

    def test_skill_progress_tracks_sessions_and_ignores_other_users(self):
        self.register_candidate()
        self.register_candidate("other@example.com")
        with app.app_context():
            connection = get_db()
            user_id = connection.execute(
                "SELECT id FROM users WHERE email = ?", ("candidate@example.com",)
            ).fetchone()["id"]
            other_id = connection.execute(
                "SELECT id FROM users WHERE email = ?", ("other@example.com",)
            ).fetchone()["id"]
            for owner, score in ((user_id, 60), (user_id, 80), (other_id, 100)):
                database.save_interview(owner, {
                    "role": "Backend Developer",
                    "skills": "Python, SQL",
                    "experience": "Junior",
                    "interview_type": "Technical",
                    "difficulty": "Medium",
                    "questions": [{"question": "How do indexes work?"}],
                    "answers": [{
                        "question": "How do indexes work?",
                        "type": "Technical",
                        "answer": "They speed up selected lookups.",
                        "evaluation": {"score": score, "rating": "Good", "feedback": "Relevant."},
                    }],
                })
            stats = database.get_user_stats(user_id)
        self.assertEqual(stats["total_interviews"], 2)
        self.assertEqual(stats["active_roles"], 1)
        self.assertEqual(stats["questions_answered"], 2)
        self.assertEqual(stats["average_score"], 70)
        self.assertEqual([item["name"] for item in stats["skill_progress"]], ["Python", "SQL"])
        self.assertTrue(all(item["change"] == 20 for item in stats["skill_progress"]))
        self.assertEqual([item["score"] for item in stats["recent_scores"]], [60, 80])
        self.assertIsNone(stats["focus_skill"])
        with app.app_context():
            database.save_interview(user_id, {
                "role": "Backend Developer",
                "skills": "SQL",
                "experience": "Junior",
                "interview_type": "Technical",
                "difficulty": "Medium",
                "questions": [{"question": "How do indexes work?"}],
                "answers": [{
                    "question": "How do indexes work?",
                    "type": "Technical",
                    "answer": "I would inspect the query plan.",
                    "evaluation": {"score": 40, "rating": "Needs Improvement"},
                }],
            })
            updated_stats = database.get_user_stats(user_id)
        self.assertEqual(updated_stats["focus_skill"]["name"], "SQL")
        self.assertEqual([item["score"] for item in updated_stats["recent_scores"]], [60, 80, 40])
        self.client.post("/login", data={
            "email": "candidate@example.com", "password": "securePassword123",
        })
        dashboard = self.client.get("/dashboard")
        self.assertIn(b"Interview scores", dashboard.data)
        self.assertIn(b"Practice SQL", dashboard.data)
        self.assertIn(b"60/100", dashboard.data)
        self.client.post("/login", data={
            "email": "other@example.com", "password": "securePassword123",
        })
        other_dashboard = self.client.get("/dashboard")
        self.assertNotIn(b"Practice SQL", other_dashboard.data)

    def test_public_pages(self):
        res = self.client.get("/")
        self.assertEqual(res.status_code, 200)

        res = self.client.get("/login")
        self.assertEqual(res.status_code, 200)

        res = self.client.get("/register")
        self.assertEqual(res.status_code, 200)

        # Favicon route check
        with self.client.get("/favicon.ico") as res:
            self.assertEqual(res.status_code, 200)
            self.assertEqual(res.mimetype, "image/vnd.microsoft.icon")

        sample = self.client.get("/demo/report")
        self.assertEqual(sample.status_code, 200)
        self.assertIn(b"Sample Interview Report", sample.data)
        self.assertIn(b"How the score is calculated", sample.data)
        self.assertIn(b"AI Feedback", sample.data)
        self.assertIn(b"Top next steps", sample.data)
        self.assertIn(b"<details", sample.data)
        self.assertNotIn(b"Missing Points", sample.data)
        self.assertNotIn(b"Improvement Tips", sample.data)

    def test_report_highlights_deduplicate_feedback(self):
        view = build_report_view({"interview_type": "Mixed", "answers": [
            {"type": "Technical", "evaluation": {"score": 40, "strengths": ["Clear example"],
                "weaknesses": ["Explain the trade-off"], "missing_points": ["Explain the trade-off"],
                "improvement_tips": ["Explain the trade-off"]}},
            {"type": "Behavioral", "evaluation": {"score": 80, "strengths": ["Clear example"]}},
        ]})
        self.assertEqual(view["strengths"], ["Clear example"])
        self.assertEqual(view["next_steps"], ["Explain the trade-off"])
        self.assertEqual(view["details"][0]["next_steps"], ["Explain the trade-off"])
        self.assertEqual(view["focus_type"], "Technical")

    def test_current_answer_autosaves_and_resumes_after_login(self):
        self.register_candidate()
        self.client.post("/login", data={"email": "candidate@example.com", "password": "securePassword123"})
        self.client.post("/interview/setup", data={
            "role": "Backend Developer", "skills": "Python, SQL", "experience": "Junior",
            "interview_type": "Technical", "difficulty": "Medium", "num_questions": "5",
        })
        with self.client.session_transaction() as state:
            draft_id = state["interview_draft_id"]
        payload = {"draft_id": draft_id, "question_number": 1,
                   "answer": "I would inspect the query plan and measure latency."}
        self.assertTrue(self.client.post("/interview/autosave", json=payload).json["saved"])
        self.assertIn(b"I would inspect the query plan", self.client.get("/interview").data)
        self.assertFalse(self.client.post("/interview/autosave", json={**payload, "question_number": 2}).json["saved"])
        self.client.get("/logout")
        self.assertEqual(self.client.post("/interview/autosave", json=payload).status_code, 401)
        self.client.post("/login", data={"email": "candidate@example.com", "password": "securePassword123"})
        dashboard = self.client.get("/dashboard")
        self.assertIn(b"Resume interview", dashboard.data)
        self.assertIn(b"I would inspect the query plan", self.client.get("/interview").data)
        self.client.post("/interview", data=payload)
        self.assertNotIn(b"I would inspect the query plan", self.client.get("/interview").data)
        setup = self.client.get("/interview/setup?role=Backend+Developer&skills=SQL&experience=Junior&interview_type=Technical&difficulty=Medium&num_questions=10")
        self.assertIn(b'value="SQL"', setup.data)
        self.assertIn(b'value="Junior"', setup.data)

    def test_protected_routes_redirect(self):
        for route in ["/dashboard", "/interviews", "/performance", "/interview/setup", "/interview"]:
            res = self.client.get(route)
            self.assertEqual(res.status_code, 302)
            self.assertIn("/login", res.headers["Location"])

    def test_end_to_end_candidate_flow(self):
        email = "candidate@example.com"
        password = "securePassword123"

        # 1. Register
        reg_res = self.register_candidate(email)
        self.assertEqual(reg_res.status_code, 200)

        # 2. Login
        login_res = self.client.post("/login", data={
            "email": email,
            "password": password
        }, follow_redirects=True)
        self.assertEqual(login_res.status_code, 200)
        self.assertIn(b"Ready for your next interview?", login_res.data)

        # 3. Setup Interview
        setup_res = self.client.post("/interview/setup", data={
            "role": "Frontend Developer",
            "skills": "React, TypeScript, CSS",
            "experience": "Junior",
            "interview_type": "Technical",
            "difficulty": "Medium",
            "num_questions": "5"
        }, follow_redirects=True)
        self.assertEqual(setup_res.status_code, 200)
        self.assertIn(b"QUESTION 1", setup_res.data)

        # 4. Answers advance directly until the final report.
        self.assertEqual(self.client.get("/interview/result").headers["Location"], "/interview")
        for number in range(1, 6):
            ans_res = self.client.post("/interview", data={
                "answer": "In React, virtual DOM reconciliation compares the Fiber nodes to minimize real DOM mutations."
            }, follow_redirects=True)
            self.assertEqual(ans_res.status_code, 200)
            if number < 5:
                self.assertIn(f"QUESTION {number + 1}".encode(), ans_res.data)
                self.assertNotIn(b"Answer Evaluation", ans_res.data)
                self.assertNotIn(b"Model Answer", ans_res.data)
                self.assertNotIn(b"AI Feedback", ans_res.data)
                self.assertNotIn(b"In React, virtual DOM reconciliation", ans_res.data)
                self.assertEqual(self.client.get("/interview/result").headers["Location"], "/interview")

        # 5. Check completion & report card
        self.assertIn(b"Interview Complete", ans_res.data)
        self.assertIn(b"Overall AI Report", ans_res.data)
        self.assertIn(b"How the score is calculated", ans_res.data)
        self.assertIn(b"AI Feedback", ans_res.data)
        self.assertIn(b"In React, virtual DOM reconciliation", ans_res.data)
        self.assertIn(b"Model Answer - What You Could Have Said", ans_res.data)
        dashboard = self.client.get("/dashboard")
        self.assertIn(b"React", dashboard.data)
        self.assertIn(b"TypeScript", dashboard.data)
        self.assertIn(b"CSS", dashboard.data)
        self.assertIn(b"1 interview", dashboard.data)
        with app.app_context():
            interview_id = get_db().execute(
                "SELECT id FROM interviews WHERE user_id = (SELECT id FROM users WHERE email = ?)",
                (email,)
            ).fetchone()["id"]
        history_report = self.client.get(f"/interviews/{interview_id}")
        self.assertEqual(history_report.status_code, 200)
        self.assertIn(b"How the score is calculated", history_report.data)
        self.assertIn(f"/interviews/{interview_id}".encode(), dashboard.data)

        self.client.get("/logout")
        self.assertEqual(self.client.get(f"/interviews/{interview_id}").status_code, 302)
        self.register_candidate("other@example.com")
        self.client.post("/login", data={"email": "other@example.com", "password": password})
        self.assertEqual(self.client.get(f"/interviews/{interview_id}").status_code, 404)

    def test_password_reset_uses_private_tls_email_and_one_time_token(self):
        email = "candidate+reset@example.com"
        self.register_candidate(email)
        with (
            patch.dict(os.environ, {
                "APP_URL": "https://interview.example.com",
                "SMTP_HOST": "mail.example.com",
                "SMTP_PORT": "587",
                "SMTP_FROM": "reset@example.com",
                "SMTP_USERNAME": "reset@example.com",
                "SMTP_PASSWORD": "test-password",
            }),
            patch("services.email_service.smtplib.SMTP") as smtp,
        ):
            existing = self.client.post("/forgot-password", data={"email": email})
            unknown = self.client.post("/forgot-password", data={"email": "unknown@example.com"})
            smtp.assert_called_once_with("mail.example.com", 587, timeout=10)
            connection = smtp.return_value.__enter__.return_value
            self.assertEqual([call[0] for call in connection.method_calls], ["starttls", "login", "send_message"])
            message = connection.send_message.call_args.args[0]
            self.assertEqual(message["To"], email)
            url = urlsplit(message.get_content().splitlines()[2])
            credentials = {key: values[0] for key, values in parse_qs(url.query).items()}
            self.assertEqual(credentials["email"], email)
            self.assertEqual(existing.data, unknown.data)
            self.assertNotIn(credentials["token"].encode(), existing.data)
            self.assertEqual(existing.headers["Cache-Control"], "no-store")

            with app.app_context():
                stored = get_db().execute("SELECT token FROM password_reset_tokens").fetchone()["token"]
            self.assertEqual(stored, hashlib.sha256(credentials["token"].encode()).hexdigest())

            connection.send_message.side_effect = smtplib.SMTPException
            with self.assertLogs(app.logger, level="WARNING") as logs:
                failed = self.client.post("/forgot-password", data={"email": email})
            self.assertEqual(len(logs.records), 1)
            self.assertNotIn(credentials["token"], logs.output[0])
            self.assertEqual(failed.data, unknown.data)
            with app.app_context():
                self.assertEqual(get_db().execute("SELECT count(*) FROM password_reset_tokens").fetchone()[0], 1)

        form = self.client.get(f"{url.path}?{url.query}")
        self.assertEqual(form.headers["Referrer-Policy"], "no-referrer")
        self.assertIn(b'name="new_password"', form.data)
        submission = dict(credentials, new_password="updated-password", confirm_password="updated-password")
        self.assertIn(b"Password Reset Complete", self.client.post(url.path, data=submission).data)
        self.assertIn(b"Invalid or expired reset token", self.client.post(url.path, data=submission).data)
        login = self.client.post("/login", data={"email": email, "password": "updated-password"})
        self.assertEqual(login.headers["Location"], "/dashboard")

    def test_thirty_question_flow_persists_answers_with_a_small_cookie(self):
        self.register_candidate()
        self.client.post("/login", data={"email": "candidate@example.com", "password": "securePassword123"})
        setup = self.client.post("/interview/setup", data={
            "role": "Python Developer", "skills": "Python", "experience": "Junior",
            "interview_type": "Mixed", "difficulty": "Medium", "num_questions": "30",
        })
        self.assertEqual(setup.headers["Location"], "/interview")
        with self.client.session_transaction() as state:
            draft_id = state["interview_draft_id"]
            self.assertNotIn("interview", state)

        self.assertEqual(self.client.get("/interview/complete").headers["Location"], "/interview")
        with app.app_context():
            self.assertEqual(get_db().execute("SELECT COUNT(*) FROM interviews").fetchone()[0], 0)

        cookie_sizes = []
        answers = []
        with patch("app.evaluate_answer", wraps=evaluate_answer) as evaluator:
            for number in range(1, 31):
                page = self.client.get("/interview")
                self.assertIn(f'value="{number}"'.encode(), page.data)
                code = "\n".join(
                    f'digest_{i} = "{hashlib.sha256(f"{number}-{i}".encode()).hexdigest()}"'
                    for i in range(40)
                )
                answer = f"I would test how the system handles concurrent requests. Example fixtures:\n{code}"
                answers.append(answer)
                data = {"answer": answer, "draft_id": draft_id, "question_number": str(number)}
                result = self.client.post("/interview", data=data, follow_redirects=True)
                if number < 30:
                    self.assertIn(f"QUESTION {number + 1}".encode(), result.data)
                    self.assertNotIn(b"Answer Evaluation", result.data)
                    self.assertNotIn(b"Model Answer", result.data)
                else:
                    self.assertIn(b"Overall AI Report", result.data)
                cookie_sizes.append(len(self.client.get_cookie(app.config["SESSION_COOKIE_NAME"]).value))
                if number == 1:
                    self.client.post("/interview", data=data)
                    self.assertEqual(evaluator.call_count, 1)
                if number < 30:
                    self.assertEqual(self.client.post("/interview/next").headers["Location"], "/interview")

        self.assertEqual(self.client.get("/interview/result").headers["Location"], "/interview/complete")
        self.assertIn(b"Overall AI Report", self.client.get("/interview/complete").data)
        self.assertLess(max(cookie_sizes), 512)

        with app.app_context():
            interviews = get_db().execute("SELECT total_questions FROM interviews").fetchall()
            responses = get_db().execute("SELECT question, question_type, answer FROM interview_responses ORDER BY id").fetchall()
        self.assertEqual([row["total_questions"] for row in interviews], [30])
        self.assertEqual([row["answer"] for row in responses], answers)
        self.assertEqual(len({row["question"] for row in responses}), 30)
        types = [row["question_type"] for row in responses]
        self.assertEqual(Counter(types), {"Technical": 18, "Behavioral": 6, "Situational": 6})
        self.assertEqual([call.kwargs["interview_type"] for call in evaluator.call_args_list], types)


if __name__ == "__main__":
    unittest.main()
