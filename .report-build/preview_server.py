"""Isolated demonstration server for report screenshots only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from werkzeug.security import generate_password_hash
from database import database
from app import app

database.DATABASE = str(Path(__file__).with_name('preview.sqlite3'))
database.init_db()
with app.app_context():
    connection = database.get_db()
    row = connection.execute('SELECT id FROM users WHERE email=?', ('report-demo@example.test',)).fetchone()
    if not row:
        connection.execute('INSERT INTO users (name,email,password) VALUES (?,?,?)',
                           ('Demo Candidate', 'report-demo@example.test', generate_password_hash('DemoOnly123!')))
        connection.commit()
    user_id = connection.execute('SELECT id FROM users WHERE email=?', ('report-demo@example.test',)).fetchone()['id']
    if not connection.execute('SELECT 1 FROM interviews WHERE user_id=?', (user_id,)).fetchone():
        questions = [
            ('How would you diagnose a slow SQL query in a Flask application?', 'Technical', 82,
             'I would inspect EXPLAIN ANALYZE, check indexing and query count, then compare latency.'),
            ('Tell me about a time you received critical feedback on your code.', 'Behavioral', 76,
             'A teammate found unclear errors, so I revised the messages and requested another review.'),
            ('A database outage interrupts your service. What do you do first?', 'Situational', 79,
             'I would confirm impact, alert the team, protect writes and communicate updates.'),
        ]
        answers = []
        for q, kind, score, response in questions:
            answers.append({'question':q,'type':kind,'answer':response,'evaluation':{
                'score':score,'rating':'Good','feedback':'A relevant answer with a clear next step.',
                'strengths':['Clear and practical reasoning'],
                'weaknesses':['Add a measurable outcome'],
                'missing_points':['Add a measurable outcome'],
                'improvement_tips':['Add a measurable outcome'],
                'ideal_answer':'State the approach, explain trade-offs, and verify the result with evidence.'}})
        database.save_interview(user_id, {'role':'Backend Developer','skills':'Python, Flask, SQL',
            'experience':'Junior','interview_type':'Mixed','difficulty':'Medium',
            'questions':[{'question':q} for q,_,_,_ in questions], 'answers':answers})
        draft_questions=[{'question': f'Question {i}: How would you improve a Python service under load?',
                          'type':'Technical','difficulty':'Medium'} for i in range(1,6)]
        database.create_interview_draft(user_id, {'role':'Python Developer','skills':'Python, SQL',
            'experience':'Junior','interview_type':'Technical','difficulty':'Medium',
            'num_questions':5,'questions':draft_questions,'current_question':0,
            'answers':[],'saved_in_db':False,'pending_answer':'I would start by measuring latency.'})

app.run(host='127.0.0.1', port=5027)
