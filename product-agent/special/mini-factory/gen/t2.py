import json
from html import escape as _html
from t1 import *
# ============ STUDY ============
@reg('study-timetable', 'doc')
def _(n):
    subs = n['items'][:7]; days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    slots = ['After school / class', 'Evening', 'Night']
    rows = [[sl] + [subs[(i + j * 2 + k) % len(subs)] if not (d == 'Fri' and k == 1) else 'Rest / family' for j, d in enumerate(days)] for k, sl in enumerate(slots) for i in (0,)]
    return [('p', 'A weekly timetable pre-filled with your subjects in a rotation. Change any cell to match your real week; keep one slot for revision of weak topics.'), ('table', ['Slot'] + days, rows, [0.16] + [0.12] * 7),
            ('h', 'Exam countdown'), ('table', ['Subject / paper', 'Exam date', 'Days left', 'Topics left'], [[s, '', '', ''] for s in subs[:5]], [0.35, 0.2, 0.15, 0.3]), ('h', 'This week\'s focus tasks'), ('check', n['tasks'][:4]), ('note', ' | '.join(n['tips']))], True, [f"Rotation of {len(subs)} subjects across 3 daily slots", 'Exam countdown table', 'Weekly focus tasks for ' + n['aud'].lower()]
@reg('exam-revision-tracker', 'xlsx')
def _(n):
    rows = []
    for si, s in enumerate(n['items'][:6]):
        for t in range(2): rows.append([s, f"Chapter {t + 1 + si % 3}", cyc(['Weak', 'OK', 'Strong'], si + t), (si + t) % 3, dt(20 + si * 3 + t), None])
    return dict(sheet='Revision', howto=['1. One row per chapter or topic.', '2. Rate confidence and write how many times you have revised it.', '3. The Priority column tells you where to spend time first.'],
        cols=[('Subject', 'list', n['items'][:8]), ('Chapter / topic', 'text'), ('Confidence', 'list', ['Weak', 'OK', 'Strong']), ('Times revised', 'int'), ('Next revision', 'date'), ('Priority', 'f', '=IF({Subject}="","",IF(AND({Confidence}="Weak",{Times revised}<3),"Do first",IF({Confidence}="Weak","Keep revising",IF({Confidence}="OK","Revise once more","Maintain"))))')],
        rows=rows, blanks=60, extra_sheets=[('Progress', [(f'Weak topics', '=COUNTIF({Confidence},"Weak")'), ('OK topics', '=COUNTIF({Confidence},"OK")'), ('Strong topics', '=COUNTIF({Confidence},"Strong")'), ('Do-first topics', '=COUNTIF({Priority},"Do first")')])], widths={'Priority': 18})
@reg('assignment-tracker', 'xlsx')
def _(n):
    rows = [[cyc(n['items'], i), cyc(['Assignment 1', 'Quiz', 'Lab report', 'Presentation', 'Mid-term', 'Project draft'], i), dt(3 + i * 6), (i % 3 + 1) * 5, cyc(['Not started', 'In progress', 'Done'], i), None] for i in range(8)]
    return dict(sheet='Deadlines', howto=['1. Add every assignment, quiz or paper with its due date and weightage.', '2. Update the status.', '3. Days left and the urgent flag update by themselves (uses today\'s date).'],
        cols=[('Course / subject', 'text'), ('Task', 'text'), ('Due date', 'date'), ('Weight %', 'int'), ('Status', 'list', ['Not started', 'In progress', 'Done']), ('Days left', 'f', '=IF({Due date}="","",IF({Status}="Done","Done",{Due date}-TODAY()))', 'int')],
        rows=rows, blanks=50, totals={'Weight %': 'sum'}, extra_sheets=[('Counts', [('Not started', '=COUNTIF({Status},"Not started")'), ('In progress', '=COUNTIF({Status},"In progress")'), ('Done', '=COUNTIF({Status},"Done")')])])
@reg('gpa-calculator', 'xlsx')
def _(n):
    rows = [[cyc(n['items'], i), 3 if i % 4 else 4, cyc(['A', 'A-', 'B+', 'B', 'B-', 'C+'], i + h(n, 3)), None] for i in range(7)]
    return dict(sheet='Semester', howto=['1. List subjects with credit hours and the grade you got or expect.', '2. Grade points use the table on the Grades sheet. EDIT that table to match your institution\'s scale; the values given are a common 4.0 example only.', '3. GPA is credit-weighted: sum(points x credits) / sum(credits).'],
        cols=[('Subject', 'text'), ('Credit hours', 'int'), ('Grade', 'list', ['A', 'A-', 'B+', 'B', 'B-', 'C+', 'C', 'C-', 'D', 'F']), ('Points', 'f', '=IF({Subject}="","",IFERROR(VLOOKUP({Grade},Grades!$A$1:$B$10,2,FALSE),0))', 'num')],
        rows=rows, blanks=10, totals={'Credit hours': 'sum'}, extra_sheets=[('Grades', [('A', 4.0), ('A-', 3.7), ('B+', 3.3), ('B', 3.0), ('B-', 2.7), ('C+', 2.3), ('C', 2.0), ('C-', 1.7), ('D', 1.0), ('F', 0.0)]), ('GPA', [('Semester GPA', '=IF(SUM({Credit hours})=0,0,SUMPRODUCT({Credit hours},{Points})/SUM({Credit hours}))'), ('Total credit hours', '=SUM({Credit hours})')])])
@reg('pomodoro-timer', 'html')
def _(n):
    body = f'''<div class="card" style="text-align:center"><div id="mode">Focus</div><div id="t" style="font-size:3.4rem;font-weight:700">25:00</div><div class="grid" style="grid-template-columns:repeat(3,1fr)"><button id="go">Start</button><button class="g" id="rs">Reset</button><button class="g" id="sk">Skip</button></div><p>Sessions done today: <b id="cnt">0</b></p></div>
<div class="card"><b>Tasks for {_html(n['aud'])}</b><div id="tasks"></div><div style="display:flex;gap:8px;margin-top:8px"><input type="text" id="nt" placeholder="Add a task" style="flex:1"><button id="add">Add</button></div></div>'''
    js = '''var T=%s,tasks=load('tasks',T.map(function(x){return{t:x,d:false}})),cnt=load('cnt',0),focus=true,left=1500,iv=null;
function fmt(s){return String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%%60).padStart(2,'0')}
function draw(){document.getElementById('t').textContent=fmt(left);document.getElementById('mode').textContent=focus?'Focus':'Break';document.getElementById('cnt').textContent=cnt;
var h='';tasks.forEach(function(k,i){h+='<label class="row'+(k.d?' done':'')+'"><input type="checkbox" data-i="'+i+'"'+(k.d?' checked':'')+'><span></span></label>'});var el=document.getElementById('tasks');el.innerHTML=h;
el.querySelectorAll('label').forEach(function(l,i){l.querySelector('span').textContent=tasks[i].t;l.querySelector('input').onchange=function(e){tasks[i].d=e.target.checked;save('tasks',tasks);draw()}})}
function tick(){left--;if(left<=0){if(focus){cnt++;save('cnt',cnt)}focus=!focus;left=focus?1500:300;try{new Audio('data:audio/wav;base64,UklGRiQAAABXQVZFZm10IBAAAAABAAEAESsAABErAAABAAgAZGF0YQAAAAA=').play()}catch(e){}}draw()}
document.getElementById('go').onclick=function(){if(iv){clearInterval(iv);iv=null;this.textContent='Start'}else{iv=setInterval(tick,1000);this.textContent='Pause'}};
document.getElementById('rs').onclick=function(){left=focus?1500:300;draw()};document.getElementById('sk').onclick=function(){focus=!focus;left=focus?1500:300;draw()};
document.getElementById('add').onclick=function(){var v=document.getElementById('nt').value.trim();if(v){tasks.push({t:v,d:false});save('tasks',tasks);document.getElementById('nt').value='';draw()}};draw();''' % json.dumps(n['tasks'])
    return body, js, ['25-minute focus / 5-minute break timer', 'Task list pre-filled for ' + n['aud'].lower() + ' that saves in the browser', 'Daily session counter']
@reg('past-paper-log', 'xlsx')
def _(n):
    rows = [[dt(i * 4), cyc(n['items'], i), 2023 - i % 3, cyc([60, 90, 120, 180], i), (i * 7 + h(n, 2)) % 20 + 60, 100, None, cyc(['Careless errors', 'Time ran out', 'Weak chapter', 'Did not read question', ''], i)] for i in range(8)]
    return dict(sheet='Papers', howto=['1. After each timed paper, log the date, subject, year, minutes taken and marks.', '2. Percentage is calculated; write what cost you marks in the last column.', '3. Look at the Average-by-subject sheet to choose what to revise next.'],
        cols=[('Date', 'date'), ('Subject', 'list', n['items'][:8]), ('Paper year', 'int'), ('Minutes taken', 'int'), ('Marks', 'num'), ('Out of', 'num'), ('Percent', 'f', '=IF({Marks}="","",{Marks}/{Out of})', 'pct'), ('What cost me marks', 'text')],
        rows=rows, blanks=60, totals={'Percent': 'avg'}, extra_sheets=[('Average by subject', [(s, '=IFERROR(AVERAGEIF({Subject},"%s",{Percent}),"-")' % s) for s in n['items'][:8]])])
@reg('lesson-plan', 'doc')
def _(n):
    return [('fields', ['Class / group', 'Subject', 'Topic', 'Date and period', 'Duration']), ('h', 'Objectives (students will be able to...)'), ('lines', 3), ('h', 'Materials'), ('check', n['tasks'][:3] + ['Board / projector ready', 'Printed worksheet']),
            ('h', 'Lesson flow'), ('table', ['Minutes', 'Stage', 'What I do', 'What students do'], [['5', 'Warm-up', '', ''], ['15', 'Teach', '', ''], ['15', 'Practice', '', ''], ['5', 'Check understanding', '', ''], ['', 'Homework', '', '']], [0.1, 0.2, 0.35, 0.35]),
            ('h', 'Assessment / exit question'), ('lines', 2), ('h', 'Reflection after the lesson'), ('lines', 2), ('note', ' | '.join(n['tips']))], False, ['Objectives, materials and timed lesson flow', 'Assessment and reflection sections', 'Materials list seeded for ' + n['aud'].lower()]
# ============ CHECKLISTS ============
def _closing(n, title_a='Opening', title_b='Closing'):
    return [('p', f"A two-part daily routine for {n['aud'].lower()}. Print it, laminate it, or keep the Word file and tick with a marker."), ('h', f'{title_a} routine'), ('check', n['tasks'][:3] + ['Check cash float / supplies are ready', 'Switch on equipment and check it works']),
            ('h', 'Throughout the day'), ('check', [f'Check: {x}' for x in n['items'][:3]]), ('h', f'{title_b} routine'), ('check', n['tasks'][3:] + ['Record the day\'s numbers', 'Lock up and switch off']), ('h', 'Notes / issues for tomorrow'), ('lines', 3), ('fields', ['Date', 'Done by']), ('note', ' | '.join(n['tips']))]
@reg('opening-closing', 'doc')
def _(n): return _closing(n), False, ['Opening, mid-day and closing sections', f'Tasks and items taken from the work of {n["aud"].lower()}', 'Notes for tomorrow and sign-off']
@reg('handover-checklist', 'doc')
def _(n):
    return [('p', 'Use at every change of shift or hand-over so nothing is lost between people.'), ('fields', ['Date and time', 'Handed over by', 'Received by']), ('h', 'Open items to hand over'), ('table', ['Item / task', 'Status', 'Next step', 'Who'], [[t, '', '', ''] for t in n['tasks'][:5]], [0.4, 0.15, 0.3, 0.15]),
            ('h', 'Check before leaving'), ('check', [f'{x} checked' for x in n['items'][:5]]), ('h', 'Problems or warnings'), ('lines', 3), ('fields', ['Signature out', 'Signature in']), ('note', 'Do not write private details that you do not need. ' + n['tips'][0])], False, ['Handover table seeded with real tasks', 'Items-checked list', 'Problems and signatures']
@reg('daily-cleaning-log', 'doc')
def _(n):
    areas = {'food': ['Prep tables', 'Cooking area', 'Fridge and storage', 'Floors', 'Washing area', 'Dustbins'], 'health': ['Consulting room', 'Waiting area', 'Equipment trays', 'Toilets', 'Floors', 'Waste bins']}.get(n['group'], ['Entrance', 'Work area', 'Counters', 'Floors', 'Toilets', 'Dustbins'])
    return [('p', f"Mark each area when cleaned and initial it. Pin it where {n['client']}s cannot see clutter but staff can."), ('fields', ['Week starting']), ('table', ['Area'] + ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'], [[a] + [''] * 7 for a in areas], [0.23] + [0.11] * 7),
            ('h', 'Items to restock'), ('check', n['items'][:4]), ('fields', ['Checked by', 'Problems found']), ('note', 'This is a housekeeping record, not a regulatory compliance document; follow local rules for your business.')], True, [f'{len(areas)} cleaning areas x 7 days', 'Restock list', 'Sign-off lines']
@reg('safety-walkthrough', 'doc')
def _(n):
    return [('p', 'A quick walk-through before work starts. Tick what is OK; write what needs fixing. This is a general reminder list, not a safety certification.'), ('h', 'Premises and tools'), ('check', ['Exits and walkways clear', 'Lighting works', 'Fire extinguisher / water available and accessible', 'First-aid box stocked', 'Electrical cords and sockets in good condition']),
            ('h', f'Specific to your work'), ('check', [f'Check: {x}' for x in n['items'][:5]]), ('h', 'To fix'), ('table', ['Problem', 'Who fixes', 'By when', 'Done'], [['', '', '', '']] * 4, [0.4, 0.25, 0.2, 0.15]), ('fields', ['Checked by', 'Date']), ('note', ' | '.join(n['tips']))], False, ['General plus work-specific checks', 'Fix list with owner and date']
@reg('launch-checklist', 'html')
def _(n):
    pre = ['Define the offer in one sentence', 'Set the price and what is included', 'Prepare photos or samples', 'Write the announcement message', 'Test the order / booking process once']
    items = pre + [f'Prepare: {x}' for x in n['items'][:4]] + n['tasks'][:3] + ['Announce to friends and your first 10 contacts', 'Collect first feedback and fix one thing']
    body = '<div class="card"><div class="bar"><i id="b"></i></div><p id="p"></p></div><div class="card" id="list"></div><button class="g" id="rs">Reset</button>'
    js = '''var I=%s,st=load('st',{});function draw(){var h='';I.forEach(function(x,i){h+='<label class="row'+(st[i]?' done':'')+'"><input type="checkbox" data-i="'+i+'"'+(st[i]?' checked':'')+'><span></span></label>'});var el=document.getElementById('list');el.innerHTML=h;
el.querySelectorAll('label').forEach(function(l,i){l.querySelector('span').textContent=I[i];l.querySelector('input').onchange=function(e){st[i]=e.target.checked;save('st',st);draw()}});var d=I.filter(function(x,i){return st[i]}).length;document.getElementById('b').style.width=(100*d/I.length)+'%%';document.getElementById('p').textContent=d+' of '+I.length+' done'}
document.getElementById('rs').onclick=function(){st={};save('st',st);draw()};draw();''' % json.dumps(items)
    return body, js, [f'{len(items)} launch steps with a progress bar', 'Steps tailored to ' + n['aud'].lower(), 'Progress saved in your browser']
