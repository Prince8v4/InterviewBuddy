import os
import json
import re

from google import genai


# ============================================================
# AUTO-LOAD .ENV IF PRESENT
# ============================================================

_env_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".env")
if os.path.exists(_env_path):
    try:
        with open(_env_path, "r", encoding="utf-8") as _f:
            for _line in _f:
                _line = _line.strip()
                if _line and not _line.startswith("#") and "=" in _line:
                    _k, _v = _line.split("=", 1)
                    _k, _v = _k.strip(), _v.strip().strip("'\"")
                    if _k and _k not in os.environ:
                        os.environ[_k] = _v
    except Exception:
        pass


# ============================================================
# GEMINI MODEL CONFIGURATION
# ============================================================

PRIMARY_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
FALLBACK_MODELS = [
    "gemini-3.5-flash",
    "gemini-3.8-flash",
]
MODEL_NAME = PRIMARY_MODEL


# ============================================================
# CODING & TECHNICAL SKILL VALIDATOR
# ============================================================

# Comprehensive collection of recognized coding / software / technical keywords
KNOWN_TECH_SKILLS = {
    # Programming & Scripting Languages
    "python", "javascript", "typescript", "java", "c", "c++", "cpp", "c#", "csharp",
    "golang", "go", "rust", "ruby", "php", "swift", "kotlin", "scala", "dart", "r",
    "sql", "plsql", "t-sql", "html", "html5", "css", "css3", "sass", "scss", "less",
    "bash", "shell", "powershell", "zsh", "perl", "lua", "assembly", "asm", "haskell",
    "elixir", "clojure", "erlang", "f#", "matlab", "julia", "solidity", "vba", "groovy",

    # Web & Frontend Frameworks / Libraries
    "react", "reactjs", "react.js", "angular", "angularjs", "vue", "vuejs", "vue.js",
    "next.js", "nextjs", "nuxt", "nuxtjs", "svelte", "sveltekit", "jquery", "bootstrap",
    "tailwind", "tailwindcss", "material-ui", "mui", "chakra-ui", "ant-design", "redux",
    "zustand", "mobx", "webpack", "vite", "babel", "esbuild", "parcel", "npm", "yarn", "pnpm",

    # Backend Frameworks & Runtimes
    "node", "nodejs", "node.js", "express", "expressjs", "express.js", "nestjs", "fastify",
    "django", "flask", "fastapi", "tornado", "pyramid", "spring", "spring boot", "springboot",
    "asp.net", "dotnet", ".net", "net core", ".net core", "laravel", "symfony", "codeigniter",
    "rails", "ruby on rails", "gin", "fiber", "actix", "actix-web", "axum", "phoenix",

    # Databases & Caching
    "mysql", "postgresql", "postgres", "sqlite", "mongodb", "redis", "mariadb", "oracle",
    "mssql", "sql server", "dynamodb", "cassandra", "couchbase", "couchdb", "neo4j",
    "elasticsearch", "opensearch", "supabase", "firebase", "firestore", "faiss", "pinecone",
    "chromadb", "weaviate", "snowflake", "bigquery", "redshift", "clickhouse", "prisma",
    "typeorm", "hibernate", "sqlalchemy", "mongoose",

    # Cloud, DevOps & Infrastructure
    "aws", "amazon web services", "azure", "gcp", "google cloud", "docker", "kubernetes",
    "k8s", "helm", "terraform", "ansible", "jenkins", "gitlab", "gitlab ci", "github actions",
    "ci/cd", "cicd", "linux", "unix", "ubuntu", "debian", "centos", "nginx", "apache",
    "serverless", "lambda", "ecs", "eks", "gke", "aks", "cloudformation", "prometheus",
    "grafana", "datadog", "kafka", "rabbitmq", "activemq", "celery", "zeromq", "sqs", "sns",

    # Mobile & Cross-Platform
    "flutter", "react native", "react-native", "android", "ios", "swiftui", "uikit",
    "jetpack compose", "xamarin", "ionic", "cordova", "expo",

    # AI, ML & Data Science
    "machine learning", "deep learning", "artificial intelligence", "ai", "ml", "nlp",
    "natural language processing", "computer vision", "cv", "llm", "genai", "generative ai",
    "prompt engineering", "langchain", "llamaindex", "huggingface", "transformers", "pytorch",
    "tensorflow", "keras", "scikit-learn", "sklearn", "pandas", "numpy", "scipy", "matplotlib",
    "seaborn", "opencv", "nltk", "spacy", "data analysis", "data science", "data engineering",
    "spark", "pyspark", "hadoop", "airflow", "dbt", "tableau", "power bi",

    # Architecture, CS Fundamentals & Concepts
    "dsa", "data structures", "algorithms", "oop", "object oriented programming",
    "system design", "microservices", "monolith", "rest", "restful", "rest api", "rest apis",
    "api", "apis", "graphql", "grpc", "websocket", "websockets", "oauth", "jwt",
    "authentication", "authorization", "mvc", "mvvm", "clean architecture", "design patterns",
    "multithreading", "concurrency", "asynchronous", "async", "networking", "tcp/ip",
    "http", "https", "dns", "operating systems", "os", "compiler",

    # Testing & Quality Assurance
    "unit testing", "integration testing", "e2e testing", "pytest", "unittest", "jest",
    "mocha", "chai", "cypress", "selenium", "playwright", "junit", "testng", "postman",
    "qa", "test automation",

    # Tools, VCS & Methodologies
    "git", "github", "gitlab", "bitbucket", "jira", "confluence", "agile", "scrum",
    "kanban", "devops", "sre", "web development", "full stack", "frontend", "backend",
    "cybersecurity", "information security", "penetration testing", "ethical hacking",
    "cryptography", "blockchain", "web3", "smart contracts"
}


def validate_coding_skills(skills_input):
    """
    Validate that the skills string contains at least one recognized
    coding, software engineering, or technical skill.

    Returns:
        (is_valid: bool, matched_skills: list, error_message: str or None)
    """
    if not skills_input or not str(skills_input).strip():
        return False, [], "Please enter at least one coding or technical skill."

    raw_text = str(skills_input).lower()

    # Split by common delimiters: commas, semicolons, slashes, pipes, spaces
    # Note: We keep . because of names like node.js; keep + for C++; keep # for C#
    tokens = [
        token.strip().strip("-_")
        for token in re.split(r"[,;|\s/]+", raw_text)
        if token.strip()
    ]

    matched = []

    # 1. Direct token matching
    for token in tokens:
        clean_token = token.strip()
        if clean_token in KNOWN_TECH_SKILLS:
            matched.append(clean_token)

    # 2. Substring / multi-word phrase matching against known skills
    if not matched:
        for skill in KNOWN_TECH_SKILLS:
            # Match whole words or standard skill boundaries
            pattern = r"(?:^|[\s,;/\-_+])" + re.escape(skill) + r"(?:$|[\s,;/\-_+])"
            if re.search(pattern, raw_text):
                matched.append(skill)

    # 3. Special cases for single-letter/symbol languages like C, R, C++, C#, .NET
    if not matched:
        special_patterns = [
            (r"\bc\+\+", "c++"),
            (r"\bc#", "c#"),
            (r"\b\.net\b", ".net"),
            (r"\bnode\.js\b", "node.js"),
            (r"\bnext\.js\b", "next.js"),
            (r"\bvue\.js\b", "vue.js"),
            (r"\breact\.js\b", "react.js"),
            (r"\bc\b", "c"),
            (r"\br\b", "r"),
            (r"\bgo\b", "go"),
            (r"\bai\b", "ai"),
            (r"\bml\b", "ml"),
            (r"\bdsa\b", "dsa"),
            (r"\boop\b", "oop"),
            (r"\bsql\b", "sql"),
            (r"\bapi\b|\bapis\b", "api"),
            (r"\bgit\b", "git"),
            (r"\baws\b", "aws"),
            (r"\bgcp\b", "gcp")
        ]
        for pat, name in special_patterns:
            if re.search(pat, raw_text):
                matched.append(name)

    # Deduplicate matches
    matched = list(dict.fromkeys(matched))

    if matched:
        return True, matched, None

    return (
        False,
        [],
        "Please enter valid coding or technical skills (e.g., Python, JavaScript, React, SQL, Java, C++, APIs, Docker). Non-technical skills are not supported."
    )



# ============================================================
# GET GEMINI CLIENT
# ============================================================

def _get_gemini_client():
    """
    Create and return a Gemini client.

    Supports:
        GEMINI_API_KEY
        GOOGLE_API_KEY
    """

    api_key = (
        os.getenv("GEMINI_API_KEY")
        or os.getenv("GOOGLE_API_KEY")
    )

    if not api_key:
        return None

    return genai.Client(api_key=api_key)


def _generate_with_gemini(client, prompt):
    """
    Execute generation with Gemini, trying primary and fallback models.
    """
    models_to_try = [PRIMARY_MODEL] + [m for m in FALLBACK_MODELS if m != PRIMARY_MODEL]
    last_error = None

    for model in models_to_try:
        try:
            response = client.models.generate_content(
                model=model,
                contents=prompt
            )
            raw_text = (response.text or "").strip()
            if raw_text:
                return raw_text
        except Exception as error:
            last_error = error
            continue

    if last_error:
        raise last_error

    raise ValueError("Gemini returned an empty response.")


# ============================================================
# GENERATE INTERVIEW QUESTIONS
# ============================================================
# [NOTE FOR BEGINNERS / STUDENTS]:
# This function generates the customized interview questions for the user.
# It takes:
#   1. role: The target job (e.g. Software Developer)
#   2. skills: The tech stack (e.g. Python, Flask, SQL)
#   3. experience: Fresher, Junior, Mid Level, Senior
#   4. interview_type: Technical, Behavioral, Situational, Mixed
#   5. difficulty: Easy, Medium, Hard
#   6. num_questions: How many questions the user wants (10, 15, 25, or custom)
#   7. previous_questions: Questions the user already answered before (so we never repeat them!)
# ============================================================

INTERVIEW_TYPES = ("Technical", "Behavioral", "Situational", "Mixed")


def _question_type_counts(interview_type, total):
    if interview_type != "Mixed" and interview_type in INTERVIEW_TYPES:
        return {interview_type: total}

    weights = {"Technical": 3, "Behavioral": 1, "Situational": 1}
    counts = {kind: total * weight // 5 for kind, weight in weights.items()}
    remainder_order = sorted(weights, key=lambda kind: total * weights[kind] % 5, reverse=True)
    for kind in remainder_order[:total - sum(counts.values())]:
        counts[kind] += 1
    return counts


def _question_key(question):
    question = re.sub(r"^deep dive round #\d+:\s*", "", question.strip().casefold())
    return " ".join(re.findall(r"[\w+#]+", question))


def generate_questions(
    role,
    skills,
    experience,
    interview_type,
    difficulty,
    num_questions=10,
    previous_questions=None
):
    """
    Generate customized interview questions using Gemini AI.

    If Gemini is unavailable or offline, the function automatically
    uses the local fallback question generator.
    """
    # Ensure num_questions is a valid integer between 1 and 30
    try:
        num_questions = int(num_questions)
        if num_questions < 1:
            num_questions = 10
        elif num_questions > 30:
            num_questions = 30
    except (TypeError, ValueError):
        num_questions = 10

    previous_questions = list(previous_questions or [])
    type_counts = _question_type_counts(interview_type, num_questions)
    requested_mix = ", ".join(f"{count} {kind}" for kind, count in type_counts.items() if count)

    client = _get_gemini_client()

    if client is None:
        print(
            "[InterviewBuddy AI] Gemini API key not found."
        )

        print(
            f"[InterviewBuddy AI] Using fallback question generator for {num_questions} questions."
        )

        return _generate_fallback_questions(
            role=role,
            skills=skills,
            experience=experience,
            interview_type=interview_type,
            difficulty=difficulty,
            num_questions=num_questions,
            previous_questions=previous_questions
        )

    # --------------------------------------------------------
    # Format past questions to avoid duplicates in AI prompt
    # --------------------------------------------------------
    past_questions_prompt_section = ""
    if previous_questions:
        recent_past = previous_questions[:40]
        past_list_text = "\n".join(f"- {q}" for q in recent_past)
        past_questions_prompt_section = f"""
PREVIOUSLY ASKED QUESTIONS TO THIS CANDIDATE (CRITICAL RULE - DO NOT REPEAT):
{past_list_text}

CRITICAL ANTI-REPETITION RULE:
The candidate has already answered the above questions in previous practice sessions.
You MUST NOT repeat, rephrase, or ask questions that are conceptually identical to any question listed above.
Generate completely fresh, new questions exploring different topics, libraries, scenarios, and sub-skills!
"""

    # --------------------------------------------------------
    # Gemini AI Prompt
    # --------------------------------------------------------

    prompt = f"""
You are a Staff Technical Interviewer at a top-tier software company.

Create exactly {num_questions} unique, highly specific interview questions for the candidate below.

Candidate Profile:
Role: {role}
Target Skills: {skills}
Experience Level: {experience}
Interview Type: {interview_type}
Difficulty: {difficulty}
Number of Questions Requested: {num_questions}
Required counts by question type: {requested_mix}
{past_questions_prompt_section}
STRICT QUESTION GENERATION RULES:

1. ABSOLUTELY NO GENERIC OR BOILERPLATE QUESTIONS:
   - FORBIDDEN: Do NOT ask basic definitional questions like "What is Python?", "What is Java?", "What is React?", "Explain the basics of X", or "What are the core concepts of X?".
   - REQUIRED: Ask deep, practical, real-world questions that test how the candidate actually designs, writes, debugs, and optimizes code using {skills}.

2. TECHNOLOGY-SPECIFIC DEPTH & QUIRKS:
   - For Python: Ask about the GIL (Global Interpreter Lock), generators vs iterators, decorators, memory management & GC, asyncio event loop, list comprehension vs generator expressions, WSGI/ASGI, or ORM optimizations.
   - For Java: Ask about the JVM memory model (Heap/Metaspace), garbage collectors (G1, ZGC), multithreading (`volatile`, `synchronized`, `CompletableFuture`), Spring Boot bean scopes, ClassLoaders, or Stream API internals.
   - For JavaScript/TypeScript: Ask about the event loop (microtasks vs macrotasks), closures & memory leaks, prototypes vs ES6 classes, TypeScript generics & discriminated unions, debounce/throttle, or Web Workers.
   - For React: Ask about Virtual DOM reconciliation & Fiber tree, `useEffect` dependencies & stale closures, `useMemo`/`useCallback` re-render optimization, Server-Side Rendering (SSR) vs Client-Side (CSR), or state management trade-offs.
   - For SQL & Databases: Ask about B-Tree vs Hash indexing, ACID transaction isolation levels (dirty reads, phantom reads), query execution plans (EXPLAIN), connection pooling, sharding vs replication, or deadlock resolution.
   - For DevOps / Cloud / Docker: Ask about multi-stage builds, container namespaces & cgroups, Kubernetes Pod lifecycle, CI/CD caching strategies, zero-downtime deployments, or networking ingress.

3. DIVERSITY GUARANTEE:
   - Every single question MUST cover a completely different topic or engineering angle.
   - Do NOT ask two questions about the same sub-topic or with similar phrasing.

4. INTERVIEW-TYPE COMPOSITION:
   - If Technical: 100% deep technical mechanics, architecture, debugging, and code trade-offs.
   - If Behavioral: Practical past situations, leadership, conflicts, failure post-mortems using the STAR framework.
   - If Situational: High-pressure production scenarios, outage triage, tight deadline trade-offs, and critical system decisions.
   - If Mixed: 60% deep technical, 20% behavioral, 20% situational scenarios.

5. Match the requested experience level ({experience}) and difficulty ({difficulty}).

6. Return ONLY a valid JSON array of exactly {num_questions} objects with NO markdown backticks or extra text.

JSON Format:
[
    {{
        "question": "Deep, realistic, specific interview question text",
        "type": "Technical, Behavioral, or Situational (use exactly one of these labels)",
        "difficulty": "{difficulty}"
    }}
]
"""

    try:

        # ----------------------------------------------------
        # Call Gemini AI
        # ----------------------------------------------------

        raw_text = _generate_with_gemini(client, prompt)

        # ----------------------------------------------------
        # Clean JSON String
        # ----------------------------------------------------

        raw_text = _clean_json_response(raw_text)

        # ----------------------------------------------------
        # Parse JSON into Python List
        # ----------------------------------------------------

        questions = json.loads(raw_text)

        if not isinstance(questions, list):
            raise ValueError(
                "Gemini response is not a list."
            )

        # ----------------------------------------------------
        # Validate Questions
        # ----------------------------------------------------

        unique_questions = []
        seen = {_question_key(question) for question in previous_questions}

        for item in questions:

            if not isinstance(item, dict):
                continue

            question_text = item.get("question")
            if not isinstance(question_text, str):
                continue
            question_type = str(item.get("type", interview_type)).strip().title()
            normalized = _question_key(question_text)
            if not normalized or normalized in seen or not type_counts.get(question_type):
                continue

            seen.add(normalized)
            type_counts[question_type] -= 1
            unique_questions.append({
                "question": question_text.strip(),
                "type": question_type,
                "difficulty": difficulty,
            })

        # If AI returned fewer than requested, fill missing slots with fallback
        if len(unique_questions) < num_questions:
            needed = num_questions - len(unique_questions)
            fallback_fill = _generate_fallback_questions(
                role=role,
                skills=skills,
                experience=experience,
                interview_type=interview_type,
                difficulty=difficulty,
                num_questions=needed,
                previous_questions=previous_questions + [q["question"] for q in unique_questions],
                type_counts=type_counts,
            )
            unique_questions.extend(fallback_fill)

        final_questions = unique_questions[:num_questions]

        print(
            f"[InterviewBuddy AI] Generated {len(final_questions)} questions successfully."
        )

        return final_questions

    except Exception as error:

        print(
            "[InterviewBuddy AI] Gemini generation failed:"
        )

        print(error)

        print(
            "[InterviewBuddy AI] Using fallback "
            "question generator."
        )

        return _generate_fallback_questions(
            role=role,
            skills=skills,
            experience=experience,
            interview_type=interview_type,
            difficulty=difficulty,
            num_questions=num_questions,
            previous_questions=previous_questions
        )


# ============================================================
# GEMINI ANSWER EVALUATION
# ============================================================

def evaluate_answer(
    role,
    skills,
    experience,
    interview_type,
    difficulty,
    question,
    answer
):
    """
    Evaluate one interview answer using Gemini.

    Gemini judges the actual content of the answer instead of
    scoring mainly by answer length.
    """

    client = _get_gemini_client()

    # --------------------------------------------------------
    # No Gemini
    # --------------------------------------------------------

    if client is None:

        print(
            "[InterviewBuddy AI] Gemini API key not found."
        )

        print(
            "[InterviewBuddy AI] Using local answer evaluation."
        )

        return _fallback_answer_evaluation(
            question,
            answer,
            interview_type
        )

    # --------------------------------------------------------
    # Empty answer
    # --------------------------------------------------------

    if not answer or not answer.strip():

        return {
            "score": 0,
            "rating": "No Answer",

            "feedback":
                "No answer was submitted for this question.",

            "strengths": [],

            "weaknesses": [
                "No answer was provided."
            ],

            "missing_points": [
                "A complete and relevant response was required."
            ],

            "improvement_tips": [
                "Answer the question directly.",
                "Explain your reasoning or experience clearly."
            ],

            "ideal_answer": ""
        }

    # --------------------------------------------------------
    # Gemini Evaluation Prompt
    # --------------------------------------------------------

    prompt = f"""
You are an expert professional interviewer and strict but fair
answer evaluator.

Evaluate ONLY the candidate's answer to the exact interview
question below.

CANDIDATE PROFILE

Role:
{role}

Skills:
{skills}

Experience:
{experience}

Interview Type:
{interview_type}

Difficulty:
{difficulty}


INTERVIEW QUESTION:

{question}


CANDIDATE ANSWER:

{answer}


IMPORTANT EVALUATION RULES:

1. Judge the actual meaning and quality of the candidate's answer.

2. Do NOT give points merely because the answer is long.

3. Do NOT give points merely because an answer was submitted.

4. A short answer can score highly if it is accurate, relevant
   and complete.

5. A long answer can score very low if it is incorrect,
   irrelevant, vague or nonsensical.

6. If the answer is random text, gibberish, keyboard smashing,
   meaningless words, or does not answer the question,
   score it between 0 and 15.

7. If the answer only partially answers the question,
   score according to useful content actually present.

8. Do not invent experience, skills, examples or facts
   not provided by the candidate.

9. Grammar and minor spelling mistakes should not be
   heavily penalized.

10. Feedback must refer specifically to THIS question
    and THIS answer.

11. Improvement tips must match the actual weaknesses.

12. The ideal answer must explain what a strong candidate
    should have said.


INTERVIEW-TYPE CRITERIA:

For Technical interviews, evaluate:

- Technical correctness
- Understanding
- Relevance
- Accuracy
- Problem solving
- Practical knowledge
- Real-world application
- Completeness
- Clarity


For Behavioral interviews, evaluate:

- Relevance to the question
- Personal experience or reasoning
- Communication
- Specificity
- Structure
- Ownership
- Reflection / learning
- Completeness
- Professional maturity

Use STAR:
Situation
Task
Action
Result

when it naturally fits the question.

Do NOT require technical correctness for a Behavioral
question unless the question asks for it.


For Situational interviews, evaluate:

- Understanding of the situation
- Relevance
- Decision making
- Problem solving
- Practical approach
- Communication
- Judgment
- Completeness


For Mixed interviews:

Use the criteria appropriate to the actual question.


SCORING:

90-100 = Excellent
80-89 = Very Good
70-79 = Good
60-69 = Average
40-59 = Needs Improvement
16-39 = Poor
0-15 = Invalid / Nonsensical / No meaningful answer


RETURN ONLY VALID JSON.

Use exactly this structure:

{{
    "score": 0,

    "rating": "Poor",

    "feedback":
        "Specific explanation of how well the answer addressed this exact question.",

    "strengths": [
        "Specific strength found in the answer"
    ],

    "weaknesses": [
        "Specific weakness found in the answer"
    ],

    "missing_points": [
        "Important point that should have been included"
    ],

    "improvement_tips": [
        "Specific action the candidate should take"
    ],

    "ideal_answer":
        "A complete, full answer text that directly answers this question with specific details, examples, and explanation. Write it as if a strong candidate is answering - do not just give tips on how to answer, actually write the full answer content."
}}

Return ONLY JSON.

Do not use markdown.

Do not include ```json.

Do not include explanations outside the JSON.
"""

    try:

        print(
            "[InterviewBuddy AI] Sending answer to Gemini..."
        )

        # ----------------------------------------------------
        # Call Gemini
        # ----------------------------------------------------

        raw_text = _generate_with_gemini(client, prompt)

        # ----------------------------------------------------
        # Clean JSON
        # ----------------------------------------------------

        raw_text = _clean_json_response(raw_text)

        # ----------------------------------------------------
        # Parse Evaluation
        # ----------------------------------------------------

        evaluation = json.loads(raw_text)

        if not isinstance(evaluation, dict):

            raise ValueError(
                "Gemini evaluation is not a JSON object."
            )

        # ----------------------------------------------------
        # Score
        # ----------------------------------------------------

        try:

            score = int(
                evaluation.get(
                    "score",
                    0
                )
            )

        except (TypeError, ValueError):

            score = 0

        score = max(
            0,
            min(100, score)
        )

        # ----------------------------------------------------
        # Normalize Evaluation
        # ----------------------------------------------------

        result = {

            "score":
                score,

            "rating":
                _rating_from_score(score),

            "feedback":
                str(
                    evaluation.get(
                        "feedback",
                        "No detailed feedback was returned."
                    )
                ).strip(),

            "strengths":
                _ensure_list(
                    evaluation.get(
                        "strengths",
                        []
                    )
                ),

            "weaknesses":
                _ensure_list(
                    evaluation.get(
                        "weaknesses",
                        []
                    )
                ),

            "missing_points":
                _ensure_list(
                    evaluation.get(
                        "missing_points",
                        []
                    )
                ),

            "improvement_tips":
                _ensure_list(
                    evaluation.get(
                        "improvement_tips",
                        []
                    )
                ),

            "ideal_answer":
                str(
                    evaluation.get(
                        "ideal_answer",
                        ""
                    )
                ).strip()
        }

        # ----------------------------------------------------
        # Extra Gibberish Safety Check
        # ----------------------------------------------------

        if _looks_like_gibberish(answer):

            result["score"] = min(
                result["score"],
                10
            )

            result["rating"] = _rating_from_score(
                result["score"]
            )

            result["feedback"] = (
                "The response does not contain a meaningful "
                "answer to the interview question."
            )

            result["strengths"] = []

            result["weaknesses"] = [
                "The response appears to be random "
                "or unintelligible text."
            ]

            result["missing_points"] = [
                "A direct answer to the interview question.",
                "Relevant explanation, reasoning or example."
            ]

            result["improvement_tips"] = [
                "Read the question carefully before answering.",
                "Give a clear sentence that directly addresses the question.",
                "Use a relevant example when appropriate."
            ]

            # Ensure a model answer is always shown, but keep Gemini's
            # original ideal_answer if it already provided one.
            if not result.get("ideal_answer", "").strip():

                result["ideal_answer"] = _generate_model_answer(
                    question,
                    interview_type or "Mixed"
                )

        print(
            "[InterviewBuddy AI] Answer evaluated successfully: "
            f"{result['score']}/100"
        )

        return result

    except Exception as error:

        print(
            "[InterviewBuddy AI] GEMINI EVALUATION FAILED"
        )

        print(
            f"[InterviewBuddy AI] Error: {error}"
        )

        print(
            "[InterviewBuddy AI] Using local answer evaluation."
        )

        return _fallback_answer_evaluation(
            question,
            answer,
            interview_type
        )


# ============================================================
# CLEAN GEMINI JSON RESPONSE
# ============================================================

def _clean_json_response(raw_text):

    raw_text = raw_text.strip()

    if raw_text.startswith("```json"):

        raw_text = raw_text[7:]

    elif raw_text.startswith("```"):

        raw_text = raw_text[3:]

    if raw_text.endswith("```"):

        raw_text = raw_text[:-3]

    return raw_text.strip()


# ============================================================
# RATING HELPER
# ============================================================

def _rating_from_score(score):

    if score >= 90:

        return "Excellent"

    elif score >= 80:

        return "Very Good"

    elif score >= 70:

        return "Good"

    elif score >= 60:

        return "Average"

    elif score >= 40:

        return "Needs Improvement"

    return "Poor"


# ============================================================
# LIST HELPER
# ============================================================

def _ensure_list(value):

    if isinstance(value, list):

        return [
            str(item).strip()
            for item in value
            if str(item).strip()
        ]

    if isinstance(value, str):

        if value.strip():

            return [
                value.strip()
            ]

    return []


# ============================================================
# ANSWER QUALITY HELPER
# ============================================================

def _looks_like_gibberish(answer):
    """
    Detect obvious random / meaningless input.

    Gemini remains the main evaluator.
    """

    answer = (
        answer or ""
    ).strip()

    if not answer:

        return True

    words = answer.split()

    # Very short random answers
    if len(words) <= 2:

        common_words = {
            "yes",
            "no",
            "maybe",
            "python",
            "java",
            "sql",
            "flask",
            "developer",
            "team",
            "project",
            "experience",
            "because",
            "i",
            "my",
            "we",
            "it",
            "to",
            "is"
        }

        normalized_words = {
            re.sub(
                r"[^a-zA-Z]",
                "",
                word
            ).lower()

            for word in words
        }

        if normalized_words.isdisjoint(
            common_words
        ):

            return True

    # Detect strings with almost no vowels.
    letters = re.sub(
        r"[^a-zA-Z]",
        "",
        answer.lower()
    )

    if len(letters) >= 8:

        vowels = sum(
            1
            for char in letters
            if char in "aeiou"
        )

        vowel_ratio = (
            vowels / len(letters)
        )

        if vowel_ratio < 0.15:

            return True

    # Long single-word random strings
    if (
        len(answer) >= 15
        and " " not in answer
    ):

        return True

    return False


# ============================================================
# FALLBACK QUESTION GENERATOR
# ============================================================
# [NOTE FOR BEGINNERS / STUDENTS]:
# If Gemini API key is missing or offline, this local generator creates
# high-quality, realistic interview questions tailored to the candidate's
# skills, role, and requested question count (e.g. 10, 15, 25).
# It also checks past questions to make sure nothing is repeated!
# ============================================================

def _generate_fallback_questions(
    role,
    skills,
    experience,
    interview_type,
    difficulty,
    num_questions=10,
    previous_questions=None,
    *,
    type_counts=None
):
    try:
        num_questions = int(num_questions)
        if num_questions < 1:
            num_questions = 10
    except (TypeError, ValueError):
        num_questions = 10

    if previous_questions is None:
        previous_questions = []

    seen = {_question_key(question) for question in previous_questions}
    if type_counts is None:
        type_counts = _question_type_counts(interview_type, num_questions)

    skill_list = [
        skill.strip()
        for skill in skills.split(",")
        if skill.strip()
    ]

    primary_skill = skill_list[0] if skill_list else "your core technology"

    # --------------------------------------------------------
    # TECHNOLOGY-SPECIFIC DEEP QUESTION CATALOGS
    # [NOTE FOR BEGINNERS / STUDENTS]:
    # Each technology has its own dedicated list of deep, realistic questions.
    # Python gets Python-specific questions (GIL, decorators, generators, asyncio),
    # Java gets Java-specific questions (JVM, GC, multithreading, Spring),
    # React gets React-specific questions (Virtual DOM, Fiber, hooks, SSR), etc.
    # We NEVER use shallow template questions like "What is X?"!
    # --------------------------------------------------------

    SPECIFIC_TECH_BANKS = {
        "python": [
            "How does the Python Global Interpreter Lock (GIL) affect CPU-bound vs I/O-bound multithreaded applications, and how can you achieve true parallelism?",
            "Explain the difference between Python generators and iterators. How does the 'yield' keyword enable memory-efficient processing of large datasets?",
            "How does Python manage memory internally through reference counting and the generational cyclic garbage collector?",
            "What are Python decorators, and how would you implement a custom decorator for measuring execution time or enforcing API authentication?",
            "Explain the dangerous trap of using mutable default arguments (e.g. def func(a=[])) in Python and how default arguments are evaluated at definition time.",
            "How does the asyncio event loop work in Python, and when would you choose async/await over multiprocessing or ThreadPoolExecutor?",
            "In Python web frameworks (Flask/Django), how do you prevent the N+1 query problem using query optimizations like select_related and prefetch_related?",
            "What are Python __slots__ and dataclasses, and how do they reduce object memory overhead in high-throughput applications?",
            "Explain the difference between deepcopy, shallow copy, and direct assignment in Python when handling nested dictionary and list structures.",
            "How do context managers work under the hood in Python (using __enter__ and __exit__), and how do you write a custom context manager for resource cleanup?",
            "Explain how Python handles method resolution order (MRO) using the C3 Linearization algorithm in multiple inheritance hierarchies.",
            "What is the difference between WSGI (Flask/Django) and ASGI (FastAPI) web server gateways, and why is ASGI superior for WebSockets and async requests?"
        ],
        "java": [
            "Explain the JVM memory architecture: what is stored in Heap, Stack, and Metaspace, and what specific scenarios trigger an OutOfMemoryError in each?",
            "How does the Java Garbage Collector operate (e.g. G1 GC vs ZGC), and what is the difference between Young Generation minor GC and Full GC?",
            "Explain the differences between 'volatile', 'synchronized', and 'ReentrantLock' in Java multithreaded concurrent programming.",
            "How does HashMap work internally in Java 8+, and how does it resolve hash collisions by converting linked list buckets to balanced Red-Black Trees?",
            "What is the difference between @Component, @Service, and @Repository in Spring Boot, and how does Spring manage Bean Scopes and @Transactional propagation?",
            "How do Java 8+ Streams achieve lazy evaluation, and what is the functional difference between map(), flatMap(), and filter()?",
            "Explain Java ClassLoaders (Bootstrap, Extension, Application) and how the Delegation Model prevents duplicate class loading and security breaches.",
            "How does CompletableFuture in Java enable non-blocking asynchronous pipeline chaining compared to traditional blocking Future.get()?",
            "What is the difference between Fail-Fast and Fail-Safe iterators in Java Collections Framework (e.g., ArrayList vs ConcurrentHashMap)?",
            "Explain how Java's thread pool executor (ExecutorService) manages core pool size, maximum pool size, and work queue rejection policies."
        ],
        "javascript": [
            "Explain the JavaScript Event Loop: walk through how the Call Stack, Microtask Queue (Promises), and Macrotask Queue (setTimeout) interact.",
            "What are JavaScript Closures, how do they preserve outer lexical scope, and how can careless closure references cause memory leaks?",
            "Explain the difference between Prototypal Inheritance via the prototype chain vs ES6 Classes under the hood in JavaScript.",
            "What is the difference between '==' (loose equality with type coercion) and '===' (strict equality), and how does Object.is() differ?",
            "Explain Debouncing vs Throttling in JavaScript. Describe a specific real-world UI scenario where each technique should be applied.",
            "How do JavaScript Web Workers enable background multi-threading without freezing or blocking the main browser UI rendering thread?",
            "What is Event Delegation in the DOM, and how does event bubbling and capturing allow efficient event handling on dynamic lists?",
            "Explain how JavaScript Promises handle error propagation with .catch() vs try/catch in async/await functions."
        ],
        "typescript": [
            "In TypeScript, what is the architectural difference between 'type' and 'interface', and when would you use declaration merging?",
            "Explain Discriminated (Tagged) Unions in TypeScript and how the compiler uses type narrowing to enforce type safety in complex state machines.",
            "How do TypeScript Generics with constraints (e.g. <T extends Record<string, any>>) enable reusable, type-safe API utility functions?",
            "What is the difference between 'any', 'unknown', and 'never' in TypeScript, and why is 'unknown' safer than 'any'?",
            "How do TypeScript Mapped Types and utility types like Partial<T>, Pick<T, K>, and Omit<T, K> transform existing interfaces dynamically?"
        ],
        "react": [
            "Explain React's Virtual DOM reconciliation algorithm and how the Fiber architecture enables interruptible, priority-based concurrent rendering.",
            "What causes stale closure bugs inside React useEffect and useCallback hooks, and how do dependency arrays and functional state updates resolve them?",
            "When should you use useMemo and useCallback in React, and what is the memory and performance overhead of over-optimizing components?",
            "Compare Server-Side Rendering (SSR), Static Site Generation (SSG), and Client-Side Rendering (CSR) in React / Next.js. When would you choose each?",
            "How does React Context differ from dedicated global state managers like Redux Toolkit or Zustand in terms of component re-render frequency?",
            "What is the difference between Controlled and Uncontrolled form components in React, and when would you use useRef over useState?",
            "Explain how React Error Boundaries catch runtime errors in the component tree and why they cannot catch errors inside async callbacks."
        ],
        "sql": [
            "How do B-Tree indexes work in relational databases (MySQL/PostgreSQL), and why is composite index column order critical for query performance?",
            "Explain the 4 ACID transaction isolation levels (Read Uncommitted, Read Committed, Repeatable Read, Serializable) and the anomalies each prevents.",
            "How do you inspect and optimize a slow query using 'EXPLAIN ANALYZE', and what indicators reveal inefficient full table scans vs index seeks?",
            "What is the difference between Database Sharding (Horizontal Partitioning) and Master-Replica Replication, and how do you prevent replication lag?",
            "Explain the difference between Optimistic Concurrency Control (version columns) and Pessimistic Locking (SELECT ... FOR UPDATE).",
            "When would you use a clustered index vs a non-clustered index, and how does table fragmentation affect disk I/O operations?",
            "Explain the difference between INNER JOIN, LEFT OUTER JOIN, and FULL OUTER JOIN, and how NULL values affect aggregate functions like COUNT() and AVG()."
        ],
        "docker": [
            "How do Docker multi-stage builds drastically reduce container image size and eliminate build-time compilation dependencies from production?",
            "Explain how Linux Kernel namespaces (PID, NET, MNT) and cgroups isolate processes and limit resource consumption in Docker containers.",
            "What is the difference between CMD and ENTRYPOINT in a Dockerfile, and how do you design container images that accept runtime CLI arguments?",
            "How does Docker image layer caching work, and how should you order Dockerfile instructions to maximize build cache reuse?",
            "Explain how Docker bridge, host, and overlay networks differ and how containers communicate securely across multiple host machines."
        ],
        "kubernetes": [
            "Explain the lifecycle of a Kubernetes Pod, the difference between Liveness, Readiness, and Startup probes, and how kubelet responds to probe failures.",
            "What is the architectural difference between a Kubernetes Deployment, StatefulSet, and DaemonSet, and when would you use each?",
            "How do Kubernetes ClusterIP, NodePort, and Ingress controllers route incoming HTTP/HTTPS traffic to internal microservice endpoints?",
            "Explain how the Kubernetes Horizontal Pod Autoscaler (HPA) scales pods based on CPU/memory metrics and custom Prometheus metrics.",
            "How do PersistentVolumes (PV), PersistentVolumeClaims (PVC), and StorageClasses provide decoupled state storage in Kubernetes clusters?"
        ],
        "c++": [
            "Explain RAII (Resource Acquisition Is Initialization) in C++ and how smart pointers (unique_ptr, shared_ptr, weak_ptr) prevent memory leaks.",
            "What are Move Semantics and Rvalue References (&&) in modern C++ (C++11+), and how does std::move eliminate deep copy overhead?",
            "How does the virtual method table (vtable) and vptr pointer implement dynamic runtime polymorphism in C++ inheritance?",
            "Explain undefined behavior, memory alignment, and buffer overflows in C++, and what diagnostic tools (AddressSanitizer, Valgrind) you use to detect them.",
            "What is the difference between stack memory allocation and heap memory allocation in C++, and how do memory fragmentation issues arise?"
        ],
        "dsa": [
            "How would you design and implement an LRU (Least Recently Used) Cache with O(1) get() and O(1) put() time complexity using a Hash Map and Doubly Linked List?",
            "Explain the difference between Breadth-First Search (BFS) and Dijkstra's algorithm for shortest paths. In what condition does Dijkstra fail?",
            "What is the difference between dynamic programming memoization (top-down) and tabulation (bottom-up), and how do you optimize space complexity?",
            "Explain how balanced binary search trees (like AVL trees or Red-Black trees) maintain O(log n) search, insertion, and deletion guarantees.",
            "How do you detect and find the starting node of a cycle in a singly linked list using Floyd's Cycle Detection (Tortoise and Hare) algorithm?"
        ],
        "system_design": [
            "How would you design a distributed, high-throughput Rate Limiter using algorithms like Token Bucket, Leaky Bucket, or Redis Sliding Window?",
            "Explain the CAP Theorem (Consistency, Availability, Partition Tolerance) and how you evaluate trade-offs between CP and AP distributed databases.",
            "How do you implement a distributed caching strategy with Redis (Cache-Aside, Write-Through, Write-Back), and how do you handle cache stampedes and thundering herds?",
            "Compare message brokers: what are the architectural and delivery semantic differences between Apache Kafka (log-based) and RabbitMQ (queue-based)?",
            "How do you ensure data consistency and idempotency across distributed microservices using the Saga Pattern and Outbox Pattern?"
        ]
    }

    # --------------------------------------------------------
    # Identify relevant technology question pools for candidate
    # --------------------------------------------------------
    matched_tech_questions = []

    skills_text_clean = " ".join(skill_list).lower()

    for key, q_list in SPECIFIC_TECH_BANKS.items():
        if key in skills_text_clean or key in role.lower():
            matched_tech_questions.extend(q_list)

    # If no exact key matched, search individual skills
    if not matched_tech_questions:
        for skill in skill_list:
            s_lower = skill.lower().strip()
            if "py" in s_lower:
                matched_tech_questions.extend(SPECIFIC_TECH_BANKS["python"])
            elif "jav" in s_lower or "spring" in s_lower:
                matched_tech_questions.extend(SPECIFIC_TECH_BANKS["java"])
            elif "react" in s_lower or "next" in s_lower:
                matched_tech_questions.extend(SPECIFIC_TECH_BANKS["react"])
            elif "script" in s_lower or "node" in s_lower or "js" in s_lower:
                matched_tech_questions.extend(SPECIFIC_TECH_BANKS["javascript"])
            elif "sql" in s_lower or "db" in s_lower or "postgres" in s_lower or "mongo" in s_lower:
                matched_tech_questions.extend(SPECIFIC_TECH_BANKS["sql"])
            elif "dock" in s_lower or "k8s" in s_lower or "kub" in s_lower or "cloud" in s_lower or "aws" in s_lower:
                matched_tech_questions.extend(SPECIFIC_TECH_BANKS["docker"])
                matched_tech_questions.extend(SPECIFIC_TECH_BANKS["kubernetes"])
            elif "c++" in s_lower or "cpp" in s_lower:
                matched_tech_questions.extend(SPECIFIC_TECH_BANKS["c++"])
            elif "dsa" in s_lower or "algo" in s_lower or "structure" in s_lower:
                matched_tech_questions.extend(SPECIFIC_TECH_BANKS["dsa"])

    # Fallback to general system design + primary skill if still empty
    if not matched_tech_questions:
        matched_tech_questions = [
            f"How do you structure code architecture, error handling, and unit testing when building applications in {primary_skill}?",
            f"What are the major performance pitfalls and memory optimization considerations when scaling systems in {primary_skill}?",
            f"How do you design secure, scalable RESTful APIs connecting {primary_skill} with external databases and third-party services?",
            f"Describe how you systematically debug and profile severe memory leaks and CPU spikes in a {primary_skill} production environment.",
            f"How do you implement continuous integration, automated testing, and zero-downtime deployment pipelines for {skills} applications?"
        ] + SPECIFIC_TECH_BANKS["system_design"]

    # --------------------------------------------------------
    # Rich Behavioral Question Bank (STAR method)
    # --------------------------------------------------------
    behavioral_pool = [
        f"Why are you passionate about working as a {role}, and what engineering accomplishments are you most proud of?",
        "Describe a complex technical challenge you faced in a recent project. Walk me through how you diagnosed and resolved it.",
        "Tell me about a time you received critical constructive feedback on your code or architecture. How did you incorporate it?",
        "Describe a situation where you had a strong technical disagreement with a teammate or lead. How did you reach a consensus?",
        "How do you prioritize competing deadlines and changing product requirements during an active sprint cycle?",
        "Tell me about a time a deployment failed or a severe bug reached production. What was your immediate response and post-mortem learning?",
        "Describe a scenario where you had to explain a complex technical trade-off to a non-technical stakeholder or product manager.",
        "How do you continuously upskill and evaluate emerging engineering tools and frameworks in the software industry?",
        "Tell me about a project where you had to collaborate closely with cross-functional team members (design, QA, DevOps).",
        "Describe a situation where a project fell behind schedule. What proactive steps did you take to deliver the core functionality?"
    ]

    # --------------------------------------------------------
    # Rich Situational Question Bank (High-Pressure Production Scenarios)
    # --------------------------------------------------------
    situational_pool = [
        f"You join a team as a {role} and discover critical legacy code in {primary_skill} with zero automated tests and missing documentation. What is your 30-day action plan?",
        f"A critical production outage occurs in an application built with {primary_skill}. Walk me through how you triage, isolate, communicate, and resolve it.",
        f"Your product manager requests an urgent feature delivery using {skills}. How do you balance rapid delivery without accumulating unmanageable technical debt?",
        f"A core microservice in production is consuming 100% CPU and latency is spiking. What is your step-by-step diagnostic workflow?",
        "You discover a critical security vulnerability 2 hours before a major production release. What immediate decisions and escalations do you make?",
        "A third-party external API that your system relies on starts intermittently failing with 500 errors. How do you re-architect for fault tolerance?",
        "Two senior engineers strongly disagree on the database schema and indexing strategy for a new high-scale service. How do you guide the decision?",
        "Users report that application response times degrade severely during peak morning traffic. How do you isolate whether the bottleneck is network, DB, or code?",
        "You are tasked with migrating a monolithic database to modern distributed cloud infrastructure with zero downtime. How do you plan the migration?",
        "A staging deployment accidentally corrupts shared configuration data. How do you assist the team in recovering and preventing future incidents?"
    ]

    # Separate scenarios and competencies expand each pool beyond the 40-question
    # history window plus the 30-question maximum without recycling old questions.
    contexts = (
        "a background job processing uploaded files",
        "an API that updates customer preferences",
        "a dashboard that aggregates live metrics",
        "a service that distributes notifications",
        "a nightly reconciliation process",
        "an import pipeline for third-party data",
        "a tool for bulk editing records",
        "a service that synchronizes offline edits",
        "a system that generates scheduled reports",
        "a search service that rebuilds its index",
        "a queue that runs scheduled maintenance",
        "a service that exports audit records",
    )
    probes = {
        "Technical": (
            "How would you bound memory use as the data volume grows?",
            "How would you make retrying a partial failure safe?",
            "How would you detect and prevent concurrent changes from losing data?",
            "How would you load-test it and identify which layer limits throughput?",
            "Which failures would you simulate in integration tests, and what would you assert?",
            "How would you evolve its input format while older clients are still active?",
        ),
        "Behavioral": (
            "How did you make an unclear requirement testable?",
            "What did you do when a teammate challenged your approach?",
            "How did you adapt when a dependency delayed delivery?",
            "How did you recognize that your original estimate was wrong and communicate the impact?",
            "How did you help someone else take ownership of part of the work?",
            "What did you change after feedback from the people using it?",
        ),
        "Situational": (
            "It starts processing the same work twice. What would you contain first and how would you verify recovery?",
            "A critical dependency is unavailable and the backlog is rising. Which work would you defer and what would you tell stakeholders?",
            "The release appears healthy in staging but fails for one customer segment. How would you decide whether to roll back?",
            "The error rate rises after a configuration change, but reverting may cause data loss. How would you make the recovery decision?",
            "The primary on-call engineer is unavailable and alerts disagree. How would you assign roles and establish the facts?",
            "An urgent migration must start before you have complete monitoring coverage. What would you require before proceeding?",
        ),
    }
    stems = {
        "Technical": f"You are building {{context}} using {primary_skill}.",
        "Behavioral": "Tell me about a time you worked on something like {context}.",
        "Situational": "Your team supports {context}.",
    }
    pools = {
        "Technical": matched_tech_questions + SPECIFIC_TECH_BANKS["system_design"],
        "Behavioral": behavioral_pool,
        "Situational": situational_pool,
    }

    selected = {}
    for kind, count in type_counts.items():
        if not count:
            continue
        kind_probes = probes[kind]
        candidates = pools[kind] + [
            f"{stems[kind].format(context=context)} {kind_probes[(offset + index) % len(kind_probes)]}"
            for offset in range(len(kind_probes))
            for index, context in enumerate(contexts)
        ]
        selected[kind] = []
        for question in candidates:
            key = _question_key(question)
            if key in seen:
                continue
            seen.add(key)
            selected[kind].append({"question": question, "type": kind, "difficulty": difficulty})
            if len(selected[kind]) == count:
                break

    return [
        questions[index]
        for index in range(max(type_counts.values(), default=0))
        for questions in selected.values()
        if index < len(questions)
    ]



# ============================================================
# FALLBACK ANSWER EVALUATOR
# ============================================================

def _generate_model_answer(question, interview_type="Mixed", role="", skills="", experience=""):
    """
    Generate a structured, topic-aware model answer based on role, skills,
    experience level, interview type, and question content.
    """

    question_lower = (question or "").lower()
    role_val = role or "Software Developer"
    skills_val = skills or "Software Engineering"
    exp_level = (experience or "Mixed").lower()
    tech_terms = extract_key_concepts(question or "")

    if interview_type == "Behavioral":
        return _generate_behavioral_model_answer(question, role_val, exp_level)
    if interview_type == "Situational":
        return _generate_situational_model_answer(question, role_val, exp_level)

    if any(term in question_lower for term in ["python", "gil", "generator", "decorator", "asyncio", "memory", "yield", "context manager", "mro", "wsgi", "asgi", "slots", "dataclass", "deepcopy", "shallow copy", "mutable default"]):
        return _generate_python_model_answer(tech_terms, exp_level)

    if any(term in question_lower for term in ["java", "jvm", "garbage", "spring", "thread", "hashmap", "volatile", "synchronized", "completablefuture", "classloader", "stream", "fail-fast", "executor"]):
        return _generate_java_model_answer(tech_terms, exp_level)

    if any(term in question_lower for term in ["docker", "kubernetes", "aws", "cloud", "devops", "ci/cd", "continuous integration", "zero-downtime", "zero downtime", "multi-stage", "namespace", "cgroup", "cmd", "entrypoint", "layer", "network", "pod", "deployment", "statefulset", "ingress", "hpa", "persistentvolume"]):
        return _generate_devops_model_answer(tech_terms, exp_level)

    if any(term in question_lower for term in ["javascript", "react", "node", "typescript", "html", "css", "event loop", "closure", "prototypal", "debounce", "throttle", "web worker", "event delegation", "promise"]):
        return _generate_web_model_answer(tech_terms, question_lower, exp_level)

    if any(term in question_lower for term in ["sql", "database", "index", "acid", "query", "postgres", "mysql", "b-tree", "sharding", "replication", "optimistic", "pessimistic", "clustered", "join", "explain"]):
        return _generate_sql_model_answer(tech_terms, exp_level)

    if any(term in question_lower for term in ["system design", "scalability", "microservice", "load balancer", "cache", "rate limiter", "cap theorem", "redis", "kafka", "rabbitmq", "saga", "outbox"]):
        return _generate_system_design_model_answer(tech_terms, exp_level)

    if any(term in question_lower for term in ["algorithm", "data structure", "dsa", "o(n)", "big o", "sorting", "searching", "lru", "dijkstra", "dynamic programming", "avl", "red-black", "floyd", "cycle"]):
        return _generate_dsa_model_answer(tech_terms, exp_level)

    if interview_type == "Mixed" and any(term in question_lower for term in ["passionate", "accomplishment", "proud", "challenge", "feedback", "disagreement", "prioritize", "deadline", "deployment failed", "bug", "production", "explain", "non-technical", "upskill", "collaborate", "cross-functional", "fell behind"]):
        return _generate_behavioral_model_answer(question, role_val, exp_level)

    if interview_type == "Mixed" and any(term in question_lower for term in ["legacy code", "outage", "urgent feature", "technical debt", "cpu", "latency", "security vulnerability", "third-party", "api", "500 error", "fault tolerance", "database schema", "indexing", "peak traffic", "migrate", "monolithic", "staging", "corrupt", "configuration"]):
        return _generate_situational_model_answer(question, role_val, exp_level)

    return _generate_general_model_answer(question, role_val, skills_val, interview_type)


def extract_key_concepts(question):
    """Extract key technical concepts from question text."""
    question_lower = question.lower()
    concepts = []

    concept_keywords = {
        "gil": "Global Interpreter Lock", "generator": "Python Generator", "asyncio": "AsyncIO",
        "decorator": "Decorator", "jvm": "JVM Memory Model", "garbage": "Garbage Collection",
        "spring": "Spring Framework", "thread": "Multithreading", "react": "React",
        "component": "Component", "hook": "React Hook", "sql": "SQL Query",
        "index": "Database Index", "acid": "ACID Properties", "docker": "Docker Container",
        "kubernetes": "Kubernetes Pod", "microservice": "Microservice Architecture",
        "cache": "Caching Strategy", "load balancer": "Load Balancer",
        "api": "REST API", "authentication": "Authentication", "security": "Security"
    }

    for keyword, concept in concept_keywords.items():
        if keyword in question_lower:
            concepts.append(concept)

    return concepts[:5] if concepts else ["technical concept"]


def _generate_python_model_answer(tech_terms, exp_level):
    """Generate Python-specific model answer."""
    term_context = f"Specifically regarding {', '.join(tech_terms[:3])}" if tech_terms else "Focus on Python"

    base = f"{term_context}:\n\n"
    base += "1. **Direct Answer**: Clearly state what is being asked\n"
    base += "2. **Technical Explanation**: Explain the underlying Python mechanism\n"
    base += "3. **Code Example**: Provide a concise code snippet\n"
    base += "4. **Use Case**: Describe when to use this in production\n"
    base += "5. **Best Practices**: Mention any important considerations\n"

    if exp_level in ["senior", "mid level"]:
        base += "\n**Advanced considerations**: Discuss performance implications, memory usage, and scalability."

    return base


def _generate_java_model_answer(tech_terms, exp_level):
    """Generate Java-specific model answer."""
    term_context = f"Specifically regarding {', '.join(tech_terms[:3])}" if tech_terms else "Focus on Java"

    base = f"{term_context}:\n\n"
    base += "1. **Direct Answer**: Clearly state the answer\n"
    base += "2. **JVM/Architecture**: Explain JVM-level behavior if relevant\n"
    base += "3. **Code Example**: Provide Java code example\n"
    base += "4. **Best Practices**: Industry-standard practices\n"
    base += "5. **Performance**: Mention any performance implications\n"

    if exp_level in ["senior", "mid level"]:
        base += "\n**Senior-level**: Discuss JVM tuning, concurrency patterns, and design patterns."

    return base


def _generate_web_model_answer(tech_terms, question_lower, exp_level):
    """Generate web/JS specific model answer."""
    term_context = f"Specifically regarding {', '.join(tech_terms[:3])}" if tech_terms else "Focus on Web Technologies"

    base = f"{term_context}:\n\n"
    base += "1. **Direct Answer**: Address the core question directly\n"
    base += "2. **How It Works**: Explain the underlying mechanism\n"
    base += "3. **Code Example**: Provide relevant code example\n"
    base += "4. **Browser/Node Behavior**: Mention relevant runtime behavior\n"
    base += "5. **Practical Tips**: Include real-world usage tips\n"

    if exp_level in ["senior", "mid level"]:
        base += "\n**Advanced**: Discuss optimization, security considerations, and browser compatibility."

    return base


def _generate_sql_model_answer(tech_terms, exp_level):
    """Generate SQL/database model answer."""
    term_context = f"Specifically regarding {', '.join(tech_terms[:3])}" if tech_terms else "Focus on Databases"

    base = f"{term_context}:\n\n"
    base += "1. **Direct Answer**: State the answer clearly\n"
    base += "2. **SQL Syntax**: Provide relevant SQL query/example\n"
    base += "3. **Index/Performance**: Discuss indexing and query optimization\n"
    base += "4. **ACID Properties**: Mention transaction considerations if relevant\n"
    base += "5. **Best Practices**: Schema design and optimization tips\n"

    if exp_level in ["senior", "mid level"]:
        base += "\n**Advanced**: Cover sharding, replication, and distributed database concepts."

    return base


def _generate_devops_model_answer(tech_terms, exp_level):
    """Generate DevOps/cloud model answer."""
    term_context = f"Specifically regarding {', '.join(tech_terms[:3])}" if tech_terms else "Focus on DevOps"

    base = f"{term_context}:\n\n"
    base += "1. **Direct Answer**: Address the core DevOps concept\n"
    base += "2. **Architecture**: Explain the architecture/components\n"
    base += "3. **Configuration**: Show configuration example if relevant\n"
    base += "4. **CI/CD Pipeline**: Mention relevant pipeline stages\n"
    base += "5. **Monitoring/Security**: Include monitoring and security practices\n"

    if exp_level in ["senior", "mid level"]:
        base += "\n**Advanced**: Cover multi-region deployments, chaos engineering, and cost optimization."

    return base


def _generate_system_design_model_answer(tech_terms, exp_level):
    """Generate system design model answer."""
    base = "System Design Answer:\n\n"
    base += "1. **Requirements**: Define functional and non-functional requirements\n"
    base += "2. **High-Level Design**: Draw architecture overview\n"
    base += "3. **Components**: Break down into key services/components\n"
    base += "4. **Data Model**: Design database schema\n"
    base += "5. **API Design**: Define key API endpoints\n"
    base += "6. **Scalability**: Address load balancing, caching, and partitioning\n"
    base += "7. **Trade-offs**: Discuss design decisions and alternatives\n"

    return base


def _generate_dsa_model_answer(tech_terms, exp_level):
    """Generate DSA/algorithm model answer."""
    base = "Algorithm/Data Structure Answer:\n\n"
    base += "1. **Problem Statement**: Restate the problem clearly\n"
    base += "2. **Approach**: Describe your solution approach\n"
    base += "3. **Time Complexity**: O() analysis\n"
    base += "4. **Space Complexity**: Memory analysis\n"
    base += "5. **Code Example**: Provide implementation\n"
    base += "6. **Edge Cases**: Mention any edge cases handled\n"
    base += "7. **Optimization**: Discuss any possible optimizations\n"

    return base


def _generate_behavioral_model_answer(question, role, exp_level):
    """Generate behavioral model answer."""
    base = "Behavioral Answer (STAR Method):\n\n"
    base += "**Situation**: Briefly describe the context\n"
    base += "**Task**: What needed to be accomplished\n"
    base += "**Action**: What YOU specifically did\n"
    base += "**Result**: Measurable outcome with metrics\n\n"
    base += f"Example for a {role} role:\n"
    base += "- Describe a specific project or challenge\n"
    base += "- Focus on your individual contribution\n"
    base += "- Quantify results where possible\n"

    return base


def _generate_situational_model_answer(question, role, exp_level):
    """Generate situational model answer."""
    base = "Situational Answer:\n\n"
    base += "**1. Assess**: Quickly evaluate the situation\n"
    base += "**2. Prioritize**: Identify critical tasks\n"
    base += "**3. Act**: Take structured, reasoned actions\n"
    base += "**4. Communicate**: Keep stakeholders informed\n"
    base += "**5. Follow Up**: Verify resolution\n\n"
    base += f"As a {role}, focus on:\n"
    base += "- Technical decision-making\n"
    base += "- Team coordination\n"
    base += "- Risk assessment\n"

    return base


def _generate_general_model_answer(question, role, skills, interview_type):
    """Generate general model answer."""
    base = f"Model Answer for {interview_type} Interview:\n\n"
    base += f"**Role Context**: {role}\n"
    base += f"**Skills Focus**: {skills}\n\n"
    base += "1. **Direct Answer**: Answer the question directly and clearly\n"
    base += "2. **Explanation**: Provide relevant context and reasoning\n"
    base += "3. **Example**: Include a concrete example when applicable\n"
    base += "4. **Best Practices**: Mention industry-standard practices\n"
    base += "5. **Conclusion**: Summarize key points\n"

    return base


def _fallback_answer_evaluation(
    question,
    answer,
    interview_type="Mixed"
):
    """
    Local evaluator used only when Gemini is unavailable.

    Always generates a suitable model answer so users can see
    what a strong response looks like.
    """

    answer = (
        answer or ""
    ).strip()

    question = (
        question or ""
    ).strip()

    # --------------------------------------------------------
    # Generate Model Answer based on interview type & question
    # --------------------------------------------------------

    model_answer = _generate_model_answer(question, interview_type)

    # --------------------------------------------------------
    # No Answer
    # --------------------------------------------------------

    if not answer:

        return {

            "score": 0,

            "rating": "No Answer",

            "feedback":
                "No answer was submitted.",

            "strengths": [],

            "weaknesses": [
                "No answer was provided."
            ],

            "missing_points": [
                "A complete and relevant answer was required."
            ],

            "improvement_tips": [
                "Answer the question directly.",
                "Explain your reasoning clearly."
            ],

            "ideal_answer":
                model_answer
        }

    # --------------------------------------------------------
    # Gibberish
    # --------------------------------------------------------

    if _looks_like_gibberish(answer):

        return {

            "score": 5,

            "rating": "Poor",

            "feedback":
                "The response does not contain a meaningful "
                "answer to the interview question.",

            "strengths": [],

            "weaknesses": [
                "The response appears to be random "
                "or unintelligible."
            ],

            "missing_points": [
                "A direct response to the question.",
                "Relevant explanation or reasoning."
            ],

            "improvement_tips": [
                "Read the question carefully.",
                "Answer in complete, meaningful sentences.",
                "Use a relevant example when the question "
                "asks about experience."
            ],

            "ideal_answer":
                model_answer
        }

    stop_words = {
        "about", "after", "before", "could", "does", "from", "have", "into",
        "that", "their", "there", "these", "this", "those", "what", "when",
        "where", "which", "with", "would", "your", "will", "they", "them",
        "then", "were", "been", "also", "each", "using", "rather", "through",
    }
    question_terms = {
        word for word in re.findall(r"[a-z]{4,}", question.lower())
        if word not in stop_words
    }
    answer_tokens = re.findall(r"[a-z]{4,}", answer.lower())
    answer_terms = set(answer_tokens) - stop_words
    shared_terms = question_terms & answer_terms
    distinct_detail = answer_terms - question_terms
    has_reasoning = bool(re.search(
        r"\b(because|therefore|since|allows|prevents|reduces|ensures|"
        r"first|next|finally|result|measured|verified)\b",
        answer.lower()
    ))

    if not shared_terms:
        score = 20
        feedback = "The response does not address the main terms in this question."
    elif len(answer_terms) < 4 or len(answer_terms) * 3 < len(answer_tokens):
        score = 30
        feedback = "The response repeats terms without explaining the approach."
    else:
        coverage = min(len(shared_terms), 4) * 8
        detail = min(len(distinct_detail), 6) * 4
        score = min(80, 20 + coverage + detail + (8 if has_reasoning else 0))
        feedback = (
            "The response addresses the question with relevant details. "
            "Check the model answer for technical accuracy and missing points."
        )

    # --------------------------------------------------------
    # Interview-Type Specific Feedback
    # --------------------------------------------------------

    type_name = (
        interview_type or "Mixed"
    ).strip()

    if type_name == "Behavioral":

        missing = [

            "A specific personal example or situation.",

            "The candidate's own actions and the result, "
            "when applicable."
        ]

        tips = [

            "Use a real project, internship or academic example.",

            "Explain what YOU did rather than only describing "
            "the situation.",

            "Use STAR structure when the question asks about "
            "a past experience."
        ]

    elif type_name == "Situational":

        missing = [

            "A clear action plan for the situation.",

            "Reasoning behind the proposed decision."
        ]

        tips = [

            "Explain what you would do first and why.",

            "Describe how you would communicate with the team.",

            "Mention how you would verify that the problem "
            "was resolved."
        ]

    elif type_name == "Technical":

        missing = [

            "Technical explanation or reasoning.",

            "A practical example or implementation detail."
        ]

        tips = [

            "Explain the technical concept accurately.",

            "Include a practical example or use case.",

            "Describe your reasoning and trade-offs where relevant."
        ]

    else:

        missing = [

            "More direct explanation of the answer.",

            "A relevant example or reasoning."
        ]

        tips = [

            "Answer the exact question first.",

            "Explain your reasoning clearly.",

            "Add a relevant example when appropriate."
        ]

    return {

        "score":
            score,

        "rating":
            _rating_from_score(score),

        "feedback":
            feedback,

        "strengths": [
            "The response contains understandable content."
        ],

        "weaknesses": [
            "Detailed Gemini evaluation was unavailable."
        ],

        "missing_points":
            missing,

        "improvement_tips":
            tips,

        "ideal_answer":
            _generate_model_answer(question, interview_type)
    }
