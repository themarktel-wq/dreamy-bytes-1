"""Flowcrate storefront (static, single page + product modal). Output: build/website/"""
import json
import os
import sys
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from catalog import BRAND, CATEGORIES, PRODUCTS, BUNDLE

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "build", "website")
WFDIR = os.path.join(ROOT, "build", "workflows")

LOGO = ('<svg viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="16" fill="#7B61FF"/>'
        '<path d="M32 12 50 22v20L32 52 14 42V22z" fill="none" stroke="#fff" stroke-width="3.5" stroke-linejoin="round"/>'
        '<path d="M14 22l18 10 18-10M32 32v20" fill="none" stroke="#fff" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>'
        '<circle cx="32" cy="32" r="5.5" fill="#D7FF3A"/></svg>')

SERVICE = {  # node type -> (label, colour)
    "gmailTrigger": ("Gmail", "#EA4335"), "gmail": ("Gmail", "#EA4335"), "googleSheets": ("Sheets", "#0F9D58"),
    "googleDrive": ("Drive", "#1A73E8"), "googleDriveTrigger": ("Drive", "#1A73E8"), "googleTasks": ("Tasks", "#1A73E8"),
    "whatsAppTrigger": ("WhatsApp", "#25D366"), "whatsApp": ("WhatsApp", "#25D366"), "formTrigger": ("Form", "#FF6B4A"),
    "webhook": ("Webhook", "#FF6B4A"), "respondToWebhook": ("Reply", "#FF6B4A"), "scheduleTrigger": ("Schedule", "#8A8F98"),
    "manualTrigger": None, "rssFeedRead": ("RSS", "#F99B1C"), "wordpress": ("WordPress", "#21759B"), "extractFromFile": ("PDF → text", "#8A8F98"),
    "if": ("Branch", "#8A8F98"),
}


def flow(fname):
    """Ordered list of service steps for the diagram, read from the real workflow file."""
    wf = json.load(open(os.path.join(WFDIR, fname), encoding="utf-8"))
    nodes = {n["name"]: n for n in wf["nodes"] if not n["type"].endswith("stickyNote")}
    incoming = {t["node"] for c in wf["connections"].values() for outs in c.get("main", []) for t in (outs or [])}
    start = [n for n in nodes if n not in incoming and nodes[n]["type"].split(".")[1] != "manualTrigger"] or list(nodes)[:1]
    order, seen, q = [], set(), list(start)
    while q:
        n = q.pop(0)
        if n in seen:
            continue
        seen.add(n); order.append(n)
        for outs in wf["connections"].get(n, {}).get("main", []):
            q += [t["node"] for t in (outs or [])]
    steps = []
    for n in order:
        node = nodes[n]; t = node["type"].split(".")[1]
        if node.get("disabled"):
            continue
        if t == "httpRequest":
            url = node["parameters"].get("url", "")
            lab = ("AI", "#7B61FF") if "openai" in url else ("ElevenLabs", "#111") if "elevenlabs" in url else ("Web", "#8A8F98")
        elif t == "code":
            continue
        else:
            lab = SERVICE.get(t)
        if lab and (not steps or steps[-1] != lab):
            steps.append(lab)
    return steps[:7]


def chain_html(steps, cls="chain"):
    return f'<div class="{cls}">' + '<i>→</i>'.join(f'<span style="--c:{c}">{escape(l)}</span>' for l, c in steps) + "</div>"


def page():
    for p in PRODUCTS:
        p["file"] = f"{p['id']:02d}-{p['slug']}.json"
        p["steps"] = flow(p["file"])
        p["catName"] = CATEGORIES[p["cat"]]
    data = [dict(id=p["id"], slug=p["slug"], name=p["name"], cat=p["cat"], catName=p["catName"], price=p["price"], mrp=p["mrp"], badge=p["badge"],
                 tagline=p["tagline"], tools=p["tools"], time=p["time"], outcomes=p["outcomes"], steps=p["steps"], file=p["file"], img=f"assets/covers/{p['id']:02d}-{p['slug']}.webp") for p in PRODUCTS]
    chips = '<button class="chip on" data-cat="all">All 25</button>' + "".join(f'<button class="chip" data-cat="{k}">{v}</button>' for k, v in CATEGORIES.items())
    cards = "".join(f'''<article class="card reveal" data-cat="{p["cat"]}" data-q="{escape((p["name"] + " " + p["tagline"] + " " + " ".join(p["tools"])).lower())}" data-slug="{p["slug"]}" tabindex="0">
<div class="thumb"><img src="assets/covers/{p["id"]:02d}-{p["slug"]}.webp" alt="{escape(p["name"])} workflow cover" loading="lazy" width="640" height="360"></div>
<div class="card-top"><span class="num">#{p["id"]:02d}</span>{f'<span class="badge">{p["badge"]}</span>' if p["badge"] else ""}<span class="cat">{escape(p["catName"])}</span></div>
<h3>{escape(p["name"])}</h3><p>{escape(p["tagline"])}</p>{chain_html(p["steps"])}
<div class="card-foot"><span class="price">${p["price"]}</span><s>${p["mrp"]}</s><span class="time">⏱ {escape(p["time"])}</span><button class="btn btn-sm">View</button></div></article>''' for p in PRODUCTS)
    tools = ["n8n", "OpenAI", "Gmail", "Google Sheets", "WhatsApp", "Google Drive", "WordPress", "ElevenLabs", "RSS", "Google Tasks", "Webhooks", "Forms"]
    marquee = "".join(f"<span>{t}</span>" for t in tools * 2)
    hero_steps = [("Form", "#FF6B4A"), ("AI", "#7B61FF"), ("Sheets", "#0F9D58"), ("Gmail", "#EA4335")]
    faqs = [("What exactly do I get?", "An n8n workflow file (.json) for each automation, a Google Sheets template with every tab the workflows use, a setup guide, and extras like a website chat widget. Import the file into n8n and it builds the whole workflow for you — nodes, prompts, connections and setup notes."),
            ("Do I need to code?", "No. You import a file, paste your API keys into n8n's credential screens, pick your Google Sheet from a dropdown and fill a Settings box. Each workflow has sticky notes explaining every step."),
            ("What is n8n and what does it cost?", "n8n is a workflow automation platform. You can use n8n Cloud (paid plans with a free trial) or self-host the free community edition. Flowcrate workflows were tested on n8n 2.x."),
            ("What else will I pay for?", "Usage of the services you connect, mainly the OpenAI API (pay-as-you-go; most single runs cost cents). Some workflows use optional services such as ElevenLabs or the WhatsApp Cloud API."),
            ("Can I use these for clients?", "Yes. You can use them in your own business and set them up for your clients. You may not resell or redistribute the workflow files themselves."),
            ("Do I get updates?", "Yes. Every purchase includes free updates. All-Access also includes every new workflow we release."),
            ("What if it doesn't work for me?", "Email us with your order and we'll help you get it running. If we can't, you get a full refund within 14 days.")]
    faq_html = "".join(f"<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>" for q, a in faqs)
    html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Flowcrate — Ready-to-run AI workflows for n8n</title>
<meta name="description" content="{escape(BRAND["promise"])}">
<meta property="og:title" content="Flowcrate — 25 ready-to-run AI workflows"><meta property="og:description" content="{escape(BRAND["promise"])}">
<meta property="og:image" content="assets/og.png"><meta name="theme-color" content="#0B0C10">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css"></head>
<body>
<div class="bar">Launch offer: <b>All 25 workflows for ${BUNDLE["price"]}</b> (worth ${BUNDLE["mrp"]}) · <a href="#all-access">Get All-Access →</a></div>
<header class="nav"><div class="wrap nav-in"><a class="logo" href="#">{LOGO}<span>flowcrate</span></a>
<nav><a href="#workflows">Workflows</a><a href="#how">How it works</a><a href="#all-access">Pricing</a><a href="#faq">FAQ</a></nav>
<a class="btn" href="#workflows">Browse workflows</a></div></header>

<section class="hero"><div class="wrap hero-in">
<div><span class="pill fade d0"><b>NEW</b> 25 AI workflows for n8n</span>
<h1><span class="line"><span>Ready-to-run</span></span><span class="line"><span class="hl">AI workflows.</span></span></h1>
<p class="lead fade d2">Import a file. Connect your accounts. Your inbox, leads, content, support and finance run on autopilot — with AI that only uses <b>your</b> data.</p>
<div class="cta fade d3"><a class="btn btn-lg" href="#workflows">Browse the 25 workflows</a><a class="btn btn-lg ghost" href="#all-access">All-Access · ${BUNDLE["price"]}</a></div>
<div class="trust fade d4"><span>✓ Tested on n8n 2.x</span><span>✓ No code</span><span>✓ Free updates</span></div></div>
<div class="hero-card fade d3"><div class="hc-top"><span class="dot"></span><span class="dot"></span><span class="dot"></span><b>AI Lead Qualifier & Router</b></div>
{chain_html(hero_steps, "chain big")}
<div class="hc-row typing"><span>Status</span><b><span id="rot">Classifying lead…</span></b></div><div class="hc-row"><span>New lead</span><b>Ana · ShopCo</b></div><div class="hc-row"><span>AI score</span><b class="score">86 · Hot</b></div>
<div class="hc-row"><span>Reply sent</span><b>✓ 12s after submit</b></div><div class="hc-row"><span>You</span><b>🔥 alert in inbox</b></div></div>
</div></section>
<div class="marquee"><div class="track">{marquee}</div></div>

<section id="how" class="wrap sec"><div class="head reveal"><span class="eyebrow">How it works</span><h2>From download to automated in 15 minutes.</h2></div>
<div class="steps"><div class="reveal"><b>01</b><h3>Import</h3><p>Download the .json file and import it into n8n. The full workflow appears — nodes, AI prompts and setup notes.</p></div>
<div class="reveal"><b>02</b><h3>Connect</h3><p>Add your OpenAI key and sign in to Google, Gmail or WhatsApp. Pick your sheet from a dropdown. Fill one Settings box.</p></div>
<div class="reveal"><b>03</b><h3>Automate</h3><p>Run a test, switch it on, and let AI handle the repetitive work — using only your products, FAQs and rules.</p></div></div></section>

<section id="workflows" class="wrap sec"><div class="head reveal"><span class="eyebrow">The crate</span><h2>25 workflows. Pick your bottleneck.</h2></div>
<div class="tools"><input id="q" placeholder="Search: email, leads, WordPress, receipts…" aria-label="Search workflows"><div class="chips">{chips}</div></div>
<div class="grid" id="grid">{cards}<p class="empty" hidden>No workflow matches your search.</p></div></section>

<section id="all-access" class="wrap sec"><div class="bundle reveal">
<div><span class="pill dark"><b>BEST VALUE</b> save ${BUNDLE["mrp"] - BUNDLE["price"]}</span><h2>Flowcrate All-Access</h2>
<p>All 25 workflows, every future workflow, the Google Sheets template, chat widget, setup guide and free updates. One payment.</p>
<ul><li>✓ 25 importable n8n workflows</li><li>✓ Every new workflow we ship</li><li>✓ Sheets template with all tabs</li><li>✓ Commercial use for your clients</li></ul></div>
<div class="price-box"><s>${BUNDLE["mrp"]}</s><div class="big">${BUNDLE["price"]}</div><p>one-time · lifetime updates</p><a class="btn btn-lg lime" href="#buy-all-access" data-buy="all-access">Get All-Access</a></div>
</div></section>

<section id="faq" class="wrap sec"><div class="head reveal"><span class="eyebrow">FAQ</span><h2>Questions, answered.</h2></div><div class="faq">{faq_html}</div></section>

<footer><div class="wrap foot"><a class="logo" href="#">{LOGO}<span>flowcrate</span></a><p>{escape(BRAND["tagline"])} · <a href="mailto:{BRAND["email"]}">{BRAND["email"]}</a></p>
<p class="small">n8n is a trademark of n8n GmbH. Flowcrate is an independent product and is not affiliated with n8n, OpenAI or Google.</p></div></footer>

<div class="modal" id="modal" hidden><div class="modal-box" role="dialog" aria-modal="true"><button class="x" aria-label="Close">×</button><div id="m-body"></div></div></div>
<script>window.FC={json.dumps(data)};</script>
<script src="assets/app.js" defer></script>
</body></html>'''
    return html


CSS = """
:root{--ink:#0B0C10;--paper:#F5F4EF;--card:#fff;--volt:#D7FF3A;--iris:#7B61FF;--coral:#FF6B4A;--mist:#EEEBFF;--line:#E2E0D8;--muted:#6A6D76}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth}
body{font-family:Inter,system-ui,sans-serif;background:var(--paper);color:var(--ink);line-height:1.55;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}button{font:inherit;cursor:pointer;border:0;background:none;color:inherit}
h1,h2,h3{font-family:'Space Grotesk',Inter,sans-serif;letter-spacing:-.035em;line-height:1.02}
.wrap{max-width:1180px;margin:0 auto;padding:0 20px}
.bar{background:var(--ink);color:#fff;text-align:center;font-size:13.5px;padding:9px 16px}.bar b{color:var(--volt)}.bar a{text-decoration:underline;color:var(--volt)}
.nav{position:sticky;top:0;z-index:20;background:rgba(245,244,239,.88);backdrop-filter:blur(12px);border-bottom:1px solid var(--line)}
.nav-in{display:flex;align-items:center;justify-content:space-between;height:68px;gap:16px}
.logo{display:flex;align-items:center;gap:9px;font-family:'Space Grotesk';font-weight:700;font-size:23px;letter-spacing:-.04em}.logo svg{width:32px;height:32px}
.nav nav{display:flex;gap:28px;font-weight:500;color:var(--muted)}.nav nav a:hover{color:var(--ink)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;background:var(--ink);color:#fff;border-radius:999px;padding:11px 20px;font-weight:600;font-size:15px;transition:transform .15s}
.btn:hover{transform:translateY(-1px)}.btn-lg{padding:16px 26px;font-size:16px}.btn-sm{padding:8px 14px;font-size:13.5px}
.btn.ghost{background:transparent;border:1.5px solid var(--ink);color:var(--ink)}.btn.lime{background:var(--volt);color:var(--ink)}
.hero{padding:76px 0 56px}.hero-in{display:grid;grid-template-columns:1.1fr .9fr;gap:48px;align-items:center}
.pill{display:inline-flex;gap:8px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:99px;padding:5px 14px 5px 5px;font-size:13.5px;font-weight:600}
.pill b{background:var(--volt);border-radius:99px;padding:3px 9px;font-size:11.5px}.pill.dark{background:rgba(255,255,255,.08);border-color:rgba(255,255,255,.2);color:#fff}.pill.dark b{color:var(--ink)}
.hero h1{font-size:clamp(46px,6.6vw,86px);margin:22px 0 20px;line-height:1.08}.hl{background:linear-gradient(transparent 12%,var(--volt) 12%,var(--volt) 92%,transparent 92%);padding:0 .1em}
.lead{font-size:19px;color:#33363d;max-width:560px}.cta{display:flex;gap:12px;flex-wrap:wrap;margin:30px 0 22px}
.trust{display:flex;gap:20px;flex-wrap:wrap;color:var(--muted);font-size:14px;font-weight:500}
.hero-card{background:var(--ink);color:#fff;border-radius:24px;padding:24px;box-shadow:0 40px 80px -30px rgba(11,12,16,.55);transform:rotate(1.5deg)}
.hc-top{display:flex;gap:7px;align-items:center;margin-bottom:22px;font-size:14px}.hc-top b{margin-left:8px}.dot{width:10px;height:10px;border-radius:50%;background:#3a3d46}
.hc-row{display:flex;justify-content:space-between;padding:12px 0;border-top:1px solid #23262e;font-size:14.5px;color:#b5b8c0}.hc-row b{color:#fff}.score{color:var(--volt)!important}
.chain{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin:14px 0 4px}
.chain span{font-size:12px;font-weight:600;padding:4px 9px;border-radius:8px;background:color-mix(in srgb,var(--c) 14%,white);color:color-mix(in srgb,var(--c) 75%,black);border:1px solid color-mix(in srgb,var(--c) 35%,white)}
.chain i{font-style:normal;color:#a3a6ad;font-size:12px}.chain.big{margin:0 0 18px}.chain.big span{font-size:15px;padding:8px 13px;background:color-mix(in srgb,var(--c) 22%,#14161c);color:#fff;border-color:color-mix(in srgb,var(--c) 55%,#14161c)}
.marquee{overflow:hidden;border-block:1px solid var(--line);background:#fff;padding:14px 0}.track{display:flex;gap:36px;width:max-content;animation:m 40s linear infinite}
.track span{font-family:'Space Grotesk';font-weight:600;font-size:18px;color:#50535b;white-space:nowrap}@keyframes m{to{transform:translateX(-50%)}}
.sec{padding:88px 20px}.head{max-width:720px;margin-bottom:36px}.eyebrow{display:block;font-size:13px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--iris);margin-bottom:10px}
.head h2{font-size:clamp(32px,4.4vw,52px)}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.steps>div{background:#fff;border:1px solid var(--line);border-radius:20px;padding:26px}
.steps b{font-family:'Space Grotesk';font-size:15px;color:var(--iris)}.steps h3{font-size:26px;margin:8px 0}.steps p{color:var(--muted)}
.tools{display:flex;flex-direction:column;gap:14px;margin-bottom:24px}
#q{padding:15px 18px;border-radius:14px;border:1.5px solid var(--line);background:#fff;font:inherit;font-size:16px;max-width:520px;outline:none}#q:focus{border-color:var(--iris)}
.chips{display:flex;gap:8px;flex-wrap:wrap}.chip{padding:9px 15px;border-radius:99px;border:1.5px solid var(--line);background:#fff;font-weight:600;font-size:14px;color:#41444c}
.chip.on,.chip:hover{background:var(--ink);border-color:var(--ink);color:#fff}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:16px}
.card{background:#fff;border:1px solid var(--line);border-radius:20px;padding:22px;display:flex;flex-direction:column;gap:8px;cursor:pointer;transition:transform .2s,box-shadow .2s}
.card:hover,.card:focus{transform:translateY(-4px);box-shadow:0 24px 50px -28px rgba(11,12,16,.45);outline:none}
.card-top{display:flex;gap:8px;align-items:center;font-size:12.5px;font-weight:600}.num{font-family:'Space Grotesk';color:var(--iris)}
.badge{background:var(--volt);border-radius:99px;padding:2px 9px}.cat{margin-left:auto;color:var(--muted)}
.thumb{margin:-22px -22px 6px;border-radius:20px 20px 0 0;overflow:hidden;aspect-ratio:16/9;background:#0B0C10}
.thumb img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .5s cubic-bezier(.2,.8,.2,1)}
.card:hover .thumb img{transform:scale(1.04)}
.m-img{width:100%;border-radius:16px;margin:4px 0 16px;aspect-ratio:16/9;object-fit:cover;background:#0B0C10}
.hero h1 .line{display:block;overflow:hidden;padding-bottom:.06em}.hero h1 .line>span{display:inline-block;transform:translateY(105%);animation:up .9s cubic-bezier(.2,.8,.2,1) forwards}
.hero h1 .line:nth-child(2)>span{animation-delay:.15s}
@keyframes up{to{transform:none}}
.fade{opacity:0;transform:translateY(16px);animation:fadeUp .8s cubic-bezier(.2,.8,.2,1) forwards}.d0{animation-delay:.05s}.d2{animation-delay:.35s}.d3{animation-delay:.5s}.d4{animation-delay:.65s}
@keyframes fadeUp{to{opacity:1;transform:none}}
.hero-card.fade{animation-name:fadeCard}@keyframes fadeCard{to{opacity:1;transform:rotate(1.5deg)}}
.reveal{opacity:0;transform:translateY(24px);transition:opacity .7s cubic-bezier(.2,.8,.2,1),transform .7s cubic-bezier(.2,.8,.2,1)}.reveal.in{opacity:1;transform:none}
.card.reveal.in:hover{transform:translateY(-4px)}
#rot{display:inline-block;transition:opacity .3s,transform .3s}#rot.out{opacity:0;transform:translateY(-6px)}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.fade,.reveal,.hero h1 .line>span{opacity:1!important;transform:none!important}}
.card h3{font-size:22px}.card p{color:var(--muted);font-size:14.5px;flex:1}
.card-foot{display:flex;align-items:center;gap:8px;margin-top:6px}.price{font-family:'Space Grotesk';font-weight:700;font-size:24px}.card-foot s{color:#a3a6ad;font-size:14px}
.time{margin-left:auto;font-size:12.5px;color:var(--muted)}.empty{grid-column:1/-1;color:var(--muted)}
.bundle{background:var(--ink);color:#fff;border-radius:28px;padding:48px;display:grid;grid-template-columns:1.2fr .8fr;gap:36px;align-items:center}
.bundle h2{font-size:clamp(34px,4.6vw,58px);margin:16px 0 12px}.bundle p{color:#c2c5cc}.bundle ul{list-style:none;margin-top:18px;display:grid;gap:8px}
.price-box{background:var(--iris);border-radius:22px;padding:30px;text-align:center}.price-box s{color:#d8d0ff}.price-box .big{font-family:'Space Grotesk';font-weight:700;font-size:72px;letter-spacing:-.05em}
.price-box p{color:#e5e0ff;margin-bottom:18px}
.faq{max-width:820px;display:grid;gap:10px}.faq details{background:#fff;border:1px solid var(--line);border-radius:16px;padding:0 22px}
.faq summary{padding:18px 0;font-weight:600;cursor:pointer;list-style:none;display:flex;justify-content:space-between}.faq summary::after{content:"+";color:var(--iris);font-size:22px}
.faq details[open] summary::after{content:"–"}.faq p{padding:0 0 18px;color:#41444c}
footer{border-top:1px solid var(--line);padding:40px 0 60px}.foot{display:grid;gap:10px}.foot p{color:var(--muted)}.small{font-size:12.5px}
.modal{position:fixed;inset:0;background:rgba(11,12,16,.55);z-index:50;display:grid;place-items:center;padding:20px}.modal[hidden]{display:none}
.modal-box{background:#fff;border-radius:24px;max-width:640px;width:100%;max-height:90vh;overflow:auto;padding:32px;position:relative}
.x{position:absolute;right:16px;top:12px;font-size:30px;color:var(--muted)}
.m-cat{font-size:13px;font-weight:700;color:var(--iris);text-transform:uppercase;letter-spacing:.1em}.modal h2{font-size:34px;margin:8px 0 10px}
.m-list{list-style:none;display:grid;gap:8px;margin:14px 0}.m-list li::before{content:"✓ ";color:#0F9D58;font-weight:700}
.m-tools{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0 18px}.m-tools span{background:var(--mist);border-radius:8px;padding:4px 10px;font-size:13px;font-weight:600}
.m-buy{display:flex;align-items:center;gap:14px;flex-wrap:wrap;border-top:1px solid var(--line);padding-top:18px;margin-top:8px}.m-buy .price{font-size:34px}
.m-note{font-size:13px;color:var(--muted);margin-top:12px}
@media(max-width:900px){.hero-in,.bundle{grid-template-columns:1fr}.steps{grid-template-columns:1fr}.nav nav{display:none}.hero-card{transform:none}.bundle{padding:28px}}
@media(max-width:420px){.grid{grid-template-columns:1fr}.nav .btn{display:none}}
"""

JS = """
(function(){
  const D = window.FC, by = Object.fromEntries(D.map(p => [p.slug, p]));
  const grid = document.getElementById('grid'), q = document.getElementById('q'); let cat = 'all';
  const apply = () => { const t = q.value.toLowerCase().trim(); let n = 0;
    grid.querySelectorAll('.card').forEach(c => { const ok = (cat === 'all' || c.dataset.cat === cat) && (!t || c.dataset.q.includes(t)); c.hidden = !ok; if (ok) n++; });
    grid.querySelector('.empty').hidden = n > 0; };
  document.querySelectorAll('.chip').forEach(ch => ch.onclick = () => { cat = ch.dataset.cat; document.querySelectorAll('.chip').forEach(x => x.classList.toggle('on', x === ch)); apply(); });
  q.oninput = apply;
  const modal = document.getElementById('modal'), body = document.getElementById('m-body');
  const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const open = slug => { const p = by[slug]; if (!p) return;
    body.innerHTML = `<img class="m-img" src="${p.img}" alt=""><span class="m-cat">#${String(p.id).padStart(2,'0')} · ${esc(p.catName)}</span><h2>${esc(p.name)}</h2><p>${esc(p.tagline)}</p>
      <div class="chain">${p.steps.map(s => `<span style="--c:${s[1]}">${esc(s[0])}</span>`).join('<i>→</i>')}</div>
      <ul class="m-list">${p.outcomes.map(o => `<li>${esc(o)}</li>`).join('')}</ul>
      <b>Works with</b><div class="m-tools">${p.tools.map(t => `<span>${esc(t)}</span>`).join('')}</div>
      <div class="m-buy"><span class="price">$${p.price}</span><s>$${p.mrp}</s><a class="btn btn-lg" href="#buy-${p.slug}" data-buy="${p.slug}">Get the workflow</a></div>
      <p class="m-note">Includes: ${esc(p.file)} · Google Sheets template · setup guide · free updates · ⏱ ${esc(p.time)}. Or get all 25 with All-Access.</p>`;
    modal.hidden = false; history.replaceState(null, '', '#' + slug); };
  const close = () => { modal.hidden = true; history.replaceState(null, '', location.pathname); };
  grid.addEventListener('click', e => { const c = e.target.closest('.card'); if (c) open(c.dataset.slug); });
  grid.addEventListener('keydown', e => { if (e.key === 'Enter' && e.target.classList.contains('card')) open(e.target.dataset.slug); });
  modal.addEventListener('click', e => { if (e.target === modal || e.target.closest('.x')) close(); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') close(); });
  const h = location.hash.slice(1); if (by[h]) open(h);
  const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .12 }) : null;
  document.querySelectorAll('.reveal').forEach((el, i) => { el.style.transitionDelay = (el.classList.contains('card') ? (i % 3) * 70 : 0) + 'ms'; io ? io.observe(el) : el.classList.add('in'); });
  const rot = document.getElementById('rot'), words = ['Classifying lead…', 'Scoring: 86 / 100', 'Writing reply…', 'Reply sent ✓', 'Alerting you 🔥']; let w = 0;
  if (rot) setInterval(() => { rot.classList.add('out'); setTimeout(() => { w = (w + 1) % words.length; rot.textContent = words[w]; rot.classList.remove('out'); }, 300); }, 1800);
})();
"""


def main():
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(page())
    open(os.path.join(OUT, "assets", "style.css"), "w").write(CSS)
    open(os.path.join(OUT, "assets", "app.js"), "w").write(JS)
    from PIL import Image
    cov_src = os.path.join(ROOT, "build", "brand", "covers"); cov_out = os.path.join(OUT, "assets", "covers")
    os.makedirs(cov_out, exist_ok=True)
    for f in sorted(os.listdir(cov_src)) if os.path.isdir(cov_src) else []:
        Image.open(os.path.join(cov_src, f)).convert("RGB").resize((640, 360), Image.LANCZOS).save(os.path.join(cov_out, f.replace(".png", ".webp")), "WEBP", quality=82)
    open(os.path.join(OUT, "assets", "favicon.svg"), "w").write(LOGO.replace('aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"'))
    print("site ok")


if __name__ == "__main__":
    main()
