"""Concept: swiss-poster — strict grid, giant numbers, geometric blocks, ONE accent colour (red), black/white/grey,
spreadsheet cell motifs (column letters, row numbers, formula bar)."""
import re
from html import escape

MONO = "'IBM Plex Mono',ui-monospace,monospace"
INK, GREY, LIGHT = "#111111", "#8C8A84", "#D9D7D0"


def _c(cfg):
    b = cfg.BRAND
    return b["primary"], b["paper"]


def disp(cfg):
    return f"'{cfg.BRAND['display_font']}',Helvetica,Arial,sans-serif"


def hlr(text, red):
    s = escape(text)
    return re.sub(r"\[\[(.+?)\]\]", lambda m: f'<span style="color:{red}">{m.group(1)}</span>', s)


def gridlines(cols=12, color="rgba(17,17,17,.07)", pad=0):
    return (f'<div style="position:absolute;inset:0 {pad}px;display:grid;grid-template-columns:repeat({cols},1fr);pointer-events:none">'
            + "".join(f'<div style="border-left:1px solid {color};{"border-right:1px solid " + color if i == cols - 1 else ""}"></div>' for i in range(cols)) + '</div>')


def colstrip(n, fs, color=GREY, line=LIGHT, start=0):
    return (f'<div style="display:grid;grid-template-columns:repeat({n},1fr);border-top:1px solid {line};border-bottom:1px solid {line}">'
            + "".join(f'<div style="font-family:{MONO};font-size:{fs}px;color:{color};padding:{fs*0.25:.0f}px {fs*0.4:.0f}px;border-left:1px solid {line}">{chr(65 + start + i)}</div>' for i in range(n)) + '</div>')


def sheet(rows, fs=22, red="#E2231A", hi=None, head=None, widths=None, numcol=True):
    """rows: list of lists (strings). hi: set of (r,c) to highlight red."""
    hi = hi or set()
    ncol = max(len(r) for r in rows)
    tpl = (f"{fs*2.2:.0f}px " if numcol else "") + " ".join(widths or ["1fr"] * ncol)
    cell = f"border-right:1px solid {LIGHT};border-bottom:1px solid {LIGHT};padding:{fs*0.45:.0f}px {fs*0.55:.0f}px;font-size:{fs}px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis"
    out = f'<div style="display:grid;grid-template-columns:{tpl};border-top:1px solid {LIGHT};border-left:1px solid {LIGHT};background:#fff;font-family:{MONO};color:{INK}">'
    if head is not False:
        if numcol:
            out += f'<div style="{cell};background:#EDECE7"></div>'
        out += "".join(f'<div style="{cell};background:#EDECE7;color:{GREY};text-align:center">{chr(65+i)}</div>' for i in range(ncol))
    for r, row in enumerate(rows):
        if numcol:
            out += f'<div style="{cell};background:#EDECE7;color:{GREY};text-align:center">{r+1}</div>'
        for c in range(ncol):
            v = row[c] if c < len(row) else ""
            bold = "font-weight:600;" if r == 0 else ""
            st = f"background:{red};color:#fff;font-weight:600;" if (r, c) in hi else bold
            out += f'<div style="{cell};{st}">{escape(str(v))}</div>'
    return out + '</div>'


def fbar(formula, fs, red):
    return (f'<div style="display:flex;border:2px solid {INK};background:#fff;font-family:{MONO};font-size:{fs}px">'
            f'<span style="background:{INK};color:#fff;padding:{fs*0.4:.0f}px {fs*0.7:.0f}px;font-style:italic;font-weight:600">fx</span>'
            f'<span style="padding:{fs*0.4:.0f}px {fs*0.7:.0f}px;color:{INK};white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{hlr(formula, red)}</span></div>')


# ---------------------------------------------------------------- covers & banners
def cover(E, cfg, p):
    red, paper = _c(cfg)
    bg, fg, ac = cfg.CAT_STYLE[p["cat"]]
    fmt = p.get("fmt_label") or E.FMT.get(p["fmt"], p["fmt"])
    n = len(p["name"])
    fs = 86 if n < 20 else (72 if n < 30 else 62)
    line = "rgba(255,255,255,.14)" if fg.upper() in ("#FFFFFF", "#F3F2EE") else "rgba(17,17,17,.09)"
    inc = "".join(f'<div style="display:flex;gap:14px;border-top:1px solid {fg};padding:12px 0;font-size:27px;line-height:1.25"><span style="font-family:{MONO};color:{ac};width:40px;flex:none">{chr(65+i)}{i+1}</span>{escape(x)}</div>'
                  for i, x in enumerate(p["includes"][:4]))
    return (f'{gridlines(12, line)}<div style="position:absolute;inset:0;padding:44px 52px;display:grid;grid-template-columns:repeat(12,1fr);grid-template-rows:auto 1fr auto;column-gap:0;color:{fg};font-family:{disp(cfg)}">'
            f'<div style="grid-column:1/9;font-family:{MONO};font-size:18px;letter-spacing:.04em;text-transform:uppercase">{escape(cfg.BRAND["wordmark"])} / {escape(cfg.CATEGORIES[p["cat"]])} / {escape(fmt)}</div>'
            f'<div style="grid-column:9/13;justify-self:end;width:110px;height:110px;background:{ac}"></div>'
            f'<div style="grid-column:1/9;grid-row:2;align-self:start;margin-top:-40px;padding-right:20px"><div style="font-weight:800;font-size:{fs}px;line-height:.98;letter-spacing:-.04em;word-spacing:.1em">{escape(p["name"])}</div>'
            f'<div style="font-size:29px;line-height:1.35;margin-top:20px;max-width:680px;opacity:.85">{escape(p["tagline"])}</div></div>'
            f'<div style="grid-column:8/13;grid-row:3;align-self:end;padding-left:24px">{inc}</div>'
            f'<div style="grid-column:1/8;grid-row:3;font-weight:800;font-size:250px;line-height:.74;letter-spacing:-.06em;color:{ac}">{p["id"]:02d}</div></div>'), bg


def banner(E, cfg, key, w, h, fan_src):
    red, paper = _c(cfg)
    b = cfg.BRAND
    wide = w > h * 1.4
    u = min(h, w * 0.42) if wide else w * 0.5
    fs = max(12, int(u * 0.034))
    sh = sheet([["Month", "Sales", "Target"], ["Jan", "42,000", "40,000"], ["Feb", "38,500", "40,000"], ["Mar", "47,200", "45,000"]], fs, red, {(3, 1)})
    right = f'<div>{fbar("=SUMIFS(B:B, A:A, [[\"Mar\"]])", fs, red)}<div style="height:{int(fs*0.8)}px"></div>{sh}</div>'
    head = (f'<div style="font-family:{MONO};font-size:{int(u*0.036)}px;letter-spacing:.04em;text-transform:uppercase;color:{INK}">{escape(b["wordmark"])}</div>'
            f'<div style="font-family:{disp(cfg)};font-weight:800;font-size:{int(u*0.15)}px;line-height:.95;letter-spacing:-.04em;word-spacing:.12em;color:{INK};margin-top:{int(u*0.03)}px">{hlr(b["banner_line"], red)}</div>'
            f'<div style="font-family:{disp(cfg)};font-size:{int(u*0.045)}px;color:{INK};margin-top:{int(u*0.035)}px">{escape(b["banner_sub"])}</div>')
    blk = f'<div style="position:absolute;right:0;top:0;width:{int(u*0.22)}px;height:{int(u*0.22)}px;background:{red}"></div>'
    if wide:
        body = f'<div style="position:absolute;inset:0;display:flex;align-items:center;gap:{int(w*0.05)}px;padding:0 {int(w*0.06)}px"><div style="flex:1.1">{head}</div><div style="flex:1;max-width:{int(u*1.35)}px">{right}</div></div>'
    else:
        body = f'<div style="position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;gap:{int(h*0.06)}px;padding:0 {int(w*0.08)}px"><div>{head}</div>{right}</div>'
    return gridlines(12) + blk + body, paper


# ---------------------------------------------------------------- posts & ads
def creative(E, cfg, it, cov):
    red, paper = _c(cfg)
    b = cfg.BRAND
    k = it["kind"]
    inv = it.get("dark", False)
    redbg = it.get("red", False)
    bg = INK if inv else (red if redbg else paper)
    fg = "#fff" if (inv or redbg) else INK
    ac = "#fff" if redbg else red
    line = "rgba(255,255,255,.12)" if (inv or redbg) else "rgba(17,17,17,.07)"
    top = (f'<div style="display:grid;grid-template-columns:repeat(12,1fr);font-family:{MONO};font-size:21px;letter-spacing:.04em;text-transform:uppercase;color:{fg}">'
           f'<span style="grid-column:1/5">{escape(b["wordmark"])}</span><span style="grid-column:5/9">{escape(it.get("tag", k))}</span>'
           f'<span style="grid-column:9/13;text-align:right">{escape(it.get("no", ""))}</span></div>')
    head = (f'<div style="font-family:{disp(cfg)};font-weight:800;font-size:{it.get("size", 96)}px;line-height:.95;letter-spacing:-.04em;word-spacing:.12em;color:{fg}">'
            f'{hlr(it["head"], ac)}</div>')
    foot = (f'<div style="display:grid;grid-template-columns:repeat(12,1fr);border-top:3px solid {fg};padding-top:14px;font-family:{MONO};font-size:20px;color:{fg}">'
            f'<span style="grid-column:1/7">{escape(b["domain"])}</span><span style="grid-column:7/10">{escape(it.get("foot", b["handle"]))}</span>'
            f'<span style="grid-column:10/13;text-align:right">{escape(b.get("foot_note", ""))}</span></div>')
    ZD = dict(steps=1.1, compare=1.3, list=1.3, formula=1.12, cells=1.15)

    def frame(inner, gap=34):
        return (f'{gridlines(12, line, 60)}<div style="position:relative;height:100%;box-sizing:border-box;padding:56px 60px 50px;display:flex;flex-direction:column;gap:{gap}px">'
                f'{top}{head}<div style="flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0"><div style="zoom:{it.get("zoom", ZD.get(k, 1))}">{inner}</div></div>{foot}</div>'), bg

    if k == "number":
        inner = (f'<div style="font-family:{disp(cfg)};font-weight:800;font-size:{it.get("big_fs", 380)}px;line-height:.8;letter-spacing:-.07em;color:{ac}">{escape(it["big"])}</div>'
                 f'<div style="display:grid;grid-template-columns:repeat(12,1fr);margin-top:40px;border-top:3px solid {fg};padding-top:18px;color:{fg}">'
                 f'<div style="grid-column:1/8;font-family:{disp(cfg)};font-weight:600;font-size:38px;line-height:1.2;letter-spacing:-.02em;padding-right:20px">{escape(it["caption"])}</div>'
                 f'<div style="grid-column:8/13;font-family:{MONO};font-size:20px;line-height:1.45">{escape(it.get("side", ""))}<div style="margin-top:14px;opacity:.75">Source: {escape(it["source"])}</div></div></div>')
        return frame(inner)
    if k == "formula":
        parts = "".join(f'<div style="grid-column:span 4;border-top:3px solid {fg};padding:16px 22px 0 0;color:{fg}"><div style="font-family:{MONO};font-size:24px;color:{ac};font-weight:600">{escape(a)}</div>'
                        f'<div style="font-family:{disp(cfg)};font-size:27px;line-height:1.3;margin-top:8px">{escape(t)}</div></div>' for a, t in it["parts"])
        inner = (f'{fbar(it["formula"], it.get("ffs", 34), red)}<div style="display:grid;grid-template-columns:repeat(12,1fr);margin-top:40px;row-gap:30px">{parts}</div>'
                 + (f'<div style="margin-top:36px">{sheet(it["sheet"], 24, red, set(map(tuple, it.get("hi", []))))}</div>' if it.get("sheet") else ""))
        return frame(inner)
    if k == "cells":
        inner = sheet(it["rows"], it.get("fs", 26), red, set(map(tuple, it.get("hi", []))), widths=it.get("widths"))
        if it.get("note"):
            inner += f'<div style="margin-top:26px;font-family:{MONO};font-size:24px;color:{fg};border-left:8px solid {red};padding-left:18px;line-height:1.4">{hlr(it["note"], ac)}</div>'
        return frame(inner)
    if k == "steps":
        cells = "".join(f'<div style="border-top:3px solid {fg};padding-top:12px;color:{fg}"><div style="font-family:{disp(cfg)};font-weight:800;font-size:130px;line-height:.85;letter-spacing:-.06em;color:{ac if i == it.get("hi_step", 0) else fg}">{i+1}</div>'
                        f'<div style="font-family:{disp(cfg)};font-weight:700;font-size:36px;letter-spacing:-.02em;margin-top:14px">{escape(t)}</div>'
                        f'<div style="font-family:{MONO};font-size:21px;line-height:1.4;margin-top:6px">{escape(s)}</div></div>' for i, (t, s) in enumerate(it["steps"]))
        return frame(f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:44px 40px">{cells}</div>')
    if k == "compare":
        col = lambda t, items, hot: (f'<div style="flex:1;{"background:" + red + ";color:#fff" if hot else "border:3px solid " + fg + ";color:" + fg};padding:26px 26px">'
                                     f'<div style="font-family:{MONO};font-size:22px;text-transform:uppercase;letter-spacing:.04em">{escape(t)}</div>'
                                     + "".join(f'<div style="font-family:{disp(cfg)};font-weight:600;font-size:30px;line-height:1.25;border-top:2px solid {"#fff" if hot else fg};padding:14px 0;margin-top:{10 if j == 0 else 0}px">{escape(x)}</div>' for j, x in enumerate(items)) + '</div>')
        return frame(f'<div style="display:flex;gap:30px">{col(it["left"][0], it["left"][1], False)}{col(it["right"][0], it["right"][1], True)}</div>')
    if k == "list":
        rows = "".join(f'<div style="display:grid;grid-template-columns:repeat(12,1fr);border-top:2px solid {fg};padding:12px 0;color:{fg}">'
                       f'<span style="grid-column:1/3;font-family:{MONO};font-size:24px;color:{ac};font-weight:600">{escape(a)}</span>'
                       f'<span style="grid-column:3/8;font-family:{disp(cfg)};font-weight:700;font-size:31px;letter-spacing:-.02em">{escape(t)}</span>'
                       f'<span style="grid-column:8/13;font-family:{MONO};font-size:20px;line-height:1.35;padding-top:5px">{escape(s)}</span></div>' for a, t, s in it["rows"])
        return frame(f'<div style="border-bottom:2px solid {fg}">{rows}</div>')
    if k == "chart":
        mx = max(v for _, v in it["bars"])
        bars = "".join(f'<div style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:stretch;gap:10px">'
                       f'<div style="font-family:{MONO};font-size:20px;color:{fg};text-align:center">{v}</div>'
                       f'<div style="height:{int(420 * v / mx)}px;background:{red if i == it.get("hi_bar", -1) else fg}"></div>'
                       f'<div style="font-family:{MONO};font-size:20px;color:{fg};text-align:center;border-top:3px solid {fg};padding-top:8px">{escape(l)}</div></div>' for i, (l, v) in enumerate(it["bars"]))
        inner = (f'<div style="display:flex;gap:16px;align-items:stretch;height:520px">{bars}</div>'
                 f'<div style="margin-top:22px;font-family:{MONO};font-size:21px;color:{fg};line-height:1.4">{hlr(it.get("note", ""), ac)}</div>')
        return frame(inner)
    if k == "product":
        p = next(x for x in cfg.PRODUCTS if x["slug"] == it["product"])
        inc = "".join(f'<div style="display:grid;grid-template-columns:70px 1fr;border-top:2px solid {fg};padding:12px 0;font-family:{disp(cfg)};font-size:28px;color:{fg}">'
                      f'<span style="font-family:{MONO};color:{ac};font-size:22px">{chr(65+i)}{i+1}</span>{escape(x)}</div>' for i, x in enumerate(p["includes"][:4]))
        inner = (f'<div style="display:grid;grid-template-columns:repeat(12,1fr);column-gap:0;color:{fg}">'
                 f'<div style="grid-column:1/8;padding-right:30px"><div style="font-family:{MONO};font-size:21px;text-transform:uppercase;letter-spacing:.04em">{escape(cfg.CATEGORIES[p["cat"]])} / {escape(E.FMT.get(p["fmt"], p["fmt"]))}</div>'
                 f'<div style="font-family:{disp(cfg)};font-weight:800;font-size:56px;line-height:1;letter-spacing:-.04em;margin:14px 0 16px">{escape(p["name"])}</div>'
                 f'<div style="font-family:{disp(cfg)};font-size:26px;line-height:1.38;opacity:.85">{escape(p["desc"])}</div></div>'
                 f'<div style="grid-column:8/13;font-family:{disp(cfg)};font-weight:800;font-size:240px;line-height:.78;letter-spacing:-.07em;color:{ac};text-align:right">{p["id"]:02d}</div></div>'
                 f'<div style="margin-top:30px;border-bottom:2px solid {fg}">{inc}</div>'
                 f'<div style="display:flex;align-items:flex-end;gap:22px;margin-top:30px;color:{fg}"><div style="font-family:{disp(cfg)};font-weight:800;font-size:96px;line-height:.9;letter-spacing:-.05em">{E.money(cfg, p["price"])}</div>'
                 f'<s style="font-family:{MONO};font-size:26px;opacity:.7">{E.money(cfg, p["mrp"])}</s>'
                 f'<span style="margin-left:auto;background:{ac if not redbg else INK};color:#fff;font-family:{disp(cfg)};font-weight:700;font-size:28px;padding:20px 28px">{escape(it.get("cta", "Order"))} →</span></div>')
        return frame(inner)
    if k == "offer":
        rows = "".join(f'<div style="display:grid;grid-template-columns:60px 1fr auto;border-top:1px solid {fg};padding:8px 0;font-family:{disp(cfg)};font-size:22px;color:{fg}">'
                       f'<span style="font-family:{MONO};color:{ac}">{i+1:02d}</span><span>{escape(p["name"])}</span><span style="font-family:{MONO}">{E.money(cfg, p["mrp"])}</span></div>' for i, p in enumerate(cfg.PRODUCTS))
        inner = (f'<div style="border-bottom:1px solid {fg}">{rows}</div>'
                 f'<div style="display:grid;grid-template-columns:repeat(12,1fr);margin-top:30px;align-items:end;color:{fg}">'
                 f'<div style="grid-column:1/9"><s style="font-family:{MONO};font-size:26px;opacity:.7">{E.money(cfg, cfg.BUNDLE["mrp"])}</s>'
                 f'<div style="font-family:{disp(cfg)};font-weight:800;font-size:120px;line-height:.85;letter-spacing:-.06em;white-space:nowrap;color:{ac}">{E.money(cfg, cfg.BUNDLE["price"])}</div></div>'
                 f'<div style="grid-column:9/13;text-align:right"><span style="display:inline-block;background:{INK if redbg else red};color:#fff;font-family:{disp(cfg)};font-weight:700;font-size:30px;padding:22px 30px">{escape(it.get("cta", "Order"))} →</span></div></div>')
        return frame(inner, 28)
    raise ValueError(k)


# ---------------------------------------------------------------- site
def hero(E, cfg, img):
    red, paper = _c(cfg)
    rows = [["Region", "Q1", "Q2", "Growth"], ["Lahore", "1,240", "1,410", "14%"], ["Karachi", "1,880", "1,950", "4%"], ["Islamabad", "760", "905", "19%"], ["Multan", "430", "450", "5%"]]
    return (f'<div class="sw-hero fade d3"><div class="sw-num">66%</div>'
            f'<div class="sw-cap">of leaders say they wouldn\'t hire someone without AI skills <i>— Microsoft &amp; LinkedIn Work Trend Index 2024</i></div>'
            f'<div class="sw-fx">{fbar("=XLOOKUP([[\"Islamabad\"]], A2:A5, D2:D5)", 13, red)}</div>'
            f'<div class="sw-sheet">{sheet(rows, 13, red, {(3, 3)})}</div><div class="sw-sq"></div></div>')


def card(E, cfg, p, img):
    S = cfg.SITE
    return (f'<article class="card reveal" data-cat="{p["cat"]}" data-slug="{p["slug"]}" tabindex="0"><div class="thumb"><img src="{img(p)}" alt="{escape(p["name"])}" loading="lazy" width="640" height="360"></div>'
            f'<div class="cb"><div class="ct"><span class="sw-id">{chr(64 + p["id"]) if p["id"] <= 26 else ""}{p["id"]}</span>{f"<span class=badge>{escape(p["badge"])}</span>" if p.get("badge") else ""}<span style="margin-left:auto">{escape(cfg.CATEGORIES[p["cat"]])}</span></div>'
            f'<h3>{escape(p["name"])}</h3><p>{escape(p["tagline"])}</p><div class="cf"><span class="price">{E.money(cfg, p["price"])}</span><s>{E.money(cfg, p["mrp"])}</s>'
            f'<button class="btn btn-sm">{escape(S["labels"]["view"])}</button></div></div></article>')


def site_css(E, cfg):
    red, paper = _c(cfg)
    d = disp(cfg)
    return f"""
body{{background:{paper}}}
h1,h2,h3,.card h3{{font-family:{d};font-weight:800!important;letter-spacing:-.04em}}
.hero h1{{line-height:.95}}.hero h1 .hl{{background:none;color:{red};padding:0}}
.ct,.chip,.pill,.eyebrow,.kicker{{font-family:{MONO}!important}}.eyebrow{{color:{red}!important}}
.btn{{border-radius:0;font-family:{d};font-weight:700}}.btn.ghost{{border:2px solid {INK}}}.btn.hi{{background:{red};color:#fff}}
.chip{{border-radius:0;border:1.5px solid {INK};background:transparent}}.chip.on,.chip:hover{{background:{INK};color:#fff}}
.pill{{border-radius:0}}
.card{{border-radius:0;border:0;border-top:4px solid {INK};background:#fff}}.card .thumb{{border-radius:0}}.ct .sw-id{{font-family:{MONO};color:{red};font-weight:600}}
.ct .badge{{border-radius:0;background:{INK};color:#fff}}
.steps>div,.faq details{{border-radius:0;border:0;border-top:3px solid {INK};background:transparent}}
.steps>div b,.steps>div .n{{color:{red}}}
.marquee{{background:{INK};border:0}}.track span{{color:#fff}}.track span::before{{color:{red}}}
.bundle{{border-radius:0;background:{INK}}}.bundle .pb{{border-radius:0;background:{red}!important;color:#fff}}.bundle .pb s,.bundle .pb p{{color:#fff}}.bundle .btn{{background:#fff;color:{INK}}}
.mb{{border-radius:0}}
.sw-hero{{position:relative;background:#fff;border-top:6px solid {INK};padding:22px 22px 26px;overflow:hidden}}
.sw-num{{font:800 120px/0.82 {d};letter-spacing:-.07em;color:{red}}}.sw-cap{{font:600 17px/1.35 {d};margin:10px 0 18px;max-width:420px}}.sw-cap i{{display:block;font:12px {MONO};color:{GREY};margin-top:4px}}
.sw-fx{{margin-bottom:10px}}.sw-sq{{position:absolute;right:0;top:0;width:70px;height:70px;background:{INK}}}
@media(max-width:700px){{.sw-num{{font-size:88px}}}}
"""
