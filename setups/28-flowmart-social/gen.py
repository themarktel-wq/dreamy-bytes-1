"""Render the Flow Mart social kit: logo pack, 30 posts, ads in 3 sizes, strategy PDF + calendar XLSX.
Usage: python3 gen.py [posts|ads|logo|docs|all] [--only N]"""
import json
import os
import re
import subprocess
import sys
from html import escape

import brand as B
import content as C

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "build", "Flow-Mart-Social-Kit")
TMP = os.path.join(HERE, "build", "_html")

CSS = f"""
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:var(--w);height:var(--h);overflow:hidden;font-family:Inter,sans-serif;-webkit-font-smoothing:antialiased}}
.fr{{position:relative;width:var(--w);height:var(--h);overflow:hidden;display:flex;flex-direction:column;padding:var(--pad)}}
.dark{{background:{B.BLACK};color:#fff;--mut:{B.MUT};--card:rgba(255,255,255,.045);--bd:rgba(255,255,255,.10);--hi1:{B.P3};--hi2:{B.P2};--chip:rgba(167,139,250,.14);--chipc:{B.P4}}}
.light{{background:{B.LAV};color:{B.INK};--mut:#5D5873;--card:#fff;--bd:#E4DDFB;--hi1:{B.P1};--hi2:{B.P2};--chip:#EDE7FF;--chipc:{B.P1}}}
.purple{{background:linear-gradient(150deg,#3B0F7A 0%,#6D28D9 52%,#9D5CF7 100%);color:#fff;--mut:rgba(255,255,255,.78);--card:rgba(255,255,255,.10);--bd:rgba(255,255,255,.22);--hi1:#fff;--hi2:#fff;--chip:rgba(255,255,255,.16);--chipc:#fff}}
.bgfx{{position:absolute;inset:0;pointer-events:none;z-index:0}}
.dark .bgfx{{background:radial-gradient(60% 45% at 92% 0%,rgba(124,58,237,.42),transparent 70%),radial-gradient(45% 35% at 0% 100%,rgba(109,40,217,.30),transparent 70%)}}
.dark .bgfx::after{{content:"";position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);background-size:72px 72px;-webkit-mask-image:radial-gradient(70% 60% at 70% 30%,#000,transparent)}}
.light .bgfx{{background:radial-gradient(55% 40% at 100% 0%,rgba(139,92,246,.20),transparent 70%),radial-gradient(40% 30% at 0% 100%,rgba(167,139,250,.18),transparent 70%)}}
.purple .bgfx{{background:radial-gradient(50% 40% at 100% 0%,rgba(255,255,255,.22),transparent 70%)}}
.purple .bgfx::after{{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.12) 1.5px,transparent 1.6px);background-size:36px 36px;-webkit-mask-image:linear-gradient(180deg,#000,transparent 70%)}}
.fr>*{{position:relative;z-index:1}}
.hd{{display:flex;align-items:center;justify-content:space-between;gap:20px}}
.pill{{font-family:Poppins;font-weight:600;font-size:calc(22px*var(--s));letter-spacing:.06em;text-transform:uppercase;padding:calc(10px*var(--s)) calc(20px*var(--s));border-radius:999px;background:var(--chip);color:var(--chipc);border:1px solid var(--bd)}}
.main{{flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0}}
h1{{font-family:Poppins;font-weight:800;letter-spacing:-.035em;line-height:1.04}}
.hl{{background:linear-gradient(92deg,var(--hi1),var(--hi2));-webkit-background-clip:text;background-clip:text;color:transparent;font-style:italic;padding-right:.06em}}
.purple .wmm{{background:none!important;-webkit-text-fill-color:#DDD6FE;color:#DDD6FE!important}}
.purple .hl{{color:#fff;background:none;-webkit-text-fill-color:#fff;text-decoration:underline;text-decoration-color:rgba(255,255,255,.5);text-decoration-thickness:.07em;text-underline-offset:.12em}}
.sub{{color:var(--mut);line-height:1.45;font-weight:500}}
.ft{{display:flex;align-items:center;justify-content:space-between;font-family:Poppins;font-weight:600;font-size:calc(24px*var(--s));color:var(--mut);padding-top:calc(26px*var(--s));border-top:1px solid var(--bd)}}
.ft b{{color:inherit;font-weight:600}}
.ft .go{{display:flex;align-items:center;gap:10px;color:var(--chipc)}}
.card{{background:var(--card);border:1px solid var(--bd);border-radius:calc(28px*var(--s))}}
.light .card{{box-shadow:0 20px 50px -30px rgba(76,29,149,.35)}}
.itile{{flex:none;display:grid;place-items:center;border-radius:calc(18px*var(--s));background:linear-gradient(140deg,{B.P3},{B.P1});color:#fff;box-shadow:0 10px 30px -10px rgba(124,58,237,.8)}}
.purple .itile{{background:#fff;color:{B.P1};box-shadow:none}}
.btn{{display:inline-flex;align-items:center;gap:12px;font-family:Poppins;font-weight:700;border-radius:999px;background:linear-gradient(92deg,{B.P2},{B.P1});color:#fff;box-shadow:0 14px 40px -12px rgba(124,58,237,.9)}}
.purple .btn{{background:#fff;color:{B.P1};box-shadow:0 14px 40px -14px rgba(0,0,0,.5)}}
.mono{{font-family:'JetBrains Mono',monospace}}
/* workflow canvas */
.canvas{{position:relative;border-radius:calc(30px*var(--s));overflow:hidden}}
.dark .canvas,.purple .canvas{{background:rgba(10,8,18,.72);border:1px solid rgba(255,255,255,.12)}}
.light .canvas{{background:#fff;border:1px solid var(--bd);box-shadow:0 30px 60px -36px rgba(76,29,149,.45)}}
.canvas::before{{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(139,92,246,.28) 1.4px,transparent 1.5px);background-size:26px 26px;opacity:.6}}
.cbar{{position:relative;display:flex;align-items:center;gap:10px;padding:calc(18px*var(--s)) calc(24px*var(--s));border-bottom:1px solid var(--bd);font-size:calc(20px*var(--s));color:var(--mut)}}
.cbar i{{width:12px;height:12px;border-radius:50%;background:var(--bd)}}
.cbar .live{{margin-left:auto;display:flex;align-items:center;gap:8px;color:#34D399}}.cbar .live::before{{content:"";width:10px;height:10px;border-radius:50%;background:#34D399;box-shadow:0 0 0 5px rgba(52,211,153,.2)}}
.nodes{{position:relative;display:flex;align-items:stretch;gap:0;padding:calc(34px*var(--s)) calc(26px*var(--s))}}
.node{{flex:1;min-width:0;display:flex;flex-direction:column;align-items:center;text-align:center;gap:calc(12px*var(--s))}}
.node b{{font-family:Poppins;font-weight:700;font-size:calc(21px*var(--s));line-height:1.15}}
.node small{{font-size:calc(16.5px*var(--s));color:var(--mut);line-height:1.25}}
.link{{flex:none;width:calc(34px*var(--s));height:2px;margin-top:calc(42px*var(--s));background:repeating-linear-gradient(90deg,{B.P2} 0 8px,transparent 8px 14px)}}
.node.last .itile{{background:linear-gradient(140deg,#34D399,#059669);box-shadow:0 10px 30px -10px rgba(16,185,129,.7)}}
.purple .node.last .itile{{background:#fff;color:#059669}}
"""


def hl(t):
    return re.sub(r"\[\[(.+?)\]\]", r'<span class="hl">\1</span>', escape(t))


def S(v, s):
    return f"{v * s:.0f}px"


def canvas(key, s, compact=False):
    p = C.P[key]
    n = p["nodes"]
    it = 84 if not compact else 70
    nodes = ""
    for i, (ic, t, sm) in enumerate(n):
        if i:
            nodes += '<span class="link"></span>'
        nodes += (f'<div class="node{" last" if i == len(n) - 1 else ""}"><span class="itile" style="width:{S(it, s)};height:{S(it, s)}">{B.icon(ic, it * s * 0.46)}</span>'
                  f'<b>{escape(t)}</b>' + ("" if compact else f'<small>{escape(sm)}</small>') + '</div>')
    return (f'<div class="canvas"><div class="cbar"><i></i><i></i><i></i><span class="mono" style="margin-left:10px">{escape(p["name"].lower().replace(" ", "-").replace("→", "to"))}.json</span>'
            f'<span class="live">Active</span></div><div class="nodes">{nodes}</div></div>')


def header(tag, s, dark=True):
    return f'<div class="hd">{B.lockup(int(64 * s), int(34 * s), dark, "h")}' + (f'<span class="pill">{escape(tag)}</span>' if tag else "") + '</div>'


def footer(s, right="Link in bio"):
    return f'<div class="ft"><b>{C.SITE}</b><span class="go">{escape(right)} {B.icon("send", 24 * s)}</span></div>'


def body(it, W, H, ad=False):
    tall = H / W > 1.6
    sq = H == W
    s = W / 1080 * (1.13 if tall else 1)
    th = it.get("theme", "dark")
    dark = th != "light"
    k = it["kind"]
    padv = "190px 80px 250px" if tall else f"{S(76, s)}"
    deco = ""
    tag = it.get("tag", "")
    m = ""
    if k == "hook":
        m = (f'<h1 style="font-size:{S(94 if not sq else 84, s)}">{hl(it["head"])}</h1><p class="sub" style="font-size:{S(33, s)};margin:{S(30, s)} 0 {S(54, s)};max-width:{S(860, s)}">{escape(it["sub"])}</p>'
             + canvas(it["flow"], s))
    elif k == "product":
        p = C.P[it["p"]]
        hs = 92 if not sq else 78
        m = (f'<div style="display:flex;align-items:center;gap:{S(18, s)};margin-bottom:{S(22, s)}"><span class="itile" style="width:{S(64, s)};height:{S(64, s)}">{B.icon(p["icon"], 32 * s)}</span>'
             f'<span class="mono" style="font-size:{S(22, s)};color:var(--mut)">n8n workflow · setup guide included</span></div>'
             f'<h1 style="font-size:{S(hs, s)}">{escape(p["name"]).replace("→", "<span class=hl>→</span>")}</h1>'
             f'<p class="sub" style="font-size:{S(33, s)};margin:{S(22, s)} 0 {S(tall and 70 or 44, s)}">{escape(p["line"])}</p>' + canvas(it["p"], s, compact=sq)
             + f'<div style="display:flex;align-items:center;justify-content:space-between;margin-top:{S(tall and 70 or 44, s)}"><div style="display:flex;align-items:baseline;gap:{S(16, s)}">'
             f'<span style="font-family:Poppins;font-weight:800;font-size:{S(84, s)};letter-spacing:-.04em;line-height:1">${p["price"]}</span><span class="sub" style="font-size:{S(23, s)};line-height:1.3">one-time<br>instant download</span></div>'
             f'<span class="btn" style="font-size:{S(28, s)};padding:{S(22, s)} {S(36, s)}">{"Shop now" if ad else "Get the workflow"} {B.icon("send", 26 * s)}</span></div>')
    elif k == "steps":
        rows = "".join(f'<div class="card" style="display:flex;align-items:center;gap:{S(26, s)};padding:{S(26, s)} {S(30, s)}"><span class="itile" style="width:{S(76, s)};height:{S(76, s)}">{B.icon(ic, 34 * s)}</span>'
                       f'<div style="flex:1"><b style="font-family:Poppins;font-size:{S(32, s)};display:block;line-height:1.2">{escape(t)}</b><span class="sub" style="font-size:{S(24, s)}">{escape(d)}</span></div>'
                       f'<span style="font-family:Poppins;font-weight:800;font-size:{S(54, s)};color:var(--bd);-webkit-text-stroke:1.5px var(--hi2);color:transparent">0{i}</span></div>'
                       for i, (ic, t, d) in enumerate(it["items"], 1))
        m = f'<h1 style="font-size:{S(84, s)};margin-bottom:{S(48, s)}">{hl(it["head"])}</h1><div style="display:grid;gap:{S(18, s)}">{rows}</div>'
    elif k == "myth":
        m = (f'<div class="card" style="padding:{S(46, s)};opacity:.92"><div style="display:flex;align-items:center;gap:14px;font-family:Poppins;font-weight:700;font-size:{S(26, s)};letter-spacing:.12em;color:#F87171">'
             f'{B.icon("x", 34 * s, "#F87171", 2.6)}MYTH</div><p style="font-family:Poppins;font-weight:700;font-size:{S(54, s)};line-height:1.15;letter-spacing:-.02em;margin-top:{S(22, s)};text-decoration:line-through;text-decoration-color:rgba(248,113,113,.7);text-decoration-thickness:4px;color:var(--mut)">{escape(it["myth"])}</p></div>'
             f'<div style="height:{S(26, s)}"></div><div class="card" style="padding:{S(46, s)};border:2px solid {B.P2};background:linear-gradient(160deg,rgba(139,92,246,.22),var(--card))"><div style="display:flex;align-items:center;gap:14px;font-family:Poppins;font-weight:700;font-size:{S(26, s)};letter-spacing:.12em;color:#34D399">'
             f'{B.icon("check", 34 * s, "#34D399", 2.6)}FACT</div><p style="font-family:Poppins;font-weight:700;font-size:{S(54, s)};line-height:1.15;letter-spacing:-.02em;margin-top:{S(22, s)}">{escape(it["fact"])}</p></div>')
    elif k == "flow":
        p = C.P[it["p"]]
        rows = ""
        for i, (ic, t, sm) in enumerate(p["nodes"]):
            last = i == len(p["nodes"]) - 1
            if i:
                rows += f'<div style="width:3px;height:{S(34, s)};margin-left:{S(66, s)};background:repeating-linear-gradient(180deg,var(--hi2) 0 8px,transparent 8px 14px)"></div>'
            rows += (f'<div class="card" style="display:flex;align-items:center;gap:{S(26, s)};padding:{S(24, s)} {S(28, s)};{"border:2px solid #34D399" if last else ""}"><span class="itile" style="width:{S(78, s)};height:{S(78, s)};{"background:linear-gradient(140deg,#34D399,#059669)" if last and th != "purple" else ""}">{B.icon(ic, 36 * s)}</span>'
                     f'<div style="flex:1"><b style="font-family:Poppins;font-size:{S(34, s)};display:block;line-height:1.2">{escape(t)}</b><span class="sub" style="font-size:{S(24, s)}">{escape(sm)}</span></div><span class="mono" style="font-size:{S(20, s)};color:var(--mut)">STEP {i + 1}</span></div>')
        m = f'<h1 style="font-size:{S(80, s)};margin-bottom:{S(46, s)}">{hl(it["head"])}</h1>{rows}<p class="sub" style="font-size:{S(24, s)};margin-top:{S(30, s)}">{escape(p["name"])} · ${p["price"]} · n8n</p>'
    elif k == "question":
        opts = "".join(f'<div class="card" style="display:flex;align-items:center;gap:{S(20, s)};padding:{S(30, s)}"><span style="flex:none;width:{S(60, s)};height:{S(60, s)};border-radius:50%;display:grid;place-items:center;font-family:Poppins;font-weight:800;font-size:{S(28, s)};background:var(--chip);color:var(--chipc)">{"ABCD"[i]}</span>'
                       f'<b style="font-family:Poppins;font-size:{S(32, s)};line-height:1.15">{escape(o)}</b></div>' for i, o in enumerate(it["opts"]))
        m = (f'<h1 style="font-size:{S(96, s)};margin-bottom:{S(56, s)}">{hl(it["head"])}</h1><div style="display:grid;grid-template-columns:1fr 1fr;gap:{S(18, s)}">{opts}</div>'
             f'<p style="font-family:Poppins;font-weight:600;font-size:{S(28, s)};margin-top:{S(40, s)};color:var(--chipc)">Comment your letter below ↓</p>')
    elif k == "compare":
        def col(title, items, good):
            ic = "check" if good else "x"
            c = "#34D399" if good else "#F87171"
            li = "".join(f'<li style="display:flex;gap:{S(14, s)};align-items:flex-start;font-size:{S(27 if not sq else 25, s)};line-height:1.3;{"" if good else "color:var(--mut)"}">{B.icon(ic, 30 * s, c, 2.6)}<span>{escape(x)}</span></li>' for x in items)
            st = f"border:2px solid {B.P2};background:linear-gradient(160deg,rgba(139,92,246,.20),var(--card))" if good else ""
            return (f'<div class="card" style="padding:{S(36, s)};{st}"><p style="font-family:Poppins;font-weight:700;font-size:{S(30, s)};margin-bottom:{S(26, s)}">{escape(title)}</p>'
                    f'<ul style="list-style:none;display:grid;gap:{S(20, s)}">{li}</ul></div>')
        m = (f'<h1 style="font-size:{S(84 if not sq else 72, s)};margin-bottom:{S(46, s)}">{hl(it["head"])}</h1><div style="display:grid;grid-template-columns:1fr 1fr;gap:{S(18, s)}">'
             + col(*it["left"], False) + col(*it["right"], True) + '</div>')
        if ad:
            m += f'<div style="margin-top:{S(46, s)}"><span class="btn" style="font-size:{S(30, s)};padding:{S(24, s)} {S(40, s)}">Get it for ${C.P[it.get("p", "inbox")]["price"]} {B.icon("send", 26 * s)}</span></div>'
    elif k == "checklist":
        li = "".join(f'<li class="card" style="display:flex;align-items:center;gap:{S(24, s)};padding:{S(26, s)} {S(30, s)};font-family:Poppins;font-weight:600;font-size:{S(32, s)}">'
                     f'<span style="flex:none;width:{S(50, s)};height:{S(50, s)};border-radius:{S(14, s)};display:grid;place-items:center;background:linear-gradient(140deg,#34D399,#059669);color:#fff">{B.icon("check", 30 * s, "#fff", 3)}</span>{escape(x)}</li>' for x in it["items"])
        m = f'<h1 style="font-size:{S(84, s)};margin-bottom:{S(46, s)}">{hl(it["head"])}</h1><ul style="list-style:none;display:grid;gap:{S(16, s)}">{li}</ul>'
    elif k == "principle" or k == "type":
        deco = f'<div style="position:absolute;right:{S(-120, s)};bottom:{S(-40, s)};opacity:.10;z-index:0">{B.bag_svg(int(760 * s), "bg", face="#fff" if dark else B.P1, f="transparent", lines=True)}</div>'
        m = (f'<h1 style="font-size:{S(122 if not sq else 108, s)};line-height:1;position:relative">{hl(it["head"])}</h1><p class="sub" style="font-size:{S(34, s)};margin-top:{S(40, s)};max-width:{S(820, s)};position:relative">{escape(it["sub"])}</p>')
        if ad:
            m += f'<div style="margin-top:{S(56, s)};position:relative"><span class="btn" style="font-size:{S(32, s)};padding:{S(26, s)} {S(44, s)}">Browse workflows from $29 {B.icon("send", 28 * s)}</span></div>'
    elif k == "tools":
        ch = "".join(f'<span class="card" style="padding:{S(24, s)} {S(30, s)};font-family:Poppins;font-weight:700;font-size:{S(32, s)};text-align:center">{escape(c)}</span>' for c in it["chips"])
        m = (f'<h1 style="font-size:{S(88, s)};margin-bottom:{S(50, s)}">{hl(it["head"])}</h1><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:{S(16, s)}">{ch}</div>'
             f'<p class="sub" style="font-size:{S(26, s)};margin-top:{S(36, s)}">Built on n8n — and hundreds more integrations. Your data stays in your accounts.</p>')
    elif k == "faq":
        m = (f'<span style="font-family:Poppins;font-weight:800;font-size:{S(200, s)};line-height:.8" class="hl">Q.</span><h1 style="font-size:{S(84, s)};margin:{S(30, s)} 0 {S(46, s)}">{escape(it["q"])}</h1>'
             f'<div class="card" style="padding:{S(42, s)};display:flex;gap:{S(24, s)}"><span class="itile" style="width:{S(64, s)};height:{S(64, s)}">{B.icon("chat", 30 * s)}</span><p style="font-size:{S(32, s)};line-height:1.5;font-weight:500">{escape(it["a"])}</p></div>')
    elif k == "bundle":
        grid = "".join(f'<div style="display:flex;align-items:center;gap:{S(12, s)};padding:{S(14, s)} {S(16, s)};border-radius:{S(16, s)};background:var(--card);border:1px solid var(--bd)">'
                       f'<span style="flex:none;color:var(--chipc)">{B.icon(C.P[x]["icon"], 26 * s)}</span><span style="font-family:Poppins;font-weight:600;font-size:{S(19.5 if not sq else 18, s)};line-height:1.15;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{escape(C.P[x]["name"])}</span></div>' for x in C.ORDER)
        m = (f'<h1 style="font-size:{S(96 if not sq else 80, s)}">{hl(it["head"])}</h1><div style="display:flex;align-items:flex-end;gap:{S(24, s)};margin:{S(34, s)} 0 {S(40, s)}">'
             f'<span style="font-family:Poppins;font-weight:800;font-size:{S(140 if not sq else 116, s)};letter-spacing:-.05em;line-height:.9">${C.BUNDLE["price"]}</span><span class="sub" style="font-size:{S(26, s)};line-height:1.35;padding-bottom:{S(8, s)}">'
             f'<s>${C.BUNDLE["total"]}</s> if bought separately<br>one-time · free updates</span></div>'
             + (f'<p class="sub" style="font-size:{S(30, s)};line-height:1.4">Leads · inbox · support · invoices · content · meetings · reviews · KPIs · carts · onboarding · follow-ups · bookings</p>' if sq else f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:{S(10, s)}">{grid}</div>')
             + f'<div style="margin-top:{S(40, s)}"><span class="btn" style="font-size:{S(30, s)};padding:{S(24, s)} {S(40, s)}">Get All-Access {B.icon("send", 26 * s)}</span></div>')
    elif k == "list":
        rows = "".join(f'<div class="card" style="display:flex;align-items:center;gap:{S(22, s)};padding:{S(22 if not sq else 16, s)} {S(26, s)}"><span class="itile" style="width:{S(62, s)};height:{S(62, s)}">{B.icon(C.P[x]["icon"], 30 * s)}</span>'
                       f'<b style="flex:1;font-family:Poppins;font-size:{S(30, s)};line-height:1.2">{escape(C.P[x]["name"])}</b><span style="font-family:Poppins;font-weight:800;font-size:{S(32, s)}">${C.P[x]["price"]}</span></div>' for x in it["ps"])
        m = (f'<h1 style="font-size:{S(84 if not sq else 66, s)};margin-bottom:{S(40 if not sq else 30, s)}">{hl(it["head"])}</h1><div style="display:grid;gap:{S(14 if not sq else 10, s)}">{rows}</div>'
             f'<div style="margin-top:{S(40 if not sq else 30, s)}"><span class="btn" style="font-size:{S(30, s)};padding:{S(24, s)} {S(40, s)}">Shop the starter pack {B.icon("send", 26 * s)}</span></div>')
    elif k == "problem":
        p = C.P[it["p"]]
        m = (f'<h1 style="font-size:{S(96 if not sq else 80, s)}">{hl(it["head"])}</h1><p class="sub" style="font-size:{S(34, s)};margin:{S(28, s)} 0 {S(tall and 80 or 44, s)}">{escape(it["sub"])}</p>'
             + canvas(it["p"], s, compact=sq)
             + f'<div style="display:flex;align-items:center;gap:{S(28, s)};margin-top:{S(tall and 80 or 44, s)}"><span class="btn" style="font-size:{S(30, s)};padding:{S(24, s)} {S(40, s)}">Get it for ${p["price"]} {B.icon("send", 26 * s)}</span>'
             f'<span class="sub" style="font-size:{S(24, s)}">n8n workflow + setup guide</span></div>')
    elif k == "recap":
        tiles = "".join(f'<div class="card" style="padding:{S(18, s)};display:flex;flex-direction:column;gap:{S(10, s)}"><span class="itile" style="width:{S(48, s)};height:{S(48, s)}">{B.icon(C.P[x]["icon"], 26 * s)}</span>'
                        f'<b style="font-family:Poppins;font-size:{S(22, s)};line-height:1.15;min-height:{S(51, s)}">{escape(C.P[x]["name"])}</b><span style="font-family:Poppins;font-weight:800;font-size:{S(26, s)};color:var(--chipc)">${C.P[x]["price"]}</span></div>' for x in C.ORDER)
        m = (f'<h1 style="font-size:{S(76, s)};margin-bottom:{S(30, s)}">{hl(it["head"])}</h1><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:{S(10, s)}">{tiles}</div>'
             f'<p class="sub" style="font-size:{S(26, s)};margin-top:{S(30, s)}">Or all 12 in the All-Access Bundle — ${C.BUNDLE["price"]}.</p>')
    ftr = footer(s, "Shop now" if ad else ("Comment below" if k == "question" else "Link in bio"))
    return (f'<!doctype html><html><head><meta charset="utf-8">{B.FONTS}<style>:root{{--w:{W}px;--h:{H}px;--s:{s};--pad:{padv}}}{CSS}</style></head>'
            f'<body><div class="fr {th}"><div class="bgfx"></div>{deco}{header(tag if k not in ("principle", "type") else "", s, dark)}<div class="main" style="padding:{S(36, s)} 0">{m}</div>{ftr}</div></body></html>')


def render(jobs):
    """jobs: list of (html, png_path, W, H)"""
    os.makedirs(TMP, exist_ok=True)
    spec = []
    for i, (html, png, W, H) in enumerate(jobs):
        f = os.path.join(TMP, f"{i:03d}.html")
        open(f, "w").write(html)
        os.makedirs(os.path.dirname(png), exist_ok=True)
        spec.append([f, png, W, H])
    js = os.path.join(TMP, "r.js")
    open(js, "w").write("""const {chromium}=require('playwright');const J=require(process.argv[2]);(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const [f,png,W,H] of J){await p.setViewportSize({width:W,height:H});await p.goto('file://'+f,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);
const o=await p.evaluate(()=>{const m=document.querySelector('.main');return m?m.scrollHeight-m.clientHeight:0});if(o>2)console.log('OVERFLOW',o,png);await p.screenshot({path:png});}await b.close()})()""")
    jf = os.path.join(TMP, "jobs.json")
    json.dump(spec, open(jf, "w"))
    subprocess.run(["node", js, jf], check=True)


def posts(only=None):
    jobs = []
    for i, it in enumerate(C.POSTS, 1):
        if only and i not in only:
            continue
        name = f"day-{i:02d}-{it['kind']}" + (f"-{it['p']}" if it.get("p") else "")
        jobs.append((body(it, 1080, 1350), os.path.join(OUT, "02-Posts-30-Days", f"{name}.png"), 1080, 1350))
    render(jobs)


def ads(only=None):
    jobs = []
    for i, a in enumerate(C.ADS, 1):
        if only and i not in only:
            continue
        for sz, (W, H) in C.AD_SIZES.items():
            jobs.append((body(a, W, H, ad=True), os.path.join(OUT, "03-Ad-Creatives", f"ad-{i:02d}-{a['slug']}-{sz}.png"), W, H))
    render(jobs)


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    only = set(int(x) for x in sys.argv[sys.argv.index("--only") + 1].split(",")) if "--only" in sys.argv else None
    if what in ("posts", "all"):
        posts(only)
    if what in ("ads", "all"):
        ads(only)
