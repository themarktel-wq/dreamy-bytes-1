"""Bolt Flow website — static multi-page site (home, shop, 50 product pages, 404).
Run: python3 build.py  → writes site/ (open site/index.html or drag the folder to Netlify Drop)."""
import json
import os
import shutil
from html import escape
from urllib.parse import quote

from products import CATS, PRODUCTS

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "site")

# ---------------------------------------------------------------- settings (edit, then run again)
WHATSAPP = "923147352474"          # Pakistan orders + support (international format, no +)
EMAIL = "hello@boltflow.store"      # placeholder — change to the real address
DOMAIN = "boltflow.store"           # placeholder — used for canonical links + sitemap
CHECKOUT = {}                       # US checkout links per slug, e.g. {"lead-capture-crm": "https://boltflow.lemonsqueezy.com/buy/..."}
#                                     empty → US "Buy" opens WhatsApp with the USD price

BY = {p["slug"]: p for p in PRODUCTS}
FEATURED = ["lead-capture-crm", "whatsapp-sales-agent", "boltreply", "ai-voice-receptionist", "order-whatsapp-sync", "n8n-starter-pack"]


def pk(n):
    return f"Rs {n:,}"


def us(n):
    return f"${n:,}"


def price_html(p, big=False):
    pre = '<span class="from">from</span> ' if p["billing"] == "project" else ""
    suf = '<span class="per">/mo</span>' if p["billing"] == "month" else ""
    return f'<span class="pk">{pre}{pk(p["pk"])}{suf}</span><span class="us">{pre}{us(p["us"])}{suf}</span>'


def wa(text):
    return f"https://wa.me/{WHATSAPP}?text={quote(text)}"


def buy_links(p):
    """(pk_href, pk_label, us_href, us_label)"""
    b = p["billing"]
    pk_txt = f"Hi Bolt Flow! I'd like to {'subscribe to' if b == 'month' else ('get a quote for' if b == 'project' else 'order')} {p['name']} ({p['code']}, {pk(p['pk'])}{'/mo' if b == 'month' else ''}). Please share the next steps."
    us_txt = f"Hi Bolt Flow! I'd like to {'subscribe to' if b == 'month' else ('get a quote for' if b == 'project' else 'buy')} {p['name']} ({p['code']}, {us(p['us'])}{'/mo' if b == 'month' else ''})."
    if b == "project":
        return wa(pk_txt), "Request a quote", wa(us_txt), "Request a quote"
    pk_label = "Subscribe on WhatsApp" if b == "month" else "Order on WhatsApp"
    us_label = "Start subscription" if b == "month" else "Buy now"
    return wa(pk_txt), pk_label, CHECKOUT.get(p["slug"]) or wa(us_txt), us_label


BILL = {"once": "One-time", "month": "Monthly", "project": "Project"}
ARROW = '<svg class="ar" viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10h11M11 5l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
WA_ICON = ('<svg class="wa" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5 2.5 1 3 .8 3.6.8.6-.1 1.8-.7 2-1.4.3-.7.3-1.3.2-1.4-.1-.2-.3-.2-.6-.4zM12 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4C2.7 15.6 2.2 13.8 2.2 12 2.2 6.6 6.6 2.2 12 2.2c2.6 0 5.1 1 6.9 2.9 1.8 1.8 2.9 4.3 2.9 6.9 0 5.4-4.4 9.8-9.8 9.8zM20.5 3.5C18.2 1.2 15.2 0 12 0 5.4 0 0 5.4 0 12c0 2.1.6 4.2 1.6 6L0 24l6.2-1.6c1.8 1 3.8 1.5 5.8 1.5 6.6 0 12-5.4 12-12 0-3.2-1.2-6.2-3.5-8.4z"/></svg>')
ICON = {"bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7z" fill="currentColor"/>',
        "spark": '<path d="M12 3l1.8 4.6L18.5 9l-4.7 1.6L12 15l-1.8-4.4L5.5 9l4.7-1.4z M18 15l.9 2.1 2.1.9-2.1.9-.9 2.1-.9-2.1-2.1-.9 2.1-.9z" fill="currentColor"/>',
        "out": '<path d="M4 12h12M12 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
        "check": '<path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>',
        "search": '<circle cx="11" cy="11" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M16 16l4.5 4.5" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>'}


def ico(k, cls="i"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICON[k]}</svg>'


CK = ico("check")


# ---------------------------------------------------------------- product visuals (pure HTML/CSS, scale with container units)
def visual(p, root=""):
    c = p["cat"]
    pts = p["points"]
    if c == "auto":
        nodes = "".join(f'<div class="vn{" hot" if i == 1 else ""}"><span>{ico(["bolt", "spark", "out"][i])}</span><small>{["Trigger", "AI step", "Action"][i]}</small><b>{escape(t)}</b></div>' for i, t in enumerate(pts))
        body = (f'<div class="vbar"><i></i><i></i><em>{escape(p["slug"])}.json</em><u>active</u></div>'
                f'<div class="vflow"><div class="vwire"><i></i></div>{nodes}</div>')
    elif c == "agents":
        q, a = p["chat"]
        body = (f'<div class="vchat"><div class="vch"><img src="{root}assets/mark.png" alt="" width="292" height="240"><span><b>{escape(p["name"])}</b><small>AI agent · online</small></span></div>'
                f'<div class="vmsg me">{escape(q)}</div><div class="vmsg bot">{escape(a)}</div><div class="vtype"><i></i><i></i><i></i></div></div>')
    elif c == "saas":
        bars = lambda k: "".join(f'<i style="height:{h}%"></i>' for h in [(30, 55, 40, 70, 58, 85, 66), (62, 48, 75, 52, 80, 60, 90), (40, 66, 52, 46, 72, 64, 78)][k])
        tiles = "".join(f'<div class="vt"><small>{escape(t)}</small><div class="vspark">{bars(i)}</div></div>' for i, t in enumerate(pts))
        body = (f'<div class="vapp"><div class="vside"><img src="{root}assets/mark.png" alt="" width="292" height="240"><i class="on"></i><i></i><i></i><i></i></div>'
                f'<div class="vmain"><div class="vtop"><b>{escape(p["name"])}</b><em>{escape(p.get("app", "Overview"))}</em></div><div class="vtiles">{tiles}</div>'
                f'<div class="vrows"><i></i><i></i><i></i></div></div></div>')
    elif c == "kits":
        chips = "".join(f'<span>{escape(t)}</span>' for t in pts)
        body = (f'<div class="vdoc"><div class="vpage back"></div><div class="vpage"><div class="vdh"><img src="{root}assets/mark.png" alt="" width="292" height="240"><em>{p["code"]}</em></div>'
                f'<b>{escape(p["name"])}</b><div class="vl"><i></i><i></i><i></i><i></i></div><div class="vchips">{chips}</div></div></div>')
    else:
        steps = "".join(f'<div class="vs{" on" if i == 1 else ""}{" done" if i == 0 else ""}"><i></i><b>{escape(t.split(" · ")[0])}</b><small>{escape(t.split(" · ")[-1])}</small></div>' for i, t in enumerate(pts))
        body = f'<div class="vtime"><div class="vth"><b>{escape(p["name"])}</b><em>Done-for-you</em></div><div class="vsteps"><div class="vline"><i></i></div>{steps}</div></div>'
    return f'<div class="vis v-{c}" aria-hidden="true"><div class="vglow"></div>{body}</div>'


# ---------------------------------------------------------------- shared chrome
HEAD_SCRIPT = ("<script>(function(){var d=document.documentElement;d.className+=' js';try{var m=localStorage.getItem('bf-market');"
               "if(m!=='pk'&&m!=='us'){var tz=(Intl.DateTimeFormat().resolvedOptions().timeZone||'');m=tz==='Asia/Karachi'?'pk':'us';}d.setAttribute('data-market',m);}catch(e){}})();</script>")
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Archivo:ital,wdth,wght@0,62..125,300..900;1,62..125,300..900&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">')


def head(title, desc, root="", canonical="", og_type="website", extra=""):
    return f'''<!doctype html>
<html lang="en" data-market="us">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{HEAD_SCRIPT}
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="https://{DOMAIN}/{canonical}">
<meta property="og:type" content="{og_type}"><meta property="og:site_name" content="Bolt Flow"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}">
<meta property="og:image" content="https://{DOMAIN}/assets/og.png"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0A0A0B">
<link rel="icon" href="{root}assets/favicon.png" type="image/png"><link rel="apple-touch-icon" href="{root}assets/apple-touch-icon.png">
{FONTS}
<link rel="stylesheet" href="{root}assets/site.css">
{extra}
</head>'''


def market_switch(cls=""):
    return (f'<div class="mkt {cls}" role="group" aria-label="Market and currency">'
            '<button type="button" data-set-market="pk" aria-label="Pakistan, prices in PKR"><span>PK</span>PKR</button>'
            '<button type="button" data-set-market="us" aria-label="United States, prices in USD"><span>US</span>USD</button></div>')


def header(root="", active=""):
    nav = [("Shop all", f"{root}shop.html", "shop")] + [(CATS[k]["short"], f"{root}shop.html?cat={k}", k) for k in CATS]
    links = "".join(f'<a href="{h}"{" aria-current=page" if a == active else ""}>{escape(t)}</a>' for t, h, a in nav)
    return f'''<header class="hd" id="top">
<div class="wrap hd-in">
<a class="logo" href="{root}index.html" aria-label="Bolt Flow — home"><img class="logo-m" src="{root}assets/mark.png" alt="" width="292" height="240"><img class="logo-w" src="{root}assets/wordmark.png" alt="Bolt Flow" width="1069" height="120"></a>
<nav class="hd-nav" aria-label="Main">{links}</nav>
<div class="hd-r">
<button class="kbd-btn" type="button" data-open-search aria-label="Search products">{ico("search")}<span>Search</span><kbd>/</kbd></button>
{market_switch()}
<a class="btn btn-or btn-sm hd-cta" href="{wa("Hi Bolt Flow! I have a question.")}" target="_blank" rel="noopener">{WA_ICON}<span>WhatsApp</span></a>
<button class="burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="drawer"><i></i><i></i></button>
</div></div>
</header>
<div class="drawer" id="drawer"><div class="wrap">{links}<div class="drawer-b">{market_switch("mkt-lg")}<a class="btn btn-or" href="{wa("Hi Bolt Flow! I have a question.")}" target="_blank" rel="noopener">{WA_ICON} Chat on WhatsApp</a></div></div></div>'''


def footer(root=""):
    cats = "".join(f'<li><a href="{root}shop.html?cat={k}">{escape(v["name"])}</a></li>' for k, v in CATS.items())
    top = "".join(f'<li><a href="{root}products/{s}.html">{escape(BY[s]["name"])}</a></li>' for s in FEATURED[:5])
    return f'''<footer class="ft">
<div class="wrap">
<div class="ft-cta rv"><div><p class="eyebrow">Not sure where to start?</p><h2>Tell us what eats your week. <em>We'll point you to the right flow.</em></h2></div>
<a class="btn btn-or btn-lg" href="{wa("Hi Bolt Flow! I'm not sure which product fits — can you help?")}" target="_blank" rel="noopener">{WA_ICON} Ask on WhatsApp</a></div>
<div class="ft-grid">
<div class="ft-brand"><img src="{root}assets/logo-full.png" alt="Bolt Flow — Digital Products Store" width="837" height="520" loading="lazy"><p>AI automations, agents and SaaS tools for businesses in Pakistan and the United States.</p></div>
<div><h4>Shop</h4><ul>{cats}<li><a href="{root}shop.html">All 50 products</a></li></ul></div>
<div><h4>Popular</h4><ul>{top}</ul></div>
<div><h4>Contact</h4><ul><li><a href="{wa("Hi Bolt Flow!")}" target="_blank" rel="noopener">WhatsApp +{WHATSAPP[:2]} {WHATSAPP[2:5]} {WHATSAPP[5:]}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Pakistan · United States</li></ul>
{market_switch()}</div>
</div>
<div class="ft-base"><span>© 2026 Bolt Flow. All rights reserved.</span><span>Prices shown in <b class="pk">PKR for Pakistan</b><b class="us">USD for the United States</b> · switch any time</span></div>
</div></footer>'''


def search_modal():
    return '''<div class="sx" id="sx" hidden><div class="sx-bg" data-close-search></div>
<div class="sx-box" role="dialog" aria-modal="true" aria-label="Search products"><div class="sx-in">''' + ico("search") + '''<input id="sx-q" type="search" placeholder="Search 50 products — try 'whatsapp', 'invoice', 'crm'" autocomplete="off" spellcheck="false"><kbd data-close-search>esc</kbd></div>
<ul class="sx-list" id="sx-list" role="listbox"></ul><p class="sx-foot"><span><kbd>↑</kbd><kbd>↓</kbd> to move</span><span><kbd>enter</kbd> to open</span></p></div></div>'''


def page(title, desc, body, root="", canonical="", active="", cls="", og_type="website", ld=None):
    ldh = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ""
    return (head(title, desc, root, canonical, og_type, ldh) + f'\n<body class="{cls}">\n<a class="skip" href="#main">Skip to content</a>\n' + header(root, active)
            + f'\n<main id="main">\n{body}\n</main>\n' + footer(root) + search_modal() + f'\n<script src="{root}assets/site.js" defer></script>\n</body>\n</html>\n')


def card(p, root=""):
    c = CATS[p["cat"]]
    badge = f'<span class="badge">{escape(p["badge"])}</span>' if p.get("badge") else ""
    return (f'<a class="card spot" href="{root}products/{p["slug"]}.html" data-cat="{p["cat"]}" data-bill="{p["billing"]}" data-pk="{p["pk"]}" data-us="{p["us"]}" data-name="{escape(p["name"].lower())}" data-i="{p["id"]}">'
            f'<div class="card-v">{badge}{visual(p, root)}</div>'
            f'<div class="card-b"><p class="meta"><span>{escape(c["short"])}</span><span>{p["code"]}</span></p>'
            f'<h3>{escape(p["name"])}</h3><p class="card-t">{escape(p["tagline"])}</p>'
            f'<p class="card-f"><b class="price">{price_html(p)}</b><span class="bill">{BILL[p["billing"]]}</span>{ARROW}</p></div></a>')


# ---------------------------------------------------------------- home
def home():
    cats_h = ""
    for i, (k, c) in enumerate(CATS.items()):
        ps = [p for p in PRODUCTS if p["cat"] == k]
        lo = min(ps, key=lambda p: p["pk"])
        rep = ps[0]
        cats_h += (f'<a class="bento b{i} spot rv" href="shop.html?cat={k}"><div class="bento-t"><p class="meta"><span>{c["code"]}</span><span>{len(ps)} products</span></p>'
                   f'<h3>{escape(c["name"])}</h3><p>{escape(c["blurb"])}</p><p class="bento-p">{"from " if rep["billing"] != "project" else ""}{price_html(lo)}</p></div>'
                   f'<div class="bento-v">{visual(rep)}</div><span class="bento-go">Browse {escape(c["short"])} {ARROW}</span></a>')
    feat = "".join(card(BY[s]) for s in FEATURED)
    saas = [p for p in PRODUCTS if p["cat"] == "saas"]
    tabs = "".join(f'<button type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}" data-tab="{i}"><span class="tn">{escape(p["name"])}</span><span class="tt">{escape(p["tagline"])}</span><span class="tp">{price_html(p)}</span></button>' for i, p in enumerate(saas))
    panes = "".join(f'<div class="pane{" on" if i == 0 else ""}" data-pane="{i}">{visual(p)}<div class="pane-f"><ul>{"".join(f"<li>{CK}{escape(f)}</li>" for f in p["features"][:4])}</ul><a class="btn btn-ghost" href="products/{p["slug"]}.html">View {escape(p["name"])} {ARROW}</a></div></div>' for i, p in enumerate(saas))
    integrations = ["n8n", "Make", "Zapier", "OpenAI", "Claude", "WhatsApp Business", "Shopify", "WooCommerce", "Google Sheets", "HubSpot", "Stripe", "Notion", "Slack", "Gmail", "Meta Ads", "Twilio"]
    marq = "".join(f"<span>{escape(t)}</span>" for t in integrations * 2)
    faq = [("Which market am I in?", "Use the PKR / USD switch at the top. Pakistan: prices in rupees, orders and payment (JazzCash, Easypaisa or bank transfer) over WhatsApp. United States: prices in dollars with card checkout. The site remembers your choice."),
           ("How do I receive a digital product?", "Automations, agents and kits are delivered as files — workflow (.json), setup guide, templates — right after payment, by email or WhatsApp."),
           ("Do I need to code?", "No. Automations import into n8n or Make and come with a step-by-step guide. If you'd rather not set anything up, every automation and agent has a done-for-you option."),
           ("How do SaaS subscriptions work?", "The Bolt apps are hosted — nothing to install. They're billed monthly in your market's currency, and you can stop at the end of any month."),
           ("What else will I pay for?", "Some products use your own accounts — for example an OpenAI API key, n8n plan or WhatsApp Business Platform. Each product page lists exactly what it needs."),
           ("Do the bots talk to customers on their own?", "They answer from your own information and hand conversations to a person when needed. Anything sensitive — refunds, complaints, hiring decisions — goes to your team.")]
    faqh = "".join(f'<details class="rv"><summary>{escape(q)}<span class="pm" aria-hidden="true"></span></summary><p>{escape(a)}</p></details>' for q, a in faq)
    ins = [("WhatsApp", 12), ("Web form", 37), ("Gmail", 62), ("Shopify", 87)]
    outs = [("CRM", 12), ("Sheets", 37), ("Slack", 62), ("Invoices", 87)]
    paths = "".join(f'<path id="pi{i}" d="M120 {y*4.8:.0f} C 200 {y*4.8:.0f}, 200 240, 254 240"/>' for i, (_, y) in enumerate(ins)) + \
            "".join(f'<path id="po{i}" d="M346 240 C 400 240, 400 {y*4.8:.0f}, 480 {y*4.8:.0f}"/>' for i, (_, y) in enumerate(outs))
    pulses = "".join(f'<circle r="3.6" class="pulse"><animateMotion dur="2.8s" begin="-{2.8 - i*0.7:.1f}s" repeatCount="indefinite" keyPoints="0;1" keyTimes="0;1" calcMode="spline" keySplines=".45 0 .25 1"><mpath href="#pi{i}"/></animateMotion></circle>'
                     f'<circle r="3.6" class="pulse"><animateMotion dur="2.8s" begin="-{(2.8 - i*0.7 + 1.4) % 2.8:.1f}s" repeatCount="indefinite" keyPoints="0;1" keyTimes="0;1" calcMode="spline" keySplines=".45 0 .25 1"><mpath href="#po{i}"/></animateMotion></circle>' for i in range(4))
    pills = "".join(f'<span class="pill in" style="top:{y}%">{escape(t)}</span>' for t, y in ins) + "".join(f'<span class="pill out" style="top:{y}%">{escape(t)}</span>' for t, y in outs)
    log = [("WhatsApp", "Order #2291 confirmed · COD verified", "Order → Sheet → WhatsApp"), ("Web form", "Lead scored 5/5 · added to CRM · alert sent", "Lead Capture → CRM"),
           ("Gmail", "12 emails labelled · 4 reply drafts ready", "AI Inbox Triage"), ("Shopify", "Weekly report sent · revenue, orders, ad spend", "Weekly KPI Report")]
    log_json = escape(json.dumps(log))
    body = f'''
<section class="hero">
<div class="hero-grid" aria-hidden="true"></div>
<div class="wrap hero-in">
<div class="hero-copy">
<p class="eyebrow chip"><span class="dot"></span>AI automations · agents · SaaS <b>Pakistan &amp; United States</b></p>
<h1 class="h-xl"><span class="ln"><span>Plug in AI.</span></span><span class="ln"><span>Power</span></span><span class="ln"><span>every <em>flow.</em></span></span></h1>
<p class="lede">50 ready-to-run automations, AI agents, SaaS tools and templates — priced for Pakistan in rupees and for the US in dollars. Buy once or subscribe, set up in a day, keep a person in the loop.</p>
<div class="hero-cta"><a class="btn btn-or btn-lg mag" href="shop.html">Explore 50 products {ARROW}</a><a class="btn btn-ghost btn-lg" href="#done-for-you">Get it built for you</a></div>
<dl class="hero-facts"><div><dt>50</dt><dd>products</dd></div><div><dt>5</dt><dd>categories</dd></div><div><dt>2</dt><dd>markets · PKR &amp; USD</dd></div></dl>
</div>
<div class="hero-vis">
<div class="console spot">
<div class="console-bar"><i></i><i></i><i></i><span>bolt-flow · live</span><em><b></b>running</em></div>
<div class="circuit"><svg viewBox="0 0 600 480" preserveAspectRatio="none" aria-hidden="true"><g class="wires">{paths}</g><g class="wires glow">{paths.replace('id="', 'data-x="')}</g>{pulses}</svg>
{pills}<div class="hub"><img src="assets/mark.png" alt="" width="292" height="240"><span class="ring"></span><span class="ring r2"></span></div></div>
<ul class="console-log" id="clog" data-log="{log_json}"><li><span class="t">00:00:01</span><span class="s">{escape(log[0][0])}</span><b>{escape(log[0][1])}</b></li></ul>
</div></div>
</div>
<div class="marquee" aria-label="Works with"><div class="mq-track">{marq}</div></div>
</section>

<section class="sec" id="categories"><div class="wrap">
<div class="sec-h"><div class="rv"><p class="eyebrow">Five shelves</p><h2 class="h-l">Everything a modern business <em>automates.</em></h2></div><p class="sec-sub rv">Pick a ready-made flow, subscribe to a Bolt app, grab a template — or have us build the whole thing inside your accounts.</p></div>
<div class="bentos">{cats_h}</div></div></section>

<section class="sec sec-tight" id="featured"><div class="wrap">
<div class="sec-h"><div class="rv"><p class="eyebrow">Most requested</p><h2 class="h-l">Start with what <em>moves the needle.</em></h2></div>
<div class="car-nav rv"><button type="button" class="ib" data-car="-1" aria-label="Previous">{ARROW}</button><button type="button" class="ib" data-car="1" aria-label="Next">{ARROW}</button><a class="link" href="shop.html">All 50 products {ARROW}</a></div></div>
<div class="car" id="car">{feat}</div></div></section>

<section class="sec band" id="saas"><div class="wrap">
<div class="sec-h"><div class="rv"><p class="eyebrow">The Bolt apps</p><h2 class="h-l">Ten SaaS tools. <em>One family.</em></h2></div><p class="sec-sub rv">Hosted, fast and built for teams that sell on WhatsApp, Instagram and the web. Billed monthly in <span class="pk">PKR</span><span class="us">USD</span>.</p></div>
<div class="saas rv"><div class="saas-tabs" role="tablist" aria-label="Bolt apps">{tabs}</div><div class="saas-panes">{panes}</div></div>
</div></section>

<section class="sec" id="how"><div class="wrap">
<div class="sec-h"><div class="rv"><p class="eyebrow">How it works</p><h2 class="h-l">From checkout to <em>running</em> in a day.</h2></div></div>
<ol class="steps3" id="steps3"><li class="rv"><span class="n">01</span><h3>Pick &amp; pay</h3><p>Choose a product. <span class="pk">Order on WhatsApp and pay by JazzCash, Easypaisa or bank transfer.</span><span class="us">Check out securely by card.</span></p></li>
<li class="rv"><span class="n">02</span><h3>Connect</h3><p>Import the workflow or open your Bolt app, connect your accounts and follow the guide — every step is written down.</p></li>
<li class="rv"><span class="n">03</span><h3>Switch it on</h3><p>Test with real examples, keep a person where it matters, go live. Stuck? We're one message away.</p></li></ol>
</div></section>

<section class="sec sec-tight" id="markets"><div class="wrap">
<div class="sec-h"><div class="rv"><p class="eyebrow">Two markets, one store</p><h2 class="h-l">Local where it counts. <em>Global</em> where it scales.</h2></div></div>
<div class="mk2">
<div class="mkc rv" data-m="pk"><div class="mkc-h"><span class="code">PK</span><h3>Pakistan</h3><span class="cur">PKR</span></div><ul><li>{ico("check")}Prices in rupees</li><li>{ico("check")}Order and support on WhatsApp</li><li>{ico("check")}JazzCash · Easypaisa · Bank transfer</li><li>{ico("check")}English + Roman Urdu where it helps</li></ul><button type="button" class="btn btn-ghost btn-block" data-set-market="pk">Show PKR prices</button></div>
<div class="mkc rv" data-m="us"><div class="mkc-h"><span class="code">US</span><h3>United States</h3><span class="cur">USD</span></div><ul><li>{ico("check")}Prices in dollars</li><li>{ico("check")}Secure card checkout</li><li>{ico("check")}Instant download for digital products</li><li>{ico("check")}Built around US tools and time zones</li></ul><button type="button" class="btn btn-ghost btn-block" data-set-market="us">Show USD prices</button></div>
</div></div></section>

<section class="sec" id="done-for-you"><div class="wrap">
<div class="dfy spot rv"><div class="dfy-c"><p class="eyebrow">Done-for-you</p><h2 class="h-l">Rather not set it up? <em>We'll build it.</em></h2>
<p>Bots, CRMs, voice agents, websites and full SaaS MVPs — built inside your accounts, tested with your team and handed over with training.</p>
<div class="hero-cta"><a class="btn btn-or btn-lg" href="shop.html?cat=dfy">See done-for-you {ARROW}</a><a class="btn btn-ghost btn-lg" href="products/dfy-automation-audit.html">Start with an audit</a></div></div>
<div class="dfy-v">{visual(BY["dfy-whatsapp-bot"])}</div></div>
</div></section>

<section class="sec" id="faq"><div class="wrap faq-w">
<div class="rv faq-s"><p class="eyebrow">FAQ</p><h2 class="h-l">Straight <em>answers.</em></h2><p class="sec-sub">Anything else — message us on WhatsApp or email {EMAIL}.</p></div>
<div class="faq">{faqh}</div></div></section>
'''
    ld = {"@context": "https://schema.org", "@graph": [{"@type": "Organization", "name": "Bolt Flow", "url": f"https://{DOMAIN}/", "logo": f"https://{DOMAIN}/assets/icon-512.png"},
                                                     {"@type": "WebSite", "name": "Bolt Flow", "url": f"https://{DOMAIN}/"},
                                                     {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]}
    return page("Bolt Flow — AI automations, agents & SaaS for Pakistan and the US",
                "50 ready-to-run AI automations, AI agents, SaaS tools and templates. Prices in PKR for Pakistan and USD for the United States.", body, "", "", "", "home", ld=ld)


# ---------------------------------------------------------------- shop
def shop():
    chips = '<button type="button" class="chip on" data-cat="all">All <sup>50</sup></button>' + "".join(
        f'<button type="button" class="chip" data-cat="{k}">{escape(c["name"])} <sup>{sum(1 for p in PRODUCTS if p["cat"] == k)}</sup></button>' for k, c in CATS.items())
    cards = "".join(card(p) for p in PRODUCTS)
    body = f'''
<section class="shop-h"><div class="wrap">
<nav class="crumb" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><b>Shop</b></nav>
<div class="sec-h"><div><p class="eyebrow">The catalogue</p><h1 class="h-l">All products <span class="count" id="count">50</span></h1></div>
<p class="sec-sub">Automations, agents, SaaS, kits and done-for-you builds. Prices in <span class="pk">PKR — switch to USD at the top.</span><span class="us">USD — switch to PKR at the top.</span></p></div>
<div class="toolbar" id="toolbar">
<div class="chips" role="tablist" aria-label="Category">{chips}</div>
<div class="tools">
<label class="search">{ico("search")}<input id="q" type="search" placeholder="Search products" autocomplete="off" aria-label="Search products"></label>
<div class="seg" role="group" aria-label="Billing"><button type="button" class="on" data-bill="all">Any</button><button type="button" data-bill="once">One-time</button><button type="button" data-bill="month">Monthly</button><button type="button" data-bill="project">Project</button></div>
<label class="sel"><span class="sr">Sort</span><select id="sort" aria-label="Sort"><option value="feat">Recommended</option><option value="low">Price: low to high</option><option value="high">Price: high to low</option><option value="az">Name A–Z</option></select></label>
</div></div></div></section>
<section class="sec sec-shop"><div class="wrap"><div class="grid" id="grid">{cards}</div>
<div class="empty" id="empty" hidden><h3>No products match.</h3><p>Try another word or clear the filters.</p><button type="button" class="btn btn-ghost" id="clear">Clear filters</button></div></div></section>
'''
    ld = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": p["id"], "url": f"https://{DOMAIN}/products/{p['slug']}.html", "name": p["name"]} for p in PRODUCTS]}
    return page("Shop all 50 products — Bolt Flow", "Browse 50 AI automations, AI agents, SaaS tools, templates and done-for-you builds. PKR and USD pricing.", body, "", "shop.html", "shop", "shop", ld=ld)


# ---------------------------------------------------------------- product page
INCLUDED = {"auto": ["Importable workflow file (.json) for n8n", "Make blueprint where available", "Step-by-step setup guide (PDF)", "Google Sheets template", "Prompt + test checklist", "Setup help on WhatsApp or email"],
            "agents": ["Agent workflow + system prompt", "Knowledge base template", "Channel / widget setup guide", "20 test conversations", "Guardrails and handoff rules", "Setup help on WhatsApp or email"],
            "saas": ["Hosted app — nothing to install", "All features in the plan", "Updates included", "Onboarding guide", "Support on WhatsApp and email", "Stop at the end of any month"],
            "kits": ["Instant download", "Editable files", "Quick-start guide", "Examples you can copy", "Free updates"],
            "dfy": ["Discovery call and written scope", "Build inside your own accounts", "Testing with your team", "Handover and training session", "14 days of post-launch fixes"]}
HOW = {"auto": [("Import", "Import the workflow into n8n (cloud or self-hosted) and open the Settings node."), ("Connect", "Connect your accounts and pick your sheet — the guide shows every click."), ("Test & run", "Run the test checklist with real examples, then switch it on.")],
       "agents": [("Load your knowledge", "Fill the knowledge template with your products, prices and policies."), ("Connect the channel", "Connect WhatsApp, Instagram, your website or phone line using the guide."), ("Test & launch", "Run the 20 test conversations, check the handoff, go live.")],
       "saas": [("Subscribe", "Pick your plan in PKR or USD and get your login."), ("Connect", "Connect your channels or import your data in a few minutes."), ("Work", "Invite your team and use it every day — updates arrive automatically.")],
       "kits": [("Download", "Get the files right after payment."), ("Customise", "Fill the brackets and adjust to your business."), ("Use it", "Follow the quick-start guide and put it to work the same day.")],
       "dfy": [("Discovery", "A call to map your goals, tools and what success looks like."), ("Build", "We build and test inside your accounts with weekly check-ins."), ("Handover", "Training for your team, documentation and 14 days of fixes.")]}
SPECS = {"auto": [("Delivery", "Instant — files by email or WhatsApp"), ("Platform", "n8n (cloud or self-hosted)"), ("Skill level", "No-code, guided"), ("Licence", "Your business + client work")],
         "agents": [("Delivery", "Files + setup guide"), ("Platform", "n8n + your channel"), ("Skill level", "No-code, guided"), ("Licence", "Your business + client work")],
         "saas": [("Delivery", "Hosted — log in and go"), ("Billing", "Monthly"), ("Skill level", "No setup needed"), ("Support", "WhatsApp + email")],
         "kits": [("Delivery", "Instant download"), ("Format", "Docs · Sheets · Notion · PDF"), ("Skill level", "Beginner-friendly"), ("Licence", "Your business use")],
         "dfy": [("Delivery", "Built in your accounts"), ("Timeline", "See the plan above"), ("Pricing", "Fixed quote after discovery"), ("After launch", "14 days of fixes")]}
FAQS = {"auto": [("Do I need n8n?", "Yes — n8n cloud or a self-hosted n8n. The guide covers both. A Make blueprint is included where the workflow allows it."),
                 ("What other costs are there?", "Your own tool plans and usage, such as an OpenAI API key. Small volumes usually cost little; the guide shows how to set a monthly limit.")],
        "agents": [("Will it make things up?", "It answers only from the knowledge you load and hands off when the answer isn't there. You test it with 20 conversations before going live."),
                   ("Which channels does it work on?", "The channel listed on this page — WhatsApp and Instagram through the official Meta platforms, websites through a small embed.")],
        "saas": [("Is there a contract?", "No. It's billed monthly and you can stop at the end of any month."),
                 ("Can my team use it?", "Yes — invite teammates from the settings page.")],
        "kits": [("What format are the files?", "Google Docs / Sheets, Notion or PDF depending on the kit — all listed under 'What's included'."),
                 ("Can I edit everything?", "Yes. Every template is editable and yours to adapt for your business.")],
        "dfy": [("How is the price decided?", "The price shown is a starting point. After the discovery call you get a fixed quote and scope in writing."),
                ("Who owns what you build?", "You do. Everything is built inside your own accounts and handed over with documentation.")]}


def product(p):
    c = CATS[p["cat"]]
    pkh, pkl, ush, usl = buy_links(p)
    ext_pk = ' target="_blank" rel="noopener"'
    ext_us = ' target="_blank" rel="noopener"' if (p["billing"] == "project" or not CHECKOUT.get(p["slug"])) else ""
    feats = "".join(f'<li class="rv">{ico("check")}<span>{escape(f)}</span></li>' for f in p["features"])
    inc = "".join(f'<li>{ico("check")}{escape(x)}</li>' for x in INCLUDED[p["cat"]])
    how = "".join(f'<li class="rv"><span class="n">0{i}</span><h3>{escape(t)}</h3><p>{escape(d)}</p></li>' for i, (t, d) in enumerate(HOW[p["cat"]], 1))
    stack = "".join(f'<li>{escape(s)}</li>' for s in p["stack"])
    specs = [("Product code", p["code"]), ("Category", c["name"]), ("Billing", BILL[p["billing"]])] + SPECS[p["cat"]]
    spec_h = "".join(f'<div><dt>{escape(a)}</dt><dd>{escape(b)}</dd></div>' for a, b in specs)
    faq = FAQS[p["cat"]] + [("How do I pay?", "Pakistan: order on WhatsApp and pay by JazzCash, Easypaisa or bank transfer. United States: secure card checkout. Use the PKR / USD switch to see your price."),
                            ("Can I ask a question first?", "Of course — message us on WhatsApp or email and a person will reply.")]
    faqh = "".join(f'<details class="rv"><summary>{escape(q)}<span class="pm" aria-hidden="true"></span></summary><p>{escape(a)}</p></details>' for q, a in faq)
    rel = [x for x in PRODUCTS if x["cat"] == p["cat"] and x["slug"] != p["slug"]]
    k = PRODUCTS.index(p)
    rel = (rel[k % len(rel):] + rel[:k % len(rel)])[:3]
    relh = "".join(card(x, "../") for x in rel)
    idx = p["id"] - 1
    prev_p, next_p = PRODUCTS[idx - 1], PRODUCTS[(idx + 1) % 50]
    bill_note = {"once": "one-time payment", "month": "billed monthly", "project": "starting price · fixed quote after discovery"}[p["billing"]]
    pay = '<span class="pk">JazzCash · Easypaisa · Bank transfer</span><span class="us">' + ("Secure card checkout" if p["billing"] != "project" else "Invoice after scope") + "</span>"
    body = f'''
<div class="wrap">
<nav class="crumb" aria-label="Breadcrumb"><a href="../index.html">Home</a><span>/</span><a href="../shop.html">Shop</a><span>/</span><a href="../shop.html?cat={p["cat"]}">{escape(c["name"])}</a><span>/</span><b>{escape(p["name"])}</b></nav>
<section class="pd">
<div class="pd-l">
<div class="pd-v spot">{f'<span class="badge">{escape(p["badge"])}</span>' if p.get("badge") else ""}{visual(p, "../")}</div>
<div class="pd-inc"><h2>What's included</h2><ul>{inc}</ul></div>
</div>
<aside class="pd-r" id="buy">
<p class="meta"><span>{escape(c["name"])}</span><span>{p["code"]}</span></p>
<h1>{escape(p["name"])}</h1>
<p class="pd-tag">{escape(p["tagline"])}</p>
<div class="pd-price"><b>{price_html(p, True)}</b><span>{bill_note}</span></div>
<div class="pd-mkt"><span>Showing prices for</span>{market_switch()}</div>
<a class="btn btn-or btn-lg btn-block pk" id="buy-pk" href="{pkh}"{ext_pk}>{WA_ICON} {pkl}</a>
<a class="btn btn-or btn-lg btn-block us" id="buy-us" href="{ush}"{ext_us}>{usl} {ARROW}</a>
<a class="btn btn-ghost btn-block" href="{wa(f"Hi Bolt Flow! I have a question about {p['name']} ({p['code']}).")}" target="_blank" rel="noopener">Ask a question first</a>
<ul class="pd-trust"><li>{ico("check")}{pay}</li><li>{ico("check")}{"Instant delivery" if p["billing"] == "once" else ("Hosted, nothing to install" if p["billing"] == "month" else "Built in your accounts")}</li><li>{ico("check")}Real people on support</li></ul>
</aside>
</section>

<section class="pd-sec"><div class="pd-2">
<div class="rv"><p class="eyebrow">Overview</p><h2 class="h-m">{escape(p["tagline"])}</h2><p class="pd-desc">{escape(p["desc"])}</p></div>
<ul class="feat">{feats}</ul></div></section>

<section class="pd-sec"><div class="rv"><p class="eyebrow">How it works</p><h2 class="h-m">Three steps to <em>live.</em></h2></div><ol class="steps3">{how}</ol></section>

<section class="pd-sec"><div class="pd-2">
<div class="rv"><p class="eyebrow">Works with</p><h2 class="h-m">Integrations</h2><ul class="stack">{stack}</ul></div>
<div class="rv"><p class="eyebrow">Details</p><h2 class="h-m">Specs</h2><dl class="specs">{spec_h}</dl></div></div></section>

<section class="pd-sec faq-w"><div class="rv faq-s"><p class="eyebrow">FAQ</p><h2 class="h-m">Good to <em>know.</em></h2></div><div class="faq">{faqh}</div></section>

<section class="pd-sec"><div class="sec-h"><div class="rv"><p class="eyebrow">More {escape(c["short"].lower())}</p><h2 class="h-m">You might also need</h2></div><a class="link rv" href="../shop.html?cat={p["cat"]}">All {escape(c["name"].lower())} {ARROW}</a></div><div class="grid g3">{relh}</div></section>

<nav class="pn" aria-label="More products"><a href="{prev_p["slug"]}.html"><small>← Previous · {prev_p["code"]}</small><b>{escape(prev_p["name"])}</b></a><a href="{next_p["slug"]}.html"><small>Next · {next_p["code"]} →</small><b>{escape(next_p["name"])}</b></a></nav>
</div>
<div class="sticky" id="sticky"><div class="wrap sticky-in"><span><b>{escape(p["name"])}</b><em>{price_html(p)}</em></span>
<a class="btn btn-or pk" href="{pkh}"{ext_pk}>{WA_ICON} {"Order" if p["billing"] == "once" else ("Subscribe" if p["billing"] == "month" else "Quote")}</a><a class="btn btn-or us" href="{ush}"{ext_us}>{"Buy now" if p["billing"] == "once" else ("Subscribe" if p["billing"] == "month" else "Quote")}</a></div></div>
'''
    offers = [{"@type": "Offer", "price": p["us"], "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": f"https://{DOMAIN}/products/{p['slug']}.html"},
              {"@type": "Offer", "price": p["pk"], "priceCurrency": "PKR", "availability": "https://schema.org/InStock", "url": f"https://{DOMAIN}/products/{p['slug']}.html"}]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Product", "name": p["name"], "sku": p["code"], "description": p["desc"], "brand": {"@type": "Brand", "name": "Bolt Flow"}, "image": f"https://{DOMAIN}/assets/og.png", "offers": offers},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": f"https://{DOMAIN}/"},
                                                         {"@type": "ListItem", "position": 2, "name": "Shop", "item": f"https://{DOMAIN}/shop.html"},
                                                         {"@type": "ListItem", "position": 3, "name": p["name"]}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]}
    return page(f"{p['name']} — {c['name']} | Bolt Flow", f"{p['tagline']} {p['desc'][:110]}", body, "../", f"products/{p['slug']}.html", p["cat"], "pdp", "product", ld)


def notfound():
    body = f'''<section class="nf"><div class="wrap"><p class="eyebrow">404</p><h1 class="h-xl">Lost the <em>flow.</em></h1><p class="lede">This page doesn't exist — but 50 products do.</p>
<div class="hero-cta"><a class="btn btn-or btn-lg" href="/shop.html">Go to the shop {ARROW}</a><a class="btn btn-ghost btn-lg" href="/index.html">Home</a></div></div></section>'''
    return page("Page not found — Bolt Flow", "This page doesn't exist.", body, "/", "404.html", "", "nfp")


# ---------------------------------------------------------------- write
def main():
    for d in ("products",):
        shutil.rmtree(os.path.join(OUT, d), ignore_errors=True)
        os.makedirs(os.path.join(OUT, d))
    w = lambda rel, s: open(os.path.join(OUT, rel), "w", encoding="utf-8").write(s)
    w("index.html", home())
    w("shop.html", shop())
    w("404.html", notfound())
    for p in PRODUCTS:
        w(f"products/{p['slug']}.html", product(p))
    idx = [dict(s=p["slug"], n=p["name"], c=CATS[p["cat"]]["short"], t=p["tagline"], k=" ".join([p["name"], p["tagline"], p["desc"], " ".join(p["stack"]), CATS[p["cat"]]["name"]]).lower(),
                pk=("from " if p["billing"] == "project" else "") + pk(p["pk"]) + ("/mo" if p["billing"] == "month" else ""),
                us=("from " if p["billing"] == "project" else "") + us(p["us"]) + ("/mo" if p["billing"] == "month" else "")) for p in PRODUCTS]
    js = open(os.path.join(HERE, "src", "site.js")).read().replace("/*INDEX*/[]", json.dumps(idx, ensure_ascii=False))
    w("assets/site.js", js)
    shutil.copy(os.path.join(HERE, "src", "site.css"), os.path.join(OUT, "assets", "site.css"))
    urls = ["", "shop.html"] + [f"products/{p['slug']}.html" for p in PRODUCTS]
    w("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>https://{DOMAIN}/{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    w("robots.txt", f"User-agent: *\nAllow: /\nSitemap: https://{DOMAIN}/sitemap.xml\n")
    w("_headers", "/assets/*\n  Cache-Control: public, max-age=604800\n")
    print("built", len(PRODUCTS) + 3, "pages")


if __name__ == "__main__":
    main()
