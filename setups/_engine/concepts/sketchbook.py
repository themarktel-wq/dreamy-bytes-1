"""Concept: sketchbook — paper, pencil sketches, handwriting, sticky notes, tape, marker highlights, hand-drawn arrows."""
import math
from html import escape

HAND = "'Caveat', cursive"
ROUGH = "border-radius:255px 18px 225px 18px/18px 225px 18px 255px"


def _c(cfg):
    b = cfg.BRAND
    return b["primary"], b["accent"], b["highlight"], b["ink"], b["paper"], b["soft"]


def paper_bg(kind="grid", color="#1F1B16"):
    if kind == "lines":
        return (f'<div style="position:absolute;inset:0;background-image:repeating-linear-gradient(transparent 0 47px,{color}1F 47px 49px)"></div>'
                f'<div style="position:absolute;top:0;bottom:0;left:96px;width:3px;background:#E8553D55"></div>')
    if kind == "dots":
        return f'<div style="position:absolute;inset:0;background-image:radial-gradient({color}2E 1.6px,transparent 1.6px);background-size:34px 34px"></div>'
    return (f'<div style="position:absolute;inset:0;background-image:linear-gradient({color}14 1.5px,transparent 1.5px),linear-gradient(90deg,{color}14 1.5px,transparent 1.5px);'
            f'background-size:40px 40px"></div>')


def tape(x, y, w=150, rot=-8, color="#F5E6A8"):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{int(w*0.28)}px;background:{color};opacity:.78;transform:rotate({rot}deg);'
            f'box-shadow:0 2px 4px rgba(0,0,0,.08);z-index:5;clip-path:polygon(2% 0,98% 6%,100% 94%,0 100%)"></div>')


def sticky(text, x, y, w, color, rot=-3, fs=34, ink="#1F1B16", extra=""):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;min-height:{int(w*0.8)}px;background:{color};transform:rotate({rot}deg);'
            f'box-shadow:0 18px 24px -14px rgba(0,0,0,.35);padding:{int(w*0.1)}px;box-sizing:border-box;font-family:{HAND};font-size:{fs}px;line-height:1.1;color:{ink};font-weight:700;z-index:6;{extra}">{text}</div>')


def arrow(x, y, w, h, color, rot=0, flip=False, sw=5):
    d = f"M5 {h-10} C {w*0.3} {h*0.1}, {w*0.7} {h*0.05}, {w-14} 18"
    head = f"M{w-40} 12 L{w-12} 18 L{w-30} 42"
    return (f'<svg style="position:absolute;left:{x}px;top:{y}px;transform:rotate({rot}deg){" scaleX(-1)" if flip else ""};z-index:7;overflow:visible" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">'
            f'<path d="{d}" stroke="{color}" stroke-width="{sw}" stroke-linecap="round"/><path d="{head}" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def scribble_circle(x, y, w, h, color, sw=5):
    pts = []
    for i in range(0, 380, 12):
        a = math.radians(i)
        r = 1 + 0.04 * math.sin(i / 23)
        pts.append(f"{w/2 + (w/2-8)*r*math.cos(a):.1f},{h/2 + (h/2-8)*r*math.sin(a):.1f}")
    return (f'<svg style="position:absolute;left:{x}px;top:{y}px;z-index:7;overflow:visible" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">'
            f'<polyline points="{" ".join(pts)}" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def hand(text, fs, color, extra=""):
    return f'<span style="font-family:{HAND};font-size:{fs}px;font-weight:700;color:{color};line-height:1.05;{extra}">{text}</span>'


def wire(w, h, ink, accent, hi, variant=0, label=None):
    """A pencil wireframe of a design (poster/post/slide)."""
    img = (f'<div style="position:relative;height:{int(h*0.42)}px;border:3px solid {ink};{ROUGH};margin-bottom:{int(h*0.05)}px">'
           f'<svg width="100%" height="100%" preserveAspectRatio="none" viewBox="0 0 100 100" style="position:absolute;inset:0"><path d="M4 6 L96 94 M96 6 L4 94" stroke="{ink}" stroke-width="1.2" opacity=".55"/></svg></div>')
    head = f'<div style="height:{int(h*0.075)}px;width:{[78, 64, 70][variant % 3]}%;background:{hi};{ROUGH};border:2.5px solid {ink};margin-bottom:{int(h*0.035)}px"></div>'
    ln = "".join(f'<div style="height:{max(3, int(h*0.018))}px;width:{wd}%;background:{ink};opacity:.55;border-radius:4px;margin-bottom:{int(h*0.03)}px"></div>' for wd in (92, 84, 60))
    btn = f'<div style="margin-top:{int(h*0.03)}px;width:38%;height:{int(h*0.08)}px;border:3px solid {ink};{ROUGH};background:{accent}"></div>'
    order = [img + head + ln + btn, head + ln + img + btn, head + img + ln + btn][variant % 3]
    lab = f'<div style="position:absolute;top:-{int(h*0.1)}px;left:0">{hand(label, int(h*0.07), ink)}</div>' if label else ""
    return (f'<div style="position:relative;width:{w}px;height:{h}px;background:#FFFEFA;border:3px solid {ink};{ROUGH};padding:{int(w*0.08)}px;box-sizing:border-box;'
            f'box-shadow:6px 8px 0 {ink}22">{lab}{order}</div>')


# ---------------------------------------------------------------- covers & banners
def cover(E, cfg, p):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    bg, fg, ac = cfg.CAT_STYLE[p["cat"]]
    fmt = p.get("fmt_label") or E.FMT.get(p["fmt"], p["fmt"])
    sk = wire(330, 430, ink, ac, hi, p["id"])
    name = escape(p["name"])
    return (paper_bg("grid", ink)
            + f'<div style="position:absolute;right:150px;top:150px;transform:rotate({[2, -2, 1.5][p["id"] % 3]}deg)">{sk}</div>'
            + tape(1000, 130, 140, -10) + tape(1090, 560, 130, 12)
            + sticky(f'{escape(cfg.CATEGORIES[p["cat"]])}<br><span style="font-size:26px">No. {p["id"]:02d}</span>', 860, 470, 190, ac, rot=-6, fs=34, ink=ink if ac.upper() not in ("#E8553D", "#3A86FF") else "#fff")
            + arrow(660, 300, 150, 90, pri, rot=8)
            + f'<div style="position:absolute;left:64px;top:56px">{E.brand_html(cfg, 46, 36, ink, bg)}</div>'
            + f'<div style="position:absolute;left:64px;top:170px;width:580px">{hand(escape(fmt), 38, pri)}'
            + f'<div class="d" style="font-size:{72 if len(p["name"]) < 22 else 58}px;color:{ink};margin:10px 0 18px">{name}</div>'
            + f'<div style="height:12px;width:220px;background:{hi};{ROUGH};margin-bottom:18px"></div>'
            + f'<div style="font-size:25px;color:{ink};opacity:.85;line-height:1.35">{escape(p["tagline"])}</div></div>'), bg


def banner(E, cfg, key, w, h, fan_src):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    b = cfg.BRAND
    wide = w > h * 1.4
    u = min(h, w * 0.36) if wide else w * 0.46
    if wide:
        sh = int(h * 0.66)
        sw = int(sh * 0.77)
        art = (f'<div style="position:absolute;right:{int(w*0.22)}px;top:{int(h*0.17)}px;transform:rotate(-2deg)">{wire(sw, sh, ink, acc, hi, 0)}</div>'
               f'<div style="position:absolute;right:{int(w*0.06)}px;top:{int(h*0.12)}px;transform:rotate(3deg)">{wire(int(sw*0.85), int(sh*0.85), ink, pri, hi, 1)}</div>'
               + sticky("AI + design<br>= tez kaam!", int(w - w*0.4), int(h*0.62), int(sh*0.42), hi, rot=-7, fs=int(sh*0.075)))
    else:
        sh = int(h * 0.4)
        sw = int(sh * 0.77)
        art = (f'<div style="position:absolute;left:{int(w*0.1)}px;bottom:{int(h*0.07)}px;transform:rotate(-2deg)">{wire(sw, sh, ink, acc, hi, 0)}</div>'
               f'<div style="position:absolute;right:{int(w*0.1)}px;bottom:{int(h*0.09)}px;transform:rotate(3deg)">{wire(sw, sh, ink, pri, hi, 1)}</div>'
               + sticky("AI + design<br>= tez kaam!", int(w*0.38), int(h*0.5), int(sh*0.42), hi, rot=-7, fs=int(sh*0.075)))
    body = (paper_bg("grid", ink) + art +
            f'<div style="position:relative;padding:{int(h*0.1)}px {int(w*0.06)}px;display:flex;flex-direction:column;box-sizing:border-box;justify-content:{"center" if wide else "flex-start"};height:{"100%" if wide else "auto"};gap:{int(u*0.04)}px;max-width:{int(w*0.5) if wide else w}px">'
            f'{E.brand_html(cfg, int(u*0.1), int(u*0.085), ink)}<div class="d" style="font-size:{int(u*0.14)}px;color:{ink}">{E.hl(b["banner_line"])}</div>'
            f'<div>{hand(escape(b["banner_sub"]), int(u*0.075), pri)}</div></div>')
    return body, paper


# ---------------------------------------------------------------- posts & ads
def creative(E, cfg, it, cov):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    b = cfg.BRAND
    bgk = it.get("paper", "grid")
    bg = it.get("bg", paper)
    tag = (f'<div style="align-self:flex-start;transform:rotate(-3deg);background:{hi};padding:6px 20px;{ROUGH};border:3px solid {ink}">{hand(escape(it["tag"]), 38, ink)}</div>') if it.get("tag") else ""
    head = f'<div class="d" style="font-size:{it.get("size", 88)}px;color:{ink};position:relative;z-index:2">{E.hl(it["head"])}</div>'
    subl = f'<div>{hand(E.hl(it["sub"]), 44, pri)}</div>' if it.get("sub") else ""
    foot = (f'<div style="display:flex;justify-content:space-between;align-items:center;font-size:25px;font-weight:600;color:{ink};position:relative;z-index:2">'
            f'{E.brand_html(cfg, 48, 38, ink)}{hand(escape(it.get("foot", b["handle"])), 36, ink)}</div>')
    k = it["kind"]
    deco = ""
    if k == "note":
        inner = (f'<div style="position:relative;height:640px">'
                 + sticky(it["note"], 120, 30, 700, it.get("note_color", hi), rot=-3, fs=it.get("note_size", 70))
                 + tape(390, 8, 220, -4) + (arrow(700, 470, 200, 150, pri, rot=150) if it.get("arrow") else "") + '</div>')
    elif k == "sketch":
        notes = "".join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:260px">{hand(escape(t), 50, pri)}</div>' + arrow(ax, ay, 150, 70, pri, rot=r, sw=4)
                        for (t, x, y, ax, ay, r) in it["notes"])
        inner = (f'<div style="position:relative;height:800px"><div style="position:absolute;left:270px;top:10px;transform:rotate(-1.5deg)">{wire(450, 640, ink, acc, hi, it.get("variant", 0))}</div>{notes}</div>')
    elif k == "lined":
        rows = ""
        for t, d, done in it["items"]:
            box = (f'<span style="width:62px;height:62px;border:4px solid {ink};{ROUGH};display:grid;place-items:center;flex:none">'
                   + (hand("✓", 66, pri) if done else "") + '</span>')
            rows += (f'<div style="display:flex;gap:26px;align-items:center;height:128px">{box}<div><div style="font-size:50px;font-weight:700;color:{ink}">{escape(t)}</div>'
                     f'<div>{hand(escape(d), 42, "#6B6358")}</div></div></div>')
        inner = f'<div style="padding-left:60px">{rows}</div>'
        bgk = "lines"
    elif k == "beforeafter":
        def frame(lbl, good, x, rot):
            if good:
                art = wire(380, 480, ink, acc, hi, 0)
            else:
                art = (f'<div style="width:380px;height:480px;background:#FFFEFA;border:3px solid {ink};{ROUGH};position:relative;overflow:hidden;box-shadow:6px 8px 0 {ink}22">'
                       + "".join(f'<div style="position:absolute;left:{l}px;top:{t}px;width:{ww}px;height:{hh}px;border:3px solid {ink};{ROUGH};background:{c};transform:rotate({rr}deg)"></div>'
                                 for (l, t, ww, hh, c, rr) in [(30, 40, 220, 60, "#FF8FAB", 6), (150, 120, 190, 140, "#7BD3EA", -9), (20, 230, 260, 40, "#B8F2A0", 4),
                                                              (90, 300, 240, 80, "#FFE066", -5), (40, 400, 120, 50, "#C3A6FF", 10), (230, 380, 120, 70, "#FFB86B", -12)]) + '</div>')
            return (f'<div style="position:absolute;left:{x}px;top:60px;transform:rotate({rot}deg)">{art}</div>'
                    f'<div style="position:absolute;left:{x + 110}px;top:0">{hand(lbl, 60, pri if good else "#9A8F80")}</div>')
        inner = (f'<div style="position:relative;height:640px">{frame(it.get("left", "before"), False, 0, -2)}{frame(it.get("right", "after"), True, 520, 2)}'
                 + arrow(370, 250, 170, 90, pri, rot=10) + scribble_circle(500, 20, 440, 640, pri, 4) + '</div>')
    elif k == "palette":
        sw = ""
        for i, (hx, name) in enumerate(it["swatches"]):
            sw += (f'<div style="position:relative;transform:rotate({[-3, 2, -1, 3, -2][i % 5]}deg)"><div style="height:420px;background:{hx};border:3px solid {ink};{ROUGH}"></div>'
                   f'{tape(40, -18, 110, [-6, 5, -3, 7, -4][i % 5])}<div style="margin-top:14px">{hand(escape(name), 52, ink)}</div>'
                   f'<div style="font-family:ui-monospace,Menlo,monospace;font-size:24px;color:{ink};opacity:.7">{escape(hx)}</div></div>')
        inner = f'<div style="display:grid;grid-template-columns:repeat({len(it["swatches"])},1fr);gap:26px;padding-top:20px">{sw}</div>'
    elif k == "fonts":
        rows = "".join(f'<div style="padding:34px 0;border-bottom:3px dashed {ink}44"><div style="font-family:\'{h}\';font-size:92px;font-weight:700;color:{ink};line-height:1.05">{escape(h)}</div>'
                       f'<div style="font-family:\'{bd}\';font-size:38px;color:{ink};margin-top:10px">+ {escape(bd)} — {escape(note)}</div></div>' for h, bd, note in it["pairs"])
        inner = f'<div>{rows}</div>'
    elif k == "product":
        p = next(x for x in cfg.PRODUCTS if x["slug"] == it["product"])
        bl = "".join(f'<div style="display:flex;gap:16px;align-items:center">{hand("✓", 46, pri)}<span style="font-size:32px;color:{ink};font-weight:600">{escape(x)}</span></div>' for x in p["outcomes"][:3])
        body = (paper_bg(bgk, ink) +
                f'<div style="position:relative;padding:70px;display:flex;flex-direction:column;height:100%;box-sizing:border-box;gap:26px">'
                f'<div style="display:flex;justify-content:space-between;align-items:center">{E.brand_html(cfg, 50, 40, ink)}{tag}</div>{head}'
                f'<div style="position:relative;height:470px"><img src="{cov(p["slug"])}" style="position:absolute;left:60px;top:20px;width:800px;border:3px solid {ink};{ROUGH};transform:rotate(-1.5deg);box-shadow:8px 10px 0 {ink}22">'
                + tape(400, 0, 200, -3) + '</div>'
                f'<div style="display:grid;gap:6px">{bl}</div>'
                f'<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end"><div>{hand("<s>" + E.money(cfg, p["mrp"]) + "</s>", 44, "#9A8F80")}'
                f'<div class="d" style="font-size:90px;color:{ink}">{E.money(cfg, p["price"])}</div></div>'
                f'<div style="transform:rotate(-4deg);background:{pri};color:#fff;padding:20px 34px;{ROUGH};border:3px solid {ink};box-shadow:6px 6px 0 {ink}">{hand(escape(it.get("cta", "Order")) + " →", 46, "#fff")}</div></div></div>')
        return body, bg
    elif k == "offer":
        rows = "".join(f'<div style="display:flex;justify-content:space-between;gap:12px;height:47px;align-items:flex-end">{hand("✓ " + escape(p["name"]), 33, ink)}{hand(E.money(cfg, p["mrp"]), 30, "#9A8F80")}</div>' for p in cfg.PRODUCTS)
        inner = (f'<div style="position:relative;background:#FFFEFA;border:3px solid {ink};{ROUGH};padding:26px 40px 30px;transform:rotate(-1deg);box-shadow:8px 10px 0 {ink}22;'
                 f'background-image:repeating-linear-gradient(transparent 0 45px,{pri}33 45px 47px)">{tape(300, -20, 200, -4)}{rows}'
                 f'<div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:14px"><div>{hand("<s>" + E.money(cfg, cfg.BUNDLE["mrp"]) + "</s>", 42, "#9A8F80")}'
                 f'<div class="d" style="font-size:96px;color:{pri}">{E.money(cfg, cfg.BUNDLE["price"])}</div></div>'
                 +
                 f'<div style="transform:rotate(-4deg);background:{hi};padding:14px 26px;{ROUGH};border:3px solid {ink}">{hand(escape(it.get("cta", "WhatsApp")) + " →", 42, ink)}</div></div></div>')
    else:
        raise ValueError(k)
    if it.get("doodle"):
        deco = sticky(it["doodle"], 760, 1040, 240, acc, rot=6, fs=36, ink="#fff")
    body = (paper_bg(bgk, ink) + deco +
            f'<div style="position:relative;padding:70px;display:flex;flex-direction:column;height:100%;box-sizing:border-box;gap:26px">'
            f'{tag}{head}{subl}<div style="flex:1;display:flex;flex-direction:column;justify-content:center;position:relative">{inner}</div>{foot}</div>')
    return body, bg


# ---------------------------------------------------------------- site
def hero(E, cfg, img):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    p0 = cfg.PRODUCTS[0]
    return (f'<div class="sk-hero fade d3"><div class="sk-a">{wire(250, 330, ink, acc, hi, 0, "poster")}</div><div class="sk-b">{wire(220, 290, ink, pri, hi, 1, "post")}</div>'
            f'<div class="sk-note">AI + design<br>= tez kaam!</div><div class="sk-tape"></div>'
            f'<div class="sk-hand">{hand("idea → sketch → design", 34, pri)}</div></div>')


def card(E, cfg, p, img):
    S = cfg.SITE
    return (f'<article class="card reveal" data-cat="{p["cat"]}" data-slug="{p["slug"]}" tabindex="0"><span class="tp"></span><div class="thumb"><img src="{img(p)}" alt="{escape(p["name"])}" loading="lazy" width="640" height="360"></div>'
            f'<div class="cb"><div class="ct"><span class="hw">No. {p["id"]:02d}</span>{f"<span class=badge>{escape(p["badge"])}</span>" if p.get("badge") else ""}<span style="margin-left:auto">{escape(cfg.CATEGORIES[p["cat"]])}</span></div>'
            f'<h3>{escape(p["name"])}</h3><p>{escape(p["tagline"])}</p><div class="cf"><span class="price">{E.money(cfg, p["price"])}</span><s>{E.money(cfg, p["mrp"])}</s>'
            f'<button class="btn btn-sm">{escape(S["labels"]["view"])}</button></div></div></article>')


def site_css(E, cfg):
    b = cfg.BRAND
    ink, hi, pri = b["ink"], b["highlight"], b["primary"]
    rough = ROUGH
    return f"""
body{{background-color:{b["paper"]};background-image:linear-gradient({ink}0F 1px,transparent 1px),linear-gradient(90deg,{ink}0F 1px,transparent 1px);background-size:32px 32px}}
.sk-hero{{position:relative;height:470px}}.sk-a{{position:absolute;left:4%;top:40px;transform:rotate(-3deg)}}.sk-b{{position:absolute;right:4%;top:110px;transform:rotate(4deg)}}
.sk-note{{position:absolute;left:32%;bottom:0;width:190px;padding:18px;background:{hi};font-family:'Caveat',cursive;font-weight:700;font-size:30px;line-height:1.1;transform:rotate(-6deg);box-shadow:0 18px 24px -14px rgba(0,0,0,.35);animation:fu .8s .6s both}}
.sk-tape{{position:absolute;left:38%;bottom:150px;width:110px;height:30px;background:#F5E6A8;opacity:.8;transform:rotate(-8deg)}}
.sk-hand{{position:absolute;right:2%;top:0;transform:rotate(-3deg)}}
.card{{{rough};border:2.5px solid {ink};box-shadow:5px 6px 0 {ink}22;position:relative;overflow:visible}}.card .thumb{{margin:10px 10px 0;{rough};border:2px solid {ink}}}
.card .tp{{position:absolute;top:-12px;left:42%;width:84px;height:24px;background:#F5E6A8;opacity:.85;transform:rotate(-5deg);z-index:2}}
.ct .hw{{font-family:'Caveat',cursive;font-size:20px;color:{pri};font-weight:700}}
.steps>div,.faq details{{{rough};border:2.5px solid {ink}}}.chip{{{rough};border:2px solid {ink}}}
.hl{{background:linear-gradient(transparent 55%,{hi} 55%,{hi} 92%,transparent 92%)}}
.head h2::after{{content:"";display:block;width:140px;height:10px;margin-top:10px;background:{hi};{rough}}}
@media(max-width:900px){{.sk-hero{{height:420px}}.sk-a{{left:0}}.sk-b{{right:0}}}}
@media(max-width:420px){{.sk-a{{transform:scale(.8) rotate(-3deg);transform-origin:top left}}.sk-b{{transform:scale(.8) rotate(4deg);transform-origin:top right}}}}
"""
