import glob, re, subprocess, sys
from docx import Document
fails = 0; n = 0
def chk(c, m):
    global fails, n; n += 1
    if not c: fails += 1; print('FAIL', m)
FOOT = 'Template only, not legal or medical advice'
docx = sorted(glob.glob('out/*.docx')); pdf = sorted(glob.glob('out/*.pdf'))
chk(len(docx) == 7 and len(pdf) == 7, '7 docx and 7 pdf')
BAD = re.compile(r'\b(calorie|kcal|macro|keto|fast(?:ing)?|lose \d|you should take|take \d|mg\b|dose of|diet plan for|meal plan for diabetes|cure[sd]? your|prescribe you|ozempic|insulin)\b', re.I)
allpages = 0
for f in docx:
    d = Document(f); txt = '\n'.join(p.text for p in d.paragraphs) + '\n' + '\n'.join(c.text for t in d.tables for r in t.rows for c in r.cells)
    chk(len(txt) > 300, f + ': has content')
    chk('[' in txt, f + ': has [bracket] fields')
    chk(FOOT in d.sections[0].footer.paragraphs[0].text, f + ': footer on the document')
    chk(not BAD.search(txt), f + ': no medical-advice wording (' + str(BAD.search(txt)) + ')')
    chk(not re.search(r'undefined|NaN|None\b', txt), f + ': no undefined/None')
for f in pdf:
    pages = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', f], capture_output=True, text=True).stdout).group(1)); allpages += pages
    t = subprocess.run(['pdftotext', '-layout', f, '-'], capture_output=True, text=True).stdout
    chk(t.count(FOOT) >= pages, f + ': footer on every page (%d of %d)' % (t.count(FOOT), pages)); chk(pages <= 3, f + ': page count %d within 3' % pages)
intake = Document('out/02-Client-Intake-and-Health-Readiness-Form.docx'); tx = '\n'.join(p.text for p in intake.paragraphs)
chk('check with your doctor or another licensed professional' in tx, 'intake routes YES answers to a licensed professional')
yes_rows = [r for t in intake.tables for r in t.rows if r.cells[0].text.endswith('.') and len(r.cells) == 3 and r.cells[1].text == '[ ]']
chk(len(yes_rows) == 10, 'ten health-readiness questions with YES/NO boxes (%d)' % len(yes_rows))
scope = '\n'.join(p.text for p in Document('out/01-Welcome-and-Scope-Notice.docx').paragraphs)
chk('do not diagnose, treat, cure or prevent' in scope and 'do not prescribe diets' in scope, 'scope notice states no diagnosis/treatment/prescribing')
chk('47' in '\n'.join(p.text for p in Document('out/00-Start-Here.docx').paragraphs) and 'Check your own rules' in '\n'.join(p.text for p in Document('out/00-Start-Here.docx').paragraphs), 'Start Here cites the 47-state summary as a summary and tells readers to check')
chk('lawyer' in '\n'.join(p.text for p in Document('out/06-Disclaimer-Text-Blocks.docx').paragraphs), 'disclaimer block says to have it reviewed')
print(n, 'checks,', fails, 'failed; total PDF pages', allpages); sys.exit(1 if fails else 0)
