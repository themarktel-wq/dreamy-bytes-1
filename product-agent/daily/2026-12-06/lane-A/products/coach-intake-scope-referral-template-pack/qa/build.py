# Coach Intake, Scope-of-Practice Notice and Referral Template Pack (python-docx). Usage: python3 build.py outdir
import sys, os
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
FOOT = 'Template only, not legal or medical advice; laws vary; review locally. Fill every [bracketed field] before use.'
ACC = RGBColor(0x2a, 0x6f, 0x8f)
def new(title, sub):
    d = Document(); s = d.sections[0]; s.left_margin = s.right_margin = Inches(0.9); s.top_margin = s.bottom_margin = Inches(0.8)
    st = d.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(11)
    p = d.add_paragraph(); r = p.add_run('[Your Coaching Business Name]'); r.bold = True; r.font.color.rgb = ACC
    h = d.add_paragraph(); r = h.add_run(title); r.bold = True; r.font.size = Pt(22)
    q = d.add_paragraph(); r = q.add_run(sub); r.italic = True; r.font.color.rgb = RGBColor(0x55, 0x55, 0x55)
    fp = s.footer.paragraphs[0]; fp.text = FOOT; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for r in fp.runs: r.font.size = Pt(8); r.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
    return d
def H(d, t): p = d.add_paragraph(); r = p.add_run(t); r.bold = True; r.font.size = Pt(13); r.font.color.rgb = ACC
def P(d, t): d.add_paragraph(t)
def B(d, items):
    for i in items: d.add_paragraph(i, style='List Bullet')
def FIELDS(d, rows, w=(2.6, 4.1)):
    t = d.add_table(rows=0, cols=2); t.style = 'Table Grid'; t.autofit = False
    for a, b in rows:
        c = t.add_row().cells; c[0].text = a; c[1].text = b; c[0].width = Inches(w[0]); c[1].width = Inches(w[1])
        for r in c[0].paragraphs[0].runs: r.bold = True
    for col, w2 in zip(t.columns, w): col.width = Inches(w2)
    d.add_paragraph()
def SIGN(d, who='Client'):
    FIELDS(d, [(who + ' name', '[Name]'), (who + ' signature', '[Signature]'), ('Date', '[DD/MM/YYYY]'), ('Coach name and signature', '[Name, signature]')])

# 00 start here
d = new('Start Here: how to use this pack', 'Six fill-in documents for fitness, habit and nutrition-support coaches who are not licensed dietitians or clinicians.')
H(d, 'What is inside'); B(d, ['01 Welcome and Scope Notice: what coaching is and is not, in plain language.', '02 Client Intake and Health-Readiness Form: contact, goals, schedule, and yes/no questions that route "yes" answers to a licensed professional.', '03 Consent and Data and Photo Release.', '04 Referral Letter: a fields-only letter to a doctor or dietitian.', '05 Coaching Session Note: a check-in note template.', '06 Disclaimer Text Block: short, editable wording for your website, forms and emails.'])
H(d, 'How to use'); B(d, ['Open each file in Word or Google Docs (File > Open > Upload), or use the PDF copies for reading. Search for "[" to find every field.', 'Replace every [bracketed field] with your own details. Delete anything that does not apply. Nothing is pre-set: your prices, policies and wording choices are yours.', 'Give clients the scope notice and intake before the first session and keep signed copies.', 'Have a lawyer or your professional body review the notice, consent and disclaimer for your location before you rely on them.'])
H(d, 'The idea behind the pack'); P(d, 'Coaches who are not registered dietitians or clinicians generally keep to education, habits and accountability and send medical questions to licensed professionals. Public pages from several fitness bodies say this, and say that rules and the use of titles such as "dietitian" or "nutritionist" differ by state or country (one summary cites 47 US states regulating dietetics or titles). Check your own rules. This pack gives you wording to put that approach on paper; it does not decide what you are allowed to do.')
P(d, 'Important: templates only. Not legal, medical or professional advice. Laws and professional rules vary by country and state.'); d.save(OUT + '/00-Start-Here.docx')

# 01 scope notice
d = new('Welcome and Scope Notice', 'Give this to every new client before you start. Edit it so it matches what you really offer.')
H(d, 'Welcome'); P(d, 'Thank you for choosing [Your Coaching Business Name]. I am [Coach name], a [your title, e.g. certified personal trainer / habit coach]. This page explains in plain language what coaching with me is, and what it is not.')
H(d, 'What coaching with me includes'); B(d, ['Helping you set goals and build habits around movement, sleep, routines and general healthy-eating education.', 'Accountability and regular check-ins by [channel] on [day].', 'Sharing general information and tools, and helping you plan and track the steps you choose.', 'Pointing you to a doctor, dietitian or other licensed professional when your questions go beyond coaching.'])
H(d, 'What coaching with me does not include'); B(d, ['I do not diagnose, treat, cure or prevent any medical condition or disease.', 'I do not prescribe diets, meal plans for medical conditions, supplements or doses, or medicines.', 'I do not replace your doctor, dietitian, therapist or other licensed professional.', 'I cannot manage conditions such as diabetes, kidney disease, high blood pressure, or eating disorders. If you have one, please work with a licensed professional and tell me what they advise.'])
H(d, 'Your responsibilities'); B(d, ['Tell me about health conditions, injuries, pregnancy, medicines or changes in how you feel, and update me if they change.', 'Check with your doctor or a licensed professional before you start if your health-readiness answers include a "yes" or if you are unsure.', 'Stop an activity and seek help if you feel unwell, dizzy, or in pain.'])
H(d, 'Titles and rules'); P(d, 'In some places the words "dietitian" and "nutritionist" are protected or regulated. I describe myself as [your exact title] and I follow the rules where I work: [your state/country and the rule or professional code you follow, to be confirmed by you].')
H(d, 'Acknowledgement'); P(d, 'I have read this notice and I understand what coaching includes and does not include.'); SIGN(d); d.save(OUT + '/01-Welcome-and-Scope-Notice.docx')

# 02 intake + health readiness
d = new('Client Intake and Health-Readiness Form', 'Complete before the first session. Keep the signed copy in the client file and store it securely.')
H(d, '1. About you'); FIELDS(d, [('Full name', '[Name]'), ('Email and phone', '[Email, phone]'), ('Preferred contact method and times', '[Method, times]'), ('Emergency contact (name, phone)', '[Name, phone]'), ('Date of birth', '[DD/MM/YYYY]')])
H(d, '2. Goals and context'); FIELDS(d, [('What do you want to work on?', '[Goals in your words]'), ('Why now, and what would success look like?', '[Details]'), ('Current activity (type, days per week)', '[Details]'), ('Typical daily schedule and best check-in time', '[Details]'), ('Food and lifestyle preferences or restrictions you want me to respect (for example vegetarian, religious, cultural, allergies you have been told about)', '[Details]'), ('What has made past attempts hard?', '[Details]')])
H(d, '3. Health readiness'); P(d, 'These questions help me decide whether you should talk to a licensed professional first. Tick YES or NO for each. I cannot give advice about any of these conditions.')
t = d.add_table(rows=1, cols=3); t.style = 'Table Grid'; t.autofit = False; h = t.rows[0].cells; h[0].text = 'Question'; h[1].text = 'YES'; h[2].text = 'NO'
for c, w in zip(h, (5.2, 0.7, 0.7)): c.width = Inches(w)
for col, w in zip(t.columns, (5.2, 0.7, 0.7)): col.width = Inches(w)
for c in h:
    for r in c.paragraphs[0].runs: r.bold = True
for q in ['A doctor has told me I have a heart or blood-pressure condition.', 'I get chest pain, or feel faint or dizzy, when I am active or at rest.', 'I have a bone, joint or muscle problem, or an injury, that exercise could make worse.', 'I have diabetes or another blood-sugar condition.', 'I have a kidney, liver, thyroid or digestive condition.', 'I am pregnant, planning to be, or gave birth in the last [12] months.', 'I have a past or current eating disorder, or I worry about how I think about food or my body.', 'I take prescription medicine that a doctor said could affect exercise or eating.', 'I have had surgery or a serious illness in the last [12] months.', 'I know of another reason I should not exercise more or change how I eat.']:
    c = t.add_row().cells; c[0].text = q; c[1].text = '[ ]'; c[2].text = '[ ]'; c[0].width = Inches(5.2); c[1].width = Inches(0.7); c[2].width = Inches(0.7)
d.add_paragraph()
H(d, 'What happens if you answered YES to anything'); P(d, 'Please check with your doctor or another licensed professional before you start, and ask them what is safe for you. I will not give advice about the condition itself. When you have their go-ahead, bring a short note or tell me in your own words what they said, and I will work within it.')
H(d, 'Coach use only'); FIELDS(d, [('No YES answers: client may start', '[ ] Yes   Date: [date]'), ('YES answers: client told to consult a licensed professional on', '[Date, how told]'), ('Professional\'s go-ahead received', '[ ] Yes   [ ] Not yet   Date: [date]'), ('Notes (do not record medical advice)', '[Notes]')])
H(d, '4. Acknowledgement'); P(d, 'The information I gave is accurate to the best of my knowledge. I understand coaching is not medical care and I will tell [Coach name] about any changes.'); SIGN(d); d.save(OUT + '/02-Client-Intake-and-Health-Readiness-Form.docx')

# 03 consent
d = new('Consent and Data and Photo Release', 'Informed consent to coaching, how you will use their information, and an optional photo and testimonial release.')
H(d, '1. Consent to coaching'); B(d, ['I take part voluntarily and I am responsible for my own choices and for stopping if something feels wrong.', 'I understand coaching is education, habits and accountability, not medical care, diagnosis or treatment (see the Welcome and Scope Notice).', 'I have disclosed my health information honestly, and I will check with a licensed professional where this form tells me to.'])
H(d, '2. How my information is used'); B(d, ['[Your Coaching Business Name] collects my contact details, goals, check-ins and health-readiness answers to deliver coaching.', 'Information is kept in [where, e.g. a password-protected folder / coaching app] for [number] months after coaching ends, then deleted. It is not sold.', 'It is shared only with: [tools you use, e.g. form, payment and messaging tools] and, with my written permission, my doctor or dietitian.', 'I can ask to see, correct or delete my information by contacting [email]. [Add any rights that apply where you operate, to be confirmed by you.]'])
H(d, '3. Photos, progress images and testimonials (optional)'); B(d, ['[ ] I allow progress photos to be kept privately in my client file.', '[ ] I allow photos or video of me to be used in marketing on [platforms], with / without my name (circle one).', '[ ] I allow my written testimonial to be quoted: [first name only / full name / anonymous] (circle one).', '[ ] I do not allow any of these.'])
P(d, 'I can withdraw any permission in writing at any time. Content already published may take [number] days to remove. No payment is due to me for its use.'); SIGN(d); d.save(OUT + '/03-Consent-and-Data-and-Photo-Release.docx')

# 04 referral letter
d = new('Referral Letter', 'A fields-only letter to hand to or send for a client who should speak to a doctor or dietitian. Send only with the client\'s written permission.')
FIELDS(d, [('Date', '[DD/MM/YYYY]'), ('To (doctor / dietitian / other professional)', '[Name, practice]'), ('Client name and date of birth', '[Name, date of birth]'), ('Written permission from client to share this letter', '[ ] Yes, dated [date]')])
P(d, 'Dear [Professional\'s name],')
P(d, '[Client name] is working with me as a [your title] on [general goals, e.g. building a regular activity habit]. I am not a medical or dietetic professional and I do not diagnose or treat conditions.')
P(d, 'During intake the client reported: [only what the client said, in their words, for example "chest tightness when climbing stairs" or "has been told of a blood-sugar condition"].')
P(d, 'Before we go further I have asked the client to see you for advice on whether and how they can start or change activity or eating habits. If you are willing, it would help to know: [any guidance on activity limits or things to avoid, in your words, to be filled by the professional or relayed by the client].')
P(d, 'I will work only within the guidance you or the client share, and I will not change anything medical.')
P(d, 'Yours sincerely,'); FIELDS(d, [('Coach name and title', '[Name, title]'), ('Contact', '[Email, phone]'), ('Signature', '[Signature]')])
d.save(OUT + '/04-Referral-Letter.docx')

# 05 session note
d = new('Coaching Session Note', 'One page per check-in or session. Record habits and actions, not medical details or advice.')
FIELDS(d, [('Client', '[Name]'), ('Date and format', '[Date, call / in person / message]'), ('Session number', '[Number]')])
H(d, 'Since last time'); FIELDS(d, [('What went well', '[Notes]'), ('What was hard', '[Notes]'), ('Habit and activity log summary (client-reported)', '[Notes]'), ('Mood, energy and sleep (client words)', '[Notes]')])
H(d, 'This session'); FIELDS(d, [('Focus', '[Topic]'), ('Education shared', '[General information given]'), ('Client questions that need a licensed professional', '[Question, who the client will ask, by when]')])
H(d, 'Next steps'); FIELDS(d, [('Client commitments for the week', '[1 to 3 small actions]'), ('Coach follow-up', '[Action, date]'), ('Next check-in', '[Date, time]')])
H(d, 'Scope check'); P(d, '[ ] Nothing in this session was medical advice.   [ ] I referred a question outside my scope and noted who the client will ask.'); d.save(OUT + '/05-Coaching-Session-Note.docx')

# 06 disclaimer block
d = new('Disclaimer Text Blocks', 'Short wording you can paste into your website footer, intake form, emails and social bio. Edit so it matches what you do.')
H(d, 'Website and sales page'); P(d, '[Your Coaching Business Name] provides coaching on habits, activity and general healthy-eating education. It does not provide medical advice, diagnosis, treatment or individual diets for medical conditions, and it is not a substitute for a doctor, dietitian or other licensed professional. Talk to a licensed professional before starting a new exercise or eating plan, especially if you have a health condition. Results vary and are not guaranteed.')
H(d, 'Email and message signature'); P(d, 'Coaching information only, not medical advice. Please check with a licensed professional for health questions.')
H(d, 'Social media bio and posts'); P(d, 'General education, not medical advice. [Your title].')
H(d, 'Testimonial and results note'); P(d, 'Individual experiences differ and are not typical or guaranteed. [Check your local advertising rules for testimonials.]')
H(d, 'Notes for you'); B(d, ['Use the exact title you are entitled to use. Do not call yourself a dietitian or nutritionist unless your local rules allow it.', 'Have a lawyer or your professional body review this wording for your location and insurance.'])
d.save(OUT + '/06-Disclaimer-Text-Blocks.docx')
print('docs built')
