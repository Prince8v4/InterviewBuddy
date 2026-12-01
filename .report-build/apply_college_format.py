from copy import deepcopy
from io import BytesIO
from pathlib import Path
import zipfile

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = Path(r'C:\Users\kumar\Downloads\MINOR PROJECT REPORT FORMAT 2026-27  without the rule.docx')
SOURCE = ROOT / '.report-build' / 'with_note_6.docx'
OUTPUT = ROOT / 'InterviewBuddy_Project_Report_College_Format.docx'

template = Document(TEMPLATE)
report = Document(SOURCE)
body = report.element.body

# Remove the old cover, declaration, certificate, acknowledgement, and contents.
# The existing abstract and every subsequent report section remain in place.
abstract = next(p for p in report.paragraphs if p.text.strip() == 'ABSTRACT')
for element in list(body):
    if element is abstract._p:
        break
    body.remove(element)

replacements = {
    0: 'A Project Report',
    2: '“INTERVIEWBUDDY: AI-POWERED MOCK INTERVIEW PLATFORM”',
    8: 'PRINCE KUMAR',
    9: '241117106173',
    11: 'MS. SHABNAM SHARMA',
    17: 'DECLARATION',
    18: ('I declare that the work presented in this report titled “InterviewBuddy: AI-Powered Mock '
         'Interview Platform”, submitted to the Department of Computer Application, G. L. Bajaj '
         'Institute of Management, Greater Noida, for the Bachelor of Computer Application, is my '
         'original work. Sources used in the report are acknowledged in the references. I have not '
         'submitted this report elsewhere for the award of another degree.'),
    20: 'Place: Greater Noida',
    21: 'Date: December 2026',
    22: 'Name: Prince Kumar',
    23: 'Roll no.: 241117106173',
    24: 'Student Signature: ____________________',
    28: ('This is to certify that the project titled “InterviewBuddy: AI-Powered Mock Interview '
         'Platform” was carried out by Prince Kumar (University Roll No. 241117106173) under my '
         'supervision during the academic year 2026–27. To the best of my knowledge, this work has '
         'not been submitted elsewhere. It is presented for consideration in partial fulfilment of '
         'the Bachelor of Computer Application requirements of Chaudhary Charan Singh University, Meerut.'),
    30: 'The Project is Satisfactory / Unsatisfactory.',
    33: 'Ms. Shabnam Sharma',
    34: 'Guide Signature: ____________________',
    35: 'ACKNOWLEDGEMENTS',
    37: ('I am grateful to the Department of Computer Application at G. L. Bajaj Institute of '
         'Management for the opportunity to carry out this minor project as part of the Bachelor '
         'of Computer Application programme of Chaudhary Charan Singh University, Meerut.'),
    38: ('I thank my project guide, Ms. Shabnam Sharma, Assistant Professor, for her guidance, '
         'feedback, and encouragement throughout the development and documentation of InterviewBuddy.'),
    39: 'I also thank the Principal, Dr. Mukul Gupta, and the institute for their support.',
    40: ('I am grateful to my classmates and family for their encouragement. The application, '
         'testing, diagrams, and report were prepared by me; external technical sources are '
         'acknowledged in the references.'),
    41: 'Signature of the Student: ____________________',
    42: 'Prince Kumar (241117106173)',
    43: 'TABLE OF CONTENTS',
    47: 'Literature Review',
    50: 'Flowchart and ER Diagram',
    51: 'DFD (Levels 1, 2 and 3)',
}
omit = {36, 44}
page_starts = {17, 26, 35, 43}
insert_at = 0
for index, source_p in enumerate(template.paragraphs):
    if index in omit:
        continue
    element = deepcopy(source_p._p)
    for section_property in element.xpath('.//w:sectPr'):
        section_property.getparent().remove(section_property)
    for blip in element.xpath('.//a:blip'):
        source_rid = blip.get(qn('r:embed'))
        if source_rid:
            image = template.part.related_parts[source_rid]
            new_rid, _ = report.part.get_or_add_image(BytesIO(image.blob))
            blip.set(qn('r:embed'), new_rid)
    body.insert(insert_at, element)
    insert_at += 1
    p = report.paragraphs[insert_at - 1]
    if index in replacements:
        for run in p.runs:
            run.text = ''
        p.add_run(replacements[index])
    if index in page_starts:
        p.paragraph_format.page_break_before = True
    p.paragraph_format.line_spacing = 1 if index >= 43 else 2
    for run in p.runs:
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
    if index == 0:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER

abstract.paragraph_format.page_break_before = True
report.sections[0].header.paragraphs[0].text = ''

# Front matter in the supplied document is A4 with 1-inch margins. Keep the
# report body layout stable so the already verified 60-page limit remains viable.
report.save(OUTPUT)
with zipfile.ZipFile(OUTPUT) as archive:
    assert archive.testzip() is None
    assert 'word/footnotes.xml' in archive.namelist()
print(OUTPUT)
print('paragraphs', len(report.paragraphs), 'images', len(report.inline_shapes))
