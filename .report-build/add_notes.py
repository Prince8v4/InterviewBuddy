from pathlib import Path
import shutil
import subprocess

root=Path(__file__).resolve().parent.parent
build=root/'.report-build'
current=root/'InterviewBuddy_Project_Report_60_Plus_Pages.docx'
python=Path(r'C:\Program Files\WindowsApps\OpenAI.CodexPrimaryRuntime.v26-1130-1169-0_26.1130.1169.0_x64__3k8sg7r9htsxt\dependencies\python\python.exe')
helper=Path(r'C:\Users\kumar\.codex\plugins\cache\openai-primary-runtime\documents\26.1130.11929\skills\documents\scripts\insert_note.py')
notes=[
 ('FN_FLASK','Pallets Projects, “Flask API: Sessions,” Flask Documentation, accessed December 1, 2026.','Flask Documentation','https://flask.palletsprojects.com/en/stable/api/#sessions'),
 ('FN_FLASKSEC','Pallets Projects, “Security Considerations,” Flask Documentation, accessed December 1, 2026.','Security Considerations','https://flask.palletsprojects.com/en/stable/web-security/'),
 ('FN_GEMINI','Google AI for Developers, “Gemini API Documentation,” accessed December 1, 2026.','Gemini API Documentation','https://ai.google.dev/gemini-api/docs'),
 ('FN_SQLITE','SQLite, “Transaction” and “Foreign Key Support,” accessed December 1, 2026.','Foreign Key Support','https://www.sqlite.org/foreignkeys.html'),
 ('FN_SPEECH','Mozilla Developer Network, “Web Speech API,” accessed December 1, 2026.','Web Speech API','https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API'),
 ('FN_OWASP','OWASP Cheat Sheet Series, “Forgot Password Cheat Sheet,” accessed December 1, 2026.','Forgot Password Cheat Sheet','https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html'),
]
for index,(marker,note,link_text,url) in enumerate(notes,1):
    out=build/f'with_note_{index}.docx'
    subprocess.run([str(python),str(helper),str(current),'--kind','footnote','--marker',f'[[{marker}]]',
                    '--text',note,'--link-text',link_text,'--link-url',url,'--out',str(out)],check=True)
    current=out
shutil.copyfile(current,root/'InterviewBuddy_Project_Report_60_Plus_Pages.docx')
print('inserted',len(notes),'footnotes')
