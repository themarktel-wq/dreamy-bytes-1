import json
from t3 import *
# ============ BUSINESS TEMPLATES ============
@reg('sop-template', 'doc')
def _(n):
    job = n['tasks'][0]
    return [('p', f"A filled-in example SOP for the job '{job}' plus a blank copy. Writing the steps down lets anyone cover for you and keeps quality the same."), ('h', 'Example'), ('fields', ['Procedure name', 'Owner', 'Last reviewed']),
            ('table', ['Step', 'What to do', 'Who', 'Check / tool'], [[str(i + 1), t, '', ''] for i, t in enumerate(n['tasks'][:5])], [0.08, 0.5, 0.15, 0.27]), ('h', 'Common mistakes to avoid'), ('bullets', n['tips']),
            ('break',), ('h', 'Blank SOP'), ('fields', ['Procedure name', 'Purpose', 'Owner', 'When to use', 'Tools or items needed']), ('table', ['Step', 'What to do', 'Who', 'Check / tool'], [[str(i), '', '', ''] for i in range(1, 9)], [0.08, 0.5, 0.15, 0.27]),
            ('h', 'What does "done well" look like?'), ('lines', 2)], False, [f"Worked example for '{job}'", 'Blank SOP page with step table', 'Mistakes-to-avoid list from your tips']
@reg('client-intake-form', 'doc')
def _(n):
    c = n['client'].title()
    return [('p', f"A first-meeting form for a new {n['client']}. Only collect what you need, and keep it private."), ('fields', [f'{c} name', 'Phone / WhatsApp', 'How did you hear about us?', 'Preferred contact time']), ('h', 'What do you need?'), ('check', n['items']),
            ('fields', ['Date needed by', 'Budget range (Rs)']), ('h', 'Anything we should know?'), ('lines', 3), ('h', 'Agreement to contact'), ('check', ['I agree to be contacted by phone / WhatsApp about this request']), ('fields', ['Signature', 'Date']),
            ('note', 'Do not collect sensitive details you do not need. This is not legal advice. ' + n['tips'][0])], False, [f'Intake fields written for a {n["client"]}', 'Needs tick list from your own items', 'Consent-to-contact line']
@reg('feedback-form', 'doc')
def _(n):
    return [('p', 'Ask five quick questions after each job. It takes a minute and shows you what to fix.'), ('fields', ['Name (optional)', 'Date']), ('table', ['Question', '1', '2', '3', '4', '5'], [['How was the quality of ' + n['items'][0].lower() + '?', '☐', '☐', '☐', '☐', '☐'], ['How was the speed / timing?'] + ['☐'] * 5, ['How was communication?'] + ['☐'] * 5, ['Value for the price?'] + ['☐'] * 5, ['Would you recommend us?'] + ['☐'] * 5], [0.5, 0.1, 0.1, 0.1, 0.1, 0.1]),
            ('p', '(1 = poor, 5 = excellent)'), ('h', 'What did we do well?'), ('lines', 2), ('h', 'What could we improve?'), ('lines', 2), ('h', 'Tally (for the owner)'), ('table', ['Question', 'Avg score', 'Notes'], [['Quality', '', ''], ['Timing', '', ''], ['Communication', '', ''], ['Value', '', ''], ['Recommend', '', '']]), ('note', 'Ask permission before quoting anyone. ' + n['tips'][1])], False, ['1-5 scoring grid', 'Open-comment lines', 'Owner tally table']
@reg('complaint-log', 'xlsx')
def _(n):
    iss = {'food': ['Late delivery', 'Cold food', 'Wrong item', 'Portion size'], 'retail': ['Wrong size', 'Damaged item', 'Late delivery', 'Refund request'], 'health': ['Long wait', 'Billing query', 'Staff behaviour', 'Cleanliness']}.get(n['group'], ['Delay', 'Quality problem', 'Billing query', 'Communication'])
    rows = [[dt(i * 3), nm(n, i), cyc(iss, i), cyc(n['items'], i), cyc(['Replaced', 'Apologised and fixed', 'Refund Rs 500', 'Explained'], i), dt(i * 3 - (i % 4)) if i % 5 else None, None] for i in range(9)]
    return dict(sheet='Complaints', howto=['1. Log every complaint, even small ones.', '2. Write what you did and the date it was closed.', '3. Days open and counts by issue type are calculated.'],
        cols=[('Date', 'date'), (n['client'].title(), 'text'), ('Issue type', 'list', iss), ('About', 'list', n['items']), ('Action taken', 'text'), ('Closed on', 'date'), ('Days open', 'f', '=IF({Date}="","",IF({Closed on}="",TODAY()-{Date},{Closed on}-{Date}))', 'int')],
        rows=rows, blanks=60, widths={'Action taken': 30}, extra_sheets=[('By issue', [(i, '=COUNTIF({Issue type},"%s")' % i) for i in iss] + [('Still open', '=COUNTBLANK({Closed on})-COUNTBLANK({Date})')])])
@reg('service-menu', 'doc')
def _(n):
    rows = [[x, 'Rs ____', 'Short description / what is included', ''] for x in n['items']]
    return [('p', 'A clean price list to print and display or send on WhatsApp. Fill in your own prices; the layout and the wording prompts do the rest.'), ('table', ['Item / service', 'Price', 'What is included', 'Time / note'], rows, [0.25, 0.12, 0.43, 0.2]),
            ('h', 'Add-ons and extras'), ('table', ['Add-on', 'Price'], [['', '']] * 3, [0.7, 0.3]), ('h', 'How to order'), ('fields', ['Phone / WhatsApp', 'Address', 'Open hours']), ('note', 'Prices are yours to set. Mention any advance, delivery or cancellation rules clearly. ' + n['tips'][0])], False, [f'{len(rows)} lines from your own items', 'Add-ons and how-to-order section', 'Price and note columns']
# ============ CHEAT SHEETS ============
@reg('process-cheatsheet', 'doc')
def _(n):
    return [('p', f"One page to keep near you: the core steps of {n['aud'].lower()}' daily work and the questions to ask each time."), ('h', 'Core steps'), ('check', [f"{i+1}. {t}" for i, t in enumerate(n['tasks'])]), ('h', 'Things to have ready'), ('bullets', n['items'][:6]),
            ('h', 'Money points'), ('bullets', [f'Track: {c}' for c in n['costs'][:4]]), ('h', 'Reminders'), ('bullets', n['tips'])], False, ['One-page core process', 'Things-to-have-ready list', 'Money points and reminders']
@reg('message-templates', 'doc')
def _(n):
    c = n['client']; i0 = n['items'][0]
    ms = [('Greeting / first reply', f"Assalam o Alaikum {{name}}, thank you for contacting us about {i0}. May I ask [date needed] and [number/size]? I will share the details shortly."), ('Confirmation', f"Your booking/order for {i0} on {{date}} is confirmed. Amount: Rs {{amount}}. Advance received: Rs {{advance}}."),
          ('Payment reminder', f"Reminder: balance of Rs {{amount}} is due on {{date}}. Please send a screenshot after payment. Thank you."), ('Delay notice', f"We are sorry: {i0} will be delayed to {{new date}} because {{reason}}. We will confirm again the day before."),
          ('Thank-you and review request', f"Thank you for choosing us, {{name}}. If you were happy with the service, please tell us in one line. Your feedback helps us improve."), ('Follow-up after silence', f"Hi {{name}}, just checking if you still need {i0}. We can hold your slot until {{date}}.")]
    bl = [('p', f'Copy, replace the {{curly}} parts, send on WhatsApp. Written for talking to a {c}.')]
    for t, m in ms: bl += [('h', t), ('p', m)]
    bl.append(('note', 'Be honest in every message; do not promise what you cannot deliver. ' + n['tips'][0]))
    return bl, False, ['Six WhatsApp-ready messages', f'Mentions {i0.lower()} and your {c}', 'Fill-in placeholders']
@reg('pricing-factors', 'doc')
def _(n):
    return [('p', 'People often under-price because they forget costs. Tick each line you have counted in your price.'), ('h', 'Direct costs'), ('check', [f'{c}: how much per job/unit?' for c in n['costs']]), ('h', 'Time'), ('check', ['Preparation time', 'Travel / delivery time', 'Revisions or repeat visits', 'Admin and messaging time']),
            ('h', 'Overhead share'), ('check', ['Rent / workspace share', 'Phone, internet, electricity', 'Software, tools, equipment wear', 'Payment fees', 'Marketing']), ('h', 'Safety margin'), ('check', ['Unpaid or late-payment risk', 'Returns / wastage', 'A profit margin you choose']),
            ('h', 'Quick check'), ('fields', ['Total cost per job (Rs)', 'Margin % I want', 'Price = cost / (1 - margin)']), ('note', 'Use your own numbers. ' + n['tips'][0])], False, ['Costs checklist using your cost categories', 'Overhead and risk lines', 'Simple price check formula']
@reg('daily-rate-card', 'doc')
def _(n):
    return [('p', 'A shareable rate card. Put your own prices and conditions; the structure keeps it professional.'), ('table', ['Service', 'Rate (Rs)', 'Unit', 'Includes'], [[x, '', 'per job / hour / day', ''] for x in n['items'][:6]], [0.3, 0.15, 0.2, 0.35]),
            ('h', 'Terms'), ('check', ['Advance required before work starts', 'Travel / delivery charged separately', 'Revisions or changes: ____ included', 'Payment methods: ______________', 'Rates valid until: ___']), ('fields', ['Business name', 'Contact']), ('note', n['tips'][0])], False, ['Rate table from your own work items', 'Terms checklist', 'Contact block']
# ============ PLANNERS ============
@reg('weekly-planner', 'doc')
def _(n):
    days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    return [('fields', ['Week of']), ('h', f'This week\'s top 3 for {n["aud"].lower()}'), ('check', [n['tasks'][0], n['tasks'][1], '']), ('table', ['Day', 'Plan', 'Must-do', 'Done'], [[d, '', n['tasks'][i % len(n['tasks'])] if i < 5 else '', ''] for i, d in enumerate(days)], [0.14, 0.46, 0.3, 0.1]),
            ('h', 'Money in / out this week'), ('fields', ['In (Rs)', 'Out (Rs)']), ('h', 'Next week: carry over'), ('lines', 2), ('note', ' | '.join(n['tips']))], False, ['Seven-day plan table with a niche must-do column', 'Top-3 priorities and money line', 'Carry-over notes']
@reg('goal-90day', 'doc')
def _(n):
    return [('p', 'Choose one goal. Break it into 12 weekly steps. Review every Sunday.'), ('fields', ['My 90-day goal', 'Why it matters', 'How I will measure it', 'Start date / end date']), ('h', 'Weekly milestones'),
            ('table', ['Week', 'Milestone', 'Done'], [[str(i), (n['tasks'][(i - 1) % len(n['tasks'])] if i <= 6 else ''), ''] for i in range(1, 13)], [0.1, 0.75, 0.15]), ('h', 'Obstacles and plan B'), ('lines', 3), ('h', 'Week 4 / 8 / 12 check-in'), ('check', ['What worked?', 'What did not?', 'What will I change?']), ('note', ' | '.join(n['tips']))], False, ['12-week milestone table', 'Obstacles and check-in prompts', f"First weeks seeded with tasks of {n['aud'].lower()}"]
@reg('appointment-day-planner', 'doc')
def _(n):
    slots = [f'{h_}:00' if h_ < 13 else f'{h_ - 12}:00' for h_ in range(9, 18)]
    return [('fields', ['Date']), ('table', ['Time', n['client'].title(), 'Service', 'Phone', 'Advance / fee', 'Came?'], [[s, '', cyc(n['items'], i) if i < 2 else '', '', '', ''] for i, s in enumerate(slots)], [0.1, 0.22, 0.25, 0.18, 0.15, 0.1]),
            ('h', 'Reminders to send tonight'), ('check', ['Confirm tomorrow\'s bookings by message', n['tasks'][0]]), ('h', 'No-show / cancellations'), ('lines', 2), ('note', n['tips'][0])], False, ['Hourly slots with client, service, phone and fee', 'Reminder and no-show areas']
@reg('season-peak-planner', 'xlsx')
def _(n):
    peaks = [('Ramadan', 'Mar', 'Plan stock, hours and menu'), ('Eid ul Fitr', 'Apr', 'Pre-orders and extra staff'), ('Summer', 'Jun', 'Heat-related demand'), ('Eid ul Adha', 'Jun', 'Pre-orders'), ('Monsoon', 'Aug', 'Delivery delays'), ('Wedding season', 'Nov', 'Book early'), ('Winter / exams', 'Dec', 'Slow or study season'), ('Muharram / holidays', 'Jul', 'Check opening hours'), ('Back to school', 'Aug', 'Stationery, uniforms, routines')]
    rows = [[p, m, cyc(n['items'], i), cyc(n['tasks'], i), 14 + i * 3, dt(-14 - i * 3 + 100), None] for i, (p, m, _) in enumerate(peaks)]
    return dict(no_value_chart=True, sheet='Peaks', howto=['1. The dates of Ramadan and Eid move each year; check the real dates and fix the "Peak starts" column.', '2. Fill the prep task and the lead time in days.', '3. Start-prep date and a flag are calculated.'],
        cols=[('Season / event', 'text'), ('Typical month', 'text'), ('What sells / is needed', 'text'), ('Prep task', 'text'), ('Lead time (days)', 'int'), ('Peak starts', 'date'), ('Start prep on', 'f', '=IF({Peak starts}="","",{Peak starts}-{Lead time (days)})', 'date'), ('Flag', 'f', '=IF({Peak starts}="","",IF({Start prep on}<=TODAY(),"Start now","Later"))')],
        rows=[r[:6] + [None, None] for r in rows], blanks=10, widths={'Season / event': 20, 'What sells / is needed': 26, 'Prep task': 30}, disclaimer='Sample dates only. Religious dates shift each year; confirm them before use.')
# ============ OPS ============
@reg('stock-sheet', 'xlsx')
def _(n):
    rows = [[cyc(n['items'], i), 'pcs', op, inn, h(n, i + 6) % (op + inn + 1), amt(n, i + 8, 5, 25, 5), amt(n, i + 12, 50, 900, 10), None, None, None] for i in range(len(n['items'])) for op, inn in [(amt(n, i, 10, 120, 5), amt(n, i + 3, 0, 60, 5))]]
    return dict(sheet='Stock', howto=['1. One row per product or supply.', '2. Enter opening stock, what came in and what went out.', '3. Closing stock, a reorder flag and stock value are calculated.', '4. Set the reorder level to what you need to keep on the shelf.'],
        cols=[('Item', 'text'), ('Unit', 'text'), ('Opening', 'int'), ('In', 'int'), ('Out', 'int'), ('Reorder level', 'int'), ('Cost per unit Rs', 'money'), ('Closing', 'f', '=IF({Item}="","",{Opening}+{In}-{Out})', 'int'), ('Reorder?', 'f', '=IF({Item}="","",IF({Closing}<={Reorder level},"REORDER","OK"))'), ('Stock value Rs', 'f', '=IF({Item}="","",{Closing}*{Cost per unit Rs})', 'money')],
        rows=rows, blanks=30, totals={'Stock value Rs': 'sum'}, extra_sheets=[('Alerts', [('Items to reorder', '=COUNTIF({Reorder?},"REORDER")'), ('Total stock value Rs', '=SUM({Stock value Rs})')])])
@reg('maintenance-schedule', 'xlsx')
def _(n):
    A = {'food': ['Oven / stove', 'Refrigerator', 'Deep freezer', 'Exhaust fan', 'Water filter', 'Generator', 'Weighing scale'], 'trades': ['Drill machine', 'Generator', 'Bike / van', 'Ladder', 'Testing meter', 'Air compressor', 'Toolbox'],
         'fitness': ['Treadmill', 'Cable machine', 'Free weights and benches', 'AC units', 'Water cooler', 'Generator', 'Sound system'], 'property': ['Water tank', 'Generator / UPS', 'Water motor', 'Geyser', 'Rooftop drainage', 'Security cameras', 'Fire extinguisher'],
         'transport': ['Engine oil', 'Tyres', 'Brake pads', 'Air filter', 'AC service', 'Battery', 'Car documents renewal'], 'services': ['Washing machine / dryer', 'Vacuum cleaner', 'Sterilizer', 'AC units', 'Water filter', 'Generator', 'Hair dryers / tools'],
         'retail': ['Shop AC / fans', 'Generator', 'Weighing scales', 'Display fridge', 'Billing machine', 'Shutters and locks', 'CCTV'], 'health': ['Sterilizer', 'AC units', 'Weighing / BP machines', 'Fridge for supplies', 'Generator', 'Water filter', 'Fire extinguisher']}
    al = A.get(n['group'], A['services'])
    rows = [[al[i % len(al)], cyc(['Clean', 'Inspect', 'Service', 'Replace part'], i), cyc([30, 60, 90, 180], i), dt(-20 - i * 12), None, None] for i in range(8)]
    return dict(no_value_chart=True, sheet='Maintenance', howto=['1. List each machine, vehicle or tool that needs regular care.', '2. Set the interval in days; enter the last date done.', '3. Next due and overdue flags are calculated.'],
        cols=[('Asset / equipment', 'text'), ('Task', 'text'), ('Interval (days)', 'int'), ('Last done', 'date'), ('Next due', 'f', '=IF({Last done}="","",{Last done}+{Interval (days)})', 'date'), ('Flag', 'f', '=IF({Last done}="","",IF({Next due}<TODAY(),"Overdue",IF({Next due}-TODAY()<=14,"Due soon","OK")))')],
        rows=rows, blanks=30, widths={'Asset / equipment': 30}, extra_sheets=[('Counts', [('Overdue', '=COUNTIF({Flag},"Overdue")'), ('Due soon', '=COUNTIF({Flag},"Due soon")')])])
@reg('tool-checkout', 'xlsx')
def _(n):
    T = {'trades': ['Drill machine', 'Ladder', 'Multimeter', 'Angle grinder', 'Soldering iron', 'Toolbox', 'Extension reel'], 'events': ['Stage lights', 'Extension cords', 'Folding tables', 'Chair covers', 'Flower stands', 'Ladder', 'Sound speaker'],
         'services': ['Vacuum cleaner', 'Steam cleaner', 'Floor polisher', 'Ladder', 'Cleaning kits', 'Hair dryer', 'Sterilizer'], 'property': ['Ladder', 'Drill machine', 'Water pump', 'Toolbox', 'Spare keys set', 'Extension reel', 'Paint sprayer']}
    tl = T.get(n['group'], T['trades'])
    rows = [[tl[i % len(tl)], nm(n, i), dt(i), dt(i + 2 + i % 3) if i % 3 else None, None, None] for i in range(8)]
    return dict(no_value_chart=True, sheet='Check-out', howto=['1. Write the tool or item, who took it and the date out.', '2. When it comes back, enter the returned date.', '3. Status and days out are calculated.'],
        cols=[('Tool / item', 'text'), ('Taken by', 'text'), ('Date out', 'date'), ('Date returned', 'date'), ('Days out', 'f', '=IF({Date out}="","",IF({Date returned}="",TODAY()-{Date out},{Date returned}-{Date out}))', 'int'), ('Status', 'f', '=IF({Date out}="","",IF({Date returned}="","OUT","Returned"))')],
        rows=rows, blanks=60, widths={'Tool / item': 28}, extra_sheets=[('Counts', [('Items out now', '=COUNTIF({Status},"OUT")')])])
# ============ SALES ============
@reg('lead-tracker', 'xlsx')
def _(n):
    src = ['WhatsApp', 'Instagram', 'Referral', 'Walk-in', 'Facebook', 'Phone']
    rows = [[nm(n, i), cyc(src, i), cyc(n['items'], i), amt(n, i, 2000, 60000, 500), cyc(['New', 'Contacted', 'Quoted', 'Won', 'Lost'], i), dt(i * 2 - 4), None] for i in range(9)]
    return dict(sheet='Leads', howto=['1. Add every enquiry the day it comes in.', '2. Move the stage as you talk to them.', '3. Follow-up flag turns red-text "CALL" when the date passes. Only count a lead as Won when money is agreed.'],
        cols=[(n['client'].title(), 'text'), ('Source', 'list', src), ('Interested in', 'list', n['items']), ('Value Rs', 'money'), ('Stage', 'list', ['New', 'Contacted', 'Quoted', 'Won', 'Lost']), ('Follow up on', 'date'), ('Flag', 'f', '=IF({Follow up on}="","",IF(OR({Stage}="Won",{Stage}="Lost"),"Closed",IF({Follow up on}<=TODAY(),"CALL","Wait")))')],
        rows=rows, blanks=60, totals={'Value Rs': 'sum'}, extra_sheets=[('Pipeline', [(s, '=COUNTIF({Stage},"%s")' % s) for s in ['New', 'Contacted', 'Quoted', 'Won', 'Lost']] + [('Won value Rs', '=SUMIF({Stage},"Won",{Value Rs})')])])
@reg('class-fee-tracker', 'xlsx')
def _(n):
    mons = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
    rows = [[nm(n, i), cyc(n['items'][:4], i), 3000 + 500 * (i % 4)] + ['Paid' if (m + i) % 4 else '' for m in range(6)] + [None, None] for i in range(8)]
    return dict(sheet='Fees', howto=['1. One row per ' + n['client'] + ' with the monthly fee.', '2. Type "Paid" in each month cell once the fee is received.', '3. Months paid and pending amount are calculated.'],
        cols=[(n['client'].title(), 'text'), ('Class / batch', 'text'), ('Monthly fee Rs', 'money')] + [(m, 'list', ['Paid', 'Waived']) for m in mons] + [('Months paid', 'f', '=IF({%s}="","",COUNTIF({Jan}:{Jun},"Paid"))' % n['client'].title(), 'int'), ('Pending Rs', 'f', '=IF({%s}="","",(6-COUNTIF({Jan}:{Jun},"Paid")-COUNTIF({Jan}:{Jun},"Waived"))*{Monthly fee Rs})' % n['client'].title(), 'money')],
        rows=rows, blanks=60, totals={'Monthly fee Rs': 'sum', 'Pending Rs': 'sum'})
@reg('membership-tracker', 'xlsx')
def _(n):
    rows = [[nm(n, i), cyc(['Monthly', 'Quarterly', 'Annual'], i), dt(-60 + i * 11), [30, 90, 365][i % 3], amt(n, i, 1500, 20000, 500), None, None] for i in range(9)]
    return dict(sheet='Members', howto=['1. One row per ' + n['client'] + '. Enter plan, start date and plan length in days.', '2. Expiry date and a renewal flag are calculated.', '3. Call or message those flagged "Renew soon".'],
        cols=[(n['client'].title(), 'text'), ('Plan', 'list', ['Monthly', 'Quarterly', 'Annual']), ('Start date', 'date'), ('Plan days', 'int'), ('Fee Rs', 'money'), ('Expires', 'f', '=IF({Start date}="","",{Start date}+{Plan days})', 'date'), ('Flag', 'f', '=IF({Start date}="","",IF({Expires}<TODAY(),"Expired",IF({Expires}-TODAY()<=7,"Renew soon","Active")))')],
        rows=rows, blanks=60, totals={'Fee Rs': 'sum'}, extra_sheets=[('Counts', [(s, '=COUNTIF({Flag},"%s")' % s) for s in ['Active', 'Renew soon', 'Expired']])])
@reg('attendance-register', 'xlsx')
def _(n):
    days = [str(d) for d in range(1, 16)]
    rows = [[nm(n, i)] + ['P' if (d + i) % 7 else 'A' for d in range(15)] + [None, None] for i in range(8)]
    return dict(sheet='Attendance', howto=['1. One row per ' + n['client'] + '. Type P (present), A (absent) or L (leave) in each day cell.', '2. Totals and percent are calculated.', '3. Copy the sheet for each month.'],
        cols=[(n['client'].title(), 'text')] + [(d, 'list', ['P', 'A', 'L']) for d in days] + [('Present', 'f', '=IF({%s}="","",COUNTIF({1}:{15},"P"))' % n['client'].title(), 'int'), ('Percent', 'f', '=IF({%s}="","",COUNTIF({1}:{15},"P")/15)' % n['client'].title(), 'pct')],
        rows=rows, blanks=50, widths={**{d: 5 for d in days}, n['client'].title(): 24})
# ============ TRACKERS ============
@reg('habit-30day', 'xlsx')
def _(n):
    habits = n['tasks'] + [n['items'][0] + ' practice', 'Review the day and plan tomorrow']
    days = [str(d) for d in range(1, 31)]
    rows = [[hb] + ['x' if (i * 3 + d) % 4 else '' for d in range(30)] + [None, None, None] for i, hb in enumerate(habits)]
    return dict(sheet='Habits', howto=['1. Write your habits in column A (they start as examples from your work).', '2. Put an x in the day cell when done.', '3. Days done, percent and the current month result are calculated.'],
        cols=[('Habit', 'text')] + [(d, 'text') for d in days] + [('Done', 'f', '=IF({Habit}="","",COUNTIF({1}:{30},"x"))', 'int'), ('Percent', 'f', '=IF({Habit}="","",COUNTIF({1}:{30},"x")/30)', 'pct'), ('Goal met?', 'f', '=IF({Habit}="","",IF(COUNTIF({1}:{30},"x")/30>=0.8,"Yes","Keep going"))')],
        rows=rows, blanks=6, widths={**{d: 3.5 for d in days}, 'Habit': 34}, totals={'Done': 'sum'})
@reg('habit-web', 'html')
def _(n):
    body = '<div class="card"><div id="list"></div><div style="display:flex;gap:8px;margin-top:10px"><input type="text" id="nh" placeholder="New habit" style="flex:1"><button id="add">Add</button></div></div><p class="note">Tap today\'s box to log it. Streak counts consecutive days ending today or yesterday.</p>'
    js = '''var H=load('h',%s.map(function(x){return{n:x,d:{}}}));
function key(o){var d=new Date();d.setDate(d.getDate()-o);return d.toISOString().slice(0,10)}
function streak(h){var s=0,o=h.d[key(0)]?0:1;while(h.d[key(o)]){s++;o++}return s}
function draw(){var el=document.getElementById('list');el.innerHTML='';H.forEach(function(h,i){var row=document.createElement('div');row.className='row';row.style.cssText='display:flex;align-items:center;gap:10px;padding:8px 0;border-bottom:1px solid #9992';
var cb=document.createElement('input');cb.type='checkbox';cb.style.cssText='width:22px;height:22px';cb.checked=!!h.d[key(0)];cb.onchange=function(){if(cb.checked)h.d[key(0)]=1;else delete h.d[key(0)];save('h',H);draw()};
var t=document.createElement('span');t.style.flex='1';t.textContent=h.n;var s=document.createElement('b');s.textContent=streak(h)+' day streak';var dots=document.createElement('span');
for(var k=6;k>=0;k--){var d=document.createElement('i');d.style.cssText='display:inline-block;width:10px;height:10px;border-radius:50%%;margin:0 1px;background:'+(h.d[key(k)]?'var(--a)':'#9994');dots.appendChild(d)}
row.appendChild(cb);row.appendChild(t);row.appendChild(dots);row.appendChild(s);el.appendChild(row)})}
document.getElementById('add').onclick=function(){var v=document.getElementById('nh').value.trim();if(v){H.push({n:v,d:{}});save('h',H);document.getElementById('nh').value='';draw()}};draw();''' % json.dumps(n['tasks'])
    return body, js, ['Streak counter and 7-day dots per habit', f"Starter habits from the work of {n['aud'].lower()}", 'Add your own habits; saved in the browser']
@reg('goal-progress', 'xlsx')
def _(n):
    goals = [(f"Monthly income or savings target ({n['aud'].lower()})", 'Rs', 100000, 60000), (f"New {n['client']}s / contacts this month", 'count', 20, 12)] + [(f"Complete: {t}", 'times', 20, 8 + i) for i, t in enumerate(n['tasks'][:6])]
    rows = [[g, u, tg, nw, dt(30 + i * 10), None, None] for i, (g, u, tg, nw) in enumerate(goals)]
    return dict(sheet='Goals', howto=['1. One row per goal; the starting goals are examples from your work, so replace them.', '2. Enter the target and where you are now.', '3. Percent and a simple on-track flag are calculated (against the deadline).'],
        cols=[('Goal', 'text'), ('Unit', 'text'), ('Target', 'num'), ('Now', 'num'), ('Deadline', 'date'), ('Progress %', 'f', '=IF({Goal}="","",IF({Target}=0,0,MIN(1,{Now}/{Target})))', 'pct'), ('Status', 'f', '=IF({Goal}="","",IF({Progress %}>=1,"Reached",IF({Deadline}<TODAY(),"Past deadline","In progress")))')],
        rows=rows, blanks=15, widths={'Goal': 36}, totals={'Progress %': 'avg'})
# ============ BUDGET ============
@reg('monthly-budget', 'xlsx')
def _(n):
    cats = n['costs'] + ['Savings', 'Emergency buffer', 'Other']
    rows = [[c, amt(n, i, 2000, 60000, 500), amt(n, i + 11, 1000, 60000, 500), None, None] for i, c in enumerate(cats)]
    return dict(sheet='Budget', howto=['1. Set Income at the top of the Summary sheet (cell B1).', '2. Enter planned and actual per category.', '3. Difference and a check are calculated; Summary shows what is left.'],
        cols=[('Category', 'text'), ('Planned Rs', 'money'), ('Actual Rs', 'money'), ('Difference Rs', 'f', '=IF({Category}="","",{Planned Rs}-{Actual Rs})', 'money'), ('Check', 'f', '=IF({Category}="","",IF({Actual Rs}>{Planned Rs},"Over","OK"))')],
        rows=rows, blanks=10, totals={'Planned Rs': 'sum', 'Actual Rs': 'sum', 'Difference Rs': 'sum'},
        extra_sheets=[('Summary', [('Income this month Rs (type it here)', 150000), ('Total planned', '=SUM({Planned Rs})'), ('Total actual', '=SUM({Actual Rs})'), ('Left after actual', '=B1-B3'), ('Categories over budget', '=COUNTIF({Check},"Over")')])])
@reg('daily-cash-book', 'xlsx')
def _(n):
    rows = [[dt(i // 3), cyc(['Sales', 'Supplier payment', 'Sales', 'Expense', 'Sales', 'Udhaar received'], i), cyc(n['items'], i) if i % 2 == 0 else cyc(n['costs'], i), amt(n, i, 500, 12000, 50) if i % 3 != 1 else 0, amt(n, i, 300, 8000, 50) if i % 3 == 1 else 0, None] for i in range(12)]
    return dict(sheet='Cash book', howto=['1. Opening cash goes in the first row as a "Receipt" labelled Opening.', '2. Every receipt and payment gets its own row.', '3. Running balance is calculated; compare it with the cash in the drawer at closing.'],
        cols=[('Date', 'date'), ('Type', 'list', ['Sales', 'Udhaar received', 'Supplier payment', 'Expense', 'Opening']), ('Details', 'text'), ('Receipt Rs', 'money'), ('Payment Rs', 'money'), ('Balance Rs', 'f', '=IF({Date}="","",SUM({^Receipt Rs}:{Receipt Rs})-SUM({^Payment Rs}:{Payment Rs}))', 'money')],
        rows=rows, blanks=100, totals={'Receipt Rs': 'sum', 'Payment Rs': 'sum'}, widths={'Details': 30})
@reg('udhaar-ledger', 'xlsx')
def _(n):
    rows = [[nm(n, i), f'0300-77{6000 + i}', dt(-40 + i * 4), amt(n, i, 500, 12000, 100), amt(n, i + 5, 0, 6000, 100), None, None] for i in range(9)]
    return dict(sheet='Udhaar', howto=['1. One row per customer account: total credit given and total payments received.', '2. Balance and age of the oldest credit are calculated.', '3. Call anyone flagged "Chase"; keep it polite and written down.'],
        cols=[(n['client'].title(), 'text'), ('Phone', 'text'), ('Last credit date', 'date'), ('Credit given Rs', 'money'), ('Paid Rs', 'money'), ('Balance Rs', 'f', '=IF({%s}="","",{Credit given Rs}-{Paid Rs})' % n['client'].title(), 'money'), ('Flag', 'f', '=IF({%s}="","",IF({Balance Rs}<=0,"Clear",IF(TODAY()-{Last credit date}>30,"Chase","OK")))' % n['client'].title())],
        rows=rows, blanks=100, totals={'Credit given Rs': 'sum', 'Paid Rs': 'sum', 'Balance Rs': 'sum'}, extra_sheets=[('Counts', [('Accounts to chase', '=COUNTIF({Flag},"Chase")'), ('Total outstanding Rs', '=SUM({Balance Rs})')])])
