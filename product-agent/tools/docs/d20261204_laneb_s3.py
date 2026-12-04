# Lane B S3 docx builder (2026-12-04): B08 Returns, Warranty and Genuine-Product Policy Pack. usage: python3 d20261203_laneb_s3.py OUTDIR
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

# ================= B08 Returns, Warranty and Genuine-Product Policy Pack =================
def b08():
    D = Doc('Returns, Warranty and Genuine-Product Policy Pack', '2f5d8a')
    D.page('1. Shop Return Policy', 'Print and post at the counter. Replace the [bracketed] parts with your own rules.')
    D.p('We want you to be happy with what you buy. Please read how returns work at [Shop name].')
    D.table([['Situation', 'What we do'], ['Defect (it does not work or stops working as it should)', 'Bring the product, the original packaging if you have it, and your receipt within [warranty period]. We test it and replace it, repair it or send it to our supplier for a claim.'], ['Change of mind (wrong model, did not like it)', 'Exchange or store credit within [7] days if the product is unopened, unused and in its original packaging, with the receipt. [No cash refunds / cash refund allowed]'], ['Not returnable', '[Opened earphones and headsets (hygiene), applied screen protectors, custom-printed cases, SIM and memory cards, clearance items marked final sale]']])
    D.h('To return anything we need')
    D.bullets(['Your receipt or proof of purchase (a message or screenshot from us also works)', 'The product with all accessories and, for change of mind, the original box', 'The product must be free of damage we did not cause'])
    D.p('If we cannot agree at the counter, [Owner name] will review it within [2] working days.')
    D.page('2. Warranty Terms and Exclusions', 'Describe only the warranty you really offer and can claim from your supplier.')
    D.p('Warranty period: [number] [days / months] from the date of purchase, for manufacturing defects only. Warranty is for the original buyer with proof of purchase.')
    D.h('Covered')
    D.bullets(['Product stops working under normal use because of a manufacturing fault', 'Charging or data faults that are not caused by damage', 'Defects present when the product was sold'])
    D.h('Not covered')
    D.bullets(['Physical damage: cracks, bends, broken ports, dents', 'Liquid damage, including moisture and humidity marks', 'Use with unofficial, uncertified or damaged chargers and cables', 'Burn marks or electrical damage from power surges', 'Products opened, repaired or modified by anyone other than us', 'Normal wear (scratches, fading, frayed cable ends)', '[Battery capacity falling over time unless below the level stated by the manufacturer]', '[Add your own exclusions]'])
    D.p('Replacement items carry the remaining warranty period of the original product, or [number] days, whichever is longer. [Edit to match your supplier terms.]')
    D.page('3. Genuine-Product Notice', 'Be accurate. Only claim what your supplier invoice and the packaging support.')
    D.p('At [Shop name] we label the products we sell so you know what you are buying.')
    D.table([['Label', 'Meaning', 'Our products in this group'], ['Original', 'Made or supplied by the brand named on the box, bought from [authorized distributor / supplier name].', '[list or describe]'], ['Compatible / OEM-style', 'Made by another maker to fit your device. Not made by the device brand.', '[list or describe]'], ['Generic', 'Unbranded or lower-cost product, sold without a brand claim.', '[list or describe]']])
    D.bullets(['Ask our staff to show the packaging, serial or batch number, and any brand verification code or label the brand provides.', 'We do not sell products described as original unless we can show where they came from.', 'If you believe a product is not what we described, bring it back with the receipt and we will review it and make it right.'])
    D.page('4. Counter Script (English and Roman Urdu)', 'Short, polite answers so every staff member says the same thing.')
    D.table([['Customer says', 'English reply', 'Roman Urdu reply'],
      ['The charger stopped working.', 'Sorry about that. May I see the charger and your receipt? We will test it and, if it is a defect, replace it under warranty.', 'Maazrat. Charger aur receipt dikha dein, hum test kar ke, agar defect hai, to warranty mein badal dein ge.'],
      ['It does not fit my phone, I want my money back.', 'We can exchange it or give store credit if it is unopened with the receipt within [7] days.', 'Agar packing khuli nahi aur receipt hai, [7] din ke andar exchange ya store credit mil sakta hai.'],
      ['I dropped it in water.', 'I am sorry. Liquid damage is not covered by the warranty, but I can show you what we can do to help.', 'Afsos hai. Paani se kharabi warranty mein shamil nahi, lekin hum aap ki madad ka koi aur raasta bata sakte hain.'],
      ['I lost the receipt.', 'We can look it up by phone number or date if you bought it here. [Edit to your rule.]', 'Agar yahin se khareeda hai to phone number ya tareekh se hum record dekh lete hain.'],
      ['Is this original?', 'This one is labeled [Original / Compatible]. I can show you the packaging and the supplier details.', 'Yeh [Original / Compatible] hai. Main packing aur supplier ki maloomat dikha sakta hoon.']])
    D.page('5. Warranty Claim Form', 'One form per claim. Keep a copy with the product.')
    D.form(['Claim no. / date received', 'Customer name and phone', 'Product (brand, model)', 'Serial / IMEI / batch no.', 'Date of purchase and receipt no.', 'Problem described by customer', 'Condition checked at counter (damage, liquid marks, accessories included)', 'Tested in shop (result)', 'Decision', 'Replacement / repair given (date)', 'Sent to supplier? (name, date, reference)', 'Staff name'], tall=('Problem described by customer', 'Condition checked at counter (damage, liquid marks, accessories included)'))
    D.p('Customer signature: ' + BL + '   Date: ' + BL)
    D.page('6. Supplier Claim Log', 'Record every defective item you send back, so credits are not lost.')
    D.grid(['Date sent', 'Supplier', 'Product / serial', 'Fault', 'Claim ref.', 'Outcome', 'Credit / replacement received'], 12)
    D.page('7. Receipt Footer Text', 'Paste the version you want at the bottom of your receipt or invoice.')
    D.h('English')
    D.p('Defective items: warranty [period] with this receipt. Change of mind: exchange within [7] days, unopened, original box. No returns on [excluded items]. Damage from drops, liquid or unofficial chargers not covered. Keep this receipt.')
    D.h('Roman Urdu')
    D.p('Kharab maal: is receipt par [muddat] warranty. Pasand na aaye to [7] din mein exchange, packing band aur original box ke sath. [Mustasna cheezon] ki wapsi nahi. Girne, paani ya ghair-asli charger se hone wali kharabi warranty mein shamil nahi. Receipt sambhal kar rakhein.')
    D.h('One-line version')
    D.p('Warranty [period] on defects | Exchange [7] days unopened | Keep receipt')
    D.page('8. Please Read: Notes', None)
    D.p('These templates are shop admin documents to adapt, drafted from the way manufacturers and retailers commonly write theirs. They are not legal advice.')
    D.p('Consumer protection and warranty rules differ by country, province and city, and some rights cannot be limited by a shop policy. Check your local rules and have the final wording reviewed by a qualified person before you post it.')
    D.p('Only promise what you can deliver: match your warranty to what your suppliers give you, keep supplier invoices, and describe products honestly as original, compatible or generic.')
    D.save('Returns-Warranty-and-Genuine-Product-Policy-Pack.docx')

os.makedirs(OUT, exist_ok=True)
b08()
print('ok')
