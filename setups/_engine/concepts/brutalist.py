"""Concept: brutalist — thick black borders, hard offset shadows, flat bright colour blocks, mono labels, oversized type.
No gradients, no rounded corners, no photos."""
import re
from html import escape

MONO = "'Space Mono',ui-monospace,monospace"
K = "#000"


def _c(cfg):
    b = cfg.BRAND
    return b["primary"], b["accent"], b["highlight"], b["ink"], b["paper"], b["soft"]


def disp(cfg):
    return f"'{cfg.BRAND['display_font']}',Arial Black,sans-serif"


def cols(cfg):
    b = cfg.BRAND
    return [b["highlight"], b["primary"], b["accent"], b.get("green", "#3BE08A")]


def box(inner, bg="#fff", bw=5, sh=10, pad=24, style=""):
    return f'<div style="background:{bg};border:{bw}px solid {K};box-shadow:{sh}px {sh}px 0 {K};padding:{pad}px;{style}">{inner}</div>'


def label(text, bg=K, fg="#fff", fs=18, style=""):
    return (f'<span style="display:inline-block;font-family:{MONO};font-weight:700;font-size:{fs}px;letter-spacing:.06em;text-transform:uppercase;'
            f'background:{bg};color:{fg};padding:{fs*0.3:.0f}px {fs*0.6:.0f}px;{style}">{escape(text)}</span>')


def hlb(text, bg):
    """[[x]] → black-bordered colour block behind the words."""
    s = escape(text)
    return re.sub(r"\[\[(.+?)\]\]", lambda m: f'<span style="background:{bg};box-shadow:0 0 0 .06em {K};padding:0 .12em">{m.group(1)}</span>', s)


def big(cfg, text, fs, bg, color=K, lh=0.95):
    return (f'<div style="font-family:{disp(cfg)};font-weight:900;font-size:{fs}px;line-height:{lh};letter-spacing:-.03em;word-spacing:.12em;color:{color};text-transform:uppercase">'
            f'{hlb(text, bg)}</div>')


# ---------------------------------------------------------------- covers & banners
def cover(E, cfg, p):
    bg, fg, ac = cfg.CAT_STYLE[p["cat"]]
    fmt = p.get("fmt_label") or E.FMT.get(p["fmt"], p["fmt"])
    n = len(p["name"])
    fs = 100 if n < 16 else (84 if n < 24 else (72 if n < 32 else 62))
    chips = "".join(f'<span style="border:4px solid {K};background:#fff;font-family:{MONO};font-weight:700;font-size:26px;padding:10px 18px;box-shadow:6px 6px 0 {K}">{escape(x)}</span>'
                    for x in p["includes"][:4])
    return (f'<div style="position:absolute;inset:0;padding:44px 52px;display:flex;flex-direction:column;gap:24px;box-sizing:border-box">'
            f'<div style="display:flex;gap:12px;align-items:center">{label(cfg.CATEGORIES[p["cat"]], K, "#fff", 20)}{label(fmt, "#fff", K, 20, "border:4px solid #000")}'
            f'<span style="margin-left:auto;font-family:{MONO};font-weight:700;font-size:22px;color:{K}">{escape(cfg.BRAND["wordmark"]).upper()}</span></div>'
            f'<div style="display:flex;gap:26px;align-items:stretch">'
            f'{box(big(cfg, p["name"], fs, ac), "#fff", 6, 14, 28, "flex:1")}'
            f'<div style="width:170px;flex:none;background:{K};color:{ac};display:grid;place-items:center;font-family:{disp(cfg)};font-weight:900;font-size:110px;letter-spacing:-.05em;box-shadow:14px 14px 0 {ac};border:6px solid {K}">{p["id"]:02d}</div></div>'
            f'<div style="font-family:{MONO};font-weight:700;font-size:32px;line-height:1.35;color:{K};max-width:1080px">{escape(p["tagline"])}</div>'
            f'<div style="margin-top:auto;display:flex;flex-wrap:wrap;gap:14px">{chips}</div></div>'), bg


def banner(E, cfg, key, w, h, fan_src):
    b = cfg.BRAND
    c = cols(cfg)
    wide = w > h * 1.4
    u = min(h, w * 0.42) if wide else w * 0.5
    tiles = "".join(f'<div style="background:{c[i]};border:{max(3,int(u*0.012))}px solid {K};box-shadow:{int(u*0.022)}px {int(u*0.022)}px 0 {K};padding:{int(u*0.03)}px;'
                    f'font-family:{disp(cfg)};font-weight:900;font-size:{int(u*(0.085 if wide else 0.062))}px;line-height:1;text-transform:uppercase;letter-spacing:-.03em">'
                    f'<div style="font-family:{MONO};font-size:{int(u*0.032)}px;letter-spacing:0;margin-bottom:{int(u*0.015)}px">0{i+1}</div>{t}</div>'
                    for i, t in enumerate(["List", "Personalise", "Send", "Follow up"]))
    grid = f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:{int(u*0.04)}px">{tiles}</div>'
    head = (f'<div>{label(b["wordmark"], K, b["highlight"], int(u*0.04))}<div style="height:{int(u*0.04)}px"></div>{big(cfg, b["banner_line"], int(u*0.14), b["highlight"])}'
            f'<div style="font-family:{MONO};font-weight:700;font-size:{int(u*0.042)}px;margin-top:{int(u*0.035)}px">{escape(b["banner_sub"])}</div></div>')
    if wide:
        body = f'<div style="position:absolute;inset:0;display:flex;align-items:center;gap:{int(w*0.05)}px;padding:0 {int(w*0.06)}px"><div style="flex:1.2">{head}</div><div style="flex:1;max-width:{int(u*1.7)}px">{grid}</div></div>'
    else:
        body = f'<div style="position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;gap:{int(h*0.06)}px;padding:0 {int(w*0.08)}px">{head}{grid}</div>'
    return body, b["paper"]


# ---------------------------------------------------------------- posts & ads
def creative(E, cfg, it, cov):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    b = cfg.BRAND
    c = cols(cfg)
    k = it["kind"]
    bg = it.get("bg", paper)
    hc = it.get("hc", hi if bg != hi else "#fff")
    top = (f'<div style="display:flex;align-items:center;gap:12px">{label(b["wordmark"], K, hi, 22)}{label(it.get("tag", k), "#fff", K, 22, "border:4px solid #000")}'
           f'<span style="margin-left:auto;font-family:{MONO};font-weight:700;font-size:24px">{escape(it.get("no", ""))}</span></div>')
    head = big(cfg, it["head"], it.get("size", 104), hc)
    foot = (f'<div style="display:flex;align-items:center;border:5px solid {K};background:#fff;font-family:{MONO};font-weight:700;font-size:22px">'
            f'<span style="background:{K};color:{hi};padding:12px 18px">{escape(b["domain"]).upper()}</span><span style="padding:12px 18px">{escape(it.get("foot", b["handle"]))}</span>'
            f'<span style="margin-left:auto;padding:12px 18px;border-left:5px solid {K};background:{pri}">→</span></div>')

    ZD = dict(shout=1.25, email=1.15, versus=1.3, sequence=1.18, rules=1.08, grid=1.04, product=1.06)

    def frame(inner, gap=30):
        return (f'<div style="position:relative;height:100%;box-sizing:border-box;padding:56px 60px 52px;display:flex;flex-direction:column;gap:{gap}px">'
                f'{top}{head}<div style="flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0"><div style="zoom:{it.get("zoom", ZD.get(k, 1))}">{inner}</div></div>{foot}</div>'), bg

    if k == "shout":
        chips = "".join(label(x, c[i % 4], K, 30, f"border:5px solid #000;box-shadow:7px 7px 0 #000;margin:0 18px 18px 0") for i, x in enumerate(it["chips"]))
        sub = f'<div style="font-family:{MONO};font-weight:700;font-size:34px;line-height:1.4;margin-bottom:30px">{escape(it.get("sub", ""))}</div>' if it.get("sub") else ""
        return frame(sub + f'<div>{chips}</div>')
    if k == "email":
        f = lambda kk, v: (f'<div style="display:flex;border-bottom:4px solid {K}"><span style="width:150px;flex:none;background:{K};color:#fff;font-family:{MONO};font-weight:700;font-size:22px;padding:12px 16px">{kk}</span>'
                           f'<span style="padding:12px 18px;font-family:{MONO};font-size:24px;font-weight:700">{v}</span></div>')
        body = "".join(f'<p style="margin:0 0 16px">{hlb(x, hi)}</p>' for x in it["body"])
        inner = (f'<div style="background:#fff;border:6px solid {K};box-shadow:16px 16px 0 {K}">{f("TO", escape(it["to"]))}{f("SUBJECT", escape(it["subject"]))}'
                 f'<div style="padding:24px 26px;font-family:Archivo,Arial,sans-serif;font-weight:500;font-size:28px;line-height:1.42">{body}'
                 f'<div style="font-family:{MONO};font-size:19px;border-top:3px dashed {K};padding-top:12px;margin-top:6px">{escape(it.get("ps", "Not relevant? Reply “no” and I won’t follow up."))}</div></div></div>'
                 + (f'<div style="margin-top:26px">{label(it["note"], acc, K, 22, "border:4px solid #000")}</div>' if it.get("note") else ""))
        return frame(inner)
    if k == "sequence":
        rows = "".join(f'<div style="display:flex;align-items:stretch;margin-left:{i*34}px;margin-bottom:18px;border:5px solid {K};box-shadow:9px 9px 0 {K};background:#fff">'
                       f'<div style="width:150px;flex:none;background:{c[i % 4]};border-right:5px solid {K};display:grid;place-items:center;font-family:{disp(cfg)};font-weight:900;font-size:36px;text-transform:uppercase;line-height:1;text-align:center">{escape(d)}</div>'
                       f'<div style="padding:14px 20px"><div style="font-family:{disp(cfg)};font-weight:900;font-size:34px;text-transform:uppercase;letter-spacing:-.02em">{escape(t)}</div>'
                       f'<div style="font-family:{MONO};font-size:22px;margin-top:4px">{escape(s)}</div></div></div>' for i, (d, t, s) in enumerate(it["steps"]))
        return frame(rows)
    if k == "rules":
        rows = "".join(f'<div style="display:flex;align-items:center;gap:22px;border-bottom:5px solid {K};padding:14px 0">'
                       f'<span style="width:70px;height:70px;flex:none;background:{c[i % 4]};border:5px solid {K};display:grid;place-items:center;font-family:{disp(cfg)};font-weight:900;font-size:36px">{i+1}</span>'
                       f'<div><div style="font-family:{disp(cfg)};font-weight:900;font-size:36px;text-transform:uppercase;letter-spacing:-.02em;line-height:1.05">{escape(t)}</div>'
                       f'<div style="font-family:{MONO};font-size:22px;margin-top:4px">{escape(s)}</div></div></div>' for i, (t, s) in enumerate(it["rules"]))
        return frame(f'<div style="border-top:5px solid {K}">{rows}</div>' + (f'<div style="font-family:{MONO};font-size:18px;margin-top:16px">{escape(it["source"])}</div>' if it.get("source") else ""))
    if k == "versus":
        col = lambda title, items, colr, mark: (f'<div style="flex:1;border:6px solid {K};box-shadow:12px 12px 0 {K};background:#fff">'
                                                f'<div style="background:{colr};border-bottom:6px solid {K};padding:16px 20px;font-family:{disp(cfg)};font-weight:900;font-size:44px;text-transform:uppercase">{escape(title)}</div>'
                                                + "".join(f'<div style="padding:14px 20px;border-bottom:3px solid {K};font-family:{MONO};font-weight:700;font-size:24px;line-height:1.3">{mark} {escape(x)}</div>' for x in items) + '</div>')
        return frame(f'<div style="display:flex;gap:30px">{col(it["left"][0], it["left"][1], pri, "✗")}{col(it["right"][0], it["right"][1], c[3], "✓")}</div>')
    if k == "stat":
        blocks = "".join(f'<div style="flex:1;border:6px solid {K};box-shadow:12px 12px 0 {K};background:{[hi, pri][i % 2]};padding:24px">'
                         f'<div style="font-family:{disp(cfg)};font-weight:900;font-size:{it.get("big_fs", 150)}px;line-height:.9;letter-spacing:-.05em">{escape(v)}</div>'
                         f'<div style="font-family:{MONO};font-weight:700;font-size:25px;line-height:1.35;margin-top:16px">{escape(l)}</div></div>' for i, (v, l) in enumerate(it["stats"]))
        return frame(f'<div style="display:flex;gap:30px">{blocks}</div>'
                     + (f'<div style="font-family:{MONO};font-weight:700;font-size:26px;line-height:1.4;margin-top:34px">{escape(it["body"])}</div>' if it.get("body") else "")
                     + f'<div style="font-family:{MONO};font-size:18px;margin-top:18px">SOURCE: {escape(it["source"])}</div>')
    if k == "grid":
        tiles = "".join(f'<div style="border:6px solid {K};box-shadow:10px 10px 0 {K};background:{c[i % 4]};padding:22px;min-height:220px;display:flex;flex-direction:column">'
                        f'<div style="font-family:{MONO};font-weight:700;font-size:24px">0{i+1}</div>'
                        f'<div style="font-family:{disp(cfg)};font-weight:900;font-size:46px;text-transform:uppercase;letter-spacing:-.03em;line-height:1;margin-top:auto">{escape(t)}</div>'
                        f'<div style="font-family:{MONO};font-size:21px;line-height:1.3;margin-top:10px">{escape(s)}</div></div>' for i, (t, s) in enumerate(it["tiles"]))
        return frame(f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:28px">{tiles}</div>')
    if k == "product":
        p = next(x for x in cfg.PRODUCTS if x["slug"] == it["product"])
        _, _, ac = cfg.CAT_STYLE[p["cat"]]
        inc = "".join(f'<div style="padding:12px 0;border-bottom:3px solid {K};font-family:{MONO};font-weight:700;font-size:25px">■ {escape(x)}</div>' for x in p["includes"][:4])
        inner = (f'<div style="display:flex;gap:30px;align-items:stretch">'
                 f'<div style="flex:1;border:6px solid {K};box-shadow:14px 14px 0 {K};background:#fff;padding:24px 26px">'
                 f'{label(cfg.CATEGORIES[p["cat"]] + " · " + E.FMT.get(p["fmt"], p["fmt"]), ac, K, 20, "border:4px solid #000")}'
                 f'<div style="font-family:{disp(cfg)};font-weight:900;font-size:50px;line-height:.98;text-transform:uppercase;letter-spacing:-.03em;margin:16px 0 12px">{escape(p["name"])}</div>'
                 f'<div style="font-family:{MONO};font-size:22px;line-height:1.4">{escape(p["desc"])}</div><div style="margin-top:12px;border-top:3px solid {K}">{inc}</div></div></div>'
                 f'<div style="display:flex;align-items:center;gap:24px;margin-top:34px">'
                 f'<div style="background:{K};color:{hi};border:6px solid {K};box-shadow:12px 12px 0 {pri};padding:12px 24px;font-family:{disp(cfg)};font-weight:900;font-size:86px;line-height:1;letter-spacing:-.04em">{E.money(cfg, p["price"])}</div>'
                 f'<div style="font-family:{MONO};font-weight:700;font-size:28px;text-decoration:line-through">{E.money(cfg, p["mrp"])}</div>'
                 f'<span style="margin-left:auto;background:{hi};border:6px solid {K};box-shadow:8px 8px 0 {K};padding:18px 22px;font-family:{disp(cfg)};font-weight:900;font-size:30px;text-transform:uppercase">{escape(it.get("cta", "Get it"))} →</span></div>')
        return frame(inner)
    if k == "offer":
        rows = "".join(f'<div style="display:flex;justify-content:space-between;gap:12px;border-bottom:3px solid {K};padding:8px 0;font-family:{MONO};font-weight:700;font-size:21px">'
                       f'<span>{i+1:02d} {escape(p["name"])}</span><span>{E.money(cfg, p["mrp"])}</span></div>' for i, p in enumerate(cfg.PRODUCTS))
        inner = (f'<div style="border:6px solid {K};box-shadow:16px 16px 0 {K};background:#fff;padding:22px 26px">'
                 f'<div style="font-family:{disp(cfg)};font-weight:900;font-size:40px;text-transform:uppercase;letter-spacing:-.02em;margin-bottom:8px">{escape(cfg.BUNDLE["name"])}</div>{rows}'
                 f'<div style="display:flex;align-items:center;gap:22px;margin-top:22px"><div style="font-family:{MONO};font-weight:700;font-size:28px;text-decoration:line-through">{E.money(cfg, cfg.BUNDLE["mrp"])}</div>'
                 f'<div style="background:{hi};border:6px solid {K};padding:6px 20px;font-family:{disp(cfg)};font-weight:900;font-size:84px;line-height:1;letter-spacing:-.04em">{E.money(cfg, cfg.BUNDLE["price"])}</div>'
                 f'<span style="margin-left:auto;background:{K};color:#fff;padding:18px 22px;font-family:{disp(cfg)};font-weight:900;font-size:28px;text-transform:uppercase;box-shadow:8px 8px 0 {pri}">{escape(it.get("cta", "Get it"))} →</span></div></div>')
        return frame(inner)
    raise ValueError(k)


# ---------------------------------------------------------------- site
def hero(E, cfg, img):
    b = cfg.BRAND
    return (f'<div class="br-hero fade d3"><div class="br-mail"><div class="br-f"><b>TO</b><span>ops lead · regional logistics co.</span></div>'
            f'<div class="br-f"><b>SUBJ</b><span>your new Leeds depot</span></div>'
            f'<div class="br-body">Saw the Leeds depot opening in your <mark>March hiring post</mark>. Teams adding a site usually hit the same scheduling mess in week two — worth a 15-minute look at how others handle it?'
            f'<small>Not relevant? Reply “no” and I won’t follow up.</small></div></div>'
            f'<div class="br-stat"><span>&lt;0.1%</span>spam rate to aim for<br><i>Google sender guidelines</i></div>'
            f'<div class="br-tag">AI-personalised · human-checked</div></div>')


def card(E, cfg, p, img):
    S = cfg.SITE
    return (f'<article class="card reveal" data-cat="{p["cat"]}" data-slug="{p["slug"]}" tabindex="0"><div class="thumb"><img src="{img(p)}" alt="{escape(p["name"])}" loading="lazy" width="640" height="360"></div>'
            f'<div class="cb"><div class="ct"><span class="br-no">{p["id"]:02d}</span>{f"<span class=badge>{escape(p["badge"])}</span>" if p.get("badge") else ""}<span style="margin-left:auto">{escape(cfg.CATEGORIES[p["cat"]])}</span></div>'
            f'<h3>{escape(p["name"])}</h3><p>{escape(p["tagline"])}</p><div class="cf"><span class="price">{E.money(cfg, p["price"])}</span><s>{E.money(cfg, p["mrp"])}</s>'
            f'<button class="btn btn-sm">{escape(S["labels"]["view"])}</button></div></div></article>')


def site_css(E, cfg):
    b = cfg.BRAND
    pri, hi, acc, paper = b["primary"], b["highlight"], b["accent"], b["paper"]
    d = disp(cfg)
    return f"""
body{{background:{paper}}}
h1,h2,h3,.card h3{{font-family:{d};font-weight:900!important;text-transform:uppercase;letter-spacing:-.035em}}
.hero h1{{line-height:.95}}.hero h1 .hl{{background:{hi};box-shadow:0 0 0 4px #000;color:#000;padding:0 .1em}}
.ct,.chip,.pill,.btn,.eyebrow,.kicker,.track span{{font-family:{MONO}!important;text-transform:uppercase}}
.btn{{border-radius:0;border:4px solid #000;box-shadow:6px 6px 0 #000;color:#000;background:{hi};font-weight:700}}.btn:hover{{transform:translate(2px,2px);box-shadow:4px 4px 0 #000}}
.btn.ghost{{background:#fff}}.chip{{border-radius:0;border:3px solid #000;box-shadow:4px 4px 0 #000}}.chip.on,.chip:hover{{background:#000;color:{hi};border-color:#000}}
.pill{{border-radius:0;border:3px solid #000}}
.card{{border-radius:0;border:5px solid #000;box-shadow:10px 10px 0 #000}}.card:hover{{box-shadow:14px 14px 0 #000}}.card .thumb{{border-radius:0;border-bottom:5px solid #000}}
.ct .br-no{{background:#000;color:{hi};padding:0 8px;font-weight:700}}.ct .badge{{border-radius:0;border:2px solid #000}}
.steps>div,.faq details{{border-radius:0;border:4px solid #000;box-shadow:8px 8px 0 #000;background:#fff}}.steps>div:nth-child(1){{background:{hi}}}.steps>div:nth-child(2){{background:{pri}}}.steps>div:nth-child(3){{background:{acc}}}.steps>div *{{color:#000!important;opacity:1!important}}
.marquee{{border-block:5px solid #000;background:{hi}}}.track span{{color:#000}}
.bundle{{border-radius:0;border:6px solid #000;box-shadow:14px 14px 0 {pri}}}.bundle .pb{{border-radius:0;border:5px solid #000;background:{hi}!important;color:#000}}.bundle .pb p,.bundle .pb s{{color:#000}}
.mb{{border-radius:0;border:6px solid #000}}.eyebrow{{color:#000!important;background:{hi};padding:2px 8px;border:2px solid #000}}
.br-hero{{position:relative;padding:10px 26px 96px 0}}
.br-mail{{background:#fff;border:5px solid #000;box-shadow:14px 14px 0 #000}}.br-f{{display:flex;border-bottom:4px solid #000;font:700 14px {MONO}}}
.br-f b{{background:#000;color:#fff;padding:9px 12px;width:64px}}.br-f span{{padding:9px 12px}}
.br-body{{padding:18px;font-size:17px;line-height:1.5}}.br-body mark{{background:{hi};box-shadow:0 0 0 2px #000}}.br-body small{{display:block;margin-top:12px;padding-top:10px;border-top:3px dashed #000;font:12px {MONO}}}
.br-stat{{position:absolute;right:0;bottom:0;background:{pri};border:5px solid #000;box-shadow:8px 8px 0 #000;padding:12px 16px;font:700 13px {MONO};line-height:1.3}}
.br-stat span{{display:block;font:900 44px {d};letter-spacing:-.04em}}.br-stat i{{font-size:11px}}
.br-tag{{position:absolute;left:-10px;top:-14px;background:{acc};border:4px solid #000;padding:6px 10px;font:700 12px {MONO};text-transform:uppercase;transform:rotate(-3deg)}}
@media(max-width:700px){{.br-hero{{padding-right:8px}}.br-stat{{position:static;margin-top:22px;display:inline-block}}}}
"""
