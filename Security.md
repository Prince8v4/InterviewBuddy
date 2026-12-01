# InterviewBuddy — Application Security Guide

This document outlines the security architecture, threat model, mitigation strategies, and production hardening guidelines for the **InterviewBuddy** platform.

---

## 1. Security Architecture Summary

InterviewBuddy implements defense-in-depth security principles across every layer of the application:

```mermaid
graph LR
    User([User / Browser]) -->|HTTPS / TLS| Gate[Network & Origin Boundary]
    Gate -->|Werkzeug Cryptography| Auth[Auth & Session Layer]
    Auth -->|Parameterized SQL| DB[(SQLite Database)]
    Auth -->|Prompt Isolation & Whitelist| AI[LLM & AI Services]
```

---

## 2. Authentication & Credential Security

### 2.1 Password Hashing
* **Algorithm**: Passwords are cryptographically hashed using **Werkzeug's security routines** (`generate_password_hash` and `check_password_hash`), utilizing salted **Scrypt / PBKDF2:SHA256**.
* **Plaintext Storage**: Plaintext passwords are never stored, logged, or serialized into database files.
* **Length Validation**: Enforces a strict minimum of 6 characters at both HTML form and backend validation stages.

### 2.2 Session Security
* **Tamper-Evident Signatures**: Flask sessions are cryptographically signed using `SECRET_KEY`. Any client-side tampering of user IDs or session states immediately invalidates the cookie.
* **Server-Side Interview State**: The signed cookie carries an interview draft ID. SQLite stores questions, answers, and evaluations and checks the draft owner on each lookup.
* **State Isolation**: Login and logout clear the browser session.

### 2.3 Password Recovery
* InterviewBuddy sends recovery links through a configured STARTTLS SMTP account.
* SQLite stores a hash of each reset token. Tokens expire after 10 minutes, and the password update consumes the token in the same transaction.

---

## 3. Database Security & Injection Prevention

### 3.1 100% Parameterized Queries
All database interactions across [database/database.py](file:///c:/Users/kumar/OneDrive/Desktop/mini%20project/database/database.py) and [app.py](file:///c:/Users/kumar/OneDrive/Desktop/mini%20project/app.py) utilize parameterized placeholders (`?`).

```python
# CORRECT & SECURE: Parameterized query prevents SQL Injection
cursor = connection.execute(
    "SELECT * FROM users WHERE email = ?",
    (email,)
)

# VULNERABILITY PREVENTION: String concatenation is strictly prohibited
# connection.execute(f"SELECT * FROM users WHERE email = '{email}'") # NEVER USED
```

### 3.2 Relational Integrity & Access Control
* **Foreign Key Constraints**: `interviews` references `users(id)`, and `interview_responses` references `interviews(id)`. Orphaned responses cannot be created.
* **Data Isolation**: All user-facing statistics queries (`SELECT * FROM interviews WHERE user_id = ?`) filter strictly by the authenticated `session["user_id"]`. Candidates cannot access or modify other candidates' practice records.

---

## 4. AI & Prompt Injection Mitigations

### 4.1 Input Sanitization & Whitelisting
To prevent prompt injection, model jailbreaking, or denial-of-service via massive text payloads:
1. **Skill Guard Whitelist**: The candidate's technical skills input is parsed into distinct boundary tokens and matched against a whitelist of recognized engineering disciplines. Arbitrary system commands or adversarial prompts are rejected before reaching the LLM.
2. **Strict Range Constraints**: Interview question counts are constrained strictly between **5 and 30 questions**, preventing token exhaustion or high API billing spikes.

### 4.2 Anti-Hallucination & Gibberish Defense
* Candidate answers are inspected by `_looks_like_gibberish()` to detect meaningless inputs, zero-vowel keyboard mashing, or nonsensical repetition.
* Detected gibberish is penalized with scores between 0–10, preventing candidates from gaming the AI grader with random text.

### 4.3 API Key Management
* Gemini API keys (`GEMINI_API_KEY` or `GOOGLE_API_KEY`) are accessed strictly through environment variables (`os.getenv`).
* No API keys or external secrets are hardcoded in the codebase or checked into version control.

---

## 5. Client-Side & Media Security

### 5.1 Microphone & Audio Privacy
* **Explicit User Permission**: The application invokes `navigator.mediaDevices.getUserMedia({ audio: true })` only when the candidate clicks **Record Answer**.
* **Zero Remote Audio Streaming**: Voice recordings are captured purely locally inside the user's browser using `MediaRecorder` into memory blobs (`Blob(..., { type: 'audio/webm' })`). Audio files are never transmitted to unverified external cloud endpoints.
* **Stream Teardown**: When recording stops or the browser page unloads (`beforeunload`), all active media tracks are stopped:
  ```javascript
  audioStream.getTracks().forEach(track => track.stop());
  ```

### 5.2 Cross-Site Scripting (XSS) Prevention
* Jinja2 auto-escaping is enabled by default across all template files. Dynamic candidate data (role names, answers, feedback strings) are automatically escaped during HTML rendering.

---

## 6. Production Hardening Checklist

When deploying InterviewBuddy to production, implement the following configuration changes:

```mermaid
flowchart TD
    A[Production Deployment] --> B[Set Environment SECRET_KEY]
    A --> C[Enforce HTTPS / SSL Certificate]
    A --> D[Set Cookie Flags: Secure & SameSite]
    A --> E[Deploy behind WSGI Server: Gunicorn / Waitress]
    A --> F[Configure Rate Limiting: Flask-Limiter]
```

### Checklist Actions:
1. Set `SECRET_KEY` to a private random value shared by every application worker.
   ```bash
   # Linux/macOS
   export SECRET_KEY=$(python -c 'import secrets; print(secrets.token_hex(32))')
   # Windows PowerShell
   $env:SECRET_KEY = (python -c 'import secrets; print(secrets.token_hex(32))')
   ```
2. Set `APP_URL` to the public HTTPS address to enable secure session cookies. The app uses `HttpOnly` and `SameSite=Lax` on session cookies.
3. **Run with Production WSGI Server**: Avoid `app.run(debug=True)` in production. Deploy using **Gunicorn** or **Waitress**:
   ```bash
   waitress-serve --listen=0.0.0.0:5000 app:app
   ```
4. **HTTPS / TLS Requirement**: Modern browsers restrict the Web Speech API and `getUserMedia` exclusively to **HTTPS** origins or `localhost`. Production domains must have valid TLS certificates.
