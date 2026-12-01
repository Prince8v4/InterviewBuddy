from pathlib import Path
from math import atan2, cos, sin
from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / '.report-build'
SCREEN = BUILD / 'screenshots'
OUT = ROOT / 'InterviewBuddy_Project_Report_60_Plus_Pages.docx'
BLUE = (27, 69, 145)
FONT = 'Times New Roman'


def diagram(name, boxes, edges, footer=''):
    im = Image.new('RGB', (1600, 900), '#FFFFFF')
    d = ImageDraw.Draw(im)
    font = ImageFont.truetype('C:/Windows/Fonts/times.ttf', 26)
    small = ImageFont.truetype('C:/Windows/Fonts/times.ttf', 21)
    bold = ImageFont.truetype('C:/Windows/Fonts/timesbd.ttf', 31)
    for key, (x,y,w,h,title,lines) in boxes.items():
        d.rounded_rectangle((x,y,x+w,y+h),radius=18,fill='#EFF4FC',outline='#1B4591',width=3)
        d.text((x+18,y+13),title,font=bold,fill='#102A54')
        for i,line in enumerate(lines):
            d.text((x+18,y+54+i*29),line,font=small,fill='#283C5B')
    for a,b,label in edges:
        ax,ay,aw,ah,*_=boxes[a]
        bx,by,bw,bh,*_=boxes[b]
        p=(ax+aw/2,ay+ah/2); q=(bx+bw/2,by+bh/2)
        dx=q[0]-p[0];dy=q[1]-p[1]
        if abs(dx)>abs(dy):
            p=(ax+(aw if dx>0 else 0),ay+ah/2);q=(bx+(0 if dx>0 else bw),by+bh/2)
        else:
            p=(ax+aw/2,ay+(ah if dy>0 else 0));q=(bx+bw/2,by+(0 if dy>0 else bh))
        d.line((p,q),fill='#4974B3',width=4)
        angle=atan2(q[1]-p[1],q[0]-p[0]);size=15
        d.polygon([q,(q[0]-size*cos(angle-.5),q[1]-size*sin(angle-.5)),(q[0]-size*cos(angle+.5),q[1]-size*sin(angle+.5))],fill='#4974B3')
        if label:
            mx=(p[0]+q[0])/2;my=(p[1]+q[1])/2
            bb=d.textbbox((0,0),label,font=small);tw=bb[2]-bb[0]
            d.rectangle((mx-tw/2-6,my-14,mx+tw/2+6,my+15),fill='white')
            d.text((mx-tw/2,my-13),label,font=small,fill='#1B4591')
    if footer:
        d.text((45,850),footer,font=font,fill='#475569')
    target=BUILD/(name+'.png');im.save(target);return target


def make_diagrams():
    return {
        'flow':diagram('flowchart',{
            'a':(45,80,300,125,'Sign in',['Candidate identity']),
            'b':(465,80,300,125,'Configure',['Role, skills, count']),
            'c':(885,80,315,125,'Generate',['Gemini or local bank']),
            'd':(885,355,315,125,'Answer',['Text or voice input']),
            'e':(465,355,300,125,'Evaluate',['Gemini or local judge']),
            'f':(45,355,300,125,'Advance',['Save answer in draft']),
            'g':(45,640,300,125,'Finish',['Persist interview']),
            'h':(465,640,300,125,'Review',['Final report only']),
        },[('a','b',''),('b','c',''),('c','d',''),('d','e',''),('e','f',''),('f','g','last question'),('g','h','')],
        'Figure 1. Candidate interview flow; intermediate scores remain hidden.'),
        'er':diagram('er_diagram',{
            'u':(50,70,390,190,'USERS',['id (PK), name, email (unique)','password hash, created_at']),
            'd':(605,55,470,180,'INTERVIEW_DRAFTS',['id (PK), user_id (FK)','answered, data, updated_at']),
            'i':(50,400,450,190,'INTERVIEWS',['id (PK), user_id (FK), role','skills, type, level, count, date']),
            'r':(690,400,560,215,'INTERVIEW_RESPONSES',['id (PK), interview_id (FK)','question, answer, score, rating','feedback, strengths, tips, ideal answer']),
            'p':(1170,55,380,180,'PASSWORD_RESET_TOKENS',['id (PK), email, token hash','expires_at, created_at']),
        },[('u','d','1 to many'),('u','i','1 to many'),('i','r','1 to many'),('u','p','email')],
        'Figure 2. Logical ER diagram based on SQLite tables.'),
        'dfd1':diagram('dfd_level_1',{
            'c':(50,330,300,150,'Candidate',['Setup and answers']),
            'w':(505,330,380,150,'1. Web application',['Validate and orchestrate']),
            'a':(1070,65,430,150,'2. AI services',['Questions and evaluations']),
            's':(1070,570,430,150,'3. SQLite data',['Drafts and history']),
        },[('c','w','forms'),('w','a','prompts'),('w','s','records')],
        'Figure 3. Level 1 data flow: candidate, application, AI, and storage.'),
        'dfd2':diagram('dfd_level_2',{
            'a':(40,75,310,150,'1.1 Setup',['Validate role and skills']),
            'b':(460,75,310,150,'1.2 Questions',['Generate and exclude repeats']),
            'c':(880,75,390,150,'1.3 Draft',['Store question set']),
            'd':(880,385,390,150,'1.4 Answer',['Autosave typed response']),
            'e':(460,385,310,150,'1.5 Evaluation',['Judge answer content']),
            'f':(40,385,310,150,'1.6 Report',['Summary and details']),
        },[('a','b',''),('b','c',''),('c','d',''),('d','e',''),('e','f','')],
        'Figure 4. Level 2 decomposition of the interview workflow.'),
        'dfd3':diagram('dfd_level_3',{
            'a':(35,70,315,140,'1.5.1 Normalize',['Question and answer']),
            'b':(455,70,315,140,'1.5.2 Guard',['Gibberish screening']),
            'c':(875,70,325,140,'1.5.3 Gemini',['Structured evaluation']),
            'd':(875,375,325,140,'1.5.4 Fallback',['Local rubric if needed']),
            'e':(455,375,315,140,'1.5.5 Validate',['Score and schema']),
            'f':(35,375,315,140,'1.5.6 Store',['Advance draft']),
            'g':(35,650,315,140,'1.5.7 Reveal',['Final report']),
        },[('a','b',''),('b','c','valid input'),('c','d','API unavailable'),('d','e',''),('e','f',''),('f','g','after final')],
        'Figure 5. Level 3 decomposition of answer evaluation and release.'),
    }


doc=Document()
doc.styles.add_style('Footnote Text', WD_STYLE_TYPE.PARAGRAPH)
sec=doc.sections[0]
sec.page_width=Inches(8.5);sec.page_height=Inches(11)
sec.top_margin=Inches(.82);sec.bottom_margin=Inches(.8)
sec.left_margin=Inches(1);sec.right_margin=Inches(1)
sec.header_distance=Inches(.36);sec.footer_distance=Inches(.38)

for name in ['Normal','Title','Heading 1','Heading 2','Heading 3','Subtitle','Footnote Text']:
    st=doc.styles[name]
    st.font.name=FONT;st.font.size=Pt(12);st.font.color.rgb=RGBColor(0,0,0)
    st.element.get_or_add_rPr().rFonts.set(qn('w:eastAsia'),FONT)
    st.paragraph_format.line_spacing=1
    st.paragraph_format.space_after=Pt(6)
for name in ['Title','Heading 1','Heading 2','Heading 3']:
    doc.styles[name].font.bold=True
    doc.styles[name].paragraph_format.keep_with_next=True

header=sec.header.paragraphs[0]
header.text='InterviewBuddy Project Report'
header.alignment=WD_ALIGN_PARAGRAPH.RIGHT
for run in header.runs:run.font.name=FONT;run.font.size=Pt(12)
footer=sec.footer.paragraphs[0]
footer.alignment=WD_ALIGN_PARAGRAPH.CENTER
fld=OxmlElement('w:fldSimple');fld.set(qn('w:instr'),'PAGE');footer._p.append(fld)

def para(text='',style=None,spacing=1,align=None,after=6):
    p=doc.add_paragraph(style=style)
    p.paragraph_format.line_spacing=spacing
    p.paragraph_format.space_after=Pt(after)
    if align is not None:p.alignment=align
    r=p.add_run(text);r.font.name=FONT;r.font.size=Pt(12)
    return p

def heading(text,level=1,new_page=False):
    if new_page:doc.add_page_break()
    return para(text,style=f'Heading {level}',after=8)

def bullets(items):
    for item in items:para(item,style='List Bullet',after=3)

def table(headers,rows,widths=None):
    t=doc.add_table(rows=1, cols=len(headers));t.style='Table Grid';t.alignment=WD_TABLE_ALIGNMENT.CENTER
    for i,h in enumerate(headers):
        c=t.rows[0].cells[i];c.text=h
        for r in c.paragraphs[0].runs:r.bold=True;r.font.name=FONT;r.font.size=Pt(12)
    for row in rows:
        cells=t.add_row().cells
        for i,v in enumerate(row):
            cells[i].text=str(v);cells[i].vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.TOP
            for p in cells[i].paragraphs:
                p.paragraph_format.line_spacing=1;p.paragraph_format.space_after=Pt(0)
                for r in p.runs:r.font.name=FONT;r.font.size=Pt(12)
    if widths:
        for row in t.rows:
            for c,w in zip(row.cells,widths):c.width=Inches(w)
    doc.add_paragraph()
    return t

def figure(path,caption,width=6.4):
    p=doc.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.CENTER;p.paragraph_format.space_after=Pt(3)
    p.add_run().add_picture(str(path),width=Inches(width))
    para(caption,align=WD_ALIGN_PARAGRAPH.CENTER,after=10)

def front_page(title,paragraphs,signature=None):
    if len(doc.paragraphs)>0:doc.add_page_break()
    para(title,style='Title',spacing=2,align=WD_ALIGN_PARAGRAPH.CENTER,after=24)
    for text in paragraphs:para(text,spacing=2,align=WD_ALIGN_PARAGRAPH.CENTER if title=='PROJECT REPORT' else None,after=14)
    if signature:
        para('',spacing=2,after=25)
        para(signature,spacing=2,after=12)

front_page('PROJECT REPORT',[
    'INTERVIEWBUDDY: AI-POWERED MOCK INTERVIEW PLATFORM',
    'Submitted in partial fulfilment of the requirements for the degree of Bachelor of Computer Applications',
    'Presented by Prince Kumar',
    'Roll Number: 241117106173',
    'Under the guidance of Ms. Shabnam Sharma',
    'G. L. Bajaj Institute of Management, Greater Noida',
    'Chaudhary Charan Singh University, Meerut',
    'December 2026',
])
front_page('DECLARATION',[
    'I, Prince Kumar, declare that the project report titled “InterviewBuddy: AI-Powered Mock Interview Platform” describes work carried out by me for the Bachelor of Computer Applications minor project. The implementation, diagrams, tests, and observations in this report are based on the accompanying project files. External technical material is acknowledged in the references.',
    'This report has not been submitted by me for another degree or award. Screenshots use a demonstration account and contain illustrative answers rather than personal user data.',
], 'Place: Greater Noida                         Date: December 2026\n\nStudent signature: ____________________\nPrince Kumar (241117106173)')
front_page('CERTIFICATE',[
    'This is to certify that the project titled “InterviewBuddy: AI-Powered Mock Interview Platform” has been prepared by Prince Kumar, Roll Number 241117106173, under the guidance of Ms. Shabnam Sharma for the Bachelor of Computer Applications minor project.',
    'The guide may review and approve this report according to the institute’s submission requirements.',
], 'Guide signature: ____________________\nMs. Shabnam Sharma\n\nDepartment / institute seal: ____________________')
front_page('ACKNOWLEDGEMENT',[
    'I thank Ms. Shabnam Sharma for guidance during the development of InterviewBuddy. I also thank the Department of Computer Applications at G. L. Bajaj Institute of Management for the opportunity to complete this minor project.',
    'The project gave me practical experience in web application design, database persistence, automated testing, prompt construction, and user interface review. I am grateful to classmates who discussed interview preparation needs and to the authors of the official technical documentation cited in this report.',
], 'Prince Kumar\nRoll Number: 241117106173')

heading('CONTENTS',new_page=True)
for text in ['Abstract','Introduction','Literature Review','Objective','Exploring Data','Flowchart and ER Diagram','DFD Level 1, Level 2 and Level 3','Source Code','Screen Shot of Running Project','Project Outcome','Result','Author Contribution','References']:
    para(text,after=4)

heading('ABSTRACT',new_page=True)
for text in [
    'InterviewBuddy is a web-based mock interview platform intended for students and early-career candidates. A candidate selects a target role, technical skills, experience level, interview type, difficulty, and the number of questions. The application prepares a question set, presents one question at a time, records the candidate’s response, and releases scores and feedback only after the final question. This timing protects the realism of the practice session.',
    'The implementation uses Flask for routing and session control, SQLite for user and interview records, Jinja templates for pages, and JavaScript for answer entry, recording, and autosave. A Google Gemini integration can generate questions and evaluate answers. If the external API is unavailable, local question and evaluation logic keeps the interview flow operational. The browser’s speech features support spoken responses when the browser permits them.',
    'Interview drafts are stored on the server. The signed cookie identifies the user and the active draft rather than carrying a thirty-question payload. Submitted answers and the current text draft can be resumed after the user returns. On completion, the application saves a report containing scores, strengths, improvement steps, and model answers. A dashboard summarizes recent interviews, skill-tagged averages, and the change between recent scores.',
    'The report documents the design, data entities, process flow, source-code excerpts, screenshots of an isolated demonstration run, and observed automated test results. The current test suite passed 18 tests, including a thirty-question interview and draft recovery. The screenshots use a demo account and illustrative scores. Live Gemini delivery and SMTP mail delivery are outside the evidence presented here.',
]:para(text)
table(['Aspect','Implemented approach'],[
    ('Input','Role, skills, experience, type, difficulty, 5–30 questions'),
    ('Question source','Gemini response with validation; local expert bank fallback'),
    ('Evaluation','Per-answer score and structured feedback; final-session reveal'),
    ('Persistence','SQLite interviews, responses and resumable drafts'),
    ('Output','Final report and progress dashboard'),
])

heading('INTRODUCTION',new_page=True)
heading('Background',2)
for text in [
    'Interview preparation is often fragmented. A candidate may read lists of questions, practise answers alone, and receive no consistent record of strengths or gaps. InterviewBuddy treats practice as a repeated cycle: choose a target, answer a coherent set of questions, review feedback, and practise again. The product is designed as a college minor project with a small, understandable technology stack.',
    'A mock interview differs from a question bank because it has continuity. The candidate commits to a role and question count, moves through the set, and sees feedback after completion. The application therefore needs both content generation and dependable session state. The latter is important for longer sessions, including the supported thirty-question case.',
]:para(text)
heading('Problem Statement',2)
bullets([
    'Static question lists may not match the candidate’s role or selected technologies.',
    'Immediate display of ideal answers can influence later answers in the same practice round.',
    'A long session can be lost if the browser is closed before completion unless state is saved.',
    'Feedback is difficult to act on when repeated points are displayed under several headings.',
    'A candidate needs a record of past performance to decide what to practise next.',
])
heading('Proposed System',2)
para('InterviewBuddy accepts a structured setup form, validates the technical skill input, generates a set of questions, and records one answer at a time. A server-side draft preserves progress. The evaluation service returns a standardized result, and the final report consolidates that result into a short overview and expandable question details. The dashboard links the report to the next practice action.')
heading('Scope and Boundaries',2)
table(['Included now','Outside current implementation'],[
    ('Technical, behavioral, situational and mixed interviews','Live human interviewer or proctor'),
    ('Typed answers and browser-assisted voice entry','Guaranteed cross-browser speech support'),
    ('Gemini integration and local fallback','Verified live API call in this report'),
    ('Final scoring and dashboard','Formal hiring decision or psychometric assessment'),
    ('SMTP password-reset support when configured','Verified live SMTP delivery in this report'),
])
heading('Technology Stack',2)
table(['Layer','Technology','Reason'],[
    ('Frontend','HTML, CSS, JavaScript, Jinja','Server-rendered pages and lightweight interaction'),
    ('Backend','Python and Flask','Routes, validation, sessions, orchestration'),
    ('AI integration','Google GenAI SDK','Question and answer evaluation calls'),
    ('Persistence','SQLite','Transactional local relational storage'),
    ('Security','Werkzeug hashing, signed session','Credential and session protection'),
    ('Testing','unittest and Flask test client','Offline route and flow verification'),
])
heading('How a Candidate Uses the System',2)
for i,text in enumerate([
    'Create an account and sign in.',
    'Select a role, skills, experience level, interview type, difficulty, and question count.',
    'Read each question, type or dictate a response, and submit it.',
    'Leave and resume if necessary; the draft answer and submitted progress are retained.',
    'Complete the set, read the consolidated report, and choose a focused next round.',
],1):para(f'{i}. {text}')

heading('LITERATURE REVIEW',new_page=True)
heading('Web Application Foundation',2)
para('Flask provides request routing, template rendering and a signed session interface. Its documentation explains that the session cookie is signed rather than encrypted, so large private interview content should be kept on the server; InterviewBuddy keeps only identity and a draft identifier in the cookie. [[FN_FLASK]]')
para('The Flask security documentation also describes cookie options such as Secure, HttpOnly and SameSite. InterviewBuddy sets HttpOnly and SameSite=Lax, and enables Secure when APP_URL uses HTTPS. The project’s development server is suitable for local demonstration, while production deployment needs a suitable WSGI server and HTTPS. [[FN_FLASKSEC]]')
heading('Generative Question and Evaluation Services',2)
para('Generative models can return role-specific questions and structured evaluation text, but output still needs validation. Google’s Gemini documentation describes JSON-oriented structured output. InterviewBuddy separately validates question types, counts, and repetition, and normalizes the evaluation schema before storing results. It uses local fallback logic when the API is unavailable. [[FN_GEMINI]]')
heading('Relational Storage and Recovery',2)
para('SQLite transactions allow related writes to be committed together. InterviewBuddy uses a draft table for an in-progress interview and a completed interview with response records for history. The application checks user ownership on draft and report lookups. The SQLite documentation also notes that foreign-key enforcement must be enabled on a connection to guarantee the declared relationships; the schema diagrams in this report show logical relationships rather than asserting runtime enforcement. [[FN_SQLITE]]')
heading('Voice Input and Security',2)
para('The Web Speech API exposes speech recognition to web applications. Browser support and permission are environment-dependent, so typed entry remains the baseline path. The recording preview uses browser APIs and does not change the server-side text-answer contract. [[FN_SPEECH]]')
para('Password recovery requires care because responses can reveal whether an address exists and links can be replayed. OWASP recommends consistent messages and random, single-use, expiring tokens. InterviewBuddy stores a hash of the reset token, uses a ten-minute expiry, and only sends a link when SMTP configuration is available. [[FN_OWASP]]')
heading('Design Gap Addressed by InterviewBuddy',2)
para('The project combines personalization, a complete interview sequence, delayed feedback, recovery of long sessions, and progress review in one small application. This is a functional design choice, not a claim that its scoring is equivalent to a human hiring panel. A controlled user study would be needed to measure learning benefit or inter-rater reliability.')

heading('OBJECTIVE',new_page=True)
para('The main objective is to make role-specific interview practice accessible and actionable for a student using a standard web browser.')
table(['Objective','Implementation evidence','Acceptance check'],[
    ('Personalize questions','Setup fields and generator prompt','Requested count and type are respected'),
    ('Protect interview flow','Feedback held until completion','No score in intermediate question page'),
    ('Recover progress','SQLite draft and autosave endpoint','Current text returns after sign-in'),
    ('Evaluate answers','Structured score and feedback','Evaluation schema contains required fields'),
    ('Track progress','History and skill-tagged statistics','Dashboard shows recent sessions'),
    ('Support outage','Local question and evaluation fallback','Offline tests complete the round'),
])
heading('Functional Requirements',2)
bullets([
    'The candidate can register, sign in, and sign out.',
    'The setup form rejects invalid technical skills and question counts outside 5–30.',
    'The generator returns the requested number of questions and observes the selected type mix.',
    'The interview accepts non-empty answers and advances exactly one question per submission.',
    'The system does not reveal answer scores or model answers before completion.',
    'The final report displays an average, short takeaways, detailed answers, and a practice action.',
    'A user can reopen their own saved interview report and cannot open another user’s report.',
])
heading('Nonfunctional Requirements',2)
bullets([
    'The session cookie stays small even with a thirty-question interview.',
    'Passwords are hashed; password-reset tokens are hashed and expire.',
    'Browser focus is visible on key controls, and layouts adapt to phone widths.',
    'A missing Gemini key or service outage does not block a local practice round.',
    'The SQLite draft is associated with the authenticated user and current question number.',
])

heading('EXPLORING DATA',new_page=True)
heading('Data Sources and Boundaries',2)
para('InterviewBuddy does not depend on an imported public dataset. Its primary data is created by the candidate and the application during use: profile choices, generated questions, typed answers, evaluations, and completed interview metadata. The local expert question bank is source code rather than a separately versioned dataset. No real candidate answers were used for screenshots in this report.')
heading('Input Fields',2)
table(['Field','Type or range','Validation / meaning'],[
    ('Role','Preset or custom text','Target role for question framing'),
    ('Skills','Delimited technical terms','Checked against recognized coding skills'),
    ('Experience','Fresher to Senior','Depth calibration'),
    ('Interview type','Technical / Behavioral / Situational / Mixed','Question composition'),
    ('Difficulty','Easy / Medium / Hard','Prompt difficulty'),
    ('Question count','Integer 5–30','Bounded workload'),
    ('Answer','Non-empty text','Evaluated on submission; draft autosaved'),
])
heading('Question and Evaluation Records',2)
para('A question has text, interview type and difficulty. Each submitted response stores the question, answer, score, rating, feedback, strengths, weaknesses, missing points, improvement tips and an ideal answer. List-like evaluation fields are serialized as JSON in response columns. A report view consolidates duplicates across these fields so the candidate sees a short summary before detailed analysis.')
table(['Evaluation field','Purpose'],[
    ('score','Numeric result from 0 to 100'),('rating','Short verbal category'),
    ('feedback','Sentence-level critique'),('strengths','Correct or effective elements'),
    ('weaknesses / missing_points','Gaps in the answer'),
    ('improvement_tips','Recommended next action'),('ideal_answer','Reference response revealed at completion'),
])
heading('Database Entities',2)
for text in [
    'The users table holds identity and password hashes. The interviews table holds one completed session per row. The interview_responses table holds the answer and evaluation rows under an interview. The interview_drafts table holds in-progress question sets, answers, and the current typed response. The password_reset_tokens table stores one-way token digests and expiry times.',
    'The completed report is computed from stored response scores. For a dashboard skill average, the project associates an interview score with each skill selected for that interview; this is a useful practice trend, but it is not a per-skill grading model. The dashboard explicitly describes this distinction.',
]:para(text)
heading('Data Lifecycle',2)
for i,text in enumerate([
    'Registration inserts a user with a password hash.',
    'Setup validates the configuration and creates a server-side draft.',
    'Input autosave updates pending_answer for the current draft and question.',
    'Submission evaluates the answer, appends it to the draft, and increments the index.',
    'Final completion writes one interview and its response rows.',
    'The dashboard aggregates completed rows and offers a resume action for a valid draft.',
],1):para(f'{i}. {text}')
heading('Privacy and Test Data',2)
para('Screenshots in this report were captured with an isolated local SQLite database and a demonstration account. The records were created solely to show pages and should not be treated as measured candidate performance. The project’s .env file, API key, SMTP credentials and real interview database are not included in this report.')

diagrams=make_diagrams()
heading('FLOWCHART AND ER DIAGRAM',new_page=True)
para('The flowchart follows a candidate from authentication to the final report. Each submitted answer is evaluated and stored, but intermediate feedback stays hidden. The branch back to the next question repeats until the configured count has been reached.')
figure(diagrams['flow'],'Figure 1. Interview session flow.',6.4)
heading('ER Diagram',2,new_page=True)
para('The ER diagram maps the five SQLite tables. A user may own several drafts and completed interviews. An interview may contain several response rows. Password-reset records are tied to an email address rather than a foreign-key column in the current schema.')
figure(diagrams['er'],'Figure 2. Entity relationship diagram.',6.4)
para('The schema declares foreign-key relationships for interview ownership and responses. The application also enforces ownership in its queries. SQLite requires a foreign-key pragma for engine-level enforcement; the application should enable and verify that setting before a production deployment.')

heading('DFD LEVEL 1, LEVEL 2 AND LEVEL 3',new_page=True)
para('The data-flow diagrams decompose the same application at three levels. External actors and stores remain consistent: the candidate supplies configuration and answers; the Flask application coordinates the interaction; the AI service and database support it.')
figure(diagrams['dfd1'],'Figure 3. DFD Level 1: application boundary and external flows.',6.4)
heading('DFD Level 2',2,new_page=True)
para('Level 2 breaks the interview route into setup, generation, draft creation, answer capture, evaluation and reporting. A draft write occurs before the candidate can continue, which is why a page refresh can reconstruct the same question index.')
figure(diagrams['dfd2'],'Figure 4. DFD Level 2: interview subprocesses.',6.4)
heading('DFD Level 3',2,new_page=True)
para('Level 3 describes answer evaluation. The response is normalized, screened for meaningless input, sent to Gemini when available, or evaluated locally. The resulting structure is validated, stored, and revealed only when the final report is requested.')
figure(diagrams['dfd3'],'Figure 5. DFD Level 3: answer evaluation subprocess.',6.4)

heading('SOURCE CODE',new_page=True)
para('The following listing contains selected, current source-code excerpts from the project workspace. Line numbers refer to the source files as read for this report. Omissions between ranges are deliberate; the complete runnable files remain in the project directory. No .env file, API key, SMTP credential, or real database record is reproduced.')

def code_excerpt(relative, ranges, description):
    heading(relative,2,new_page=True)
    para(description)
    lines=(ROOT/relative).read_text(encoding='utf-8').splitlines()
    for lo,hi in ranges:
        para(f'Lines {lo}–{min(hi,len(lines))}',style='Heading 3',after=4)
        previous_blank=False
        for number in range(lo,min(hi,len(lines))+1):
            line=lines[number-1].rstrip()
            if not line:
                if previous_blank:continue
                previous_blank=True
            else:previous_blank=False
            p=para(f'{number:4d}  {line.expandtabs(4)}',after=0)
            p.paragraph_format.left_indent=Inches(.08)
            p.paragraph_format.line_spacing=1
    para('End of selected excerpt.',after=9)

code_excerpt('app.py',[(1,75),(396,470),(606,680),(953,1043)],
             'Flask configuration, authentication, setup, autosave, question progression and completion.')
code_excerpt('database/database.py',[(74,160),(605,706),(707,760)],
             'Schema, resumable draft operations, dashboard aggregation and anti-repetition history.')
code_excerpt('services/question_generator.py',[(111,190),(274,385),(501,615),(945,1020),(1654,1690)],
             'Skill guard, Gemini question generation, evaluator entry point, normalization, and local grading logic.')
code_excerpt('services/report_view.py',[(1,59)],
             'Deduplication and three-point report summaries.')
code_excerpt('services/email_service.py',[(1,49)],
             'SMTP configuration check and private password-reset email delivery.')
para('The interview room template and automated test suite are available in the project workspace. The excerpts above cover the server, database, AI service, report summary and recovery email paths; screenshots and observed test results follow.')

heading('SCREEN SHOT OF RUNNING PROJECT',new_page=True)
para('Figures 6–14 were captured in a local browser from an isolated demonstration server with a synthetic account. They show the current rendered application. The scores and answers shown are illustrative and are not experimental results.')
screen_items=[
    ('01-home.png','Figure 6. Home page and interview preview.'),
    ('02-login.png','Figure 7. Candidate sign-in form.'),
    ('03-dashboard.png','Figure 8. Dashboard with a resume action and recent performance.'),
    ('04-setup.png','Figure 9. Interview setup: role and technical skills.'),
    ('05-interview.png','Figure 10. Interview question, progress and saved draft status.'),
    ('06-report-overview.png','Figure 11. Completed interview score and concise takeaways.'),
    ('07-report-detail.png','Figure 12. Expanded question feedback and model answer.'),
    ('08-mobile-interview.png','Figure 13. Interview room at phone width.'),
    ('09-mobile-report.png','Figure 14. Final report at phone width.'),
]
for filename,caption in screen_items:
    heading(caption.split('. ')[1],2,new_page=True)
    path=SCREEN/filename
    if path.exists():figure(path,caption,6.4 if 'mobile' not in filename else 3.4)
    para('This screen is part of the local demonstration flow; no real candidate data is shown.')

heading('PROJECT OUTCOME',new_page=True)
para('The project produced a functional Flask application with authenticated users, configurable interview rounds, Gemini integration, local fallback logic, resumable server-side drafts, a final report and a progress dashboard. The report view now presents concise takeaways before detailed feedback. The source and screenshots demonstrate the implementation rather than merely describing a proposal.')
table(['Outcome','Evidence'],[
    ('Configurable practice','Role, skills, experience, type, difficulty and count in setup'),
    ('Long-session recovery','Draft table, autosave endpoint and resume link'),
    ('Feedback timing','Question pages hide scores until completion'),
    ('Persistence','Completed interview and response tables'),
    ('Actionable review','Top strengths, next steps and focused practice link'),
    ('Accessible interaction','Keyboard-reachable skill buttons, focus styles, mobile layouts'),
])
heading('Limitations and Future Work',2)
bullets([
    'The local evaluator is approximate; it is not a validated human-interviewer replacement.',
    'Speech recognition support depends on the browser and microphone permission.',
    'Live Gemini and SMTP calls were not included in the offline automated test evidence.',
    'The current skill average is based on interviews tagged with a skill rather than question-level skill attribution.',
    'A future coding round could execute submitted solutions in a sandbox.',
    'Resume parsing and two-way live voice interviews are future enhancements.',
])

heading('RESULT',new_page=True)
para('The automated test suite was run against the current project files. It passed 18 tests. Covered behavior includes skill validation, question counts and type composition, anti-repetition fallback, answer evaluation structure, password-reset token handling with mocked SMTP, authentication protection, draft autosave and recovery, and a thirty-question interview with a small signed cookie.')
table(['Check','Observed result'],[
    ('Automated tests','18 passed'),('Thirty-question flow','30 distinct questions and 30 saved responses in test'),
    ('Cookie size in test','Maximum below 512 characters'),('Intermediate feedback','Not present on question pages'),
    ('Draft recovery','Saved text restored after sign-in in test'),('Local screenshots','Nine demo captures created'),
])
para('These results establish that the tested local flows work under the test conditions. They do not measure learning effectiveness, production availability, external API reliability, or SMTP deliverability. A five-participant usability protocol is provided in USABILITY_TEST.md for a later user study.')

heading('AUTHOR CONTRIBUTION',new_page=True)
para('Prince Kumar designed and assembled the InterviewBuddy minor project, including the setup and interview workflow, Flask routes, SQLite persistence, AI integration and local fallback, report presentation, dashboard, and automated checks. The report, diagrams and isolated demonstration screenshots describe the project as it exists in the accompanying workspace. Ms. Shabnam Sharma is listed as project guide on the submission pages.')
para('The project uses third-party frameworks and reference documentation identified below. Generated questions and evaluations are application outputs; they are not claimed as original research data. Demonstration answers in this report are synthetic.')

heading('REFERENCES',new_page=True)
refs=[
    'Pallets Projects. “Flask Documentation.” https://flask.palletsprojects.com/en/stable/. Accessed 1 December 2026.',
    'Pallets Projects. “Security Considerations.” https://flask.palletsprojects.com/en/stable/web-security/. Accessed 1 December 2026.',
    'Google AI for Developers. “Gemini API Documentation.” https://ai.google.dev/gemini-api/docs. Accessed 1 December 2026.',
    'SQLite. “Transaction.” https://www.sqlite.org/lang_transaction.html. Accessed 1 December 2026.',
    'SQLite. “Foreign Key Support.” https://www.sqlite.org/foreignkeys.html. Accessed 1 December 2026.',
    'Mozilla Developer Network. “Web Speech API.” https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API. Accessed 1 December 2026.',
    'OWASP Cheat Sheet Series. “Forgot Password Cheat Sheet.” https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html. Accessed 1 December 2026.',
    'World Wide Web Consortium. “Web Content Accessibility Guidelines (WCAG) 2.2.” https://www.w3.org/TR/WCAG22/. Accessed 1 December 2026.',
    'InterviewBuddy project workspace. app.py, database/database.py, services/question_generator.py, services/report_view.py, services/email_service.py, templates, and tests/test_app.py. Local source files examined 1 December 2026.',
]
for i,ref in enumerate(refs,1):para(f'{i}. {ref}',after=8)

doc.core_properties.title='InterviewBuddy: AI-Powered Mock Interview Platform'
doc.core_properties.author='Prince Kumar'
doc.core_properties.subject='BCA minor project report'
doc.save(OUT)
print(OUT)
