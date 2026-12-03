"""Concept: editorial — magazine / newspaper layouts: serif mastheads, double rules, columns, drop caps, pull-quotes,
issue lines, contents pages, editor's redlines and classifieds. Purely typographic, no photos."""
from html import escape

SERIF = "'Source Serif 4',Georgia,serif"
SANS = "'Libre Franklin',Arial,sans-serif"


def _c(cfg):
    b = cfg.BRAND
    return b["primary"], b["accent"], b["highlight"], b["ink"], b["paper"], b["soft"]


def disp(cfg):
    return f"'{cfg.BRAND['display_font']}',Georgia,serif"


def rule(color, thick=4, thin=1.5, gap=4):
    return f'<div style="border-top:{thick}px solid {color};margin-bottom:{gap}px"></div><div style="border-top:{thin}px solid {color}"></div>'


def kicker(text, color, fs=18):
    return f'<div style="font-family:{SANS};font-weight:800;font-size:{fs}px;letter-spacing:.18em;text-transform:uppercase;color:{color}">{escape(text)}</div>'


def masthead(cfg, fs, color, line_color, issue, w=None, align="center"):
    b = cfg.BRAND
    return (f'<div style="text-align:{align}">{rule(line_color, max(2, fs//14), 1, max(3, fs//22))}'
            f'<div style="font-family:{disp(cfg)};font-weight:800;font-size:{fs}px;line-height:1.05;color:{color};letter-spacing:-.01em;padding:{fs*0.12:.0f}px 0 {fs*0.06:.0f}px">{escape(b["name"])}</div>'
            f'<div style="border-top:1px solid {line_color};border-bottom:1px solid {line_color};padding:{max(4, fs//16)}px 0;display:flex;justify-content:space-between;'
            f'font-family:{SANS};font-weight:600;font-size:{max(11, fs//5.5):.0f}px;letter-spacing:.12em;text-transform:uppercase;color:{color}">'
            + "".join(f'<span>{escape(x)}</span>' for x in issue) + '</div></div>')


def dropcap_para(text, fs, color, cap_color, cols=1, gap=28):
    first, rest = text[0], text[1:]
    return (f'<div style="column-count:{cols};column-gap:{gap}px;column-rule:1px solid {color}33;font-family:{SERIF};font-size:{fs}px;line-height:1.45;color:{color};text-align:left">'
            f'<span style="float:left;font-family:{SERIF};font-weight:600;font-size:{fs*3.4:.0f}px;line-height:.8;padding:{fs*0.18:.0f}px {fs*0.25:.0f}px 0 0;color:{cap_color}">{escape(first)}</span>{escape(rest)}</div>')


def text_lines(n, color, w="100%", h=8, gap=12, last=0.6):
    return (f'<div style="display:grid;gap:{gap}px;width:{w}">' + "".join(
        f'<div style="height:{h}px;background:{color};width:{(last if i == n - 1 else 1)*100:.0f}%"></div>' for i in range(n)) + '</div>')


def issue_line(cfg, p=None, n=None):
    no = f"No. {p['id']:02d}" if p else (n or "Vol. 1")
    return ["Vol. 1", no, "December 2026", cfg.BRAND["domain"]]


# ---------------------------------------------------------------- covers & banners
def cover(E, cfg, p):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    bg, fg, ac = cfg.CAT_STYLE[p["cat"]]
    fmt = p.get("fmt_label") or E.FMT.get(p["fmt"], p["fmt"])
    toc = "".join(f'<div style="display:flex;gap:14px;align-items:baseline;padding:11px 0;border-bottom:1px solid {fg}33">'
                  f'<span style="font-family:{disp(cfg)};font-weight:700;font-size:30px;color:{ac};width:40px">{i+1}</span>'
                  f'<span style="font-family:{SERIF};font-size:21px;color:{fg};line-height:1.25">{escape(x)}</span></div>' for i, x in enumerate(p["includes"][:4]))
    fs = 72 if len(p["name"]) < 22 else (60 if len(p["name"]) < 30 else 52)
    return (f'<div style="position:absolute;inset:0;padding:40px 56px;display:flex;flex-direction:column;box-sizing:border-box">'
            f'{masthead(cfg, 66, fg, fg, issue_line(cfg, p))}'
            f'<div style="flex:1;display:flex;gap:44px;margin-top:30px;min-height:0">'
            f'<div style="flex:1;display:flex;flex-direction:column;min-width:0">{kicker(cfg.CATEGORIES[p["cat"]] + " · " + fmt, ac, 17)}'
            f'<div style="font-family:{disp(cfg)};font-weight:800;font-size:{fs}px;line-height:1.02;color:{fg};margin:16px 0 18px;letter-spacing:-.015em">{escape(p["name"])}</div>'
            f'<div style="font-family:{SERIF};font-style:italic;font-size:26px;line-height:1.35;color:{fg};opacity:.85">{escape(p["tagline"])}</div>'
            f'<div style="margin-top:auto;font-family:{SANS};font-weight:700;font-size:15px;letter-spacing:.14em;color:{fg};opacity:.7">BY THE {escape(cfg.BRAND["name"].upper())} DESK</div></div>'
            f'<div style="width:400px;flex:none;border-left:2px solid {fg};padding-left:30px">{kicker("Inside this issue", fg, 15)}<div style="margin-top:6px">{toc}</div></div></div></div>'
            f'<div style="position:absolute;right:56px;top:44px;width:86px;height:86px;border-radius:50%;background:{ac};display:grid;place-items:center;color:{bg};'
            f'font-family:{disp(cfg)};font-weight:800;font-size:30px;transform:rotate(-8deg)">{p["id"]:02d}</div>'), bg


def banner(E, cfg, key, w, h, fan_src):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    b = cfg.BRAND
    wide = w > h * 1.4
    u = min(h, w * 0.36) if wide else w * 0.46
    ms = int(u * 0.2)
    cols = 3 if wide else 2
    col = lambda i: (f'<div style="flex:1;border-left:{1 if i else 0}px solid {ink}44;padding-left:{18 if i else 0}px">'
                     f'{kicker(["Voice", "Hooks", "Workflow"][i % 3], pri, max(11, int(u*0.032)))}<div style="height:{int(u*0.02)}px"></div>{text_lines(6, ink + "2A", "100%", max(5, int(u*0.014)), max(7, int(u*0.026)))}</div>')
    news = f'<div style="display:flex;gap:18px">{"".join(col(i) for i in range(cols))}</div>'
    body = (f'<div style="position:absolute;inset:0;padding:{int(h*0.08)}px {int(w*0.05)}px;display:flex;flex-direction:column;gap:{int(u*0.05)}px;box-sizing:border-box">'
            f'{masthead(cfg, ms, ink, ink, issue_line(cfg, n="Special edition"))}'
            f'<div style="display:flex;gap:{int(w*0.04)}px;flex:1;{"" if wide else "flex-direction:column"}">'
            f'<div style="flex:1.3"><div style="font-family:{disp(cfg)};font-weight:800;font-size:{int(u*0.15)}px;line-height:1.02;color:{ink}">{E.hl(b["banner_line"])}</div>'
            f'<div style="font-family:{SERIF};font-style:italic;font-size:{int(u*0.05)}px;color:{ink};opacity:.8;margin-top:{int(u*0.03)}px">{escape(b["banner_sub"])}</div></div>'
            f'<div style="flex:1">{news}</div></div></div>')
    return body, paper


# ---------------------------------------------------------------- posts & ads
def creative(E, cfg, it, cov):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    b = cfg.BRAND
    dark = it.get("dark", False)
    bg = ink if dark else paper
    fg = paper if dark else ink
    k = it["kind"]
    head = f'<div style="font-family:{disp(cfg)};font-weight:800;font-size:{it.get("size", 84)}px;line-height:1.03;color:{fg};letter-spacing:-.015em">{E.hl(it["head"])}</div>'
    deck = f'<div style="font-family:{SERIF};font-style:italic;font-size:32px;line-height:1.4;color:{fg};opacity:.85">{E.hl(it["sub"])}</div>' if it.get("sub") else ""
    kick = kicker(it.get("kicker", ""), pri if not dark else hi, 22) if it.get("kicker") else ""
    top = masthead(cfg, 54, fg, fg, issue_line(cfg, n=it.get("issue", "Weekly")))
    foot = (f'<div style="border-top:2px solid {fg};padding-top:16px;display:flex;justify-content:space-between;align-items:center;font-family:{SANS};font-weight:700;'
            f'font-size:20px;letter-spacing:.12em;text-transform:uppercase;color:{fg}">{E.brand_html(cfg, 40, 32, fg)}<span>{escape(it.get("foot", b["handle"]))}</span></div>')

    ZD = dict(pullquote=1.15, contents=1.18, anatomy=1.16, redline=1.15, stat=1.08, classifieds=1.25, article=1.1, offer=1.0)
    z = it.get("zoom", ZD.get(k, 1))

    def frame(inner, gap=26):
        inner = f'<div style="zoom:{z}">{inner}</div>'
        return (f'<div style="position:relative;padding:56px 66px;display:flex;flex-direction:column;height:100%;box-sizing:border-box;gap:{gap}px">'
                f'{top}{kick}{head}{deck}<div style="flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0">{inner}</div>{foot}</div>'), bg

    if k == "pullquote":
        inner = (f'<div style="position:relative;padding:20px 0 0 30px;border-left:8px solid {pri}">'
                 f'<div style="position:absolute;left:10px;top:-120px;font-family:{disp(cfg)};font-size:300px;line-height:1;color:{pri};opacity:.25">“</div>'
                 f'<div style="font-family:{SERIF};font-style:italic;font-size:{it.get("qsize", 54)}px;line-height:1.3;color:{fg}">{E.hl(it["quote"])}</div>'
                 f'<div style="margin-top:26px;font-family:{SANS};font-weight:700;font-size:24px;letter-spacing:.12em;text-transform:uppercase;color:{fg};opacity:.75">— {escape(it["attr"])}</div></div>')
        return frame(inner)
    if k == "contents":
        rows = "".join(f'<div style="display:flex;gap:26px;align-items:baseline;padding:16px 0;border-bottom:1.5px solid {fg}44">'
                       f'<span style="font-family:{disp(cfg)};font-weight:800;font-size:58px;color:{pri};width:80px;flex:none">{escape(n)}</span>'
                       f'<div><div style="font-family:{disp(cfg)};font-weight:700;font-size:38px;color:{fg};line-height:1.15">{escape(t)}</div>'
                       f'<div style="font-family:{SERIF};font-size:26px;color:{fg};opacity:.75;margin-top:4px">{escape(d)}</div></div></div>' for n, t, d in it["items"])
        return frame(f'<div>{rows}</div>')
    if k == "anatomy":
        parts = ""
        for lbl, txt, note in it["parts"]:
            parts += (f'<div style="display:grid;grid-template-columns:1fr 290px;gap:26px;align-items:start;padding:20px 0;border-bottom:1.5px dashed {fg}55">'
                      f'<div><div style="font-family:{SANS};font-weight:800;font-size:19px;letter-spacing:.16em;color:{pri}">{escape(lbl)}</div>'
                      f'<div style="font-family:{SERIF};font-size:33px;line-height:1.4;color:{fg};margin-top:6px">{E.hl(txt)}</div></div>'
                      f'<div style="font-family:{SERIF};font-style:italic;font-size:24px;line-height:1.35;color:{acc if not dark else hi};border-left:3px solid {acc if not dark else hi};padding-left:14px">{escape(note)}</div></div>')
        return frame(f'<div>{parts}</div>', 22)
    if k == "redline":
        rows = ""
        for old, new in it["edits"]:
            rows += (f'<div style="padding:18px 0;border-bottom:1.5px solid {fg}33"><div style="font-family:{SERIF};font-size:30px;line-height:1.35;color:{fg};opacity:.55;text-decoration:line-through;text-decoration-color:{pri};text-decoration-thickness:3px">{escape(old)}</div>'
                     f'<div style="font-family:{SERIF};font-size:36px;line-height:1.35;color:{fg};margin-top:8px"><span style="font-family:{SANS};font-weight:800;font-size:20px;letter-spacing:.1em;color:#fff;background:{pri};padding:3px 9px;margin-right:12px;vertical-align:middle">EDIT</span>{E.hl(new)}</div></div>')
        return frame(f'<div style="background:#fff;padding:20px 36px;box-shadow:0 30px 60px -40px rgba(0,0,0,.4);border:1px solid {fg}22">{rows}</div>')
    if k == "stat":
        inner = (f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:0;border-top:3px solid {fg};border-bottom:3px solid {fg}">' + "".join(
            f'<div style="padding:34px 28px 30px {0 if i == 0 else 34}px;{"border-left:1.5px solid " + fg + "66" if i else ""}">'
            f'<div style="font-family:{disp(cfg)};font-weight:800;font-size:170px;line-height:.9;color:{[pri, acc][i] if not dark else [hi, paper][i]}">{escape(big)}</div>'
            f'<div style="font-family:{SERIF};font-size:31px;line-height:1.35;color:{fg};margin-top:14px">{escape(lbl)}</div></div>' for i, (big, lbl) in enumerate(it["stats"])) + '</div>'
                 f'<div style="font-family:{SANS};font-size:19px;color:{fg};opacity:.75;margin-top:16px">Source: {escape(it["source"])}</div>'
                 + (f'<div style="margin-top:30px">{dropcap_para(it["body"], 32, fg, pri, 1, 34)}</div>' if it.get("body") else ""))
        return frame(inner)
    if k == "classifieds":
        boxes = "".join(f'<div style="border:2px solid {fg};padding:22px 24px;{"background:" + hi + ";" if i == it.get("hi_box", -1) else ""}">'
                        f'<div style="font-family:{SANS};font-weight:800;font-size:20px;letter-spacing:.16em;color:{pri if i != it.get("hi_box", -1) else ink}">{escape(t)}</div>'
                        f'<div style="font-family:{disp(cfg)};font-weight:800;font-size:40px;line-height:1.05;color:{fg if i != it.get("hi_box", -1) else ink};margin:8px 0">{escape(h)}</div>'
                        f'<div style="font-family:{SERIF};font-size:25px;line-height:1.35;color:{fg if i != it.get("hi_box", -1) else ink}">{escape(d)}</div></div>' for i, (t, h, d) in enumerate(it["ads"]))
        return frame(f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px">{boxes}</div>')
    if k == "article":
        inner = dropcap_para(it["body"], 33, fg, pri, 2, 40)
        if it.get("pull"):
            inner += (f'<div style="margin-top:30px;border-top:3px solid {fg};border-bottom:1px solid {fg};padding:20px 0;font-family:{disp(cfg)};font-weight:700;font-style:italic;'
                      f'font-size:44px;line-height:1.2;color:{pri};text-align:center">{escape(it["pull"])}</div>')
        return frame(inner)
    if k == "product":
        p = next(x for x in cfg.PRODUCTS if x["slug"] == it["product"])
        inc = "".join(f'<div style="display:flex;gap:16px;align-items:baseline;padding:14px 0;border-bottom:1px solid {fg}33"><span style="font-family:{disp(cfg)};font-weight:800;font-size:38px;color:{pri};width:44px">{i+1}</span>'
                      f'<span style="font-family:{SERIF};font-size:31px;color:{fg}">{escape(x)}</span></div>' for i, x in enumerate(p["includes"][:4]))
        outc = "".join(f'<div style="font-family:{SERIF};font-size:30px;line-height:1.35;color:{fg};padding:10px 0;border-bottom:1px solid {fg}33">— {escape(x)}</div>' for x in p["outcomes"][:3])
        inner = (f'<div style="font-family:{SERIF};font-style:italic;font-size:33px;line-height:1.4;color:{fg};opacity:.88">{escape(p["desc"])}</div>'
                 f'<div style="display:grid;grid-template-columns:1.1fr 1fr;gap:36px;margin-top:30px">'
                 f'<div>{kicker("Inside", fg, 18)}<div style="border-top:3px solid {fg};margin-top:8px">{inc}</div></div>'
                 f'<div>{kicker("You get", fg, 18)}<div style="border-top:3px solid {fg};margin-top:8px">{outc}</div></div></div>'
                 f'<div style="display:flex;justify-content:space-between;align-items:center;margin-top:34px;border:3px solid {fg};padding:22px 28px">'
                 f'<div><s style="font-family:{SANS};font-size:26px;color:{fg};opacity:.6">{E.money(cfg, p["mrp"])}</s>'
                 f'<div style="font-family:{disp(cfg)};font-weight:800;font-size:84px;line-height:1;color:{fg}">{E.money(cfg, p["price"])}</div></div>'
                 f'<span style="font-family:{SANS};font-weight:800;font-size:28px;letter-spacing:.08em;text-transform:uppercase;padding:22px 32px;background:{pri};color:#fff">{escape(it.get("cta", "Get it"))} →</span></div>')
        it = dict(it, kicker=it.get("kicker", f"{cfg.CATEGORIES[p['cat']]} · No. {p['id']:02d}"))
        kick = kicker(it["kicker"], pri if not dark else hi, 22)
        return (f'<div style="position:relative;padding:56px 66px;display:flex;flex-direction:column;height:100%;box-sizing:border-box;gap:22px">'
                f'{top}{kick}{head}<div style="flex:1;display:flex;flex-direction:column;justify-content:center"><div style="zoom:{it.get("zoom", 1.07)}">{inner}</div></div>{foot}</div>'), bg
    if k == "offer":
        names = "".join(f'<div style="display:flex;justify-content:space-between;gap:12px;padding:8px 0;border-bottom:1px dotted {fg}66;font-family:{SERIF};font-size:23px;color:{fg}">'
                        f'<span>{i+1:02d}. {escape(p["name"])}</span><span style="font-family:{SANS};font-weight:600;opacity:.7">{E.money(cfg, p["mrp"])}</span></div>' for i, p in enumerate(cfg.PRODUCTS))
        inner = (f'<div style="border:3px double {fg};outline:2px solid {fg};outline-offset:6px;padding:26px 32px;background:{"#fff" if not dark else "#1E1E1E"}">'
                 f'{kicker("Subscription card · " + cfg.BUNDLE["name"], pri, 18)}<div style="margin-top:10px">{names}</div>'
                 f'<div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:18px"><div><s style="font-family:{SANS};font-size:26px;color:{fg};opacity:.6">{E.money(cfg, cfg.BUNDLE["mrp"])}</s>'
                 f'<div style="font-family:{disp(cfg)};font-weight:800;font-size:96px;line-height:1;color:{pri}">{E.money(cfg, cfg.BUNDLE["price"])}</div></div>'
                 f'<span style="font-family:{SANS};font-weight:800;font-size:26px;letter-spacing:.08em;text-transform:uppercase;padding:20px 30px;background:{fg};color:{bg}">{escape(it.get("cta", "Get it"))} →</span></div></div>')
        return frame(inner, 22)
    raise ValueError(k)


# ---------------------------------------------------------------- site
def hero(E, cfg, img):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    b = cfg.BRAND
    cols = "".join(f'<div class="ed-col"><div class="ed-k">{escape(k)}</div><div class="ed-h">{escape(h)}</div><p>{escape(t)}</p></div>'
                   for k, h, t in [("Voice", "Sound like the client, not like AI", "A 40-question interview builds a voice profile every draft is checked against."),
                                   ("Workflow", "Draft, review, approve, publish", "A clear approval loop — the client always signs off and posts from their own account."),
                                   ("Business", "Package, price, pitch", "Pricing calculator, proposal outline and honest outreach scripts.")])
    return (f'<div class="ed-hero fade d3"><div class="ed-mast">{escape(b["name"])}</div>'
            f'<div class="ed-issue"><span>Vol. 1</span><span>Special edition</span><span>December 2026</span></div>'
            f'<div class="ed-lead">The quiet craft behind <em>great</em> founder posts</div><div class="ed-cols">{cols}</div></div>')


def card(E, cfg, p, img):
    S = cfg.SITE
    return (f'<article class="card reveal" data-cat="{p["cat"]}" data-slug="{p["slug"]}" tabindex="0"><div class="thumb"><img src="{img(p)}" alt="{escape(p["name"])}" loading="lazy" width="640" height="360"></div>'
            f'<div class="cb"><div class="ct"><span class="ed-no">No. {p["id"]:02d}</span>{f"<span class=badge>{escape(p["badge"])}</span>" if p.get("badge") else ""}<span style="margin-left:auto">{escape(cfg.CATEGORIES[p["cat"]])}</span></div>'
            f'<h3>{escape(p["name"])}</h3><p>{escape(p["tagline"])}</p><div class="cf"><span class="price">{E.money(cfg, p["price"])}</span><s>{E.money(cfg, p["mrp"])}</s>'
            f'<button class="btn btn-sm">{escape(S["labels"]["view"])}</button></div></div></article>')


def site_css(E, cfg):
    b = cfg.BRAND
    ink, pri, paper = b["ink"], b["primary"], b["paper"]
    d = disp(cfg)
    return f"""
body{{background:{paper}}}
p,.lead,.faq p{{font-family:{SERIF}}}
.hero h1{{font-weight:800}}.ed-hero{{border-top:5px solid {ink};border-bottom:1.5px solid {ink};padding:10px 0 18px;background:{paper}}}
.ed-mast{{font-family:{d};font-weight:800;font-size:58px;text-align:center;line-height:1.1;border-top:1.5px solid {ink};margin-top:3px;padding-top:6px}}
.ed-issue{{display:flex;justify-content:space-between;border-top:1px solid {ink};border-bottom:1px solid {ink};padding:5px 0;font:600 11px {SANS};letter-spacing:.14em;text-transform:uppercase}}
.ed-lead{{font-family:{d};font-weight:800;font-size:32px;line-height:1.1;margin:16px 0 12px}}.ed-lead em{{color:{pri}}}
.ed-cols{{display:grid;grid-template-columns:repeat(3,1fr);gap:0}}.ed-col{{padding:0 14px;border-left:1px solid {ink}44}}.ed-col:first-child{{padding-left:0;border-left:0}}
.ed-k{{font:800 11px {SANS};letter-spacing:.16em;text-transform:uppercase;color:{pri}}}.ed-h{{font-family:{d};font-weight:700;font-size:18px;line-height:1.2;margin:4px 0 6px}}
.ed-col p{{font-size:14px;line-height:1.45;color:#333;text-align:left}}
.card{{border-radius:0;border:0;border-top:4px solid {ink};background:transparent;box-shadow:none}}.card .thumb{{border-radius:0;margin-top:10px}}.card .thumb img{{border-radius:0}}
.card h3{{font-family:{d};font-weight:800;font-size:24px}}.ct .ed-no{{font:800 12px {SANS};letter-spacing:.14em;color:{pri}}}
.btn,.chip{{border-radius:0}}.btn{{text-transform:uppercase;letter-spacing:.06em;font-family:{SANS}}}
.steps>div,.faq details{{border-radius:0;border:0;border-top:3px solid {ink};background:transparent}}
.head h2::after{{content:"";display:block;margin-top:12px;height:6px;border-top:3px solid {ink};border-bottom:1px solid {ink};width:120px}}
.bundle{{border-radius:0}}
@media(max-width:700px){{.ed-cols{{grid-template-columns:1fr}}.ed-col{{border-left:0;padding:8px 0;border-top:1px solid {ink}44}}.ed-mast{{font-size:42px}}}}
"""
