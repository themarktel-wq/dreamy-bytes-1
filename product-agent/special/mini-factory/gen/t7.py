from t6 import *
# ================= STUDY =================
@reg('study-group-planner', 'doc')
def _(n):
    return [('p', 'Agree who covers what, when you meet and how you will check each other. Keep sessions short and focused.'), ('fields', ['Group name', 'Meeting day and time', 'Place / online link']), ('table', ['Member', 'Phone', 'Topic they will teach'], [[nm(n, i), '', n['items'][i % len(n['items'])]] for i in range(6)], [0.3, 0.25, 0.45]), ('h', 'Ground rules'), ('check', ['Come prepared', 'Phones away during the session', 'Everyone explains one topic', 'End with five quiz questions']), ('h', 'Session log'), ('table', ['Date', 'Topic', 'Who taught', 'Questions to revise'], [['', '', '', '']] * 5, [0.15, 0.3, 0.2, 0.35]), ('note', ' | '.join(n['tips']))], False, ['Member and topic table seeded with your subjects', 'Ground rules and session log']
@reg('vocab-tracker', 'xlsx')
def _(n):
    voc = [('abundant', 'existing in large quantities'), ('benefit', 'an advantage or good result'), ('consequence', 'a result of an action'), ('diminish', 'to become smaller or less'), ('essential', 'absolutely necessary'), ('feasible', 'possible and practical'), ('implement', 'to put a plan into action'), ('significant', 'important or large enough to notice'), ('sustain', 'to keep something going'), ('tendency', 'a habit or likely behaviour')]
    rows = [[w, m, f'(write your own sentence using "{w}" for {n["items"][i % len(n["items"])].lower()})', dt(i), i % 4, None] for i, (w, m) in enumerate(voc)]
    return dict(sheet='Words', howto=['1. Add new words as you meet them; write the meaning in your own words.', '2. Write your own example sentence for your subject.', '3. Add 1 to "Times reviewed" each time you test yourself; the flag tells you which words need more practice.'],
        cols=[('Word', 'text'), ('Meaning', 'text'), ('My example sentence', 'text'), ('First seen', 'date'), ('Times reviewed', 'int'), ('Flag', 'f', '=IF({Word}="","",IF({Times reviewed}<3,"Review again","Known"))')], rows=rows, blanks=60, widths={'Meaning': 36, 'My example sentence': 44}, disclaimer='The ten starter words are common academic words; replace them with your own.')
@reg('gradebook', 'xlsx')
def _(n):
    rows = [[nm(n, i) + ' ' + cyc(['Khan', 'Ali', 'Raza', 'Malik'], i), 10 + i % 6, 12 + i % 8, 40 + (i * 7) % 40, 18 + i % 9, None, None] for i in range(12)]
    return dict(sheet='Marks', howto=['1. Enter each student\'s marks. Maximum marks and weights are on the Weights sheet (edit them to your own scheme).', '2. Weighted total and grade are calculated. The grade boundaries on the Weights sheet are EXAMPLES; change them to your school\'s scale.', '3. The Dashboard shows the spread of grades.'],
        cols=[('Student', 'text'), ('Quiz /20', 'num'), ('Assignment /20', 'num'), ('Mid-term /60', 'num'), ('Final /25', 'num'), ('Total %', 'f', "=IF({Student}=\"\",\"\",({Quiz /20}/20*Weights!$B$1+{Assignment /20}/20*Weights!$B$2+{Mid-term /60}/60*Weights!$B$3+{Final /25}/25*Weights!$B$4))", 'pct'), ('Grade', 'f', '=IF({Student}="","",IF({Total %}>=Weights!$B$6,"A",IF({Total %}>=Weights!$B$7,"B",IF({Total %}>=Weights!$B$8,"C",IF({Total %}>=Weights!$B$9,"D","F")))))')],
        rows=rows, blanks=40, extra_sheets=[('Weights', [('Quiz weight', 0.15), ('Assignment weight', 0.15), ('Mid-term weight', 0.3), ('Final weight', 0.4), ('(weights must add to 100%)', None), ('A from (example)', 0.8), ('B from (example)', 0.7), ('C from (example)', 0.6), ('D from (example)', 0.5)])])
@reg('class-timetable', 'doc')
def _(n):
    sub = n['items'][:6]; days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']
    return [('p', 'One class timetable per section. Check each row so one teacher or room is never in two places.'), ('fields', ['Class / section', 'Teacher in charge']), ('table', ['Period'] + days, [[f'{p} ({t})'] + [cyc(sub, p + j) for j in range(6)] for p, t in zip(range(1, 9), ['8:00', '8:40', '9:20', '10:00', 'Break', '10:50', '11:30', '12:10'])], [0.18] + [0.137] * 6), ('note', ' | '.join(n['tips']))], True, ['Eight-period grid with your own subjects', 'Class and teacher fields', 'Landscape A4']
@reg('parent-meeting-log', 'xlsx')
def _(n):
    topics = ['Attendance', 'Homework', 'Behaviour', 'Progress', 'Fees', 'Strengths']
    rows = [[dt(-20 + i * 2), nm(n, i) + ' (parent)', nm(n, i + 3), cyc(topics, i), cyc(['Send weekly note', 'Extra practice', 'Meet again', 'Counselling referral', 'Fee plan agreed'], i), dt(i * 2 + 3), cyc(['Open', 'Done'], i), None] for i in range(10)]
    return dict(sheet='Meetings', howto=['1. Log each meeting or call with a parent.', '2. Write the agreed action and the follow-up date.', '3. The flag shows overdue follow-ups. Keep entries respectful and private.'],
        cols=[('Date', 'date'), ('Parent', 'text'), (n['client'].title(), 'text'), ('Topic', 'list', topics), ('Agreed action', 'text'), ('Follow up on', 'date'), ('Status', 'list', ['Open', 'Done']), ('Flag', 'f', '=IF({Date}="","",IF({Status}="Done","Closed",IF({Follow up on}<TODAY(),"Overdue","OK")))')], rows=rows, blanks=50, widths={'Agreed action': 30})
# ================= HOME =================
@reg('baby-log', 'doc')
def _(n):
    return [('p', 'Write the times for feeds, sleep and nappies for one week. Bring it to doctor visits if it helps. This is a record, not medical advice.'), ('table', ['Time / what', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'], [[r] + [''] * 7 for r in ['Feeds (times)', 'Sleep (hours)', 'Nappies (wet/dirty)', 'Medicine (as prescribed)', 'Mood / notes']], [0.2] + [0.114] * 7), ('h', 'Questions for the doctor'), ('lines', 3), ('note', ' | '.join(n['tips']))], True, ['Seven-day feed/sleep/nappy grid', 'Questions-for-the-doctor lines']
@reg('declutter-plan', 'doc')
def _(n):
    areas = ['Kitchen drawer', 'Wardrobe shelf', 'Bathroom cabinet', 'Shoe rack', 'Bookshelf', 'Under the bed', 'Medicine box (check expiry)', 'Phone photos and apps', 'Fridge', 'Documents folder'] + ['Toy box', 'Store room', 'Balcony', 'Kitchen cupboard', 'Laundry area']
    return [('p', 'Spend 15 minutes a day on one small area. Keep, donate, sell or throw. Donate clean items to someone who needs them.'), ('table', ['Day', 'Area', 'Keep / donate / sell / bin', 'Done'], [[str(i + 1), areas[i % len(areas)], '', '☐'] for i in range(30)], [0.1, 0.4, 0.38, 0.12]), ('note', ' | '.join(n['tips']))], False, ['30-day plan with a small area each day', 'Keep/donate/sell/bin column']
@reg('renovation-budget', 'xlsx')
def _(n):
    rooms = ['Kitchen', 'Bathroom', 'Bedroom', 'Living room', 'Roof / waterproofing', 'Electrical', 'Plumbing', 'Paint', 'Flooring', 'Doors and windows']
    rows = [[r, cyc(['Material', 'Labour', 'Fixtures'], i), amt(n, i, 15000, 300000, 5000), amt(n, i + 5, 0, 150000, 5000), cyc(['Quoted', 'In progress', 'Done'], i), None] for i, r in enumerate(rooms)]
    return dict(sheet='Renovation', howto=['1. One row per room and type of cost; paste quotes in the Quote column.', '2. Enter what you have paid; balance is calculated.', '3. The Dashboard shows the status split and the biggest costs. Get two quotes for big jobs and agree the work in writing.'],
        cols=[('Room / area', 'text'), ('Type', 'list', ['Material', 'Labour', 'Fixtures']), ('Quote Rs', 'money'), ('Paid Rs', 'money'), ('Status', 'list', ['Quoted', 'In progress', 'Done']), ('Balance Rs', 'f', '=IF({Room / area}="","",{Quote Rs}-{Paid Rs})', 'money')], rows=rows, blanks=30, totals={'Quote Rs': 'sum', 'Paid Rs': 'sum', 'Balance Rs': 'sum'})
@reg('vaccination-schedule', 'xlsx')
def _(n):
    docs = ['CNIC (self)', 'CNIC (spouse)', 'Passport', 'Driving licence', 'Child B-form', 'Vaccination card', 'Vehicle registration', 'Insurance policy', 'Rent agreement', 'Utility connection papers']
    rows = [[d, nm(n, i), f'XX-{1000 + i * 37}', dt(40 + i * 45), 'Home folder' if i % 2 else 'Locker', None] for i, d in enumerate(docs)]
    return dict(sheet='Documents', howto=['1. List each important document, who it belongs to and where the original is kept.', '2. Type the expiry date; the flag warns you 90 days ahead.', '3. Do not type full ID numbers here if others can see the file.'],
        cols=[('Document', 'text'), ('Belongs to', 'text'), ('Reference (last digits only)', 'text'), ('Expires on', 'date'), ('Kept at', 'text'), ('Flag', 'f', '=IF({Expires on}="","",IF({Expires on}<TODAY(),"Expired",IF({Expires on}-TODAY()<=90,"Renew soon","OK")))')], rows=rows, blanks=30, widths={'Document': 28, 'Reference (last digits only)': 24})
# ================= PK BUSINESS (xlsx) =================
ING = {'home-baker': [('Flour', 'kg', 150), ('Sugar', 'kg', 170), ('Butter', 'kg', 1800), ('Eggs', 'dozen', 380), ('Cocoa powder', 'kg', 2200), ('Cream', 'litre', 900), ('Vanilla essence', 'bottle', 450), ('Packaging box', 'piece', 60)], 'takeaway-karahi-biryani': [('Chicken', 'kg', 650), ('Rice (basmati)', 'kg', 380), ('Oil / ghee', 'litre', 520), ('Tomato', 'kg', 120), ('Onion', 'kg', 90), ('Spices', 'kg', 1500), ('Yogurt', 'kg', 280), ('Gas / fuel per batch', 'batch', 350)], 'mithai-sweets-shop': [('Milk', 'litre', 220), ('Sugar', 'kg', 170), ('Ghee', 'kg', 2200), ('Khoya', 'kg', 1400), ('Dry fruits', 'kg', 2500), ('Cardamom', 'kg', 9000), ('Box and packing', 'box', 90), ('Gas per batch', 'batch', 300)], 'chai-juice-stall': [('Milk', 'litre', 220), ('Tea leaves', 'kg', 1500), ('Sugar', 'kg', 170), ('Fruit (average)', 'kg', 250), ('Ice', 'kg', 25), ('Cups and straws', 'piece', 8), ('Gas per day', 'day', 250), ('Water', 'day', 60)], 'bakery-owner': [('Flour', 'kg', 150), ('Yeast', 'kg', 900), ('Butter', 'kg', 1800), ('Sugar', 'kg', 170), ('Eggs', 'dozen', 380), ('Milk', 'litre', 220), ('Gas and electricity per batch', 'batch', 600), ('Packaging', 'piece', 15)], 'ice-cream-parlour': [('Milk', 'litre', 220), ('Cream', 'litre', 900), ('Sugar', 'kg', 170), ('Flavour base', 'kg', 1200), ('Cones', 'piece', 12), ('Toppings', 'kg', 800), ('Cups and spoons', 'piece', 10), ('Electricity per batch', 'batch', 300)], 'bbq-stall': [('Chicken / beef', 'kg', 750), ('Spice marinade', 'kg', 1300), ('Charcoal', 'kg', 80), ('Naan / roti', 'piece', 25), ('Chutney / raita', 'serving', 20), ('Onion and lemon', 'kg', 150), ('Packaging', 'piece', 20), ('Helper per batch', 'batch', 500)], 'home-chef-tiffin-service': [('Rice / roti', 'serving', 25), ('Chicken / meat', 'kg', 700), ('Vegetables', 'kg', 120), ('Daal', 'kg', 300), ('Oil and spices', 'serving', 20), ('Gas', 'serving', 12), ('Container and packing', 'tiffin', 40), ('Delivery', 'tiffin', 50)]}
@reg('ingredient-costing', 'xlsx')
def _(n):
    rows = [[i_, u, 1 + k % 3 if u in ('kg', 'litre') else 2 + k, p, None] for k, (i_, u, p) in enumerate(ING[n['id']])]
    return dict(sheet='Recipe cost', howto=['1. List every ingredient and cost for ONE batch: quantity used and price per unit (today\'s market price).', '2. Enter servings or pieces per batch on the Result sheet (B1) and your selling price per piece (B2).', '3. Result shows cost per piece and margin. Prices here are examples: use your own invoices.'],
        cols=[('Ingredient / cost', 'text'), ('Unit', 'text'), ('Quantity used', 'num'), ('Price per unit Rs', 'money'), ('Cost Rs', 'f', '=IF({Ingredient / cost}="","",{Quantity used}*{Price per unit Rs})', 'money')], rows=rows, blanks=12, totals={'Cost Rs': 'sum'},
        extra_sheets=[('Result', [('Pieces / servings per batch (type here)', 24), ('Selling price per piece Rs (type here)', 250), ('Batch cost Rs', "=SUM('Recipe cost'!E2:E100)"), ('Cost per piece Rs', '=IFERROR(B3/B1,0)'), ('Profit per piece Rs', '=B2-B4'), ('Margin %', '=IFERROR(B5/B2,0)')])], no_value_chart=False)
@reg('wastage-log', 'xlsx')
def _(n):
    rows = [[dt(i), cyc(n['items'], i), cyc(['Expired', 'Spoiled', 'Burnt / overcooked', 'Dropped / damaged', 'Unsold'], i), 1 + i % 4, amt(n, i, 50, 600, 10), None] for i in range(10)]
    return dict(sheet='Wastage', howto=['1. Log every item thrown away or written off, with the reason.', '2. The Dashboard totals the cost and shows which reason costs you most.', '3. Aim to reduce the top reason first.'],
        cols=[('Date', 'date'), ('Item', 'list', n['items']), ('Reason', 'list', ['Expired', 'Spoiled', 'Burnt / overcooked', 'Dropped / damaged', 'Unsold']), ('Quantity', 'int'), ('Cost per unit Rs', 'money'), ('Loss Rs', 'f', '=IF({Date}="","",{Quantity}*{Cost per unit Rs})', 'money')], rows=rows, blanks=60, totals={'Loss Rs': 'sum'})
@reg('menu-engineering', 'xlsx')
def _(n):
    rows = [[it, amt(n, i, 150, 900, 10), amt(n, i + 4, 50, 400, 10), 20 + (h(n, i) % 90), None, None, None] for i, it in enumerate(n['items'])]
    return dict(sheet='Items', howto=['1. One row per menu item: selling price, cost to make, and how many you sold this month.', '2. Profit per item, total profit and rank are calculated: keep and promote the top ranks; fix or drop the bottom ones.', '3. All prices are examples.'],
        cols=[('Item', 'text'), ('Price Rs', 'money'), ('Cost Rs', 'money'), ('Sold this month', 'int'), ('Profit per item Rs', 'f', '=IF({Item}="","",{Price Rs}-{Cost Rs})', 'money'), ('Total profit Rs', 'f', '=IF({Item}="","",{Profit per item Rs}*{Sold this month})', 'money'), ('Rank by total profit', 'f', '=IF({Item}="","",RANK({Total profit Rs},{^Total profit Rs}:{Total profit Rs}))', 'int')], rows=rows, blanks=20, totals={'Total profit Rs': 'sum'})
@reg('purchase-order', 'xlsx')
def _(n):
    rows = [[i + 1, cyc(n['costs'] + n['items'], i), 'pcs', 5 + (i * 7) % 40, amt(n, i, 100, 4000, 10), None] for i in range(8)]
    return dict(sheet='Order', howto=['1. Type the supplier name and date on the Start here sheet notes or in a header when you print.', '2. List items, quantity and agreed rate. Amount and totals are calculated.', '3. Enter the delivery charge and any discount below the table; get approval before sending.'],
        cols=[('No', 'int'), ('Item', 'text'), ('Unit', 'text'), ('Qty', 'int'), ('Rate Rs', 'money'), ('Amount Rs', 'f', '=IF({Item}="","",{Qty}*{Rate Rs})', 'money')], rows=rows, blanks=14, widths={'Item': 36}, totals={'Amount Rs': 'sum'}, after=[('Subtotal Rs', '=SUM({Amount Rs})'), ('Delivery Rs', 0), ('Discount Rs', 0), ('Order total Rs', '=@0+@1-@2')])
PARTS = {'auto-workshop': ['Engine oil 4L', 'Oil filter', 'Air filter', 'Brake pads (front)', 'Spark plugs set', 'Battery', 'Wiper blades', 'Coolant'], 'mobile-repair-shop': ['Screen (model A)', 'Battery (model A)', 'Charging port', 'Back cover', 'Tempered glass', 'SIM tray', 'Earpiece speaker', 'Buzzer'], 'ac-technician': ['R410A gas (kg)', 'Capacitor', 'Fan motor', 'Copper pipe (ft)', 'Remote', 'Drain pipe', 'PCB board', 'Insulation tape'], 'electrician': ['Wire 3/29 (coil)', 'Switch', 'Socket', 'Breaker 16A', 'Bulb holder', 'LED bulb', 'Fan capacitor', 'Insulation tape'], 'solar-installer': ['Panel (watt)', 'Inverter', 'Battery', 'DC cable (m)', 'Mounting rail', 'Earthing kit', 'Breaker (DC)', 'Connectors'], 'plumber': ['PPR pipe (ft)', 'Elbow and tee', 'Tap', 'Mixer', 'Flush tank kit', 'Teflon tape', 'Water motor', 'Float valve']}
@reg('parts-inventory', 'xlsx')
def _(n):
    rows = [[p, f'BIN-{i + 1}', 5 + (h(n, i) % 25), 3, amt(n, i, 150, 6000, 50), cyc(['Supplier A', 'Supplier B'], i), None, None] for i, p in enumerate(PARTS[n['id']])]
    return dict(sheet='Parts', howto=['1. List each part with its shelf or bin and the minimum you want in stock.', '2. Update quantity after each job; the Order flag shows what to buy.', '3. Stock value helps with cash planning. Prices are examples.'],
        cols=[('Part', 'text'), ('Bin / shelf', 'text'), ('In stock', 'int'), ('Minimum', 'int'), ('Cost each Rs', 'money'), ('Supplier', 'list', ['Supplier A', 'Supplier B', 'Supplier C']), ('Order?', 'f', '=IF({Part}="","",IF({In stock}<={Minimum},"REORDER","OK"))'), ('Value Rs', 'f', '=IF({Part}="","",{In stock}*{Cost each Rs})', 'money')], rows=rows, blanks=40, totals={'Value Rs': 'sum'})
@reg('delivery-route-log', 'xlsx')
def _(n):
    rows = [[dt(0), f'{9 + i // 2}:{(i % 2) * 30:02d}', f'Stop {i + 1}: {cyc(["Gulberg", "DHA", "Johar Town", "Model Town", "Saddar", "Clifton"], i)}', amt(n, i, 0, 4000, 50), cyc(['Delivered', 'Delivered', 'Failed', 'Delivered'], i), None] for i in range(10)]
    return dict(sheet='Route', howto=['1. One row per stop: time, address area, cash collected and result.', '2. The Dashboard shows delivered vs failed and total cash.', '3. Hand over the cash total with the sheet at the end of the shift.'],
        cols=[('Date', 'date'), ('Time', 'text'), ('Stop / area', 'text'), ('Cash collected Rs', 'money'), ('Result', 'list', ['Delivered', 'Failed', 'Rescheduled']), ('Delivered?', 'f', '=IF({Stop / area}="","",IF({Result}="Delivered",1,0))', 'int')], rows=rows, blanks=40, totals={'Cash collected Rs': 'sum', 'Delivered?': 'sum'}, widths={'Stop / area': 34})
@reg('fleet-fuel-sheet', 'xlsx')
def _(n):
    rows = [[dt(i), 8 + i % 5, amt(n, i, 3000, 12000, 100), amt(n, i + 6, 800, 3500, 50), amt(n, i + 3, 0, 800, 50), None, None] for i in range(10)]
    return dict(sheet='Days', howto=['1. One row per working day: hours, gross earnings, fuel, other costs (tolls, parking, food).', '2. Net per day and net per hour are calculated; compare days to find your best hours.', '3. Record the same day, not at month end.'],
        cols=[('Date', 'date'), ('Hours worked', 'num'), ('Gross earnings Rs', 'money'), ('Fuel Rs', 'money'), ('Other costs Rs', 'money'), ('Net Rs', 'f', '=IF({Date}="","",{Gross earnings Rs}-{Fuel Rs}-{Other costs Rs})', 'money'), ('Net per hour Rs', 'f', '=IF({Date}="","",IF({Hours worked}=0,0,{Net Rs}/{Hours worked}))', 'money')], rows=rows, blanks=40, totals={'Gross earnings Rs': 'sum', 'Net Rs': 'sum'})
@reg('pricing-calculator', 'xlsx')
def _(n):
    rows = [[it, amt(n, i, 80, 3000, 10), amt(n, i + 2, 20, 400, 10), 0.3, None, None] for i, it in enumerate(n['items'])]
    return dict(sheet='Prices', howto=['1. For each item, enter its direct cost and your share of overhead (rent, power, wages) per unit.', '2. Choose the margin % you want; the sheet shows the price to charge and the profit per unit.', '3. Compare with market prices before deciding. All numbers are examples.'],
        cols=[('Item', 'text'), ('Direct cost Rs', 'money'), ('Overhead per unit Rs', 'money'), ('Margin % wanted', 'pct'), ('Price to charge Rs', 'f', '=IF({Item}="","",ROUND(({Direct cost Rs}+{Overhead per unit Rs})/(1-{Margin % wanted}),0))', 'money'), ('Profit per unit Rs', 'f', '=IF({Item}="","",{Price to charge Rs}-{Direct cost Rs}-{Overhead per unit Rs})', 'money')], rows=rows, blanks=20)
@reg('break-even-calculator', 'xlsx')
def _(n):
    fx = [(c, amt(n, i, 3000, 80000, 500)) for i, c in enumerate(n['costs'][:6])]
    rows = [[c, 'Monthly fixed cost', a] for c, a in fx] + [['Other fixed costs', 'Monthly fixed cost', 5000], ['Owner salary you want', 'Monthly fixed cost', 40000]]
    return dict(sheet='Fixed costs', howto=['1. List the costs you pay every month whether you sell or not.', '2. On the Break-even sheet type the average selling price and variable cost per unit.', '3. It shows how many units or orders you must sell each month to cover costs. Numbers are examples.'],
        cols=[('Cost', 'text'), ('Type', 'text'), ('Rs per month', 'money')], rows=rows, blanks=10, totals={'Rs per month': 'sum'}, extra_sheets=[('Break-even', [('Average selling price per unit Rs (type here)', 600), ('Variable cost per unit Rs (type here)', 350), ('Total fixed costs per month Rs', "=SUM('Fixed costs'!C2:C60)"), ('Profit per unit Rs', '=B1-B2'), ('Units to break even per month', '=IFERROR(ROUNDUP(B3/B4,0),0)'), ('Units per day (30 days)', '=IFERROR(ROUNDUP(B5/30,0),0)')])])
@reg('hourly-rate-calc', 'xlsx')
def _(n):
    rows = [['Rent / workspace', amt(n, 1, 0, 25000, 500)], ['Internet and power', amt(n, 2, 3000, 12000, 500)], ['Software and tools', amt(n, 3, 1000, 15000, 500)], ['Platform fees (estimate)', amt(n, 4, 2000, 20000, 500)], ['Tax set-aside (your estimate)', amt(n, 5, 5000, 40000, 500)], ['Learning and equipment', amt(n, 6, 2000, 15000, 500)], ['Personal income you want', 80000], ['Savings buffer', 15000]]
    return dict(sheet='Costs', howto=['1. List your monthly costs and the income you want (examples are placeholders).', '2. On the Rate sheet set billable hours per month (be realistic: not every hour can be billed).', '3. The hourly rate shown covers your costs + target income; compare it with what clients pay and adjust. Not tax advice.'],
        cols=[('Item', 'text'), ('Rs per month', 'money')], rows=rows, blanks=8, totals={'Rs per month': 'sum'}, extra_sheets=[('Rate', [('Billable hours per month (type here)', 80), ('Total needed per month Rs', "=SUM('Costs'!B2:B40)"), ('Minimum hourly rate Rs', '=IFERROR(ROUNDUP(B2/B1,0),0)'), ('Rate with 20% buffer Rs', '=ROUNDUP(B3*1.2,0)')])])
@reg('time-log-hours', 'xlsx')
def _(n):
    rows = [[dt(i), cyc(['Client A', 'Client B', 'Client C'], i), cyc(n['tasks'], i), 9 + i % 3, 13 + i % 4, 1000 + (i % 3) * 500, None, None] for i in range(10)]
    return dict(sheet='Time log', howto=['1. Log each work session: client, task, start and end hour (24h, like 13 for 1 pm), and your hourly rate.', '2. Hours and amount are calculated; the Dashboard shows work per client.', '3. Use it to invoice by the hour and to see where your time really goes.'],
        cols=[('Date', 'date'), ('Client', 'list', ['Client A', 'Client B', 'Client C', 'Client D']), ('Task', 'text'), ('Start hour', 'num'), ('End hour', 'num'), ('Rate Rs per hour', 'money'), ('Hours', 'f', '=IF({Date}="","",{End hour}-{Start hour})', 'num'), ('Amount Rs', 'f', '=IF({Date}="","",{Hours}*{Rate Rs per hour})', 'money')], rows=rows, blanks=60, totals={'Hours': 'sum', 'Amount Rs': 'sum'}, widths={'Task': 34})
@reg('income-expense-ledger', 'xlsx')
def _(n):
    cats = n['costs'] + ['Sales / income']
    rows = [[dt(i), cyc(['Income', 'Expense', 'Expense', 'Income', 'Expense'], i), cats[-1] if i % 5 in (0, 3) else cats[i % (len(cats) - 1)], amt(n, i, 500, 30000, 100), cyc(['Cash', 'Bank', 'JazzCash/Easypaisa'], i)] for i in range(12)]
    return dict(sheet='Ledger', howto=['1. One row per money movement: date, Income or Expense, category and amount.', '2. The Dashboard shows total income, expense and profit, and which category costs most.', '3. Keep bills and receipts; this ledger supports but does not replace proper bookkeeping.'],
        cols=[('Date', 'date'), ('Type', 'list', ['Income', 'Expense']), ('Category', 'list', cats), ('Amount Rs', 'money'), ('Paid via', 'list', ['Cash', 'Bank', 'JazzCash/Easypaisa'])], rows=rows, blanks=100, totals={'Amount Rs': 'sum'},
        extra_sheets=[('Profit', [('Total income Rs', '=SUMIF({Type},"Income",{Amount Rs})'), ('Total expenses Rs', '=SUMIF({Type},"Expense",{Amount Rs})'), ('Profit Rs', '=B1-B2')])])
@reg('loyalty-card', 'doc')
def _(n):
    card = [[f'{n["aud"][:-1] if n["aud"].endswith("s") else n["aud"]} loyalty card', ' '.join(['○'] * 5), ' '.join(['○'] * 5), 'Reward: ____________']]
    return [('p', 'Print on thick paper, cut along the lines, stamp or sign each visit. Decide the reward yourself and keep it affordable.')] + [('table', ['Name: ______________', 'Visits', '', 'Reward'], [[' ', ' '.join(['○'] * 5), ' '.join(['○'] * 5), '__________']] * 1, [0.3, 0.25, 0.25, 0.2]) for _ in range(8)] + [('note', n['tips'][0])], False, ['Eight cut-out loyalty cards per page', 'Ten stamp circles, name and reward line']
@reg('referral-tracker', 'xlsx')
def _(n):
    rows = [[dt(i * 3), nm(n, i), nm(n, i + 4) + ' (new)', cyc(['New', 'Bought', 'Reward given'], i), amt(n, i, 0, 3000, 100), cyc(['Yes', 'No'], i)] for i in range(10)]
    return dict(sheet='Referrals', howto=['1. Record who recommended whom.', '2. When the new customer buys, set the status to Bought and decide the thank-you reward.', '3. The Dashboard shows how many referrals you got and the reward cost.'],
        cols=[('Date', 'date'), ('Referred by', 'text'), ('New ' + n['client'], 'text'), ('Status', 'list', ['New', 'Bought', 'Reward given']), ('Reward Rs', 'money'), ('Thanked?', 'list', ['Yes', 'No'])], rows=rows, blanks=50, totals={'Reward Rs': 'sum'})
@reg('vendor-list', 'xlsx')
def _(n):
    rows = [[f'Supplier {chr(65 + i)}', cyc(n['costs'], i), nm(n, i), f'0300-8{i}1{i}9{i}0', amt(n, i, 50, 3000, 10), 1 + i % 3, 5 - i % 3, None] for i in range(9)]
    return dict(sheet='Suppliers', howto=['1. One row per supplier with what they sell and their usual price.', '2. Rate reliability 1-5 after each delivery; the flag shows suppliers to review.', '3. Keep two suppliers for important items.'],
        cols=[('Supplier', 'text'), ('Supplies', 'list', n['costs']), ('Contact', 'text'), ('Phone', 'text'), ('Usual price Rs', 'money'), ('Lead time (days)', 'int'), ('Reliability 1-5', 'int'), ('Flag', 'f', '=IF({Supplier}="","",IF({Reliability 1-5}<=2,"Review","OK"))')], rows=rows, blanks=30)
@reg('petty-cash', 'xlsx')
def _(n):
    rows = [[dt(i), f'V{101 + i}', cyc(['Tea and snacks', 'Courier', 'Stationery', 'Repairs', 'Transport', 'Cleaning items'], i), amt(n, i, 100, 2500, 50), None] for i in range(10)]
    return dict(sheet='Petty cash', howto=['1. Set the float (money you start with) on the Balance sheet.', '2. One row per voucher: date, voucher no., purpose and amount.', '3. The Balance sheet shows what is left and when to top up.'],
        cols=[('Date', 'date'), ('Voucher', 'text'), ('Purpose', 'text'), ('Amount Rs', 'money'), ('Running spent Rs', 'f', '=IF({Date}="","",SUM({^Amount Rs}:{Amount Rs}))', 'money')], rows=rows, blanks=60, totals={'Amount Rs': 'sum'}, extra_sheets=[('Balance', [('Float Rs (type here)', 20000), ('Total spent Rs', "=SUM('Petty cash'!D2:D200)"), ('Cash left Rs', '=B1-B2'), ('Top up needed?', '=IF(B3<B1*0.2,"Top up now","OK")')])])
@reg('equipment-register', 'xlsx')
def _(n):
    A = {'trades': ['Drill machine', 'Generator', 'Ladder', 'Welding set', 'Multimeter', 'Toolbox set', 'Angle grinder', 'Bike / van'], 'food': ['Oven', 'Refrigerator', 'Deep freezer', 'Mixer', 'Gas stove', 'Weighing scale', 'Exhaust fan', 'Display counter']}.get(n['group'], ['Computer', 'Printer', 'Phone', 'AC', 'Generator / UPS', 'Camera', 'Desk and chairs', 'Water filter'])
    rows = [[a, f'EQ-{i + 1:03d}', dt(-400 + i * 40), amt(n, i, 5000, 150000, 500), cyc(['Good', 'Good', 'Needs service', 'Good'], i), dt(i * 20 + 20), None] for i, a in enumerate(A)]
    return dict(sheet='Assets', howto=['1. One row per tool or machine with its purchase date and cost.', '2. Set the next service date; the flag warns you.', '3. Total value helps with insurance and planning.'],
        cols=[('Equipment', 'text'), ('Asset no.', 'text'), ('Bought on', 'date'), ('Cost Rs', 'money'), ('Condition', 'list', ['Good', 'Needs service', 'Broken']), ('Next service', 'date'), ('Flag', 'f', '=IF({Equipment}="","",IF({Condition}="Broken","Overdue",IF({Next service}<TODAY(),"Overdue",IF({Next service}-TODAY()<=30,"Due soon","OK"))))')], rows=rows, blanks=30, totals={'Cost Rs': 'sum'})
@reg('expense-claim', 'xlsx')
def _(n):
    rows = [[dt(i), cyc(['Transport', 'Meals', 'Supplies', 'Phone / internet', 'Printing'], i), f'Receipt {i + 1}', amt(n, i, 150, 6000, 50), cyc(['Yes', 'No'], i)] for i in range(10)]
    return dict(sheet='Claim', howto=['1. One row per receipt with date, category and amount.', '2. Mark whether you attached the receipt.', '3. The Dashboard totals by category for easy approval.'],
        cols=[('Date', 'date'), ('Category', 'list', ['Transport', 'Meals', 'Supplies', 'Phone / internet', 'Printing', 'Other']), ('Description', 'text'), ('Amount Rs', 'money'), ('Receipt attached?', 'list', ['Yes', 'No'])], rows=rows, blanks=40, totals={'Amount Rs': 'sum'})
