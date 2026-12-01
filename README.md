# InterviewBuddy - AI-Powered Mock Interview Platform

**BCA 4th Semester Project**  
**Technologies Used**: Python, Flask, SQLite, Google Gemini AI, HTML/CSS/JavaScript

**Live demo** · [Try InterviewBuddy](https://interviewbuddy-y8uk.onrender.com/)

---

## 🎯 Project Overview

InterviewBuddy is an AI-powered mock interview platform that helps students and job seekers prepare for technical interviews. The application generates personalized questions based on role, skills, and experience level, and provides AI-powered feedback on answers.

---

## ✨ Key Features

- **User Authentication**: Register and login with secure password hashing
- **Personalized Interview Setup**: Customize by role, skills, experience, and difficulty
- **AI Question Generation**: Google Gemini generates realistic technical questions
- **Final Interview Report**: AI evaluates each answer and reveals scores, feedback, and model answers after the last question
- **Performance Tracking**: Track interview history and score progression
- **Skill Progress**: View average scores and change between practice sessions
- **Sample Report**: Open `/demo/report` for a completed interview demonstration without an API call
- **Resumable Interviews**: Submitted answers and the current text draft are saved server-side. Use **Save & exit** and resume from the dashboard, including after signing in again.
- **Focused Review**: The final report leads with three strengths and next steps; per-question details expand on demand. A prefilled practice action targets the lowest-scored question type.
- **Usability Check**: Use [USABILITY_TEST.md](USABILITY_TEST.md) to test the full journey with five classmates and record problems to fix.

---

## Screenshots

### Homepage

[![InterviewBuddy homepage with a preview of a Python interview question](docs/screenshots/homepage.png)](https://interviewbuddy-y8uk.onrender.com/)

### Sample interview report

[![Sample interview report showing the overall score, strengths, and next steps](docs/screenshots/sample-report.png)](https://interviewbuddy-y8uk.onrender.com/demo/report)

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+ installed
- Google Gemini API Key

### Installation

1. **Clone/Download the project**
   ```bash
   cd "mini project"
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # or: source venv/bin/activate  # Linux/Mac
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure API Key**
   ```bash
   # Create .env file
   copy .env.example .env
   
   # Edit .env and add your Gemini API key:
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

   For shared deployments, set a private random `SECRET_KEY` and an HTTPS
   `APP_URL`. The generated local signing key resets sessions on restart
   when `SECRET_KEY` is unset.

   To enable password recovery, set the `SMTP_*` values shown in
   `.env.example` using a mail provider that supports STARTTLS.

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Open in browser**
   Visit: http://127.0.0.1:5000

---

## 📋 Project Structure

```
mini project/
├── app.py                      # Flask application routes
├── database.py                   # Database operations
├── question_generator.py         # AI question generation
├── requirements.txt              # Python dependencies
├── README.md                     # This file
├── templates/                    # HTML templates
│   ├── index.html               # Landing page
│   ├── login.html               # Login page
│   ├── register.html            # Registration page
│   ├── dashboard.html           # User dashboard
│   ├── interview_setup.html     # Interview configuration
│   ├── interview_room.html      # Interview interface
│   └── interview_complete.html  # Results page
├── database/
│   └── interviewbuddy.db        # SQLite database
├── services/
│   └── question_generator.py    # Question generation logic
└── tests/
    └── test_app.py              # Test suite
```

---

## 🎓 Academic Use

This project demonstrates:
- Web application development using Flask
- Database management with SQLite
- API integration with Google Gemini AI
- User session and state management
- Secure password handling
- Responsive UI design

---

## 🔒 Security Features

- Password hashing using Werkzeug (PBKDF2/Scrypt)
- Parameterized SQL queries (SQL injection prevention)
- Session-based authentication with signed cookies
- No plaintext passwords stored in database

---

## 📝 Supported Technologies

The system supports questions in:
- **Programming Languages**: Python, Java, JavaScript, TypeScript, C++, C#, Go, Rust, etc.
- **Web Frameworks**: React, Angular, Vue, Flask, Django, Express, etc.
- **Databases**: SQL, MySQL, PostgreSQL, MongoDB, etc.
- **Cloud/DevOps**: AWS, Docker, Kubernetes, etc.
- **And many more technical skills**

---

## 🔧 Troubleshooting

**Problem**: Cannot connect to AI
- **Solution**: Check if GEMINI_API_KEY is set in .env file

**Problem**: Database error
- **Solution**: Delete `database/interviewbuddy.db` and restart the app

**Problem**: Record button not working
- **Solution**: Must be on HTTPS or localhost for browser security

---

## 📧 Contact / Submission

For academic purposes, this project demonstrates full-stack development with AI integration.

---

## © 2024 InterviewBuddy - Educational Project
