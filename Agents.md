# InterviewBuddy — AI Agents Specification

This document details the architecture, responsibilities, prompt engineering pipelines, and fail-safe designs for the AI agents that power the **InterviewBuddy** platform.

---

## 1. Agent Ecosystem Overview

InterviewBuddy employs a multi-agent specialized pipeline to simulate real-world technical and behavioral hiring loops:

```mermaid
flowchart TD
    Candidate([Candidate / User]) -->|1. Configures Role, Skills, Count| SkillGuard[Agent: Skill & Input Guard]
    SkillGuard -->|Validated Tech Stack| QGenAgent[Agent: Technical Question Generator]
    DB[(SQLite Past Questions Buffer)] -->|Historical Question Context| QGenAgent
    QGenAgent -->|Fresh Structured Questions| InterviewRunner[Interview Session Orchestrator]
    Candidate -->|Submits Spoken/Typed Answer| EvalAgent[Agent: Answer Evaluator & Judge]
    EvalAgent -->|Score, Strengths, Weaknesses, Tips, Ideal Answer| ReportEngine[Report & Persistence Engine]
    ReportEngine -->|Saves Session & Evaluations| DB
    ReportEngine -->|Visual Scorecard & Feedback| Candidate
```

---

## 2. Agent 1: Skill & Input Guard Agent

### Primary Role
Validates candidate-entered skills and technologies before prompting large language models. Prevents non-technical terms, prompt-stuffing attempts, or arbitrary text from degrading interview quality.

### Responsibilities
1. **Tokenization & Extraction**: Normalizes input strings by splitting across multiple delimiters (`,`, `;`, `|`, `/`, `+`, `\n`).
2. **Whitelist Boundary Matching**: Evaluates tokens against a taxonomy of over 100+ recognized software engineering keywords (languages, frameworks, databases, cloud, DevOps, algorithms, architectures).
3. **Regex Word-Boundary Disambiguation**: Accurately recognizes single-letter and symbol-heavy languages (e.g., `C`, `R`, `C++`, `C#`, `.NET`, `Go`).
4. **Rejection & Guidance**: Returns descriptive error feedback when non-technical skills (e.g., *cooking*, *sales*, *dancing*) are entered.

### Contract
* **Input**: `skills_input: str`
* **Output**: `(is_valid: bool, matched_skills: list[str], error_message: str | None)`

---

## 3. Agent 2: Technical Question Generator Agent

### Primary Role
Simulates a Staff Software Engineer / Hiring Manager who crafts deep, realistic, and non-generic interview questions customized to the candidate's exact profile.

### Responsibilities
1. **Depth Calibration**: Completely avoids textbook definition queries (e.g., *"What is Python?"*). Focuses on memory models, concurrency, internals, trade-offs, and failure recovery.
2. **Technology Specialization**:
   * **Python**: Global Interpreter Lock (GIL), generators, decorators, memory management & GC, `asyncio`, WSGI vs ASGI, ORM N+1 optimization.
   * **Java**: JVM Heap/Metaspace, GC algorithms (G1 vs ZGC), multithreading (`volatile`, `synchronized`, `CompletableFuture`), Spring bean scopes.
   * **JavaScript / TypeScript**: Event loop phases (micro vs macrotasks), closures & memory leaks, prototypes vs classes, discriminated unions, Web Workers.
   * **React**: Virtual DOM reconciliation, Fiber architecture, stale closures in hooks, SSR vs CSR, state management re-render overhead.
   * **Databases & SQL**: B-Tree vs Hash indexes, ACID transaction isolation levels, `EXPLAIN ANALYZE`, sharding vs replication, connection pooling.
   * **DevOps / Cloud / Docker**: Multi-stage builds, Linux namespaces/cgroups, Kubernetes Pod lifecycle, CI/CD layer caching, zero-downtime rollouts.
   * **System Design & Algorithms**: LRU cache design, rate limiting algorithms, CAP theorem trade-offs, Saga distributed transaction patterns.
3. **Anti-Repetition Grounding**:
   * Reads up to the last 40 questions previously answered by the candidate from SQLite.
   * Injects them into the prompt's exclusion clause:
     ```text
     CRITICAL ANTI-REPETITION RULE:
     The candidate has already answered the above questions in previous practice sessions.
     You MUST NOT repeat, rephrase, or ask questions that are conceptually identical.
     ```
4. **Interview-Type Composition**:
   * **Technical**: 100% architectural mechanisms, internals, and trade-offs.
   * **Behavioral**: STAR-format questions covering constructive criticism, production incidents, leadership, and conflict resolution.
   * **Situational**: High-pressure production outages, legacy system refactoring, and security disclosure trade-offs.
   * **Mixed**: 60% Technical, 20% Behavioral, 20% Situational.

### Fail-Safe Fallback
If the Gemini API key is missing, network is unavailable, or quota is exhausted, the Question Generator Agent automatically hands over execution to an internal **Local Expert Question Bank**, guaranteeing zero downtime.

---

## 4. Agent 3: Answer Evaluator & Grading Judge Agent

### Primary Role
Acts as a strict yet constructive interview evaluator who critiques candidate answers based on factual substance rather than superficial answer length.

### Evaluation Criteria
1. **Substantive Judgment**:
   * Evaluates conceptual accuracy, technical precision, and realistic application.
   * Does not reward empty length or boilerplate answers.
   * Short, crisp, and accurate answers score high.
2. **Anti-Gibberish & Safety Detection**:
   * Employs heuristic pre-checks (`_looks_like_gibberish`) detecting keyboard smashing, absence of vowels, or random words.
   * Caps meaningless inputs between 0–10 marks.
3. **Domain-Specific Scoring**:
   * **Technical**: Judged on correctness, problem-solving, real-world constraints, and completeness.
   * **Behavioral**: Judged on STAR structure (Situation, Task, Action, Result), personal ownership, and reflection.
   * **Situational**: Judged on diagnostic triage, decision reasoning, and stakeholder communication.

### Standardized Schema Output
```json
{
  "score": 85,
  "rating": "Very Good",
  "feedback": "Clear explanation of B-Tree indexing and composite index ordering.",
  "strengths": [
    "Correctly explained index seek vs scan",
    "Understood left-to-right composite index rule"
  ],
  "weaknesses": [
    "Did not mention impact of high index count on write (INSERT/UPDATE) throughput"
  ],
  "missing_points": [
    "Write amplification and disk maintenance trade-offs"
  ],
  "improvement_tips": [
    "Always discuss write performance when proposing new database indexes"
  ],
  "ideal_answer": "A strong answer mentions that B-Tree indexes provide O(log n) lookups and that composite indexes must match query predicates from left to right..."
}
```

---

## 5. Agent Orchestration & Session State Lifecycle

```mermaid
sequenceDiagram
    autonumber
    actor Candidate
    participant Router as Flask Router
    participant Session as Cookie Session (zlib)
    participant QGen as Question Generator Agent
    participant Eval as Answer Evaluator Agent
    participant DB as SQLite Database

    Candidate->>Router: POST /interview/setup (role, skills, count)
    Router->>DB: get_user_past_questions(user_id)
    DB-->>Router: List of 40 past questions
    Router->>QGen: generate_questions(role, skills, count, past_questions)
    QGen-->>Router: JSON List of N unique questions
    Router->>Session: Store interview configuration & question set
    Router-->>Candidate: Redirect to /interview (Question 1)

    loop For each question 1..N
        Candidate->>Router: POST /interview (answer)
        Router->>Eval: evaluate_answer(role, question, answer)
        Eval-->>Router: Evaluation JSON (score, feedback, ideal_answer)
        Router->>Session: Append answer & evaluation, increment current_question
        Router-->>Candidate: Load Next Question (or complete redirect)
    end

    Candidate->>Router: GET /interview/complete
    Router->>DB: save_interview(user_id, session_data)
    DB-->>Router: interview_id
    Router-->>Candidate: Render Complete Report Card
```

---

## 6. Future Agent Roadmap

1. **Live Code Execution Agent**: A sandboxed Python/JS execution agent that tests candidate code snippets against automated test cases during coding rounds.
2. **Real-Time Voice Interlocutor Agent**: Direct integration with Gemini 2.0 Multimodal Live API via WebSockets for bidirectional voice dialogue and natural interruptions.
3. **Resume Parsing Agent**: Automatic extraction of candidate technical skills, roles, and past projects directly from uploaded PDF resumes.
