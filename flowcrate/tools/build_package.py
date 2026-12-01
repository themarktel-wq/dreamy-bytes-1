"""Assemble everything into dist/Flowcrate-Complete-Setup/ and a single zip."""
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(HERE)), "tools"))
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from catalog import PRODUCTS, BUNDLE, CATEGORIES, BRAND

ROOT = os.path.dirname(HERE)
B = os.path.join(ROOT, "build")
DIST = os.path.join(ROOT, "dist", "Flowcrate-Complete-Setup")
SCR = os.environ.get("FC_TMP", os.path.join(ROOT, "build", "_tmp"))

TABS = {
    "Inbox Log": ["Time", "From", "Subject", "Category", "Priority", "Summary", "Draft created"],
    "Knowledge": ["Type", "Item", "Details", "Price"],
    "Chats": ["Time", "Phone", "Name", "Customer message", "AI reply", "Needs human", "Order confirmed", "Order summary"],
    "FAQ": ["Question", "Answer"],
    "Chatbot Leads": ["Time", "Name", "Phone", "Email", "Last message"],
    "Tickets": ["Ticket ID", "Time", "Name", "Email", "Order number", "Message", "Category", "Priority", "Sentiment", "Summary", "Status"],
    "Inbound Leads": ["Time", "Name", "Email", "Company", "Website", "Budget", "Need", "Score", "Tier", "Reason", "Next step", "Status"],
    "Leads": ["ID", "Business", "Website", "Email", "Notes", "Status", "Personal line", "Subject", "Follow-up day 3", "Follow-up day 7", "Follow-up 1 date", "Follow-up 2 date"],
    "About Me": ["Section", "Item", "Details"],
    "Proposal Tracker": ["Date", "Platform", "Score", "Client goal", "Red flags", "Proposal", "Portfolio to attach", "Screening answers", "Job post", "Reply", "Hired"],
    "Content Calendar": ["Day", "Date", "Pillar", "Format", "Headline", "Subtext", "Highlight", "CTA", "Caption", "Hashtags", "Reel idea", "Status"],
    "Blog Topics": ["ID", "Topic", "Keyword", "Status", "Title", "Meta description", "Draft link"],
    "Repurposed": ["Date", "Source", "X thread", "LinkedIn", "Instagram", "Newsletter", "Video script"],
    "Reels": ["ID", "Topic", "Status", "Hook", "Script", "On-screen text", "Caption", "Hashtags", "Voice file"],
    "SEO Briefs": ["Date", "Seed", "Cluster", "Intent", "Primary keyword", "Secondary keywords", "Title", "Angle", "Outline", "FAQs", "Internal links", "Status"],
    "Ad Ideas": ["Date", "Product", "Ad name", "Angle", "Core message", "Format", "Hook 1", "Hook 2", "Hook 3", "Image headline", "Primary text", "Image prompt", "Status"],
    "Reviews": ["ID", "Platform", "Customer", "Rating", "Review", "Status", "Sentiment", "Issue tag", "Suggested reply"],
    "Products": ["SKU", "Product type", "Brand", "Material", "Size", "Colours", "Price", "Photo URL", "Status", "Title", "Highlights", "Description", "Specs", "Keywords"],
    "Translations": ["ID", "Context", "Source text", "Status", "Spanish", "French", "German", "Portuguese", "Arabic"],
    "Expenses": ["Added", "Date", "Vendor", "Invoice #", "Currency", "Subtotal", "Tax", "Total", "Category", "Items", "File"],
    "Invoices": ["Invoice No", "Date", "Customer", "Email", "Phone", "Item", "Qty", "Unit price", "Delivery", "Total", "Payment method", "Status"],
    "KPIs": ["Week", "Revenue", "Orders", "Ad spend", "Leads", "Website visitors", "Notes"],
    "Competitors": ["ID", "Name", "URL", "Notes", "Last snapshot", "Last checked", "Last change"],
    "Candidates": ["Date", "Role", "Candidate", "Email", "Score", "Recommendation", "Must-haves met", "Missing", "Strengths", "Red flags", "Interview questions", "CV", "Status"],
}
SAMPLES = {
    "Knowledge": [["Product", "Linen shirt", "Sizes S–XL · 3 colours", 49], ["Policy", "Shipping", "3–5 business days · free over $75", ""], ["Policy", "Returns", "30-day returns, unworn with tags", ""]],
    "FAQ": [["How long is shipping?", "3–5 business days. Free over $75."], ["Can I return an item?", "Yes, within 30 days if unworn with tags."]],
    "Leads": [["L1", "Example Cafe", "example.com", "hello@example.com", "No Reels in 30 days", "New"]],
    "About Me": [["Profile", "Role", "Shopify developer, 6 years"], ["Case study", "Store speed", "Cut load time from 6s to 1.8s; conversion +22%"], ["Rates", "Hourly", "$60/hour"]],
    "Blog Topics": [["B1", "How to automate invoicing for a small business", "invoice automation", "Ready"]],
    "Reels": [["R1", "3 free AI tools every student should use", "Ready"]],
    "Reviews": [["V1", "Google", "Sam", 2, "Delivery took two weeks", "New"]],
    "Products": [["SKU-001", "Kitchen organiser rack", "HomeCo", "Stainless steel", "3-tier, 40×25×60 cm", "Silver", 39, "https://", "To-do"]],
    "Translations": [["X1", "Product page", "Hello {name}, your order has shipped!", "New"]],
    "KPIs": [["2026-W46", 12400, 210, 1800, 95, 8400, ""], ["2026-W47", 13900, 236, 2100, 110, 9100, "Black Friday teaser"]],
    "Competitors": [["C1", "Competitor pricing", "https://example.com/pricing", "Track plan changes"]],
}


def sheets(path):
    wb = Workbook(); st = wb.active; st.title = "START HERE"
    st["A1"] = "Flowcrate — Google Sheets template"; st["A1"].font = Font(bold=True, size=16, color="7B61FF")
    lines = ["1. Upload to Google Drive → Open with Google Sheets → File → Save as Google Sheets.", "2. Keep tab names and header rows exactly as they are.",
             "3. In each workflow's Google Sheets node choose this spreadsheet and the tab named on the node.", ""] + \
            [f"   {p['id']:02d}  {p['name']}" for p in PRODUCTS]
    for i, l in enumerate(lines, 3):
        st.cell(row=i, column=1, value=l)
    st.column_dimensions["A"].width = 100
    for tab, cols in TABS.items():
        ws = wb.create_sheet(tab[:31])
        for j, c in enumerate(cols, 1):
            cell = ws.cell(row=1, column=j, value=c); cell.font = Font(bold=True, color="FFFFFF"); cell.fill = PatternFill("solid", fgColor="0B0C10")
            ws.column_dimensions[cell.column_letter].width = max(14, min(40, len(c) + 6))
        for i, r in enumerate(SAMPLES.get(tab, []), 2):
            for j, v in enumerate(r, 1):
                ws.cell(row=i, column=j, value=v)
        ws.freeze_panes = "A2"
    wb.save(path)


def md_to_pdf(md, out, title):
    os.makedirs(SCR, exist_ok=True)
    html = subprocess.run(["pandoc", "-f", "gfm", "-t", "html"], input=md, capture_output=True, text=True, check=True).stdout
    page = f"""<!doctype html><html><head><meta charset="utf-8"><title>{title}</title>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@700&family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<style>body{{font-family:Inter,Arial,sans-serif;font-size:10.5pt;line-height:1.55;color:#0B0C10}}h1,h2,h3{{font-family:'Space Grotesk';letter-spacing:-.02em}}
h1{{font-size:26pt;border-bottom:5px solid #D7FF3A;padding-bottom:6pt}}h2{{margin-top:18pt;font-size:16pt}}table{{border-collapse:collapse;width:100%;font-size:9pt;margin:8pt 0}}
th{{background:#0B0C10;color:#fff;text-align:left;padding:5pt}}td{{border-bottom:1px solid #E2E0D8;padding:5pt;vertical-align:top}}code{{background:#EEEBFF;padding:1px 4px;border-radius:4px}}
blockquote{{background:#F4F1FF;border-left:4px solid #7B61FF;margin:8pt 0;padding:8pt 12pt}}.bar{{color:#6A6D76;font-size:9pt;margin-bottom:14pt}}</style></head>
<body><div class="bar"><b>flowcrate</b> · {BRAND['domain']}</div>{html}</body></html>"""
    src = os.path.join(SCR, os.path.basename(out) + ".html"); open(src, "w", encoding="utf-8").write(page)
    js = os.path.join(SCR, "pdf.js")
    open(js, "w").write("""const { chromium } = require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.argv[2],{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:process.argv[3],format:'A4',printBackground:true,margin:{top:'15mm',bottom:'15mm',left:'14mm',right:'14mm'}});await b.close();})();""")
    subprocess.run(["node", js, src, out], check=True)


def main():
    shutil.rmtree(os.path.join(ROOT, "dist"), ignore_errors=True)
    d = lambda *a: os.path.join(DIST, *a)
    os.makedirs(d("01-Products-AI-Workflows"))
    for f in sorted(os.listdir(os.path.join(B, "workflows"))):
        shutil.copy(os.path.join(B, "workflows", f), d("01-Products-AI-Workflows", f))
    sheets(d("01-Products-AI-Workflows", "Flowcrate-Sheets-Template.xlsx"))
    import n8n_package as old
    widget = old.WIDGET.replace("Skillstack AI chat widget", "Flowcrate AI chat widget").replace("open workflow 30", "open workflow 03").replace(
        "Assalam o Alaikum! 👋 How can we help you today?", "Hi! 👋 How can we help you today?")
    open(d("01-Products-AI-Workflows", "03-chat-widget.html"), "w").write(widget)
    gs = open(os.path.join(os.path.dirname(ROOT), "ai-workflows", "33-invoice-apps-script.gs")).read().replace("Skillstack", "Flowcrate").replace("alternative to n8n workflow 33", "bonus for workflow 20").replace("Shukriya", "Thank you")
    open(d("01-Products-AI-Workflows", "20-invoice-pdf-apps-script.gs"), "w").write(gs)
    shutil.copytree(os.path.join(B, "website"), d("02-Website"))
    shutil.copy(os.path.join(B, "brand", "banners", "og-website-1200x630.png"), d("02-Website", "assets", "og.png"))
    os.makedirs(d("03-Logo-and-Banners"))
    shutil.copytree(os.path.join(B, "brand", "logo"), d("03-Logo-and-Banners", "logo"))
    shutil.copytree(os.path.join(B, "brand", "banners"), d("03-Logo-and-Banners", "banners"))
    shutil.copytree(os.path.join(B, "brand", "covers"), d("04-Product-Covers"))
    shutil.copytree(os.path.join(B, "brand", "posts"), d("05-Social-Posts"))
    shutil.copytree(os.path.join(B, "brand", "ads"), d("06-Ad-Creatives"))
    if os.path.isdir(os.path.join(B, "video")):
        shutil.copytree(os.path.join(B, "video"), d("07-Website-Videos"))
    from docs_text import START, SETUP, POSTS, ADS
    md_to_pdf(START, d("00-START-HERE.pdf"), "Flowcrate — Start here")
    md_to_pdf(SETUP, d("01-Products-AI-Workflows", "00-SETUP-GUIDE.pdf"), "Flowcrate — Setup guide")
    md_to_pdf(POSTS, d("05-Social-Posts", "Captions-and-Posting-Plan.pdf"), "Flowcrate — Captions & posting plan")
    open(d("05-Social-Posts", "Captions.txt"), "w").write(POSTS)
    md_to_pdf(ADS, d("06-Ad-Creatives", "Ad-Copy.pdf"), "Flowcrate — Ad copy")
    open(d("06-Ad-Creatives", "Ad-Copy.txt"), "w").write(ADS)
    shutil.rmtree(SCR, ignore_errors=True)
    shutil.make_archive(os.path.join(ROOT, "dist", "Flowcrate-Complete-Setup"), "zip", os.path.join(ROOT, "dist"), "Flowcrate-Complete-Setup")
    print("zip:", round(os.path.getsize(os.path.join(ROOT, "dist", "Flowcrate-Complete-Setup.zip")) / 1e6, 1), "MB")


if __name__ == "__main__":
    main()
