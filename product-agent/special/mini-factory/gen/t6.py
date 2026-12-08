import re, random
from t5 import *
W_ = lambda n, k=8: [w for w in dict.fromkeys(x for it in n['items'] + n['tasks'] for x in re.findall(r"[A-Za-z]{4,9}", it))][:k]
# ================= CHECKLISTS =================
def _doc(intro, secs, n, extra=None):
    b = [('p', intro)]
    for h, items in secs: b += [('h', h), ('check', items)]
    return b + (extra or [])
@reg('new-client-checklist', 'doc')
def _(n):
    c = n['client']
    return _doc(f'Steps to complete every time a new {c} starts with you, so nothing is forgotten and every {c} gets the same good start.', [('Before the first meeting', ['Save their name and phone number', 'Send a welcome message with your timing and location', 'Ask what they need and by when'] ), ('First meeting', [f'Explain your {x.lower()} options' for x in n['items'][:3]] + ['Agree the price and any advance in writing', 'Note special requests']), ('First week', n['tasks'][:4] + ['Check they are happy so far']), ('Follow-up', ['Ask for feedback after the first job', 'Note the next date to contact them'])], n, [('fields', [f'{c.title()} name', 'Date started', 'Handled by']), ('note', ' | '.join(n['tips']))]), False, ['Four stages from first message to follow-up', f"Options taken from the services of {n['aud'].lower()}", 'Name, date and handled-by fields']
@reg('packing-checklist', 'doc')
def _(n):
    base = {'umrah-hajj-traveller': ['Passport and visa copies', 'Tickets and hotel vouchers', 'Ihram / modest clothing', 'Unscented toiletries', 'Comfortable slippers', 'Small bag for daily use', 'Chargers and power bank', 'Prescribed medicines you already use'], 'hostel-student': ['ID card and fee receipt', 'Bedding and pillow', 'Lock and padlock', 'Extension board', 'Stationery and notes', 'Laundry bag', 'Water bottle', 'Basic first-aid items']}.get(n['id'], ['ID card / CNIC copy', 'Phone and charger', 'Clothes for the days', 'Toiletries', 'Cash and cards', 'Documents folder', 'Water bottle', 'Small first-aid kit'])
    return _doc('Tick each item when it is in the bag. Pack the night before and keep a spare copy of important documents.', [('Documents and money', base[:3]), ('Daily items', base[3:]), (f'For {n["aud"].lower()}', n['items'][:6])], n, [('h', 'Last check before leaving'), ('check', ['Lights and gas off', 'Doors locked', 'Someone knows your plan']), ('note', n['tips'][0])]), False, ['Three packing sections plus last-minute check', 'Niche items seeded from your own list', 'Print-ready A4']
@reg('moving-checklist', 'doc')
def _(n):
    return _doc('A timeline to move house or shop without losing things or paying twice.', [('4 weeks before', ['Fix the moving date and book packers or a pickup', 'Give notice to landlord and agree the handover date in writing', 'Start decluttering and listing items to sell or donate', 'Collect packing material']), ('2 weeks before', ['Update address with bank, school, work and courier apps', 'Arrange utility connections and final bills', 'Pack rooms you rarely use, label every box']), ('Moving week', ['Photograph meter readings and the empty property', 'Pack essentials box (chargers, tools, documents, snacks)', 'Check each room before the truck leaves'] + n['tasks'][:2]), ('After the move', ['Check items against the box list', 'Report damage the same day with photos', 'Return keys and collect the deposit receipt'])], n, [('note', ' | '.join(n['tips']))]), False, ['Four timeline sections', 'Handover and photo reminders', f"Tasks for {n['aud'].lower()}"]
@reg('event-day-checklist', 'doc')
def _(n):
    return _doc(f"Hour-by-hour check for the day of an event, written for {n['aud'].lower()}.", [('Morning (setup)', n['tasks'][:3] + ['Confirm every vendor by phone', 'Check power, water and seating']), ('Before guests arrive', [f'Check: {x}' for x in n['items'][:4]] + ['Brief the staff / helpers']), ('During the event', ['Keep one person as contact for problems', 'Take photos for your records', 'Watch timing against the run sheet']), ('Closing', n['tasks'][3:] + ['Collect balances and write receipts', 'Count equipment out and in'])], n, [('note', ' | '.join(n['tips']))]), False, ['Four stages: setup, before guests, during, closing', 'Items and tasks from your own work', 'Equipment count at the end']
TOOLS = {'trades': ['Drill machine', 'Ladder', 'Multimeter', 'Hand tools set', 'Extension reel', 'Safety gear'], 'creators': ['Camera body', 'Lenses', 'Tripod', 'Lights', 'Memory cards', 'Spare batteries'], 'food': ['Gas cylinder', 'Weighing scale', 'Knives and boards', 'Fridge / cooler', 'Packing material', 'Gloves and aprons'], 'fitness': ['Mats', 'Weights', 'Resistance bands', 'Sound system', 'First-aid kit', 'Water cooler'], 'events': ['Extension cords', 'Speakers and mics', 'Lights', 'Tables and chairs', 'Ladder', 'Tool kit'], 'services': ['Cleaning kits', 'Vacuum cleaner', 'Gloves and masks', 'Ladder', 'Sprayers', 'Spare cloths']}
@reg('equipment-checklist', 'doc')
def _(n):
    return [('p', 'Tick before leaving for a job or opening for the day. Write the problem in the notes if something is missing.'), ('table', ['Equipment / tool', 'Here', 'Working', 'Notes'], [[x, '☐', '☐', ''] for x in TOOLS.get(n['group'], TOOLS['trades'])[:6]] + [['Phone and charger', '☐', '☐', ''], ['Cash / change float', '☐', '☐', ''], ['Receipt / job book', '☐', '☐', '']], [0.4, 0.1, 0.12, 0.38]), ('fields', ['Checked by', 'Date']), ('note', ' | '.join(n['tips']))], False, ['Table with here/working ticks', 'Rows from your own items plus basics', 'Checked-by line']
@reg('exam-day-checklist', 'doc')
def _(n):
    return _doc('Everything for the night before and the morning of an exam. Rest matters more than one more hour of cramming.', [('Night before', ['Roll number slip / admit card printed', 'Pens, pencils, eraser, ruler, calculator (as allowed)', 'Uniform or clothes ready', 'Route and timing planned', 'Phone alarm set']), ('Morning', ['Eat something light', 'Carry water', 'Reach the centre 30 minutes early', 'Quick look at formulas or key points only']), (f'Subjects: {", ".join(n["items"][:4])}', [f'{x}: last review done' for x in n['items'][:6]])], n, [('h', 'In the exam'), ('check', ['Read the whole paper first', 'Plan time per question', 'Leave 5 minutes to review']), ('note', ' | '.join(n['tips']))]), False, ['Night-before, morning and in-exam lists', 'Subject review ticks from your own subjects', 'Print-ready A4']
@reg('weekly-chores', 'doc')
def _(n):
    ch = ['Cooking', 'Dishes', 'Sweeping / mopping', 'Laundry', 'Dusting', 'Bathrooms', 'Garbage', 'Grocery list'] + ([ 'Elders\' care'] if 'joint' in n['id'] else [])
    return [('p', 'Agree the rota together. Rotate the hard jobs so it stays fair.'), ('table', ['Chore'] + ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'], [[c] + [''] * 7 for c in ch], [0.2] + [0.114] * 7), ('h', 'Names for this week'), ('lines', 2), ('note', ' | '.join(n['tips']))], True, [f'{len(ch)} chores x 7 days', 'Fair-rotation reminders', 'Landscape A4']
@reg('deep-clean-checklist', 'doc')
def _(n):
    return _doc('Work room by room. Wear gloves, open windows and never mix cleaning chemicals.', [('Kitchen', ['Degrease stove and hood', 'Clean fridge and discard expired food', 'Scrub sink and taps', 'Wipe cabinet fronts and handles']), ('Bathrooms', ['Descale taps and tiles', 'Clean toilet and floor drains', 'Wash mats and curtains']), ('Rooms and living areas', ['Dust fans and ceiling corners', 'Vacuum or sweep under furniture', 'Wash curtains and cushion covers', 'Clean windows and mirrors']), ('Extra areas', ['Store room', 'Balcony / terrace', 'Water tank (arrange cleaning)', 'Entrance and stairs'])], n, [('note', ' | '.join(n['tips']))]), False, ['Four sections: kitchen, bathrooms, rooms, your place', 'Safety reminder at the top', 'Tick boxes']
@reg('audit-self-check', 'doc')
def _(n):
    rows = [[x, '', '', ''] for x in n['tasks']] + [[f'{x} is in good order', '', '', ''] for x in n['items'][:3]]
    return [('p', 'Score each standard 0 (not done), 1 (partly), 2 (done well) once a month. The total shows where to improve first.'), ('table', ['Standard', 'Score 0-2', 'Evidence / note', 'Fix by'], rows, [0.45, 0.12, 0.28, 0.15]), ('fields', ['Total score', 'Maximum possible', 'Date', 'Checked by']), ('h', 'Top three fixes this month'), ('lines', 3), ('note', ' | '.join(n['tips']))], False, ['Standards taken from your own tasks and items', 'Scoring and top-three-fixes section']
INSP = {'trades': ['Work area clean', 'Connections / joints secure', 'Tools and parts counted', 'Old parts shown to customer', 'Safety check done', 'Test run OK', 'Photos taken', 'Customer shown the result'], 'property': ['Walls and paint', 'Doors and locks', 'Taps and drains', 'Electric switches and fans', 'Windows and curtains', 'Keys count', 'Meters noted', 'Photos taken'], 'services': ['Area clean before', 'Equipment checked', 'Chemicals stored safely', 'Customer preferences noted', 'Result shown to customer', 'Items counted', 'Photos taken', 'Area clean after']}
@reg('inspection-checklist', 'doc')
def _(n):
    return [('p', 'Use before and after every job. Mark OK / Fix / N.A. and note the problem; photograph anything that needs a fix.'), ('table', ['Item', 'Before', 'After', 'Note'], [[x, '', '', ''] for x in INSP.get(n['group'], INSP['trades'])], [0.4, 0.13, 0.13, 0.34]), ('h', 'Defects found'), ('lines', 3), ('fields', ['Job / address', 'Inspected by', 'Customer signature', 'Date']), ('note', ' | '.join(n['tips']))], False, ['Before/after columns per item', 'Defects section and signatures']
# ================= HEALTH / FITNESS / MEAL =================
@reg('grocery-list', 'doc')
def _(n):
    sec = [('Atta, rice and daal', ['Atta / flour', 'Rice', 'Daal (masoor, moong, chana)', 'Cooking oil / ghee', 'Sugar and salt']), ('Fruit and vegetables', ['Onion', 'Tomato', 'Potato', 'Seasonal vegetables', 'Seasonal fruit']), ('Dairy and protein', ['Milk', 'Yogurt', 'Eggs', 'Chicken / meat', 'Lentils / beans']), ('Spices and extras', ['Tea', 'Spice mix', 'Ginger-garlic', 'Bread / roti items', 'Snacks'])]
    if n['id'] == 'hostel-student': sec[3] = ('Hostel pantry (no fridge)', ['Instant noodles / oats', 'Biscuits and nuts', 'Tea bags and sugar', 'Peanut butter', 'Fruit that lasts (apples, bananas)'])
    if 'ramadan' in n['id']: sec.append(('Ramadan extras', ['Dates', 'Besan and flour for pakoras', 'Fruit for chaat', 'Rooh Afza / sharbat', 'Dry fruits']))
    b = [('p', 'Plan meals first, then shop once. The quantity column is for you to fill.')]
    for h_, it in sec: b += [('h', h_), ('table', ['Item', 'Qty', 'Price Rs', 'Got it'], [[x, '', '', '☐'] for x in it] + [['', '', '', '']], [0.5, 0.15, 0.2, 0.15])]
    return b + [('fields', ['Budget Rs', 'Total spent Rs']), ('note', n['tips'][0])], False, [f'{len(sec)} grocery sections with Pakistani kitchen staples', 'Qty, price and got-it columns', 'Budget line']
@reg('recipe-card', 'doc')
def _(n):
    b = [('p', 'Print and cut. Write your family recipes once and keep them forever.')]
    for k in range(4):
        b += [('h', f'Recipe card {k + 1}'), ('fields', ['Dish', 'Serves', 'Time (prep + cook)', 'Cost per serving Rs']), ('table', ['Ingredients', 'Quantity'], [['', '']] * 5, [0.7, 0.3]), ('lines', 2)]
    return b + [('note', n['tips'][0])], False, ['Four recipe cards per pack', 'Serves, time and cost per serving fields', 'Ingredient table and method lines']
@reg('calorie-log', 'doc')
def _(n):
    return [('p', 'A simple food diary: write what you ate and how you felt. This is not dietary advice; share it with your doctor or dietitian if they ask for it.'), ('table', ['Meal / time', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'], [[m] + [''] * 7 for m in ['Sehri / breakfast', 'Mid-morning', 'Lunch', 'Evening', 'Dinner / iftar', 'Water (glasses)', 'Energy 1-5']], [0.17] + [0.119] * 7), ('h', 'Notes for the week'), ('lines', 3), ('note', ' | '.join(n['tips']))], True, ['7-day food diary grid', 'Water and energy rows', 'Landscape A4']
@reg('healthy-habits-board', 'doc')
def _(n):
    hb = n['tasks'][:4] + ['Drink enough water', 'Sleep on time']
    return [('p', 'Pick up to six habits. Colour the box each day. A streak of five days a week is a good win.'), ('table', ['Habit'] + ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'] + ['Total'], [[h_] + [''] * 8 for h_ in hb], [0.3] + [0.08] * 7 + [0.14]), ('h', 'This week I am proud of'), ('lines', 2), ('note', ' | '.join(n['tips']))], True, ['Six habit rows from your own tasks', 'Weekly boxes and total', 'Landscape A4']
@reg('race-training-plan', 'xlsx')
def _(n):
    rows = [[w, 4 + w * 0.6 + (w // 4) * 0.5 if w % 4 else 4 + w * 0.3, round(8 + w * 1.1, 1), 3 if w < 10 else 2, None] for w in range(1, 13)]
    return dict(sheet='Plan', howto=['1. Week-by-week targets are an EXAMPLE build-up; edit them to suit you and your doctor/coach.', '2. Enter the distance you really ran each week.', '3. Dashboard shows planned vs actual. Rest weeks (every 4th) keep injuries lower for many runners.'],
        cols=[('Week', 'int'), ('Easy km (planned)', 'num'), ('Long run km (planned)', 'num'), ('Runs this week', 'int'), ('Weekly total km', 'f', '=IF({Week}="","",{Easy km (planned)}*({Runs this week}-1)/{Runs this week}*{Runs this week}+{Long run km (planned)})', 'num')], rows=rows, blanks=6, totals={'Weekly total km': 'sum'}, disclaimer='Example plan only; not coaching or medical advice. Build distance gradually and listen to your body.')
@reg('class-schedule', 'doc')
def _(n):
    cl = n['items'][:6]; days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']; slots = ['7:00 am', '9:00 am', '5:00 pm', '6:30 pm', '8:00 pm']
    return [('p', f"Weekly class timetable for {n['aud'].lower()}. Fill the times; display it at the front desk or send it as an image."), ('table', ['Time'] + days, [[s] + [cyc(cl, i + j) if (i + j) % 2 == 0 else '' for j in range(6)] for i, s in enumerate(slots)], [0.12] + [0.147] * 6), ('h', 'Rules and fees'), ('lines', 3), ('note', ' | '.join(n['tips']))], True, ['Timetable seeded with your own classes', 'Rules/fees section', 'Landscape A4 poster']
@reg('sports-team-roster', 'xlsx')
def _(n):
    rows = [[nm(n, i), cyc(['Batter', 'Bowler', 'All-rounder', 'Keeper', 'Fielder'], i), 10 + i % 3, 8 + i % 4, cyc(['A', 'B'], i), None, None] for i in range(12)]
    return dict(sheet='Roster', howto=['1. One row per player; set sessions held on the Dashboard-linked cell by editing Sessions held.', '2. Enter sessions attended; attendance % is calculated.', '3. Use the Team column for squads; the Dashboard shows the split.'],
        cols=[('Player', 'text'), ('Role', 'list', ['Batter', 'Bowler', 'All-rounder', 'Keeper', 'Fielder', 'Defender', 'Midfielder', 'Striker']), ('Sessions held', 'int'), ('Attended', 'int'), ('Team', 'list', ['A', 'B', 'C']), ('Attendance %', 'f', '=IF({Player}="","",IF({Sessions held}=0,0,{Attended}/{Sessions held}))', 'pct'), ('Flag', 'f', '=IF({Player}="","",IF({Attendance %}<0.6,"Chase","OK"))')], rows=rows, blanks=30, totals={'Attended': 'sum'})
@reg('patient-visit-log', 'xlsx')
def _(n):
    rows = [[dt(i), 1000 + i, cyc(n['items'], i), cyc(['New', 'Follow-up', 'Report ready', 'Review'], i), dt(i + 7 + i % 5), cyc(['Open', 'Done'], i)] for i in range(10)]
    return dict(sheet='Visits', howto=['1. Use a visit number, NOT full names or diagnoses, if the sheet will be seen by others.', '2. Set the next follow-up date; the flag shows what is due.', '3. This is an appointment log, not a medical record.'],
        cols=[('Date', 'date'), ('Visit no.', 'int'), ('Service', 'list', n['items']), ('Visit type', 'list', ['New', 'Follow-up', 'Report ready', 'Review']), ('Follow-up on', 'date'), ('Status', 'list', ['Open', 'Done']), ('Flag', 'f', '=IF({Visit no.}="","",IF({Status}="Done","Closed",IF({Follow-up on}<TODAY(),"Overdue",IF({Follow-up on}-TODAY()<=3,"Due soon","OK"))))')], rows=rows, blanks=60)
@reg('ward-round-sheet', 'doc')
def _(n):
    return [('p', 'A task round sheet to keep your own checks organised. Follow your hospital/clinic protocols for all clinical decisions.'), ('fields', ['Date and shift', 'Area / ward']), ('table', ['Bed / room', 'Tasks to do', 'Done', 'Note for handover'], [[str(i), t, '', ''] for i, t in enumerate(n['tasks'] + ['Supplies check'], 1)], [0.15, 0.4, 0.1, 0.35]), ('h', 'Questions to ask the doctor / senior'), ('lines', 3), ('note', ' | '.join(n['tips']))], False, ['Round table seeded with your own tasks', 'Handover notes and questions space']
@reg('medication-reminder', 'doc')
def _(n):
    return [('p', 'A reminder chart for medicines that a doctor has prescribed. Write the exact name, dose and times from the prescription; this sheet gives no medical advice.'), ('table', ['Medicine (as prescribed)', 'Dose', 'Time'] + ['M', 'T', 'W', 'T', 'F', 'S', 'S'], [['', '', ''] + [''] * 7 for _ in range(8)], [0.26, 0.1, 0.12] + [0.073] * 7), ('fields', ['Doctor and phone', 'Next appointment']), ('note', 'Never change a dose without asking your doctor. ' + n['tips'][0])], True, ['Eight-row tick chart with days of the week', 'Doctor and next-appointment fields']
# ================= KIDS (multi-page packs) =================
@reg('tracing-sheets', 'doc')
def _(n):
    up = 'ABCDEFGHIJKLM'; up2 = 'NOPQRSTUVWXYZ'; lo = up.lower(); lo2 = up2.lower(); b = [('p', 'Trace over the grey letters with a pencil, then write your own on the empty lines. Hold the pencil gently and sit up straight.')]
    for label, ls in (('Capital letters A to M', up), ('Capital letters N to Z', up2), ('Small letters a to m', lo), ('Small letters n to z', lo2)):
        b.append(('h', label)); b += [('big', f'{c}  {c}  {c}  {c}  {c}', 26, '#BBBBBB') for c in ls]; b.append(('break',))
    b.append(('h', 'Words from our day')); b += [('big', ' ' .join([w.upper()] * 2), 28, '#BBBBBB') for w in W_(n, 8)] + [('fields', ['My name']), ('lines', 3)]
    return b, False, ['Four alphabet pages (capital and small letters)', f"A page of words from the world of {n['aud'].lower()}", 'Grey trace-over letters and empty writing lines']
@reg('word-search-maker', 'doc')
def _(n):
    r = random.Random(h(n, 9)); words = [w.upper() for w in W_(n, 12) if 4 <= len(w) <= 9][:8]; N_ = 12; g = [[''] * N_ for _ in range(N_)]; pos = []
    dirs = [(0, 1), (1, 0), (1, 1), (0, -1)]
    for w in words:
        for _ in range(200):
            dx, dy = r.choice(dirs); x = r.randrange(N_); y = r.randrange(N_); ex, ey = x + dx * (len(w) - 1), y + dy * (len(w) - 1)
            if not (0 <= ex < N_ and 0 <= ey < N_): continue
            if all(g[y + dy * k][x + dx * k] in ('', w[k]) for k in range(len(w))):
                for k in range(len(w)): g[y + dy * k][x + dx * k] = w[k]
                pos.append(f'{w}: row {y + 1}, column {x + 1}, ' + {(0, 1): 'across', (1, 0): 'down', (1, 1): 'diagonal down', (0, -1): 'across backwards'}[(dx, dy)]); break
    sol = [row[:] for row in g]
    for yy in range(N_):
        for xx in range(N_):
            if not g[yy][xx]: g[yy][xx] = chr(65 + r.randrange(26))
    return [('p', f"Find the {len(words)} words from the world of {n['aud'].lower()}. Words go across, down, diagonally or backwards."), ('grid', g, 12), ('h', 'Words to find'), ('p', '   '.join(words)), ('fields', ['Name', 'Time taken']), ('break',), ('h', 'Answer key (teacher / parent)'), ('bullets', pos)], False, [f'12x12 puzzle with {len(words)} words from your own work', 'Answer key on page two', 'Name and time fields']
@reg('behaviour-chart', 'doc')
def _(n):
    st = [f'Student {i}' for i in range(1, 16)]
    return [('p', 'Mark a star or tick for each day the goal is met. Keep goals positive and few.'), ('fields', ['Class', 'Week of', 'Class goal this week']), ('table', ['Student'] + ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'] + ['Total'], [[s] + [''] * 6 for s in st], [0.3] + [0.11] * 5 + [0.15]), ('h', 'Goals we are working on'), ('check', ['Listen when others speak', 'Finish work on time', 'Keep desks tidy', 'Use kind words']), ('note', n['tips'][0])], False, ['15-student weekly chart with total', 'Class goals checklist']
@reg('birthday-chart', 'doc')
def _(n):
    mo = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
    return [('p', 'Write each child\'s name under the month and the date. Display on the wall and remember to celebrate.'), ('table', mo[:4], [['', '', '', '']] * 6, None), ('table', mo[4:8], [['', '', '', '']] * 6, None), ('table', mo[8:], [['', '', '', '']] * 6, None), ('note', n['tips'][0])], False, ['Twelve month columns with space for names', 'Wall-ready A4']
@reg('certificate-set', 'doc')
def _(n):
    aw = ['Star of the Week', 'Best Helper', 'Great Effort', 'Super Reader'] + [f'Excellent in {x}' for x in n['items'][:2]]
    b = []
    for a in aw:
        b += [('big', 'Certificate of Achievement', 24, n['color'], 'c'), ('big', a, 30, '#222222', 'c'), ('p', ' '), ('big', 'is proudly presented to', 14, '#555555', 'c'), ('big', '_______________________', 22, '#222222', 'c'), ('p', ' '), ('big', f'by {n["aud"][:-1] if n["aud"].endswith("s") else n["aud"]}', 14, '#555555', 'c'), ('big', 'Date: ________    Signature: ________', 14, '#555555', 'c'), ('break',)]
    return b[:-1], False, [f'{len(aw)} printable certificates', 'Name, date and signature lines', 'Awards written for your setting']
@reg('daily-routine-kids', 'doc')
def _(n):
    steps = ['Wake up', 'Brush teeth', 'Get dressed', 'Breakfast', 'Pack bag', 'School / class', 'Homework', 'Play', 'Dinner', 'Bath', 'Read a story', 'Sleep']
    if 'ramadan' in n['id']: steps = ['Wake for sehri', 'Brush teeth', 'Sehri', 'School / class', 'Rest', 'Homework', 'Help with iftar', 'Iftar', 'Prayers and reading', 'Bath', 'Story time', 'Sleep']
    b = [('p', 'Cut the cards apart, stick them in the order of your day, and tick them off. Add small drawings.')]
    for i in range(0, len(steps), 4): b.append(('table', [f'{k + 1}. {s}' for k, s in enumerate(steps[i:i + 4], i)], [['☐ done', '☐ done', '☐ done', '☐ done']] * 2, None))
    return b + [('note', n['tips'][0])], False, ['Twelve routine cards with tick boxes', 'Routine adapted to your household']
@reg('chore-chart-kids', 'doc')
def _(n):
    ch = ['Make my bed', 'Put toys away', 'Help set the table', 'Clear my plate', 'Water the plants', 'Pack my school bag'] + (['Greet the elders'] if 'joint' in n['id'] else [])
    return [('fields', ['Child name', 'Week of']), ('table', ['Chore'] + ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'], [[c] + [''] * 7 for c in ch], [0.25] + [0.107] * 7), ('p', 'Reward at the end of the week: ____________________'), ('break',), ('h', 'Monthly star tracker'), ('table', ['Week 1', 'Week 2', 'Week 3', 'Week 4'], [['☆ ☆ ☆ ☆ ☆ ☆ ☆'] * 4] * 3, None), ('note', n['tips'][0])], False, ['Weekly chore chart plus monthly star tracker', 'Chores adapted to your household', 'Reward line']
# ================= CHEAT SHEETS =================
@reg('keyboard-shortcuts', 'doc')
def _(n):
    ex = [('Ctrl + C / V / X', 'Copy / paste / cut'), ('Ctrl + Z / Y', 'Undo / redo'), ('Ctrl + Arrow key', 'Jump to the end of the data'), ('Ctrl + Shift + L', 'Switch filters on/off'), ('F2', 'Edit the cell'), ('Alt + =', 'Auto-sum selected numbers'), ('Ctrl + ;', "Insert today's date"), ('Ctrl + 1', 'Format cells'), ('F4', 'Lock a cell reference ($A$1)'), ('Alt + Enter', 'New line inside a cell'), ('Ctrl + D', 'Fill down'), ('Ctrl + Home', 'Go to cell A1')]
    wd = [('Ctrl + B / I / U', 'Bold / italic / underline'), ('Ctrl + F / H', 'Find / replace'), ('Ctrl + Enter', 'Page break'), ('Ctrl + S / P', 'Save / print'), ('Windows + Shift + S', 'Screenshot a region'), ('Windows + D', 'Show desktop'), ('Alt + Tab', 'Switch windows'), ('Ctrl + T / W', 'New / close browser tab')]
    return [('p', 'Windows keys shown; on Mac use Cmd instead of Ctrl. Shortcuts save minutes every day.'), ('h', 'Excel and Google Sheets'), ('table', ['Keys', 'What it does'], [list(x) for x in ex], [0.4, 0.6]), ('h', 'Word, browser and Windows'), ('table', ['Keys', 'What it does'], [list(x) for x in wd], [0.4, 0.6]),
            ('h', f"Where {n['aud'].lower()} use them"), ('bullets', [f'{t}: use Ctrl+; for the date, F2 to fix entries' for t in n['tasks'][:3]]), ('note', n['tips'][0])], False, ['12 Excel/Sheets and 8 Word/Windows shortcuts', 'Mac note', f"Where to use them in the work of {n['aud'].lower()}"]
@reg('formula-cheatsheet', 'doc')
def _(n):
    i0, i1, c0 = n['items'][0], n['items'][1], n['costs'][0]
    rows = [['=SUM(B2:B30)', 'Adds numbers', f'Total {c0.lower()} this month'], ['=AVERAGE(B2:B30)', 'Average', 'Average daily amount'], ['=COUNTIF(C:C,"Paid")', 'Counts matches', f'How many {n["client"]}s have paid'], [f'=SUMIF(A:A,"{i0}",D:D)', 'Sums when a label matches', f'Total for {i0.lower()}'],
            ['=IF(B2>C2,"Over","OK")', 'Yes/no check', 'Flag when spending is over budget'], ['=IFERROR(B2/C2,0)', 'Avoids #DIV/0!', 'Margin without errors'], ['=VLOOKUP(A2,Prices!A:B,2,FALSE)', 'Finds a price from a list', f'Price of {i1.lower()}'], ['=TODAY()-A2', 'Days since a date', 'Days since the last order'],
            ['=ROUND(B2*0.15,0)', 'Rounds', 'A 15% add-on rounded to whole rupees'], ['=TEXT(A2,"mmm yyyy")', 'Formats a date as text', 'Month label for summaries'], ['=MAX(B2:B30)', 'Largest value', 'Best day'], ['=RANK(B2,B$2:B$30)', 'Position in a list', 'Rank items by sales']]
    return [('p', 'Twelve formulas that cover most small-business and study sheets. Copy, then change the cell references. Works in Excel, LibreOffice and Google Sheets.'), ('table', ['Formula', 'What it does', f'Example for {n["aud"].lower()}'], rows, [0.36, 0.26, 0.38]), ('note', ' | '.join(n['tips']))], False, ['12 formulas with plain-English meaning', 'Examples written with your own items and costs']
@reg('questions-to-ask', 'doc')
def _(n):
    c = n['client']; i0 = n['items'][0].lower()
    return [('p', 'Good questions save wasted work. Pick the ones that fit, ask them politely and write down the answers.'), ('h', f'Questions to ask a new {c}'), ('check', [f'What do you need, and what is it for?', f'Have you had {i0} done before? What did you like or dislike?', 'When do you need it by?', 'What is your budget range?', 'Who decides and who pays?', 'Anything we must avoid?']),
            ('h', 'Questions to ask a supplier or partner'), ('check', ['What is the total price including delivery?', 'How long does delivery take, and what if it is late?', 'What is your return or replacement policy?', 'Can I get the terms in writing or on WhatsApp?']), ('h', 'Questions to ask yourself before you say yes'), ('check', n['tasks'][:3] + ['Can I really deliver this on time?']), ('note', ' | '.join(n['tips']))], False, ['Questions for clients, suppliers and yourself', f'Written around the work of {n["aud"].lower()}']
@reg('unit-conversions', 'doc')
def _(n):
    area = [['1 marla (standard)', '272.25 sq ft (about 25.3 sq m)'], ['1 kanal', '20 marla = 5,445 sq ft'], ['1 acre', '8 kanal = 43,560 sq ft'], ['1 sq yard', '9 sq ft'], ['1 sq metre', '10.764 sq ft']]
    wt = [['1 kg', '2.205 lb = 1,000 g'], ['1 maund', '40 kg'], ['1 seer', '1/40 maund = 1 kg (approx.)'], ['1 tola', '11.66 g'], ['1 lb', '0.4536 kg']]
    ln = [['1 inch', '2.54 cm'], ['1 foot', '30.48 cm = 12 inch'], ['1 gaz (yard)', '3 feet = 91.44 cm'], ['1 km', '0.6214 mile'], ['1 mile', '1.609 km']]
    vol = [['1 litre', '1,000 ml'], ['1 US cup', '240 ml (approx.)'], ['1 tablespoon', '15 ml (approx.)'], ['1 teaspoon', '5 ml (approx.)'], ['1 US gallon', '3.785 litres'], ['Oven: 180 C', '356 F  (F = C x 9/5 + 32)']]
    order = {'property': [('Area', area), ('Length', ln), ('Weight', wt), ('Kitchen and volume', vol)], 'food': [('Kitchen and volume', vol), ('Weight', wt), ('Length', ln), ('Area', area)], 'trades': [('Length', ln), ('Area', area), ('Weight', wt), ('Kitchen and volume', vol)]}.get(n['group'], [('Weight', wt), ('Length', ln), ('Kitchen and volume', vol), ('Area', area)])
    b = [('p', 'Common conversions in one place. Values are approximate; land measures such as the marla differ by region, so confirm with the local authority before any deal.')]
    for h_, rows in order: b += [('h', h_), ('table', ['Unit', 'Equals'], rows, [0.4, 0.6])]
    return b + [('note', n['tips'][0])], False, ['Area (marla/kanal/acre), weight, length, kitchen', 'Sections ordered for your kind of work', 'Approximation warning for land measures']
@reg('study-techniques', 'doc')
def _(n):
    s0, s1 = n['items'][0], n['items'][1]
    return [('p', 'Five study methods that many students find useful. Try each for a week and keep what works for you.'), ('table', ['Method', 'How to do it', f'Example for {n["aud"].lower()}'], [['Active recall', 'Close the book and write what you remember, then check', f'Write everything you recall about one {s0} topic'], ['Spaced repetition', 'Review after 1 day, 3 days, 7 days, 14 days, 30 days', f'Put {s1} chapters in a review calendar'], ['Feynman method', 'Explain the topic in simple words as if teaching a child', f'Explain a {s0} idea to a family member'],
            ['Past papers', 'Solve under timed conditions, then mark honestly', 'One timed paper a week'], ['Pomodoro', '25 minutes focus, 5 minutes break; longer break after four', 'Four rounds on your weakest subject']], [0.2, 0.42, 0.38]), ('h', 'My plan this week'), ('lines', 3), ('note', ' | '.join(n['tips']))], False, ['Five methods with steps', 'Examples using your own subjects', 'Weekly plan lines']
@reg('time-management', 'doc')
def _(n):
    t = n['tasks']
    return [('p', 'Five methods compared. Use one for a week before trying another.'), ('table', ['Method', 'Idea', 'Good when', f'Try it on'], [['Eisenhower matrix', 'Sort by urgent and important', 'Everything feels urgent', t[0]], ['Time blocking', 'Give tasks fixed slots in the day', 'You lose the day to small jobs', t[1]], ['Two-minute rule', 'If it takes under two minutes, do it now', 'Small jobs pile up', t[2]], ['Eat the frog', 'Do the hardest job first', 'You keep postponing one task', t[3]], ['Batching', 'Do similar tasks together', 'Messages and admin interrupt you', t[4]]], [0.2, 0.28, 0.27, 0.25]), ('h', 'My top three today'), ('check', ['', '', '']), ('note', ' | '.join(n['tips']))], False, ['Five methods with when to use them', 'Test tasks from your own work', 'Top-three box']
@reg('first-week-guide', 'doc')
def _(n):
    t, it = n['tasks'], n['items']
    days = [('Day 1', f'Learn the basics: {it[0]} and {it[1]}'), ('Day 2', t[0]), ('Day 3', f'Practise: {it[2]}'), ('Day 4', t[1]), ('Day 5', f'Review costs: {n["costs"][0]} and {n["costs"][1]}'), ('Day 6', t[2]), ('Day 7', 'Review the week, write three lessons and plan week two')]
    return [('p', f"A day-by-day plan for the first week as a beginner in the work of {n['aud'].lower()}. Adjust to your situation."), ('table', ['Day', 'Do this', 'Done'], [[d, x, '☐'] for d, x in days], [0.12, 0.76, 0.12]), ('h', 'Questions I need answered'), ('lines', 3), ('h', 'Mistakes beginners often make'), ('bullets', n['tips']), ('note', 'Starter guidance only; no results are promised.')], False, ['Seven-day plan from your own tasks and items', 'Questions and mistakes sections']
@reg('safety-reminders', 'doc')
def _(n):
    g = {'trades': ['Switch off power before touching wiring', 'Wear gloves, eye protection and proper shoes', 'Use a stable ladder and never overload sockets', 'Keep tools in their place and cords tidy', 'First-aid box where everyone can find it'], 'food': ['Wash hands before and after handling food', 'Keep raw and cooked food apart', 'Check fridge temperature and expiry daily', 'Keep gas cylinders upright and away from heat', 'Mop spills immediately to prevent slips'], 'fitness': ['Warm up before every session', 'Check equipment before use', 'Keep floors dry and clear', 'Know where the first-aid box and exits are', 'Stop an exercise if there is sharp pain'], 'services': ['Sanitise tools between customers', 'Wear gloves when needed', 'Keep chemicals labelled and closed', 'Keep exits and walkways clear', 'Know where the first-aid box is'], 'health': ['Wash hands before and after each patient', 'Dispose of waste in the right bins', 'Check equipment before use', 'Keep emergency numbers visible', 'Follow your protocols']}.get(n['group'], ['Keep exits clear', 'Know where the first-aid box is', 'Report hazards quickly', 'Keep walkways dry and tidy', 'Keep emergency numbers visible'])
    return [('big', 'SAFETY FIRST', 28, n['color'], 'c')] + [('big', f'• {x}', 14, '#222222') for x in g] + [('p', ' '), ('big', f'For {n["aud"]}', 12, '#555555', 'c'), ('note', 'General reminders; follow local rules and your training.')], False, ['Large-print safety reminders for the wall', 'Written for the hazards of your kind of workplace']
@reg('handover-notes', 'doc')
def _(n):
    return [('p', 'Fill this in whenever someone else takes over your work, even for one day.'), ('fields', ['Name', 'Covering from / to', 'Taking over']), ('h', 'Regular tasks and timing'), ('table', ['Task', 'When', 'Notes'], [[t, '', ''] for t in n['tasks']], [0.45, 0.2, 0.35]), ('h', 'Where things are'), ('bullets', n['items'][:5]), ('h', 'People to call'), ('table', ['Who', 'Phone', 'For what'], [['', '', '']] * 4, [0.3, 0.3, 0.4]), ('note', ' | '.join(n['tips']))], False, ['Task table from your own work', 'Contacts and where-things-are sections']
