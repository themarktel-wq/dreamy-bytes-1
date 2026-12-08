import json
from t2 import *
# ============ HEALTH / FITNESS / MEAL ============
@reg('meal-planner-week', 'doc')
def _(n):
    meals = {'ramadan-household': ['Sehri', 'Iftar', 'Dinner / snack'], 'hostel-student': ['Breakfast', 'Lunch / mess', 'Dinner'], 'gym-owner': ['Breakfast', 'Lunch', 'Dinner']}.get(n['id'], ['Breakfast', 'Lunch', 'Dinner'])
    days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']; ideas = {'student': 'cheap, fast and no-fridge options', 'family': 'dishes the whole family eats', 'pro': 'prep-ahead meals'}
    return [('p', 'Plan the week first, then shop once. Write dishes in the grid and tick what you already have at home.'), ('table', ['Meal'] + days, [[m] + [''] * 7 for m in meals], [0.15] + [0.12] * 7),
            ('h', 'Shopping list'), ('table', ['Item', 'Qty', 'Item', 'Qty'], [['', '', '', '']] * 8, [0.4, 0.1, 0.4, 0.1]), ('h', 'Budget for the week'), ('fields', ['Planned Rs', 'Spent Rs']),
            ('note', 'A planning aid, not dietary advice. ' + n['tips'][0])], True, [f"{len(meals)} meals x 7 days grid", 'Shopping list and weekly budget line', 'Meal slots fitted to ' + n['aud'].lower()]
@reg('workout-plan', 'doc')
def _(n):
    plan = [('Mon', 'Upper body', ['Push-ups', 'Rows', 'Shoulder press']), ('Tue', 'Cardio', ['Brisk walk or run', 'Skipping', 'Cool-down stretch']), ('Wed', 'Lower body', ['Squats', 'Lunges', 'Glute bridge']), ('Thu', 'Rest / mobility', ['Light stretching', 'Walk']),
            ('Fri', 'Full body', ['Burpees', 'Plank', 'Deadlift pattern']), ('Sat', 'Sport / fun', n['items'][:2]), ('Sun', 'Rest', ['Sleep and recover'])]
    if n['id'] in ('cricket-academy-coach',): plan[5] = ('Sat', 'Match / nets', ['Batting', 'Bowling', 'Fielding drills'])
    return [('p', f'A blank-to-fill weekly grid pre-filled with a sample split. Change exercises to suit your own or your {n["client"]}\'s needs; if you have a medical condition, check with a qualified professional first.'),
            ('table', ['Day', 'Focus', 'Exercises', 'Sets x reps', 'Done'], [[d, f, ', '.join(e), '', ''] for d, f, e in plan], [0.1, 0.18, 0.37, 0.25, 0.1]), ('h', 'Week notes'), ('lines', 3), ('note', ' | '.join(n['tips']))], False, ['7-day split with exercises and a sets x reps column', 'Weekly notes lines', 'Sample split for editing (not a prescription)']
@reg('client-progress-sheet', 'xlsx')
def _(n):
    rows = [[nm(n, i), dt(i * 7), 70 + i % 5 * 2 - i // 3, 70 + i % 5 * 2 - i // 3 - 1 - i % 4, (i % 5) + 3, cyc(n['items'], i), None] for i in range(8)]
    return dict(sheet='Progress', howto=['1. One row per check-in per ' + n['client'] + '.', '2. Enter starting and current values (any measure you track: kg, minutes, reps).', '3. Change and a feedback flag are calculated.'],
        cols=[(n['client'].title(), 'text'), ('Check-in date', 'date'), ('Start value', 'num'), ('Current value', 'num'), ('Sessions this month', 'int'), ('Focus area', 'list', n['items']), ('Change', 'f', '=IF({Check-in date}="","",{Current value}-{Start value})', 'num')],
        rows=rows, blanks=60, totals={'Sessions this month': 'sum'}, disclaimer='Sample values only. Track the measures you and your ' + n['client'] + ' agreed; this is not medical advice.')
@reg('session-package-tracker', 'xlsx')
def _(n):
    rows = [[nm(n, i), cyc(['8-session pack', '12-session pack', '20-session pack'], i), [8, 12, 20][i % 3], (i * 3) % ([8, 12, 20][i % 3] + 1), dt(i * 2 - 5), dt(30 + i * 6), None, None] for i in range(8)]
    return dict(sheet='Packages', howto=['1. One row per ' + n['client'] + ' package.', '2. Update "Used" after every session.', '3. Remaining and the renewal flag are calculated.'],
        cols=[(n['client'].title(), 'text'), ('Package', 'text'), ('Sessions bought', 'int'), ('Used', 'int'), ('Start', 'date'), ('Expires', 'date'), ('Remaining', 'f', '=IF({Sessions bought}="","",{Sessions bought}-{Used})', 'int'), ('Flag', 'f', '=IF({Sessions bought}="","",IF({Remaining}<=0,"Renew now",IF({Expires}-TODAY()<=7,"Expiring soon",IF({Remaining}<=2,"Low sessions","OK"))))')],
        rows=rows, blanks=50, totals={'Sessions bought': 'sum', 'Used': 'sum'}, extra_sheets=[('Counts', [('Renew now', '=COUNTIF({Flag},"Renew now")'), ('Expiring soon', '=COUNTIF({Flag},"Expiring soon")'), ('Low sessions', '=COUNTIF({Flag},"Low sessions")')])])
@reg('clinic-daily-register', 'xlsx')
def _(n):
    rows = [[dt(0), i + 1, f'{9 + i // 3}:{(i % 3) * 20:02d}', cyc(['New visit', 'Follow-up', 'Report review', 'Check-up'], i), amt(n, i, 300, 1500, 100) if i % 5 else 0, cyc(['Cash', 'Cash', 'Online'], i), None] for i in range(10)]
    return dict(sheet='Register', howto=['1. One row per visit. Use a token number, NOT full medical details, to protect privacy.', '2. Enter the fee and payment mode.', '3. Daily totals appear on the Summary sheet.', 'Not a medical record system; keep clinical notes in your own approved records.'],
        cols=[('Date', 'date'), ('Token', 'int'), ('Arrival', 'text'), ('Visit type', 'list', ['New visit', 'Follow-up', 'Report review', 'Check-up', 'Procedure']), ('Fee Rs', 'money'), ('Paid by', 'list', ['Cash', 'Online', 'Credit', 'Free']), ('Counted', 'f', '=IF({Token}="","",1)', 'int')],
        rows=rows, blanks=80, totals={'Fee Rs': 'sum', 'Counted': 'sum'}, extra_sheets=[('Summary', [('Total visits', '=SUM({Counted})'), ('Fees collected Rs', '=SUM({Fee Rs})'), ('Follow-up visits', '=COUNTIF({Visit type},"Follow-up")'), ('Free visits', '=COUNTIF({Paid by},"Free")'), ('Cash Rs', '=SUMIF({Paid by},"Cash",{Fee Rs})'), ('Online Rs', '=SUMIF({Paid by},"Online",{Fee Rs})')])])
# ============ HOME ============
@reg('family-calendar', 'doc')
def _(n):
    who = ['Mum / Ammi', 'Dad / Abbu', 'Child 1', 'Child 2', 'Elders'] if 'joint' in n['id'] else ['Mum', 'Dad', 'Child 1', 'Child 2', 'Shared']
    days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
    return [('fields', ['Week starting']), ('table', ['Who'] + days, [[w] + [''] * 7 for w in who], [0.13] + [0.124] * 7), ('h', 'This week\'s family tasks'), ('check', n['tasks'][:5]), ('h', 'Bills and fees due'), ('table', ['What', 'Amount', 'Due date', 'Paid'], [['', '', '', '']] * 3), ('note', n['tips'][0])], True, ['Row per family member, column per day', f"Tasks seeded from the life of {n['aud'].lower()}", 'Bills-due table']
@reg('utility-bill-tracker', 'xlsx')
def _(n):
    bills = ['Electricity', 'Gas', 'Water', 'Internet', 'Mobile', 'Cable / streaming', 'Maintenance / society charges', 'Other recurring'] + ([n['costs'][0]] if n['costs'][0] not in ('Groceries',) else [])
    rows = [[b, dt(5 + i * 3), tm, int(tm * (0.85 + (h(n, i + 40) % 31) / 100) // 100 * 100), None, None] for i, b in enumerate(bills) for tm in [amt(n, i, 800, 14000, 100)]]
    return dict(sheet='Bills', howto=['1. One row per bill, per month (copy the list each month).', '2. Enter this month and last month amounts; change % is calculated.', '3. Mark paid so you never pay twice or miss a due date.'],
        cols=[('Bill', 'text'), ('Due date', 'date'), ('This month Rs', 'money'), ('Last month Rs', 'money'), ('Change %', 'f', '=IF({Last month Rs}="","",IF({Last month Rs}=0,"",({This month Rs}-{Last month Rs})/{Last month Rs}))', 'pct'), ('Paid?', 'list', ['No', 'Yes'])],
        rows=[r[:5] + ['Yes' if i % 2 else 'No'] if False else r[:4] + [None, 'Yes' if i % 2 else 'No'] for i, r in enumerate(rows)], blanks=20, totals={'This month Rs': 'sum', 'Last month Rs': 'sum'})
@reg('home-maintenance', 'xlsx')
def _(n):
    jobs = [('AC / cooler service', 'Before summer', 180), ('Water tank cleaning', 'Every 6 months', 180), ('Pest control', 'Every 6 months', 180), ('Gas and wiring check', 'Yearly', 365), ('Geyser service', 'Before winter', 365), ('Roof leak check', 'Before monsoon', 365), ('Generator / UPS battery check', 'Every 6 months', 180)] + [(t, 'As needed', 90) for t in n['tasks'][:2]]
    rows = [[j, f, d, dt(-d + 30 + i * 11), None, None] for i, (j, f, d) in enumerate(jobs)]
    return dict(no_value_chart=True, sheet='Maintenance', howto=['1. Edit the interval (days) to your own schedule.', '2. After each job, type the new "Last done" date.', '3. Next due and a flag are calculated from today\'s date.'],
        cols=[('Job', 'text'), ('When', 'text'), ('Every (days)', 'int'), ('Last done', 'date'), ('Next due', 'f', '=IF({Last done}="","",{Last done}+{Every (days)})', 'date'), ('Flag', 'f', '=IF({Last done}="","",IF({Next due}<TODAY(),"Overdue",IF({Next due}-TODAY()<=14,"Due soon","OK")))')],
        rows=rows, blanks=15, widths={'Job': 32})
@reg('eid-planner', 'xlsx')
def _(n):
    people = [('Parents', 'Clothes + eidi'), ('Spouse', 'Gift'), ('Child 1', 'Clothes + eidi'), ('Child 2', 'Shoes + eidi'), ('Siblings', 'Eidi'), ('Nieces / nephews', 'Eidi'), ('Neighbours', 'Sweets box'), ('House help', 'Eid gift')]
    rows = [[w, g, amt(n, i, 1000, 12000, 500), 0 if i % 2 else amt(n, i, 500, 6000, 500), None, 'Done' if i % 3 == 0 else 'To buy'] for i, (w, g) in enumerate(people)]
    return dict(sheet='Eid plan', howto=['1. List everyone you buy for or give eidi to.', '2. Set a budget per person and enter what you have already spent.', '3. Remaining and the total vs your overall cap are calculated.'],
        cols=[('For', 'text'), ('What', 'text'), ('Budget Rs', 'money'), ('Spent Rs', 'money'), ('Left Rs', 'f', '=IF({For}="","",{Budget Rs}-{Spent Rs})', 'money'), ('Status', 'list', ['To buy', 'Done'])],
        rows=rows, blanks=25, totals={'Budget Rs': 'sum', 'Spent Rs': 'sum', 'Left Rs': 'sum'}, extra_sheets=[('Cap check', [('Your overall Eid cap Rs (type it in B1)', 60000), ('Planned total', '=SUM({Budget Rs})'), ('Over / under cap', '=B1-B2')])])
@reg('ramadan-budget', 'xlsx')
def _(n):
    cats = n['costs'] + ['Zakat / sadaqah (your own intention)', 'Eid preparations', 'Utilities (higher in summer)']
    rows = [[c, amt(n, i, 3000, 40000, 500), amt(n, i + 7, 2000, 40000, 500), None, None] for i, c in enumerate(cats)]
    return dict(sheet='Ramadan budget', howto=['1. Plan the month before it starts: enter planned amounts.', '2. Update "Spent" weekly.', '3. Difference shows over/under budget per line.'],
        cols=[('Category', 'text'), ('Planned Rs', 'money'), ('Spent Rs', 'money'), ('Difference Rs', 'f', '=IF({Category}="","",{Planned Rs}-{Spent Rs})', 'money'), ('Check', 'f', '=IF({Category}="","",IF({Spent Rs}>{Planned Rs},"Over budget","Within budget"))')],
        rows=rows, blanks=12, totals={'Planned Rs': 'sum', 'Spent Rs': 'sum', 'Difference Rs': 'sum'})
@reg('iftar-sehri-planner', 'doc')
def _(n):
    rows = [[str(d), '', '', ''] for d in range(1, 31)]
    return [('p', 'Plan a menu and what to prep the day before. Write dishes your family already likes and keep sehri simple.'), ('table', ['Day', 'Sehri', 'Iftar', 'Prep the day before'], rows, [0.1, 0.3, 0.35, 0.25]), ('h', 'Weekly grocery top-up'), ('lines', 3), ('note', n['tips'][0])], False, ['30-day sehri and iftar grid', 'Prep-ahead column', 'Weekly grocery lines']
# ============ CONTENT ============
@reg('content-calendar-30', 'xlsx')
def _(n):
    fm = ['Reel', 'Carousel', 'Story', 'Photo', 'Live', 'Short video', 'Blog / article', 'Post']
    pr = ['Behind the scenes of: ', 'Tip: ', 'Common mistake: ', 'Customer question: ', 'Before/after: ', 'Day in my work: ']
    rows = [[dt(i), cyc(['Instagram', 'Facebook', 'YouTube', 'TikTok'], i), cyc(fm, i * 3), pr[i % 6] + n['items'][i % len(n['items'])], cyc(['Idea', 'Drafted', 'Scheduled', 'Posted'], i), None] for i in range(14)]
    return dict(sheet='Calendar', howto=['1. Pick a platform and format for each date; prompts in the Idea column are starters written for your work.', '2. Set a status as you go.', '3. The Counts sheet shows how many posts are in each stage.'],
        cols=[('Date', 'date'), ('Platform', 'list', ['Instagram', 'Facebook', 'YouTube', 'TikTok', 'LinkedIn', 'Blog']), ('Format', 'list', fm), ('Idea / hook', 'text'), ('Status', 'list', ['Idea', 'Drafted', 'Scheduled', 'Posted']), ('Weekday', 'f', '=IF({Date}="","",TEXT({Date},"ddd"))')],
        rows=rows, blanks=20, widths={'Idea / hook': 46}, extra_sheets=[('Counts', [(s, '=COUNTIF({Status},"%s")' % s) for s in ['Idea', 'Drafted', 'Scheduled', 'Posted']])])
@reg('post-idea-bank', 'doc')
def _(n):
    it = n['items']; secs = [('Teach', ['3 mistakes to avoid with {i}', 'How to choose {i}', 'A beginner\'s guide to {i}', 'Myth vs fact about {i}', 'What {c}s ask most about {i}']),
        ('Show', ['Behind the scenes: preparing {i}', 'Before and after: {i}', 'A day in my work with {i}', 'Meet the tools I use for {i}']), ('Sell', ['Why {c}s pick our {i}', 'Package or price list for {i}', 'Limited slots for {i}', 'How to book {i}']), ('Connect', ['A question for my {c}s about {i}', 'The story behind why I started {i}', 'Thank-you post: feature a happy {c} (with permission)'])]
    bl = [('p', 'A bank of post ideas written around your own work. Pick, tweak, and post. Never promise results you cannot guarantee.')]
    for t, ls in secs: bl += [('h', t), ('bullets', [l.format(i=cyc(it, k + len(t)), c=n['client']) for k, l in enumerate(ls)])]
    bl += [('h', 'Your own ideas'), ('lines', 4), ('note', ' | '.join(n['tips']))]
    return bl, False, ['Four groups: teach, show, sell, connect', 'Prompts built from your own work items', 'Space for your own ideas']
@reg('caption-templates', 'doc')
def _(n):
    i0, i1 = n['items'][0], n['items'][1]
    caps = [('New offer', f"Now available: {i0}. Includes [what is included]. Message us on [WhatsApp number] to book. Limited slots this week."), ('Behind the scenes', f"This is how we prepare {i1}. Step 1: [..]. Step 2: [..]. Questions? Ask below."),
            ('Thank-you', f"Thank you to everyone who chose us this month. If we helped you with {i0}, tell us in the comments (only if you are comfortable)."), ('Reminder', f"Reminder: bookings for {i1} close on [date]. DM us to reserve your place."),
            ('Educational', f"3 things to know before you choose {i0}: 1) [..] 2) [..] 3) [..]. Save this post for later."), ('Price list', f"Our rates for {i1}: [item] Rs [..], [item] Rs [..]. Prices may change; message for custom needs.")]
    bl = [('p', 'Fill the [brackets] and post. Keep claims honest: do not promise results, and only share customer details with their permission.')]
    for t, c in caps: bl += [('h', t), ('p', c)]
    bl.append(('note', ' | '.join(n['tips'])))
    return bl, False, ['Six ready-to-edit captions', f"Written with your items: {i0}, {i1} and more", 'Honesty reminders']
@reg('reels-script-planner', 'doc')
def _(n):
    out = [('p', 'One page per video. Plan the hook before filming; keep it short.')]
    for k in range(2):
        out += [('h', f'Video {k + 1}: {n["items"][k]}'), ('fields', ['Hook (first 3 seconds)', 'Main point', 'Call to action']), ('table', ['Shot', 'What is on screen', 'What I say', 'Seconds'], [[str(j), '', '', ''] for j in range(1, 6)], [0.1, 0.35, 0.4, 0.15]), ('check', ['Good light', 'Clean audio', 'Captions added', 'Hashtags / title ready'])]
    out.append(('note', ' | '.join(n['tips'])))
    return out, False, ['Two script pages with hook, shot list and CTA', 'Pre-publish check', f"Video topics seeded with {n['items'][0].lower()} and {n['items'][1].lower()}"]
@reg('analytics-log', 'xlsx')
def _(n):
    rows = [[dt(i * 7), 1000 + i * 55 + h(n, i) % 40, 500 + i * 40, 5 + i % 3, 20 + i * 4, 3 + i % 4, None, None] for i in range(10)]
    return dict(sheet='Weekly', howto=['1. Once a week, copy numbers from your insights page.', '2. Engagement rate and weekly follower change are calculated.', '3. Note the post that did best in the Notes column.'],
        cols=[('Week of', 'date'), ('Followers', 'int'), ('Reach', 'int'), ('Posts', 'int'), ('Likes + comments + saves', 'int'), ('Messages / enquiries', 'int'), ('Engagement %', 'f', '=IF({Reach}="","",IF({Reach}=0,0,{Likes + comments + saves}/{Reach}))', 'pct'), ('Follower change', 'f', '=IF({Followers}="","",IF(ROW()=2,"",{Followers}-OFFSET({Followers},-1,0)))', 'int'), ('Notes', 'text')],
        rows=[r[:8] + [''] for r in rows], blanks=40, widths={'Notes': 30})
# ============ CAREER ============
@reg('job-application-tracker', 'xlsx')
def _(n):
    co = ['Company A', 'Company B', 'Company C', 'Company D', 'Company E', 'Company F', 'Company G', 'Company H', 'Company I']; roles = {'fresh-graduate': ['Trainee Officer', 'Management Trainee', 'Junior Analyst', 'Intern'], 'gulf-job-applicant': ['Technician', 'Site Supervisor', 'Driver', 'Store Keeper'], 'job-seeker': ['Sales Executive', 'Customer Support', 'Accounts Assistant', 'Office Admin']}.get(n['id'], ['Associate', 'Executive', 'Assistant', 'Officer'])
    rows = [[co[i], roles[i % 4], dt(i * 3 - 14), cyc(['Applied', 'Interview', 'Rejected', 'Offer', 'Applied', 'Waiting'], i), dt(i * 3 - 7), None] for i in range(9)]
    return dict(sheet='Applications', howto=['1. Add every application the day you send it.', '2. Update the stage; the follow-up flag tells you who to chase.', '3. Keep the CV version you sent in the Notes column.'],
        cols=[('Company', 'text'), ('Role', 'text'), ('Applied on', 'date'), ('Stage', 'list', ['Applied', 'Interview', 'Offer', 'Rejected', 'Waiting']), ('Follow up on', 'date'), ('Flag', 'f', '=IF({Applied on}="","",IF(OR({Stage}="Rejected",{Stage}="Offer"),"Closed",IF({Follow up on}<=TODAY(),"Follow up now","Wait")))'), ('Notes', 'text')],
        rows=[r + [''] for r in rows], blanks=60, extra_sheets=[('Counts', [(s, '=COUNTIF({Stage},"%s")' % s) for s in ['Applied', 'Interview', 'Offer', 'Rejected', 'Waiting']])])
@reg('interview-prep', 'doc')
def _(n):
    qs = ['Tell me about yourself.', 'Why do you want this job?', 'What are your strengths?', 'Describe a problem you solved.', 'Where do you see yourself in 3 years?', 'Why should we hire you?', 'Do you have questions for us?'] + (['Are you ready to relocate and work in shifts?', 'How do you handle living away from family?'] if n['id'] == 'gulf-job-applicant' else [])
    out = [('p', 'Write your own answer under each question in 3-4 lines. Practise aloud; do not memorise.')]
    for q in qs[:8]: out += [('h', q), ('lines', 2)]
    out += [('h', 'Before the interview'), ('check', n['tasks'][:5] + ['Print CV copies', 'Plan your route and arrive 15 minutes early']), ('note', ' | '.join(n['tips']))]
    return out, False, ['Common questions with writing lines', 'Day-before checklist', 'Tips for ' + n['aud'].lower()]
@reg('resume-sections', 'doc')
def _(n):
    return [('p', 'Answer each prompt in bullet form. Then copy the best lines into your CV. This is a worksheet to build your content, not a CV design template.'), ('h', 'Contact'), ('fields', ['Full name', 'Phone / WhatsApp', 'Email (professional)', 'City', 'LinkedIn / portfolio link']),
            ('h', 'Summary (2 lines): who you are and what you offer'), ('lines', 2), ('h', 'Skills'), ('check', [f'{x}: where have you used it?' for x in n['items'][:5]]), ('h', 'Experience / projects (what you did + the result)'), ('lines', 5),
            ('h', 'Education and certificates'), ('lines', 3), ('h', 'Checks before sending'), ('check', ['No spelling mistakes', 'One or two pages', 'Dates correct', 'Tailored to the job ad']), ('note', ' | '.join(n['tips']))], False, ['Prompts for contact, summary, skills, experience, education', 'Pre-send checks', f"Skill prompts based on the needs of {n['aud'].lower()}"]
@reg('thirty-60-90', 'doc')
def _(n):
    return [('p', 'Write what you will learn, deliver and improve in the first 90 days. Share it with your manager in week one.'), ('h', 'Days 1-30: Learn'), ('check', n['tasks'][:3] + ['Meet key colleagues', 'Understand the main tools and process']),
            ('h', 'Days 31-60: Contribute'), ('check', ['Own one small task end to end', 'Ask for feedback', 'Improve one process']), ('h', 'Days 61-90: Own'), ('check', ['Lead one piece of work', 'Share a results summary with my manager', 'Agree next 90-day goals']),
            ('h', 'Questions to ask my manager'), ('lines', 3), ('note', ' | '.join(n['tips']))], False, ['Three 30-day blocks with tick boxes', 'Manager questions', 'Starter tasks based on ' + n['aud'].lower()]
@reg('gulf-job-docs', 'xlsx')
def _(n):
    docs = [('Passport (valid 6+ months)', 'Passport office'), ('Passport-size photos', 'Studio'), ('Degree / diploma attestation', 'HEC / MOFA as required'), ('Experience letters', 'Past employers'), ('Medical test report', 'Approved centre'), ('Police character certificate', 'Police'), ('Visa / e-number copy', 'Employer / agent'), ('Employment contract copy', 'Employer'), ('Return / flight ticket', 'Agent / airline'), ('Protector / emigration clearance if required', 'Check current rules')]
    rows = [[d, w, cyc(['Done', 'In progress', 'Not started'], i), dt(10 + i * 5), 0 if i % 2 else amt(n, i, 500, 15000, 500), None] for i, (d, w) in enumerate(docs)]
    return dict(sheet='Documents', howto=['1. Rules change, so check the embassy, your employer and official sites for the current list. This sheet only helps you keep track.', '2. Keep scanned copies of every document and receipt.', '3. Never pay anyone without a receipt; verify the agent and employer independently.'],
        cols=[('Document / step', 'text'), ('Where from', 'text'), ('Status', 'list', ['Not started', 'In progress', 'Done']), ('Target date', 'date'), ('Cost Rs', 'money'), ('Days left', 'f', '=IF({Target date}="","",IF({Status}="Done","Done",{Target date}-TODAY()))', 'int')],
        rows=rows, blanks=15, totals={'Cost Rs': 'sum'}, widths={'Document / step': 38}, disclaimer='Sample list only; requirements differ by country, employer and year. Always verify with official sources.')
