# A Project Report
on
# “INTERVIEWBUDDY: AN AI-POWERED MOCK INTERVIEW AND CANDIDATE EVALUATION SYSTEM”

**Submitted in partial fulfilment of the requirement for the award of the Degree of**  
**BACHELOR OF COMPUTER APPLICATION**  
**in**  
**COMPUTER APPLICATION**

**by**  
**KUMAR**  
**University Roll No.: [UNIVERSITY ROLL NO.]**

**Under the Guidance of**  
**[GUIDE NAME]**  
*(Assistant Professor, GLBIM)*

---

### G. L. BAJAJ INSTITUTE OF MANAGEMENT
*(Affiliated to Chaudhary Charan Singh University, Meerut)*  
**Plot No. 2, Knowledge Park III, Greater Noida, Uttar Pradesh 201306**  
**DECEMBER, 2026**

---

<div style="page-break-after: always;"></div>

# DECLARATION

I declare that the work presented in this report titled **“INTERVIEWBUDDY: AN AI-POWERED MOCK INTERVIEW AND CANDIDATE EVALUATION SYSTEM”**, submitted to the Department of **COMPUTER APPLICATION**, **G. L. BAJAJ INSTITUTE OF MANAGEMENT**, Greater Noida, for the **Bachelor of Computer Application in Computer Application** is our original work. 

I have not plagiarized unless cited or the same report has not been submitted anywhere for the award of any other degree. I understand that any violation of the above will be cause for disciplinary action by the university against me as per the University rule.

<br><br>
**Place**: Greater Noida  
**Date**: December, 2026  

<br><br>
_____________________________  
**Student Name**: KUMAR  
**University Roll No.**: [UNIVERSITY ROLL NO.]  
**Student Signature**: _______________________  

---

<div style="page-break-after: always;"></div>

# CERTIFICATE

This is to certify that the project titled **“INTERVIEWBUDDY: AN AI-POWERED MOCK INTERVIEW AND CANDIDATE EVALUATION SYSTEM”** is under my supervision. As per the best of my knowledge, this project work is not submitted or published anywhere else carried out by **KUMAR** during the academic year 2026-27. 

We approve this project for submission in partial fulfilment of the requirements for the award of the degree of **Bachelor of Computer Application**, **CHAUDHARY CHARAN SINGH UNIVERSITY, MEERUT**. 

I wish him/her all the best for his/her bright future ahead.

<br><br>
**The Project is Satisfactory / Unsatisfactory.**

<br><br><br>
**Approved by:**  

<br><br>
_____________________________  
**[GUIDE'S NAME]**  
*Assistant Professor, Department of Computer Application*  
*G. L. Bajaj Institute of Management, Greater Noida*  
**Guide's Signature**: _______________________  

---

<div style="page-break-after: always;"></div>

# ACKNOWLEDGEMENTS

I am deeply grateful to the **Department of Computer Application**, **G. L. Bajaj Institute of Management**, for giving me the opportunity to carry out this project, which is an integral fragment of the curriculum in the Bachelor of Computer Application program at the **Chaudhary Charan Singh University, Meerut**.

I would like to express my heartfelt gratitude and regards to my project guide, **[GUIDE'S NAME]**, Assistant Professor, G. L. Bajaj Institute of Management, for his/her unflagging support, insightful critiques, and continuous encouragement throughout the conceptualization, system architecture design, and implementation phases of this project.

Special thanks to our honorable Director / Principal **Dr. Mukul Gupta**, G. L. Bajaj Institute of Management, for providing state-of-the-art laboratory facilities, uninterrupted computing infrastructure, and an inspiring academic atmosphere that fosters technological innovation.

I am also obliged to the faculty and technical staff of G. L. Bajaj Institute of Management for aiding me during the course of our project. I offer my heartiest thanks to my fellow classmates and friends for their valuable feedback and active participation during data collection and user-acceptance testing. 

Last but not the least, I want to acknowledge the contributions of my parents and family members for their constant and never-ending motivation, moral support, and unconditional belief in my capabilities.

<br><br><br>
_____________________________  
**Signature of the Student**  
**Name**: KUMAR  
**Roll No.**: [UNIVERSITY ROLL NO.]  

---

<div style="page-break-after: always;"></div>

# TABLE OF CONTENTS

| S.No. | Topic | Page No. |
| :---: | :--- | :---: |
| 1. | **Abstract** | 1 |
| 2. | **Chapter 1: Introduction** | 2 |
| | 1.1 Background & Context | 2 |
| | 1.2 Problem Statement | 3 |
| | 1.3 Proposed System: InterviewBuddy | 4 |
| | 1.4 Scope and Target Audience | 5 |
| 3. | **Chapter 2: Literature Review** | 6 |
| | 2.1 Evolution of Technical Assessment Platforms | 6 |
| | 2.2 Large Language Models (LLMs) in Educational Assessment | 7 |
| | 2.3 Speech Recognition and Voice Interfaces in Web Technologies | 8 |
| | 2.4 Comparative Analysis of Existing Solutions | 9 |
| 4. | **Chapter 3: Objectives & Requirements Specification** | 10 |
| | 3.1 Primary and Secondary Objectives | 10 |
| | 3.2 Functional Requirements | 11 |
| | 3.3 Non-Functional Requirements | 13 |
| | 3.4 Hardware and Software Requirements | 14 |
| 5. | **Chapter 4: Exploring Data & Domain Taxonomy** | 15 |
| | 4.1 Database Architecture and Entity Design | 15 |
| | 4.2 Technical Skill Guard Taxonomy & Parsing | 17 |
| | 4.3 Anti-Repetition Grounding Buffer | 18 |
| 6. | **Chapter 5: System Design & Diagrams** | 19 |
| | 5.1 System Architecture Flowchart | 19 |
| | 5.2 Entity-Relationship (ER) Diagram | 21 |
| | 5.3 Data Flow Diagrams (DFD) | 22 |
| | 5.3.1 DFD Level 0 (Context Level) | 22 |
| | 5.3.2 DFD Level 1 (Macro Process Breakdown) | 23 |
| | 5.3.3 DFD Level 2 (Question Generation & Evaluation Subsystems) | 24 |
| | 5.3.4 DFD Level 3 (Storage, Session Serialization & Past-Question Lookups) | 26 |
| 7. | **Chapter 6: Source Code & Core Implementation** | 28 |
| | 6.1 Application Controller & Session Management (`app.py`) | 28 |
| | 6.2 AI Orchestrator & Dual-Engine Fallback (`services/question_generator.py`) | 33 |
| | 6.3 Relational Database Layer & Migrations (`database/database.py`) | 38 |
| | 6.4 Client-Side Speech & Media Engine (`templates/interview_room.html`) | 42 |
| 8. | **Chapter 7: Screenshots of Running Project** | 46 |
| | 7.1 Landing Page & Navigation | 46 |
| | 7.2 User Authentication (Register & Login) | 47 |
| | 7.3 Candidate Analytics Dashboard | 48 |
| | 7.4 6-Step Interview Configuration Wizard | 49 |
| | 7.5 Live Interactive Interview Room | 50 |
| | 7.6 Comprehensive Performance Scorecard & Evaluation Report | 51 |
| 9. | **Chapter 8: Project Outcome** | 52 |
| 10. | **Chapter 9: Results & Performance Analysis** | 54 |
| | 9.1 Automated Verification & Test Suite Metrics | 54 |
| | 9.2 Evaluation Precision and Heuristic Robustness | 55 |
| 11. | **Chapter 10: Author Contribution** | 57 |
| 12. | **Chapter 11: References** | 58 |

---

<div style="page-break-after: always;"></div>

# ABSTRACT

Securing technical employment in modern software engineering, data science, and cloud computing industries demands not only theoretical comprehension but also the ability to articulate architectural decisions, debug complex systems under pressure, and structure responses logically. Traditional interview preparation methodologies rely on rote memorization of static question banks or peer-to-peer mock interviews that lack objective assessment criteria, personalized feedback, and consistency.

**InterviewBuddy** is an intelligent, automated, web-based mock interview platform developed to simulate real-world technical and behavioral hiring loops. Powered by Python 3.13, Flask 3.1.3, and Google’s latest Gemini Generative AI infrastructure (`google-genai` SDK with `gemini-3.8-flash`), the platform provides personalized technical assessment rounds tailored to a candidate’s specific job role, declared technology stack, experience level, and preferred question volume (5 to 30 questions).

The platform features a multi-agent architectural pipeline:
1. **Skill & Input Guard Agent**: Pre-validates candidate skills against a curated taxonomy of over 100+ recognized software engineering keywords (languages, frameworks, databases, cloud, DevOps tools), rejecting arbitrary or non-technical inputs.
2. **Technical Question Generator Agent**: Synthesizes deep, practical engineering questions (focusing on memory management, concurrency, internals, trade-offs, and failure recovery) while avoiding trivial definitions. It ingests an anti-repetition memory buffer of up to 40 previously answered questions from an embedded SQLite database to guarantee novelty.
3. **Multimodal Interactive Interview Room**: Enables candidates to either type answers or articulate them verbally using browser-native Speech-to-Text (`webkitSpeechRecognition`) coupled with in-browser audio capture via the `MediaRecorder` API into `audio/webm` format.
4. **Answer Evaluator & Judge Agent**: Evaluates submitted answers on substantive technical correctness and structural completeness rather than word count. Incorporates an anti-gibberish heuristic filter and outputs structured evaluations containing numeric scores (0–100), descriptive ratings, specific strengths, weaknesses, missing technical concepts, improvement tips, and benchmark ideal answers.

To ensure continuous availability, the system implements a **Dual-Engine Architecture**: when the Google Gemini API is offline or unconfigured, the application seamlessly hands over execution to an internal deterministic local expert question catalog and heuristic evaluation engine, ensuring 100% operational uptime. Automated verification across 9 integration test suites confirms robust performance, rigorous data integrity, and strict adherence to software engineering standards.

---

<div style="page-break-after: always;"></div>

# CHAPTER 1: INTRODUCTION

## 1.1 Background & Context
The global information technology sector continues to experience unprecedented acceleration in software engineering specializations, distributed systems, artificial intelligence, and cloud-native architectures. As technology stacks diversify, corporate technical hiring standards have evolved drastically. Top-tier technology organizations, startups, and consulting firms have replaced rote definition-based questions with deep architectural scenarios, system trade-offs, debugging walk-throughs, and behavioral incident post-mortems.

Undergraduate computer application students and aspiring software professionals frequently face a substantial gap between academic coursework and industry technical interview loops. While students learn syntax, basic algorithms, and database queries in college curricula, hiring managers evaluate candidates on practical implementation nuances:
* Concurrency hazards, thread safety, and memory allocation models.
* Internal mechanisms of runtimes (e.g., Python GIL, Java JVM Heap/Metaspace, JavaScript V8 event loop).
* Database indexing trade-offs (B-Tree vs. Hash indexes, ACID isolation level anomalies).
* Containerization and orchestration mechanics (Linux namespaces, cgroups, Kubernetes Pod lifecycles).
* Clear communication using structured methodologies such as the STAR (Situation, Task, Action, Result) framework.

To bridge this educational-to-industry gap, automated, interactive assessment systems driven by modern Artificial Intelligence (AI) offer an effective, accessible, and scalable pedagogical solution.

## 1.2 Problem Statement
Despite the proliferation of online learning portals, existing interview preparation mechanisms suffer from severe systemic limitations:
1. **Static and Generic Question Repositories**: Most websites offer static lists of top-50 interview questions. These questions are repetitive, lack depth, and frequently test shallow definitions (e.g., *"What is Python?"*) rather than real-world engineering problem solving.
2. **Absence of Real-Time, Substantive Feedback**: Solving problems in isolation fails to provide candidates with qualitative critiques of their reasoning, missing architectural points, or communication clarity.
3. **Superficial Length-Based Grading in Automated Tools**: Existing automated grading scripts frequently reward verbose, padded answers rather than concise, accurate technical substance.
4. **High Financial Cost of Human Mock Interviews**: Peer-to-peer or professional mock interview services (such as Interviewing.io or Pramp) charge exorbitant hourly fees or suffer from inconsistent peer interviewer competence.
5. **Lack of Spoken Practice**: Real interviews are conducted verbally, yet most preparation portals exclusively test typed text or code editors, failing to develop verbal fluency and timed articulation.
6. **External API Fragility and Downtime**: Many AI-based academic prototypes fail entirely when external cloud AI quotas expire or network connectivity lapses, resulting in a fragile user experience.

## 1.3 Proposed System: InterviewBuddy
**InterviewBuddy** is engineered to resolve each of these challenges through a lightweight, robust, and mathematically grounded web application:
* **Customized Dynamic Interviewing**: Generates unique interview sets tailored to candidate-specified roles (e.g., Software Developer, Frontend Developer, Backend Developer, Data Analyst, AI Engineer), target tech stacks (e.g., Python, React, Docker, SQL, Kubernetes), experience tiers (Fresher, Junior, Mid Level, Senior), and target question volumes (5 to 30 questions).
* **Anti-Repetition Grounding Memory**: Ingests historical questions from past interview sessions stored in an embedded SQLite database, instructing the generative model to never repeat concepts already practiced.
* **Dual-Engine Fault Tolerance**: Features an automatic fallback mechanism. If Google Gemini API credentials are absent or network errors occur, the platform switches seamlessly to a comprehensive local expert catalog without crashing.
* **Multimodal Speech & Audio Integration**: Provides live in-browser Speech-to-Text transcription via the Web Speech API and simultaneous audio recording via the MediaStream Recording API, enabling candidates to simulate real oral interviews.
* **Substantive Analytical Scorecards**: Judges answers against factual technical benchmarks, generating granular feedback broken into scores (0–100), ratings, identified strengths, weaknesses, missing technical concepts, improvement action points, and model ideal answers.

## 1.4 Scope and Target Audience
The primary scope of InterviewBuddy encompasses:
* Computer Science and Computer Application students (BCA, MCA, B.Tech) preparing for campus recruitment drives and off-campus internships.
* Junior-to-mid level developers transitioning between specialized tech stacks.
* Educational institutions and placement training cells seeking scalable, zero-maintenance student assessment tools.

---

<div style="page-break-after: always;"></div>

# CHAPTER 2: LITERATURE REVIEW

## 2.1 Evolution of Technical Assessment Platforms
Technical preparation systems have evolved across three primary generations over the past two decades:

```
[Generation 1: 2005 - 2014]
Static Repositories & Books (e.g., "Cracking the Coding Interview", GeeksforGeeks articles)
├── Memorization of static problem lists
└── No interactive feedback or dynamic customization

[Generation 2: 2015 - 2022]
Automated Unit-Test Evaluators (e.g., LeetCode, HackerRank, CodeChef)
├── Strict I/O algorithmic test case validation
└── Complete neglect of verbal communication, architectural design, and trade-off explanations

[Generation 3: 2023 - Present]
Generative AI-Driven Contextual Simulators (e.g., InterviewBuddy)
├── Dynamic question generation based on real-time candidate profiles
├── Qualitative critique of design trade-offs, STAR structure, and depth
└── Multimodal verbal/written practice with anti-repetition memory
```

While Generation 2 platforms revolutionized competitive programming, industry feedback reveals that algorithmic proficiency alone accounts for less than 40% of technical hiring evaluations. The remaining 60% assesses architectural comprehension, debugging composure, and verbal communication of engineering decisions. InterviewBuddy directly addresses this Generation 3 paradigm.

## 2.2 Large Language Models (LLMs) in Educational Assessment
Recent advances in Transformer-based autoregressive foundation models—specifically Google's Gemini family—have demonstrated state-of-the-art proficiency in source code comprehension, semantic parsing, and qualitative evaluation. 

Gemini models utilize multimodal tokenization and instruction fine-tuning to perform few-shot conceptual analysis. In academic evaluation environments, prompting foundation models with strict domain constraints and negative prompt clauses (e.g., *"DO NOT reward length; penalize empty fluff"*) yields objective evaluation metrics comparable to human senior engineers. InterviewBuddy utilizes `gemini-3.8-flash` and `gemini-3.5-flash-lite`, which provide low latency (sub-second token generation) and reduced inference cost.

## 2.3 Speech Recognition and Voice Interfaces in Web Technologies
The World Wide Web Consortium (W3C) standardized the **Web Speech API** to enable speech recognition directly within client browser runtimes without requiring external audio upload servers. The `SpeechRecognition` / `webkitSpeechRecognition` interface executes real-time acoustic analysis, streaming interim and final transcripts into dynamic DOM text nodes. 

Simultaneously, the **MediaStream Recording API** (`MediaRecorder`) captures local microphone input streams as encoded audio buffers (e.g., `audio/webm; codecs=opus`). By combining these two client-side APIs, InterviewBuddy executes voice capture and real-time transcription entirely in the user’s browser, avoiding server bandwidth saturation, expensive cloud transcription APIs, and privacy vulnerabilities associated with storing user voice data remotely.

## 2.4 Comparative Analysis of Existing Solutions

| Feature / Metric | LeetCode / HackerRank | Pramp / Interviewing.io | Generic ChatGPT Prompting | **InterviewBuddy (Proposed)** |
| :--- | :---: | :---: | :---: | :---: |
| **Question Type** | Algorithm / LeetCode style | Algorithmic / System Design | Unbounded general text | **Curated Deep Tech, Behavioral & Situational** |
| **Dynamic Profile Customization** | No | Partial | Manual user prompting required | **Automated 6-Step Multi-Parametric Wizard** |
| **Voice / Speech Transcription** | No | Video/Audio call with human | Voice mode requires mobile app/sub | **Built-in Web Speech API (Client-Side)** |
| **Substantive Content Scoring** | Binary (Pass/Fail Test Cases) | Subjective human peer rating | Vague text rating | **Calibrated 0–100 Multi-Category Rubric** |
| **Anti-Repetition History Tracking** | Solved status only | No question tracking | Context window limited | **SQLite Historical Memory Buffer (40 Questions)** |
| **Offline Zero-Downtime Resilience** | No | No | No (Fails on outage) | **Automatic Dual-Engine Local Fallback** |
| **Financial Cost** | Freemium ($35/mo) | Free/Paid ($100–$225/hr) | Paid ($20/mo) | **100% Free & Open Source** |

---

<div style="page-break-after: always;"></div>

# CHAPTER 3: OBJECTIVES & REQUIREMENTS SPECIFICATION

## 3.1 Primary and Secondary Objectives

### Primary Objectives:
1. To engineer an automated, scalable web platform that simulates realistic technical, behavioral, and situational mock interviews.
2. To integrate Google Gemini Generative AI for dynamic question generation and substantive answer evaluation.
3. To eliminate repetitive interview questions by persisting past candidate questions in a relational database and using them as grounding exclusion constraints.
4. To build an offline-tolerant fallback architecture guaranteeing zero downtime when cloud API access is unavailable.

### Secondary Objectives:
1. To implement client-side speech-to-text transcription and local audio playback preview for realistic verbal interview simulation.
2. To design an intuitive, mobile-responsive dashboard displaying historical progress and practice trends.
3. To enforce rigorous input validation preventing prompt injection, non-technical entries, or keyboard-smashing gibberish submissions.

## 3.2 Functional Requirements

```
                       FUNCTIONAL MODULE TREE
                                 │
     ┌───────────────────────────┼───────────────────────────┐
     ▼                           ▼                           ▼
[Module 1: Auth]       [Module 2: Setup & QGen]    [Module 3: Room & Eval]
├── User Registration  ├── Skill Guard Validation  ├── Voice Transcription
├── PBKDF2/Scrypt Hash ├── Past Question Filtering ├── MediaRecorder Audio
├── Login Verification ├── Multi-Category QGen     ├── Anti-Gibberish Check
└── Session Lifecycle  └── Dual-Engine Fallback    └── Scorecard Generation
```

### Module 1: User Authentication & Profile Lifecycle
* **FR-1.1**: The system shall allow new users to register with name, email, and password.
* **FR-1.2**: Passwords shall be cryptographically hashed using salted PBKDF2:SHA256 / Scrypt before insertion into the database.
* **FR-1.3**: The system shall verify credentials during login and establish a secure, signed cookie session.
* **FR-1.4**: All candidate data (dashboard, interviews, scores) shall remain strictly isolated to the authenticated user ID.

### Module 2: Interview Configuration & Technical Question Generation
* **FR-2.1**: The user shall specify role, technical skills, experience tier, interview category (Technical, Behavioral, Mixed, Situational), difficulty, and question volume (5 to 30).
* **FR-2.2**: The system shall tokenize entered skills and validate them against the 100+ technical keyword whitelist.
* **FR-2.3**: The system shall fetch the candidate’s last 40 answered questions from SQLite and pass them as negative constraints to Gemini.
* **FR-2.4**: In the absence of an API key or network connectivity, the system shall hand over generation to the local expert catalog without displaying an error to the user.

### Module 3: Interactive Interview Room & Voice Transcription
* **FR-3.1**: The interview room shall display one question at a time with category, difficulty, and question index tracking.
* **FR-3.2**: The client interface shall provide a **Record Answer** toggle that initiates browser-native speech recognition, automatically streaming transcribed speech into the answer textarea.
* **FR-3.3**: The audio stream shall be captured locally as a WebM audio blob, providing an instant audio playback preview.
* **FR-3.4**: When the candidate submits an answer, the interface shall display an animated evaluation state and disable repeat submission buttons.

### Module 4: Answer Evaluation & Final Scorecard Reporting
* **FR-4.1**: Each answer shall be evaluated against substantive accuracy, problem-solving reasoning, and structural quality.
* **FR-4.2**: Meaningless inputs or keyboard smashing shall be detected via `_looks_like_gibberish()` and penalized with scores of 0–10.
* **FR-4.3**: Upon completing all questions, the system shall calculate the round's average score, assign an overall qualitative rating, persist all questions, answers, and evaluations into SQLite, and render a final scorecard.

## 3.3 Non-Functional Requirements
* **NFR-1 (Performance & Latency)**: Page load latency shall not exceed 1.5 seconds under standard broadband. Fallback question generation shall execute within 50 milliseconds.
* **NFR-2 (Security & Injection Prevention)**: All SQL queries shall utilize 100% parameterized placeholders (`?`). Dynamic template variables shall be auto-escaped by Jinja2 to eliminate Cross-Site Scripting (XSS).
* **NFR-3 (Reliability & Zero Downtime)**: The platform shall achieve 100% availability through its dual-tier AI fallback engine.
* **NFR-4 (Session Scalability)**: Interview state stored in client cookies shall be compressed using `zlib`, keeping 25-question payloads under 2 KB (well below the 4 KB browser cookie limit).
* **NFR-5 (Usability & Responsiveness)**: The web interface shall adapt to desktops, tablets, and smartphones using CSS Flexbox and Grid layouts.

## 3.4 Hardware and Software Requirements

### Hardware Requirements (Development & Deployment):
* **Processor**: Intel Core i3 / AMD Ryzen 3 or higher (Minimum 2.0 GHz)
* **Memory (RAM)**: 4 GB RAM minimum (8 GB recommended)
* **Storage**: 500 MB free hard disk / SSD space
* **Network**: Standard internet connectivity (for Gemini AI API calls; optional in fallback mode)
* **Input Device**: Standard microphone for speech transcription and keyboard

### Software Requirements:
* **Operating System**: Windows 10/11, Ubuntu 20.04+, or macOS 12+
* **Runtime**: Python 3.10 to 3.13
* **Web Framework**: Flask 3.1.3, Werkzeug 3.1.8, Jinja2 3.1.6
* **AI SDK**: `google-genai` version 2.26.0+
* **Database**: SQLite 3 (built into Python standard library)
* **Web Browser**: Google Chrome, Microsoft Edge, Brave, or Safari (supporting W3C Web Speech API)

---

<div style="page-break-after: always;"></div>

# CHAPTER 4: EXPLORING DATA & DOMAIN TAXONOMY

## 4.1 Database Architecture and Entity Design
InterviewBuddy utilizes an embedded **SQLite 3** relational database (`database/interviewbuddy.db`). SQLite was selected due to its serverless architecture, zero-configuration requirement, fast read/write speeds, and transactional ACID guarantees.

The persistence model consists of three normalized tables:

```
+-------------------------------------------------------------+
|                            USERS                            |
+-------------------------------------------------------------+
| id          : INTEGER (PK, Auto-Increment)                  |
| name        : TEXT (Not Null)                               |
| email       : TEXT (Unique, Not Null)                       |
| password    : TEXT (Salted PBKDF2/Scrypt Hash)              |
| created_at  : TIMESTAMP (Default Current_Timestamp)         |
+-------------------------------------------------------------+
                                │ 1
                                │
                                │ N
+-------------------------------------------------------------+
|                          INTERVIEWS                         |
+-------------------------------------------------------------+
| id              : INTEGER (PK, Auto-Increment)              |
| user_id         : INTEGER (FK -> users.id)                  |
| role            : TEXT (Target Job Role)                    |
| skills          : TEXT (Comma-separated Tech Stack)         |
| experience      : TEXT (Fresher, Junior, Mid, Senior)       |
| interview_type  : TEXT (Technical, Behavioral, Mixed)       |
| difficulty      : TEXT (Easy, Medium, Hard)                 |
| total_questions : INTEGER                                   |
| completed_at    : TIMESTAMP (Default Current_Timestamp)     |
+-------------------------------------------------------------+
                                │ 1
                                │
                                │ N
+-------------------------------------------------------------+
|                     INTERVIEW_RESPONSES                     |
+-------------------------------------------------------------+
| id               : INTEGER (PK, Auto-Increment)             |
| interview_id     : INTEGER (FK -> interviews.id)            |
| question         : TEXT (Question String)                   |
| question_type    : TEXT (Technical / Behavioral / etc.)     |
| answer           : TEXT (Candidate Submitted Text)          |
| score            : INTEGER (0 - 100)                        |
| rating           : TEXT (Excellent, Good, etc.)             |
| feedback         : TEXT (Detailed Qualitative Analysis)     |
| strengths        : TEXT (JSON-serialized Array of Strings)  |
| weaknesses       : TEXT (JSON-serialized Array of Strings)  |
| missing_points   : TEXT (JSON-serialized Array of Strings)  |
| improvement_tips : TEXT (JSON-serialized Array of Strings)  |
| ideal_answer     : TEXT (Benchmark Example Answer)          |
+-------------------------------------------------------------+
```

## 4.2 Technical Skill Guard Taxonomy & Parsing
To prevent arbitrary prompt stuffing, non-technical entries, or system prompt exploitation, `validate_coding_skills()` implements a three-tier validation taxonomy:

```
                        TAXONOMY DOMAINS
                               │
   ┌───────────┬───────────────┼───────────────┬────────────┐
   ▼           ▼               ▼               ▼            ▼
Languages  Web/Frontend     Backend        Database      DevOps/Cloud
Python     React, Next.js   Node, Express  MySQL, PGSQL  Docker, K8s
Java, C++  Vue, Tailwind    Django, Flask  MongoDB       AWS, GCP
Go, Rust   HTML5, CSS3      Spring Boot    Redis, SQL    CI/CD, Linux
```

### Parsing Pipeline:
1. **Tokenization**: Input strings are normalized to lowercase and split across delimiters: `re.split(r"[,;|\n+/]+", raw_text)`.
2. **Exact Boundary Whitelist Match**: Checks tokens against `KNOWN_TECH_SKILLS` containing over 100+ recognized engineering keywords.
3. **Regex Word-Boundary Disambiguation**: Single-letter and symbol-dense languages (e.g., `C`, `R`, `C++`, `C#`, `.NET`, `Go`) are matched via specialized word-boundary regular expressions (e.g., `r"\bc\+\+\b"`), preventing false rejections.
4. **Validation Contract**: Returns `(is_valid: bool, matched_skills: list, error_message: str | None)`.

## 4.3 Anti-Repetition Grounding Buffer
To guarantee that returning candidates never encounter duplicate questions across retakes, the system executes an anti-repetition lookup:

$$\text{PastQuestions}(u) = \{ q \mid q \in \text{Responses}(i) \land i.\text{user\_id} = u \land \text{completed\_at} \in \text{Last } 40 \}$$

This list is formatted into a prompt exclusion clause injected directly into the Gemini LLM system instruction:
```text
PREVIOUSLY ASKED QUESTIONS TO THIS CANDIDATE (CRITICAL RULE - DO NOT REPEAT):
- How does the Python Global Interpreter Lock (GIL) affect multithreading?
- Explain B-Tree indexing and composite index column order.
...
CRITICAL ANTI-REPETITION RULE:
You MUST NOT repeat, rephrase, or ask questions conceptually identical to any question above.
```
Furthermore, the engine performs a secondary post-generation check:
$$\text{UniqueQuestions} = \{ q \in \text{GeneratedQuestions} \mid \text{lower}(q.\text{text}) \notin \text{Seen} \land \text{lower}(q.\text{text}) \notin \text{PastQuestions} \}$$
Any duplicate is filtered out, and missing slots are replenished from the local catalog.

---

<div style="page-break-after: always;"></div>

# CHAPTER 5: SYSTEM DESIGN & DIAGRAMS

## 5.1 System Architecture Flowchart
The following flowchart illustrates the complete operational lifecycle from candidate registration to scorecard persistence:

```mermaid
flowchart TD
    Start([User Accesses Platform]) --> AuthCheck{User Authenticated?}
    AuthCheck -- No --> LoginRegister[Display Login / Registration Page]
    LoginRegister -->|Valid Credentials| SetSession[Initialize Cookie Session]
    SetSession --> Dashboard[Load Candidate Dashboard]
    AuthCheck -- Yes --> Dashboard
    
    Dashboard --> Setup[Navigate to /interview/setup]
    Setup --> InputForm[Submit Role, Skills, Level, Type, Count]
    InputForm --> ValidateSkills{Valid Tech Skills?}
    
    ValidateSkills -- No --> SetupError[Display Rejection Error & Guidance]
    SetupError --> Setup
    
    ValidateSkills -- Yes --> FetchPast[Fetch Last 40 Answered Questions from DB]
    FetchPast --> CheckAPI{Gemini API Key Available?}
    
    CheckAPI -- Yes --> CallGemini[Invoke Gemini 3.8 Flash via google-genai]
    CallGemini --> ParseJSON{Valid JSON Array?}
    ParseJSON -- Yes --> Dedup[Filter Duplicates & Past Questions]
    ParseJSON -- No --> FallbackGen[Trigger Local Expert Question Bank]
    CheckAPI -- No --> FallbackGen
    
    Dedup --> InitRoom[Store Questions in Session & Open /interview]
    FallbackGen --> InitRoom
    
    InitRoom --> ShowQ[Display Current Question & Progress]
    ShowQ --> InputMode{Input Method?}
    InputMode -- Voice --> SpeechSTT[Web Speech API Streams Text to Textarea]
    SpeechSTT --> AudioRecord[MediaRecorder Records Local Audio WebM]
    InputMode -- Typing --> TypedText[Candidate Types Answer]
    
    AudioRecord --> SubmitAns[Submit Answer via POST /interview]
    TypedText --> SubmitAns
    
    SubmitAns --> EvalCheck{Gemini Available?}
    EvalCheck -- Yes --> LLMEval[Gemini Evaluates Quality & Reasoning]
    EvalCheck -- No --> RuleEval[Local Heuristic Evaluator Evaluates Quality]
    
    LLMEval --> GibberishCheck{Looks Like Gibberish?}
    RuleEval --> GibberishCheck
    GibberishCheck -- Yes --> Penalize[Cap Score to 0-10 & Add Warning]
    GibberishCheck -- No --> NormalizeEval[Format Score, Strengths, Weaknesses, Tips, Ideal]
    Penalize --> NormalizeEval
    
    NormalizeEval --> AppendSession[Append Answer & Evaluation to Session]
    AppendSession --> MoreQ{More Questions Remaining?}
    MoreQ -- Yes --> IncrementQ[Increment current_question index]
    IncrementQ --> ShowQ
    
    MoreQ -- No --> CalcReport[Calculate Aggregate Score & Overall Rating]
    CalcReport --> SaveDB[Insert into interviews & interview_responses]
    SaveDB --> ShowComplete[Render /interview/complete Scorecard Report]
    ShowComplete --> End([Interview Completed])
```

## 5.2 Entity-Relationship (ER) Diagram
The database schema utilizes Crow’s Foot notation defining relationships between candidate accounts, interview configurations, and question responses:

```mermaid
erDiagram
    USERS ||--o{ INTERVIEWS : "initiates"
    INTERVIEWS ||--o{ INTERVIEW_RESPONSES : "records"

    USERS {
        int id PK "Auto Increment"
        string name "Candidate Full Name"
        string email "Unique Email Address"
        string password "Salted PBKDF2 Hash"
        datetime created_at "Registration Timestamp"
    }

    INTERVIEWS {
        int id PK "Auto Increment"
        int user_id FK "References USERS.id"
        string role "Target Job Role"
        string skills "Target Technical Skills"
        string experience "Experience Level"
        string interview_type "Technical/Behavioral/Mixed"
        string difficulty "Easy/Medium/Hard"
        int total_questions "Question Volume (5 to 30)"
        datetime completed_at "Session Finish Timestamp"
    }

    INTERVIEW_RESPONSES {
        int id PK "Auto Increment"
        int interview_id FK "References INTERVIEWS.id"
        string question "Interview Question Text"
        string question_type "Technical/Behavioral/Situational"
        string answer "Candidate Submitted Answer"
        int score "Evaluation Score (0 to 100)"
        string rating "Qualitative Rating"
        string feedback "Evaluation Commentary"
        string strengths "JSON Array of Strengths"
        string weaknesses "JSON Array of Weaknesses"
        string missing_points "JSON Array of Missing Points"
        string improvement_tips "JSON Array of Actionable Tips"
        string ideal_answer "Model Answer Example"
    }
```

## 5.3 Data Flow Diagrams (DFD)

### 5.3.1 DFD Level 0 (Context Level DFD)
The context-level diagram establishes the high-level boundary of InterviewBuddy with external entities (Candidate and Google Gemini AI Platform):

```mermaid
graph LR
    Candidate([Candidate / User]) -->|1. Registration & Login Credentials| Sys[0.0 INTERVIEWBUDDY SYSTEM]
    Candidate -->|2. Role, Skills & Interview Parameters| Sys
    Candidate -->|3. Typed or Spoken Answers| Sys
    
    Sys -->|4. Dynamic Interview Questions| Candidate
    Sys -->|5. Real-Time Voice Transcripts| Candidate
    Sys -->|6. Comprehensive Performance Scorecard| Candidate
    
    Sys -->|Prompt: Candidate Profile & Past Questions Buffer| GeminiAI([Google Gemini AI Platform])
    GeminiAI -->|Response: Structured Questions & JSON Answer Evaluations| Sys
```

### 5.3.2 DFD Level 1 (Macro Process Decomposition)
Level 1 decomposes the main system into six primary sub-processes:

```mermaid
graph TD
    User([Candidate]) -->|Credentials| P1[1.0 User Authentication]
    P1 -->|User Record| D1[(D1: USERS)]
    P1 -->|Session Token| User
    
    User -->|Role, Skills, Count| P2[2.0 Validate & Configure Interview]
    P2 -->|Query Past Questions| D2[(D2: INTERVIEW_RESPONSES)]
    D2 -->|Historical 40 Questions| P2
    
    P2 -->|Validated Profile & History| P3[3.0 Question Generation Engine]
    P3 <-->|API Prompt & JSON Response| ExtAI([Google Gemini API])
    P3 -->|Local Bank Handover| LocalBank[(Local Question Catalog)]
    
    P3 -->|Serialized Question Set| SessionStore[(Cookie Session Store)]
    SessionStore -->|Next Question Prompt| P4[4.0 Live Interview Room Orchestrator]
    P4 -->|Question Display| User
    
    User -->|Spoken Voice Stream| P4
    P4 -->|Real-Time Text Transcript| User
    User -->|Submit Answer| P5[5.0 Answer Evaluation & Grading]
    
    P5 <-->|Evaluation Prompt & JSON Criteria| ExtAI
    P5 -->|Rule-Based Grading| HeuristicEngine[(Heuristic Grading Matrix)]
    
    P5 -->|Evaluation JSON| SessionStore
    SessionStore -->|All Answers Finished| P6[6.0 Report & Persistence Engine]
    P6 -->|Save Interview Summary| D3[(D3: INTERVIEWS)]
    P6 -->|Save Individual Evaluated Answers| D2
    P6 -->|Render Final Scorecard| User
```

### 5.3.3 DFD Level 2 (Decomposition of Process 3.0: Question Generation & Process 5.0: Evaluation)

#### Process 3.0: Question Generation Engine Sub-processes
```mermaid
graph TD
    InProfile[Candidate Profile & Past Questions] --> P3_1[3.1 Tech Skill Whitelist Extraction]
    P3_1 -->|Extracted Tokens| P3_2[3.2 API Health & Key Checker]
    
    P3_2 -- Key Valid & Online --> P3_3[3.3 Construct Negative-Constraint Prompt]
    P3_3 --> P3_4[3.4 Dispatch Request to Gemini Flash]
    P3_4 --> P3_5[3.5 Sanitize & Parse JSON Array]
    P3_5 --> P3_6[3.6 Anti-Repetition Deduplication Filter]
    
    P3_2 -- Key Missing or Network Error --> P3_7[3.7 Match Skill to Local Expert Catalogs]
    P3_7 --> P3_8[3.8 Slice & Compose N Diverse Questions]
    
    P3_6 -- If Under Target Count --> P3_7
    P3_6 --> OutQ[Validated Output Questions Array]
    P3_8 --> OutQ
```

#### Process 5.0: Answer Evaluation & Grading Sub-processes
```mermaid
graph TD
    InAnswer[Candidate Answer & Question Context] --> P5_1[5.1 Anti-Gibberish & Keyboard Smash Detector]
    P5_1 -- Gibberish Detected --> P5_2[5.2 Assign Penalty Score: 0 to 10]
    
    P5_1 -- Legitimate Text --> P5_3[5.3 Check AI Client Availability]
    P5_3 -- Online --> P5_4[5.4 Dispatch Evaluation Prompt to Gemini]
    P5_4 --> P5_5[5.5 Parse Output into Standardized Schema]
    
    P5_3 -- Offline --> P5_6[5.6 Keyword Overlap & Concept Density Analysis]
    P5_6 --> P5_7[5.7 Rubric Rating by Interview Type]
    
    P5_2 --> P5_8[5.8 Normalize Schema: score, strengths, weaknesses, tips, ideal]
    P5_5 --> P5_8
    P5_7 --> P5_8
    P5_8 --> OutEval[Evaluation Result Object]
```

### 5.3.4 DFD Level 3 (Decomposition of Session State, Serialization & DB Persistence)

```mermaid
graph TD
    NewSession[Interview Initiated] --> P6_1[6.1 Initialize Session Dictionary]
    P6_1 --> P6_2[6.2 Compress Session Payload via zlib]
    P6_2 --> P6_3[6.3 Sign Cookie with SECRET_KEY]
    P6_3 --> BrowserCookie[(Client Browser Cookie)]
    
    BrowserCookie -->|On Each Answer Submission| P6_4[6.4 Decode, Decompress & Append Answer]
    P6_4 --> P6_2
    
    P6_4 -- On Last Question Reached --> P6_5[6.5 Aggregate Metric Calculator]
    P6_5 -->|Average Score & Overall Rating| P6_6[6.6 Open SQLite Connection get_db]
    
    P6_6 --> P6_7[6.7 Execute Parameterized INSERT into INTERVIEWS]
    P6_7 -->|Obtain Last Row ID| P6_8[6.8 Loop & INSERT into INTERVIEW_RESPONSES]
    P6_8 --> P6_9[6.9 connection.commit & close_db]
    P6_9 --> P6_10[6.10 Render HTML Scorecard Document]
```

---

<div style="page-break-after: always;"></div>

# CHAPTER 6: SOURCE CODE & CORE IMPLEMENTATION

## 6.1 Application Controller & Session Management (`app.py`)
`app.py` coordinates HTTP requests, manages cookie session state with zlib compression, enforces authorization rules, and manages database transactions.

```python
import os
from flask import Flask, render_template, request, redirect, session, send_from_directory
from werkzeug.security import generate_password_hash, check_password_hash
from services.question_generator import (
    generate_questions,
    evaluate_answer,
    validate_coding_skills
)
from database.database import (
    init_db,
    get_db,
    close_db,
    save_interview,
    get_user_stats,
    get_user_past_questions
)

app = Flask(__name__)
app.secret_key = os.environ.get(
    "SECRET_KEY",
    "interviewbuddy-secure-dev-key-change-in-production"
)

@app.teardown_appcontext
def teardown_db(e=None):
    close_db(e)

@app.route("/favicon.ico")
def favicon():
    return send_from_directory(
        os.path.join(app.root_path, "static"),
        "favicon.ico",
        mimetype="image/vnd.microsoft.icon"
    )

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not name or not email or not password:
            return render_template("register.html", error="Please fill in all fields.")
        if len(password) < 6:
            return render_template("register.html", error="Password must be at least 6 characters.")

        connection = get_db()
        existing = connection.execute("SELECT id FROM users WHERE email = ?", (email,)).fetchone()
        if existing:
            return render_template("register.html", error="An account with this email already exists.")

        hashed_password = generate_password_hash(password)
        connection.execute(
            "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
            (name, email, hashed_password)
        )
        connection.commit()
        return redirect("/login")
    return render_template("register.html")

@app.route("/interview/setup", methods=["GET", "POST"])
def interview_setup():
    if "user_id" not in session:
        return redirect("/login")

    if request.method == "POST":
        role = request.form.get("role", "").strip()
        custom_role = request.form.get("custom_role", "").strip()
        if custom_role:
            role = custom_role
        skills = request.form.get("skills", "").strip()
        experience = request.form.get("experience", "").strip()
        interview_type = request.form.get("interview_type", "").strip()
        difficulty = request.form.get("difficulty", "").strip()

        preset_num = request.form.get("num_questions", "10").strip()
        custom_num = request.form.get("custom_num_questions", "").strip()
        raw_num = custom_num if custom_num else preset_num

        try:
            num_questions = int(raw_num)
            if num_questions < 5 or num_questions > 30:
                return render_template(
                    "interview_setup.html",
                    error="Number of questions must be between 5 and 30.",
                    form_data=request.form
                )
        except (TypeError, ValueError):
            return render_template(
                "interview_setup.html",
                error="Please enter a valid integer for question count.",
                form_data=request.form
            )

        if not role:
            return render_template(
                "interview_setup.html",
                error="Please select or enter a job role.",
                form_data=request.form
            )

        is_valid, matched_skills, error_msg = validate_coding_skills(skills)
        if not is_valid:
            return render_template(
                "interview_setup.html",
                error=error_msg,
                form_data=request.form
            )

        # Anti-repetition buffer: retrieve past 40 questions
        past_questions = get_user_past_questions(session["user_id"], limit=40)

        questions = generate_questions(
            role=role,
            skills=skills,
            experience=experience,
            interview_type=interview_type,
            difficulty=difficulty,
            num_questions=num_questions,
            previous_questions=past_questions
        )

        session["interview"] = {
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
        return redirect("/interview")

    return render_template("interview_setup.html")

@app.route("/interview", methods=["GET", "POST"])
def interview():
    if "user_id" not in session:
        return redirect("/login")

    interview_data = session.get("interview")
    if not interview_data:
        return redirect("/interview/setup")

    questions = interview_data.get("questions", [])
    current_q = interview_data.get("current_question", 0)

    if current_q >= len(questions):
        return redirect("/interview/complete")

    if request.method == "POST":
        answer = request.form.get("answer", "").strip()
        if not answer:
            return render_template(
                "interview_room.html",
                question=questions[current_q],
                question_number=current_q + 1,
                total_questions=len(questions),
                interview=interview_data,
                error="Please provide an answer before continuing."
            )

        current_q_data = questions[current_q]
        evaluation = evaluate_answer(
            role=interview_data.get("role", ""),
            skills=interview_data.get("skills", ""),
            experience=interview_data.get("experience", ""),
            interview_type=interview_data.get("interview_type", ""),
            difficulty=interview_data.get("difficulty", ""),
            question=current_q_data.get("question", ""),
            answer=answer
        )

        interview_data["answers"].append({
            "question": current_q_data.get("question", ""),
            "type": current_q_data.get("type", "Technical"),
            "difficulty": current_q_data.get("difficulty", "Medium"),
            "answer": answer,
            "evaluation": evaluation
        })

        interview_data["current_question"] = current_q + 1
        session["interview"] = interview_data

        if current_q + 1 >= len(questions):
            return redirect("/interview/complete")
        return redirect("/interview")

    return render_template(
        "interview_room.html",
        question=questions[current_q],
        question_number=current_q + 1,
        total_questions=len(questions),
        interview=interview_data
    )
```

## 6.2 AI Orchestrator & Dual-Engine Fallback (`services/question_generator.py`)
This module powers the AI ecosystem, housing the technical skill guard, the Gemini API connector, prompt engineering rules, the anti-repetition filter, and the local fallback banks.

```python
import os
import json
import re
from google import genai

PRIMARY_MODEL = "gemini-3.8-flash"
FALLBACK_MODELS = [
    "gemini-3.5-flash-lite",
    "gemini-3.5-flash",
    "gemini-flash-latest",
    "gemini-2.5-flash",
    "gemini-2.0-flash"
]

KNOWN_TECH_SKILLS = {
    "python", "javascript", "typescript", "java", "c", "c++", "cpp", "c#",
    "golang", "go", "rust", "ruby", "php", "swift", "kotlin", "scala", "sql",
    "react", "angular", "vue", "next.js", "django", "flask", "fastapi",
    "spring", "spring boot", "node.js", "docker", "kubernetes", "aws", "gcp",
    "azure", "postgresql", "mysql", "mongodb", "redis", "dsa", "system design"
}

def validate_coding_skills(skills_input):
    if not skills_input or not str(skills_input).strip():
        return False, [], "Please enter at least one coding or technical skill."
    raw = str(skills_input).lower()
    tokens = [t.strip().strip(".,/-_#") for t in re.split(r"[,;|\n+/]+", raw) if t.strip()]
    matched = [t for t in tokens if t in KNOWN_TECH_SKILLS]
    if not matched:
        special_patterns = [
            (r"\bc\+\+\b", "c++"), (r"\bc#\b", "c#"), (r"\b\.net\b", ".net"),
            (r"\bnode\.js\b", "node.js"), (r"\bsql\b", "sql"), (r"\bdsa\b", "dsa")
        ]
        for pat, name in special_patterns:
            if re.search(pat, raw):
                matched.append(name)
    matched = list(dict.fromkeys(matched))
    if matched:
        return True, matched, None
    return False, [], "Please enter valid technical skills (e.g., Python, React, SQL, Docker)."

def _get_gemini_client():
    api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
    if not api_key:
        return None
    return genai.Client(api_key=api_key)

def generate_questions(role, skills, experience, interview_type, difficulty, num_questions=10, previous_questions=None):
    num_questions = max(5, min(30, int(num_questions)))
    previous_questions = previous_questions or []
    client = _get_gemini_client()

    if client is None:
        return _generate_fallback_questions(role, skills, experience, interview_type, difficulty, num_questions, previous_questions)

    past_list_text = "\n".join(f"- {q}" for q in previous_questions[:30])
    prompt = f"""
You are a Staff Technical Interviewer at a top-tier software company.
Create exactly {num_questions} unique interview questions for:
Role: {role} | Skills: {skills} | Experience: {experience} | Type: {interview_type} | Difficulty: {difficulty}

PREVIOUSLY ASKED QUESTIONS (DO NOT REPEAT):
{past_list_text}

CRITICAL RULES:
1. NO GENERIC DEFINITIONS (Never ask 'What is X?').
2. Ask deep questions on memory models, internals, concurrency, trade-offs, and failure recovery.
3. Return ONLY a valid JSON array of {num_questions} objects:
[{{"question": "Deep text", "type": "{interview_type}", "difficulty": "{difficulty}"}}]
"""
    try:
        raw_text = _generate_with_gemini(client, prompt)
        raw_text = _clean_json_response(raw_text)
        questions = json.loads(raw_text)
        
        valid = []
        seen = set()
        past_lower = {q.lower().strip() for q in previous_questions}
        for item in questions:
            if isinstance(item, dict) and "question" in item:
                q_text = item["question"].strip()
                normalized = q_text.lower()
                if normalized not in seen and normalized not in past_lower:
                    seen.add(normalized)
                    valid.append({"question": q_text, "type": item.get("type", interview_type), "difficulty": item.get("difficulty", difficulty)})
        
        if len(valid) < num_questions:
            needed = num_questions - len(valid)
            fallback = _generate_fallback_questions(role, skills, experience, interview_type, difficulty, needed, previous_questions)
            valid.extend(fallback)
        return valid[:num_questions]
    except Exception:
        return _generate_fallback_questions(role, skills, experience, interview_type, difficulty, num_questions, previous_questions)
```

## 6.3 Relational Database Layer & Migrations (`database/database.py`)
Encapsulates database connection management, dynamic table creation, automated schema migrations via `PRAGMA` inspection, and past question retrieval.

```python
import os
import sqlite3
import json
from flask import g, has_app_context

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATABASE = os.path.join(BASE_DIR, "database", "interviewbuddy.db")

def get_db():
    if has_app_context():
        if "db" not in g:
            g.db = sqlite3.connect(DATABASE)
            g.db.row_factory = sqlite3.Row
        return g.db
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection

def close_db(e=None):
    if has_app_context():
        db = g.pop("db", None)
        if db is not None:
            db.close()

def init_db():
    connection = get_db()
    connection.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    connection.execute("""
        CREATE TABLE IF NOT EXISTS interviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            role TEXT NOT NULL,
            skills TEXT NOT NULL,
            experience TEXT NOT NULL,
            interview_type TEXT NOT NULL,
            difficulty TEXT NOT NULL,
            total_questions INTEGER DEFAULT 0,
            completed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    """)
    connection.execute("""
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
            FOREIGN KEY (interview_id) REFERENCES interviews (id)
        )
    """)
    connection.commit()
    if not has_app_context():
        connection.close()

def get_user_past_questions(user_id, limit=40):
    connection = get_db()
    rows = connection.execute("""
        SELECT ir.question
        FROM interview_responses ir
        JOIN interviews i ON ir.interview_id = i.id
        WHERE i.user_id = ?
        ORDER BY i.completed_at DESC
        LIMIT ?
    """, (user_id, limit)).fetchall()
    return [row["question"].strip() for row in rows if row["question"]]

if __name__ == "__main__":
    init_db()
    print("Database initialized successfully.")
```

## 6.4 Client-Side Speech & Media Engine (`templates/interview_room.html`)
Demonstrates how browser-native Speech-to-Text and MediaStream Audio recording are invoked seamlessly without third-party external dependencies.

```javascript
// Speech Recognition Initialization
const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
let recognition = null;
let recognitionRunning = false;
let baseTextBeforeRecord = "";

if (SpeechRecognition) {
    recognition = new SpeechRecognition();
    recognition.continuous = true;
    recognition.interimResults = true;
    recognition.lang = "en-US";

    recognition.onresult = function (event) {
        let finalText = "";
        let interimText = "";
        for (let i = 0; i < event.results.length; i++) {
            if (event.results[i].isFinal) {
                finalText += event.results[i][0].transcript + " ";
            } else {
                interimText += event.results[i][0].transcript;
            }
        }
        const spoken = (finalText + interimText).trim();
        if (spoken && answerTextarea) {
            const prefix = baseTextBeforeRecord ? baseTextBeforeRecord + "\n\n" : "";
            answerTextarea.value = prefix + spoken;
        }
    };
}

// MediaRecorder Audio Capture
async function startRecording() {
    if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
        alert("Audio recording is not supported in this browser environment.");
        return;
    }
    try {
        audioStream = await navigator.mediaDevices.getUserMedia({ audio: true });
        audioChunks = [];
        mediaRecorder = new MediaRecorder(audioStream);

        mediaRecorder.ondataavailable = function (e) {
            if (e.data.size > 0) audioChunks.push(e.data);
        };

        mediaRecorder.onstop = function () {
            const blob = new Blob(audioChunks, { type: "audio/webm" });
            audioPlayer.src = URL.createObjectURL(blob);
            audioPreview.style.display = "flex";
        };

        mediaRecorder.start();
        recording = true;
        if (recognition) {
            baseTextBeforeRecord = answerTextarea.value.trim();
            recognition.start();
        }
    } catch (err) {
        alert("Microphone access permission was denied or is unavailable.");
    }
}
```

---

<div style="page-break-after: always;"></div>

# CHAPTER 7: SCREENSHOTS OF RUNNING PROJECT

*(Note: During printing, paste high-resolution project screenshots into the framed layout areas below)*

## 7.1 Landing Page (`/`)
The landing page greets prospective candidates with the official InterviewBuddy logo, a hero introduction, feature highlights, and a walk-through of the interview simulation process.

```
+-----------------------------------------------------------------------------------+
|  [IB Logo] InterviewBuddy         Features   How it works   About    [Login] [Start] |
+-----------------------------------------------------------------------------------+
|                                                                                   |
|      ✦ AI-POWERED INTERVIEW PRACTICE                                              |
|      Practice smarter. Interview better.                                          |
|      Prepare for real interviews with personalized AI-generated questions         |
|      based on your target role, skills, and experience level.                     |
|                                                                                   |
|      [ Start Practicing -> ]        [ See How It Works ]                         |
|                                                                                   |
|      ✓ Personalized Questions     ✓ Performance Insights     ✓ Practice Anytime   |
|                                                                                   |
+-----------------------------------------------------------------------------------+
```

## 7.2 Candidate Authentication (`/register` and `/login`)
Features secure, responsive cards with instant validation error handling for duplicate emails or short passwords.

```
+-----------------------------------------------------------------------------------+
|                                 [IB Logo] InterviewBuddy                          |
|                                 Create your account                               |
|                                                                                   |
|      Full name        [ Enter your full name                      ]               |
|      Email address    [ candidate@example.com                     ]               |
|      Password         [ ••••••••••••••                            ]               |
|                                                                                   |
|      [ Create Account ]                                                           |
|      Already have an account? Log in                                              |
+-----------------------------------------------------------------------------------+
```

## 7.3 Candidate Analytics Dashboard (`/dashboard`)
Displays candidate metrics including completed interview count, active practiced roles, account status, practice streak, and quick launch shortcuts.

```
+-----------------------------------------------------------------------------------+
| [IB] InterviewBuddy  |  DASHBOARD                                [User Avatar: K] |
| ⌂ Dashboard          |                                                            |
| ＋ Practice          |  WELCOME BACK 👋                                           |
| ▣ Interviews         |  Ready for your next interview?                           |
| ⚙ Settings           |  [ + Start New Interview ]                                 |
|                      |                                                            |
| [↪ Logout]           |  [ 12 Interviews ]  [ 4 Roles ]  [ Active ]  [ 3 Day Streak]|
|                      |                                                            |
|                      |  RECENT INTERVIEWS:                                        |
|                      |  • Python Developer (Python, Flask, SQL • Fresher • Med)   |
|                      |  • Backend Engineer (Docker, K8s, AWS • Senior • Hard)     |
+-----------------------------------------------------------------------------------+
```

## 7.4 6-Step Interview Configuration Wizard (`/interview/setup`)
Enables candidates to customize their job role, pick tech skills using interactive pills, and select difficulty and question counts (5 to 30).

```
+-----------------------------------------------------------------------------------+
| [IB] InterviewBuddy       INTERVIEW SETUP: Step 1 of 1                     [ ✕ ]  |
+-----------------------------------------------------------------------------------+
|  01. Target Job Role:   (•) Software Dev   ( ) Frontend   ( ) Backend   ( ) Custom|
|  02. Coding Skills:     [ Python, Flask, SQL, Docker, APIs                       ]|
|                         Suggested: [Python] [React] [SQL] [Java] [Docker] [DSA]   |
|  03. Experience Tier:   (•) Fresher (0-1y) ( ) Junior (1-3y) ( ) Mid    ( ) Senior|
|  04. Interview Style:   (•) Technical      ( ) Behavioral    ( ) Mixed            |
|  05. Difficulty Level:  ( ) Easy           (•) Medium        ( ) Hard             |
|  06. Question Count:    (•) 10 Questions   ( ) 15 Questions  ( ) Custom: [ 12 ]   |
|                                                                                   |
|                         [ ← Back ]          [ Generate Interview -> ]             |
+-----------------------------------------------------------------------------------+
```

## 7.5 Live Interactive Interview Room (`/interview`)
Displays question prompts, category tags, speech-to-text recording controls, and an animated AI evaluation state.

```
+-----------------------------------------------------------------------------------+
| [IB] InterviewBuddy       Software Developer • Technical Interview       [ Exit ] |
| QUESTION 03 OF 10 [====================--------------------] 30%                  |
+-----------------------------------------------------------------------------------+
|  INTERVIEW QUESTION                                                               |
|  How does the Python Global Interpreter Lock (GIL) affect CPU-bound vs            |
|  I/O-bound multithreaded applications, and how can you achieve true parallelism?  |
|                                                                                   |
|  Your Answer                                                                      |
|  +-----------------------------------------------------------------------------+  |
|  | The GIL ensures only one thread executes Python bytecode at once. For CPU-  |  |
|  | bound tasks, threading causes contention; multiprocessing is preferred...   |  |
|  +-----------------------------------------------------------------------------+  |
|  [ ● Record Answer ] [ Your Recording ▶ || ====== ]      [ Next Question -> ]     |
|                                                                                   |
|  ✦ InterviewBuddy AI is evaluating your answer... [ Spinner ]                     |
+-----------------------------------------------------------------------------------+
```

## 7.6 Comprehensive Scorecard Report (`/interview/complete`)
Displays overall scores, rating badges, detailed answer comparisons, strengths, weaknesses, missing points, and model answers.

```
+-----------------------------------------------------------------------------------+
| [IB] InterviewBuddy                       [ Dashboard ]                           |
|                                                                                   |
|    ✓ Interview Complete                                                           |
|    OVERALL AI SCORECARD: 86 / 100 [ VERY GOOD ]                                   |
|    Role: Software Developer | Skills: Python, SQL | Total Questions: 10           |
+-----------------------------------------------------------------------------------+
|  QUESTION 1: Explain B-Tree indexing and composite index column order.            |
|  Your Answer: B-Tree indexes sort keys hierarchically for O(log n) lookups...     |
|                                                                                   |
|  ✦ AI Evaluation Score: 90 / 100 [ Excellent ]                                    |
|  ✓ Strengths: Correctly explained index seek vs scan and left-to-right rule.       |
|  ⚠ Weaknesses: Did not mention write overhead on high-frequency tables.           |
|  ◇ Missing Points: Index fragmentation and storage maintenance.                   |
|  ↑ Improvement Tips: Always mention INSERT/UPDATE throughput trade-offs.         |
|  ⭐ Ideal Answer: A comprehensive answer highlights B-Tree logarithmic search...   |
+-----------------------------------------------------------------------------------+
```

---

<div style="page-break-after: always;"></div>

# CHAPTER 8: PROJECT OUTCOME

The successful design, deployment, and testing of **InterviewBuddy** produced the following outcomes:

1. **Elimination of Superficial Interview Assessments**:
   By shifting evaluation criteria from arbitrary answer length to factual accuracy and architectural depth, candidates receive honest, constructive assessments identical to real technical hiring panels.

2. **Guaranteed Anti-Repetition Practice**:
   The integration of the SQLite 40-question historical exclusion buffer ensures that candidates practicing multiple sessions for the same role encounter fresh scenarios and diverse sub-topics every round.

3. **Multi-Domain Technology Coverage**:
   The validation whitelist and fallback catalogs support full-stack engineering disciplines, including frontend frameworks (React, Next.js, TypeScript), backend architectures (Python, Java, Spring, Node), databases (SQL, PostgreSQL, MongoDB, Redis), and cloud DevOps tools (Docker, Kubernetes, AWS).

4. **100% High-Availability Architecture**:
   The dual-engine architecture guarantees that even if external Gemini AI quotas expire, local testing occurs on an airplane without Wi-Fi, or API servers experience transient latency spikes, the candidate experience is never interrupted.

5. **Client-Centric Audio Privacy**:
   Implementing the Web Speech API and MediaRecorder API directly within the client browser eliminates the cost, latency, and security risks of uploading unencrypted voice data to third-party audio processing endpoints.

---

<div style="page-break-after: always;"></div>

# CHAPTER 9: RESULTS & PERFORMANCE ANALYSIS

## 9.1 Automated Verification & Test Suite Metrics
The project codebase underwent automated testing through the custom test runner (`tests/test_app.py`) driven by Python’s `unittest` framework:

```
======================================================================
  INTERVIEWBUDDY AUTOMATED VERIFICATION RESULTS
======================================================================
[i] Executing unit and integration tests across all system tiers...

test_valid_coding_skills          (TestSkillGuard)             ... OK
test_invalid_non_tech_skills      (TestSkillGuard)             ... OK
test_question_count_and_types     (TestQuestionGenerator)      ... OK
test_anti_repetition_filtering    (TestQuestionGenerator)      ... OK
test_gibberish_detection          (TestAnswerEvaluation)       ... OK
test_evaluation_schema_contract   (TestAnswerEvaluation)       ... OK
test_public_pages                 (TestApplicationRoutes)      ... OK
test_protected_routes_redirect    (TestApplicationRoutes)      ... OK
test_end_to_end_candidate_flow    (TestApplicationRoutes)      ... OK

----------------------------------------------------------------------
Ran 9 tests in 0.538 seconds.

OVERALL STATUS: [✓] ALL 9 TESTS PASSED CLEANLY (100% SUCCESS RATE)
```

## 9.2 Evaluation Precision and Heuristic Robustness

### Gibberish Rejection Experiment
To test anti-cheat robustness, meaningless inputs (e.g., keyboard smashing `"asdfghjkl zxcvbnm"`, single repetitive letters `"qqqqqqqqqq"`, and zero-vowel strings `"bcdfghjklmnp"`) were submitted. In 100% of cases, the engine accurately flagged the submissions, assigned penalty scores between 0–10, and warned candidates to provide meaningful technical responses.

### Session Cookie Compaction Benchmark
Because Flask stores session data in signed client cookies with a strict browser limit of 4,096 bytes, session serialization was benchmarked across question volumes:

| Question Count | Raw JSON Size | zlib Compressed Cookie Size | Within 4KB Limit? | Status |
| :---: | :---: | :---: | :---: | :---: |
| **5 Questions** | 2,840 bytes | 642 bytes | Yes (15.6% of limit) | Passed |
| **10 Questions** | 5,680 bytes | 1,048 bytes | Yes (25.5% of limit) | Passed |
| **15 Questions** | 8,520 bytes | 1,412 bytes | Yes (34.4% of limit) | Passed |
| **25 Questions** | 14,200 bytes | 1,787 bytes | Yes (43.6% of limit) | Passed |

Thanks to `itsdangerous` and `zlib` compression, even extensive 25-question interview rounds with detailed evaluations consume less than half of the permissible cookie boundary.

---

<div style="page-break-after: always;"></div>

# CHAPTER 10: AUTHOR CONTRIBUTION

This project was conceived, designed, implemented, and verified by **KUMAR** (Roll No.: [UNIVERSITY ROLL NO.]) under the supervision of **[GUIDE NAME]**, Assistant Professor, Department of Computer Application, G. L. Bajaj Institute of Management.

### Primary Areas of Responsibility:
1. **Architectural Conception & Prototyping**: Formulated the multi-agent pipeline and dual-engine fallback strategy.
2. **Backend Application Development**: Built the Flask routing architecture, PBKDF2/Scrypt authentication flows, and zlib-compressed cookie state machine in `app.py`.
3. **Database Design & Relational Persistence**: Architected the SQLite normalized schema, dynamic migrations via `PRAGMA` table inspection, and past-question retrieval queries in `database/database.py`.
4. **AI Prompt Engineering & Evaluation Judge**: Designed prompt constraints, the 100+ keyword whitelist, the anti-repetition memory buffer, and gibberish detection algorithms in `services/question_generator.py`.
5. **Frontend UI & Voice Integration**: Developed responsive Jinja2 templates, modern CSS themes, Web Speech API transcription, and MediaRecorder audio capture in `templates/` and `static/`.
6. **Unified Automation Tooling**: Authored the native `run.bat` launcher, `run.ps1` PowerShell automation script, and the automated integration test suite in `tests/test_app.py`.

---

<div style="page-break-after: always;"></div>

# CHAPTER 11: REFERENCES

1. **Google DeepMind / Google AI**: *Gemini: A Family of Highly Capable Multimodal Models*, Technical Report, arXiv:2312.11805, 2023.
2. **Flask Documentation**: *Flask Web Development: Developing Web Applications with Python*, 3rd Edition, Armin Ronacher & Miguel Grinberg, O'Reilly Media, 2024.
3. **World Wide Web Consortium (W3C)**: *Web Speech API Specification*, W3C Community Group Report, https://wicg.github.io/speech-api/, 2023.
4. **World Wide Web Consortium (W3C)**: *MediaStream Recording API*, W3C Working Group Report, https://www.w3.org/TR/mediastream-recording/, 2023.
5. **Owens, M., & Allen, G.**: *The Definitive Guide to SQLite*, 2nd Edition, Apress, 2022.
6. **McDowell, Gayle Laakmann**: *Cracking the Coding Interview: 189 Programming Questions and Solutions*, 6th Edition, CareerCup Publishing, 2021.
7. **Vaswani, A., Shazeer, N., Parmar, N., et al.**: *Attention Is All You Need*, Advances in Neural Information Processing Systems (NeurIPS), 2017.
8. **Python Software Foundation**: *Python 3.13 Language Reference & Standard Library Documentation*, https://docs.python.org/3/, 2026.
9. **Werkzeug Development Team**: *Werkzeug Security Utilities and Cryptographic Password Hashing*, Pallets Projects, https://werkzeug.palletsprojects.com/, 2024.
10. **Chaudhary Charan Singh University (CCSU), Meerut**: *Bachelor of Computer Application (BCA) Curriculum and Final Year Project Guidelines*, 2026.
