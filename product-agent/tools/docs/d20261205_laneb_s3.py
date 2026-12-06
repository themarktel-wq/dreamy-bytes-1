# Lane B S3 docx builder (2026-12-05): B08 Client Onboarding Pack for Ad Managers, B09 Website Design Agreement Pack. usage: python3 d20261203_laneb_s3.py OUTDIR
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

# ================= B08 Client Onboarding and Expectations Pack for Ad Managers =================
def b08():
    D = Doc('Client Onboarding and Expectations Pack for Ad Managers', '2f6f8f')
    D.page('1. Discovery Questionnaire', 'Send before the kickoff call or fill in together. Honest answers here save arguments in week 3.')
    D.h('Business and offer')
    D.form(['Business name, website, your role', 'What do you sell? Best-selling product or service', 'Average order value or deal size', 'Gross margin (roughly) and break-even cost per sale', 'Current monthly revenue and typical customer lifetime value', 'Who is your ideal customer? Where do they live?'], tall=())
    D.h('Goals, budget and history')
    D.form(['Main goal for the next 90 days (leads, sales, calls, installs)', 'Monthly ad budget you can commit (separate from my fee)', 'Which platforms have you used? Results and spend so far', 'What worked, what did not, and why do you think so', 'Who approves creative and who can answer questions within 1 business day'], tall=('What worked, what did not, and why do you think so',))
    D.h('Readiness')
    D.form(['Landing page or store ready? Loads fast on mobile? (Y / N)', 'Conversion tracking in place (pixel, conversions API, Google tag)? (Y / N / not sure)', 'Enough creative (images, videos, testimonials) to start? (Y / N)', 'Follow-up process for leads (who calls, how fast)'])
    D.page('2. Fit and Vetting Scorecard', 'Score each line 0 (poor), 1 (partly) or 2 (good) after the discovery call. Decide before you take the money.')
    D.table([['Criterion', 'Score 0-2', 'Notes'], ['Margins can support paid ads (break-even cost per sale is realistic)', '', ''], ['Budget is enough to learn from (can afford a test period)', '', ''], ['Offer is clear and competitive', '', ''], ['Landing page or store converts visitors', '', ''], ['Tracking exists or can be set up before launch', '', ''], ['Client understands results take time and testing', '', ''], ['Client will give access, creative and quick approvals', '', ''], ['Goals are measurable and not "go viral"', '', ''], ['Payment method is ready and can fund ad spend', '', ''], ['Gut feeling about working together', '', '']])
    D.p('Total: ______ / 20.    Suggested reading (adjust to your own standards): 16 or more = good fit; 11 to 15 = fix the gaps first, or start with a smaller scope; 10 or fewer = decline or start with a paid audit only.')
    D.p('Decision:  [ ] Accept   [ ] Accept after fixes: ' + BL + '   [ ] Decline')
    D.page('3. Access Checklist', 'Ask for the least access you need. Prefer partner or manager access over passwords. Never ask the client to send passwords by chat.')
    D.table([['Item', 'Requested', 'Received', 'Notes'], ['Meta Business Manager: partner access to the ad account, page and pixel', '', '', ''], ['Ad account created and verified (business verification if needed)', '', '', ''], ['Pixel and Conversions API set up and tested', '', '', ''], ['Domain verification (and aggregated event priorities if used)', '', '', ''], ['Payment method added by the client, plus a BACKUP payment method', '', '', ''], ['Google Ads: manager account link, standard access (read-only first if you prefer)', '', '', ''], ['Google Analytics and Tag Manager access', '', '', ''], ['Store or CRM access to check orders and lead quality (read-only)', '', '', ''], ['Brand assets: logos, product photos, videos, testimonials', '', '', ''], ['Legal basics for ads: privacy policy, return policy, claims you may use', '', '', '']])
    D.page('4. Expectations Letter', 'Edit and send after the kickoff call. Keep a signed copy.')
    for t in ['[Date]', 'Dear [Client name],', 'Thank you for choosing [Your name / business] to manage your ads. So that we start well, here is how the first weeks usually work.', 'Launch is not maturity. A new campaign starts in a learning phase. The first [7 to 14] days are for gathering data, not for judging results. Results usually improve as the platform learns and as we test creative and audiences, but I cannot promise a specific result or timeline.', 'What we judge, and when: week 1: tracking works and ads are approved and spending. Weeks 2 to 3: early signals (click-through rate, cost per click, cost per lead). Weeks 4 to 6: cost per sale or lead against your break-even number. We will adjust, not panic, between those dates.', 'Return on ad spend depends on your margins, your offer, your website and how fast you follow up. Ads can bring visitors; the rest of the funnel turns them into customers.', 'What I need from you: access as listed, creative and approvals within [2] business days, quick feedback on lead quality, and a working payment method with a backup.', 'Ad spend is paid by you directly to the platform, separate from my fee of [amount].', 'Please sign below to show you have read and understood this letter.', 'Client: ' + BL + '   Date: ' + BL, 'Ad manager: ' + BL + '   Date: ' + BL]: D.p(t)
    D.page('5. 30-Day Plan and Review Calendar', 'Adjust the dates to your own start day.')
    D.table([['When', 'What happens', 'Done'], ['Days 1-3', 'Kickoff call, access received, tracking audit, goals and break-even number agreed', ''], ['Days 4-7', 'Creative and copy approved, campaign structure built, test plan written, launch', ''], ['Days 8-14', 'Learning phase: check delivery and spend daily, no big changes; first quick report', ''], ['Days 15-21', 'First creative and audience tests read against the success metric agreed before launch', ''], ['Days 22-30', 'Optimise winners, pause losers, month-1 review call, plan for month 2', '']])
    D.h('Review calendar')
    D.grid(['Date', 'Meeting / report', 'Who attends', 'Agenda or notes'], 6)
    D.page('6. Reporting Cadence Agreement', 'Agree how and when you report, so nobody is surprised.')
    D.form(['Quick check-in (day and channel)', 'Weekly report (day, format, link)', 'Monthly review call (date, length)', 'Metrics in every report (spend, results, cost per result, return on ad spend, lead quality)', 'Who receives reports', 'Response time for urgent issues (e.g. ads disapproved, spend spike)', 'How decisions on budget changes are made'])
    D.p('Client: ' + BL + '   Ad manager: ' + BL + '   Date: ' + BL)
    D.page('7. Payment and Billing Notes', 'Failed payments pause ads. Settle this before launch.')
    D.bullets(['Ad spend is charged by the ad platform to the client payment method. Confirm who funds it: [client card / company account / prepaid balance].', 'Add a BACKUP payment method to every ad account. Check expiry dates and spending limits before launch and monthly.', 'Currency and cross-border billing: confirm the account currency, whether the card supports international or online ad charges, and any bank limits. Platforms may charge in the account currency and add fees or taxes depending on the country.', 'My fee: [amount], billed [monthly in advance / on the 1st], paid by [method]. Late payment: [terms].', 'Tax: check your local rules for invoices, withholding and sales tax on services. Keep copies of platform invoices for the client.', 'If a payment fails: the ad manager tells the client the same day and the client fixes it within [1] business day.'])
    D.page('8. Please Read: Notes', None)
    D.p('These are administrative templates for freelance ad managers, based on common onboarding practice. They are not legal, financial or tax advice, and they do not guarantee results.')
    D.p('Platform rules, account requirements and payment options change often and differ by country. Check the current rules of each ad platform and your local requirements, and have important documents reviewed by a qualified person.')
    D.save('Client-Onboarding-and-Expectations-Pack-for-Ad-Managers.docx')

# ================= B09 Website Design Agreement and Revision Rules Pack =================
def b09():
    D = Doc('Website Design Agreement and Revision Rules Pack', '5a3d8a')
    D.page('Please Read First', 'Notes before you use this pack')
    D.p('These are plain-language starting templates for freelance web designers, drafted from patterns found in public sample contracts. They are not legal advice. Contract and consumer law, intellectual property rules and tax differ by country and state. Have a local lawyer review your final agreement before you use it.')
    D.p('Replace every [bracketed field]. Delete what does not apply. The numbers (two revision rounds, five business days, 50% deposit) are examples that you should set to match how you really work.')
    D.page('1. Website Design Agreement', 'Between [Designer name / business] ("Designer") and [Client name / company] ("Client"). Date: [date].')
    D.numbered(['Project. Designer will design and build [a website] for Client as described in the Scope (section 2).', 'Fees. The total fee is [amount], paid in milestones as set out in section 3. Fees are in [currency] and exclude taxes unless stated.', 'Term. Work begins on [start date] after the deposit is received and the Client supplies the items in section 6. Target launch date: [date], subject to the timeline clause in section 6.', 'Independent contractor. Designer works as an independent contractor, chooses how and when to do the work, and uses their own tools.', 'Communication. Designer will reply to messages within [2] business days. Primary contact: [name, email].', 'Confidentiality. Each party will keep the other\'s non-public information private and use it only for this project.', 'Entire agreement. This agreement and its schedules are the whole agreement. Changes must be in writing and agreed by both parties (see change requests, section 5).'])
    D.page('2. Scope and Deliverables', 'List what is included. Anything not listed is a change request.')
    D.table([['Item', 'Included (describe)', 'Notes'], ['Pages', '[Home, About, Services, Contact, ... number of pages]', ''], ['Design', '[desktop and mobile layouts; style guide]', ''], ['Features', '[contact form, blog, gallery, booking, e-commerce]', ''], ['Integrations', '[email list, analytics, payment, social]', ''], ['Content', '[who writes copy; who supplies images; stock images included?]', ''], ['SEO basics', '[page titles, descriptions, speed, redirects]', ''], ['Training', '[a [60]-minute handover call and short guide]', ''], ['Not included', '[logo design, copywriting, photography, ongoing maintenance, ...]', '']])
    D.page('3. Milestone Schedule and Payments', 'Payment is tied to milestones, not to the launch date.')
    D.table([['Milestone', 'What the Client receives', 'Target date', 'Payment due'], ['Deposit', 'Project start and schedule reserved', '[date]', '[50%] on signing (non-refundable once work begins)'], ['1. Wireframes', 'Page structure and layout for approval', '[date]', '[ ]'], ['2. Design', 'Visual design of key pages for approval', '[date]', '[ ]'], ['3. Build', 'Working site on a staging link for review', '[date]', '[ ]'], ['4. Launch', 'Site goes live after final payment', '[date]', '[balance] before launch']])
    D.p('Late payments: invoices are due within [7] days. [Work may pause / a late fee of ... applies] if payment is more than [7] days late. The site is not launched until all fees are paid.')
    D.page('4. Revision Rules', 'Clear rules for feedback keep projects finishing on time.')
    D.p('Each milestone includes [two (2)] rounds of revisions. A round is one consolidated list of feedback sent together. Feedback sent in pieces counts as separate rounds unless Designer agrees otherwise. Revisions beyond the included rounds, or changes to something already approved, are change requests (section 5).')
    D.table([['Minor change (included in a round)', 'Major change (change request)'], ['Text edits, spelling fixes', 'New pages or new sections not in the Scope'], ['Swapping an image', 'Redesigning an approved layout or style'], ['Small colour, font or spacing tweaks', 'New features or integrations'], ['Moving an element within a page', 'Changing the sitemap or structure after wireframes are approved'], ['Link and button label fixes', 'Re-doing work because earlier feedback changed']])
    D.p('Approval. When Client approves a milestone in writing (email is fine) that milestone is final. If Client sends no feedback within [5] business days, the milestone is treated as approved and work continues.')
    D.page('5. Change Request Form and Pricing', 'Use one form per change. Work starts after the form is approved.')
    D.p('Pricing for changes: [hourly rate of ___] or a flat quote given on the form. Designer will say if a change affects the launch date.')
    D.form(['Change request no. / date', 'Requested by', 'Description of the change', 'Why it is outside the Scope or revision rounds', 'Estimated time and price', 'Effect on launch date and milestones', 'Approved by Client (name, date)'], tall=('Description of the change',))
    D.p('Client signature: ' + BL + '   Date: ' + BL)
    D.page('6. Client Responsibilities and Timeline', 'Delays by the client move the schedule, not the payment dates for completed milestones.')
    D.bullets(['Content and assets (text, images, logos, logins) by [date]. If the content is late, the launch date moves by the same number of days.', 'Feedback within [5] business days of each request. Each late day moves the launch date by one day.', 'One decision-maker: [name] gives final approvals for the Client.', 'Client confirms they have the right to use all text, images and materials they provide.', 'If the project is paused for more than [30] days because of the Client, Designer may reschedule the work to the next available slot and invoice completed milestones.'])
    D.p('Timeline-adjust clause: The target dates in section 3 assume the Client meets the dates in this section. If the Client is late, Designer will tell the Client in writing and the dates move by the length of the delay, plus up to [5] business days to fit the project back into Designer schedule.')
    D.page('7. Ownership and Licences', None)
    D.numbered(['Ownership transfers after final payment. Upon receipt of all fees, Designer assigns to Client the rights in the final website design and custom code created for the Client. Until then Designer keeps all rights.', 'Designer keeps their tools and reusable components. Designer may reuse general know-how, templates and code that is not specific to the Client.', 'Third-party items (themes, plugins, fonts, stock images) stay under their own licences. Licence costs are in section 8.', 'Portfolio. Designer may show the finished website in their portfolio unless Client objects in writing: [ ] Yes  [ ] No.'])
    D.page('8. Hosting, Domain and Third-Party Costs; Support', None)
    D.table([['Cost', 'Who pays', 'Amount / notes'], ['Domain name', '[Client]', ''], ['Hosting', '[Client]', ''], ['Premium themes, plugins, fonts', '[Client / included]', ''], ['Stock images', '[Client / included]', ''], ['Email, forms or booking subscriptions', '[Client]', '']])
    D.p('Third-party costs are billed to Client at cost [plus ___%] unless Client pays the provider directly. Accounts (domain, hosting) should be in Client name; Designer is given access for the project.')
    D.h('Support period')
    D.p('After launch, Designer will fix defects in the delivered work for [30] days at no extra charge. Changes, new features, content updates and training after that are billed at [rate]. Ongoing maintenance, backups and updates: [not included / optional care plan at ___ per month].')
    D.page('9. Termination, Liability and General', None)
    D.numbered(['Termination. Either party may end the agreement with [14] days written notice. Client pays for all completed work and milestones started, and the deposit is not refunded once work has begun.', 'If Client does not respond for more than [30] days, Designer may treat the project as ended and invoice completed work.', 'Limit of liability. Designer total liability is limited to the fees paid under this agreement, to the extent the law allows. [Have a lawyer review this clause.]', 'No guarantee of results. Designer does not guarantee search rankings, traffic, sales or leads.', 'Disputes. The parties will first try to resolve any dispute by discussion within [14] days. Governing law: [state / country].'])
    D.page('10. Acceptance and Launch Sign-Off', 'Signed when the site is ready to go live.')
    D.table([['Checklist', 'Client OK'], ['All pages and features in the Scope are delivered', ''], ['Text, images and links reviewed', ''], ['Works on phone, tablet and desktop', ''], ['Forms tested and emails arrive', ''], ['Final payment made', '']])
    D.p('Client confirms the website is complete and approves launch.')
    D.p('Client signature: ' + BL + '   Date: ' + BL)
    D.p('Designer signature: ' + BL + '   Date: ' + BL)
    D.save('Website-Design-Agreement-and-Revision-Rules-Pack.docx')

os.makedirs(OUT, exist_ok=True)
b08(); b09()
print('ok')
