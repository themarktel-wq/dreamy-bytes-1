"""Concept: retro-print — risograph two-colour overprint, halftone dots, paper grain, rubber stamps, die-cut stickers
and generic merch outlines (tee, mug, tote, hoodie, poster, sticker sheet). All shapes drawn from scratch."""
import math
from html import escape

MONO = "'Space Mono',monospace"
FUN = "'Shrikhand',cursive"


def _c(cfg):
    b = cfg.BRAND
    return b["primary"], b["accent"], b["highlight"], b["ink"], b["paper"], b["soft"]


def st(cfg):
    return f"<style>:root{{--disp:'{cfg.BRAND['display_font']}'}}.rp2 .hl{{color:inherit!important;background:none!important}}</style>"


def grain(op=0.22, seed=3):
    """Paper grain as a small repeating noise tile (keeps PNGs compressible)."""
    return (f'<svg style="position:absolute;inset:0;width:100%;height:100%;pointer-events:none;mix-blend-mode:multiply;opacity:{op};z-index:5" xmlns="http://www.w3.org/2000/svg">'
            f'<defs><filter id="g{seed}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="1" seed="{seed}" stitchTiles="stitch"/>'
            f'<feComponentTransfer><feFuncA type="discrete" tableValues="0 0 0 0 0 0 0 0 1"/></feComponentTransfer><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .55 0"/></filter>'
            f'<pattern id="p{seed}" width="96" height="96" patternUnits="userSpaceOnUse"><rect width="96" height="96" filter="url(#g{seed})"/></pattern></defs>'
            f'<rect width="100%" height="100%" fill="url(#p{seed})"/></svg>')


def halftone(color, gap=18, dot=5, css="", fade="radial-gradient(circle,#000 30%,transparent 72%)"):
    return (f'<div style="position:absolute;{css};background-image:radial-gradient({color} {dot}px,transparent {dot + 0.6}px);background-size:{gap}px {gap}px;'
            f'-webkit-mask-image:{fade};mask-image:{fade};mix-blend-mode:multiply"></div>')


def blob(color, size, css, op=0.95):
    return f'<div style="position:absolute;{css};width:{size}px;height:{size}px;border-radius:50%;background:{color};mix-blend-mode:multiply;opacity:{op}"></div>'


def riso(text, fs, c1, c2, dx=None, font=None, lh=1.0, ls="-.02em", hl=None):
    """Misregistered two-colour headline (second plate offset)."""
    dx = dx if dx is not None else max(3, int(fs * 0.06))
    f = font or "var(--disp)"
    inner = hl(text) if hl else escape(text)
    base = f'font-family:{f};font-weight:800;font-size:{fs}px;line-height:{lh};letter-spacing:{ls}'
    return (f'<div style="position:relative;{base}"><div class="rp2" style="color:{c2};mix-blend-mode:multiply;position:absolute;left:{dx}px;top:{dx}px;right:-{dx}px" aria-hidden="true">{inner}</div>'
            f'<div style="color:{c1};position:relative;mix-blend-mode:multiply">{inner}</div></div>')


def burst(size, color, text, fg="#fff", n=14, fs=None, rot=-10):
    pts = []
    for i in range(n * 2):
        r = size / 2 if i % 2 == 0 else size * 0.40
        a = math.pi * i / n
        pts.append(f"{size/2 + r*math.cos(a):.1f},{size/2 + r*math.sin(a):.1f}")
    fs = fs or int(size * 0.17)
    return (f'<div style="position:relative;width:{size}px;height:{size}px;transform:rotate({rot}deg);flex:none"><svg width="{size}" height="{size}" style="position:absolute;inset:0">'
            f'<polygon points="{" ".join(pts)}" fill="{color}"/></svg><div style="position:absolute;inset:0;display:grid;place-items:center;text-align:center;'
            f'font-family:{FUN};font-size:{fs}px;line-height:1;color:{fg};padding:{int(size*0.18)}px">{text}</div></div>')


def stamp(top, mid, color, size, rot=-12, bottom=""):
    r = size / 2 - size * 0.12
    uid = abs(hash((top, mid, size))) % 99999
    return (f'<div style="width:{size}px;height:{size}px;transform:rotate({rot}deg);flex:none;mix-blend-mode:multiply;opacity:.9"><svg width="{size}" height="{size}">'
            f'<defs><path id="s{uid}" d="M {size/2 - r} {size/2} A {r} {r} 0 1 1 {size/2 + r} {size/2}"/><path id="b{uid}" d="M {size/2 - r} {size/2} A {r} {r} 0 0 0 {size/2 + r} {size/2}"/></defs>'
            f'<circle cx="{size/2}" cy="{size/2}" r="{size/2 - 4}" fill="none" stroke="{color}" stroke-width="{size*0.03:.1f}"/>'
            f'<circle cx="{size/2}" cy="{size/2}" r="{size/2 - size*0.2}" fill="none" stroke="{color}" stroke-width="{size*0.012:.1f}"/>'
            f'<text font-family="Space Mono" font-weight="700" font-size="{size*0.085:.0f}" fill="{color}" letter-spacing="3"><textPath href="#s{uid}" startOffset="50%" text-anchor="middle">{escape(top)}</textPath></text>'
            + (f'<text font-family="Space Mono" font-weight="700" font-size="{size*0.075:.0f}" fill="{color}" letter-spacing="3"><textPath href="#b{uid}" startOffset="50%" text-anchor="middle" dominant-baseline="hanging">{escape(bottom)}</textPath></text>' if bottom else "")
            + f'<text x="{size/2}" y="{size/2 + size*0.07:.0f}" text-anchor="middle" font-family="Shrikhand" font-size="{size*0.2:.0f}" fill="{color}">{escape(mid)}</text></svg></div>')


# ---------------------------------------------------------------- merch outlines
def _shape(kind):
    """Generic merch silhouettes in a 200×220 box."""
    return {
        "tee": ("M60 18 L82 10 Q100 26 118 10 L140 18 L188 48 L170 86 L148 76 L148 210 L52 210 L52 76 L30 86 L12 48 Z", (64, 62, 72, 90)),
        "hoodie": ("M66 22 Q100 2 134 22 L182 56 L174 140 L156 138 L152 212 L48 212 L44 138 L26 140 L18 56 Z M78 26 Q100 64 122 26", (64, 78, 72, 74)),
        "tote": ("M30 70 L170 70 L162 214 L38 214 Z M66 70 Q66 14 100 14 Q134 14 134 70 M76 70 Q76 26 100 26 Q124 26 124 70", (52, 92, 96, 100)),
        "mug": ("M24 36 L150 36 L144 206 Q87 216 30 206 Z M150 70 Q196 70 192 120 Q188 166 146 160", (38, 70, 98, 100)),
        "poster": ("M30 10 L170 10 L170 214 L30 214 Z", (42, 24, 116, 176)),
        "cap": ("M30 130 Q30 40 110 40 Q180 40 182 128 Z M30 130 L196 130 Q200 150 150 150 L30 150 Z", (64, 66, 78, 52)),
    }[kind]


def merch(kind, w, fill, line, art_html="", shadow=True):
    path, (x, y, aw, ah) = _shape(kind)
    s = w / 200
    h = int(220 * s)
    return (f'<div style="position:relative;width:{w}px;height:{h}px;flex:none">'
            f'<svg width="{w}" height="{h}" viewBox="0 0 200 220" style="position:absolute;inset:0;overflow:visible">'
            + (f'<path d="{path}" fill="{line}" opacity=".18" transform="translate(6 8)"/>' if shadow else "") +
            f'<path d="{path}" fill="{fill}" stroke="{line}" stroke-width="3" stroke-linejoin="round" fill-rule="evenodd"/></svg>'
            f'<div style="position:absolute;left:{x*s:.0f}px;top:{y*s:.0f}px;width:{aw*s:.0f}px;height:{ah*s:.0f}px;display:grid;place-items:center;overflow:hidden">{art_html}</div></div>')


def art(cfg, text, w, h, style=0):
    """A generic print design to put on merch (two-colour, halftone)."""
    pri, acc, hi, ink, paper, soft = _c(cfg)
    fs = int(min(w / max(4, len(max(text.split(), key=len)) * 0.8), h * 0.3))
    sun = f'<div style="position:absolute;left:50%;top:{int(h*0.06)}px;transform:translateX(-50%);width:{int(w*0.7)}px;height:{int(w*0.7)}px;border-radius:50%;background:{[hi, pri, acc][style % 3]};mix-blend-mode:multiply"></div>'
    dots = f'<div style="position:absolute;inset:0;background-image:radial-gradient({[acc, acc, pri][style % 3]} {max(1, w/60):.1f}px,transparent {max(1.4, w/60 + .6):.1f}px);background-size:{max(5, int(w/14))}px {max(5, int(w/14))}px;mix-blend-mode:multiply;-webkit-mask-image:linear-gradient(transparent 35%,#000);mask-image:linear-gradient(transparent 35%,#000)"></div>'
    return (f'<div style="position:relative;width:{w}px;height:{h}px">{sun}{dots}'
            f'<div style="position:absolute;left:0;right:0;bottom:{int(h*0.08)}px;text-align:center;font-family:{FUN};font-size:{fs}px;line-height:.95;color:{ink}">{escape(text)}</div></div>')


def merch_art(cfg, kind, w, fill, line, text, style=0):
    _, (x, y, aw, ah) = _shape(kind)
    s = w / 200
    return merch(kind, w, fill, line, art(cfg, text, int(aw * s), int(ah * s), style))


# ---------------------------------------------------------------- covers & banners
def cover(E, cfg, p):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    bg, fg, ac = cfg.CAT_STYLE[p["cat"]]
    fmt = p.get("fmt_label") or E.FMT.get(p["fmt"], p["fmt"])
    kind, txt = p.get("merch", ("tee", "AI MADE"))
    m = merch_art(cfg, kind, 390, "#FFFFFF" if kind != "hoodie" else soft, ink, txt, p["id"])
    fs = 72 if len(p["name"]) < 20 else (60 if len(p["name"]) < 28 else 52)
    return (st(cfg) + blob(ac, 520, "right:-60px;top:-120px", .85) + blob(pri if ac != pri else acc, 300, "right:330px;bottom:-150px", .7)
            + halftone(ink, 16, 3.4, "right:0;top:0;width:720px;height:720px", "radial-gradient(circle at 70% 40%,#000 10%,transparent 60%)")
            + f'<div style="position:absolute;right:120px;top:120px;transform:rotate(4deg)">{m}</div>'
            f'<div style="position:absolute;right:70px;bottom:70px">{burst(150, ink, f"No.<br>{p["id"]:02d}", hi, 12, 34)}</div>'
            f'<div style="position:absolute;left:64px;top:52px">{E.brand_html(cfg, 44, 34, fg, bg)}</div>'
            f'<div style="position:absolute;left:64px;top:190px;width:640px">'
            f'<div style="display:inline-block;font-family:{MONO};font-weight:700;font-size:19px;letter-spacing:.16em;color:{bg};background:{ink};padding:6px 14px;transform:rotate(-1.5deg)">{escape(cfg.CATEGORIES[p["cat"]].upper())}</div>'
            f'<div style="margin:24px 0 18px">{riso(p["name"], fs, ink, pri if ac != pri else acc)}</div>'
            f'<div style="font-size:24px;color:{fg};line-height:1.35;max-width:560px">{escape(p["tagline"])}</div>'
            f'<div style="margin-top:22px;font-family:{MONO};font-size:17px;font-weight:700;color:{fg};letter-spacing:.06em">▚ {escape(fmt).upper()}</div></div>'
            + grain(0.28, p["id"])), bg


def banner(E, cfg, key, w, h, fan_src):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    b = cfg.BRAND
    wide = w > h * 1.4
    u = min(h, w * 0.36) if wide else w * 0.46
    mw = int(min(h * 0.62, w * 0.46 / 2.8)) if wide else int(w * 0.3)
    row = (f'<div style="display:flex;gap:{int(mw*0.12)}px;align-items:flex-end">{merch_art(cfg, "tee", mw, "#fff", ink, "MADE IN PK", 0)}'
           f'{merch_art(cfg, "mug", int(mw*0.7), "#fff", ink, "CHAI", 1)}{merch_art(cfg, "tote", int(mw*0.8), soft, ink, "BAZAAR", 2)}</div>')
    if wide:
        art_ = f'<div style="position:absolute;right:{int(w*0.05)}px;top:50%;transform:translateY(-46%)">{row}</div>'
    else:
        art_ = f'<div style="position:absolute;left:50%;transform:translateX(-50%);bottom:{int(h*0.08)}px">{row}</div>'
    body = (st(cfg) + blob(pri, int(u * 1.3), f"left:-{int(u*0.3)}px;top:-{int(u*0.4)}px", .8) + blob(acc, int(u * 1.1), f"right:{int(w*0.18)}px;bottom:-{int(u*0.5)}px", .75)
            + halftone(ink, max(14, int(u * 0.04)), max(2.5, u * 0.009), "inset:0", "linear-gradient(90deg,transparent 40%,#000)") + art_ +
            f'<div style="position:relative;padding:{int(h*0.1)}px {int(w*0.06)}px;display:flex;flex-direction:column;box-sizing:border-box;justify-content:{"center" if wide else "flex-start"};height:{"100%" if wide else "auto"};gap:{int(u*0.05)}px;max-width:{int(w*0.48) if wide else w}px">'
            f'{E.brand_html(cfg, int(u*0.1), int(u*0.085), ink)}{riso(b["banner_line"].replace("[[", "").replace("]]", ""), int(u*0.13), ink, pri)}'
            f'<div style="font-family:{MONO};font-weight:700;font-size:{int(u*0.042)}px;color:{ink}">{escape(b["banner_sub"])}</div></div>' + grain(0.3, 7))
    return body, paper


# ---------------------------------------------------------------- posts & ads
def creative(E, cfg, it, cov):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    b = cfg.BRAND
    C = [pri, acc, hi]
    bg = it.get("bg", paper)
    p2 = it.get("plate", pri)
    head = riso(it["head"], it.get("size", 96), ink, p2, hl=lambda t: E.hl(t))
    tag = (f'<div style="align-self:flex-start;font-family:{MONO};font-weight:700;font-size:24px;letter-spacing:.16em;color:{paper};background:{ink};padding:8px 18px;transform:rotate(-2deg)">{escape(it["tag"])}</div>'
           if it.get("tag") else "")
    subl = f'<div style="font-size:31px;color:{ink};line-height:1.4;opacity:.85">{E.hl(it["sub"])}</div>' if it.get("sub") else ""
    foot = (f'<div style="display:flex;justify-content:space-between;align-items:center;font-family:{MONO};font-size:22px;font-weight:700;color:{ink}">'
            f'{E.brand_html(cfg, 46, 36, ink)}<span>{escape(it.get("foot", b["handle"]))}</span></div>')
    deco = (st(cfg) + blob(it.get("blob", acc), 560, "right:-200px;top:-180px", .55) + f'<div style="opacity:.35">{halftone(ink, 18, 3.6, "left:-120px;bottom:-120px;width:560px;height:560px")}</div>')
    k = it["kind"]

    def frame(inner, gap=30, top=""):
        return (deco + f'<div style="position:relative;padding:70px;display:flex;flex-direction:column;height:100%;box-sizing:border-box;gap:{gap}px;z-index:2">'
                f'{tag}{head}{subl}<div style="flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0">{inner}</div>{foot}</div>' + grain(0.3, hash(it["slug"]) % 97)), bg

    if k == "poster":
        m = merch_art(cfg, it.get("merch", "tee"), 560, "#fff", ink, it.get("art", "AI MADE"), 0)
        inner = (f'<div style="position:relative;height:640px;display:flex;justify-content:center;align-items:center">'
                 f'<div style="transform:rotate(-3deg)">{m}</div>'
                 f'<div style="position:absolute;right:0;top:10px">{burst(230, pri, it.get("burst", "NEW!"), "#fff", 14, 46, 12)}</div>'
                 + (f'<div style="position:absolute;left:0;bottom:20px">{stamp(it["stamp"][0], it["stamp"][1], ink, 220, -14, it["stamp"][2])}</div>' if it.get("stamp") else "") + '</div>')
        return frame(inner)
    if k == "merchrow":
        items = it["items"]
        cells = "".join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:14px">{merch_art(cfg, kd, wdt, "#fff" if kd != "hoodie" else soft, ink, it.get("art", "CHAI"), i)}'
                        f'<div style="font-family:{MONO};font-weight:700;font-size:26px;color:{ink}">{escape(lbl)}</div></div>'
                        for i, (kd, lbl, wdt) in enumerate(items))
        inner = f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:34px 20px;justify-items:center;align-items:end">{cells}</div>'
        return frame(inner)
    if k == "steps":
        rows = "".join(f'<div style="display:flex;gap:28px;align-items:center;padding:18px 0;border-bottom:3px dashed {ink}55">'
                       f'<div style="width:96px;height:96px;flex:none;border-radius:50%;background:{C[i % 3]};mix-blend-mode:multiply;display:grid;place-items:center;font-family:{FUN};font-size:52px;color:{ink}">{i+1}</div>'
                       f'<div><div style="font-size:42px;font-weight:800;color:{ink};font-family:var(--disp)">{escape(t)}</div><div style="font-size:28px;color:{ink};opacity:.78;margin-top:2px">{escape(d)}</div></div></div>'
                       for i, (t, d) in enumerate(it["steps"]))
        return frame(f'<div>{rows}</div>', 24)
    if k == "ticket":
        rows = "".join(f'<div style="display:flex;justify-content:space-between;font-family:{MONO};font-size:30px;color:{ink};padding:12px 0;border-bottom:2px dotted {ink}66">'
                       f'<span>{escape(l)}</span><b>{escape(v)}</b></div>' for l, v in it["lines"])
        tot = it["total"]
        inner = (f'<div style="position:relative;background:#fff;padding:44px 50px;box-shadow:12px 14px 0 {ink};transform:rotate(-1.5deg);'
                 f'-webkit-mask:radial-gradient(circle 16px at 0 50%,transparent 15px,#000 16px) left/51% 100% no-repeat,radial-gradient(circle 16px at 100% 50%,transparent 15px,#000 16px) right/51% 100% no-repeat">'
                 f'<div style="font-family:{MONO};font-weight:700;font-size:24px;letter-spacing:.2em;color:{pri}">{escape(it.get("ticket_title", "EXAMPLE ORDER"))}</div>{rows}'
                 f'<div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:18px;font-family:{MONO};color:{ink}"><span style="font-size:32px;font-weight:700">{escape(tot[0])}</span>'
                 f'<span style="font-family:{FUN};font-size:76px;color:{pri}">{escape(tot[1])}</span></div>'
                 f'<div style="font-family:{MONO};font-size:20px;color:{ink};opacity:.7;margin-top:10px">{escape(it.get("note", ""))}</div></div>')
        return frame(inner)
    if k == "dosdonts":
        col = lambda title, items, ok: (f'<div style="background:#fff;padding:36px 34px;box-shadow:10px 12px 0 {ink}">'
                                        f'<div style="display:flex;align-items:center;gap:14px;margin-bottom:12px"><span style="font-family:{FUN};font-size:72px;color:{acc if ok else pri}">{"✓" if ok else "✗"}</span>'
                                        f'<span style="font-family:{MONO};font-weight:700;font-size:38px;letter-spacing:.1em;color:{ink}">{escape(title)}</span></div>'
                                        + "".join(f'<div style="font-size:37px;font-weight:600;color:{ink};padding:22px 0;border-top:2px dashed {ink}44;line-height:1.25">{escape(x)}</div>' for x in items) + '</div>')
        inner = f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:26px">{col(it["do_t"], it["do"], True)}{col(it["dont_t"], it["dont"], False)}</div>'
        return frame(inner)
    if k == "stickers":
        sts = ""
        for i, t in enumerate(it["stickers"]):
            c = C[i % 3]
            rot = [-8, 6, -3, 9, -6, 4, -10, 7][i % 8]
            shape = i % 3
            if shape == 0:
                el = burst(250, c, escape(t), ink, 12, 34, rot)
            else:
                rad = "50%" if shape == 1 else "26px"
                el = (f'<div style="width:250px;height:{250 if shape == 1 else 170}px;border-radius:{rad};background:{c};border:8px solid #fff;box-shadow:0 0 0 3px {ink},8px 10px 0 {ink}33;'
                      f'display:grid;place-items:center;text-align:center;font-family:{FUN};font-size:36px;line-height:1;color:{ink};transform:rotate({rot}deg);padding:20px;box-sizing:border-box">{escape(t)}</div>')
            sts += f'<div style="display:grid;place-items:center">{el}</div>'
        inner = f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:20px;align-items:center">{sts}</div>'
        return frame(inner)
    if k == "fact":
        inner = (f'<div style="display:flex;gap:40px;align-items:center">{stamp(it["stamp"][0], it["stamp"][1], pri, 380, -10, it["stamp"][2])}'
                 f'<div style="font-size:48px;font-weight:700;color:{ink};line-height:1.3">{E.hl(it["text"])}</div></div>'
                 f'<div style="margin-top:50px;font-family:{MONO};font-size:24px;color:{ink};background:{paper};border-top:3px solid {ink};padding-top:16px">Source: {escape(it["source"])}</div>')
        return frame(inner)
    if k == "product":
        p = next(x for x in cfg.PRODUCTS if x["slug"] == it["product"])
        kind, txt = p.get("merch", ("tee", "AI MADE"))
        m = merch_art(cfg, kind, 430, "#fff" if kind != "hoodie" else soft, ink, txt, p["id"])
        bl = "".join(f'<div style="display:flex;gap:16px;align-items:center;font-size:33px;font-weight:700;color:{ink}"><span style="font-family:{FUN};color:{C[i]};font-size:40px;mix-blend-mode:multiply">✦</span>{escape(x)}</div>' for i, x in enumerate(p["outcomes"][:3]))
        body = (deco + f'<div style="position:relative;padding:70px;display:flex;flex-direction:column;height:100%;box-sizing:border-box;justify-content:space-between;z-index:2">'
                f'<div style="display:grid;gap:22px"><div style="display:flex;justify-content:space-between;align-items:center">{E.brand_html(cfg, 48, 38, ink)}'
                f'<div style="font-family:{MONO};font-weight:700;font-size:22px;letter-spacing:.16em;color:{paper};background:{ink};padding:8px 16px;transform:rotate(2deg)">{escape(it.get("tag", cfg.CATEGORIES[p["cat"]].upper()))}</div></div>{head}</div>'
                f'<div style="display:flex;gap:30px;align-items:center"><div style="transform:rotate(-4deg)">{m}</div><div style="display:grid;gap:22px">'
                f'<div style="font-family:var(--disp);font-weight:800;font-size:40px;color:{ink};line-height:1.1">{escape(p["name"])}</div>{bl}</div></div>'
                f'<div style="display:flex;justify-content:space-between;align-items:center"><div><s style="font-family:{MONO};font-weight:700;color:{ink};background:{paper};padding:0 6px;font-size:32px">{E.money(cfg, p["mrp"])}</s>'
                f'<div style="font-family:{FUN};font-size:96px;line-height:1;color:{pri};mix-blend-mode:multiply">{E.money(cfg, p["price"])}</div></div>'
                f'<span style="font-family:{MONO};font-size:30px;font-weight:700;padding:24px 34px;background:{ink};color:{paper};box-shadow:8px 8px 0 {pri}">{escape(it.get("cta", "Order"))} →</span></div></div>'
                + grain(0.3, p["id"] + 40))
        return body, bg
    if k == "offer":
        names = "".join(f'<div style="display:flex;justify-content:space-between;font-family:{MONO};font-size:22px;color:{ink};padding:7px 0;border-bottom:2px dotted {ink}55">'
                        f'<span>{i+1:02d} {escape(p["name"])}</span><span style="opacity:.65">{E.money(cfg, p["mrp"])}</span></div>' for i, p in enumerate(cfg.PRODUCTS))
        inner = (f'<div style="position:relative;background:#fff;padding:34px 40px;box-shadow:12px 14px 0 {ink};transform:rotate(-1deg)">{names}'
                 f'<div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:18px"><div><s style="font-family:{MONO};opacity:.6;font-size:30px;color:{ink}">{E.money(cfg, cfg.BUNDLE["mrp"])}</s>'
                 f'<div style="font-family:{FUN};font-size:100px;line-height:1;color:{pri}">{E.money(cfg, cfg.BUNDLE["price"])}</div></div>'
                 f'<span style="font-family:{MONO};font-size:28px;font-weight:700;padding:20px 30px;background:{ink};color:{paper}">{escape(it.get("cta", "Order"))} →</span></div>'
                 f'<div style="position:absolute;right:-30px;top:-150px">{burst(170, hi, "BUNDLE", ink, 14, 32, 10)}</div></div>')
        return frame(inner, 26)
    raise ValueError(k)


# ---------------------------------------------------------------- site
def hero(E, cfg, img):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    return (f'<div class="rp-hero fade d3"><div class="rp-sun"></div><div class="rp-sun2"></div><div class="rp-dots"></div>'
            f'<div class="rp-tee">{merch_art(cfg, "tee", 330, "#fff", ink, "MADE IN PK", 0)}</div>'
            f'<div class="rp-mug">{merch_art(cfg, "mug", 190, "#fff", ink, "CHAI", 1)}</div>'
            f'<div class="rp-tote">{merch_art(cfg, "tote", 200, soft, ink, "BAZAAR", 2)}</div>'
            f'<div class="rp-burst">{burst(130, ink, "AI +<br>you", hi, 12, 26, -12)}</div></div>')


def card(E, cfg, p, img):
    S = cfg.SITE
    return (f'<article class="card reveal" data-cat="{p["cat"]}" data-slug="{p["slug"]}" tabindex="0"><div class="thumb"><img src="{img(p)}" alt="{escape(p["name"])}" loading="lazy" width="640" height="360"></div>'
            f'<div class="cb"><div class="ct"><span class="no">No.{p["id"]:02d}</span>{f"<span class=badge>{escape(p["badge"])}</span>" if p.get("badge") else ""}<span style="margin-left:auto">{escape(cfg.CATEGORIES[p["cat"]])}</span></div>'
            f'<h3>{escape(p["name"])}</h3><p>{escape(p["tagline"])}</p><div class="cf"><span class="price">{E.money(cfg, p["price"])}</span><s>{E.money(cfg, p["mrp"])}</s>'
            f'<button class="btn btn-sm">{escape(S["labels"]["view"])}</button></div></div></article>')


def site_css(E, cfg):
    b = cfg.BRAND
    ink, pri, acc, hi = b["ink"], b["primary"], b["accent"], b["highlight"]
    return f"""
:root{{--disp:'{b["display_font"]}'}}
body{{background:{b["paper"]}}}
.hero h1,.head h2,.bundle h2{{text-shadow:4px 4px 0 {pri}88}}
.rp-hero{{position:relative;height:520px}}
.rp-sun{{position:absolute;right:30px;top:10px;width:380px;height:380px;border-radius:50%;background:{pri};opacity:.8;mix-blend-mode:multiply}}
.rp-sun2{{position:absolute;left:10px;bottom:30px;width:260px;height:260px;border-radius:50%;background:{acc};opacity:.75;mix-blend-mode:multiply}}
.rp-dots{{position:absolute;inset:0;background-image:radial-gradient({ink} 3px,transparent 3.6px);background-size:16px 16px;-webkit-mask-image:radial-gradient(circle at 60% 50%,#000 10%,transparent 60%);mask-image:radial-gradient(circle at 60% 50%,#000 10%,transparent 60%);opacity:.5}}
.rp-tee{{position:absolute;left:22%;top:40px;transform:rotate(-4deg)}}.rp-mug{{position:absolute;right:0;bottom:30px;transform:rotate(5deg)}}
.rp-tote{{position:absolute;left:0;bottom:0;transform:rotate(-7deg)}}.rp-burst{{position:absolute;right:30px;top:0;animation:fu .8s .5s both}}
.card{{border-radius:6px;border:3px solid {ink};box-shadow:7px 8px 0 {ink};background:#fff}}.card:hover{{box-shadow:10px 12px 0 {pri}}}
.card .thumb{{border-bottom:3px dashed {ink}}}
.ct .no{{font-family:'Space Mono';font-weight:700;color:{pri}}}
.price{{font-family:'Shrikhand';font-weight:400;color:{pri}}}
.btn{{border-radius:4px;background:{ink};color:#fff}}.bundle .btn{{background:{hi};color:{ink}}}.btn-ghost{{background:transparent;color:{ink}}}.chip{{border-radius:4px;border:2px solid {ink}}}
.steps>div,.faq details{{border:3px solid {ink};border-radius:6px;box-shadow:6px 7px 0 {ink}}}
.bundle{{border-radius:6px;background:{ink};box-shadow:10px 12px 0 {pri}}}
@media(max-width:900px){{.rp-hero{{height:480px}}}}
@media(max-width:480px){{.rp-hero{{height:430px}}.rp-tee{{left:12%;transform:scale(.8) rotate(-4deg);transform-origin:top left}}.rp-sun{{width:280px;height:280px}}.rp-mug{{transform:scale(.75) rotate(5deg);transform-origin:bottom right}}.rp-tote{{transform:scale(.75) rotate(-7deg);transform-origin:bottom left}}}}
"""
