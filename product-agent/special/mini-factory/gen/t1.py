"""Type implementations part 1. REG[type_id] = (kind, fn) ; fn(n) -> xlsx spec | (blocks, landscape, features) | (body, js, features)"""
import zlib, datetime
from engine import BASE
REG = {}
def reg(tid, kind):
    def d(fn): REG[tid] = (kind, fn); return fn
    return d
NAMES = ['Ayesha','Bilal','Hina','Usman','Sana','Hamza','Zainab','Faisal','Maryam','Ali','Noor','Imran','Sadia','Kamran','Iqra','Talha','Rabia','Saad','Mehwish','Danish']
def h(n, i): return zlib.crc32(f"{n['id']}{i}".encode())
def nm(n, i): return NAMES[(h(n, 0) + i * 7) % len(NAMES)]
def amt(n, i, lo, hi, step=50): return lo + (h(n, i + 100) % max(1, (hi - lo) // step)) * step
def dt(i): return BASE + datetime.timedelta(days=i)
def cyc(l, i): return l[i % len(l)]
def tbl(rows): return rows
CHK = '☐'

WED_SERV = ['Venue / hall', 'Caterer', 'Decorator', 'Photographer', 'Makeup and mehndi artist', 'Tailor', 'Transport', 'Cards printing']
def EV_(n): return WED_SERV if n['group'] == 'home' else n['items']
# ============ EVENTS ============
@reg('wedding-checklist', 'doc')
def _(n):
    role = n['aud']
    b = [('p', f"A countdown checklist from the first decision to the day after. The last two sections are written for {role.lower()}, using the tasks and items of that work."),
         ('h', '12 to 6 months before'), ('check', ['Agree the total budget and who pays what', 'Fix a date range with both families', 'Draft a first guest-list number', 'Shortlist and visit venues', 'Decide which functions you will hold (mehndi, barat, walima)']),
         ('h', '6 to 3 months before'), ('check', ['Book venue and caterer with a written advance receipt', 'Book photographer and decor', 'Order outfits and schedule fittings', 'Start invitation design and printing', 'Plan transport for family and guests']),
         ('h', '3 to 1 month before'), ('check', ['Confirm every vendor in writing', 'Finalise the guest list and send invitations', 'Plan the menu tasting', 'Confirm accommodation for outstation guests', 'Prepare an emergency kit (sewing, safety pins, medicines you already use)']),
         ('h', 'Final week'), ('check', ['Confirm final headcount with caterer and venue', 'Share the timeline with family and vendors', 'Pack the day-of bag and documents', 'Pay balances due and note receipts', 'Assign one family contact for each vendor']),
         ('h', f"Your role: {role} tasks"), ('check', n['tasks']),
         ('h', 'Things to confirm in your area'), ('check', [f'{x}: who, when, how much' for x in EV_(n)[:6]]),
         ('h', 'After the event'), ('check', ['Collect belongings and return hired items', 'Pay remaining vendors and record receipts', 'Send thank-you messages', 'Back up photos and videos in two places']),
         ('note', 'Tick boxes by hand or edit the Word file. Tips: ' + ' | '.join(n['tips']))]
    return b, False, ['Six countdown stages with tick boxes', f"A section of tasks for {n['aud'].lower()}", 'A confirmation list built from your items', 'After-event wrap-up']
@reg('wedding-budget', 'xlsx')
def _(n):
    cats = (n['costs'] if n['group'] != 'home' else ['Venue / hall', 'Catering', 'Mehndi function', 'Barat function', 'Walima function']) + ['Outfits and jewellery', 'Photography', 'Decor and flowers', 'Transport', 'Invitations and gifts', 'Miscellaneous buffer']
    rows = [[c, amt(n, i, 20000, 400000, 5000), amt(n, i + 50, 0, 200000, 5000) if i % 3 else 0, None, None] for i, c in enumerate(cats)]
    return dict(sheet='Budget', howto=['1. Type your own categories in column A (delete the sample ones).', '2. Enter the planned amount, then the amount already paid.', '3. Balance and status are calculated for you.', '4. Totals at the bottom show planned, paid and still to pay.'],
        cols=[('Category', 'text'), ('Planned Rs', 'money'), ('Paid Rs', 'money'), ('Balance Rs', 'f', '=IF({Category}="","",{Planned Rs}-{Paid Rs})', 'money'), ('Status', 'f', '=IF({Category}="","",IF({Paid Rs}>={Planned Rs},"Paid in full",IF({Paid Rs}>0,"Part paid","Not paid")))')],
        rows=rows, blanks=14, totals={'Planned Rs': 'sum', 'Paid Rs': 'sum', 'Balance Rs': 'sum'},
        extra_sheets=[('Summary', [('Total planned', '=SUM({Planned Rs})'), ('Total paid', '=SUM({Paid Rs})'), ('Still to pay', '=SUM({Planned Rs})-SUM({Paid Rs})'), ('Share paid', '=IF(SUM({Planned Rs})=0,0,SUM({Paid Rs})/SUM({Planned Rs}))')])])
@reg('guest-list', 'xlsx')
def _(n):
    groups = {'wedding-planner': ['Bride side', 'Groom side', 'Friends', 'VIP', 'Vendors'], 'couple-planning-wedding': ["Bride's family", "Groom's family", 'Friends', 'Colleagues', 'Neighbours'],
              'birthday-party-planner': ['Family', 'Friends', 'Classmates', 'Neighbours', 'Cousins'], 'corporate-event-organiser': ['Speakers', 'Clients', 'Staff', 'Sponsors', 'Press'],
              'joint-family-household': ['Our elders', 'Cousins', 'In-laws', 'Neighbours', 'Friends'], 'newlyweds': ['Both families', 'Friends', 'Colleagues', 'Neighbours', 'Elders'], 'eid-planner': ['Relatives', 'Friends', 'Neighbours', 'Colleagues', 'Elders']}.get(n['id'], ['Family', 'Friends', 'VIP', 'Others', 'Vendors'])
    rows = [[f"{nm(n,i)} family" if i % 2 else nm(n, i), cyc(groups, i), 2 + i % 4, 'Yes' if i % 3 else 'Pending', (i % 5) + 1, f'0300-123{4000+i}', ''] for i in range(10)]
    return dict(sheet='Guests', howto=['1. List each household or guest in column A.', '2. Choose a group, enter how many people were invited and whether they confirmed.', '3. Confirmed headcount is added up for you for caterer and seating.'],
        cols=[('Guest or household', 'text'), ('Group', 'list', groups), ('Invited', 'int'), ('RSVP', 'list', ['Yes', 'No', 'Pending']), ('Table', 'int'), ('Phone', 'text'), ('Notes', 'text'), ('Confirmed heads', 'f', '=IF({RSVP}="Yes",{Invited},0)', 'int')],
        rows=[r + [None] for r in rows], blanks=60, totals={'Invited': 'sum', 'Confirmed heads': 'sum'},
        extra_sheets=[('Headcount', [('Invited in total', '=SUM({Invited})'), ('Confirmed heads', '=SUM({Confirmed heads})'), ('Yes replies', '=COUNTIF({RSVP},"Yes")'), ('Pending replies', '=COUNTIF({RSVP},"Pending")'), ('Declined', '=COUNTIF({RSVP},"No")')])])
@reg('function-timeline', 'doc')
def _(n):
    fn = {'couple-planning-wedding': ['Mehndi', 'Barat', 'Walima'], 'wedding-planner': ['Mehndi', 'Barat', 'Walima'], 'marquee-banquet-owner': ['Setup', 'Guest arrival', 'Dinner'],
          'corporate-event-organiser': ['Setup', 'Registration', 'Sessions'], 'birthday-party-planner': ['Setup', 'Games', 'Cake and food'], 'florist': ['Delivery', 'Setup', 'Touch-up'], 'event-decorator': ['Setup', 'Event', 'Teardown']}.get(n['id'], ['Preparation', 'Event', 'Wrap-up'])
    blocks = [('p', 'Fill in the time for each step. Give each line one owner so nothing is "everyone\'s job".')]
    for k, f in enumerate(fn):
        rows = [[f'__:__', f"{t}", '', ''] for t in n['tasks'][k * 2:k * 2 + 2]] + [['__:__', '', '', '']] * 2
        blocks += [('h', f), ('table', ['Time', 'Activity', 'Owner', 'Notes'], rows, [0.12, 0.45, 0.2, 0.23])]
    blocks.append(('note', 'Share a copy with every vendor and family contact. Tips: ' + ' | '.join(n['tips'])))
    return blocks, False, [f"{len(fn)} stage tables ({', '.join(fn)})", 'Time, activity, owner and notes columns', f"Pre-filled with tasks from the work of {n['aud'].lower()}"]
@reg('vendor-contact-sheet', 'xlsx')
def _(n):
    rows = [[cyc(EV_(n), i) + ' vendor', cyc(EV_(n), i), nm(n, i), f'0321-55{5000+i}', amt(n, i, 15000, 250000, 5000), amt(n, i + 9, 5000, 80000, 5000), None, dt(10 + i * 9), 'Booked' if i % 2 else 'Quoted'] for i in range(8)]
    return dict(sheet='Vendors', howto=['1. One row per vendor or supplier.', '2. Enter the quote and advance paid; balance is calculated.', '3. Put the due date of the balance so you can sort by it.'],
        cols=[('Vendor', 'text'), ('Service', 'list', EV_(n)), ('Contact person', 'text'), ('Phone', 'text'), ('Quote Rs', 'money'), ('Advance Rs', 'money'), ('Balance Rs', 'f', '=IF({Vendor}="","",{Quote Rs}-{Advance Rs})', 'money'), ('Balance due', 'date'), ('Status', 'list', ['Quoted', 'Booked', 'Paid', 'Cancelled'])],
        rows=rows, blanks=25, totals={'Quote Rs': 'sum', 'Advance Rs': 'sum', 'Balance Rs': 'sum'})
@reg('event-run-sheet', 'doc')
def _(n):
    rows = [[f'{9 + i}:00', t, '', ''] for i, t in enumerate(n['tasks'])] + [['', '', '', '']] * 3
    return [('p', 'One page for the whole day. Print it, give copies to key people, and keep your phone numbers on the back.'), ('fields', ['Event / client', 'Date', 'Venue', 'Main contact and phone', 'Expected guests']),
            ('h', 'Run order'), ('table', ['Time', 'What happens', 'Owner', 'Done'], rows, [0.12, 0.5, 0.2, 0.18]), ('h', 'Items to bring or check'), ('check', EV_(n)[:6]),
            ('h', 'Problems and decisions on the day'), ('lines', 4), ('note', ' | '.join(n['tips']))], False, ['Fields for client, venue and contact', f"Run order seeded with {n['aud'].lower()} tasks", 'Bring-or-check list from your own items', 'Space for issues on the day']
@reg('decor-brief', 'doc')
def _(n):
    return [('p', 'A short brief to agree the look and the limits before anything is bought or booked.'), ('fields', ['Client name and phone', 'Event type and date', 'Venue and size', 'Theme', 'Main colours', 'Budget (Rs)']),
            ('h', 'Elements wanted (tick and add size or count)'), ('check', EV_(n)), ('h', 'Inspiration and must-nots'), ('lines', 3), ('h', 'Approval'), ('fields', ['Advance received', 'Client approval date', 'Changes allowed until']), ('note', 'Agree changes in writing. Tips: ' + ' | '.join(n['tips']))], False, ['Client, venue and budget fields', 'Elements list from your own work items', 'Approval and change-cutoff lines']
@reg('booking-form-event', 'doc')
def _(n):
    return [('p', 'A one-page booking form to record the details and the advance. It is not a legal contract; have a professional review any contract you use.'), ('fields', ['Name', 'Phone / WhatsApp', 'Address', 'Event date and time', 'Venue', 'Expected guests', 'Package or service chosen']),
            ('h', 'Services requested'), ('check', EV_(n)), ('h', 'Payment'), ('table', ['Item', 'Amount Rs', 'Date', 'Received by'], [['Total', '', '', ''], ['Advance', '', '', ''], ['Balance due', '', '', '']]),
            ('h', 'Notes and special requests'), ('lines', 3), ('fields', ['Client signature', 'Date'])], False, ['Client and event fields', 'Service tick list from your own items', 'Advance and balance table']
# ============ KIDS (pdf) ============
@reg('reward-chart', 'doc')
def _(n):
    goals = {'school-teacher': ['Homework done', 'Helped a friend', 'Sat quietly', 'Raised hand', 'Tidied desk', 'Read aloud'], 'home-tuition-teacher': ['Homework done', 'Brought books', 'Finished worksheet', 'Revised yesterday\'s lesson', 'Asked a question', 'On time'],
             'montessori-preschool-teacher': ['Washed hands', 'Shared toys', 'Tidied up', 'Used kind words', 'Lined up', 'Tried new food'], 'parent-of-school-kids': ['Packed school bag', 'Homework done', 'Brushed teeth', 'Ready on time', 'Read 15 minutes', 'Helped at home'],
             'working-mother': ['Ready on time', 'Homework done', 'Cleaned room', 'Brushed teeth', 'Helped with dinner', 'In bed on time'], 'joint-family-household': ['Greeted elders', 'Homework done', 'Tidied room', 'Shared with cousins', 'Helped in kitchen', 'In bed on time'],
             'homemaker': ['Made bed', 'Homework done', 'Tidied toys', 'Helped set table', 'Brushed teeth', 'Kind words']}.get(n['id'], ['Homework done', 'Tidy room', 'Kind words', 'Ready on time', 'Reading', 'Helped others'])
    days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    return [('p', f"Child name: ____________   Week of: ____________    My big reward: ____________________"), ('table', ['Goal'] + days + ['Stars'], [[g] + [''] * 8 for g in goals] + [['Bonus star'] + [''] * 8], [0.25] + [0.075] * 8 + [0.1]),
            ('p', 'How to use: colour or stick one star for each goal done. Agree the reward and the number of stars with your child before the week starts.'), ('note', 'Keep rewards small and kind. ' + n['tips'][0])], True, [f"{len(goals)} goals written for {n['aud'].lower()}", 'Mon-Sun star grid with bonus row', 'Space to agree the weekly reward']
@reg('maths-drill', 'doc')
def _(n):
    import random; r = random.Random(h(n, 5)); mont = n['id'].startswith('montessori'); hi = 9 if mont else 20; items = [i for i in n['items'] if len(i.split()) < 3][:5]
    add = [f"{r.randint(1, hi)} + {r.randint(1, hi)} = ____" for _ in range(10)]; sub = [(lambda a, b: f"{max(a, b)} − {min(a, b)} = ____")(r.randint(1, hi), r.randint(1, hi)) for _ in range(10)]
    mul = [f"{r.randint(2, 9)} × {r.randint(2, 9 if mont else 12)} = ____" for _ in range(10)]
    wp = [f"{nm(n, i)} has {r.randint(5, 25)} {it.lower()} and gets {r.randint(2, 9)} more. How many now? ____" for i, it in enumerate(items)]
    ans = []
    import re
    def solve(s):
        m = re.match(r'(\d+) ([+−×]) (\d+)', s); a, o, b = int(m.group(1)), m.group(2), int(m.group(3)); return a + b if o == '+' else a - b if o == '−' else a * b
    key = ', '.join(f"{i+1}) {solve(s)}" for i, s in enumerate(add)) + ' | ' + ', '.join(f"{i+1}) {solve(s)}" for i, s in enumerate(sub)) + ' | ' + ', '.join(f"{i+1}) {solve(s)}" for i, s in enumerate(mul))
    return [('fields', ['Name', 'Date']), ('h', 'A. Addition'), ('table', ['', '', ''], [[add[i], add[i + 5], ''] for i in range(5)]), ('h', 'B. Subtraction'), ('table', ['', '', ''], [[sub[i], sub[i + 5], ''] for i in range(5)]),
            ('h', 'C. Times tables'), ('table', ['', '', ''], [[mul[i], mul[i + 5], ''] for i in range(5)]), ('h', 'D. Word problems'), ('bullets', wp), ('break',), ('h', 'Answer key (teacher/parent)'), ('p', key)], False, ['Four sections: addition, subtraction, times tables, word problems', 'Answer key on the last page', f"Number range chosen for {n['aud'].lower()}"]
@reg('reading-log-kids', 'doc')
def _(n):
    return [('fields', ['Name', 'Month']), ('table', ['Date', 'Book title', 'Pages', 'My favourite part', 'Parent/teacher initial'], [[''] * 5] * 14, [0.12, 0.28, 0.1, 0.35, 0.15]),
            ('p', 'My reading goal this month: ____ books.   Reward when I reach it: ______________'), ('note', n['tips'][0] + '. Read together for 10 minutes if your child is just starting.')], False, ['Date, title, pages and favourite-part columns', 'Monthly goal and reward line', 'Adult initial column']
@reg('weekly-timetable-kids', 'doc')
def _(n):
    slots = ['Wake and get ready', 'School / class', 'Lunch and rest', 'Homework', 'Play outside', 'Reading', 'Dinner', 'Bedtime routine']
    if 'tuition' in n['id'] or 'academy' in n['id']: slots = ['School', 'Rest', 'Tuition / class', 'Homework', 'Play', 'Reading', 'Dinner', 'Sleep']
    return [('fields', ['Name']), ('table', ['Time / activity', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'], [[s] + [''] * 7 for s in slots] + [['Special']+['']*7], [0.2] + [0.114] * 7), ('p', 'Fill in times and colour-code each activity. Put it on the wall where your child can see it.'), ('note', n['tips'][0])], True, ['Mon-Sun grid with 8 routine rows', 'A free "special" row for events and tests', 'Landscape page to print and display']
@reg('homework-planner', 'doc')
def _(n):
    subs = n['items'][:6] if n['group'] == 'teachers' else ['Maths', 'English', 'Urdu', 'Science', 'Islamiat', 'Social studies']
    return [('fields', ['Name', 'Week starting']), ('table', ['Subject', 'Task', 'Due', 'Done', 'Parent sign'], [[s, '', '', '', ''] for s in subs for _ in (0, 1)], [0.2, 0.38, 0.12, 0.1, 0.2]), ('h', 'Tests and projects coming up'), ('lines', 3), ('note', n['tips'][0])], False, ['Subject rows with task, due, done and parent-sign columns', 'Tests and projects space']
@reg('kids-allowance', 'xlsx')
def _(n):
    rows = [[dt(i * 7), cyc(['Weekly pocket money', 'Helped with chores', 'Eidi', 'Good marks gift', 'Sold old toys'], i), amt(n, i, 100, 1000, 50), 0, 0, None] for i in range(6)]
    rows += [[dt(3 + i * 9), cyc(['Snacks', 'Stationery', 'Toy', 'Gift for friend'], i), 0, amt(n, i + 20, 50, 400, 50), amt(n, i + 30, 0, 200, 50), None] for i in range(4)]
    return dict(sheet='Pocket money', howto=['1. Write each money in (Earned) or money out (Spent / Saved).', '2. Balance after each row is calculated.', 'Teach three jars: spend, save, give.'],
        cols=[('Date', 'date'), ('What for', 'text'), ('Earned Rs', 'money'), ('Spent Rs', 'money'), ('Put in savings Rs', 'money'), ('Balance Rs', 'f', '=IF({Date}="","",SUM({^Earned Rs}:{Earned Rs})-SUM({^Spent Rs}:{Spent Rs})-SUM({^Put in savings Rs}:{Put in savings Rs}))', 'money')],
        rows=rows, blanks=30, totals={'Earned Rs': 'sum', 'Spent Rs': 'sum', 'Put in savings Rs': 'sum'})
