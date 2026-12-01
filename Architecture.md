# InterviewBuddy — System Architecture & Design

This document details the architectural design, component layers, data structures, and lifecycle workflows of the **InterviewBuddy** application.

---

## 1. High-Level Architecture Overview

InterviewBuddy follows a modular, lightweight **Model-View-Controller (MVC)** architectural pattern optimized for high responsiveness, zero client-side setup, and resilience against external API outages.

```mermaid
graph TB
    subgraph ClientLayer ["Client / Presentation Layer (Browser)"]
        UI_Home["Landing & Auth UI"]
        UI_Dash["Dashboard & History UI"]
        UI_Setup["Interview Setup UI"]
        UI_Room["Interactive Interview Room<br/>• Web Speech API (STT)<br/>• MediaRecorder (Audio)"]
        UI_Report["Final Evaluation Report"]
    end

    subgraph AppLayer ["Application & Controller Layer (Flask 3.x)"]
        Router["app.py (Flask HTTP Router)"]
        AuthHandler["Authentication & Session Manager"]
        StateManager["Interview State Machine"]
    end

    subgraph ServiceLayer ["Intelligence & Services Layer"]
        SkillValidator["validate_coding_skills()"]
        GeminiClient["Google GenAI SDK (gemini-2.0-flash / fallback)"]
        FallbackEngine["Local Expert Question & Answer Rules Engine"]
    end

    subgraph DataLayer ["Persistence & Storage Layer (SQLite 3)"]
        UsersTable[("users table")]
        DraftsTable[("interview_drafts table")]
        InterviewsTable[("interviews table")]
        ResponsesTable[("interview_responses table")]
    end

    ClientLayer <-->|HTTP / HTML Form & Fetch| Router
    Router --> AuthHandler
    Router --> StateManager
    StateManager --> ServiceLayer
    ServiceLayer --> GeminiClient
    ServiceLayer --> FallbackEngine
    Router <--> DataLayer
```

---

## 2. Technology Stack

| Tier | Technology | Purpose |
| :--- | :--- | :--- |
| **Backend Framework** | Python 3.13 / Flask 3.1.3 | Core web application router, template rendering, and controller logic. |
| **AI / LLM Integration** | `google-genai` (v2.26+) | Direct client connection to Gemini 2.0 / 1.5 Flash models for questions & evaluations. |
| **Database** | SQLite 3 (`interviewbuddy.db`) | Relational persistence for user accounts, interview metadata, and question responses. |
| **Client-Side Speech** | Web Speech API (`webkitSpeechRecognition`) | Zero-latency, browser-native Speech-to-Text transcription. |
| **Audio Capture** | MediaStream Recording API (`MediaRecorder`) | In-browser audio capture into `audio/webm` blobs with live playback preview. |
| **Frontend Templates** | Jinja2 + Vanilla CSS3 + HTML5 | Lightweight, highly responsive, server-rendered views with zero heavy JS framework overhead. |
| **Security & Hashing** | `werkzeug.security` | Cryptographic password hashing using PBKDF2/Scrypt and signed cookie serialization. |

---

## 3. Component Breakdown

### 3.1 Presentation Layer (`templates/` & `static/`)
* **Landing Page (`templates/index.html`)**: Marketing hero section, feature breakdown, how-it-works overview, and quick onboarding navigation.
* **Authentication Views (`templates/login.html`, `templates/register.html`)**: Secure registration and login forms with real-time error banners.
* **Dashboard (`templates/dashboard.html`)**: Summary statistics (total interviews completed, practiced roles, streak tracker) and recent practice history.
* **Interview Setup (`templates/interview_setup.html`)**: 6-step interactive interview customizer (role, skill tags with auto-suggest pills, experience level, interview style, difficulty, and question count selector).
* **Live Interview Room (`templates/interview_room.html`)**: Dynamic question prompt, question index progress track, auto-expanding answer textarea, live voice recording and transcription, and animated evaluation loading indicators.
* **Evaluation Report (`templates/interview_complete.html`)**: Comprehensive scorecard detailing average score, overall rating, individual question answers, strengths, weaknesses, missing points, improvement tips, and benchmark ideal answers.

### 3.2 Application & Routing Layer (`app.py`)
* Acts as the centralized coordinator between templates, database queries, and AI generation services.
* The signed session cookie stores the candidate identity and draft ID. SQLite stores the draft questions, answers, and evaluations.
* Completion saves the interview and all its responses in one transaction after the final answer.
* Implements robust input validation and defensive redirects on unauthenticated access attempts.

### 3.3 Intelligence Layer (`services/question_generator.py`)
* **Coding Skills Validator**: Filters user-submitted skills against a comprehensive whitelist of technical keywords, returning user-friendly guidance on invalid input.
* **Dual-Tier Question Generator**:
  * *Tier 1*: Primary invocation of Gemini LLM with anti-repetition memory buffer and strict JSON array contracts.
  * *Tier 2*: Deterministic local expert question bank covering Python, Java, JavaScript, TypeScript, React, SQL, Docker, Kubernetes, C++, Data Structures, and System Design.
* **Dual-Tier Answer Evaluator**:
  * *Tier 1*: Gemini LLM evaluating candidate answers on conceptual accuracy, real-world application, and relevance.
  * *Tier 2*: Heuristic fallback evaluator scoring answers on substantive overlap, depth, and interview-type specific criteria.

### 3.4 Persistence Layer (`database/database.py`)
* Automatically manages connection lifecycles using Flask application context hooks (`teardown_appcontext`).
* Employs non-destructive schema migrations (checking table metadata via `PRAGMA table_info` and adding missing columns safely).
* Resolves absolute database paths to ensure seamless operation regardless of command execution root directory.

---

## 4. Database Schema Design

```mermaid
erDiagram
    USERS ||--o{ INTERVIEW_DRAFTS : owns
    USERS ||--o{ INTERVIEWS : conducts
    INTERVIEWS ||--o{ INTERVIEW_RESPONSES : contains

    USERS {
        INTEGER id PK
        TEXT name
        TEXT email UK
        TEXT password
        TIMESTAMP created_at
    }

    INTERVIEW_DRAFTS {
        TEXT id PK
        INTEGER user_id FK
        INTEGER answered
        TEXT data
        INTEGER updated_at
    }

    INTERVIEWS {
        INTEGER id PK
        INTEGER user_id FK
        TEXT role
        TEXT skills
        TEXT experience
        TEXT interview_type
        TEXT difficulty
        INTEGER total_questions
        TIMESTAMP completed_at
    }

    INTERVIEW_RESPONSES {
        INTEGER id PK
        INTEGER interview_id FK
        TEXT question
        TEXT question_type
        TEXT answer
        INTEGER score
        TEXT rating
        TEXT feedback
        TEXT strengths
        TEXT weaknesses
        TEXT missing_points
        TEXT improvement_tips
        TEXT ideal_answer
    }
```

---

## 5. State Machine Lifecycle

```mermaid
stateDiagram-v2
    [*] --> LoggedOut
    LoggedOut --> LoggedIn : /login (Valid Credentials)
    LoggedOut --> LoggedIn : /register (Account Created)
    
    LoggedIn --> Setup : /interview/setup
    Setup --> InProgress : POST valid parameters
    Setup --> Setup : Invalid skills or missing role
    
    state InProgress {
        [*] --> QuestionDisplay
        QuestionDisplay --> AnswerInput : Type or Record Voice
        AnswerInput --> AIEvaluation : POST answer
        AIEvaluation --> QuestionDisplay : current_question < total_questions
        AIEvaluation --> Finished : current_question == total_questions
    }
    
    Finished --> CompleteReport : /interview/complete
    CompleteReport --> SaveToDB : save_interview()
    SaveToDB --> Dashboard : /dashboard
    LoggedIn --> LoggedOut : /logout
```

---

## 6. Directory Structure

```
mini project/
├── app.py                          # Flask application routes, session controller
├── requirements.txt                # Python project dependencies
├── Agents.md                       # AI agents and prompt engineering specification
├── Architecture.md                 # System architecture and design documentation
├── Security.md                     # Application security guide and hardening practices
├── database/
│   ├── database.py                 # SQLite initialization, helpers, migrations
│   └── interviewbuddy.db           # Persistent SQLite database file
├── services/
│   ├── __init__.py
│   └── question_generator.py       # LLM generation, fallback banks, grading judge
├── static/
│   └── css/
│       ├── auth.css                # Authentication views styling
│       ├── dashboard.css           # Candidate dashboard styling
│       ├── interview_complete.css  # Alternate dark theme styling
│       ├── interview_room.css      # Live interview room styling
│       ├── interview_setup.css     # 6-step configuration styling
│       └── style.css               # Main landing page styling
└── templates/
    ├── dashboard.html              # Candidate dashboard
    ├── index.html                  # Landing page
    ├── interview_complete.html     # Comprehensive scorecard report
    ├── interview_room.html         # Live interactive mock interview room
    ├── interview_setup.html        # Customization form
    ├── login.html                  # Sign-in page
    └── register.html               # Registration page
```
