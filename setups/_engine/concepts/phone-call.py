"""Concept: phone-call — call screens, waveforms, transcripts, notifications and call flows. Generic UIs drawn from scratch."""
import math
from html import escape


def _c(cfg):
    b = cfg.BRAND
    return b["primary"], b["accent"], b["highlight"], b["ink"], b["paper"], b["soft"]


def wave(color, n=40, h=80, w=4, gap=4, seed=1, opacity=1):
    bars = ""
    for i in range(n):
        v = abs(math.sin(i * 0.55 + seed) * 0.6 + math.sin(i * 1.7 + seed * 2) * 0.4)
        bh = max(6, int(h * (0.15 + 0.85 * v)))
        bars += f'<i style="display:block;width:{w}px;height:{bh}px;border-radius:{w}px;background:{color};opacity:{opacity}"></i>'
    return f'<div style="display:flex;align-items:center;gap:{gap}px;height:{h}px">{bars}</div>'


def phone(inner, w, h, frame="#05070D", screen="#0E1424", r=None):
    r = r or int(w * 0.15)
    notch = f'<div style="position:absolute;top:{int(w*0.035)}px;left:50%;transform:translateX(-50%);width:{int(w*0.3)}px;height:{int(w*0.075)}px;border-radius:99px;background:{frame};z-index:2"></div>'
    return (f'<div style="width:{w}px;height:{h}px;border-radius:{r}px;background:{frame};padding:{int(w*0.03)}px;box-sizing:border-box;box-shadow:0 50px 90px -40px rgba(0,0,0,.6);flex:none">'
            f'<div style="position:relative;width:100%;height:100%;border-radius:{r - int(w*0.03)}px;background:{screen};overflow:hidden">{notch}{inner}</div></div>')


def call_screen(cfg, s, title, subtitle, timer="02:14", status="AI agent · live", light=False):
    """Inside a phone screen (s = scale)."""
    pri, acc, hi, ink, paper, soft = _c(cfg)
    fg = ink if light else "#fff"
    mut = "#5B6478" if light else "#9AA6BF"
    btn = lambda c, t: f'<div style="width:{64*s:.0f}px;height:{64*s:.0f}px;border-radius:50%;background:{c};display:grid;place-items:center;color:#fff;font-size:{26*s:.0f}px;font-weight:800">{t}</div>'
    return (f'<div style="height:100%;display:flex;flex-direction:column;align-items:center;padding:{70*s:.0f}px {22*s:.0f}px {34*s:.0f}px;box-sizing:border-box;text-align:center;gap:{12*s:.0f}px">'
            f'<div style="font-size:{15*s:.0f}px;font-weight:700;color:{pri};letter-spacing:.12em;text-transform:uppercase">{escape(status)}</div>'
            f'<div style="width:{96*s:.0f}px;height:{96*s:.0f}px;border-radius:50%;background:linear-gradient(135deg,{pri},{acc});display:grid;place-items:center;box-shadow:0 0 0 {10*s:.0f}px {pri}33,0 0 0 {22*s:.0f}px {pri}18;margin:{10*s:.0f}px 0">'
            f'<span style="font-size:{40*s:.0f}px;font-weight:800;color:#fff;font-family:{cfg.BRAND["display_font"]}">AI</span></div>'
            f'<div style="font-size:{25*s:.0f}px;font-weight:800;color:{fg};line-height:1.15;font-family:{cfg.BRAND["display_font"]}">{escape(title)}</div>'
            f'<div style="font-size:{15*s:.0f}px;color:{mut};line-height:1.35">{escape(subtitle)}</div>'
            f'<div style="font-size:{20*s:.0f}px;color:{fg};font-variant-numeric:tabular-nums;font-weight:600">{escape(timer)}</div>'
            f'<div style="margin:auto 0">{wave(pri, 22, int(56*s), max(2, int(4*s)), max(2, int(4*s)))}</div>'
            f'<div style="display:flex;gap:{26*s:.0f}px">{btn("#3A4358", "⌁")}{btn("#E5484D", "✕")}{btn("#3A4358", "⋯")}</div></div>')


def cover(E, cfg, p):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    bg, fg, ac = cfg.CAT_STYLE[p["cat"]]
    light = bg.lower() not in (ink.lower(),) and bg.lower() != pri.lower()
    fmt = p.get("fmt_label") or E.FMT.get(p["fmt"], p["fmt"])
    ph = phone(call_screen(cfg, 1.0, p["name"], p["tagline"][:60], f'{p["id"]:02d}:00', cfg.CATEGORIES[p["cat"]]), 330, 660)
    rings = "".join(f'<div style="position:absolute;right:{215 - k*120}px;top:{360 - 200 - k*120}px;width:{400 + k*240}px;height:{400 + k*240}px;border-radius:50%;border:2px solid {fg};opacity:{0.14 - k*0.035}"></div>' for k in range(3))
    return (rings + f'<div style="position:absolute;left:0;right:0;bottom:40px;padding:0 64px;opacity:.22">{wave(fg, 80, 70, 5, 6, p["id"])}</div>'
            f'<div style="position:absolute;right:120px;top:120px">{ph}</div>'
            f'<div style="position:absolute;left:64px;top:56px">{E.brand_html(cfg, 46, 36, fg, bg)}</div>'
            f'<div style="position:absolute;left:64px;top:180px;width:620px">'
            f'<div style="display:flex;gap:12px;align-items:center;font-size:20px;font-weight:700;color:{fg}"><span style="width:14px;height:14px;border-radius:50%;background:{ac};box-shadow:0 0 0 6px {ac}44"></span>{escape(cfg.CATEGORIES[p["cat"]])} · No. {p["id"]:02d}</div>'
            f'<div class="d" style="font-size:{70 if len(p["name"]) < 24 else 56}px;color:{fg};margin:22px 0 16px">{escape(p["name"])}</div>'
            f'<div style="font-size:25px;color:{fg};opacity:.82;line-height:1.35">{escape(p["tagline"])}</div>'
            f'<div style="margin-top:24px;font-size:19px;font-weight:700;color:{fg};opacity:.65">{escape(fmt)}</div></div>'), bg


def banner(E, cfg, key, w, h, fan_src):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    b = cfg.BRAND
    wide = w > h * 1.4
    u = min(h, w * 0.36) if wide else w * 0.46
    pw = int(h * 0.42) if wide else int(w * 0.36)
    ph = phone(call_screen(cfg, pw / 330, "Inbound call", "Answered in 1 ring · booking an appointment", "00:47", "AI receptionist · demo"), pw, int(pw * 2))
    if wide:
        place = f'position:absolute;right:{int(w*0.12)}px;top:{int(h*0.14)}px'
        wv = f'<div style="position:absolute;left:{int(w*0.5)}px;right:{int(w*0.05)}px;top:{int(h*0.5)}px;transform:translateY(-50%);opacity:.35">{wave(pri, 60, int(h*0.3), max(3, int(w*0.003)), max(3, int(w*0.004)))}</div>'
    else:
        place = f'position:absolute;left:50%;transform:translateX(-50%);top:{int(h*0.47)}px'
        wv = f'<div style="position:absolute;left:{int(w*0.06)}px;right:{int(w*0.06)}px;top:{int(h*0.6)}px;opacity:.3">{wave(pri, 50, int(h*0.18), max(3, int(w*0.006)), max(3, int(w*0.008)))}</div>'
    body = (wv + f'<div style="{place}">{ph}</div>'
            f'<div style="position:relative;padding:{int(h*0.1)}px {int(w*0.06)}px;display:flex;flex-direction:column;box-sizing:border-box;justify-content:{"center" if wide else "flex-start"};height:{"100%" if wide else "auto"};gap:{int(u*0.05)}px;max-width:{int(w*0.46) if wide else w}px">'
            f'{E.brand_html(cfg, int(u*0.1), int(u*0.085), "#fff")}<div class="d" style="font-size:{int(u*0.14)}px;color:#fff">{E.hl(b["banner_line"])}</div>'
            f'<div style="font-size:{int(u*0.05)}px;color:#AAB4C8">{escape(b["banner_sub"])}</div></div>')
    return body, ink


# ---------------------------------------------------------------- posts & ads
def creative(E, cfg, it, cov):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    b = cfg.BRAND
    darkbg = it.get("dark", True)
    bg = ink if darkbg else paper
    fg = "#fff" if darkbg else ink
    sub = "#AAB4C8" if darkbg else "#4B5468"
    card = "#141B2E" if darkbg else "#fff"
    line = "#263149" if darkbg else "#E3E7EE"
    tag = f'<span class="pill" style="font-size:22px;padding:10px 20px;background:{hi};color:{ink};align-self:flex-start">{escape(it["tag"])}</span>' if it.get("tag") else ""
    head = f'<div class="d" style="font-size:{it.get("size", 86)}px;color:{fg}">{E.hl(it["head"])}</div>'
    subl = f'<div style="font-size:31px;color:{sub};line-height:1.4">{E.hl(it["sub"])}</div>' if it.get("sub") else ""
    foot = (f'<div style="display:flex;justify-content:space-between;align-items:center;font-size:25px;font-weight:600;color:{sub}">'
            f'{E.brand_html(cfg, 48, 38, fg)}<span>{escape(it.get("foot", b["handle"]))}</span></div>')
    k = it["kind"]
    if k == "call":
        ph = phone(call_screen(cfg, 1.3, it["caller"], it["line"], it.get("timer", "00:32"), it.get("status", "AI agent · live")), 430, 820)
        body = (f'<div style="position:absolute;left:0;right:0;top:640px;opacity:.25;padding:0 40px">{wave(pri, 60, 200, 8, 9)}</div>'
                f'<div style="position:relative;padding:70px;display:flex;flex-direction:column;height:100%;box-sizing:border-box;gap:26px">{tag}{head}'
                f'<div style="flex:1;display:flex;justify-content:center;align-items:center">{ph}</div>{foot}</div>')
        return body, bg
    if k == "transcript":
        rows = ""
        for t, who, text in it["lines"]:
            ai = who == "AI"
            rows += (f'<div style="display:flex;gap:18px;align-items:flex-start"><div style="width:86px;flex:none;font-size:21px;color:{sub};padding-top:16px;font-variant-numeric:tabular-nums">{escape(t)}</div>'
                     f'<div style="flex:1;background:{(pri + "26") if ai else card};border:1.5px solid {pri if ai else line};border-radius:18px;padding:16px 20px">'
                     f'<div style="font-size:19px;font-weight:800;color:{pri if ai else sub};letter-spacing:.08em">{"AI AGENT" if ai else "CALLER"}</div>'
                     f'<div style="font-size:31px;color:{fg};line-height:1.38;margin-top:4px">{escape(text)}</div></div></div>')
        inner = f'<div style="display:grid;gap:14px">{rows}</div>'
    elif k == "notifs":
        rows = "".join(f'<div style="background:{card};border:1.5px solid {line};border-radius:30px;padding:28px 30px;display:flex;gap:24px;align-items:center;box-shadow:0 18px 40px -26px rgba(0,0,0,.5)">'
                       f'<div style="width:84px;height:84px;border-radius:22px;background:{c};display:grid;place-items:center;font-size:38px;color:#fff;font-weight:800;flex:none">{escape(ic)}</div>'
                       f'<div style="flex:1;min-width:0"><div style="display:flex;justify-content:space-between;font-size:25px;color:{sub};font-weight:600"><span>{escape(app)}</span><span>{escape(tm)}</span></div>'
                       f'<div style="font-size:37px;font-weight:700;color:{fg};margin-top:4px">{escape(t)}</div><div style="font-size:28px;color:{sub};margin-top:2px">{escape(d)}</div></div></div>'
                       for (ic, c, app, tm, t, d) in [(x[0], [pri, acc, "#E5484D", "#3A4358"][x[1]], x[2], x[3], x[4], x[5]) for x in it["notifs"]])
        inner = f'<div style="display:grid;gap:20px">{rows}</div>'
    elif k == "flow":
        steps = it["steps"]
        rows = ""
        for i, (t, d) in enumerate(steps):
            rows += (f'<div style="display:flex;gap:22px;align-items:stretch"><div style="display:flex;flex-direction:column;align-items:center;width:84px;flex:none">'
                     f'<div style="width:84px;height:84px;border-radius:50%;background:{pri if i == 0 else card};border:4px solid {pri};display:grid;place-items:center;font-size:36px;font-weight:800;color:{"#fff" if i == 0 else pri}">{i+1}</div>'
                     + (f'<div style="flex:1;width:4px;background:repeating-linear-gradient({pri} 0 10px,transparent 10px 18px);min-height:20px"></div>' if i < len(steps) - 1 else "") +
                     f'</div><div style="padding:12px 0 26px"><div style="font-size:46px;font-weight:800;color:{fg}">{escape(t)}</div><div style="font-size:31px;color:{sub};margin-top:4px">{escape(d)}</div></div></div>')
        inner = f'<div>{rows}</div>'
    elif k == "stat":
        inner = (f'<div style="display:flex;flex-direction:column;gap:20px"><div class="d" style="font-size:230px;color:{pri};line-height:.9">{escape(it["big"])}</div>'
                 f'<div style="font-size:38px;font-weight:700;color:{fg};line-height:1.3">{escape(it["label"])}</div>'
                 f'<div style="opacity:.6">{wave(pri, 46, 90, 8, 10)}</div>'
                 f'<div style="font-size:21px;color:{sub}">Source: {escape(it["source"])}</div></div>')
    elif k == "tiers":
        cols = "".join(f'<div style="background:{pri if feat else card};border:2px solid {pri if feat else line};border-radius:28px;padding:38px 26px;display:flex;flex-direction:column;gap:18px">'
                       f'<div style="font-size:26px;font-weight:800;letter-spacing:.08em;color:{"#fff" if feat else sub}">{escape(n)}</div>'
                       f'<div class="d" style="font-size:58px;color:{"#fff" if feat else fg}">{escape(pr)}</div>'
                       + "".join(f'<div style="font-size:27px;color:{"#fff" if feat else fg};opacity:.92">✓ {escape(x)}</div>' for x in pts) + '</div>'
                       for n, pr, pts, feat in it["tiers"])
        inner = f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:14px">{cols}</div>'
    elif k == "product":
        p = next(x for x in cfg.PRODUCTS if x["slug"] == it["product"])
        ph = phone(call_screen(cfg, 1.2, p["name"], p["tagline"][:64], f'{p["id"]:02d}:00', cfg.CATEGORIES[p["cat"]]), 400, 790)
        bl = "".join(f'<div style="display:flex;gap:16px;align-items:center;font-size:34px;font-weight:600;color:{fg}"><span style="width:16px;height:14px;border-radius:50%;background:{pri};box-shadow:0 0 0 6px {pri}33;flex:none"></span>{escape(x)}</div>' for x in p["outcomes"][:3])
        body = (f'<div style="position:relative;padding:70px;display:flex;flex-direction:column;height:100%;box-sizing:border-box;gap:28px">'
                f'<div style="display:flex;justify-content:space-between;align-items:center">{E.brand_html(cfg, 50, 40, fg)}{tag.replace("align-self:flex-start", "")}</div>{head}'
                f'<div style="display:flex;gap:40px;align-items:center;flex:1"><div style="flex:none">{ph}</div><div style="display:grid;gap:22px">{bl}</div></div>'
                f'<div style="display:flex;justify-content:space-between;align-items:center"><div><s style="color:#8C97AB;font-size:30px">{E.money(cfg, p["mrp"])}</s>'
                f'<div class="d" style="font-size:86px;color:{fg}">{E.money(cfg, p["price"])}</div></div>'
                f'<span style="font-size:32px;font-weight:700;padding:24px 38px;border-radius:999px;background:{pri};color:{ink}">{escape(it.get("cta", "Get it"))} →</span></div></div>')
        return body, bg
    elif k == "offer":
        names = "".join(f'<div style="display:flex;justify-content:space-between;padding:10px 0;border-bottom:1px solid {line};font-size:22px;color:{fg}"><span>☎ {escape(p["name"])}</span><span style="color:#8C97AB">{E.money(cfg, p["mrp"])}</span></div>' for p in cfg.PRODUCTS)
        inner = (f'<div style="background:{card};border:1.5px solid {line};border-radius:26px;padding:22px 30px">{names}'
                 f'<div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:18px"><div><s style="color:#8C97AB;font-size:30px">{E.money(cfg, cfg.BUNDLE["mrp"])}</s>'
                 f'<div class="d" style="font-size:96px;color:{pri}">{E.money(cfg, cfg.BUNDLE["price"])}</div></div>'
                 f'<span style="font-size:28px;font-weight:700;padding:20px 30px;border-radius:999px;background:{pri};color:{ink}">{escape(it.get("cta", "Get it"))} →</span></div></div>')
    else:
        raise ValueError(k)
    body = (f'<div style="position:relative;padding:70px;display:flex;flex-direction:column;height:100%;box-sizing:border-box;gap:28px">'
            f'{tag}{head}{subl}<div style="flex:1;display:flex;flex-direction:column;justify-content:center">{inner}</div>{foot}</div>')
    return body, bg


# ---------------------------------------------------------------- site
def hero(E, cfg, img):
    pri = cfg.BRAND["primary"]
    ph = phone(call_screen(cfg, 0.95, "Inbound call", "Answered in 1 ring · booking (demo)", "00:47", "AI receptionist"), 300, 600)
    notifs = "".join(f'<div class="nt" style="animation-delay:{0.6 + i*0.5}s"><b>{escape(t)}</b><small>{escape(d)}</small></div>'
                     for i, (t, d) in enumerate([("Call answered", "After-hours · 23:14"), ("Appointment request", "Sent to your calendar"), ("Summary texted", "To the owner")]))
    return f'<div class="ph-hero fade d3">{ph}<div class="nts">{notifs}</div><div class="ph-wave">{wave(pri, 34, 70, 5, 6)}</div></div>'


def card(E, cfg, p, img):
    S = cfg.SITE
    return (f'<article class="card reveal" data-cat="{p["cat"]}" data-slug="{p["slug"]}" tabindex="0"><div class="thumb"><img src="{img(p)}" alt="{escape(p["name"])}" loading="lazy" width="640" height="360"></div>'
            f'<div class="cb"><div class="ct"><span class="live"></span><span>No. {p["id"]:02d}</span>{f"<span class=badge>{escape(p["badge"])}</span>" if p.get("badge") else ""}<span style="margin-left:auto">{escape(cfg.CATEGORIES[p["cat"]])}</span></div>'
            f'<h3>{escape(p["name"])}</h3><p>{escape(p["tagline"])}</p><div class="cf"><span class="price">{E.money(cfg, p["price"])}</span><s>{E.money(cfg, p["mrp"])}</s>'
            f'<button class="btn btn-sm">{escape(S["labels"]["view"])}</button></div></div></article>')


def site_css(E, cfg):
    b = cfg.BRAND
    return f"""
.hero{{background:radial-gradient(900px 500px at 80% 30%,{b["primary"]}22,transparent 70%)}}
.ph-hero{{position:relative;display:flex;justify-content:center;align-items:center;min-height:620px}}
.ph-wave{{position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);display:flex;justify-content:center;opacity:.25;z-index:-1}}
.nts{{position:absolute;right:0;top:70px;display:grid;gap:10px;width:250px}}
.nt{{background:rgba(255,255,255,.92);backdrop-filter:blur(10px);border:1px solid #E3E7EE;border-radius:16px;padding:12px 14px;box-shadow:0 18px 40px -22px rgba(10,15,31,.5);opacity:0;animation:fu .7s forwards}}
.nt b{{display:block;font-size:14px}}.nt small{{color:#6B7486;font-size:12.5px}}
.card{{border-radius:22px}}.ct .live{{width:8px;height:8px;border-radius:50%;background:{b["primary"]};box-shadow:0 0 0 4px {b["primary"]}33;align-self:center;animation:pulse 2s infinite}}
@keyframes pulse{{50%{{box-shadow:0 0 0 7px {b["primary"]}11}}}}
.bundle{{background:linear-gradient(135deg,{b["ink"]},#1B1440)}}
@media(max-width:900px){{.ph-hero{{min-height:560px}}.nts{{right:-6px;top:auto;bottom:10px;width:210px}}}}
"""
