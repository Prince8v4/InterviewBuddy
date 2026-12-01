import fs from 'node:fs/promises';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { Presentation, PresentationFile } from 'file:///C:/Program%20Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1130-1169-0_26.1130.1169.0_x64__3k8sg7r9htsxt/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';

const workspaceDir = 'C:/Users/kumar/OneDrive/Desktop/mini project';
const skillDir = 'C:/Users/kumar/.codex/plugins/cache/openai-primary-runtime/presentations/26.1130.11929/skills/presentations';
process.env.RUNTIME_NODE_MODULES='C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1130-1169-0_26.1130.1169.0_x64__3k8sg7r9htsxt/dependencies/node/node_modules';
process.env.RUNTIME_NODE='C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1130-1169-0_26.1130.1169.0_x64__3k8sg7r9htsxt/dependencies/node/bin/node.exe';
const buildDir = path.join(workspaceDir, '.presentation-build');
const outputDir = path.join(workspaceDir, 'presentation-output');
const finalPath = path.join(outputDir, 'InterviewBuddy_Minor_Project_Presentation.pptx');
await fs.mkdir(buildDir, {recursive:true});
await fs.mkdir(outputDir, {recursive:true});

const P = Presentation.create({slideSize:{width:1280,height:720}});
const C={navy:'#101C3B', navy2:'#172955', blue:'#3B66E8', cyan:'#57D6E7', cream:'#F8FAFE', white:'#FFFFFF', muted:'#52627D', line:'#DDE6F5', pale:'#EAF0FF', mint:'#E7FAF5'};
const none={style:'solid',fill:'none',width:0};
const font='Arial';
function box(slide,name,x,y,w,h,fill,rad=0){return slide.shapes.add({name,geometry:'rect',position:{left:x,top:y,width:w,height:h},fill,line:none,borderRadius:rad});}
function tx(slide,name,text,x,y,w,h,size=22,color=C.navy,bold=false,align='left'){
 const s=slide.shapes.add({name,geometry:'textbox',position:{left:x,top:y,width:w,height:h},fill:'none',line:none});
 s.text=text; s.text.insets=0; s.text.style={typeface:font,fontSize:`${size}pt`,color,bold,alignment:align,verticalAlignment:'middle',wrap:true}; return s;
}
function base(title,section,num){
 const slide=P.slides.add();slide.background.fill=C.cream;
 box(slide,'top rule',0,0,1280,11,C.blue);
 tx(slide,'section',section.toUpperCase(),66,38,600,26,11,C.blue,true);
 tx(slide,'Title',title,66,76,1136,76,31,C.navy,true);
 box(slide,'footer rule',66,667,1148,1,C.line);
 tx(slide,'footer left','INTERVIEWBUDDY  •  MINOR PROJECT',66,680,600,17,9,C.muted,true);
 tx(slide,'footer number',String(num).padStart(2,'0'),1158,675,56,27,12,C.blue,true,'right');
 return slide;
}
function card(slide,name,x,y,w,h,fill=C.white){box(slide,name,x,y,w,h,fill,18);}
function notes(slide,s){slide.speakerNotes.text=s;}

// 1 — personal introduction.
{
 const s=P.slides.add();s.background.fill=C.navy;
 box(s,'accent bar',0,0,18,720,C.cyan);box(s,'blue square',1001,60,174,174,C.blue,24);box(s,'cyan square',1070,144,142,142,C.cyan,24);
 tx(s,'project label','COLLEGE MINOR PROJECT',75,70,650,35,14,C.cyan,true);
 tx(s,'Title','InterviewBuddy',75,150,860,105,50,C.white,true);
 tx(s,'Subtitle','AI-powered interview practice',78,268,800,52,25,'#CED8F8');
 box(s,'intro divider',78,375,520,3,C.cyan);
 tx(s,'student','Presented by  Prince Kumar',78,408,840,43,22,C.white,true);
 tx(s,'details','Roll No. 241117106173  •  BCA',78,458,760,36,17,'#CED8F8');
 tx(s,'college','GL Bajaj Institute of Management',78,505,870,36,17,'#CED8F8');
 tx(s,'guide','Project Guide: Ms. Shabnam Sharma',78,553,900,35,16,'#CED8F8');
 notes(s,'Opening: Good morning. I am Prince Kumar, and I built InterviewBuddy for my minor project. It helps students practise interviews with questions matched to their skills and gives a detailed report after the session. Transition: first, the problem it solves. Personal details are based on the project’s earlier final deck; the user confirmed the preferred name.');
}
// 2 — problem and objective.
{
 const s=base('Why InterviewBuddy?','Problem and objective',2);
 card(s,'problem card',66,189,538,385,C.white);card(s,'objective card',630,189,584,385,C.pale);
 tx(s,'problem heading','THE PROBLEM',96,220,450,34,16,C.blue,true);
 tx(s,'problem list','Generic questions\nLimited practice feedback\nHard to track improvement',96,270,450,240,23,C.navy);
 tx(s,'objective heading','THE OBJECTIVE',660,220,490,34,16,C.blue,true);
 tx(s,'objective lead','A personalized practice loop',660,274,500,50,26,C.navy,true);
 tx(s,'objective detail','Choose a role and skills, answer relevant questions, then review strengths and gaps in one final report.',660,345,495,175,21,C.muted);
 notes(s,'Explain the motivation in your own words: standard question lists repeat the same material and rarely explain how to improve. The objective is a complete practice loop from setup through a final report. Point to the two sides of the slide, then move on. Source: README.md and PROJECT_SUMMARY.md.');
}
// 3 — workflow.
{
 const s=base('One session, five clear steps','How it works',3);
 const steps=[['01','Set up','Role, skills, level'],['02','Generate','Gemini questions'],['03','Answer','Type or speak'],['04','Evaluate','Score each response'],['05','Review','Final report only']];
 steps.forEach((v,i)=>{const x=66+i*234;card(s,`step ${i+1}`,x,227,216,295,i===4?C.pale:C.white);tx(s,`step number ${i+1}`,v[0],x+24,252,75,54,25,C.blue,true);tx(s,`step title ${i+1}`,v[1],x+24,331,170,40,22,C.navy,true);tx(s,`step detail ${i+1}`,v[2],x+24,390,169,68,16,C.muted);if(i<4)tx(s,`arrow ${i+1}`,'→',x+209,330,36,44,24,C.blue,true);});
 tx(s,'flow note','Scores, feedback and ideal answers appear after the final question.',66,561,1148,45,19,C.navy,true);
 notes(s,'Walk through one candidate session. They choose a target role, skills and question count. The app generates the set, accepts typed or spoken responses, evaluates each answer in the background, and shows feedback only when the interview ends. This avoids revealing the ideal answer during the round. Source: app.py, services/question_generator.py, README.md.');
}
// 4 — features.
{
 const s=base('Features built for realistic practice','Key features',4);
 const items=[['Personalized questions','Role, skills, level and interview type'],['Skill guard','Checks technical skill input'],['Fresh practice','Uses past questions to reduce repeats'],['Flexible answers','Text and browser voice input'],['Useful report','Scores, strengths, gaps and ideal answers'],['Progress dashboard','Recent scores and skill trends']];
 items.forEach((v,i)=>{let col=i%3,row=Math.floor(i/3),x=66+col*390,y=190+row*214;card(s,`feature card ${i+1}`,x,y,366,185);box(s,`feature mark ${i+1}`,x+24,y+25,8,55,C.cyan,4);tx(s,`feature title ${i+1}`,v[0],x+48,y+26,293,50,19,C.navy,true);tx(s,`feature detail ${i+1}`,v[1],x+48,y+84,293,70,15,C.muted);});
 notes(s,'Choose three examples to explain, not all six line by line. The skill guard rejects irrelevant skill text. The previous-question buffer helps the next session feel fresh. Most importantly, the final report shows improvement areas after the interview, while the dashboard shows longer-term progress. Source: AGENTS.md, README.md, app.py.');
}
// 5 — implementation.
{
 const s=base('A practical web architecture','Implementation',5);
 const rows=[['Browser UI','HTML, CSS, JavaScript, voice capture'],['Flask application','Session flow, authentication, routes'],['AI services','Gemini generation and evaluation'],['Local fallback','Question bank when AI is unavailable'],['SQLite','Users, interviews, answers, reports']];
 rows.forEach((v,i)=>{let y=184+i*86;card(s,`architecture row ${i+1}`,66,y,1148,73,i%2?C.pale:C.white);box(s,`architecture bar ${i+1}`,66,y,11,73,i===2?C.cyan:C.blue);tx(s,`architecture name ${i+1}`,v[0],96,y+16,320,43,19,C.navy,true);tx(s,`architecture description ${i+1}`,v[1],440,y+16,720,43,17,C.muted);});
 notes(s,'Explain the design top to bottom. The browser collects setup and answers. Flask handles the interview state and security. Gemini generates questions and evaluates answers; a local question bank lets a session continue if Gemini is unavailable. SQLite stores user and interview data for reports and dashboard history. Source: app.py, database/database.py, services/question_generator.py, README.md.');
}
// 6 — report and demonstration.
{
 const s=base('What the candidate sees at the end','Result and demo',6);
 card(s,'question demo',66,185,520,390,C.white);card(s,'report demo',614,185,600,390,C.pale);
 tx(s,'question label','DURING THE ROUND',94,214,440,28,13,C.blue,true);
 tx(s,'question prompt','“How would you diagnose a slow database query?”',94,266,430,116,24,C.navy,true);
 tx(s,'question helper','Candidate submits a response; the next question loads.',94,431,430,86,17,C.muted);
 tx(s,'report label','AFTER THE ROUND',644,214,500,28,13,C.blue,true);
 tx(s,'report heading','One complete report',644,265,500,42,25,C.navy,true);
 tx(s,'report list','Score and rating\nStrengths and weak points\nImprovement tips\nIdeal answer for each question',644,330,510,205,20,C.navy);
 notes(s,'Use this as a live demo cue. Show the setup page, answer one example question, and point out that feedback stays hidden until completion. Then open a completed report and describe the score, strengths, gaps and ideal answer. The question shown here is an illustrative example, not an actual measured output. Source: app.py and templates for interview/report flow.');
}
// 7 — future scope.
{
 const s=base('Where the project can go next','Future scope',7);
 const items=[['01','Coding rounds','Run solutions against safe test cases'],['02','Live voice interview','Natural two-way spoken conversation'],['03','Resume-based setup','Extract skills and projects from a PDF']];
 items.forEach((v,i)=>{let x=66+i*390;card(s,`future card ${i+1}`,x,222,366,309,C.white);tx(s,`future number ${i+1}`,v[0],x+27,247,90,50,25,C.blue,true);tx(s,`future title ${i+1}`,v[1],x+27,327,310,73,22,C.navy,true);tx(s,`future detail ${i+1}`,v[2],x+27,422,310,68,17,C.muted);});
 notes(s,'Present these as future work, not current features. A coding agent could grade executable solutions in a sandbox. A real-time voice agent could make conversation more natural. Resume parsing could speed up setup and tailor questions to actual experience. Source: AGENTS.md future agent roadmap.');
}
// 8 — close.
{
 const s=P.slides.add();s.background.fill=C.navy;box(s,'closing accent',0,0,18,720,C.cyan);
 tx(s,'closing title','Thank you',92,202,950,108,56,C.white,true);
 box(s,'closing line',94,338,450,4,C.cyan);
 tx(s,'closing prompt','Questions?',94,386,700,58,28,'#CED8F8');
 tx(s,'closing footer','Prince Kumar  •  InterviewBuddy',94,610,950,35,16,C.white);
 notes(s,'Close in one sentence: InterviewBuddy turns interview practice into a personalized learning loop. Thank the audience, pause, and invite questions. For a question about reliability, explain the local question bank. For feedback timing, explain that the score and ideal answer appear only after the session ends.');
}

const drafts=path.join(buildDir,'renders');await fs.mkdir(drafts,{recursive:true});
for(let i=0;i<P.slides.items.length;i++){
 const png=await P.export({slide:P.slides.items[i],format:'png',scale:1});
 await fs.writeFile(path.join(drafts,`slide-${String(i+1).padStart(2,'0')}.png`),new Uint8Array(await png.arrayBuffer()));
}
const candidate=path.join(buildDir,'candidate.pptx');
await (await PresentationFile.exportPptx(P)).save(candidate);
const {finalizePresentation}=await import(pathToFileURL(path.join(skillDir,'container_tools/artifact_tool_utils.mjs')).href);
const result=await finalizePresentation({
 workspaceDir,candidatePath:candidate,finalPath,pythonExecutable:'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1130-1169-0_26.1130.1169.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe',
 integrityValidatorPath:path.join(skillDir,'container_tools/inspect_presentation_package_integrity.py'),
 layoutValidatorPath:path.join(skillDir,'container_tools/inspect_presentation_layout_geometry.py'),
 layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry','--cover-role','cover'],
 explicitTotalSlideCount:8,requiredNativeTableOwnerSlides:[],requiredNativeChartOwnerSlides:[],
 fontPolicy:{basis:'design',families:[font]},verifyArtifactToolImport:true,
 receiptPath:path.join(buildDir,'validation.json')
});
console.log(JSON.stringify({finalPath,result},null,2));
