# Lane B S3 docx builder (2026-12-03): B06, B08, B10. usage: python3 d20261203_laneb_s3.py OUTDIR
import sys, os
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = sys.argv[1]
BL = '______________________________'

def shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr(); s = OxmlElement('w:shd')
    s.set(qn('w:val'), 'clear'); s.set(qn('w:color'), 'auto'); s.set(qn('w:fill'), hexcol); tcPr.append(s)

class Doc:
    def __init__(self, title, accent):
        self.d = Document(); self.acc = RGBColor.from_string(accent); self.hex = accent
        for s in self.d.sections: s.left_margin = s.right_margin = Inches(0.9); s.top_margin = s.bottom_margin = Inches(0.8)
        st = self.d.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(11)
        self.title = title; self.first = True
    def page(self, heading, sub=None):
        if not self.first: self.d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        self.first = False
        p = self.d.add_paragraph(); r = p.add_run(heading); r.bold = True; r.font.size = Pt(20); r.font.color.rgb = self.acc
        if sub:
            q = self.d.add_paragraph(); r = q.add_run(sub); r.italic = True; r.font.size = Pt(10); r.font.color.rgb = RGBColor(90, 90, 100)
    def h(self, t):
        p = self.d.add_paragraph(); r = p.add_run(t); r.bold = True; r.font.size = Pt(13); r.font.color.rgb = self.acc
    def p(self, t, bold=False, italic=False):
        q = self.d.add_paragraph(); r = q.add_run(t); r.bold = bold; r.italic = italic; return q
    def bullets(self, items):
        for i in items: self.d.add_paragraph(i, style='List Bullet')
    def numbered(self, items):
        for i in items: self.d.add_paragraph(i, style='List Number')
    def form(self, rows, tall=()):
        t = self.d.add_table(rows=0, cols=2); t.style = 'Table Grid'
        for i, lab in enumerate(rows):
            row = t.add_row(); row.height = Inches(0.38); c = row.cells; c[0].text = lab; shade(c[0], self.hex[:0] + 'EEF2F7')
            for r in c[0].paragraphs[0].runs: r.bold = True
            c[0].width = Inches(2.3); c[1].width = Inches(4.4)
            if lab in tall or i in tall: c[1].text = '\n\n\n'
        self.d.add_paragraph()
    def grid(self, head, nrows, widths=None):
        t = self.d.add_table(rows=1, cols=len(head)); t.style = 'Table Grid'
        for i, hd in enumerate(head):
            t.rows[0].cells[i].text = hd; shade(t.rows[0].cells[i], 'DCE6F2')
            for r in t.rows[0].cells[i].paragraphs[0].runs: r.bold = True; r.font.size = Pt(10)
        for _ in range(nrows):
            c = t.add_row().cells
            for x in c: x.text = '\n'
        self.d.add_paragraph()
    def table(self, rows, head=True):
        t = self.d.add_table(rows=0, cols=len(rows[0])); t.style = 'Table Grid'
        for ri, row in enumerate(rows):
            c = t.add_row().cells
            for i, v in enumerate(row):
                c[i].text = v
                if head and ri == 0:
                    shade(c[i], 'DCE6F2')
                    for r in c[i].paragraphs[0].runs: r.bold = True
        self.d.add_paragraph()
    def save(self, name):
        self.d.core_properties.title = self.title; self.d.core_properties.author = ''
        self.d.save(os.path.join(OUT, name))

# ================= B06 Walker Incident and Emergency Pack =================
def b06():
    D = Doc('Walker Incident and Emergency Pack', '1F6F5C')
    D.page('Walker Emergency Card', 'Print, fold and keep in your walking bag. Fill in before you need it.')
    D.form(['Your name and phone', 'Business name', 'Backup person (name, phone)', 'Nearest 24-hour vet (name, phone, address)', 'Local animal control / shelter phone', 'Your insurance provider and policy no.', 'Poison helpline you will call (write number)', 'Client emergency contact on file (where)'])
    D.h('First 60 seconds, any emergency')
    D.numbered(['Stop and breathe. Keep every dog on lead and keep yourself safe.', 'Never reach into a dog fight with your hands. Make noise, use a barrier, or a leash loop from the side if you can do it safely.', 'Move all dogs and people to a safe spot. Check people first, then dogs.', 'Call the vet or emergency number for any injury. Call the client as soon as the dog is safe.', 'Take photos, note the time and place, and write the incident report the same day.'])
    D.page('Incident Report', 'Complete within 24 hours while memory is fresh. Keep a copy; share with the client and your insurer if asked.')
    D.form(['Date and time of incident', 'Location (street, park, gate)', 'Your name', 'Dog(s) in your care (name, breed, client)', 'Other dog or person involved (description, owner details if known)', 'Weather and ground conditions', 'What happened, in order (facts only)', 'Injuries to dogs (describe)', 'Injuries to people (describe)', 'Vet seen? (name, time, outcome)', 'Photos taken? (of what)', 'Witnesses (name, phone)', 'Who was told, and when (client, insurer, others)'], tall=('What happened, in order (facts only)',))
    D.p('Sign: ' + BL + '     Date: ' + BL)
    D.page('Dog Bite or Dog Fight: Steps', 'A calm checklist. This pack is admin guidance only, not legal, veterinary or medical advice.')
    D.h('During')
    D.bullets(['Do not reach in with your hands. Separate with noise, a barrier (bag, board, gate) or distance, whichever is safe for you.', 'Get yourself and the dogs in your care to a safe place. Leash each dog separately.', 'If anyone is bitten, press a clean cloth on the wound and call emergency services for serious injury.'])
    D.h('Right after')
    D.numbered(['Get medical care for any person bitten. Get veterinary care for any injured dog.', 'Exchange details with the other person: name, phone, address, dog name, vaccination status if offered.', 'Photograph injuries, the place, and the other dog if it is safe to do so.', 'Report where your local rules require it. Rules differ by place, so check your local rules or ask animal control which reports apply.', 'Tell the client yourself, before they hear it from someone else. Use the notification letter in this pack.', 'Fill in the incident report, then the follow-up log.'])
    D.page('Lost or Escaped Dog Checklist', 'Speed matters. Work down the list; tick as you go.')
    D.h('First 30 minutes')
    D.bullets(['[ ] Stay calm, do not chase a running dog. Move away and call in a happy voice, or sit down.', '[ ] Search the last-seen area and gather any helpers.', '[ ] Call the client now. Tell them what happened plainly.', '[ ] Note the time last seen, direction, and what the dog was wearing.', '[ ] Call local animal control and nearby vet clinics with a description.'])
    D.h('Next hours')
    D.bullets(['[ ] Post on local lost-pet groups with a clear photo, a phone number and where the dog was last seen.', '[ ] Put up simple notices at the last-seen spot and on routes.', '[ ] Check local shelters in person or by phone; leave contact details.', '[ ] Leave a worn item with the client scent near the spot.', '[ ] Keep a log of calls and sightings (follow-up log page).'])
    D.table([['Who to call', 'Number', 'Called at', 'Result'], ['Client', '', '', ''], ['Animal control', '', '', ''], ['Nearest shelter', '', '', ''], ['Nearest vet', '', '', ''], ['Your insurer', '', '', '']])
    D.page('Client Vet Authorization and Emergency Contact', 'Have each client sign this before the first walk or stay. Keep on file and carry a copy.')
    D.form(['Client name', 'Phone / alternate phone', 'Dog name, breed, age', 'Regular vet (name, phone)', 'Emergency contact if client is unreachable', 'Medical conditions or medication', 'Known fears, bite or escape history', 'Maximum amount you authorize for emergency vet care without calling first'])
    D.p('I authorize my dog walker or sitter to seek veterinary treatment for my dog if I cannot be reached, and I understand I am responsible for the cost of that care.')
    D.p('Client signature: ' + BL + '     Date: ' + BL)
    D.page('Client Incident Notification Letter', 'Edit the bracketed parts. Send by phone first, then in writing.')
    for t in ['[Date]', 'Dear [Client name],', 'I am writing to tell you what happened with [Dog name] on [date] at about [time] while in my care at [place].', 'What happened: [short, factual description].', 'What I did: [steps taken, who I called, any vet visit].', "[Dog name]'s condition now: [description]. [If a vet saw the dog: the vet's name and any advice given.]", 'I have attached photos and my written incident report. Please call me on [phone] when convenient so we can talk it through and agree on next steps.', 'I am sorry this happened and I will keep you updated.', 'Sincerely,', '[Your name, business, phone]']: D.p(t)
    D.page('Follow-Up Log', 'Record every call, message and next step until the matter is closed.')
    D.grid(['Date', 'Who', 'What was said or done', 'Next step / due'], 10)
    D.page('Please Read: Disclaimer', None)
    D.p('This pack contains administrative templates and general checklists for dog walkers and pet sitters. It is not legal, veterinary, medical or insurance advice and does not replace professional guidance.')
    D.p('Rules about reporting dog bites, lost dogs and incidents differ by country, state and city. Check your local rules and your insurance policy, and ask a qualified professional about your situation.')
    D.p('In any emergency, contact a veterinarian or emergency services first. All sample wording is a starting point to adapt. You are responsible for how you use it.')
    D.save('Walker-Incident-and-Emergency-Pack.docx')

# ================= B08 Behavior Consult Intake and Session Notes Pack =================
def b08():
    D = Doc('Behavior Consult Intake and Session Notes Pack', '5B4B8A')
    D.page('Behavior Consult Intake Questionnaire', 'Send before the first consult or complete together on the call. Trainer admin template, not a veterinary diagnosis.')
    D.h('1. Owner and dog')
    D.form(['Owner name', 'Phone / email', 'Best time to reach you', 'Dog name', 'Breed or mix, age, sex, neutered?', 'Weight', 'Where and when did you get the dog (source, age at adoption)', 'Who lives in the home (adults, children and ages, other pets)'])
    D.h('2. The concern')
    D.form(['What is the main problem, in your words?', 'When did it start? Any sudden change?', 'Triggers (people, dogs, noises, places, objects)', 'Distance or intensity at which your dog reacts (e.g. across the street, 5 metres)', 'What your dog does (growl, lunge, freeze, bark, hide, other)', 'Body language you notice before it (stiff, lip lick, whale eye, tail)', 'What have you tried and what happened?'], tall=('What is the main problem, in your words?',))
    D.h('3. Bite or fight history')
    D.form(['Has the dog bitten or snapped at a person? (when, who, how serious)', 'Has the dog been in fights with other dogs? (when, injuries)', 'Anyone in the home afraid of the dog or at risk (small children, frail adults)?'])
    D.page('Intake: Health, Home and Goals', None)
    D.form(['Health problems or injuries', 'Current medication / supplements', 'Appetite, sleep, toileting changes lately', 'Vet seen recently? (name, date)', 'Vet informed of the behavior concern? (Y / N)', 'Diet and feeding schedule', 'Exercise per day and what kind', 'Home setup (fenced yard, apartment, crate use, where dog sleeps)', 'Typical day (walk times, time alone)', 'Training methods or tools used so far', 'Goals: what does success look like in 4 weeks, 3 months?', 'How much time per day can you give to training?'], tall=('Goals: what does success look like in 4 weeks, 3 months?',))
    D.p('Owner signature: ' + BL + '     Date: ' + BL)
    D.page('Safety Screen and Referral Note', 'Complete after intake, before you accept the case.')
    D.table([['Check', 'Yes', 'No', 'Notes'], ['Dog has caused a bite that broke skin', '', '', ''], ['Sudden change in behavior (days to weeks)', '', '', ''], ['Signs of pain (limping, yelping when touched, restlessness)', '', '', ''], ['Aggression with no clear trigger', '', '', ''], ['Children or at-risk people in the home', '', '', ''], ['Vet check not done in the last 12 months', '', '', '']])
    D.p('If pain, a sudden change or aggression is present, refer the owner to the vet or a veterinary behaviorist before or alongside training. A trainer cannot diagnose medical or psychiatric conditions.', bold=True)
    D.p('Decision:  [ ] Accept case   [ ] Accept after vet check   [ ] Refer out')
    D.p('Referral note given to owner: ' + BL + '   Date: ' + BL)
    D.page('Session Notes', 'One page per session. Keep the dog response scale consistent so progress is visible.')
    D.form(['Date / session no.', 'Dog and owner', 'Goals for this session', 'What we did', 'Dog response (1 = struggling, 5 = relaxed and responding)', 'Distance / criteria worked at', 'Homework with reps (what, how many times per day, how long)', 'Equipment or management changes', 'Next steps / next session focus'], tall=('What we did', 'Homework with reps (what, how many times per day, how long)'))
    D.page('Owner Summary One-Pager', 'Fill in and send within 24 hours of the session.')
    D.form(['Dog and owner', 'Date', 'What we worked on today', 'What went well', 'Your homework this week (what, how often, how long)', 'What to avoid until next session', 'Warning signs to watch for (call me if...)', 'Next appointment'], tall=('Your homework this week (what, how often, how long)',))
    D.p('This summary is training guidance, not veterinary advice. Contact your vet about pain, illness or sudden changes.', italic=True)
    D.page('4-Week Follow-Up Check-In', 'Send four weeks after the last session, by email or message.')
    D.p('Hi [Owner name], this is [Trainer] checking in on [Dog name].')
    D.form(['Overall progress since our last session (1-5)', 'What is working', 'What is still hard', 'Any new incidents or changes', 'Homework still being practiced? How often?', 'Vet visit since? Anything new', 'Do you want a follow-up session?'], tall=())
    D.page('Referral Letter (blank)', 'Use when referring to a vet or veterinary behaviorist.')
    for t in ['[Date]', 'To: [Veterinarian or behaviorist, clinic]', 'Re: [Dog name], owned by [Owner name]', 'I am a dog trainer who met this dog on [date] about [concern]. I am referring the dog to you for [pain check / medical review / behavior assessment].', 'Observations: [facts only: triggers, distance, what the dog does, any bite history].', 'Training so far: [what was done, how the dog responded].', 'Please send me any recommendations that affect training. The owner has agreed to this referral.', '[Your name, qualifications, phone, email]']: D.p(t)
    D.save('Behavior-Consult-Intake-and-Session-Notes-Pack.docx')

# ================= B10 Training Agreement and Refund Policy Pack =================
def b10():
    D = Doc('Training Agreement and Refund Policy Pack', '8A5A1C')
    D.page('Please Read First', 'Notes before you use this pack')
    D.p('These are plain-language starting templates, drafted from the general patterns found in published sample agreements. They are not legal advice. Laws about contracts, refunds, liability waivers and animal care differ by country, state and city. Have a local lawyer review your final documents before you use them.')
    D.p('Replace everything in [square brackets] with your own details and decisions. Delete clauses that do not fit your business. Amounts and day counts in the refund table are examples only.')
    D.page('1. Private Lesson and Package Agreement', 'Between [Trainer / business name] ("Trainer") and [Client name] ("Client").')
    D.numbered(['Services. Trainer will provide [number] private sessions of [length] minutes for the dog [Dog name], at [location or online].', 'Fees. The package price is [amount], due [at booking / before first session]. Sessions are valid for [number] months from the first session.', 'Scheduling. Sessions are booked in advance. Client may reschedule with at least [24 / 48] hours notice. Late cancellations or no-shows count as a used session.', 'Client responsibilities. Client will keep the dog on lead or secure as agreed, bring needed equipment, complete homework and tell Trainer about health issues and any bite or aggression history.', 'Methods. Trainer uses [reward-based / describe methods]. Trainer will explain methods and tools before using them.', 'Results. Training results depend on the dog, practice and many factors. Trainer does not guarantee a specific outcome.', 'Health. Trainer is not a veterinarian. Client will consult a vet about any health or pain concern.', 'Cancellation by Trainer. If Trainer cancels a session, it will be rescheduled or credited in full.', 'Refunds. See the Refund Policy attached. [Choose: refunds as set out in the policy / no refunds after the first session].'])
    D.p('Client signature: ' + BL + '   Date: ' + BL)
    D.p('Trainer signature: ' + BL + '   Date: ' + BL)
    D.page('2. Group Class Policy with Refund Table', 'Post on your website and give to each enrolled client.')
    D.p('Class: [Class name], [start date], [number] weeks, [day and time], [location]. Maximum [6] dogs. Class fee: [amount].')
    D.h('Refund table (example, edit to suit)')
    D.table([['Notice before first class', 'Refund'], ['15 or more days', 'Full refund [less deposit if stated]'], ['5 to 14 days', '50% refund'], ['Fewer than 5 days, or after class has started', 'No refund; credit at Trainer discretion'], ['Trainer cancels the class', 'Full credit or full refund']])
    D.bullets(['Make-ups: [one make-up class within the same term, subject to space].', 'Dogs must show proof of vaccinations [as required] before the first class.', 'Trainer may remove a dog from class for safety. [Refund or credit: describe].', 'Deposit of [amount] holds your place and is [refundable / non-refundable] as stated above.'])
    D.page('3. Board-and-Train Agreement', None)
    D.numbered(['Stay. Dog [Dog name] will stay with Trainer from [drop-off date] to [pick-up date] for [number] weeks, fee [amount], deposit [amount].', 'Daily care. Trainer provides food as supplied by Client, fresh water, exercise, toileting breaks and rest. Client provides [list: food, crate, bedding, medication].', 'Approved methods. Trainer will use only the methods listed here: [methods and equipment]. Client approves.', 'Vet authorization. If the dog needs veterinary care Trainer will try to contact Client first. If Client cannot be reached, Client authorizes emergency care up to [amount] at [vet clinic]. Client pays all vet costs.', 'Health and vaccines. Dog must be up to date on vaccines [list] and free of parasites on arrival. Client will tell Trainer of all health and behavior concerns.', 'Updates. Trainer will send updates [schedule] by [method].', 'Pick-up. Client will collect on [date] at [time]. Dogs not collected within [days] may be subject to a daily fee of [amount].', 'Results. Training results depend on the dog and on the client keeping up the work at home. No specific results are guaranteed.', 'Cancellation. [Describe notice and refund of fees and deposit].'])
    D.p('Client signature: ' + BL + '   Date: ' + BL)
    D.p('Trainer signature: ' + BL + '   Date: ' + BL)
    D.page('4. Participation and Risk Acknowledgement', None)
    D.p('Dog training involves animals and people, and animals can behave unpredictably. I understand there is a risk of injury to people and dogs during training, classes and travel to and from them.')
    D.bullets(['I have told the Trainer everything I know about my dog health and behavior, including any bite or aggression history.', 'I will keep my dog under control and follow instructions during classes and sessions.', 'I accept responsibility for my dog and any damage or injury my dog causes, as far as the law allows.', '[Describe any liability waiver or release wording your lawyer recommends.]'])
    D.p('Name: ' + BL + '   Dog: ' + BL)
    D.p('Signature: ' + BL + '   Date: ' + BL)
    D.page('5. Photo and Video Release', None)
    D.p('I give [Trainer / business name] permission to take photos and videos of me and my dog during training and to use them on [website, social media, printed materials]. I may withdraw permission at any time by writing to [email]; photos already published may remain until removed.')
    D.bullets(['[ ] Yes, you may use photos and videos of my dog.', '[ ] Yes, you may show me or my family in photos and videos.', '[ ] No, please do not use photos or videos of my dog or my family.'])
    D.p('Name: ' + BL + '   Signature: ' + BL + '   Date: ' + BL)
    D.page('6. Cancellation and Make-Up Log', 'Keep for your own records so refund and credit decisions are consistent.')
    D.grid(['Date', 'Client / dog', 'Session or class', 'Notice given', 'Outcome (refund, credit, make-up)'], 12)
    D.save('Training-Agreement-and-Refund-Policy-Pack.docx')

os.makedirs(OUT, exist_ok=True)
b06(); b08(); b10()
print('ok')
