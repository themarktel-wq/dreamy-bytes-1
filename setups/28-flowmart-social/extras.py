"""Logo pack, profile/banners/highlights, strategy PDF and calendar XLSX."""
import os
import subprocess
from html import escape

import brand as B
import content as C
import gen as G

OUT = G.OUT
LG = os.path.join(OUT, "01-Logo-and-Profile")


def page(inner, W, H, bg="transparent"):
    return (f'<!doctype html><html><head><meta charset="utf-8">{B.FONTS}<style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:{W}px;height:{H}px;background:{bg};overflow:hidden}}'
            f'body{{display:grid;place-items:center;font-family:Inter}}</style></head><body>{inner}</body></html>')


def dark_bg():
    return f"radial-gradient(60% 60% at 85% 0%,rgba(124,58,237,.45),transparent 70%),radial-gradient(50% 50% at 0% 100%,rgba(109,40,217,.35),transparent 70%),{B.BLACK}"


def stacked(px=70, dark=True):
    c = "rgba(255,255,255,.75)" if dark else B.INK
    return (f'<div style="display:flex;flex-direction:column;align-items:center;gap:{px*.35:.0f}px">{B.mark(int(px*4.2), "st")}{B.wordmark(px, dark)}'
            f'<div style="display:flex;align-items:center;gap:{px*.25:.0f}px;font-family:Poppins;font-weight:600;font-size:{px*.26:.0f}px;letter-spacing:.32em;color:{c}">'
            f'<span style="width:{px*.7:.0f}px;height:2px;background:{c}"></span>DIGITAL PRODUCTS STORE<span style="width:{px*.7:.0f}px;height:2px;background:{c}"></span></div></div>')


def banner(W, H):
    s = H / 500
    chips = "".join(f'<span style="padding:{12*s:.0f}px {20*s:.0f}px;border-radius:999px;background:rgba(167,139,250,.14);border:1px solid rgba(255,255,255,.12);color:{B.P4};font-family:Poppins;font-weight:600;font-size:{19*s:.0f}px;white-space:nowrap">{x}</span>'
                    for x in ["Leads", "Inbox", "Support", "Invoices", "Content"])
    return (f'<div style="width:{W}px;height:{H}px;background:{dark_bg()};display:flex;align-items:center;justify-content:space-between;padding:0 {W*.08:.0f}px;color:#fff;position:relative;overflow:hidden">'
            f'<div style="position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);background-size:{60*s:.0f}px {60*s:.0f}px"></div>'
            f'<div style="position:relative">{B.lockup(int(84*s), int(50*s), True, "bn")}<p style="font-family:Poppins;font-weight:800;font-size:{44*s:.0f}px;letter-spacing:-.03em;line-height:1.1;white-space:nowrap;margin-top:{26*s:.0f}px">AI automation workflows, <span style="background:linear-gradient(92deg,{B.P3},{B.P2});-webkit-background-clip:text;background-clip:text;color:transparent;font-style:italic">ready to plug in.</span></p>'
            f'<div style="display:flex;gap:{10*s:.0f}px;margin-top:{24*s:.0f}px">{chips}</div></div>'
            f'<div style="position:relative;opacity:.95">{B.bag_svg(int(H*.78), "bnb")}</div></div>')


def highlight(label, ic):
    return (f'<div style="width:1080px;height:1920px;background:{dark_bg()};display:grid;place-items:center"><div style="display:flex;flex-direction:column;align-items:center;gap:40px">'
            f'<div style="width:420px;height:420px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(140deg,{B.P3},{B.P1});box-shadow:0 30px 80px -20px rgba(124,58,237,.8)">{B.icon(ic, 200, "#fff", 1.8)}</div>'
            f'<span style="font-family:Poppins;font-weight:700;font-size:64px;color:#fff">{label}</span></div></div>')


def logos():
    J = []
    J.append((page(B.mark(1024, "i1"), 1024, 1024), os.path.join(LG, "flowmart-app-icon-1024.png"), 1024, 1024))
    J.append((page(B.bag_svg(1024, "i2"), 1024, 1024), os.path.join(LG, "flowmart-mark-transparent.png"), 1024, 1024))
    J.append((page(B.lockup(220, 130, True, "i3"), 1400, 340), os.path.join(LG, "flowmart-horizontal-white-transparent.png"), 1400, 340))
    J.append((page(B.lockup(220, 130, False, "i4"), 1400, 340), os.path.join(LG, "flowmart-horizontal-black-transparent.png"), 1400, 340))
    J.append((page(B.lockup(220, 130, True, "i5"), 1600, 600, B.BLACK), os.path.join(LG, "flowmart-horizontal-on-black.png"), 1600, 600))
    J.append((page(stacked(110, True), 1400, 1400, dark_bg()), os.path.join(LG, "flowmart-stacked-on-black.png"), 1400, 1400))
    J.append((page(stacked(110, False), 1400, 1400, "#fff"), os.path.join(LG, "flowmart-stacked-on-white.png"), 1400, 1400))
    pp = f'<div style="width:1080px;height:1080px;background:linear-gradient(150deg,#3B0F7A,#6D28D9 55%,#9D5CF7);display:grid;place-items:center">{B.mark(700, "pp")}</div>'
    J.append((page(pp, 1080, 1080), os.path.join(LG, "profile-picture-1080.png"), 1080, 1080))
    for name, (W, H) in {"linkedin-banner-1584x396": (1584, 396), "x-header-1500x500": (1500, 500), "facebook-cover-1640x624": (1640, 624), "youtube-banner-2560x1440-safe-center": (2560, 1440)}.items():
        inner = banner(W, H) if "youtube" not in name else f'<div style="width:2560px;height:1440px;background:{dark_bg()};display:grid;place-items:center">{banner(1546, 423)}</div>'
        J.append((page(inner, W, H), os.path.join(LG, "banners", name + ".png"), W, H))
    for lab, ic in [("Shop", "cart"), ("Workflows", "bolt"), ("How-to", "doc"), ("FAQ", "chat"), ("New", "ai")]:
        J.append((page(highlight(lab, ic), 1080, 1920), os.path.join(LG, "instagram-highlight-covers", f"highlight-{lab.lower()}.png"), 1080, 1920))
    G.render(J)
    open(os.path.join(LG, "flowmart-app-icon.svg"), "w").write(B.mark(512, "sv"))
    open(os.path.join(LG, "flowmart-mark.svg"), "w").write(B.bag_svg(512, "sv2"))


DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def schedule():
    import datetime as dt
    d0 = dt.date(2027, 1, 4)
    rows = []
    for i, it in enumerate(C.POSTS):
        d = d0 + dt.timedelta(days=i)
        wd = d.weekday()
        time = "8:30 AM ET" if wd < 5 else "11:00 AM ET"
        plat = "Instagram + LinkedIn + Facebook" if it["kind"] not in ("question",) else "Instagram + LinkedIn (poll) + Facebook"
        name = f"day-{i+1:02d}-{it['kind']}" + (f"-{it['p']}" if it.get("p") else "") + ".png"
        pillar = {"hook": "Problem / hook", "product": "Product spotlight", "steps": "Education", "myth": "Objection handling", "flow": "Workflow breakdown", "question": "Engagement",
                  "compare": "Before / after", "checklist": "Education (save-worthy)", "principle": "Brand belief", "tools": "Trust", "faq": "Objection handling", "bundle": "Offer", "recap": "Offer"}[it["kind"]]
        rows.append([i + 1, d.isoformat(), DAYS[wd], time, plat, pillar, name, it["cap"], C.TAGS])
    return rows


def docs():
    import openpyxl
    from openpyxl.styles import Alignment, Font, PatternFill
    rows = schedule()
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "30-Day Calendar"
    hdr = ["Day", "Date", "Weekday", "Post time", "Platforms", "Content pillar", "Image file", "Caption", "Hashtags", "Status"]
    ws.append(hdr)
    for r in rows:
        ws.append(r + ["Scheduled?"])
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="6D28D9")
    for col, w in zip("ABCDEFGHIJ", [6, 12, 9, 12, 30, 22, 34, 80, 50, 12]):
        ws.column_dimensions[col].width = w
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "A2"
    wa = wb.create_sheet("Ad Copy")
    wa.append(["Ad", "Angle", "Files", "Primary text", "Headline", "Description", "CTA button"])
    for i, a in enumerate(C.ADS, 1):
        wa.append([f"Ad {i:02d}", a["angle"], f"ad-{i:02d}-{a['slug']}-[feed-1x1|feed-4x5|story-9x16].png", a["primary"], a["headline"], a["desc"], a["cta"]])
    for c in wa[1]:
        c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="6D28D9")
    for col, w in zip("ABCDEFG", [7, 20, 44, 70, 38, 30, 12]):
        wa.column_dimensions[col].width = w
    for row in wa.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    wb.save(os.path.join(OUT, "Flow-Mart-Content-Calendar.xlsx"))

    # strategy PDF (rendered from HTML)
    cal = "".join(f'<tr><td>{r[0]}</td><td>{r[1]}<br><small>{r[2]} · {r[3]}</small></td><td>{escape(r[5])}</td><td>{escape(r[7].splitlines()[0])}</td></tr>' for r in rows)
    adr = "".join(f'<tr><td>Ad {i:02d}</td><td>{escape(a["angle"])}</td><td>{escape(a["primary"])}<br><b>{escape(a["headline"])}</b> · {escape(a["desc"])} · [{a["cta"]}]</td></tr>' for i, a in enumerate(C.ADS, 1))
    prods = "".join(f'<tr><td>{escape(p["name"])}</td><td>${p["price"]}</td><td>{escape(p["line"])}</td></tr>' for p in C.P.values())
    html = f'''<!doctype html><html><head><meta charset="utf-8">{B.FONTS}<style>
@page{{size:A4;margin:16mm 14mm}}*{{box-sizing:border-box}}body{{font-family:Inter;color:{B.INK};font-size:10.5pt;line-height:1.55}}
h1{{font-family:Poppins;font-weight:800;font-size:34pt;letter-spacing:-.03em;line-height:1.05;margin:0 0 10px}}h2{{font-family:Poppins;font-weight:700;font-size:17pt;margin:26px 0 8px;color:{B.P1};break-after:avoid}}
h3{{font-family:Poppins;font-size:12pt;margin:14px 0 4px}}table{{width:100%;border-collapse:collapse;margin:8px 0;font-size:9pt}}td,th{{border-bottom:1px solid #E4DDFB;padding:6px 8px;text-align:left;vertical-align:top}}th{{background:{B.P1};color:#fff}}
tr{{break-inside:avoid}}.cover{{height:255mm;display:flex;flex-direction:column;justify-content:space-between;background:{dark_bg()};color:#fff;margin:-16mm -14mm 0;padding:22mm 18mm;-webkit-print-color-adjust:exact;print-color-adjust:exact;break-after:page}}
.cover p{{color:{B.MUT};font-size:13pt;max-width:140mm}}.hl{{background:linear-gradient(92deg,{B.P3},{B.P2});-webkit-background-clip:text;background-clip:text;color:transparent;font-style:italic}}
.box{{background:{B.LAV};border-left:4px solid {B.P2};padding:10px 14px;border-radius:6px;margin:10px 0;-webkit-print-color-adjust:exact;print-color-adjust:exact}}small{{color:#6B6680}}.wmm,.hl{{background:none!important;-webkit-text-fill-color:#A78BFA;color:#A78BFA!important}}td:nth-child(2){{white-space:nowrap}}ul{{padding-left:18px}}li{{margin:3px 0}}
.sw{{display:inline-block;width:70px;height:46px;border-radius:8px;margin-right:6px;vertical-align:middle;-webkit-print-color-adjust:exact;print-color-adjust:exact}}</style></head><body>
<div class="cover">{B.lockup(70, 42, True, "pdf")}<div><h1 style="font-size:46pt">Social & Ads Playbook<br><span class="hl">30 days.</span></h1><p>30 posts, 6 ad concepts in 3 sizes, captions, posting schedule, ad copy and targeting for selling AI automation workflows to an international audience.</p></div>
<p style="font-size:10pt">flowmart.co · Brand kit v1</p></div>

<h2>1. What the research says</h2>
<div class="box"><b>Static ads:</b> Motion's 2026 creative benchmarks (578,750 creatives, $1.29B Meta spend) rank <b>offer-first banners</b> and <b>demos</b> as the most reliable spend-capturing formats, with before/after, listicle and us-vs-them close behind — and no single format wins everywhere. Meta reports up to 32% better CPA when campaigns use a diverse mix of formats and messages.</div>
<div class="box"><b>Text-forward wins:</b> clear, readable headlines that state the outcome or offer outperform busy visuals in feed. Every creative in this kit leads with one big headline, one proof element (a real workflow diagram or price) and one CTA.</div>
<div class="box"><b>The workflow market:</b> buyers of n8n templates can't judge quality before buying, and median n8n template prices sit around $39. The things that justify a premium are a setup guide, sample data, error handling and solving one specific, expensive problem. That's why our posts repeatedly show <i>what's inside the kit</i> and <i>exactly what each workflow does</i> — and why an optional paid setup service is a natural upsell.</div>
<p><small>Sources: motionapp.com creative benchmarks 2026 · gethookd.ai static ads 2026 · socialmediatoday.com (Meta creative tips) · community.n8n.io "Do people actually pay for n8n templates" · getly.store n8n templates · community.latenode.com marketplace thread.</small></p>

<h2>2. Brand system</h2>
<p><span class="sw" style="background:{B.BLACK}"></span><span class="sw" style="background:{B.P1}"></span><span class="sw" style="background:{B.P2}"></span><span class="sw" style="background:{B.P3}"></span><span class="sw" style="background:{B.LAV};border:1px solid #ddd"></span></p>
<p><b>Colours:</b> Black {B.BLACK} · Deep violet {B.P1} · Brand purple {B.P2} · Light purple {B.P3} · Lavender {B.LAV}. <b>Fonts:</b> Poppins ExtraBold Italic (logo + highlights), Poppins Bold (headlines), Inter (body). <b>Feed rhythm:</b> dark → light → purple rotation so the grid never looks repetitive.</p>
<p><b>Voice:</b> plain, specific, calm. Show what the workflow does; never promise income or "hours saved"; no reviews until you have real ones. Every customer-facing workflow is described as "drafts first — you approve".</p>

<h2>3. Products featured</h2><table><tr><th>Workflow</th><th>Price</th><th>What it does</th></tr>{prods}<tr><td><b>All-Access Bundle</b></td><td><b>${C.BUNDLE["price"]}</b></td><td>All {C.BUNDLE["count"]} workflows (${C.BUNDLE["total"]} separately) + free updates</td></tr></table>
<p><small>Names and prices are suggestions — change them in content.py to match your store and re-run the generator.</small></p>

<h2>4. Content pillars & weekly rhythm</h2>
<ul><li><b>Mon</b> — product spotlight or hook (sell)</li><li><b>Tue</b> — education: steps / checklists (save + share)</li><li><b>Wed</b> — workflow breakdown or before/after (proof)</li><li><b>Thu</b> — myth vs fact / FAQ (objections)</li><li><b>Fri</b> — offer or product (convert)</li><li><b>Sat–Sun</b> — engagement question or brand belief (reach)</li></ul>
<p><b>Posting times</b> (international, US-weighted): weekdays 8:30 AM ET, weekends 11:00 AM ET. Post the same image to Instagram, LinkedIn and Facebook; on LinkedIn, turn "question" posts into native polls.</p>

<h2>5. 30-day calendar</h2><table><tr><th>#</th><th>Date</th><th>Pillar</th><th>Opening line</th></tr>{cal}</table>
<p><small>Full captions + hashtags for every day are in Flow-Mart-Content-Calendar.xlsx.</small></p>

<h2>6. Ad creatives & copy</h2><table><tr><th>Ad</th><th>Angle</th><th>Copy</th></tr>{adr}</table>
<h3>Campaign setup</h3><ul>
<li><b>Objective:</b> Sales (purchase), Advantage+ placements. Use feed-4x5 for Feed, story-9x16 for Stories/Reels, feed-1x1 as backup.</li>
<li><b>Countries:</b> US, UK, Canada, Australia, Ireland, New Zealand (then test Germany, Netherlands, Nordics in English).</li>
<li><b>Audience:</b> 25–55, broad + interests: n8n, Zapier, Make, automation, small business owners, agency owners, freelancers, RevOps, e-commerce (for the cart workflow).</li>
<li><b>Budget:</b> start $20–40/day split across ads 01, 02 and 06 for 5–7 days; move spend to the lowest cost-per-purchase; add 03–05 as fresh tests weekly.</li>
<li><b>Retargeting:</b> site visitors and 50% video/post engagers → ad 01 (bundle offer).</li>
<li><b>Story safe zone:</b> story creatives keep text out of the top 190px and bottom 250px, where Instagram's interface sits.</li></ul>

<h2>7. Before you post</h2><ul>
<li>Replace flowmart.co and @flowmart if your domain/handle differ (one line in content.py).</li>
<li>Make sure each featured workflow exists in your store at the price shown.</li>
<li>"Free updates" and "Shopify + WooCommerce versions" appear in the copy — keep only if true for your products.</li>
<li>Add real customer reviews only once you have them — none are used here.</li></ul>
</body></html>'''
    f = os.path.join(G.TMP, "playbook.html")
    open(f, "w").write(html)
    js = os.path.join(G.TMP, "pdf.js")
    open(js, "w").write("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://'+process.argv[2],{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.pdf({path:process.argv[3],format:'A4',printBackground:true,margin:{top:'16mm',bottom:'16mm',left:'14mm',right:'14mm'}});await b.close()})()")
    subprocess.run(["node", js, f, os.path.join(OUT, "Flow-Mart-Social-Playbook.pdf")], check=True)
    # captions as plain text too
    with open(os.path.join(OUT, "02-Posts-30-Days", "captions.txt"), "w") as fh:
        for r in rows:
            fh.write(f"===== DAY {r[0]} · {r[1]} ({r[2]}) · {r[3]} · {r[6]}\n{r[7]}\n\n{r[8]}\n\n")


if __name__ == "__main__":
    logos()
    docs()
