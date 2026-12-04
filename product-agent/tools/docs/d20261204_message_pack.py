"""Lane C 2026-12-04 C09: Subscriber Message Pack (docx + two txt files). usage: python3 d20261204_message_pack.py <outdir>"""
import sys, os, re
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_COLOR_INDEX
from docx.oxml.ns import qn
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
ACC = RGBColor(0x5b, 0x3f, 0xb5)
NOTE = 'Templates only. Edit every message so it is true for your business. Check consumer, privacy and email rules where you sell.'
SIGN_F = 'Warmly,\n[Your name]\n[Box brand]'
SIGN_P = 'Kind regards,\n[Your name]\n[Box brand]\n[Support email]'
M = [
 ('1. Welcome', 'Right after a new subscriber signs up.',
  'Welcome to [Box brand], [First name]!', 'Hi [First name],\n\nWe are so glad you joined! Your first box, [Box name], is being packed and will ship on or around [Ship date]. You will get a tracking link when it is on its way.\n\nA few things to know:\n- You can skip a month or pause any time from [Account link].\n- Questions? Just reply to this email.\n\n' + SIGN_F,
  'Welcome to [Box brand]', 'Dear [First name],\n\nThank you for subscribing to [Box brand]. Your first box, [Box name], will ship on or around [Ship date], and you will receive a tracking link at dispatch.\n\nYou can skip, pause or update your details at any time at [Account link]. For help, contact [Support email].\n\n' + SIGN_P),
 ('2. Shipping notice', 'When the box leaves your hands.',
  'Your [Box name] box is on its way', 'Hi [First name],\n\nGood news: your [Box name] box has shipped! Track it here: [Tracking link]. Delivery is usually [Delivery estimate].\n\nWe would love to see it when it arrives. Tag us with [Hashtag or handle] if you like.\n\n' + SIGN_F,
  'Your [Box name] box has shipped', 'Dear [First name],\n\nYour [Box name] box was dispatched on [Ship date]. Tracking: [Tracking link]. Estimated delivery: [Delivery estimate].\n\nIf the box has not arrived by [Late date], please contact [Support email] and we will look into it.\n\n' + SIGN_P),
 ('3. Delayed box apology', 'When a box will ship or arrive later than promised. State the real new date. Do not promise what you cannot control.',
  'A small delay with your [Box name] box', 'Hi [First name],\n\nWe owe you an honest update: your [Box name] box is running late because [Short, true reason]. We now expect it to ship on [New ship date].\n\nWe are sorry for the wait. [Optional: what you are doing for subscribers, only if you really will do it.]\n\nIf you would rather skip this box, reply and we will sort it out.\n\n' + SIGN_F,
  'Update on the shipping date of your [Box name] box', 'Dear [First name],\n\nYour [Box name] box will ship later than planned. The new expected ship date is [New ship date]. The reason is [Short, true reason].\n\nWe apologise for the inconvenience. If you would prefer to skip this box or have a question, please contact [Support email].\n\n' + SIGN_P),
 ('4. Skip a month confirmation', 'When a subscriber skips one box.',
  'Skipped: see you next month, [First name]', 'Hi [First name],\n\nNo problem at all! We have skipped your [Skipped month] box and you will not be charged for it. Your next box will be [Next box name], billed on [Next billing date].\n\nChanged your mind? You can undo the skip at [Account link] until [Cut-off date].\n\n' + SIGN_F,
  'Confirmation: [Skipped month] box skipped', 'Dear [First name],\n\nYour [Skipped month] box has been skipped and no charge will be made for it. Your next scheduled box is [Next box name], with billing on [Next billing date].\n\nTo reverse this, visit [Account link] before [Cut-off date].\n\n' + SIGN_P),
 ('5. Pause confirmation', 'When a subscriber pauses for more than one box.',
  'Your subscription is paused', 'Hi [First name],\n\nYour subscription is now paused. We will not charge you or ship boxes until you are ready. To restart whenever you like, go to [Account link] or reply here and we will do it for you.\n\nThank you for being part of [Box brand].\n\n' + SIGN_F,
  'Subscription paused', 'Dear [First name],\n\nYour subscription has been paused effective [Pause date]. No charges will be made and no boxes will be sent while it is paused. You may resume at [Account link] or by contacting [Support email].\n\n' + SIGN_P),
 ('6. Cancel-save, offer A: pause or skip instead', 'When someone starts to cancel. Offers flexibility, costs you nothing.',
  'Before you go, [First name]', 'Hi [First name],\n\nWe are sorry to see you thinking of leaving. If life is just busy or your shelf is full, you do not have to cancel: you can skip a month or pause for as long as you like, and pick up again when it suits you.\n\n[Skip or pause link]\n\nIf you do want to cancel, no hard feelings, and it takes one click here: [Cancel link]. We would be grateful to hear what we could do better.\n\n' + SIGN_F,
  'Options before cancelling your subscription', 'Dear [First name],\n\nWe received your request to cancel. As an alternative, you may skip a month or pause your subscription at no cost: [Skip or pause link].\n\nTo proceed with cancellation, use [Cancel link]. Feedback is welcome at [Support email].\n\n' + SIGN_P),
 ('7. Cancel-save, offer B: a concession you can afford', 'Only use an offer that fits your margins (check it with a calculator first). Replace the offer text with what you really offer.',
  'Would this help, [First name]?', 'Hi [First name],\n\nWe would love to keep you. If cost is part of it, we can offer [Your offer, for example one box at a reduced price or a free add-on item in your next box], valid until [Offer expiry].\n\nTo take it up, click here: [Accept offer link]. If you would still rather cancel, that is okay: [Cancel link].\n\n' + SIGN_F,
  'An offer before you cancel', 'Dear [First name],\n\nBefore your cancellation is processed, we can offer you [Your offer], valid until [Offer expiry]. To accept, visit [Accept offer link]. To cancel without the offer, visit [Cancel link].\n\n' + SIGN_P),
 ('8. Payment failed', 'First message after a failed payment. (The three-step n8n sequence in this lane uses similar copy.)',
  'Your payment did not go through', 'Hi [First name],\n\nWe tried to take your payment of [Amount] for [Box name] but it was declined. This usually just means an expired card or a bank check.\n\nYou can update your details in a minute here: [Update payment link].\n\nIf you already did, thank you and please ignore this message.\n\n' + SIGN_F,
  'Payment unsuccessful: action required', 'Dear [First name],\n\nWe were unable to process your payment of [Amount] for [Box name]. Please update your payment details at [Update payment link] by [Date] to avoid your subscription being paused.\n\n' + SIGN_P),
 ('9. Win-back', 'To someone who cancelled some time ago. Send it rarely.',
  'We saved you a spot, [First name]', 'Hi [First name],\n\nIt has been a while since your last [Box brand] box. This month\'s theme is [Box name], and we think you might like it: [One honest sentence about what is in it].\n\nIf you would like to come back, you can restart here: [Restart link]. If not, no worries, and thank you for having been with us.\n\n' + SIGN_F,
  'Resume your [Box brand] subscription', 'Dear [First name],\n\nYour subscription ended on [Cancel date]. Our current box is [Box name]. If you would like to resume, visit [Restart link].\n\nIf you do not wish to receive further messages of this kind, reply with "unsubscribe" or use [Unsubscribe link].\n\n' + SIGN_P),
 ('10. Review request', 'About a week after a box arrives. Ask for honest feedback, never for a specific rating, and do not offer rewards for positive reviews only.',
  'How was your [Box name] box?', 'Hi [First name],\n\nYour [Box name] box should have arrived by now. We would really like to know what you thought: what you loved, and what you would change. Honest feedback helps us make better boxes.\n\nShare it here (it takes about a minute): [Review link].\n\nThank you!\n\n' + SIGN_F,
  'Request for feedback on your [Box name] box', 'Dear [First name],\n\nWe would appreciate your honest feedback on your recent [Box name] box. You can leave a review at [Review link]. It takes approximately one minute.\n\nThank you for your time.\n\n' + SIGN_P),
]
def runs(p, text, bold=False, italic=False, size=None):
    for part in re.split(r'(\[[^\]]+\])', text):
        if not part: continue
        r = p.add_run(part); r.bold = bold; r.italic = italic
        if size: r.font.size = Pt(size)
        if part.startswith('[') and part.endswith(']'): r.font.highlight_color = WD_COLOR_INDEX.YELLOW
def doc():
    d = Document(); s = d.sections[0]; s.left_margin = s.right_margin = Inches(1); s.top_margin = s.bottom_margin = Inches(0.9)
    st = d.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(11); st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri'); st.paragraph_format.space_after = Pt(6)
    for n, sz in (('Heading 1', 22), ('Heading 2', 15), ('Heading 3', 12)):
        h = d.styles[n]; h.font.name = 'Calibri'; h.font.size = Pt(sz); h.font.color.rgb = ACC; h.font.bold = True; h.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
    f = s.footer.paragraphs[0]; r = f.add_run(NOTE); r.font.size = Pt(8); r.font.color.rgb = RGBColor(0x6b, 0x72, 0x80)
    d.core_properties.title = 'Subscriber Message Pack'; d.core_properties.author = ''; return d
d = doc(); d.add_heading('Subscriber Message Pack', 1)
p = d.add_paragraph(); runs(p, 'Ten ready-to-edit emails for the whole subscriber lifecycle of a subscription box, each in a friendly and a professional version. Everything you must replace is in yellow [brackets].')
d.add_heading('How to use', 2)
for t in ['Pick a message, choose the tone that fits your brand, and paste it into your email tool or helpdesk. A plain-text copy of every message is in the two .txt files.', 'Replace every [bracket]. Delete lines or offers that do not apply to your business. Keep promises you can keep.', 'Shipping dates, offers and reasons must be true. Do not claim results, savings or scarcity you cannot back up.', 'Messages about an order or an account are service messages; win-back and offer messages are marketing. Rules on consent and unsubscribe links differ by country, so check them where you sell.']:
    q = d.add_paragraph(style='List Bullet'); runs(q, t)
d.add_heading('Placeholders used', 2); runs(d.add_paragraph(), '[First name], [Box brand], [Box name], [Ship date], [Tracking link], [Account link], [Support email], [Amount], [Update payment link], [Offer], and similar. Search the document for "[" to find them all.')
d.add_heading('Contents', 2)
for m in M: d.add_paragraph(m[0], style='List Number' if False else None)
txtF, txtP = ['SUBSCRIBER MESSAGE PACK: FRIENDLY TONE\n' + NOTE + '\n'], ['SUBSCRIBER MESSAGE PACK: PROFESSIONAL TONE\n' + NOTE + '\n']
for (title, when, sf, bf, sp, bp) in M:
    d.add_page_break(); d.add_heading(title, 2); q = d.add_paragraph(); runs(q, 'When to use: ' + when, italic=True)
    for tone, subj, body, txt in (('Friendly version', sf, bf, txtF), ('Professional version', sp, bp, txtP)):
        d.add_heading(tone, 3); q = d.add_paragraph(); runs(q, 'Subject: ' + subj, bold=True)
        for para in body.split('\n\n'):
            q = d.add_paragraph(); lines = para.split('\n')
            for i, ln in enumerate(lines):
                runs(q, ln)
                if i < len(lines) - 1: q.add_run().add_break()
        txt.append('=' * 60 + '\n' + title + '\nWhen to use: ' + when + '\n\nSubject: ' + subj + '\n\n' + body + '\n')
d.save(OUT + '/Subscriber-Message-Pack.docx')
open(OUT + '/messages-friendly.txt', 'w').write('\n'.join(txtF)); open(OUT + '/messages-professional.txt', 'w').write('\n'.join(txtP))
print('built', len(M), 'messages')
