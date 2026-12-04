"""Setup engine: builds a complete digital-product setup from a config module.

Usage:  python3 setups/_engine/engine.py setups/01-xxx        (folder containing config.py)
Steps:  products → covers/brand/posts/ads → website → docs → video → zip
"""
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from html import escape
from urllib.parse import quote

ENGINE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(ENGINE))
sys.path.insert(0, ENGINE)
import pdfgen  # noqa: E402

RENDER = os.path.join(REPO, "tools", "render.js")
FMT = {"pdf": "PDF guide", "xlsx": "Excel / Google Sheets", "docx": "Editable Word / Docs", "md": "Notion / Markdown template",
       "json": "Import file", "zip": "Bundle", "csv": "CSV (Notion / Sheets)"}


def load(folder):
    spec = importlib.util.spec_from_file_location("cfg", os.path.join(folder, "config.py"))
    cfg = importlib.util.module_from_spec(spec)
    sys.path.insert(0, folder)
    spec.loader.exec_module(cfg)
    return cfg


def concept(cfg):
    """Optional visual concept module (_engine/concepts/<name>.py). Any function it defines replaces the default:
    cover(E,cfg,p), banner(E,cfg,key,w,h,fan_src), creative(E,cfg,it,cov), site_css(E,cfg), hero(E,cfg,img), card(E,cfg,p,img). Returns None for the default card look."""
    name = cfg.BRAND.get("concept")
    if not name:
        return None
    spec = importlib.util.spec_from_file_location("concept_" + name, os.path.join(ENGINE, "concepts", name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def cfn(cfg, fn):
    C = getattr(cfg, "_concept", None)
    return getattr(C, fn, None) if C else None


def hl(text):
    """[[word]] → highlighted span."""
    return re.sub(r"\[\[(.+?)\]\]", r'<span class="hl">\1</span>', escape(text).replace("&lt;br&gt;", "<br>"))


def money(cfg, n):
    return f"Rs {n:,}" if cfg.BRAND["market"] == "local" else f"${n:,}"


def mark_svg(b, size=None, fill=None):
    s = f' width="{size}" height="{size}"' if size else ""
    fill = fill or b["primary"]
    return (f'<svg viewBox="0 0 64 64"{s} xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><rect width="64" height="64" rx="17" fill="{fill}"/>'
            f'<text x="30" y="46" text-anchor="middle" font-family="{b["display_font"]}, Arial, sans-serif" font-weight="800" font-size="40" fill="#fff">{escape(b["name"][0].upper())}</text>'
            f'<circle cx="50" cy="14" r="6.5" fill="{b["highlight"]}" stroke="{fill}" stroke-width="2.5"/></svg>')


def fonts_link(b):
    fam = b["display_font"].replace(" ", "+")
    return (f'<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            f'<link href="https://fonts.googleapis.com/css2?family={fam}:wght@600;700;800&family=Inter:wght@400;500;600;700{"".join("&family=" + f.replace(" ", "+") for f in b.get("extra_fonts", []))}&display=swap" rel="stylesheet">')


# ---------------------------------------------------------------- products
def build_products(cfg, out):
    os.makedirs(out, exist_ok=True)
    b = cfg.BRAND
    pdfgen.configure({"name": b["name"], "wordmark": b["wordmark"], "domain": b["domain"], "tagline": b["tagline"], "primary": b["primary"],
                      "accent": b["accent"], "highlight": b["highlight"], "ink": b["ink"], "paper": b["paper"], "soft": b["soft"],
                      "support": b["support"], "license_note": b.get("license_note", ""),
                      "next_steps": [f"**{p['name']}** — {p['tagline']}" for p in cfg.PRODUCTS[:3]] + [f"**{cfg.BUNDLE['name']}** — {cfg.BUNDLE['tagline']}"]})
    files = []
    for p in cfg.PRODUCTS:
        fname = f"{p['id']:02d}-{p['slug']}.{p['fmt']}"
        path = os.path.join(out, fname)
        style = cfg.CAT_STYLE[p["cat"]]
        if p["fmt"] == "pdf":
            meta = dict(p, cat=cfg.CATEGORIES[p["cat"]], style=style)
            pdfgen.build_pdf(path, meta, p["content"] if isinstance(p["content"], str) else p["content"]())
        elif callable(p.get("content")):
            p["content"](path, p, cfg)
        else:
            open(path, "w", encoding="utf-8").write(p["content"])
        p["file"] = fname
        files.append(fname)
    return files


# ---------------------------------------------------------------- render helpers
BASE_CSS = """
body{margin:0;font-family:Inter,sans-serif;-webkit-font-smoothing:antialiased}
.art{position:relative;overflow:hidden;box-sizing:border-box;display:flex;flex-direction:column}
.d{font-family:'%(display)s';font-weight:800;letter-spacing:-.04em;line-height:1.02}
.hl{background:linear-gradient(transparent 12%%,%(highlight)s 12%%,%(highlight)s 92%%,transparent 92%%);padding:0 .08em;color:%(ink)s}
.brand{display:flex;align-items:center;gap:.3em;font-family:'%(display)s';font-weight:800;letter-spacing:-.035em}
.pill{display:inline-flex;align-items:center;border-radius:99px;font-weight:700}
.card{background:#fff;border-radius:26px;border:2px solid %(line)s}
.cov{border-radius:18px;box-shadow:0 30px 60px -24px rgba(0,0,0,.5);display:block}
.mu{color:%(muted)s}
"""


def css_vars(b):
    return dict(display=b["display_font"], highlight=b["highlight"], ink=b["ink"], line=b.get("line", "#E5E0D8"), muted=b.get("muted", "#6B6878"))


def html_page(cfg, body, w, h, bg):
    b = cfg.BRAND
    return (f'<!doctype html><html><head><meta charset="utf-8">{fonts_link(b)}<style>{BASE_CSS % css_vars(b)}</style></head><body>'
            f'<div class="art" style="width:{w}px;height:{h}px;background:{bg}">{body}</div></body></html>')


def brand_html(cfg, size, fs, color, bg=None):
    fill = cfg.BRAND["ink"] if bg and bg.lower() == cfg.BRAND["primary"].lower() else None
    return f'<div class="brand" style="font-size:{fs}px;color:{color}">{mark_svg(cfg.BRAND, size, fill)}<span>{escape(cfg.BRAND["wordmark"])}</span></div>'


def render(jobs, tmp):
    jf = os.path.join(tmp, "jobs.json")
    json.dump(jobs, open(jf, "w"))
    subprocess.run(["node", RENDER, jf], check=True, stdout=subprocess.DEVNULL)


# ---------------------------------------------------------------- covers + brand + posts + ads
def build_visuals(cfg, out, tmp):
    b = cfg.BRAND
    dark, light = b["ink"], b["paper"]
    A = {}
    # logos
    A["logo/logo-dark"] = (f'<div style="flex:1;display:grid;place-items:center">{brand_html(cfg, 200, 160, "#fff")}</div>', 1600, 600, dark)
    A["logo/logo-light"] = (f'<div style="flex:1;display:grid;place-items:center">{brand_html(cfg, 200, 160, b["ink"])}</div>', 1600, 600, light)
    A["logo/profile-picture"] = (f'<div style="flex:1;display:grid;place-items:center">{mark_svg(b, 760)}</div>', 1080, 1080, light)
    A["logo/icon-1024"] = (f'<div style="flex:1;display:grid;place-items:center">{mark_svg(b, 1024)}</div>', 1024, 1024, "transparent")
    # covers (16:9) per product
    for p in cfg.PRODUCTS:
        bg, fg, ac = cfg.CAT_STYLE[p["cat"]]
        if cfn(cfg, "cover"):
            body, cbg = cfn(cfg, "cover")(sys.modules[__name__], cfg, p)
            A[f"covers/{p['id']:02d}-{p['slug']}"] = (body, 1280, 720, cbg)
            continue
        A[f"covers/{p['id']:02d}-{p['slug']}"] = (
            f'<div style="position:absolute;right:-90px;bottom:-140px;font-family:{b["display_font"]};font-weight:800;font-size:620px;line-height:1;color:{fg};opacity:.08">{escape(p["name"][0])}</div>'
            f'<div style="position:absolute;right:70px;top:150px;width:240px;height:240px;border-radius:50%;background:{ac};opacity:.95"></div>'
            f'<div style="padding:60px 70px;display:flex;flex-direction:column;height:100%;box-sizing:border-box;justify-content:space-between;position:relative">'
            f'<div style="display:flex;justify-content:space-between;align-items:center">{brand_html(cfg, 50, 40, fg, bg)}'
            f'<span class="pill" style="font-size:22px;padding:10px 20px;background:{ac};color:{bg}">{escape(cfg.CATEGORIES[p["cat"]])}</span></div>'
            f'<div><div style="font-weight:700;font-size:28px;color:{fg};opacity:.75">No. {p["id"]:02d} · {escape((p.get("fmt_label") or FMT.get(p["fmt"], p["fmt"])))}</div>'
            f'<div class="d" style="font-size:{80 if len(p["name"]) < 26 else 64}px;color:{fg};margin:12px 0 14px;max-width:880px">{escape(p["name"])}</div>'
            f'<div style="font-size:27px;color:{fg};opacity:.85;max-width:860px">{escape(p["tagline"])}</div></div>'
            f'<div style="height:10px;width:140px;border-radius:6px;background:{ac}"></div></div>', 1280, 720, bg)
    jobs = []
    for name, (body, w, h, bg) in A.items():
        src = os.path.join(tmp, name.replace("/", "__") + ".html")
        open(src, "w", encoding="utf-8").write(html_page(cfg, body, w, h, bg))
        o = os.path.join(out, name + ".png"); os.makedirs(os.path.dirname(o), exist_ok=True)
        jobs.append({"src": src, "out": o, "w": w, "h": h, "transparent": name.endswith("icon-1024")})
    render(jobs, tmp)
    covers_dir = os.path.join(out, "covers")
    fan_src = ["file://" + os.path.join(covers_dir, f"{p['id']:02d}-{p['slug']}.png") for p in [next(x for x in cfg.PRODUCTS if x["slug"] == sl) for sl in cfg.SITE["hero_covers"]]]
    jobs = []
    for key, (w, h) in b["banners"].items():
        wide = w > h * 1.4
        u = min(h, w * 0.36) if wide else w * 0.46
        cw = int(w * 0.27) if wide else int(w * 0.5)
        fan = "".join(f'<img class="cov" src="{src}" style="position:absolute;width:{cw}px;left:{[0, 0.42, 0.18][i] * cw:.0f}px;top:{[0, 0.22, 0.48][i] * cw:.0f}px;transform:rotate({[-7, 6, -2][i]}deg)">' for i, src in enumerate(fan_src))
        fanbox = (f'<div style="position:absolute;right:{int(w*0.05)}px;top:{int(h*0.5 - cw*0.4)}px;width:{int(cw*1.45)}px;height:{int(cw*0.95)}px">{fan}</div>' if wide else
                  f'<div style="position:absolute;left:{int(w*0.12)}px;bottom:{int(h*0.06)}px;width:{int(cw*1.45)}px;height:{int(cw*0.9)}px">{fan}</div>')
        bbg = dark
        if cfn(cfg, "banner"):
            body, bbg = cfn(cfg, "banner")(sys.modules[__name__], cfg, key, w, h, fan_src)
        else:
          body = (f'<div style="padding:{int(h*0.1)}px {int(w*0.06)}px;display:flex;flex-direction:column;box-sizing:border-box;justify-content:{"center" if wide else "flex-start"};height:{"100%" if wide else "auto"};gap:{int(u*0.05)}px;max-width:{int(w*0.52) if wide else w}px">'
                f'{brand_html(cfg, int(u*0.1), int(u*0.085), "#fff")}<div class="d" style="font-size:{int(u*0.15)}px;color:#fff">{hl(b["banner_line"])}</div>'
                f'<div style="font-size:{int(u*0.05)}px;color:#cfcfd6">{escape(b["banner_sub"])}</div></div>{fanbox}')
        src = os.path.join(tmp, f"banner__{key}.html")
        open(src, "w", encoding="utf-8").write(html_page(cfg, body, w, h, bbg))
        o = os.path.join(out, "banners", key + ".png"); os.makedirs(os.path.dirname(o), exist_ok=True)
        jobs.append({"src": src, "out": o, "w": w, "h": h})
    render(jobs, tmp)
    # posts + ads (they can reference the rendered covers)
    cov = lambda slug: "file://" + os.path.join(out, "covers", next(f for f in os.listdir(os.path.join(out, "covers")) if slug in f))
    jobs = []
    for group, items in (("posts", cfg.POSTS), ("ads", cfg.ADS)):
        for i, it in enumerate(items, 1):
            body, bg = (cfn(cfg, "creative") or (lambda E, c, i, v: creative(c, i, v)))(sys.modules[__name__], cfg, it, cov)
            name = f"{group}/{'post' if group == 'posts' else 'ad'}-{i:02d}-{it['slug']}"
            src = os.path.join(tmp, name.replace("/", "__") + ".html")
            open(src, "w", encoding="utf-8").write(html_page(cfg, body, 1080, 1350, bg))
            o = os.path.join(out, name + ".png"); os.makedirs(os.path.dirname(o), exist_ok=True)
            jobs.append({"src": src, "out": o, "w": 1080, "h": 1350})
    render(jobs, tmp)
    open(os.path.join(out, "logo", "logo-mark.svg"), "w").write(mark_svg(b))


def creative(cfg, it, cov):
    """One 1080×1350 post/ad from a small spec."""
    b = cfg.BRAND
    darkbg = it.get("dark", True)
    bg = b["ink"] if darkbg else b["paper"]
    fg = "#fff" if darkbg else b["ink"]
    sub = "#cfcfd6" if darkbg else "#4a4752"
    pad = '<div style="padding:78px;display:flex;flex-direction:column;height:100%;box-sizing:border-box;gap:34px">'
    tag = f'<span class="pill" style="font-size:24px;padding:12px 24px;background:{b["highlight"]};color:{b["ink"]};align-self:flex-start">{escape(it["tag"])}</span>' if it.get("tag") else ""
    foot = (f'<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:center;font-size:26px;font-weight:600;color:{sub}">'
            f'{brand_html(cfg, 50, 40, fg)}<span>{escape(it.get("foot", b["handle"]))}</span></div>')
    head = f'<div class="d" style="font-size:{it.get("size", 96)}px;color:{fg}">{hl(it["head"])}</div>'
    k = it["kind"]
    if k == "hero":
        body = tag + head + f'<div style="font-size:34px;color:{sub};line-height:1.4">{hl(it.get("sub", ""))}</div>'
    elif k == "list":
        rows = "".join(f'<div style="display:flex;gap:24px;align-items:flex-start;background:{"#1b1a22" if darkbg else "#fff"};border:2px solid {"#2c2a35" if darkbg else "#E5E0D8"};border-radius:22px;padding:24px 28px">'
                       f'<div class="d" style="font-size:48px;color:{b["accent"]};min-width:48px">{i}</div><div><div style="font-size:35px;font-weight:700;color:{fg}">{escape(t)}</div>'
                       f'<div style="font-size:26px;color:{sub};margin-top:4px">{escape(d)}</div></div></div>' for i, (t, d) in enumerate(it["rows"], 1))
        body = tag + head + f'<div style="display:grid;gap:16px">{rows}</div>'
    elif k == "compare":
        l, r = it["left"], it["right"]
        rows = "".join(f'<div style="display:grid;grid-template-columns:1fr 1fr;border-top:2px solid #E5E0D8"><div style="padding:22px 26px;color:#6B6878">✕ {escape(a)}</div>'
                       f'<div style="padding:22px 26px;font-weight:600;background:{b["soft"]}">✓ {escape(c)}</div></div>' for a, c in it["rows"])
        body = tag + head + (f'<div class="card" style="overflow:hidden;font-size:31px;color:{b["ink"]}"><div style="display:grid;grid-template-columns:1fr 1fr;font-weight:800;color:#fff">'
                             f'<div style="padding:22px 26px;background:#3a3842">{escape(l)}</div><div style="padding:22px 26px;background:{b["primary"]}">{escape(r)}</div></div>{rows}</div>')
    elif k == "myth":
        body = tag + head + (f'<div class="card" style="padding:38px;border-color:#E5484D"><div style="font-size:26px;font-weight:800;color:#E5484D">✕ {escape(it.get("myth_label", "MYTH"))}</div>'
                             f'<div style="font-size:44px;font-weight:700;margin-top:10px;color:{b["ink"]}">{escape(it["myth"])}</div></div>'
                             f'<div class="card" style="padding:38px;border-color:#12A150"><div style="font-size:26px;font-weight:800;color:#12A150">✓ {escape(it.get("fact_label", "FACT"))}</div>'
                             f'<div style="font-size:44px;font-weight:700;margin-top:10px;color:{b["ink"]}">{escape(it["fact"])}</div></div>')
    elif k == "quote":
        body = tag + head + (f'<div style="background:{"#1b1a22" if darkbg else "#fff"};border:2px solid {"#2c2a35" if darkbg else "#E5E0D8"};border-radius:24px;padding:40px;'
                             f'font-family:ui-monospace,Menlo,monospace;font-size:30px;line-height:1.5;white-space:pre-wrap;color:{fg}">{escape(it["quote"])}</div>'
                             f'<div style="font-size:30px;color:{sub}">{hl(it.get("sub", ""))}</div>')
    elif k == "covers":
        imgs = it["covers"][:3]
        fan = "".join(f'<img class="cov" src="{cov(s)}" style="position:absolute;width:640px;left:{[-30, 190, 80][i]}px;top:{[40, 110, 250][i]}px;transform:rotate({[-7, 6, -2][i]}deg);z-index:{i}">' for i, s in enumerate(imgs))
        body = tag + head + f'<div style="position:relative;flex:1">{fan}</div>' + (f'<div style="font-size:32px;color:{sub}">{hl(it["sub"])}</div>' if it.get("sub") else "")
    elif k == "offer":
        names = "".join(f'<span style="background:{"#1b1a22" if darkbg else "#fff"};border:2px solid {"#2c2a35" if darkbg else "#E5E0D8"};color:{fg};border-radius:10px;padding:8px 14px;font-weight:600">{escape(p["name"])}</span>' for p in cfg.PRODUCTS)
        body = (tag.replace("align-self:flex-start", "align-self:center") + f'<div class="d" style="font-size:{it.get("size", 104)}px;color:{fg};text-align:center">{hl(it["head"])}</div>'
                f'<div style="display:flex;flex-wrap:wrap;gap:10px;justify-content:center;font-size:21px">{names}</div>'
                f'<div style="text-align:center"><s style="color:#8a8794;font-size:40px">{money(cfg, cfg.BUNDLE["mrp"])}</s><div class="d" style="font-size:150px;color:{b["highlight"] if darkbg else b["primary"]}">{money(cfg, cfg.BUNDLE["price"])}</div>'
                f'<div style="color:{sub};font-size:30px">{escape(it.get("sub", ""))}</div></div>')
    elif k == "product":
        p = next(x for x in cfg.PRODUCTS if x["slug"] == it["product"])
        bl = "".join(f'<div>✓ {escape(x)}</div>' for x in it.get("bullets", p["outcomes"][:3]))
        body = (f'<div style="display:flex;justify-content:space-between;align-items:center">{brand_html(cfg, 54, 44, fg)}{tag.replace("align-self:flex-start", "")}</div>' + head +
                f'<img class="cov" src="{cov(p["slug"])}" style="width:auto;max-width:100%;max-height:{380 if len(it["head"]) > 26 else 520}px;align-self:center;border-radius:22px">'
                f'<div style="display:grid;gap:12px;font-size:32px;color:{fg}">{bl}</div>'
                f'<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:center"><div><s style="color:#8a8794;font-size:32px">{money(cfg, p["mrp"])}</s>'
                f'<div class="d" style="font-size:92px;color:{fg}">{money(cfg, p["price"])}</div></div>'
                f'<span class="pill" style="font-size:34px;padding:24px 40px;background:{b["highlight"]};color:{b["ink"]}">{escape(it.get("cta", "Get it"))} →</span></div>')
        return pad + body + "</div>", bg
    else:
        raise ValueError(k)
    if it.get("covers") and k != "covers":
        big = k == "hero"
        cw, lefts, tops = (560, [0, 330, 150], [0, 60, 190]) if big else (430, [40, 400, 220], [0, 30, 110])
        fan = "".join(f'<img class="cov" src="{cov(sl)}" style="position:absolute;width:{cw}px;left:{lefts[i]}px;top:{tops[i]}px;transform:rotate({[-7, 6, -2][i]}deg)">' for i, sl in enumerate(it["covers"][:3]))
        body += f'<div style="position:relative;flex:1;min-height:{380 if big else 300}px">{fan}</div>'
    return pad + body + foot + "</div>", bg


# ---------------------------------------------------------------- website
SITE_CSS = """
:root{--ink:%(ink)s;--paper:%(paper)s;--pri:%(primary)s;--acc:%(accent)s;--hi:%(highlight)s;--soft:%(soft)s;--line:#E5E0D8;--muted:#6B6878}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth}
body{font-family:Inter,system-ui,sans-serif;background:var(--paper);color:var(--ink);line-height:1.55;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}button{font:inherit;cursor:pointer;border:0;background:none;color:inherit}
h1,h2,h3{font-family:'%(display)s',Inter,sans-serif;letter-spacing:-.035em;line-height:1.05}
.wrap{max-width:1180px;margin:0 auto;padding:0 20px}
.bar{background:var(--ink);color:#fff;text-align:center;font-size:13.5px;padding:9px 16px}.bar b{color:var(--hi)}.bar .hl{color:var(--ink)}.bar a{text-decoration:underline;color:var(--hi)}
.nav{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--paper) 88%%,transparent);backdrop-filter:blur(12px);border-bottom:1px solid var(--line)}
.nav-in{display:flex;align-items:center;justify-content:space-between;height:68px;gap:16px}
.logo{display:flex;align-items:center;gap:9px;font-family:'%(display)s';font-weight:800;font-size:23px;letter-spacing:-.035em}.logo svg{width:34px;height:34px}
.nav nav{display:flex;gap:26px;font-weight:500;color:var(--muted)}.nav nav a:hover{color:var(--ink)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;background:var(--pri);color:#fff;border-radius:999px;padding:11px 20px;font-weight:600;font-size:15px;transition:transform .15s,filter .15s}
.btn:hover{transform:translateY(-1px);filter:brightness(1.05)}.btn-lg{padding:16px 26px;font-size:16px}.btn-sm{padding:8px 14px;font-size:13.5px}
.btn.ghost{background:transparent;border:1.5px solid var(--ink);color:var(--ink)}.btn.hi{background:var(--hi);color:var(--ink)}.btn.wa{background:#25D366;color:#06210F}
.hero{padding:70px 0 50px;overflow:hidden}.hero-in{display:grid;grid-template-columns:1.05fr .95fr;gap:40px;align-items:center}
.pill{display:inline-flex;gap:8px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:99px;padding:5px 14px 5px 5px;font-size:13.5px;font-weight:600}
.pill b{background:var(--hi);border-radius:99px;padding:3px 9px;font-size:11.5px}
.hero h1{font-size:clamp(42px,6vw,78px);margin:20px 0 18px;line-height:1.08}.hl{background:linear-gradient(transparent 12%%,var(--hi) 12%%,var(--hi) 92%%,transparent 92%%);padding:0 .08em}
.lead{font-size:19px;color:#3b3843;max-width:560px}.cta{display:flex;gap:12px;flex-wrap:wrap;margin:28px 0 20px}
.trust{display:flex;gap:18px;flex-wrap:wrap;color:var(--muted);font-size:14px;font-weight:500}
.stack{position:relative;height:440px}.stack img{position:absolute;width:78%%;border-radius:18px;box-shadow:0 30px 60px -24px rgba(0,0,0,.45);animation:bob 7s ease-in-out infinite}
.stack img:nth-child(1){left:0;top:10px;transform:rotate(-6deg)}.stack img:nth-child(2){right:0;top:90px;transform:rotate(5deg);animation-delay:-2.3s}.stack img:nth-child(3){left:10%%;top:190px;transform:rotate(-1deg);animation-delay:-4.6s}
@keyframes bob{50%%{translate:0 -12px}}
.marquee{overflow:hidden;border-block:1px solid var(--line);background:#fff;padding:14px 0}.track{display:flex;gap:36px;width:max-content;animation:m 45s linear infinite}
.track span{font-family:'%(display)s';font-weight:700;font-size:18px;color:#55525c;white-space:nowrap}.track span::before{content:"✦ ";color:var(--acc)}@keyframes m{to{transform:translateX(-50%%)}}
.sec{padding:84px 20px}.head{max-width:740px;margin-bottom:32px}.eyebrow{display:block;font-size:13px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--pri);margin-bottom:10px}
.head h2{font-size:clamp(30px,4.2vw,50px)}.head p{color:var(--muted);font-size:17px;margin-top:10px}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.steps>div{background:#fff;border:1px solid var(--line);border-radius:20px;padding:26px}
.steps b{font-family:'%(display)s';color:var(--pri)}.steps h3{font-size:24px;margin:8px 0}.steps p{color:var(--muted)}
.chips{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:22px}.chip{padding:9px 15px;border-radius:99px;border:1.5px solid var(--line);background:#fff;font-weight:600;font-size:14px;color:#44414b}
.chip.on,.chip:hover{background:var(--ink);border-color:var(--ink);color:#fff}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px}
.card{background:#fff;border:1px solid var(--line);border-radius:20px;overflow:hidden;display:flex;flex-direction:column;cursor:pointer}
.card[hidden]{display:none}
.card:hover{box-shadow:0 24px 50px -28px rgba(0,0,0,.45)}.thumb{aspect-ratio:16/9;overflow:hidden;background:var(--ink)}
.thumb img{width:100%%;height:100%%;object-fit:cover;display:block;transition:transform .5s}.card:hover .thumb img{transform:scale(1.04)}
.cb{padding:18px 20px 20px;display:flex;flex-direction:column;gap:6px;flex:1}.ct{display:flex;gap:8px;font-size:12.5px;font-weight:600;color:var(--muted)}.ct .badge{background:var(--hi);color:var(--ink);border-radius:99px;padding:1px 9px}
.card h3{font-size:21px}.card p{color:var(--muted);font-size:14.5px;flex:1}.cf{display:flex;align-items:center;gap:8px;margin-top:8px}
.price{font-family:'%(display)s';font-weight:800;font-size:24px}.cf s{color:#a19eaa;font-size:14px}.cf .btn{margin-left:auto}
.bundle{background:var(--ink);color:#fff;border-radius:28px;padding:46px;display:grid;grid-template-columns:1.2fr .8fr;gap:34px;align-items:center}
.bundle h2{font-size:clamp(32px,4.4vw,54px);margin:14px 0 10px}.bundle p{color:#c9c6d0}.bundle ul{list-style:none;margin-top:16px;display:grid;gap:8px}
.pb{background:var(--pri);border-radius:22px;padding:30px;text-align:center}.pb s{opacity:.75}.pb .big{font-family:'%(display)s';font-weight:800;font-size:64px;letter-spacing:-.04em}.pb p{opacity:.85;margin-bottom:16px}
.faq{max-width:820px;display:grid;gap:10px}.faq details{background:#fff;border:1px solid var(--line);border-radius:16px;padding:0 22px}
.faq summary{padding:18px 0;font-weight:600;cursor:pointer;list-style:none;display:flex;justify-content:space-between}.faq summary::after{content:"+";color:var(--pri);font-size:22px}
.faq details[open] summary::after{content:"–"}.faq p{padding:0 0 18px;color:#44414b}
footer{border-top:1px solid var(--line);padding:40px 0 70px}.foot{display:grid;gap:10px}.foot p{color:var(--muted)}
.modal{position:fixed;inset:0;background:rgba(10,10,14,.55);z-index:50;display:grid;place-items:center;padding:20px}.modal[hidden]{display:none}
.mb{background:#fff;border-radius:24px;max-width:640px;width:100%%;max-height:90vh;overflow:auto;padding:28px;position:relative}.x{position:absolute;right:16px;top:10px;font-size:30px;color:var(--muted)}
.mb img{width:100%%;border-radius:14px;margin-bottom:14px}.mb h2{font-size:32px;margin:6px 0 8px}.mc{font-size:13px;font-weight:700;color:var(--pri);text-transform:uppercase;letter-spacing:.1em}
.ml{list-style:none;display:grid;gap:7px;margin:12px 0}.ml li::before{content:"✓ ";color:#12A150;font-weight:700}
.mbuy{display:flex;align-items:center;gap:12px;flex-wrap:wrap;border-top:1px solid var(--line);padding-top:16px;margin-top:10px}.mbuy .price{font-size:32px}
.wa-float{position:fixed;right:18px;bottom:18px;z-index:40;width:56px;height:56px;border-radius:50%%;background:#25D366;display:grid;place-items:center;box-shadow:0 10px 26px -6px rgba(37,211,102,.6)}
.wa-float svg{width:28px;height:28px;fill:#fff}
.line{display:block;overflow:hidden;padding-bottom:.06em}.line>span{display:inline-block;transform:translateY(105%%);animation:up .9s cubic-bezier(.2,.8,.2,1) forwards}.line:nth-child(2)>span{animation-delay:.15s}
@keyframes up{to{transform:none}}.fade{opacity:0;transform:translateY(16px);animation:fu .8s cubic-bezier(.2,.8,.2,1) forwards}.d2{animation-delay:.35s}.d3{animation-delay:.5s}.d4{animation-delay:.65s}
@keyframes fu{to{opacity:1;transform:none}}.reveal{opacity:0;transform:translateY(22px);transition:opacity .7s cubic-bezier(.2,.8,.2,1),transform .7s cubic-bezier(.2,.8,.2,1)}.reveal.in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.fade,.reveal,.line>span{opacity:1!important;transform:none!important}}
@media(max-width:900px){.hero-in,.bundle{grid-template-columns:1fr}.steps{grid-template-columns:1fr}.nav nav{display:none}.stack{height:300px}.bundle{padding:26px}}
@media(max-width:420px){.grid{grid-template-columns:1fr}.nav .btn{display:none}}
"""

SITE_JS = """
(function(){
  const D = window.SETUP, by = Object.fromEntries(D.products.map(p => [p.slug, p]));
  const grid = document.getElementById('grid'); let cat = 'all';
  document.querySelectorAll('.chip').forEach(ch => ch.onclick = () => { cat = ch.dataset.cat;
    document.querySelectorAll('.chip').forEach(x => x.classList.toggle('on', x === ch));
    grid.querySelectorAll('.card').forEach(c => c.hidden = !(cat === 'all' || c.dataset.cat === cat)); });
  const modal = document.getElementById('modal'), body = document.getElementById('mbody');
  const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const buy = p => D.local ? `https://wa.me/${D.whatsapp}?text=${encodeURIComponent(D.waText.replace('{name}', p.name).replace('{price}', p.priceLabel))}` : `#buy-${p.slug}`;
  const open = slug => { const p = by[slug]; if (!p) return;
    body.innerHTML = `<img src="${p.img}" alt=""><span class="mc">No. ${String(p.id).padStart(2,'0')} · ${esc(p.catName)} · ${esc(p.fmt)}</span><h2>${esc(p.name)}</h2><p>${esc(p.desc)}</p>
      <ul class="ml">${p.outcomes.map(o => `<li>${esc(o)}</li>`).join('')}</ul><b>${esc(D.labels.includes)}</b><ul class="ml">${p.includes.map(o => `<li>${esc(o)}</li>`).join('')}</ul>
      <div class="mbuy"><span class="price">${esc(p.priceLabel)}</span><s>${esc(p.mrpLabel)}</s><a class="btn btn-lg ${D.local ? 'wa' : ''}" href="${buy(p)}" ${D.local ? 'target="_blank" rel="noopener"' : ''}>${esc(D.labels.buy)}</a></div>`;
    modal.hidden = false; };
  grid.addEventListener('click', e => { const c = e.target.closest('.card'); if (c) open(c.dataset.slug); });
  modal.addEventListener('click', e => { if (e.target === modal || e.target.closest('.x')) modal.hidden = true; });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') modal.hidden = true; });
  const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .12 }) : null;
  document.querySelectorAll('.reveal').forEach((el, i) => { el.style.transitionDelay = (el.classList.contains('card') ? (i % 3) * 70 : 0) + 'ms'; io ? io.observe(el) : el.classList.add('in'); });
})();
"""

WA_SVG = '<svg viewBox="0 0 24 24"><path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.1-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.4-.5c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5 2.5 1 3 .8 3.6.8.6-.1 1.8-.7 2-1.4.3-.7.3-1.3.2-1.4-.1-.2-.3-.2-.6-.4zM12 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4C2.7 15.6 2.2 13.8 2.2 12 2.2 6.6 6.6 2.2 12 2.2c2.6 0 5.1 1 6.9 2.9 1.8 1.8 2.9 4.3 2.9 6.9 0 5.4-4.4 9.8-9.8 9.8zM20.5 3.5C18.2 1.2 15.2 0 12 0 5.4 0 0 5.4 0 12c0 2.1.6 4.2 1.6 6L0 24l6.2-1.6c1.8 1 3.8 1.5 5.8 1.5 6.6 0 12-5.4 12-12 0-3.2-1.2-6.2-3.5-8.4z"/></svg>'


def build_site(cfg, out, covers_dir):
    from PIL import Image
    b, S = cfg.BRAND, cfg.SITE
    local = b["market"] == "local"
    os.makedirs(os.path.join(out, "assets", "covers"), exist_ok=True)
    for p in cfg.PRODUCTS:
        src = os.path.join(covers_dir, f"{p['id']:02d}-{p['slug']}.png")
        Image.open(src).convert("RGB").resize((640, 360), Image.LANCZOS).save(os.path.join(out, "assets", "covers", f"{p['id']:02d}-{p['slug']}.webp"), "WEBP", quality=82)
    img = lambda p: f"assets/covers/{p['id']:02d}-{p['slug']}.webp"
    data = {"local": local, "whatsapp": b.get("whatsapp", ""), "waText": S.get("wa_text", ""), "labels": S["labels"],
            "products": [dict(id=p["id"], slug=p["slug"], name=p["name"], catName=cfg.CATEGORIES[p["cat"]], fmt=(p.get("fmt_label") or FMT.get(p["fmt"], p["fmt"])), desc=p["desc"],
                              outcomes=p["outcomes"], includes=p["includes"], priceLabel=money(cfg, p["price"]), mrpLabel=money(cfg, p["mrp"]), img=img(p)) for p in cfg.PRODUCTS]}
    chips = f'<button class="chip on" data-cat="all">{escape(S["labels"]["all"])}</button>' + "".join(f'<button class="chip" data-cat="{k}">{escape(v)}</button>' for k, v in cfg.CATEGORIES.items())
    cards = "".join(cfn(cfg, "card")(sys.modules[__name__], cfg, p, img) for p in cfg.PRODUCTS) if cfn(cfg, "card") else "".join(f'''<article class="card reveal" data-cat="{p["cat"]}" data-slug="{p["slug"]}" tabindex="0"><div class="thumb"><img src="{img(p)}" alt="{escape(p["name"])}" loading="lazy" width="640" height="360"></div>
<div class="cb"><div class="ct"><span>No. {p["id"]:02d}</span>{f'<span class="badge">{escape(p["badge"])}</span>' if p.get("badge") else ""}<span style="margin-left:auto">{escape(cfg.CATEGORIES[p["cat"]])}</span></div>
<h3>{escape(p["name"])}</h3><p>{escape(p["tagline"])}</p><div class="cf"><span class="price">{money(cfg, p["price"])}</span><s>{money(cfg, p["mrp"])}</s><button class="btn btn-sm">{escape(S["labels"]["view"])}</button></div></div></article>''' for p in cfg.PRODUCTS)
    hero_imgs = "".join(f'<img src="{img(next(x for x in cfg.PRODUCTS if x["slug"] == s))}" alt="">' for s in S["hero_covers"])
    marquee = "".join(f"<span>{escape(p['name'])}</span>" for p in cfg.PRODUCTS * 2)
    steps = "".join(f'<div class="reveal"><b>0{i}</b><h3>{escape(t)}</h3><p>{escape(d)}</p></div>' for i, (t, d) in enumerate(S["steps"], 1))
    faq = "".join(f"<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>" for q, a in S["faq"])
    bundle_buy = (f'https://wa.me/{b["whatsapp"]}?text={quote(S["wa_text"].replace("{name}", cfg.BUNDLE["name"]).replace("{price}", money(cfg, cfg.BUNDLE["price"])))}' if local else "#buy-all-access")
    h1a, h1b = S["h1"]
    html = f'''<!doctype html><html lang="{S.get("lang", "en")}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(b["name"])} — {escape(b["tagline"])}</title><meta name="description" content="{escape(b["promise"])}">
<meta property="og:title" content="{escape(b["name"])} — {escape(b["tagline"])}"><meta property="og:image" content="assets/og.png"><meta name="theme-color" content="{b["ink"]}">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">{fonts_link(b)}<link rel="stylesheet" href="assets/style.css"></head><body>
<div class="bar">{hl(S["bar"])} · <a href="#bundle">{escape(S["labels"]["bundle_link"])}</a></div>
<header class="nav"><div class="wrap nav-in"><a class="logo" href="#">{mark_svg(b)}<span>{escape(b["wordmark"])}</span></a>
<nav><a href="#products">{escape(S["labels"]["nav_products"])}</a><a href="#how">{escape(S["labels"]["nav_how"])}</a><a href="#bundle">{escape(S["labels"]["nav_bundle"])}</a><a href="#faq">FAQ</a></nav>
<a class="btn" href="#products">{escape(S["labels"]["cta1"])}</a></div></header>
<section class="hero"><div class="wrap hero-in"><div><span class="pill fade"><b>NEW</b> {escape(S["kicker"])}</span>
<h1><span class="line"><span>{escape(h1a)}</span></span><span class="line"><span class="hl">{escape(h1b)}</span></span></h1>
<p class="lead fade d2">{hl(S["lead"])}</p><div class="cta fade d3"><a class="btn btn-lg" href="#products">{escape(S["labels"]["cta1"])}</a><a class="btn btn-lg ghost" href="#bundle">{escape(cfg.BUNDLE["name"])} · {money(cfg, cfg.BUNDLE["price"])}</a></div>
<div class="trust fade d4">{"".join(f"<span>✓ {escape(t)}</span>" for t in S["trust"])}</div></div>{cfn(cfg, "hero")(sys.modules[__name__], cfg, img) if cfn(cfg, "hero") else f'<div class="stack fade d3">{hero_imgs}</div>'}</div></section>
<div class="marquee"><div class="track">{marquee}</div></div>
<section id="how" class="wrap sec"><div class="head reveal"><span class="eyebrow">{escape(S["labels"]["nav_how"])}</span><h2>{escape(S["how_title"])}</h2></div><div class="steps">{steps}</div></section>
<section id="products" class="wrap sec"><div class="head reveal"><span class="eyebrow">{escape(S["labels"]["nav_products"])}</span><h2>{escape(S["products_title"])}</h2><p>{escape(S["products_sub"])}</p></div>
<div class="chips">{chips}</div><div class="grid" id="grid">{cards}</div></section>
<section id="bundle" class="wrap sec"><div class="bundle reveal"><div><span class="pill" style="background:rgba(255,255,255,.08);border-color:rgba(255,255,255,.2);color:#fff"><b>BEST VALUE</b> {escape(S["labels"]["save"])} {money(cfg, cfg.BUNDLE["mrp"] - cfg.BUNDLE["price"])}</span>
<h2>{escape(cfg.BUNDLE["name"])}</h2><p>{escape(cfg.BUNDLE["tagline"])}</p><ul>{"".join(f"<li>✓ {escape(x)}</li>" for x in S["bundle_points"])}</ul></div>
<div class="pb"><s>{money(cfg, cfg.BUNDLE["mrp"])}</s><div class="big">{money(cfg, cfg.BUNDLE["price"])}</div><p>{escape(S["labels"]["one_time"])}</p>
<a class="btn btn-lg {"wa" if local else "hi"}" href="{bundle_buy}" {'target="_blank" rel="noopener"' if local else ""}>{escape(S["labels"]["buy_bundle"])}</a></div></div></section>
<section id="faq" class="wrap sec"><div class="head reveal"><span class="eyebrow">FAQ</span><h2>{escape(S["faq_title"])}</h2></div><div class="faq">{faq}</div></section>
<footer><div class="wrap foot"><a class="logo" href="#">{mark_svg(b)}<span>{escape(b["wordmark"])}</span></a><p>{escape(b["tagline"])} · {escape(b.get("contact_line", ""))}</p></div></footer>
{f'<a class="wa-float" href="https://wa.me/{b["whatsapp"]}" target="_blank" rel="noopener" aria-label="WhatsApp">{WA_SVG}</a>' if local else ""}
<div class="modal" id="modal" hidden><div class="mb" role="dialog" aria-modal="true"><button class="x" aria-label="Close">×</button><div id="mbody"></div></div></div>
<script>window.SETUP={json.dumps(data, ensure_ascii=False)};</script><script src="assets/app.js" defer></script></body></html>'''
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(html)
    open(os.path.join(out, "assets", "style.css"), "w").write(SITE_CSS % dict(css_vars(b), primary=b["primary"], accent=b["accent"], paper=b["paper"], soft=b["soft"])
                                                             + (cfn(cfg, "site_css")(sys.modules[__name__], cfg) if cfn(cfg, "site_css") else ""))
    open(os.path.join(out, "assets", "app.js"), "w").write(SITE_JS + (cfn(cfg, "site_js")(sys.modules[__name__], cfg) if cfn(cfg, "site_js") else ""))
    if hasattr(cfg, "SITE_EXTRA"):  # e.g. per-product SEO pages
        cfg.SITE_EXTRA(sys.modules[__name__], cfg, out, img)
    open(os.path.join(out, "assets", "favicon.svg"), "w").write(mark_svg(b))


# ---------------------------------------------------------------- docs → PDF (pandoc + playwright)
def md_pdf(cfg, md, out, tmp):
    b = cfg.BRAND
    html = subprocess.run(["pandoc", "-f", "gfm", "-t", "html"], input=md, capture_output=True, text=True, check=True).stdout
    page = (f'<!doctype html><html><head><meta charset="utf-8">{fonts_link(b)}<style>body{{font-family:Inter,Arial,sans-serif;font-size:10.5pt;line-height:1.55;color:{b["ink"]}}}'
            f"h1,h2,h3{{font-family:'{b['display_font']}';letter-spacing:-.02em}}h1{{font-size:26pt;border-bottom:5px solid {b['highlight']};padding-bottom:6pt}}h2{{margin-top:16pt}}"
            f"table{{border-collapse:collapse;width:100%;font-size:9pt;margin:8pt 0}}th{{background:{b['ink']};color:#fff;text-align:left;padding:5pt}}td{{border-bottom:1px solid #E5E0D8;padding:5pt;vertical-align:top}}"
            f"blockquote{{background:{b['soft']};border-left:4px solid {b['primary']};margin:8pt 0;padding:8pt 12pt}}code{{background:{b['soft']};padding:1px 4px;border-radius:4px}}</style></head>"
            f'<body><p style="color:#6B6878;font-size:9pt"><b>{escape(b["wordmark"])}</b> · {escape(b["domain"])}</p>{html}</body></html>')
    src = os.path.join(tmp, os.path.basename(out) + ".html")
    open(src, "w", encoding="utf-8").write(page)
    js = os.path.join(tmp, "pdf.js")
    open(js, "w").write("""const { chromium } = require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.argv[2],{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:process.argv[3],format:'A4',printBackground:true,margin:{top:'15mm',bottom:'15mm',left:'14mm',right:'14mm'}});await b.close();})();""")
    subprocess.run(["node", js, src, out], check=True)


def start_md(cfg):
    b = cfg.BRAND
    rows = "\n".join(f"| {p['id']:02d} | {p['name']} | {cfg.CATEGORIES[p['cat']]} | {p.get('fmt_label') or FMT.get(p['fmt'], p['fmt'])} | {money(cfg, p['price'])} |" for p in cfg.PRODUCTS)
    launch = cfg.LAUNCH_LOCAL if b["market"] == "local" else cfg.LAUNCH_INTL
    return f"""# {b['name']} — Start here

**{b['name']}** · *{b['tagline']}* · {b['domain']}

{cfg.RESEARCH_SUMMARY}

## What's in this package
| Folder | What it is |
|---|---|
| `01-Products` | The {len(cfg.PRODUCTS)} products (real, ready-to-sell files) |
| `02-Website` | Storefront — open `index.html` to preview; host free on Netlify/Vercel/GitHub Pages |
| `03-Logo-and-Banners` | Logo (dark/light/icon/profile), banners |
| `04-Product-Covers` | {len(cfg.PRODUCTS)} product covers (1280×720) for listings and ads |
| `05-Social-Posts` | {len(cfg.POSTS)} launch posts + captions |
| `06-Ad-Creatives` | {len(cfg.ADS)} ads + ad copy |
| `07-Website-Video` | Website walkthrough video to share |

## Brand
- **Name:** {b['name']} — {b['name_story']}
- **Tagline:** {b['tagline']}
- **Colours:** primary `{b['primary']}`, accent `{b['accent']}`, highlight `{b['highlight']}`, ink `{b['ink']}`, paper `{b['paper']}`
- **Fonts:** {b['display_font']} (headlines) + Inter (body), both free on Google Fonts
- Before launch: check the domain, social handles and a trademark search for the name.

## Products & prices
| # | Product | Category | Format | Price |
|---|---|---|---|---|
{rows}

**Bundle:** {cfg.BUNDLE['name']} — **{money(cfg, cfg.BUNDLE['price'])}** (value {money(cfg, cfg.BUNDLE['mrp'])}).

## Launch steps
{launch}

## Open items
{cfg.OPEN_ITEMS}
"""


def captions_md(cfg):
    out = [f"# {cfg.BRAND['name']} — Captions & posting plan", cfg.POSTING_NOTE, ""]
    for i, (it, cap) in enumerate(zip(cfg.POSTS, cfg.CAPTIONS), 1):
        out += [f"## Post {i} — {it['slug']}", cap, ""]
    return "\n".join(out)


def adcopy_md(cfg):
    out = [f"# {cfg.BRAND['name']} — Ad copy", cfg.AD_NOTE, "", "| Ad | Primary text | Headline | CTA |", "|---|---|---|---|"]
    for i, (it, (pt, hd, cta)) in enumerate(zip(cfg.ADS, cfg.AD_COPY), 1):
        out.append(f"| {i:02d} {it['slug']} | {pt} | {hd} | {cta} |")
    return "\n".join(out)


# ---------------------------------------------------------------- video
VIDEO_JS = r"""
const { chromium, devices } = require('playwright');
const OUT = process.argv[2], BASE = process.argv[3], LOGO = process.argv[4], NAME = process.argv[5], BG = process.argv[6];
const CUR = `(()=>{const a=()=>{if(document.getElementById('__c'))return;const c=document.createElement('div');c.id='__c';c.style.cssText='position:fixed;z-index:99999;width:22px;height:22px;border-radius:50%;background:rgba(0,0,0,.18);border:2.5px solid #fff;box-shadow:0 0 0 1.5px rgba(0,0,0,.4);pointer-events:none;transform:translate(-50%,-50%)';document.body.appendChild(c);document.addEventListener('mousemove',e=>{c.style.left=e.clientX+'px';c.style.top=e.clientY+'px'})};document.body?a():document.addEventListener('DOMContentLoaded',a)})();`;
const intro = s => `<body style="margin:0;height:100vh;display:grid;place-items:center;background:${BG};font-family:sans-serif;color:#fff"><div style="text-align:center;animation:i 1s ease both"><div style="width:110px;margin:0 auto 18px">${LOGO}</div><div style="font-size:64px;font-weight:800;letter-spacing:-2px">${NAME}</div><div style="font-size:24px;opacity:.75;margin-top:8px">${s}</div></div><style>@keyframes i{from{opacity:0;transform:translateY(20px)}}</style></body>`;
const w = (p, ms) => p.waitForTimeout(ms);
async function sc(p, t, d = 2000) { await p.evaluate(async ({ t, d }) => { const s = scrollY, e = typeof t === 'number' ? t : document.querySelector(t).getBoundingClientRect().top + scrollY - 80; const t0 = performance.now();
  await new Promise(r => { const f = n => { const k = Math.min(1, (n - t0) / d), q = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; scrollTo(0, s + (e - s) * q); k < 1 ? requestAnimationFrame(f) : r(); }; requestAnimationFrame(f); }); }, { t, d }); }
async function mv(p, s) { const b = await p.locator(s).first().boundingBox(); await p.mouse.move(b.x + b.width / 2, b.y + b.height / 2, { steps: 22 }); }
async function ck(p, s) { await mv(p, s); await w(p, 250); await p.locator(s).first().click(); }
(async () => { const b = await chromium.launch();
  const c = await b.newContext({ viewport: { width: 1440, height: 900 }, recordVideo: { dir: OUT, size: { width: 1440, height: 900 } } }); await c.addInitScript(CUR); const p = await c.newPage();
  await p.setContent(intro('Website preview'), { waitUntil: 'networkidle' }); await w(p, 2400);
  await p.goto(BASE, { waitUntil: 'networkidle' }); await p.mouse.move(720, 450); await w(p, 3500);
  await sc(p, '#how'); await w(p, 1800); await sc(p, '#products'); await w(p, 1500);
  await sc(p, 1700, 1600); await w(p, 1000); await sc(p, '#products', 1400); await w(p, 500);
  const chips = await p.$$('.chip'); if (chips[1]) { await ck(p, '.chip >> nth=1'); await w(p, 1500); } if (chips[2]) { await ck(p, '.chip >> nth=2'); await w(p, 1500); } await ck(p, '.chip >> nth=0'); await w(p, 600);
  await ck(p, '.card >> nth=0'); await w(p, 3000); await p.keyboard.press('Escape'); await w(p, 400);
  await ck(p, '.card >> nth=4'); await w(p, 2600); await p.keyboard.press('Escape'); await w(p, 400);
  await sc(p, '#bundle', 2000); await w(p, 2400); await sc(p, '#faq', 1600); await ck(p, '.faq details >> nth=0'); await w(p, 1800);
  const dv = p.video(); await c.close();
  const m = await b.newContext({ ...devices['iPhone 13'], viewport: { width: 390, height: 844 }, recordVideo: { dir: OUT, size: { width: 390, height: 844 } } }); const mp = await m.newPage();
  await mp.goto(BASE, { waitUntil: 'networkidle' }); await w(mp, 2600); for (const y of [700, 1500, 2500, 3500]) { await sc(mp, y, 1400); await w(mp, 800); }
  await mp.tap('.card >> nth=1'); await w(mp, 2400); const mvid = mp.video(); await m.close(); await b.close();
  console.log(JSON.stringify({ d: await dv.path(), m: await mvid.path() })); })();
"""


def build_video(cfg, site_dir, out_mp4, tmp):
    import socket, threading, http.server, functools
    sock = socket.socket(); sock.bind(("127.0.0.1", 0)); port = sock.getsockname()[1]; sock.close()
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=site_dir)
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", port), handler)
    th = threading.Thread(target=httpd.serve_forever, daemon=True); th.start()
    js = os.path.join(tmp, "video.js"); open(js, "w").write(getattr(cfg, "VIDEO_JS", VIDEO_JS))
    vdir = os.path.join(tmp, "vid"); os.makedirs(vdir, exist_ok=True)
    try:
        r = subprocess.run(["node", js, vdir, f"http://127.0.0.1:{port}/", mark_svg(cfg.BRAND, 110), cfg.BRAND["wordmark"], cfg.BRAND["ink"]],
                           capture_output=True, text=True, check=True, cwd=tmp)
    finally:
        httpd.shutdown()
    paths = json.loads(r.stdout.strip().splitlines()[-1])
    d, m = os.path.join(tmp, "d.mp4"), os.path.join(tmp, "m.mp4")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", paths["d"], "-vf", "scale=-2:720,fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "27", "-preset", "slow", d], check=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", paths["m"], "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "27", "-preset", "slow", m], check=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", d, "-i", m, "-filter_complex",
                    f"[1:v]scale=-2:680,pad=1152:720:(ow-iw)/2:(oh-ih)/2:color={cfg.BRAND['ink'].lstrip('#')},setsar=1[m];[0:v]setsar=1[d];[d][m]concat=n=2:v=1:a=0[v]",
                    "-map", "[v]", "-c:v", "libx264", "-crf", "27", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out_mp4], check=True)


# ---------------------------------------------------------------- main
def main(folder, skip_video=False):
    folder = os.path.abspath(folder)
    cfg = load(folder)
    cfg._concept = concept(cfg)
    b = cfg.BRAND
    build = os.path.join(folder, "build"); tmp = os.path.join(build, "_tmp")
    shutil.rmtree(build, ignore_errors=True); os.makedirs(tmp)
    dist = os.path.join(build, f"{b['name'].replace(' ', '')}-Setup")
    d = lambda *a: os.path.join(dist, *a)
    print("products…"); build_products(cfg, d("01-Products"))
    if hasattr(cfg, "EXTRA_PRODUCT_FILES"):
        cfg.EXTRA_PRODUCT_FILES(d("01-Products"), cfg)
    print("visuals…"); vis = os.path.join(build, "visuals"); build_visuals(cfg, vis, tmp)
    print("site…"); build_site(cfg, d("02-Website"), os.path.join(vis, "covers"))
    shutil.copy(os.path.join(vis, "banners", cfg.SITE["og_banner"] + ".png"), d("02-Website", "assets", "og.png"))
    shutil.copytree(os.path.join(vis, "logo"), d("03-Logo-and-Banners", "logo"))
    shutil.copytree(os.path.join(vis, "banners"), d("03-Logo-and-Banners", "banners"))
    shutil.copytree(os.path.join(vis, "covers"), d("04-Product-Covers"))
    shutil.copytree(os.path.join(vis, "posts"), d("05-Social-Posts"))
    shutil.copytree(os.path.join(vis, "ads"), d("06-Ad-Creatives"))
    if b.get("jpeg"):  # gradient-heavy concepts: ship covers/banners/posts/ads as JPEG (PNG gradients are huge, palettes band)
        from PIL import Image
        for sub in ("03-Logo-and-Banners/banners", "04-Product-Covers", "05-Social-Posts", "06-Ad-Creatives"):
            for f in os.listdir(d(sub)):
                if f.endswith(".png"):
                    fp = d(sub, f)
                    Image.open(fp).convert("RGB").save(fp[:-4] + ".jpg", quality=90, optimize=True, progressive=True, subsampling=0)
                    os.remove(fp)
    print("docs…")
    md_pdf(cfg, start_md(cfg), d("00-START-HERE.pdf"), tmp)
    cap = captions_md(cfg); md_pdf(cfg, cap, d("05-Social-Posts", "Captions-and-Posting-Plan.pdf"), tmp); open(d("05-Social-Posts", "Captions.txt"), "w").write(cap)
    ac = adcopy_md(cfg); md_pdf(cfg, ac, d("06-Ad-Creatives", "Ad-Copy.pdf"), tmp); open(d("06-Ad-Creatives", "Ad-Copy.txt"), "w").write(ac)
    if not skip_video:
        print("video…"); os.makedirs(d("07-Website-Video"))
        build_video(cfg, d("02-Website"), d("07-Website-Video", f"{b['name'].replace(' ', '')}-Website-Preview.mp4"), tmp)
    shutil.rmtree(tmp, ignore_errors=True)
    z = shutil.make_archive(dist, "zip", build, os.path.basename(dist))
    print("zip:", z, round(os.path.getsize(z) / 1e6, 1), "MB")
    return z


if __name__ == "__main__":
    main(sys.argv[1], skip_video="--no-video" in sys.argv)
