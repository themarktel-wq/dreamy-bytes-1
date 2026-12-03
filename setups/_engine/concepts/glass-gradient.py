"""Concept: glass-gradient — mesh gradients, frosted glass panels, soft glow, studio-lit generic product objects
(bottle, jar, box, tube) on pedestals. No real brands, no photos."""
import re
from html import escape

GLASS = "background:rgba(255,255,255,.16);border:1.5px solid rgba(255,255,255,.42);backdrop-filter:blur(26px);-webkit-backdrop-filter:blur(26px);box-shadow:0 30px 80px -30px rgba(20,10,60,.45),inset 0 1px 0 rgba(255,255,255,.5)"
MESHES = [
    ("#2A1B5E", [("#7B5CFF", "20% 25%"), ("#FF8A6B", "85% 20%"), ("#5FE3D0", "75% 90%"), ("#FF6FB5", "10% 95%")]),
    ("#14244F", [("#5FE3D0", "15% 20%"), ("#7B5CFF", "80% 30%"), ("#FFB36B", "60% 95%"), ("#3D7BFF", "5% 90%")]),
    ("#3B1240", [("#FF6FB5", "20% 15%"), ("#FFB36B", "90% 40%"), ("#7B5CFF", "40% 95%"), ("#FF8A6B", "0% 70%")]),
    ("#0F2B33", [("#5FE3D0", "80% 15%"), ("#9BFFB0", "10% 30%"), ("#7B5CFF", "85% 95%"), ("#3D7BFF", "20% 100%")]),
    ("#F3EEFF", [("#C9B8FF", "15% 20%"), ("#FFD0C2", "85% 25%"), ("#B8F3EA", "70% 95%"), ("#FFC4E2", "5% 90%")]),
]


def _c(cfg):
    b = cfg.BRAND
    return b["primary"], b["accent"], b["highlight"], b["ink"], b["paper"]


def disp(cfg):
    return f"'{cfg.BRAND['display_font']}',Inter,sans-serif"


def mesh(i=0, size=70):
    base, pts = MESHES[i % len(MESHES)]
    g = ",".join(f"radial-gradient(circle at {pos},{c} 0%,transparent {size}%)" for c, pos in pts)
    return f"background:{g},{base}"


def hlg(text, color="#FFE1C7"):
    s = escape(text)
    return re.sub(r"\[\[(.+?)\]\]", lambda m: f'<span style="background:linear-gradient(90deg,#FFD3A8,#FF9ACB,#B9A5FF);-webkit-background-clip:text;background-clip:text;color:transparent">{m.group(1)}</span>', s)


def glass(inner, pad=28, r=28, style=""):
    return f'<div style="{GLASS};border-radius:{r}px;padding:{pad}px;{style}">{inner}</div>'


def obj(kind, h, c1="#F4EFFF", c2="#B9A5FF", label=""):
    """Generic studio object on a pedestal. h = total height px."""
    u = h / 100
    lab = (f'<div style="position:absolute;left:18%;right:18%;top:46%;text-align:center;font-family:Sora,sans-serif;font-weight:700;font-size:{u*5.5:.0f}px;'
           f'letter-spacing:.18em;color:rgba(30,20,60,.55)">{escape(label)}</div>') if label else ""
    shine = f'<div style="position:absolute;left:16%;top:8%;width:9%;height:76%;border-radius:999px;background:linear-gradient(180deg,rgba(255,255,255,.85),rgba(255,255,255,0));filter:blur({u*0.6:.1f}px)"></div>'
    if kind == "bottle":
        body = (f'<div style="position:absolute;left:50%;transform:translateX(-50%);top:0;width:{u*16:.0f}px;height:{u*14:.0f}px;border-radius:{u*3:.0f}px {u*3:.0f}px {u:.0f}px {u:.0f}px;background:linear-gradient(90deg,#2B2346,#6B5E9A 45%,#2B2346)"></div>'
                f'<div style="position:absolute;left:50%;transform:translateX(-50%);top:{u*13:.0f}px;width:{u*9:.0f}px;height:{u*6:.0f}px;background:linear-gradient(90deg,#CFC6EA,#fff,#CFC6EA)"></div>'
                f'<div style="position:absolute;left:50%;transform:translateX(-50%);top:{u*18:.0f}px;width:{u*40:.0f}px;height:{u*64:.0f}px;border-radius:{u*10:.0f}px;background:linear-gradient(100deg,{c2},{c1} 40%,#fff 55%,{c2});box-shadow:inset 0 0 {u*6:.0f}px rgba(255,255,255,.6)">{shine}{lab}</div>')
        w = u * 40
    elif kind == "jar":
        body = (f'<div style="position:absolute;left:50%;transform:translateX(-50%);top:{u*22:.0f}px;width:{u*56:.0f}px;height:{u*14:.0f}px;border-radius:{u*4:.0f}px;background:linear-gradient(90deg,#3A2F5E,#8E80C4 45%,#3A2F5E)"></div>'
                f'<div style="position:absolute;left:50%;transform:translateX(-50%);top:{u*35:.0f}px;width:{u*54:.0f}px;height:{u*47:.0f}px;border-radius:{u*6:.0f}px {u*6:.0f}px {u*12:.0f}px {u*12:.0f}px;background:linear-gradient(100deg,{c2},{c1} 40%,#fff 55%,{c2})">{shine}{lab}</div>')
        w = u * 56
    elif kind == "tube":
        body = (f'<div style="position:absolute;left:50%;transform:translateX(-50%);top:{u*4:.0f}px;width:{u*30:.0f}px;height:{u*8:.0f}px;background:linear-gradient(90deg,{c2},#fff,{c2});border-radius:{u:.0f}px"></div>'
                f'<div style="position:absolute;left:50%;transform:translateX(-50%);top:{u*11:.0f}px;width:{u*30:.0f}px;height:{u*58:.0f}px;background:linear-gradient(100deg,{c2},{c1} 40%,#fff 55%,{c2});clip-path:polygon(0 0,100% 0,88% 100%,12% 100%)">{shine}{lab}</div>'
                f'<div style="position:absolute;left:50%;transform:translateX(-50%);top:{u*68:.0f}px;width:{u*16:.0f}px;height:{u*14:.0f}px;border-radius:{u*3:.0f}px;background:linear-gradient(90deg,#2B2346,#6B5E9A 45%,#2B2346)"></div>')
        w = u * 30
    else:  # box
        body = (f'<div style="position:absolute;left:50%;transform:translateX(-50%);top:{u*14:.0f}px;width:{u*52:.0f}px;height:{u*68:.0f}px;border-radius:{u*2:.0f}px;background:linear-gradient(100deg,{c2},{c1} 45%,#fff 58%,{c2})">'
                f'<div style="position:absolute;left:0;right:0;top:0;height:{u*10:.0f}px;background:rgba(255,255,255,.45)"></div>{lab}</div>')
        w = u * 52
    ped = (f'<div style="position:absolute;left:50%;transform:translateX(-50%);bottom:0;width:{max(w * 1.9, u * 70):.0f}px;height:{u*16:.0f}px;border-radius:50%;'
           f'background:radial-gradient(ellipse at 50% 35%,rgba(255,255,255,.75),rgba(255,255,255,.18) 60%,transparent 72%)"></div>'
           f'<div style="position:absolute;left:50%;transform:translateX(-50%);bottom:{u*5:.0f}px;width:{w*1.15:.0f}px;height:{u*6:.0f}px;border-radius:50%;background:rgba(20,10,50,.35);filter:blur({u*2:.0f}px)"></div>')
    glow = f'<div style="position:absolute;left:50%;top:40%;transform:translate(-50%,-50%);width:{u*90:.0f}px;height:{u*90:.0f}px;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.45),transparent 65%)"></div>'
    return f'<div style="position:relative;width:{max(w*2, u*80):.0f}px;height:{h:.0f}px">{glow}{ped}{body}</div>'


KINDS = {"learn": "bottle", "shoot": "jar", "edit": "tube", "sell": "box"}
MI = {"learn": 0, "shoot": 1, "edit": 2, "sell": 3}


# ---------------------------------------------------------------- covers & banners
def cover(E, cfg, p):
    fmt = p.get("fmt_label") or E.FMT.get(p["fmt"], p["fmt"])
    n = len(p["name"])
    fs = 58 if n < 22 else (50 if n < 30 else 44)
    chips = "".join(f'<span style="{GLASS};border-radius:999px;padding:9px 18px;font-size:19px;color:#fff;font-weight:600">{escape(x)}</span>' for x in p["includes"][:3])
    card = glass(f'<div style="font-size:16px;letter-spacing:.16em;text-transform:uppercase;color:rgba(255,255,255,.8);font-weight:600">{escape(cfg.CATEGORIES[p["cat"]])} · {escape(fmt)}</div>'
                 f'<div style="font-family:{disp(cfg)};font-weight:700;font-size:{fs}px;line-height:1.04;color:#fff;margin:14px 0 14px;letter-spacing:-.02em">{escape(p["name"])}</div>'
                 f'<div style="font-size:23px;line-height:1.4;color:rgba(255,255,255,.88)">{escape(p["tagline"])}</div>', 34, 30)
    return (f'<div style="position:absolute;inset:0;{mesh(MI[p["cat"]])}"></div>'
            f'<div style="position:absolute;inset:0;padding:50px 56px;display:flex;gap:30px;align-items:center;font-family:Inter,sans-serif">'
            f'<div style="flex:1.25;display:flex;flex-direction:column;gap:22px">{card}<div style="display:flex;flex-wrap:wrap;gap:10px">{chips}</div></div>'
            f'<div style="flex:1;display:flex;justify-content:center">{obj(KINDS[p["cat"]], 470, label=cfg.BRAND["wordmark"][:4].upper())}</div></div>'
            f'<div style="position:absolute;right:40px;top:30px;font-family:{disp(cfg)};font-weight:700;font-size:22px;color:rgba(255,255,255,.75)">{p["id"]:02d}/12</div>'), "#2A1B5E"


def banner(E, cfg, key, w, h, fan_src):
    b = cfg.BRAND
    wide = w > h * 1.4
    u = min(h, w * 0.42) if wide else w * 0.5
    objs = "".join(f'<div style="margin:0 -{int(u*0.05)}px">{obj(k, int(u*(0.72 if i == 1 else 0.56)), label="")}</div>' for i, k in enumerate(["jar", "bottle", "tube"]))
    head = glass(f'<div style="font-family:{disp(cfg)};font-weight:700;font-size:{int(u*0.12)}px;line-height:1.02;color:#fff;letter-spacing:-.02em">{hlg(b["banner_line"])}</div>'
                 f'<div style="font-size:{int(u*0.042)}px;color:rgba(255,255,255,.85);margin-top:{int(u*0.03)}px">{escape(b["banner_sub"])}</div>', int(u * 0.06), int(u * 0.06))
    brand = f'<div style="margin-bottom:{int(u*0.04)}px">{E.brand_html(cfg, int(u*0.07), int(u*0.06), "#fff")}</div>'
    if wide:
        body = (f'<div style="position:absolute;inset:0;display:flex;align-items:center;gap:{int(w*0.03)}px;padding:0 {int(w*0.06)}px">'
                f'<div style="flex:1.1">{brand}{head}</div><div style="flex:1;display:flex;justify-content:center;align-items:flex-end">{objs}</div></div>')
    else:
        body = (f'<div style="position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:{int(h*0.04)}px;padding:0 {int(w*0.08)}px">'
                f'<div style="width:100%">{brand}{head}</div><div style="display:flex;align-items:flex-end">{objs}</div></div>')
    return f'<div style="position:absolute;inset:0;{mesh(0)}"></div>' + body, "#2A1B5E"


# ---------------------------------------------------------------- posts & ads
def creative(E, cfg, it, cov):
    pri, acc, hi, ink, paper = _c(cfg)
    b = cfg.BRAND
    k = it["kind"]
    ZD = {"before_after": 1.28, "prompt": 1.35, "specs": 1.4, "steps": 1.42, "checklist": 1.45, "grid": 1.12, "product": 1.08, "offer": 1.18, "hero": 1.0}
    mi = it.get("mesh", 0)
    top = (f'<div style="display:flex;align-items:center;gap:14px">{E.brand_html(cfg, 46, 34, "#fff")}'
           f'<span style="margin-left:auto;{GLASS};border-radius:999px;padding:8px 18px;font-size:20px;font-weight:600;color:#fff">{escape(it.get("tag", k))}</span></div>')
    head = f'<div style="font-family:{disp(cfg)};font-weight:700;font-size:{it.get("size", 84)}px;line-height:1.04;letter-spacing:-.025em;color:#fff">{hlg(it["head"])}</div>'
    sub = f'<div style="font-size:30px;line-height:1.4;color:rgba(255,255,255,.88)">{escape(it["sub"])}</div>' if it.get("sub") else ""
    foot = (f'<div style="display:flex;align-items:center;font-size:21px;color:rgba(255,255,255,.85);font-weight:500">'
            f'<span>{escape(b["domain"])}</span><span style="margin-left:auto">{escape(it.get("foot", b["handle"]))}</span></div>')

    def frame(inner, gap=30):
        return (f'<div style="position:absolute;inset:0;{mesh(mi)}"></div><div style="position:absolute;left:0;right:0;top:0;height:42%;background:linear-gradient(180deg,rgba(24,12,60,.42),transparent)"></div><div style="position:relative;height:100%;box-sizing:border-box;padding:56px 60px 48px;'
                f'display:flex;flex-direction:column;gap:{gap}px;font-family:Inter,sans-serif">{top}{head}{sub}'
                f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0"><div style="zoom:{it.get("zoom", ZD.get(k, 1))}">{inner}</div></div>{foot}</div>'), "#2A1B5E"

    T = lambda s, fs=28, wgt=500, op=.92: f'<div style="font-size:{fs}px;line-height:1.4;color:rgba(255,255,255,{op});font-weight:{wgt}">{s}</div>'
    if k == "hero":
        inner = (f'<div style="display:flex;justify-content:center;margin-bottom:-30px">{obj(it.get("obj", "bottle"), 560, label=b["wordmark"][:4].upper())}</div>'
                 + glass(T(escape(it["caption"]), 30, 600), 26, 26))
        return frame(inner)
    if k == "before_after":
        left = (f'<div style="flex:1;border-radius:26px;overflow:hidden;background:#D9D6DF;padding:26px;display:flex;flex-direction:column;align-items:center">'
                f'<div style="align-self:flex-start;background:rgba(0,0,0,.55);color:#fff;border-radius:999px;padding:6px 14px;font-size:19px;font-weight:600">{escape(it["labels"][0])}</div>'
                f'<div style="filter:grayscale(.6) brightness(.95);margin-top:20px">{obj(it.get("obj", "jar"), 380)}</div></div>')
        right = (f'<div style="flex:1;border-radius:26px;overflow:hidden;{mesh(it.get("mesh2", 4))};padding:26px;display:flex;flex-direction:column;align-items:center;position:relative">'
                 f'<div style="position:absolute;right:30px;top:90px;width:90px;height:90px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#FFC4A8)"></div>'
                 f'<div style="position:absolute;left:24px;bottom:60px;width:60px;height:60px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#B8A5FF)"></div>'
                 f'<div style="align-self:flex-start;{GLASS};border-radius:999px;padding:6px 14px;font-size:19px;font-weight:600;color:#3A2A6E">{escape(it["labels"][1])}</div>'
                 f'<div style="margin-top:20px">{obj(it.get("obj", "jar"), 380)}</div></div>')
        return frame(f'<div style="display:flex;gap:22px">{left}{right}</div>' + (f'<div style="margin-top:20px">{T(escape(it["note"]), 22, 500, .8)}</div>' if it.get("note") else ""))
    if k == "prompt":
        tags = "".join(f'<span style="{GLASS};border-radius:999px;padding:8px 16px;font-size:20px;color:#fff;font-weight:600">{escape(x)}</span>' for x in it["tags"])
        inner = glass(f'<div style="font-size:18px;letter-spacing:.16em;text-transform:uppercase;color:rgba(255,255,255,.75);font-weight:700">Prompt</div>'
                      f'<div style="font-size:31px;line-height:1.5;color:#fff;margin-top:12px;font-weight:500">{re.sub(r"\[\[(.+?)\]\]", lambda m: f'<span style="background:rgba(30,15,70,.45);border-radius:8px;padding:2px 8px;color:#FFE1C7;font-weight:700;-webkit-box-decoration-break:clone;box-decoration-break:clone">{m.group(1)}</span>', escape(it["prompt"]))}</div>', 34, 28)
        return frame(inner + f'<div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:22px">{tags}</div>')
    if k == "specs":
        rows = "".join(f'<div style="padding:14px 0;border-top:{1 if i else 0}px solid rgba(255,255,255,.3)">'
                       f'<div style="font-family:{disp(cfg)};font-weight:700;font-size:44px;line-height:1.1;color:#fff">{escape(a)}</div>{T(escape(t), 25)}</div>' for i, (a, t) in enumerate(it["rows"]))
        return frame(glass(rows, 30, 28) + f'<div style="margin-top:16px">{T("Source: " + escape(it["source"]), 19, 500, .75)}</div>')
    if k == "steps":
        tiles = "".join(glass(f'<div style="font-family:{disp(cfg)};font-weight:700;font-size:64px;line-height:1;background:linear-gradient(90deg,#FFD3A8,#FF9ACB,#B9A5FF);-webkit-background-clip:text;background-clip:text;color:transparent">0{i+1}</div>'
                              f'<div style="font-family:{disp(cfg)};font-weight:700;font-size:34px;color:#fff;margin-top:14px">{escape(t)}</div>{T(escape(s), 23, 500, .85)}', 28, 26)
                        for i, (t, s) in enumerate(it["steps"]))
        return frame(f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:20px">{tiles}</div>')
    if k == "checklist":
        rows = "".join(f'<div style="display:flex;gap:18px;align-items:center;padding:14px 0;border-top:{1 if i else 0}px solid rgba(255,255,255,.3)">'
                       f'<span style="width:46px;height:46px;flex:none;border-radius:50%;background:linear-gradient(135deg,#FFD3A8,#B9A5FF);display:grid;place-items:center;color:#2A1B5E;font-weight:800;font-size:24px">✓</span>'
                       f'{T(escape(x), 29, 600)}</div>' for i, x in enumerate(it["items"]))
        return frame(glass(rows, 30, 28))
    if k == "grid":
        cells = "".join(f'<div style="border-radius:24px;overflow:hidden;{mesh(m)};padding:18px;display:flex;flex-direction:column;align-items:center">'
                        f'<div style="align-self:flex-start;{GLASS};border-radius:999px;padding:6px 14px;font-size:18px;font-weight:600;color:{"#3A2A6E" if m == 4 else "#fff"}">{escape(lbl)}</div>'
                        f'<div style="margin-top:6px">{obj(ob, 250)}</div></div>' for lbl, m, ob in it["cells"])
        return frame(f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:18px">{cells}</div>')
    if k == "product":
        p = next(x for x in cfg.PRODUCTS if x["slug"] == it["product"])
        inc = "".join(f'<div style="display:flex;gap:12px;align-items:center;padding:8px 0">{"<span style=&quot;color:#FFD3A8&quot;>●</span>".replace("&quot;", chr(34))}{T(escape(x), 25, 500)}</div>' for x in p["includes"][:3])
        inner = (f'<div style="display:flex;gap:20px;align-items:flex-end">'
                 f'<div style="flex:1.3">{glass(T(escape(cfg.CATEGORIES[p["cat"]] + " · " + E.FMT.get(p["fmt"], p["fmt"])), 19, 700, .75) + f"<div style=\"font-family:{disp(cfg)};font-weight:700;font-size:48px;line-height:1.05;color:#fff;margin:12px 0\">{escape(p['name'])}</div>" + T(escape(p["desc"]), 23, 500, .88) + f"<div style=\"margin-top:10px\">{inc}</div>", 30, 26)}</div>'
                 f'<div style="flex:1;display:flex;justify-content:center">{obj(KINDS[p["cat"]], 400)}</div></div>'
                 f'<div style="display:flex;align-items:center;gap:20px;margin-top:26px">'
                 f'<div style="font-family:{disp(cfg)};font-weight:700;font-size:92px;line-height:1;color:#fff">{E.money(cfg, p["price"])}</div>'
                 f'<s style="font-size:28px;color:rgba(255,255,255,.7)">{E.money(cfg, p["mrp"])}</s>'
                 f'<span style="margin-left:auto;background:#fff;color:#2A1B5E;border-radius:999px;padding:20px 30px;font-weight:700;font-size:27px;box-shadow:0 20px 40px -18px rgba(0,0,0,.5)">{escape(it.get("cta", "Get it"))} →</span></div>')
        return frame(inner)
    if k == "offer":
        rows = "".join(f'<div style="display:flex;justify-content:space-between;gap:10px;padding:7px 0;border-top:1px solid rgba(255,255,255,.22);font-size:21px;color:#fff">'
                       f'<span>{escape(p["name"])}</span><span style="opacity:.8">{E.money(cfg, p["mrp"])}</span></div>' for p in cfg.PRODUCTS)
        inner = glass(f'<div style="font-family:{disp(cfg)};font-weight:700;font-size:34px;color:#fff;margin-bottom:10px">{escape(cfg.BUNDLE["name"])}</div>{rows}'
                      f'<div style="display:flex;align-items:center;gap:20px;margin-top:20px"><s style="font-size:28px;color:rgba(255,255,255,.7)">{E.money(cfg, cfg.BUNDLE["mrp"])}</s>'
                      f'<div style="font-family:{disp(cfg)};font-weight:700;font-size:90px;line-height:1;color:#fff">{E.money(cfg, cfg.BUNDLE["price"])}</div>'
                      f'<span style="margin-left:auto;background:#fff;color:#2A1B5E;border-radius:999px;padding:18px 28px;font-weight:700;font-size:26px">{escape(it.get("cta", "Get it"))} →</span></div>', 30, 28)
        return frame(inner)
    raise ValueError(k)


# ---------------------------------------------------------------- site
def hero(E, cfg, img):
    return (f'<div class="gg-hero fade d3" style="{mesh(0)}"><div class="gg-obj">{obj("bottle", 380, label=cfg.BRAND["wordmark"][:4].upper())}</div>'
            f'<div class="gg-card gg-a"><b>Reference photo</b><span>phone · window light</span></div>'
            f'<div class="gg-card gg-b"><b>AI scene</b><span>soft studio · lilac glow</span></div>'
            f'<div class="gg-card gg-c"><b>Accuracy check</b><span>colour · size · label ✓</span></div></div>')


def card(E, cfg, p, img):
    S = cfg.SITE
    return (f'<article class="card reveal" data-cat="{p["cat"]}" data-slug="{p["slug"]}" tabindex="0"><div class="thumb"><img src="{img(p)}" alt="{escape(p["name"])}" loading="lazy" width="640" height="360"></div>'
            f'<div class="cb"><div class="ct"><span class="gg-no">{p["id"]:02d}</span>{f"<span class=badge>{escape(p["badge"])}</span>" if p.get("badge") else ""}<span style="margin-left:auto">{escape(cfg.CATEGORIES[p["cat"]])}</span></div>'
            f'<h3>{escape(p["name"])}</h3><p>{escape(p["tagline"])}</p><div class="cf"><span class="price">{E.money(cfg, p["price"])}</span><s>{E.money(cfg, p["mrp"])}</s>'
            f'<button class="btn btn-sm">{escape(S["labels"]["view"])}</button></div></div></article>')


def site_css(E, cfg):
    b = cfg.BRAND
    pri, paper, ink = b["primary"], b["paper"], b["ink"]
    d = disp(cfg)
    return f"""
body{{background:radial-gradient(60% 40% at 90% 0%,#E9E0FF,transparent 70%),radial-gradient(50% 35% at 0% 30%,#FFE6DC,transparent 70%),{paper}}}
h1,h2,h3,.card h3{{font-family:{d};font-weight:700!important;letter-spacing:-.025em}}
.hero h1 .hl{{background:linear-gradient(90deg,#FF8A6B,#FF6FB5,#7B5CFF);-webkit-background-clip:text;background-clip:text;color:transparent;padding:0}}
.btn{{border-radius:999px;background:linear-gradient(135deg,#7B5CFF,#B45CFF);box-shadow:0 14px 30px -14px rgba(123,92,255,.8)}}.btn.ghost{{background:rgba(255,255,255,.6);backdrop-filter:blur(10px);box-shadow:none}}
.card{{border-radius:26px;background:rgba(255,255,255,.7);backdrop-filter:blur(14px);border:1px solid rgba(255,255,255,.9);box-shadow:0 24px 60px -36px rgba(60,30,140,.45)}}
.card .thumb{{border-radius:20px;margin:10px 10px 0}}.ct .gg-no{{font-family:{d};font-weight:700;color:{pri}}}
.steps>div,.faq details{{border-radius:22px;background:rgba(255,255,255,.65);backdrop-filter:blur(12px);border:1px solid rgba(255,255,255,.9)}}
.marquee{{background:rgba(255,255,255,.55);backdrop-filter:blur(10px)}}
.bundle{{border-radius:32px;background:radial-gradient(circle at 15% 20%,#7B5CFF,transparent 55%),radial-gradient(circle at 90% 80%,#FF8A6B,transparent 55%),#2A1B5E}}
.bundle .pb{{border-radius:24px;background:rgba(255,255,255,.14)!important;border:1px solid rgba(255,255,255,.4);backdrop-filter:blur(20px);color:#fff}}.bundle .btn{{background:#fff;color:#2A1B5E}}
.gg-hero{{position:relative;height:500px;border-radius:32px;overflow:hidden;box-shadow:0 40px 90px -40px rgba(60,30,140,.6)}}
.gg-obj{{position:absolute;left:50%;bottom:40px;transform:translateX(-50%)}}
.gg-card{{position:absolute;{GLASS};border-radius:18px;padding:12px 16px;color:#fff;font-size:13px;display:flex;flex-direction:column;gap:2px}}.gg-card b{{font-family:{d};font-size:15px}}
.gg-a{{left:22px;top:26px}}.gg-b{{right:22px;top:120px}}.gg-c{{left:30px;bottom:36px}}
@media(max-width:700px){{.gg-hero{{height:420px}}.gg-obj{{transform:translateX(-50%) scale(.8);transform-origin:bottom center}}}}
"""
