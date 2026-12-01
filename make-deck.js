const pptxgenjs = require("pptxgenjs");
const pres = new pptxgenjs();

pres.layout = "LAYOUT_16x9";
pres.author = "InterviewBuddy";
pres.company = "BCA 4th Semester Project";
pres.title = "InterviewBuddy - AI-Powered Mock Interview Platform";
pres.subject = "AI-Powered Mock Interview Platform";

const NAVY = "0F2A43";
const TEAL = "06B6D4";
const ACCENT = "22D3EE";
const LIGHT = "F8FAFC";
const WHITE = "FFFFFF";
const GREY = "64748B";
const GREEN = "10B981";

function addTitleBar(slide, text, sub) {
  slide.addText(text, {
    x: 0.6, y: 0.45, w: 11.5, h: 0.7,
    fontSize: 34, bold: true, color: NAVY, fontFamily: "Calibri",
  });
  if (sub) {
    slide.addText(sub, {
      x: 0.6, y: 1.1, w: 11.5, h: 0.4,
      fontSize: 16, color: GREY, fontFamily: "Calibri", italic: true,
    });
  }
}

function addCard(slide, x, y, w, h, title, body, iconColor) {
  slide.addShape(pptxgenjs.ShapeType.roundRect, {
    x, y, w, h, rectRadius: 0.12,
    fill: { color: WHITE }, line: { color: "E2E8F0", width: 1 },
    shadow: { type: "outer", color: "000000", offset: 4, blur: 8, transparency: 0.12 },
    lineType: "solid",
  });
  if (iconColor) {
    slide.addShape(pptxgenjs.ShapeType.ellipse, {
      x: x + 0.3, y: y + 0.3, w: 0.55, h: 0.55,
      fill: { color: iconColor }, line: { color: "none" },
    });
  }
  slide.addText(title, {
    x: iconColor ? x + 1.0 : x + 0.3, y: y + 0.25, w: w - 0.6, h: 0.5,
    fontSize: 17, bold: true, color: NAVY, fontFamily: "Calibri",
  });
  slide.addText(body, {
    x: iconColor ? x + 1.0 : x + 0.3, y: y + 0.85, w: w - 0.6, h: h - 1.0,
    fontSize: 13, color: GREY, fontFamily: "Calibri", lineSpacing: 1.15,
  });
}

// ============================================================
// SLIDE 1 — TITLE (dark)
// ============================================================
{
  const s = pres.addSlide();
  s.background = { color: NAVY };
  s.addShape(pptxgenjs.ShapeType.rect, {
    x: 0, y: 0, w: 13.333, h: 7.5,
    fill: { color: NAVY }, line: { color: "none" },
  });
  s.addShape(pptxgenjs.ShapeType.rect, {
    x: 0, y: 5.6, w: 13.333, h: 0.12,
    fill: { color: ACCENT }, line: { color: "none" },
  });
  s.addText("INTERVIEWBUDDY", {
    x: 0.9, y: 2.1, w: 11.5, h: 1.6,
    fontSize: 60, bold: true, color: WHITE, fontFamily: "Calibri", align: "center",
  });
  s.addText("AI-Powered Mock Interview Platform", {
    x: 0.9, y: 3.7, w: 11.5, h: 0.7,
    fontSize: 24, color: ACCENT, fontFamily: "Calibri", align: "center",
  });
  s.addText("Personalized questions · AI feedback · Track your progress", {
    x: 0.9, y: 4.5, w: 11.5, h: 0.5,
    fontSize: 15, color: "CBD5E1", fontFamily: "Calibri", align: "center",
  });
  s.addText("BCA 4th Semester Project  ·  Python · Flask · Google Gemini AI", {
    x: 0.9, y: 6.3, w: 11.5, h: 0.5,
    fontSize: 14, color: "94A3B8", fontFamily: "Calibri", align: "center",
  });
}

// ============================================================
// SLIDE 2 — PROBLEM STATEMENT
// ============================================================
{
  const s = pres.addSlide();
  s.background = { color: LIGHT };
  addTitleBar(s, "The Problem", "Why InterviewBuddy exists");
  addCard(s, 0.6, 1.8, 5.9, 2.6,
    "Students struggle to prepare",
    "Freshers and students lack access to experienced interviewers who can conduct realistic, personalized mock interviews any time they need.",
    TEAL);
  addCard(s, 6.8, 1.8, 5.9, 2.6,
    "Generic platforms fall short",
    "Most mock interview tools either lack personalization or do not provide meaningful, constructive feedback on answers.",
    TEAL);
  addCard(s, 0.6, 4.6, 5.9, 2.2,
    "No progress tracking",
    "Learners cannot measure improvement over multiple interview sessions or identify their weak areas.",
    TEAL);
  addCard(s, 6.8, 4.6, 5.9, 2.2,
    "Need 24/7 practice",
    "Interview preparation should be available anytime, at the learner's own pace and schedule.",
    TEAL);
}

// ============================================================
// SLIDE 3 — SOLUTION / ABOUT
// ============================================================
{
  const s = pres.addSlide();
  s.background = { color: WHITE };
  addTitleBar(s, "The Solution", "InterviewBuddy — practice smarter, interview better");
  addCard(s, 0.6, 1.7, 6.0, 5.0,
    "AI-powered mock interviews",
    "InterviewBuddy generates personalized technical questions based on your role, skills, and experience level using Google Gemini AI — then evaluates your answers and gives you detailed, constructive feedback.",
    GREEN);
  addCard(s, 6.7, 1.7, 6.0, 2.4,
    "Who it's for",
    "Students, freshers, and job seekers preparing for technical interviews across any programming language, framework, or domain.",
    GREEN);
  addCard(s, 6.7, 4.3, 6.0, 2.4,
    "What you get",
    "Personalized question sets, real-time answer evaluation, performance insights, and a full interview history to track improvement over time.",
    GREEN);
}

// ============================================================
// SLIDE 4 — KEY FEATURES
// ============================================================
{
  const s = pres.addSlide();
  s.background = { color: LIGHT };
  addTitleBar(s, "Key Features", "Everything you need to prepare with confidence");
  addCard(s, 0.6, 1.7, 4.0, 2.6, "User Authentication", "Secure register & login with password hashing. No plaintext passwords stored.", TEAL);
  addCard(s, 4.7, 1.7, 4.0, 2.6, "Personalized Setup", "Choose role, skills, experience level, difficulty, and question count.", TEAL);
  addCard(s, 8.8, 1.7, 4.0, 2.6, "AI Question Generation", "Google Gemini creates realistic, non-generic technical questions tailored to you.", TEAL);
  addCard(s, 0.6, 4.5, 4.0, 2.4, "Real-time Evaluation", "AI evaluates your answers and scores them with actionable feedback.", TEAL);
  addCard(s, 4.7, 4.5, 4.0, 2.4, "Performance Tracking", "Track interview history and watch your scores improve over time.", TEAL);
  addCard(s, 8.8, 4.5, 4.0, 2.4, "Voice Recording", "Record your spoken answers for a more realistic interview experience.", TEAL);
}

// ============================================================
// SLIDE 5 — HOW IT WORKS
// ============================================================
{
  const s = pres.addSlide();
  s.background = { color: WHITE };
  addTitleBar(s, "How It Works", "From practice to improvement");
  const steps = [
    ["01", "Choose your interview", "Select your role, skills, experience and difficulty."],
    ["02", "Practice", "Answer personalized AI-generated interview questions."],
    ["03", "Evaluate", "Review AI feedback and your score on every answer."],
    ["04", "Improve", "Use insights to prepare for your next interview."],
  ];
  steps.forEach(([num, title, body], i) => {
    const x = 0.9 + i * 3.05;
    s.addShape(pptxgenjs.ShapeType.ellipse, {
      x: x + 1.25, y: 1.9, w: 0.8, h: 0.8,
      fill: { color: NAVY }, line: { color: "none" },
    });
    s.addText(num, {
      x: x + 1.25, y: 2.0, w: 0.8, h: 0.6,
      fontSize: 20, bold: true, color: WHITE, align: "center",
    });
    s.addText(title, {
      x: x, y: 3.0, w: 3.0, h: 0.5,
      fontSize: 17, bold: true, color: NAVY, align: "center",
    });
    s.addText(body, {
      x: x, y: 3.6, w: 3.0, h: 1.2,
      fontSize: 13, color: GREY, align: "center", lineSpacing: 1.2,
    });
  });
}

// ============================================================
// SLIDE 6 — TECHNOLOGY STACK
// ============================================================
{
  const s = pres.addSlide();
  s.background = { color: LIGHT };
  addTitleBar(s, "Technology Stack", "Modern tools behind InterviewBuddy");
  const stacks = [
    ["Backend", "Python · Flask 3.1.3", TEAL],
    ["Database", "SQLite 3", TEAL],
    ["AI Integration", "Google Gemini Pro", TEAL],
    ["Frontend", "HTML5 · CSS3 · JavaScript · Jinja2", TEAL],
    ["Security", "Werkzeug password hashing · Parameterized queries · Signed sessions", TEAL],
  ];
  stacks.forEach(([label, value], i) => {
    const y = 1.8 + i * 1.05;
    s.addText(label, {
      x: 0.9, y, w: 2.2, h: 0.5,
      fontSize: 15, bold: true, color: NAVY,
    });
    s.addText(value, {
      x: 3.2, y, w: 9.2, h: 0.5,
      fontSize: 14, color: GREY,
    });
  });
}

// ============================================================
// SLIDE 7 — SECURITY
// ============================================================
{
  const s = pres.addSlide();
  s.background = { color: WHITE };
  addTitleBar(s, "Security & Best Practices", "Built to protect user data");
  addCard(s, 0.6, 1.8, 6.0, 2.4, "Password Hashing", "Passwords are hashed using Werkzeug (PBKDF2/Scrypt) — never stored in plaintext.", GREEN);
  addCard(s, 6.7, 1.8, 6.0, 2.4, "SQL Injection Prevention", "All database queries use parameterized statements.", GREEN);
  addCard(s, 0.6, 4.4, 6.0, 2.4, "Session Protection", "Signed session cookies prevent session tampering.", GREEN);
  addCard(s, 6.7, 4.4, 6.0, 2.4, "No Sensitive Data Leak", "API keys and secrets are kept in environment variables (.env).", GREEN);
}

// ============================================================
// SLIDE 8 — LIVE DEMO
// ============================================================
{
  const s = pres.addSlide();
  s.background = { color: LIGHT };
  addTitleBar(s, "Live Demo", "See InterviewBuddy in action");
  s.addText("Website: https://interviewbuddy-demo.onrender.com", {
    x: 0.9, y: 1.9, w: 11.5, h: 0.5,
    fontSize: 16, bold: true, color: TEAL,
  });
  s.addText("Deployed free on Render · Search 'InterviewBuddy' on Google", {
    x: 0.9, y: 2.4, w: 11.5, h: 0.4,
    fontSize: 13, color: GREY, italic: true,
  });
  s.addText("Try it: Register → Set up an interview → Practice → Get AI feedback", {
    x: 0.9, y: 3.0, w: 11.5, h: 0.4,
    fontSize: 13, color: NAVY, bold: true,
  });
}

// ============================================================
// SLIDE 9 — THANK YOU
// ============================================================
{
  const s = pres.addSlide();
  s.background = { color: NAVY };
  s.addText("Thank You", {
    x: 0.9, y: 2.4, w: 11.5, h: 1.2,
    fontSize: 50, bold: true, color: WHITE, align: "center",
  });
  s.addText("Questions? Let's connect.", {
    x: 0.9, y: 3.7, w: 11.5, h: 0.5,
    fontSize: 20, color: ACCENT, align: "center",
  });
  s.addText("InterviewBuddy — AI-Powered Mock Interview Platform  ·  BCA 4th Semester", {
    x: 0.9, y: 6.2, w: 11.5, h: 0.4,
    fontSize: 14, color: "94A3B8", align: "center",
  });
}

const out = "InterviewBuddy_Presentation.pptx";
pres.writeFile({ fileName: out }).then(() => {
  console.log("Wrote", out);
});
