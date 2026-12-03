"""Concept: ui-mockup — every visual is a clean, generic app screen (windows, dashboards, chat panels, sheets).
No real-brand UIs; everything is drawn from scratch."""
from html import escape


def _c(cfg):
    b = cfg.BRAND
    return b["primary"], b["accent"], b["highlight"], b["ink"], b["paper"], b["soft"]


def win(cfg, title, inner, dark=False, radius=22, bar=46, style="", url=True):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    bg = "#121826" if dark else "#fff"
    line = "#263042" if dark else "#E3E7EE"
    tcol = "#9AA4B6" if dark else "#7A8496"
    dots = "".join(f'<i style="width:{bar*.26:.0f}px;height:{bar*.26:.0f}px;border-radius:50%;background:{c};display:block"></i>' for c in ("#FF6159", "#FFBD2E", "#28C941"))
    t = (f'<div style="flex:1;margin:0 {bar*.6:.0f}px;height:{bar*.58:.0f}px;border-radius:{bar*.3:.0f}px;background:{"#1C2433" if dark else "#F1F4F8"};'
         f'display:flex;align-items:center;padding:0 {bar*.35:.0f}px;font-size:{bar*.32:.0f}px;color:{tcol};font-weight:500;white-space:nowrap;overflow:hidden">{escape(title)}</div>') if url else \
        f'<div style="flex:1;text-align:center;font-size:{bar*.34:.0f}px;font-weight:600;color:{tcol}">{escape(title)}</div>'
    return (f'<div style="background:{bg};border:1.5px solid {line};border-radius:{radius}px;overflow:hidden;box-shadow:0 40px 80px -40px rgba(11,18,32,.45),0 2px 0 rgba(0,0,0,.02);display:flex;flex-direction:column;{style}">'
            f'<div style="height:{bar}px;display:flex;align-items:center;padding:0 {bar*.4:.0f}px;gap:{bar*.15:.0f}px;border-bottom:1.5px solid {line};flex:none">{dots}{t}</div>'
            f'<div style="flex:1;position:relative;overflow:hidden">{inner}</div></div>')


def lines(n, color, w0=92, h=10, gap=12, widths=None):
    ws = widths or [w0 - (i * 17) % 38 for i in range(n)]
    return "".join(f'<div style="height:{h}px;border-radius:{h}px;background:{color};width:{w}%;margin-bottom:{gap}px"></div>' for w in ws[:n])


def mini(cfg, p, s=1.0, dark=False):
    """Format-native mini UI for a product (pdf viewer / sheet / doc editor)."""
    pri, acc, hi, ink, paper, soft = _c(cfg)
    fg = "#E6EAF2" if dark else ink
    ln = "#2A3446" if dark else "#E8ECF2"
    f = p["fmt"]
    if f == "xlsx":
        hdr = ""
        cells = ""
        vals = p.get("sheet") or [["Item", "Qty", "Price", "Fee", "Net"], ["Item 1", "12", "18.99", "2.85", "193.68"], ["Item 2", "8", "24.50", "3.68", "166.56"],
                ["Item 3", "20", "9.99", "1.50", "169.80"], ["Item 4", "5", "32.00", "4.80", "136.00"], ["Total", "", "", "", "666.04"]]
        cols = len(vals[0])
        hdr = "".join(f'<div style="background:{pri};color:#fff;font-weight:700;padding:{6*s:.0f}px {10*s:.0f}px;font-size:{13*s:.0f}px">{c}</div>' for c in "ABCDEFG"[:cols])
        hlr, hlc = p.get("sheet_hl", (1, cols - 1))
        last = len(vals) - 1
        for r, row in enumerate(vals):
            for c, v in enumerate(row):
                bgc = soft if r == 0 else (hi if (r == hlr and c == hlc) else ("#0F1522" if dark else "#fff"))
                cells += f'<div style="border-right:1px solid {ln};border-bottom:1px solid {ln};padding:{8*s:.0f}px {10*s:.0f}px;font-size:{15*s:.0f}px;color:{ink if r == 0 or (r == hlr and c == hlc) else fg};background:{bgc};font-weight:{700 if r in (0, last) or (r == hlr and c == hlc) else 500};white-space:nowrap;overflow:hidden">{v}</div>'
        return (f'<div style="padding:{12*s:.0f}px;font-family:Inter"><div style="display:flex;gap:{8*s:.0f}px;align-items:center;margin-bottom:{10*s:.0f}px;font-size:{14*s:.0f}px;color:{fg}">'
                f'<b style="color:{pri}">fx</b><div style="flex:1;border:1px solid {ln};border-radius:6px;padding:{5*s:.0f}px {8*s:.0f}px;opacity:.8">{escape(p.get("fx", "=ROUND(B2*(1-C2),2)"))}</div></div>'
                f'<div style="display:grid;grid-template-columns:1.6fr repeat({cols-1},1fr);border-left:1px solid {ln};border-top:1px solid {ln}">{hdr}{cells}</div></div>')
    if f == "docx":
        tools = "".join(f'<span style="width:{22*s:.0f}px;height:{22*s:.0f}px;border-radius:5px;background:{ln};display:block"></span>' for _ in range(7))
        return (f'<div style="display:flex;flex-direction:column;height:100%"><div style="display:flex;gap:{8*s:.0f}px;padding:{10*s:.0f}px {14*s:.0f}px;border-bottom:1px solid {ln}">'
                f'<b style="font-size:{14*s:.0f}px;color:{pri}">B</b><i style="font-size:{14*s:.0f}px;color:{fg}">I</i>{tools}</div>'
                f'<div style="flex:1;background:{"#0F1522" if dark else "#F3F5F9"};padding:{16*s:.0f}px {40*s:.0f}px 0"><div style="background:{"#151C2B" if dark else "#fff"};height:100%;padding:{22*s:.0f}px;box-shadow:0 4px 18px rgba(0,0,0,.08)">'
                f'<div style="font-weight:800;font-size:{20*s:.0f}px;color:{fg};margin-bottom:{12*s:.0f}px">{escape(p["name"])}</div>'
                f'<div style="height:{8*s:.0f}px;width:30%;background:{hi};border-radius:4px;margin-bottom:{14*s:.0f}px"></div>{lines(6, ln, h=int(8*s), gap=int(10*s))}</div></div></div>')
    # pdf viewer
    thumbs = "".join(f'<div style="height:{54*s:.0f}px;border-radius:5px;background:{"#1C2433" if dark else "#fff"};border:{2 if i == 0 else 1}px solid {pri if i == 0 else ln}"></div>' for i in range(4))
    return (f'<div style="display:flex;height:100%"><div style="width:{70*s:.0f}px;padding:{10*s:.0f}px;display:grid;gap:{8*s:.0f}px;align-content:start;background:{"#0F1522" if dark else "#F3F5F9"};border-right:1px solid {ln}">{thumbs}</div>'
            f'<div style="flex:1;padding:{18*s:.0f}px {22*s:.0f}px"><div style="font-size:{12*s:.0f}px;font-weight:700;color:{pri};letter-spacing:.12em;text-transform:uppercase">Module {p["id"]:02d}</div>'
            f'<div style="font-weight:800;font-size:{22*s:.0f}px;color:{fg};margin:{6*s:.0f}px 0 {12*s:.0f}px;line-height:1.15">{escape(p["name"])}</div>'
            + "".join(f'<div style="display:flex;gap:{10*s:.0f}px;align-items:center;padding:{7*s:.0f}px 0;border-bottom:1px solid {ln};font-size:{15*s:.0f}px;color:{fg}">'
                      f'<span style="width:{18*s:.0f}px;height:{18*s:.0f}px;border-radius:5px;background:{pri if i == 0 else soft};flex:none;display:block"></span>{escape(x)}</div>' for i, x in enumerate(p["includes"][:4]))
            + f'<div style="margin-top:{12*s:.0f}px;height:{8*s:.0f}px;border-radius:8px;background:{ln}"><div style="height:100%;width:35%;border-radius:8px;background:{pri}"></div></div></div></div>')


def cover(E, cfg, p):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    bg, fg, ac = cfg.CAT_STYLE[p["cat"]]
    dark = bg.lower() == ink.lower()
    fmt = p.get("fmt_label") or E.FMT.get(p["fmt"], p["fmt"])
    w = win(cfg, f'{cfg.BRAND["domain"]}/{p["slug"]}', mini(cfg, p, 1.0, dark), dark=dark, bar=40, radius=18, style="width:600px;height:470px")
    grid = f'background-image:radial-gradient({fg}22 1.5px,transparent 1.5px);background-size:26px 26px;'
    return (f'<div style="position:absolute;inset:0;{grid}"></div>'
            f'<div style="position:absolute;right:56px;top:125px">{w}</div>'
            f'<div style="position:absolute;left:64px;top:56px">{E.brand_html(cfg, 46, 36, fg, bg)}</div>'
            f'<div style="position:absolute;left:64px;top:190px;width:500px">'
            f'<span class="pill" style="font-size:20px;padding:9px 18px;background:{ac};color:{bg if ac != "#FFFFFF" else ink}">{escape(cfg.CATEGORIES[p["cat"]])}</span>'
            f'<div class="d" style="font-size:{64 if len(p["name"]) < 24 else 52}px;color:{fg};margin:22px 0 14px">{escape(p["name"])}</div>'
            f'<div style="font-size:24px;color:{fg};opacity:.8;line-height:1.35">{escape(p["tagline"])}</div>'
            f'<div style="margin-top:26px;font-size:19px;font-weight:700;color:{fg};opacity:.7">No. {p["id"]:02d} · {escape(fmt)}</div></div>'), bg


def dashboard_inner(cfg, s=1.0, dark=True, items=None):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    fg = "#E6EAF2" if dark else ink
    mut = "#8C97AB" if dark else "#6B7486"
    ln = "#263042" if dark else "#E3E7EE"
    side = "".join(f'<div style="padding:{9*s:.0f}px {12*s:.0f}px;border-radius:8px;font-size:{15*s:.0f}px;font-weight:600;color:{"#fff" if i == 0 else mut};background:{pri if i == 0 else "transparent"}">{escape(v)}</div>'
                   for i, v in enumerate(["Dashboard"] + list(cfg.CATEGORIES.values())))
    items = items or [p["name"] for p in cfg.PRODUCTS[:5]]
    rows = "".join(f'<div style="display:flex;align-items:center;gap:{12*s:.0f}px;padding:{10*s:.0f}px 0;border-bottom:1px solid {ln};font-size:{15*s:.0f}px;color:{fg}">'
                   f'<span style="width:{18*s:.0f}px;height:{18*s:.0f}px;border-radius:5px;background:{pri if i < 2 else "transparent"};border:2px solid {pri};display:block;flex:none"></span>'
                   f'<span style="flex:1;white-space:nowrap;overflow:hidden">{escape(t)}</span><span style="color:{mut};font-size:{13*s:.0f}px">{["Done", "Done", "Next", "Todo", "Todo"][i % 5]}</span></div>' for i, t in enumerate(items))
    bars = "".join(f'<div style="flex:1;background:{pri if i == 5 else (soft if not dark else "#24304A")};height:{h}%;border-radius:4px 4px 0 0"></div>' for i, h in enumerate([35, 50, 42, 64, 58, 82, 70]))
    return (f'<div style="display:flex;height:100%;font-family:Inter"><div style="width:{180*s:.0f}px;padding:{14*s:.0f}px;border-right:1px solid {ln};display:grid;gap:{4*s:.0f}px;align-content:start">{side}</div>'
            f'<div style="flex:1;padding:{18*s:.0f}px {22*s:.0f}px;display:grid;grid-template-columns:1.2fr 1fr;gap:{18*s:.0f}px">'
            f'<div><div style="font-size:{13*s:.0f}px;font-weight:700;color:{mut};letter-spacing:.1em">YOUR PLAN</div>{rows}</div>'
            f'<div style="display:flex;flex-direction:column;gap:{12*s:.0f}px"><div style="font-size:{13*s:.0f}px;font-weight:700;color:{mut};letter-spacing:.1em">WEEKLY HOURS</div>'
            f'<div style="flex:1;display:flex;align-items:flex-end;gap:{8*s:.0f}px;min-height:{120*s:.0f}px">{bars}</div></div></div></div>')


def banner(E, cfg, key, w, h, fan_src):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    b = cfg.BRAND
    wide = w > h * 1.4
    u = min(h, w * 0.36) if wide else w * 0.46
    if wide:
        ww, wh = int(w * 0.44), int(h * 0.7)
        s = ww / 900
        win_html = f'<div style="position:absolute;right:{int(w*0.05)}px;top:{int((h-wh)/2)}px">{win(cfg, b["domain"] + "/dashboard", dashboard_inner(cfg, s), dark=True, bar=int(46*s), style=f"width:{ww}px;height:{wh}px")}</div>'
    else:
        ww, wh = int(w * 0.84), int(h * 0.42)
        s = ww / 900
        win_html = f'<div style="position:absolute;left:{int(w*0.08)}px;bottom:{int(h*0.07)}px">{win(cfg, b["domain"] + "/dashboard", dashboard_inner(cfg, s), dark=True, bar=int(46*s), style=f"width:{ww}px;height:{wh}px")}</div>'
    grid = 'background-image:radial-gradient(#ffffff14 1.5px,transparent 1.5px);background-size:28px 28px;'
    body = (f'<div style="position:absolute;inset:0;{grid}"></div>'
            f'<div style="position:relative;padding:{int(h*0.1)}px {int(w*0.06)}px;display:flex;flex-direction:column;box-sizing:border-box;justify-content:{"center" if wide else "flex-start"};height:{"100%" if wide else "auto"};gap:{int(u*0.05)}px;max-width:{int(w*0.48) if wide else w}px">'
            f'{E.brand_html(cfg, int(u*0.1), int(u*0.085), "#fff")}<div class="d" style="font-size:{int(u*0.14)}px;color:#fff">{E.hl(b["banner_line"])}</div>'
            f'<div style="font-size:{int(u*0.05)}px;color:#AEB7C7">{escape(b["banner_sub"])}</div></div>{win_html}')
    return body, ink


# ---------------------------------------------------------------- posts & ads
def _chat(cfg, msgs, dark):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    out = ""
    for who, t in msgs:
        me = who == "you"
        out += (f'<div style="display:flex;justify-content:{"flex-end" if me else "flex-start"};gap:12px;align-items:flex-end">'
                + ("" if me else f'<div style="width:54px;height:54px;border-radius:14px;background:{pri};color:#fff;display:grid;place-items:center;font-weight:800;font-size:24px;flex:none">AI</div>')
                + f'<div style="max-width:78%;padding:18px 22px;border-radius:20px;font-size:33px;line-height:1.4;white-space:pre-wrap;'
                  f'background:{pri if me else ("#1C2433" if dark else "#F1F4F8")};color:{"#fff" if me else ("#E6EAF2" if dark else ink)};'
                  f'border-bottom-{"right" if me else "left"}-radius:6px">{escape(t)}</div></div>')
    return f'<div style="padding:30px;display:flex;flex-direction:column;gap:24px">{out}</div>'


def _sheet(cfg, headers, rows, dark, hlcol=None):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    fg = "#E6EAF2" if dark else ink
    ln = "#263042" if dark else "#E3E7EE"
    n = len(headers)
    cells = "".join(f'<div style="background:{soft};color:{ink};font-weight:700;padding:20px 22px;border-right:1px solid {ln};border-bottom:1px solid {ln}">{escape(h)}</div>' for h in headers)
    for r in rows:
        for i, v in enumerate(r):
            on = hlcol is not None and i == hlcol
            cells += f'<div style="padding:20px 22px;border-right:1px solid {ln};border-bottom:1px solid {ln};color:{ink if on else fg};background:{hi if on else "transparent"};font-weight:{700 if on else 500}">{escape(str(v))}</div>'
    return f'<div style="padding:26px;font-size:31px"><div style="display:grid;grid-template-columns:1.6fr repeat({n-1},1fr);border-left:1px solid {ln};border-top:1px solid {ln}">{cells}</div></div>'


def _checklist(cfg, items, dark):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    fg = "#E6EAF2" if dark else ink
    mut = "#8C97AB" if dark else "#6B7486"
    ln = "#263042" if dark else "#E3E7EE"
    out = ""
    for t, d, done in items:
        out += (f'<div style="display:flex;gap:20px;align-items:flex-start;padding:28px 30px;border-bottom:1.5px solid {ln}">'
                f'<div style="width:46px;height:46px;border-radius:12px;flex:none;border:3px solid {pri};background:{pri if done else "transparent"};color:#fff;display:grid;place-items:center;font-size:24px;font-weight:800">{"✓" if done else ""}</div>'
                f'<div><div style="font-size:38px;font-weight:700;color:{fg}">{escape(t)}</div><div style="font-size:27px;color:{mut};margin-top:4px">{escape(d)}</div></div></div>')
    return out


def _search(cfg, query, results, dark):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    fg = "#E6EAF2" if dark else ink
    mut = "#8C97AB" if dark else "#6B7486"
    ln = "#263042" if dark else "#E3E7EE"
    res = "".join(f'<div style="padding:24px 0;border-bottom:1.5px solid {ln}"><div style="font-size:36px;font-weight:700;color:{pri}">{escape(t)}</div><div style="font-size:27px;color:{mut};margin-top:6px">{escape(d)}</div></div>' for t, d in results)
    return (f'<div style="padding:26px"><div style="display:flex;align-items:center;gap:16px;border:2.5px solid {pri};border-radius:999px;padding:20px 28px;font-size:34px;color:{fg}">'
            f'<span style="width:22px;height:22px;border-radius:50%;border:3.5px solid {mut};display:block;flex:none"></span>{escape(query)}<span style="margin-left:auto;width:3px;height:30px;background:{pri}"></span></div>{res}</div>')


def _kpis(cfg, kpis, dark):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    fg = "#E6EAF2" if dark else ink
    mut = "#8C97AB" if dark else "#6B7486"
    ln = "#263042" if dark else "#E3E7EE"
    tiles = "".join(f'<div style="border:1.5px solid {ln};border-radius:18px;padding:30px 28px"><div style="font-size:26px;color:{mut};font-weight:600">{escape(l)}</div>'
                    f'<div class="d" style="font-size:72px;color:{fg};margin-top:10px">{escape(v)}</div><div style="font-size:24px;color:{pri};font-weight:700;margin-top:6px">{escape(n)}</div></div>' for l, v, n in kpis)
    return f'<div style="padding:24px;display:grid;grid-template-columns:1fr 1fr;gap:16px">{tiles}</div>'


def creative(E, cfg, it, cov):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    b = cfg.BRAND
    darkbg = it.get("dark", True)
    bg = ink if darkbg else paper
    fg = "#fff" if darkbg else ink
    sub = "#AEB7C7" if darkbg else "#4B5468"
    wd = it.get("win_dark", darkbg)
    grid = f'<div style="position:absolute;inset:0;background-image:radial-gradient({"#ffffff12" if darkbg else "#0B122014"} 1.5px,transparent 1.5px);background-size:30px 30px"></div>'
    tag = f'<span class="pill" style="font-size:22px;padding:10px 20px;background:{hi};color:{ink};align-self:flex-start">{escape(it["tag"])}</span>' if it.get("tag") else ""
    head = f'<div class="d" style="font-size:{it.get("size", 86)}px;color:{fg}">{E.hl(it["head"])}</div>'
    subl = f'<div style="font-size:31px;color:{sub};line-height:1.4">{E.hl(it["sub"])}</div>' if it.get("sub") else ""
    foot = (f'<div style="display:flex;justify-content:space-between;align-items:center;font-size:25px;font-weight:600;color:{sub}">'
            f'{E.brand_html(cfg, 48, 38, fg)}<span>{escape(it.get("foot", b["handle"]))}</span></div>')
    k = it["kind"]
    title = it.get("title", b["domain"])
    if k == "chat":
        inner = _chat(cfg, it["msgs"], wd)
    elif k == "sheet":
        inner = _sheet(cfg, it["headers"], it["rows"], wd, it.get("hlcol"))
    elif k == "checklist":
        inner = _checklist(cfg, it["items"], wd)
    elif k == "search":
        inner = _search(cfg, it["query"], it["results"], wd)
    elif k == "kpis":
        inner = _kpis(cfg, it["kpis"], wd)
    elif k == "dashboard":
        inner = dashboard_inner(cfg, 1.45, wd, it.get("items"))
    elif k == "product":
        p = next(x for x in cfg.PRODUCTS if x["slug"] == it["product"])
        shot = win(cfg, f'{b["domain"]}/{p["slug"]}', mini(cfg, p, 1.45, wd), dark=wd, bar=46, style="height:560px")
        bl = "".join(f'<div style="display:flex;gap:14px;align-items:center"><span style="width:30px;height:30px;border-radius:8px;background:{pri};color:#fff;display:grid;place-items:center;font-size:19px;font-weight:800">✓</span>{escape(x)}</div>' for x in p["outcomes"][:3])
        body = (f'<div style="position:relative;padding:70px;display:flex;flex-direction:column;height:100%;box-sizing:border-box;gap:30px">'
                f'<div style="display:flex;justify-content:space-between;align-items:center">{E.brand_html(cfg, 50, 40, fg)}{tag.replace("align-self:flex-start", "")}</div>{head}{shot}'
                f'<div style="display:grid;gap:12px;font-size:29px;color:{fg}">{bl}</div>'
                f'<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:center"><div><s style="color:#8C97AB;font-size:30px">{E.money(cfg, p["mrp"])}</s>'
                f'<div class="d" style="font-size:86px;color:{fg}">{E.money(cfg, p["price"])}</div></div>'
                f'<span style="font-size:32px;font-weight:700;padding:24px 38px;border-radius:16px;background:{pri};color:#fff;box-shadow:0 8px 0 {"#000" if darkbg else ink}33">{escape(it.get("cta", "Get it"))} →</span></div></div>')
        return grid + body, bg
    elif k == "offer":
        rows = "".join(f'<div style="display:flex;justify-content:space-between;gap:16px;padding:13px 0;border-bottom:1px solid {"#263042" if wd else "#E3E7EE"};font-size:22px;color:{"#E6EAF2" if wd else ink}">'
                       f'<span>✓ {escape(p["name"])}</span><span style="color:#8C97AB">{E.money(cfg, p["mrp"])}</span></div>' for p in cfg.PRODUCTS)
        inner = (f'<div style="padding:22px 30px">{rows}<div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:20px">'
                 f'<div><s style="color:#8C97AB;font-size:30px">{E.money(cfg, cfg.BUNDLE["mrp"])}</s><div class="d" style="font-size:84px;color:{pri}">{E.money(cfg, cfg.BUNDLE["price"])}</div></div>'
                 f'<span style="font-size:28px;font-weight:700;padding:20px 30px;border-radius:14px;background:{pri};color:#fff">{escape(it.get("cta", "Order"))} →</span></div></div>')
        title = f'{b["domain"]}/checkout'
    else:
        raise ValueError(k)
    w = win(cfg, title, inner, dark=wd, bar=48, style=it.get("win_style", ""))
    body = (f'<div style="position:relative;padding:70px;display:flex;flex-direction:column;height:100%;box-sizing:border-box;gap:30px">'
            f'{tag}{head}{subl}<div style="flex:1;display:flex;flex-direction:column;justify-content:center">{w}</div>{foot}</div>')
    return grid + body, bg


# ---------------------------------------------------------------- site
def hero(E, cfg, img):
    b = cfg.BRAND
    items = "".join(f'<div class="ux-row"><img src="{img(p)}" alt=""><div><b>{escape(p["name"])}</b><small>{escape(cfg.CATEGORIES[p["cat"]])}</small></div><span>{E.money(cfg, p["price"])}</span></div>'
                    for p in cfg.PRODUCTS[:5])
    side = "".join(f'<span{" class=on" if i == 0 else ""}>{escape(v)}</span>' for i, v in enumerate(["All"] + list(cfg.CATEGORIES.values())))
    return (f'<div class="ux fade d3"><div class="ux-bar"><i></i><i></i><i></i><div>{escape(b["domain"])}/library</div></div>'
            f'<div class="ux-body"><div class="ux-side">{side}</div><div class="ux-main"><div class="ux-k"><div><small>Products</small><b>{len(cfg.PRODUCTS)}</b></div>'
            f'<div><small>Formats</small><b>PDF · XLSX · DOCX</b></div></div>{items}</div></div></div>')


def card(E, cfg, p, img):
    S = cfg.SITE
    return (f'<article class="card reveal" data-cat="{p["cat"]}" data-slug="{p["slug"]}" tabindex="0"><div class="cw"><div class="cw-bar"><i></i><i></i><i></i><span>{escape(p["slug"])}.{p["fmt"]}</span></div>'
            f'<div class="thumb"><img src="{img(p)}" alt="{escape(p["name"])}" loading="lazy" width="640" height="360"></div></div>'
            f'<div class="cb"><div class="ct"><span>No. {p["id"]:02d}</span>{f"<span class=badge>{escape(p["badge"])}</span>" if p.get("badge") else ""}<span style="margin-left:auto">{escape(cfg.CATEGORIES[p["cat"]])}</span></div>'
            f'<h3>{escape(p["name"])}</h3><p>{escape(p["tagline"])}</p><div class="cf"><span class="price">{E.money(cfg, p["price"])}</span><s>{E.money(cfg, p["mrp"])}</s>'
            f'<button class="btn btn-sm">{escape(S["labels"]["view"])}</button></div></div></article>')


def site_css(E, cfg):
    b = cfg.BRAND
    return f"""
body{{background-image:radial-gradient(#0B122012 1.2px,transparent 1.2px);background-size:26px 26px}}
.ux{{background:#fff;border:1.5px solid #E3E7EE;border-radius:18px;overflow:hidden;box-shadow:0 40px 80px -40px rgba(11,18,32,.45)}}
.ux-bar{{display:flex;align-items:center;gap:7px;padding:11px 14px;border-bottom:1.5px solid #E3E7EE}}.ux-bar i{{width:11px;height:11px;border-radius:50%;background:#FF6159}}
.ux-bar i:nth-child(2){{background:#FFBD2E}}.ux-bar i:nth-child(3){{background:#28C941}}.ux-bar div{{flex:1;margin-left:10px;background:#F1F4F8;border-radius:8px;padding:4px 12px;font-size:12.5px;color:#7A8496}}
.ux-body{{display:grid;grid-template-columns:150px 1fr;min-height:360px}}.ux-side{{border-right:1.5px solid #E3E7EE;padding:12px;display:grid;gap:4px;align-content:start;font-size:13.5px;font-weight:600;color:#6B7486}}
.ux-side span{{padding:7px 10px;border-radius:8px}}.ux-side .on{{background:var(--pri);color:#fff}}
.ux-main{{padding:14px 16px}}.ux-k{{display:grid;grid-template-columns:1fr 1.4fr;gap:10px;margin-bottom:8px}}.ux-k div{{border:1.5px solid #E3E7EE;border-radius:12px;padding:10px 12px}}
.ux-k small{{display:block;color:#6B7486;font-size:12px}}.ux-k b{{font-family:'{b["display_font"]}';font-size:20px}}
.ux-row{{display:flex;align-items:center;gap:12px;padding:9px 0;border-bottom:1px solid #EEF1F5;font-size:14px;animation:fu .7s both}}
.ux-row:nth-child(3){{animation-delay:.1s}}.ux-row:nth-child(4){{animation-delay:.2s}}.ux-row:nth-child(5){{animation-delay:.3s}}.ux-row:nth-child(6){{animation-delay:.4s}}
.ux-row img{{width:64px;height:36px;object-fit:cover;border-radius:6px}}.ux-row div{{flex:1;min-width:0}}.ux-row b{{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.ux-row small{{color:#6B7486}}.ux-row span{{font-weight:700;color:var(--pri)}}
.card{{border-radius:16px}}.cw{{margin:12px 12px 0;border:1.5px solid #E3E7EE;border-radius:12px;overflow:hidden}}
.cw-bar{{display:flex;align-items:center;gap:5px;padding:7px 10px;background:#F7F9FB;border-bottom:1.5px solid #E3E7EE;font-size:11.5px;color:#7A8496}}
.cw-bar i{{width:8px;height:8px;border-radius:50%;background:#D5DAE2}}.cw-bar span{{margin-left:6px;font-family:ui-monospace,Menlo,monospace}}
.steps>div,.faq details{{border-radius:14px}}
@media(max-width:600px){{.ux-body{{grid-template-columns:1fr}}.ux-side{{display:none}}}}
"""
