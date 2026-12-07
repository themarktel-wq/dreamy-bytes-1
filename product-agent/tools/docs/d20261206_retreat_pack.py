# Retreat Guest Registration and Policies Pack. usage: python3 d20261206_retreat_pack.py <out.docx>
import sys
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
d = Document(); sec = d.sections[0]; sec.left_margin = sec.right_margin = Cm(2.2); sec.top_margin = sec.bottom_margin = Cm(2)
st = d.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(11)
ACC = RGBColor(0x7a, 0x4e, 0x9b)
def H(t, lvl=1):
    h = d.add_heading(t, lvl)
    for r in h.runs: r.font.color.rgb = ACC; r.font.name = 'Calibri'
def P(t, b=False, i=False, size=None):
    p = d.add_paragraph(); r = p.add_run(t); r.bold = b; r.italic = i
    if size: r.font.size = Pt(size)
    return p
def BR(): d.add_page_break()
def form(rows, w=(6.0, 10.5)):
    t = d.add_table(rows=0, cols=2); t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for a, b in rows:
        c = t.add_row().cells; c[0].text = a; c[1].text = b
        c[0].paragraphs[0].runs[0].bold = True; c[0].width = Cm(w[0]); c[1].width = Cm(w[1])
        for cell in c: cell.paragraphs[0].paragraph_format.space_after = Pt(4)
    d.add_paragraph()
def BL(items):
    for x in items: d.add_paragraph(x, style='List Bullet')
# 1 Registration
H('Guest Registration Form'); P('[Retreat name]  |  [Dates]  |  [Venue and town]', b=True)
P('Please complete every section. Fields in square brackets are for the host to fill in before sending.', i=True, size=10)
form([('Full name', ''), ('Preferred name', ''), ('Email', ''), ('Phone (with country code)', ''), ('Home city and country', ''), ('Arrival date and time', ''), ('Departure date and time', ''), ('Room preference', '[ ] Single   [ ] Shared   [ ] No preference'), ('Roommate request (optional)', ''), ('How did you hear about us?', '')])
H('Emergency contact', 2); form([('Name', ''), ('Relationship', ''), ('Phone', ''), ('Second phone (optional)', '')])
P('Signature: ______________________________    Date: ______________', b=True); BR()
# 2 Dietary
H('Dietary and Access Needs'); P('Tell us what helps you take part comfortably. Please be specific so we can plan with the venue.')
form([('Food allergies (list)', ''), ('Food intolerances or preferences', '[ ] Vegetarian  [ ] Vegan  [ ] Gluten free  [ ] Dairy free  [ ] Other: ________'), ('Mobility or access needs', ''), ('Anything else that would help you take part', ''), ('Anything you would like the host to know in confidence', '')])
P('We are not medical providers. We cannot give medical advice, diagnose or treat. If you have a health condition, please check with your own doctor that this retreat is right for you. Information on this page is used only to plan the retreat and is shared only with the venue and kitchen where needed.', i=True, size=10); BR()
# 3 Payment plan
H('Payment Plan Agreement'); P('This agreement is between [Host or company name] ("the host") and the guest named on the registration form.')
form([('Retreat price per guest', '[Currency and amount]'), ('Deposit due on booking', '[Amount or percent]  due by [date]'), ('Number of instalments', '[Number]'), ('Instalment amount and due dates', '[Amount]  on  [date 1], [date 2], [date 3]'), ('Final balance due', '[Date, for example 30 days before arrival]'), ('How to pay', '[Bank transfer / card link / other and details]')])
H('If a payment is late', 2); BL(['We will send a friendly reminder within [3] days of a missed due date.', 'If a payment is more than [14] days late and we have not agreed a new date, we may release the place after telling you in writing.', 'Any late-payment fee must be written here and agreed before booking: [none / amount].'])
P('Guest signature: ______________________   Date: ____________'); P('Host signature: ________________________   Date: ____________'); BR()
# 4 Cancellation table
H('Cancellation and Refund Schedule'); P('EXAMPLE tiers below. Replace with your own and make sure guests see them before they pay.', i=True)
t = d.add_table(rows=1, cols=3); t.style = 'Table Grid'
for i, h in enumerate(['If the guest cancels...', 'Refund of amount paid', 'Notes']): t.rows[0].cells[i].text = h; t.rows[0].cells[i].paragraphs[0].runs[0].bold = True
for a, b, c in [('More than [60] days before arrival', 'All except the deposit', 'Deposit is non-refundable: [amount or percent]'), ('[30] to [60] days before arrival', '[50] percent', ''), ('Less than [30] days before arrival', 'No refund', 'Unless the place is resold: [describe]'), ('No-show or leaving early', 'No refund', ''), ('Guest transfers place to another person', 'Full refund of transfer-eligible amount', 'Host must agree in writing by [date]')]:
    r = t.add_row().cells; r[0].text = a; r[1].text = b; r[2].text = c
d.add_paragraph(); P('If the host cancels the retreat, guests receive [a full refund / a credit / the choice of either] within [14] days.')
P('Travel insurance is the guest\'s own responsibility. We recommend guests consider it.'); BR()
# 5 Contingency
H('Contingency Clause'); P('The host plans the retreat in good faith. The following may change and are not a reason for a refund unless stated below:')
BL(['Changes of teacher or facilitator to a person of similar experience: [yes / no].', 'Changes of venue to one of similar standard within [distance] of the original: [yes / no].', 'Small changes of schedule, activities or room allocation.'])
P('Events outside the host\'s reasonable control (for example severe weather, government restrictions, transport failure, serious illness of the host): the host will tell guests as soon as possible and will [refund / reschedule / credit] as described here: [describe]. [Have a professional review this clause for your country.]', i=True); BR()
# 6 Waiver
H('Participation Waiver and Assumption of Risk'); P('[Have a qualified lawyer in your country review this page before use. Wording and enforceability differ widely between places.]', b=True)
P('I understand that the retreat includes [activities, for example yoga, walking, workshops] and that taking part involves some risk. I confirm that:')
BL(['I am responsible for deciding whether I am fit to take part and for telling the host about anything the host should know.', 'I may stop or change any activity at any time.', 'I will follow safety instructions from the host and venue.', 'I have read the cancellation schedule and payment plan.', '[Add any additional terms your lawyer advises.]'])
P('Guest name: ______________________  Signature: ____________________  Date: ____________'); BR()
# 7 Photo
H('Photo and Video Release'); P('We may take photos or video during the retreat to share the experience. Please choose:')
BL(['[ ] You may use images that include me on the host\'s website and social media.', '[ ] You may use images only if I cannot be identified.', '[ ] Please do not use any images that include me.'])
P('You can change your mind at any time by writing to [email]. We will stop using the images from then on, but cannot recall material already shared.')
P('Guest name: ______________________  Signature: ____________________  Date: ____________'); BR()
# 8 Pre-arrival
H('Pre-Arrival Information'); form([('Address and map link', '[Venue address and link]'), ('Arrival window', '[Time] to [time]'), ('Getting there', '[Airport, train, pickup times and cost]'), ('Phone signal and wifi', '[Details]'), ('What to bring', '[Packing list]'), ('Daily rhythm', '[Outline only]'), ('Contact on arrival day', '[Name and phone]'), ('Rules of the house', '[Quiet hours, alcohol, pets, smoking]')])
P('We cannot wait to welcome you. Reply to this message with any last questions.', i=True); BR()
# 9 Notes
H('Notes for the Host'); BL(['This pack is a set of editable templates. It is not legal or medical advice.', 'Laws about contracts, waivers, refunds and data protection differ by country and state. Have a qualified professional review it before use.', 'Fill in or delete every square bracket before sending. Search the document for "[" to check.', 'Keep guest forms in a safe place and delete them when you no longer need them.', 'All example amounts and periods are placeholders, not recommendations.'])
d.save(sys.argv[1]); print('saved')
