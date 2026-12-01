"""Flowcrate brand assets: logos, banners, 25 product covers, 9 posts, 9 ads. Output: build/brand/"""
import json
import os
import shutil
import subprocess
import sys
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from catalog import PRODUCTS, BUNDLE, CATEGORIES, BRAND
from build_site import LOGO, flow

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "build", "brand")
SRC = os.path.join(ROOT, "build", "_brand_src")
RENDER = os.path.join(os.path.dirname(ROOT), "tools", "render.js")
P = {p["slug"]: p for p in PRODUCTS}
for p in PRODUCTS:
    p["steps"] = flow(f"{p['id']:02d}-{p['slug']}.json")

BASE = """<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
body{margin:0;font-family:Inter,sans-serif;-webkit-font-smoothing:antialiased}
.art{position:relative;overflow:hidden;box-sizing:border-box;display:flex;flex-direction:column}
.d{font-family:'Space Grotesk';font-weight:700;letter-spacing:-.045em;line-height:1}
.hl{background:linear-gradient(transparent 10%,#D7FF3A 10%,#D7FF3A 92%,transparent 92%);padding:0 .08em;color:#0B0C10}
.brand{display:flex;align-items:center;gap:.28em;font-family:'Space Grotesk';font-weight:700;letter-spacing:-.04em}
.chain{display:flex;flex-wrap:wrap;align-items:center;gap:.35em}
.chain span{font-weight:700;padding:.35em .7em;border-radius:.5em;background:color-mix(in srgb,var(--c) 22%,#16181f);color:#fff;border:2px solid color-mix(in srgb,var(--c) 60%,#16181f)}
.chain.light span{background:color-mix(in srgb,var(--c) 14%,white);color:color-mix(in srgb,var(--c) 75%,black);border-color:color-mix(in srgb,var(--c) 40%,white)}
.chain i{font-style:normal;color:#8a8e98}
.pill{display:inline-flex;align-items:center;border-radius:99px;font-weight:700}
.card{background:#fff;border-radius:26px;border:2px solid #E2E0D8}
.grid-bg{background-image:linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.05) 1px,transparent 1px);background-size:48px 48px}
</style>"""


def page(body, w, h, bg="#0B0C10", cls="grid-bg"):
    return (f'<!doctype html><html><head><meta charset="utf-8">{BASE}</head><body>'
            f'<div class="art {cls}" style="width:{w}px;height:{h}px;background-color:{bg}">{body}</div></body></html>')


def logo(size):
    return LOGO.replace("<svg ", f'<svg width="{size}" height="{size}" ')


def brand(size, fs, color="#fff"):
    return f'<div class="brand" style="font-size:{fs}px;color:{color}">{logo(size)}<span>flowcrate</span></div>'


def chain(steps, fs, light=False):
    return (f'<div class="chain{" light" if light else ""}" style="font-size:{fs}px">' +
            '<i>→</i>'.join(f'<span style="--c:{c}">{escape(l)}</span>' for l, c in steps) + "</div>")


A = {}
# ---------- logos ----------
A["logo/logo-dark"] = (f'<div style="flex:1;display:grid;place-items:center">{brand(200, 170)}</div>', 1600, 600, "#0B0C10", "")
A["logo/logo-light"] = (f'<div style="flex:1;display:grid;place-items:center">{brand(200, 170, "#0B0C10")}</div>', 1600, 600, "#F5F4EF", "")
A["logo/icon-1024"] = (f'<div style="flex:1;display:grid;place-items:center">{logo(1024)}</div>', 1024, 1024, "transparent", "")
A["logo/profile-picture"] = (f'<div style="flex:1;display:grid;place-items:center">{logo(760)}</div>', 1080, 1080, "#0B0C10", "")

# ---------- banners ----------
hero_chain = [("Trigger", "#FF6B4A"), ("AI", "#7B61FF"), ("Sheets", "#0F9D58"), ("Gmail", "#EA4335")]
A["banners/x-twitter-header-1500x500"] = (
    f'<div style="position:absolute;left:330px;top:50%;transform:translateY(-50%)"><div class="d" style="font-size:78px;color:#fff">Ready-to-run <span class="hl">AI workflows.</span></div>'
    f'<div style="color:#b9bcc4;font-size:28px;margin:16px 0 22px">25 importable n8n automations · flowcrate.io</div>{chain(hero_chain, 24)}</div>', 1500, 500)
A["banners/linkedin-banner-1584x396"] = (
    f'<div style="position:absolute;right:80px;top:50%;transform:translateY(-50%);text-align:right"><div class="d" style="font-size:64px;color:#fff">Import. Connect. <span class="hl">Automate.</span></div>'
    f'<div style="color:#b9bcc4;font-size:24px;margin-top:14px">25 AI workflows for inbox, leads, content, support & finance</div></div>', 1584, 396)
A["banners/youtube-banner-2560x1440"] = (
    f'<div style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:1546px;text-align:center">{brand(96, 84).replace("display:flex", "display:inline-flex")}'
    f'<div class="d" style="font-size:96px;color:#fff;margin-top:26px">AI workflows you can <span class="hl">import today.</span></div>'
    f'<div style="color:#b9bcc4;font-size:36px;margin-top:18px">n8n · OpenAI · Google · WhatsApp — tutorials every week</div></div>', 2560, 1440)
A["banners/og-website-1200x630"] = (
    f'<div style="padding:70px;display:flex;flex-direction:column;height:100%;box-sizing:border-box;justify-content:space-between">{brand(64, 56)}'
    f'<div class="d" style="font-size:84px;color:#fff">25 ready-to-run<br><span class="hl">AI workflows.</span></div>{chain(hero_chain, 26)}</div>', 1200, 630)
A["banners/store-cover-1280x720"] = (
    f'<div style="padding:80px;display:flex;flex-direction:column;height:100%;box-sizing:border-box;justify-content:space-between">{brand(60, 52)}'
    f'<div><div class="d" style="font-size:92px;color:#fff">The AI workflow <span class="hl">crate.</span></div>'
    f'<div style="color:#b9bcc4;font-size:30px;margin-top:16px">25 n8n automations · import in 60 seconds</div></div>{chain(hero_chain, 26)}</div>', 1280, 720)


# ---------- 25 product covers (1280x720, marketplace thumbnails) ----------
CAT_COL = {"sales": "#FF6B4A", "support": "#25D366", "content": "#7B61FF", "ecom": "#F99B1C", "ops": "#1A73E8", "people": "#E84393"}
for p in PRODUCTS:
    col = CAT_COL[p["cat"]]
    A[f"covers/{p['id']:02d}-{p['slug']}"] = (
        f'<div style="position:absolute;right:-120px;top:-120px;width:520px;height:520px;border-radius:50%;background:{col};opacity:.18;filter:blur(20px)"></div>'
        f'<div style="padding:64px 72px;display:flex;flex-direction:column;height:100%;box-sizing:border-box;justify-content:space-between;position:relative">'
        f'<div style="display:flex;justify-content:space-between;align-items:center">{brand(52, 42)}<span class="pill" style="font-size:22px;padding:10px 20px;background:{col};color:#0B0C10">{escape(CATEGORIES[p["cat"]])}</span></div>'
        f'<div><div style="font-family:Space Grotesk;font-weight:700;font-size:30px;color:#D7FF3A">#{p["id"]:02d} · n8n AI workflow</div>'
        f'<div class="d" style="font-size:{78 if len(p["name"]) < 30 else 64}px;color:#fff;margin:14px 0 18px;max-width:1100px">{escape(p["name"])}</div>'
        f'<div style="font-size:28px;color:#c4c7ce;max-width:1050px">{escape(p["tagline"])}</div></div>'
        f'{chain(p["steps"], 26)}</div>', 1280, 720)

# ---------- 9 posts (1080x1350) ----------
def post(inner, bg="#0B0C10", cls="grid-bg"):
    return (f'<div style="padding:80px;display:flex;flex-direction:column;height:100%;box-sizing:border-box;gap:36px">{inner}</div>', 1080, 1350, bg, cls)


def foot(color="#8a8e98", dark=True):
    return f'<div style="display:flex;justify-content:space-between;align-items:center;margin-top:auto;color:{color};font-size:26px;font-weight:600">{brand(50, 40, "#fff" if dark else "#0B0C10")}<span>flowcrate.io</span></div>'


A["posts/post-01-launch"] = post(
    f'<span class="pill" style="font-size:24px;padding:12px 24px;background:#D7FF3A;color:#0B0C10;align-self:flex-start">NOW LIVE</span>'
    f'<div class="d" style="font-size:150px;color:#fff">25 AI<br>workflows.<br><span class="hl">Import in<br>60 seconds.</span></div>'
    f'<div style="color:#c4c7ce;font-size:34px">Inbox, leads, content, support and finance — ready-to-run in n8n.</div>' + foot())
A["posts/post-02-wired-in"] = post(
    f'<div class="d" style="font-size:96px;color:#fff">You don\'t need another AI tool.</div>'
    f'<div class="d" style="font-size:96px;color:#0B0C10"><span class="hl">You need AI wired into your work.</span></div>'
    f'<div style="color:#c4c7ce;font-size:34px;line-height:1.4">Your email. Your sheets. Your WhatsApp. Your CRM.<br>That\'s where the time goes — and where Flowcrate plugs in.</div>' + foot())
rows = [("Read 80 emails", "Sorted + summarised"), ("Write every reply", "Drafts waiting for you"), ("Track in your head", "Logged in a sheet"), ("Miss the urgent one", "Flagged first")]
A["posts/post-03-before-after"] = post(
    f'<div class="d" style="font-size:84px;color:#0B0C10">Your inbox,<br><span class="hl">before &amp; after.</span></div>'
    f'<div class="card" style="overflow:hidden;font-size:32px"><div style="display:grid;grid-template-columns:1fr 1fr;background:#0B0C10;color:#fff;font-weight:700"><div style="padding:22px 28px">Before</div><div style="padding:22px 28px;background:#7B61FF">With Flowcrate</div></div>'
    + "".join(f'<div style="display:grid;grid-template-columns:1fr 1fr;border-top:2px solid #E2E0D8"><div style="padding:24px 28px;color:#6A6D76">✕ {a}</div><div style="padding:24px 28px;font-weight:600;background:#F4F1FF">✓ {b}</div></div>' for a, b in rows) +
    '</div><div style="font-size:30px;color:#41444c">Workflow #01 · AI Inbox Triage &amp; Draft Replies</div>' + foot("#6A6D76", False), "#F5F4EF", "")
anat = [("1", "Trigger", "a new email, form, row or file", "#FF6B4A"), ("2", "Context", "your FAQ, products, rules", "#0F9D58"), ("3", "AI", "classifies, writes, decides", "#7B61FF"),
        ("4", "Action", "reply, draft, alert, update", "#EA4335"), ("5", "Log", "every step saved to a sheet", "#1A73E8")]
A["posts/post-04-anatomy"] = post(
    f'<div class="d" style="font-size:92px;color:#fff">Anatomy of an<br><span class="hl">AI workflow.</span></div><div style="display:grid;gap:20px">'
    + "".join(f'<div style="display:flex;gap:26px;align-items:center;background:#16181f;border:2px solid #2a2d36;border-radius:22px;padding:24px 30px"><div class="d" style="font-size:54px;color:{c};width:50px">{n}</div><div><div style="font-size:38px;font-weight:700;color:#fff">{t}</div><div style="font-size:27px;color:#b9bcc4">{d}</div></div></div>' for n, t, d, c in anat)
    + '</div>' + foot())
uses = [("Online store", ["WhatsApp Sales Assistant", "Review Responder", "Product Listing Generator"], "#F99B1C"),
        ("Agency / freelancer", ["Lead Qualifier", "Call Prep Brief", "Proposal Writer"], "#FF6B4A"),
        ("SaaS / B2B", ["Support Ticket Classifier", "Competitor Monitor", "Weekly KPI Report"], "#7B61FF")]
A["posts/post-05-start-here"] = post(
    f'<div class="d" style="font-size:90px;color:#0B0C10">Not sure where<br>to <span class="hl">start?</span></div><div style="display:grid;gap:22px">'
    + "".join(f'<div class="card" style="padding:30px 34px;border-left:12px solid {c}"><div style="font-size:36px;font-weight:700">If you run an {t.lower() if t[0] in "AO" else t.lower()}</div><div style="font-size:28px;color:#41444c;margin-top:8px">→ {" · ".join(w)}</div></div>'.replace("If you run an online store", "If you run an online store").replace("an saas / b2b", "a SaaS / B2B team").replace("an agency / freelancer", "an agency or freelance business") for t, w, c in uses)
    + '</div>' + foot("#6A6D76", False), "#F5F4EF", "")
lq = P["ai-lead-qualifier"]
A["posts/post-06-spotlight-lead-qualifier"] = post(
    f'<span class="pill" style="font-size:24px;padding:12px 24px;background:#FF6B4A;color:#0B0C10;align-self:flex-start">WORKFLOW #05</span>'
    f'<div class="d" style="font-size:104px;color:#fff">Reply to every lead<br><span class="hl">in 12 seconds.</span></div>{chain(lq["steps"], 32)}'
    f'<div style="display:grid;gap:14px;font-size:32px;color:#e8e9ec">' + "".join(f'<div>✓ {escape(o)}</div>' for o in lq["outcomes"]) + '</div>' + foot())
prompt = "Act as a content strategist. Turn this article into: a 6-tweet thread, a LinkedIn post with a hook first line, an Instagram caption with 5 hashtags, a 70-word newsletter blurb and a 30-second video script. Keep every fact exactly as in the source. Voice: [your brand voice]."
A["posts/post-07-steal-this-prompt"] = post(
    f'<div class="d" style="font-size:96px;color:#fff">Steal this <span class="hl">prompt.</span></div>'
    f'<div style="background:#16181f;border:2px solid #2a2d36;border-radius:24px;padding:40px;font-family:ui-monospace,Menlo,monospace;font-size:31px;line-height:1.5;color:#e8e9ec">{escape(prompt)}</div>'
    f'<div style="font-size:30px;color:#b9bcc4">It\'s the brain of Workflow #11 · Content Repurposer — which also fetches the article and saves every post for you.</div>' + foot())
A["posts/post-08-myth"] = post(
    f'<div class="d" style="font-size:96px;color:#0B0C10">Myth vs <span class="hl">fact.</span></div>'
    f'<div class="card" style="padding:40px;border-color:#FF6B4A"><div style="font-size:28px;font-weight:800;color:#FF6B4A">✕ MYTH</div><div style="font-size:46px;font-weight:700;margin-top:10px">"AI automation needs a developer."</div></div>'
    f'<div class="card" style="padding:40px;border-color:#0F9D58"><div style="font-size:28px;font-weight:800;color:#0F9D58">✓ FACT</div><div style="font-size:46px;font-weight:700;margin-top:10px">If you can fill a Google Sheet, you can run these workflows.</div></div>'
    + foot("#6A6D76", False), "#F5F4EF", "")
A["posts/post-09-all-access"] = post(
    f'<span class="pill" style="font-size:24px;padding:12px 24px;background:#D7FF3A;color:#0B0C10;align-self:center">LAUNCH OFFER</span>'
    f'<div class="d" style="font-size:120px;color:#fff;text-align:center">All 25<br>workflows.</div>'
    f'<div style="display:flex;flex-wrap:wrap;gap:10px;justify-content:center;font-size:22px">' + "".join(f'<span style="background:#16181f;border:2px solid #2a2d36;color:#e8e9ec;border-radius:10px;padding:8px 14px;font-weight:600">#{p["id"]:02d} {escape(p["name"].replace("AI ", ""))}</span>' for p in PRODUCTS[:12]) + '<span style="color:#8a8e98;padding:8px">+13 more</span></div>'
    f'<div style="text-align:center"><s style="color:#8a8e98;font-size:42px">${BUNDLE["mrp"]}</s><div class="d" style="font-size:170px;color:#D7FF3A">${BUNDLE["price"]}</div><div style="color:#c4c7ce;font-size:30px">one payment · every future workflow included</div></div>' + foot())


# ---------- 9 ads (1080x1350) ----------
def ad(tag, head, p, bullets, cta, accent="#D7FF3A", bg="#0B0C10"):
    return post(
        f'<div style="display:flex;justify-content:space-between;align-items:center">{brand(56, 46)}<span class="pill" style="font-size:22px;padding:10px 20px;background:{accent};color:#0B0C10">{tag}</span></div>'
        f'<div class="d" style="font-size:96px;color:#fff">{head}</div>' + (chain(p["steps"], 30) if p else "") +
        f'<div style="display:grid;gap:16px;font-size:34px;color:#e8e9ec">' + "".join(f'<div>✓ {b}</div>' for b in bullets) + '</div>'
        f'<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:center">'
        f'<div>{("<s style=\'color:#8a8e98;font-size:34px\'>$" + str(p["mrp"]) + "</s>") if p else ""}<div class="d" style="font-size:96px;color:#fff">${p["price"] if p else BUNDLE["price"]}</div></div>'
        f'<span class="pill" style="font-size:36px;padding:26px 42px;background:{accent};color:#0B0C10">{cta} →</span></div>', bg)


A["ads/ad-01-all-access"] = post(
    f'<div style="display:flex;justify-content:space-between;align-items:center">{brand(56, 46)}<span class="pill" style="font-size:22px;padding:10px 20px;background:#D7FF3A;color:#0B0C10">SAVE ${BUNDLE["mrp"] - BUNDLE["price"]}</span></div>'
    f'<div class="d" style="font-size:110px;color:#fff">25 AI workflows.<br><span class="hl">One price.</span></div>'
    f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;font-size:27px;color:#e8e9ec">' + "".join(f'<div>✓ {escape(p["name"].replace("AI ", ""))}</div>' for p in PRODUCTS[:12]) + '</div>'
    f'<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:center"><div><s style="color:#8a8e98;font-size:34px">${BUNDLE["mrp"]}</s><div class="d" style="font-size:110px;color:#D7FF3A">${BUNDLE["price"]}</div></div>'
    f'<span class="pill" style="font-size:36px;padding:26px 42px;background:#D7FF3A;color:#0B0C10">Get All-Access →</span></div>')
A["ads/ad-02-inbox-triage"] = ad("INBOX ZERO", 'Wake up to an inbox <span class="hl">already sorted.</span>', P["ai-inbox-triage"],
                                 ["Every email classified & summarised", "Reply drafts in the right thread", "Nothing sent without you"], "Get it")
A["ads/ad-03-lead-qualifier"] = ad("SALES", 'Hot leads get a reply <span class="hl">before you see them.</span>', P["ai-lead-qualifier"],
                                   ["Scores every lead 1–100", "Personal reply + booking link", "Instant hot-lead alert"], "Get it", "#FF6B4A")
A["ads/ad-04-content-calendar"] = ad("CONTENT", '30 days of posts from <span class="hl">one form.</span>', P["ai-content-calendar"],
                                     ["Hooks, captions, hashtags", "Reel ideas for every day", "Ready for Canva Bulk Create"], "Get it", "#7B61FF")
A["ads/ad-05-receipts"] = ad("FINANCE", 'Snap a receipt. <span class="hl">It\'s in your books.</span>', P["ai-receipt-extractor"],
                             ["AI reads vendor, date, tax, total", "Auto-categorised expenses", "Linked to the original file"], "Get it", "#1A73E8")
A["ads/ad-06-whatsapp"] = ad("E-COMMERCE", 'Answer WhatsApp leads <span class="hl">in seconds, 24/7.</span>', P["ai-whatsapp-sales-assistant"],
                             ["Only uses your product sheet", "Takes orders, logs every chat", "Hands tricky chats to you"], "Get it", "#25D366")
A["ads/ad-07-competitors"] = ad("STRATEGY", 'Know the day competitors <span class="hl">change pricing.</span>', P["ai-competitor-monitor"],
                                ["Daily checks of any page", "AI explains what changed", "Suggested action in your inbox"], "Get it", "#F99B1C")
A["ads/ad-08-build-vs-import"] = post(
    f'<div style="display:flex;justify-content:space-between;align-items:center">{brand(56, 46)}<span class="pill" style="font-size:22px;padding:10px 20px;background:#D7FF3A;color:#0B0C10">BUILD VS IMPORT</span></div>'
    f'<div class="d" style="font-size:100px;color:#fff">Skip the blank<br><span class="hl">n8n canvas.</span></div>'
    f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:20px">'
    f'<div style="background:#16181f;border:2px solid #2a2d36;border-radius:24px;padding:34px;font-size:31px;color:#b9bcc4;line-height:1.7"><div style="font-weight:800;color:#fff;font-size:32px;margin-bottom:8px">Build it yourself</div>✕ Design the logic<br>✕ Write & test prompts<br>✕ Debug JSON & nodes<br>✕ Handle edge cases</div>'
    f'<div style="background:#7B61FF;border-radius:24px;padding:34px;font-size:31px;color:#fff;line-height:1.7"><div style="font-weight:800;font-size:32px;margin-bottom:8px">Import Flowcrate</div>✓ Tested workflow<br>✓ Prompts included<br>✓ Setup notes inside<br>✓ Running today</div></div>'
    f'<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:center"><div style="color:#c4c7ce;font-size:32px">25 workflows from <b style="color:#fff">$19</b></div>'
    f'<span class="pill" style="font-size:36px;padding:26px 42px;background:#D7FF3A;color:#0B0C10">Browse →</span></div>')
A["ads/ad-09-chatbot"] = ad("SUPPORT", 'A support agent that <span class="hl">never sleeps.</span>', P["ai-website-support-chatbot"],
                            ["Chat widget for any website", "Answers only from your FAQ", "Captures leads to a sheet"], "Get it", "#25D366")


def main():
    shutil.rmtree(OUT, ignore_errors=True); shutil.rmtree(SRC, ignore_errors=True)
    os.makedirs(SRC)
    jobs = []
    for name, spec in A.items():
        body, w, h = spec[:3]
        bg = spec[3] if len(spec) > 3 else "#0B0C10"
        cls = spec[4] if len(spec) > 4 else "grid-bg"
        src = os.path.join(SRC, name.replace("/", "__") + ".html")
        open(src, "w", encoding="utf-8").write(page(body, w, h, bg, cls))
        out = os.path.join(OUT, name + ".png"); os.makedirs(os.path.dirname(out), exist_ok=True)
        jobs.append({"src": src, "out": out, "w": w, "h": h, "transparent": name == "logo/icon-1024"})
    jf = os.path.join(SRC, "jobs.json"); json.dump(jobs, open(jf, "w"))
    subprocess.run(["node", RENDER, jf], check=True, stdout=subprocess.DEVNULL)
    open(os.path.join(OUT, "logo", "flowcrate-icon.svg"), "w").write(LOGO.replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"'))
    for n, c in [("flowcrate-logo-dark.svg", "#FFFFFF"), ("flowcrate-logo-light.svg", "#0B0C10")]:
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 330 72">' + LOGO.replace('<svg viewBox="0 0 64 64" aria-hidden="true">', '<svg x="0" y="4" width="64" height="64" viewBox="0 0 64 64">') +
               f'<text x="76" y="52" font-family="Space Grotesk, Inter, Arial, sans-serif" font-weight="700" font-size="48" letter-spacing="-2" fill="{c}">flowcrate</text></svg>')
        open(os.path.join(OUT, "logo", n), "w").write(svg)
    shutil.rmtree(SRC, ignore_errors=True)
    print("brand assets:", len(A))


if __name__ == "__main__":
    main()
