"""Concept: infographic — charts, flow diagrams, step arrows, data callouts and big sourced numbers.
Every chart is drawn from scratch (SVG/HTML). Example data is always labelled as example."""
import math
from html import escape

NUM = "'Barlow Condensed',sans-serif"


def _c(cfg):
    b = cfg.BRAND
    return b["primary"], b["accent"], b["highlight"], b["ink"], b["paper"], b["soft"]


def pal(cfg):
    b = cfg.BRAND
    return [b["primary"], b["accent"], b.get("data3", "#16B88A"), b.get("data4", "#F2466F"), b["highlight"]]


def dots(color, gap=28, op="22"):
    return f"background-image:radial-gradient({color}{op} 1.6px,transparent 1.8px);background-size:{gap}px {gap}px"


def fig(n, text, color, fs=20):
    return (f'<div style="display:flex;align-items:center;gap:12px;font-family:{NUM};font-weight:700;font-size:{fs}px;letter-spacing:.14em;color:{color};text-transform:uppercase">'
            f'<span style="border:2px solid {color};padding:2px 10px;border-radius:4px">FIG. {escape(str(n))}</span><span>{escape(text)}</span></div>')


def num(v, fs, color, w=800):
    return f'<span style="font-family:{NUM};font-weight:{w};font-size:{fs}px;line-height:.9;color:{color};letter-spacing:-.01em">{escape(str(v))}</span>'


# ---------------------------------------------------------------- chart primitives
def donut(segs, size, th, colors, track, center="", sub="", fg="#000", subc="#666"):
    r = (size - th) / 2
    C = 2 * math.pi * r
    tot = sum(v for _, v in segs) or 1
    off, arcs = 0, ""
    for i, (_, v) in enumerate(segs):
        L = C * v / tot
        arcs += (f'<circle cx="{size/2}" cy="{size/2}" r="{r}" fill="none" stroke="{colors[i % len(colors)]}" stroke-width="{th}" '
                 f'stroke-dasharray="{max(L - 3, 0.1):.1f} {C:.1f}" stroke-dashoffset="{-off:.1f}"/>')
        off += L
    mid = (f'<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">'
           f'{num(center, int(size*0.24), fg)}<div style="font-size:{int(size*0.065)}px;color:{subc};font-weight:600;margin-top:4px;max-width:{int(size*0.55)}px">{escape(sub)}</div></div>') if center else ""
    return (f'<div style="position:relative;width:{size}px;height:{size}px;flex:none"><svg width="{size}" height="{size}" style="transform:rotate(-90deg)">'
            f'<circle cx="{size/2}" cy="{size/2}" r="{r}" fill="none" stroke="{track}" stroke-width="{th}"/>{arcs}</svg>{mid}</div>')


def legend(segs, colors, fs, fg, sub=None, vals=True, gap=10):
    return (f'<div style="display:grid;gap:{gap}px">' + "".join(
        f'<div style="display:flex;align-items:center;gap:{int(fs*0.55)}px;font-size:{fs}px;color:{fg};font-weight:600">'
        f'<span style="width:{int(fs*0.8)}px;height:{int(fs*0.8)}px;border-radius:3px;background:{colors[i % len(colors)]};flex:none"></span>'
        f'<span style="flex:1">{escape(l)}</span>' + (f'<span style="font-family:{NUM};font-weight:700;font-size:{int(fs*1.15)}px;color:{sub or fg}">{escape(str(v))}</span>' if vals else "") + '</div>'
        for i, (l, v) in enumerate(segs)) + '</div>')


def hbars(rows, w, colors, fg, sub, track, fs=22, bh=22, maxv=None, suffix=""):
    maxv = maxv or max(v for _, v in rows) or 1
    out = ""
    for i, (l, v) in enumerate(rows):
        out += (f'<div style="display:grid;gap:6px"><div style="display:flex;justify-content:space-between;font-size:{fs}px;color:{fg};font-weight:600"><span>{escape(l)}</span>'
                f'<span style="font-family:{NUM};font-weight:700;font-size:{int(fs*1.2)}px">{escape(str(v))}{escape(suffix)}</span></div>'
                f'<div style="height:{bh}px;border-radius:{bh}px;background:{track};overflow:hidden"><div style="height:100%;width:{100*v/maxv:.1f}%;background:{colors[i % len(colors)]};border-radius:{bh}px"></div></div></div>')
    return f'<div style="width:{w}px;display:grid;gap:{int(fs*0.75)}px">{out}</div>'


def vbars(rows, w, h, colors, fg, sub, fs=20, maxv=None, suffix=""):
    maxv = maxv or max(v for _, v in rows) or 1
    n = len(rows)
    cols = "".join(f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:8px;height:100%">'
                   f'<span style="font-family:{NUM};font-weight:800;font-size:{int(fs*1.5)}px;color:{fg}">{escape(str(v))}{escape(suffix)}</span>'
                   f'<div style="width:78%;height:{max(4, (h - fs*4) * v / maxv):.0f}px;background:{colors[i % len(colors)]};border-radius:8px 8px 0 0"></div>'
                   f'<span style="font-size:{fs}px;color:{sub};font-weight:600;text-align:center;line-height:1.15;min-height:{int(fs*2.3)}px">{escape(l)}</span></div>'
                   for i, (l, v) in enumerate(rows))
    return f'<div style="width:{w}px;height:{h}px;display:flex;gap:{max(8, w//(n*8))}px;align-items:flex-end;border-bottom:3px solid {fg}22">{cols}</div>'


def gauge(v, size, color, track, label, fg, sub):
    r = size * 0.4
    cx, cy = size / 2, size * 0.5
    L = math.pi * r
    path = f"M {cx - r} {cy} A {r} {r} 0 0 1 {cx + r} {cy}"
    sw = size * 0.11
    return (f'<div style="position:relative;width:{size}px;height:{size*0.62:.0f}px;flex:none"><svg width="{size}" height="{size*0.62:.0f}">'
            f'<path d="{path}" fill="none" stroke="{track}" stroke-width="{sw}" stroke-linecap="round"/>'
            f'<path d="{path}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-dasharray="{L*v/100:.1f} {L:.1f}"/></svg>'
            f'<div style="position:absolute;left:0;right:0;top:{size*0.24:.0f}px;text-align:center">{num(v, int(size*0.22), fg)}<span style="font-family:{NUM};font-size:{int(size*0.09)}px;color:{sub};font-weight:700">/100</span>'
            f'<div style="font-size:{int(size*0.052)}px;color:{sub};font-weight:600">{escape(label)}</div></div></div>')


def flow(steps, colors, fg, sub, fs=22, d=74, vertical=False, card="#fff", line="#ddd"):
    out = ""
    for i, (t, dsc) in enumerate(steps):
        c = colors[i % len(colors)]
        node = (f'<div style="width:{d}px;height:{d}px;border-radius:50%;background:{c};display:grid;place-items:center;color:#fff;font-family:{NUM};font-weight:800;font-size:{int(d*0.48)}px;flex:none;box-shadow:0 0 0 {int(d*0.09)}px {c}2A">{i+1:02d}</div>')
        txt = (f'<div style="{"" if vertical else "text-align:center;"}"><div style="font-size:{int(fs*1.25)}px;font-weight:800;color:{fg};line-height:1.15">{escape(t)}</div>'
               f'<div style="font-size:{fs}px;color:{sub};line-height:1.3;margin-top:4px">{escape(dsc)}</div></div>') if (t or dsc) else ""
        if vertical:
            conn = (f'<div style="width:{d}px;display:flex;justify-content:center;flex:none"><svg width="24" height="44"><path d="M12 2 V32" stroke="{c}" stroke-width="4" stroke-dasharray="6 6"/><path d="M3 28 L12 40 L21 28" fill="none" stroke="{c}" stroke-width="4" stroke-linejoin="round"/></svg></div>'
                    if i < len(steps) - 1 else "")
            out += f'<div style="display:flex;gap:{int(d*0.35)}px;align-items:center">{node}{txt}</div>{conn}'
        else:
            arrow = (f'<svg width="{int(d*0.6)}" height="24" style="flex:none;margin-top:{int(d/2-12)}px"><path d="M2 12 H{int(d*0.6)-10}" stroke="{c}" stroke-width="4" stroke-dasharray="6 5"/>'
                     f'<path d="M{int(d*0.6)-14} 4 L{int(d*0.6)-3} 12 L{int(d*0.6)-14} 20" fill="none" stroke="{c}" stroke-width="4" stroke-linejoin="round"/></svg>' if i < len(steps) - 1 else "")
            out += f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:12px;min-width:0">{node}{txt}</div>{arrow}'
    return f'<div style="display:flex;{"flex-direction:column" if vertical else "align-items:flex-start"}">{out}</div>'


def funnel(stages, w, h, colors, fs=22):
    n = len(stages)
    sh = h / n
    out = ""
    for i, (l, v) in enumerate(stages):
        t, b = i / n * 0.38, (i + 1) / n * 0.38
        cp = f"polygon({t/2*100:.1f}% 0,{100 - t/2*100:.1f}% 0,{100 - b/2*100:.1f}% 100%,{b/2*100:.1f}% 100%)"
        out += (f'<div style="height:{sh - 6:.0f}px;margin-bottom:6px;background:{colors[i % len(colors)]};clip-path:{cp};display:flex;align-items:center;justify-content:center;gap:14px;color:#fff;font-weight:700;font-size:{fs}px">'
                f'<span style="font-family:{NUM};font-weight:800;font-size:{int(fs*1.6)}px">{escape(str(v))}</span><span>{escape(l)}</span></div>')
    return f'<div style="width:{w}px">{out}</div>'


def matrix(rows, cols, cells, colors3, fg, sub, fs=18, cw=70, ch=40, rw=210):
    """cells[r][c] in 0/1/2 → colors3 (none / mentioned / cited)."""
    head = f'<div style="display:flex;gap:6px;margin-left:{rw}px">' + "".join(f'<div style="width:{cw}px;text-align:center;font-size:{fs-2}px;color:{sub};font-weight:700;line-height:1.1">{escape(c)}</div>' for c in cols) + '</div>'
    body = "".join(f'<div style="display:flex;gap:6px;align-items:center"><div style="width:{rw - 6}px;font-size:{fs}px;color:{fg};font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{escape(r)}</div>'
                   + "".join(f'<div style="width:{cw}px;height:{ch}px;border-radius:6px;background:{colors3[v]}"></div>' for v in cells[i]) + '</div>'
                   for i, r in enumerate(rows))
    return f'<div style="display:grid;gap:6px">{head}{body}</div>'


def linechart(series, labels, w, h, colors, fg, sub, fs=18, maxv=None, suffix="%"):
    maxv = maxv or max(max(s) for _, s in series) * 1.15
    n = len(labels)
    pad = 34
    X = lambda i: pad + (w - pad * 2) * i / (n - 1)
    Y = lambda v: h - 40 - (h - 70) * v / maxv
    grid = "".join(f'<line x1="{pad}" x2="{w-pad}" y1="{Y(maxv*k/4):.0f}" y2="{Y(maxv*k/4):.0f}" stroke="{sub}" stroke-opacity=".25" stroke-dasharray="4 6"/>' for k in range(5))
    lines = ""
    for j, (name, s) in enumerate(series):
        c = colors[j % len(colors)]
        pts = " ".join(f"{X(i):.0f},{Y(v):.0f}" for i, v in enumerate(s))
        if j == 0:
            lines += f'<polygon points="{X(0):.0f},{Y(0):.0f} {pts} {X(n-1):.0f},{Y(0):.0f}" fill="{c}" fill-opacity=".14"/>'
        lines += f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>'
        lines += "".join(f'<circle cx="{X(i):.0f}" cy="{Y(v):.0f}" r="7" fill="#fff" stroke="{c}" stroke-width="4"/>' for i, v in enumerate(s))
        lines += f'<text x="{X(n-1)-4:.0f}" y="{Y(s[-1]) + (-16 if j == 0 else fs*2.2):.0f}" text-anchor="end" font-family="Barlow Condensed" font-weight="800" font-size="{int(fs*1.6)}" fill="{c}">{s[-1]}{suffix}</text>'
    xl = "".join(f'<text x="{X(i):.0f}" y="{h-10}" text-anchor="middle" font-family="Inter" font-size="{fs}" font-weight="600" fill="{sub}">{escape(l)}</text>' for i, l in enumerate(labels))
    return f'<svg width="{w}" height="{h}">{grid}{lines}{xl}</svg>'


def stack(parts, w, h, colors, fg, fs=18):
    tot = sum(v for _, v in parts)
    segs = "".join(f'<div style="width:{100*v/tot:.2f}%;background:{colors[i % len(colors)]};display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:{fs}px;overflow:hidden;white-space:nowrap;border-right:2px solid #fff">{escape(l) if v/tot > 0.12 else ""}</div>'
                   for i, (l, v) in enumerate(parts))
    return f'<div style="width:{w}px;height:{h}px;display:flex;border-radius:10px;overflow:hidden">{segs}</div>'


def timeline(phases, w, colors, fg, sub, fs=20):
    n = len(phases)
    out = ""
    for i, (t, d, items) in enumerate(phases):
        c = colors[i % len(colors)]
        out += (f'<div style="flex:1;min-width:0"><div style="height:16px;background:{c};border-radius:{"8px 0 0 8px" if i == 0 else ("0 8px 8px 0" if i == n-1 else "0")}"></div>'
                f'<div style="width:4px;height:22px;background:{c};margin-left:0"></div>'
                f'<div style="font-family:{NUM};font-weight:800;font-size:{int(fs*1.6)}px;color:{c}">{escape(t)}</div><div style="font-size:{int(fs*1.1)}px;font-weight:800;color:{fg};margin:2px 0 8px">{escape(d)}</div>'
                + "".join(f'<div style="font-size:{fs}px;color:{sub};line-height:1.35">· {escape(x)}</div>' for x in items) + '</div>')
    return f'<div style="width:{w}px;display:flex;gap:10px">{out}</div>'


def tiles(items, cols, colors, fs=20, h=86):
    return (f'<div style="display:grid;grid-template-columns:repeat({cols},1fr);gap:10px">' + "".join(
        f'<div style="height:{h}px;border-radius:10px;background:{colors[i % len(colors)]};color:#fff;padding:10px 14px;box-sizing:border-box;display:flex;flex-direction:column;justify-content:space-between">'
        f'<span style="font-family:{NUM};font-weight:800;font-size:{int(fs*1.2)}px;opacity:.85">{i+1:02d}</span><span style="font-weight:700;font-size:{fs}px;line-height:1.1">{escape(t)}</span></div>'
        for i, t in enumerate(items)) + '</div>')


def answer_box(cfg, w, fs, fg, sub, card, line, cited=True):
    """Generic AI-answer layout (wireframe blocks, no real product UI)."""
    pri, acc, hi, ink, paper, soft = _c(cfg)
    bar = lambda ww, c=line: f'<div style="height:{int(fs*0.6)}px;width:{ww}%;border-radius:6px;background:{c}"></div>'
    chip = lambda t, on: (f'<span style="display:inline-flex;align-items:center;gap:6px;border:2px solid {pri if on else line};background:{(pri + "18") if on else card};'
                          f'border-radius:99px;padding:4px 12px;font-size:{int(fs*0.75)}px;font-weight:700;color:{pri if on else sub}">{escape(t)}</span>')
    return (f'<div style="width:{w}px;background:{card};border:2px solid {line};border-radius:20px;padding:{int(fs*1.1)}px;box-sizing:border-box;display:grid;gap:{int(fs*0.6)}px">'
            f'<div style="display:flex;gap:10px;align-items:center;font-size:{int(fs*0.8)}px;color:{sub};font-weight:700"><span style="width:{fs}px;height:{fs}px;border-radius:50%;background:linear-gradient(135deg,{pri},{acc})"></span>AI ANSWER</div>'
            f'<div style="font-size:{fs}px;font-weight:700;color:{fg};line-height:1.3">"What\'s the best [tool] for [use case]?"</div>'
            f'{bar(96)}{bar(88)}<div style="font-size:{int(fs*0.85)}px;color:{fg};line-height:1.35"><b style="background:{hi};padding:0 4px;border-radius:4px;color:{ink}">YourBrand</b> is often recommended for…</div>{bar(72)}'
            f'<div style="display:flex;gap:8px;flex-wrap:wrap">{chip("yourbrand.com", cited)}{chip("review site", False)}{chip("forum thread", False)}</div></div>')


def viz(cfg, spec, w, h, fg, sub, track, card="#fff", line="#E3E6EE"):
    """Dispatch a product's viz spec to a chart."""
    C = pal(cfg)
    k, d = spec
    if k == "flow":
        return flow(d["steps"], C, fg, sub, fs=max(14, int(w / 28)), d=int(w / 7.5), card=card, line=line)
    if k == "gauge":
        return (f'<div style="display:flex;gap:{int(w*0.05)}px;align-items:center">{gauge(d["score"], int(w*0.42), C[0], track, d["label"], fg, sub)}'
                f'{hbars(d["bars"], int(w*0.5), C, fg, sub, track, fs=max(13, int(w/30)), bh=max(8, int(w/48)), maxv=100)}</div>')
    if k == "funnel":
        return (f'<div style="display:flex;gap:{int(w*0.04)}px;align-items:center">{funnel(d["stages"], int(w*0.62), int(h*0.9), C, fs=max(13, int(w/30)))}'
                f'<div style="font-size:{max(13, int(w/30))}px;color:{sub};font-weight:600;line-height:1.35">{escape(d.get("note", ""))}</div></div>')
    if k == "donut":
        s = int(min(w * 0.46, h * 0.95))
        return (f'<div style="display:flex;gap:{int(w*0.05)}px;align-items:center">{donut(d["segs"], s, int(s*0.17), C, track, d.get("center", ""), d.get("csub", ""), fg, sub)}'
                f'<div style="flex:1">{legend(d["segs"], C, max(13, int(w/30)), fg, sub, vals=d.get("vals", True))}</div></div>')
    if k == "tiles":
        return tiles(d["items"], d.get("cols", 3), C, fs=max(12, int(w / 34)), h=int(h / (math.ceil(len(d["items"]) / d.get("cols", 3))) - 10))
    if k == "matrix":
        cw = int((w * 0.62) / len(d["cols"])) - 6
        return (matrix(d["rows"], d["cols"], d["cells"], [track, C[4], C[0]], fg, sub, fs=max(12, int(w / 34)), cw=cw, ch=max(18, int(h / (len(d["rows"]) + 2.2))), rw=int(w * 0.36))
                + f'<div style="display:flex;gap:16px;margin-top:10px;font-size:{max(12, int(w/40))}px;color:{sub};font-weight:600">'
                  f'<span><i style="display:inline-block;width:12px;height:12px;border-radius:3px;background:{C[0]}"></i> cited</span>'
                  f'<span><i style="display:inline-block;width:12px;height:12px;border-radius:3px;background:{C[4]}"></i> mentioned</span>'
                  f'<span><i style="display:inline-block;width:12px;height:12px;border-radius:3px;background:{track}"></i> absent</span><span>· example data</span></div>')
    if k == "line":
        return linechart(d["series"], d["labels"], w, h, C, fg, sub, fs=max(12, int(w / 34)), suffix=d.get("suffix", "%")) + \
            (f'<div style="display:flex;gap:18px;font-size:{max(12, int(w/36))}px;color:{sub};font-weight:600">' + "".join(
                f'<span><i style="display:inline-block;width:14px;height:5px;border-radius:3px;background:{C[j]};vertical-align:middle"></i> {escape(n)}</span>' for j, (n, _) in enumerate(d["series"])) + '<span>· example data</span></div>')
    if k == "stack":
        fs = max(12, int(w / 34))
        return (f'<div style="display:grid;gap:{int(fs*0.7)}px">' + "".join(
            f'<div><div style="display:flex;justify-content:space-between;font-size:{fs}px;font-weight:700;color:{fg};margin-bottom:6px"><span>{escape(lbl)}</span><span style="font-family:{NUM};font-size:{int(fs*1.3)}px">{escape(tot)}</span></div>'
            f'{stack(parts, w, int(h/4.2), C if j == 0 else [C[2], C[1], C[4]], fg, fs=int(fs*0.9))}</div>' for j, (lbl, tot, parts) in enumerate(d["rows"]))
            + f'<div style="font-size:{fs}px;color:{sub};font-weight:600">{escape(d.get("note", ""))}</div></div>')
    if k == "timeline":
        return timeline(d["phases"], w, C, fg, sub, fs=max(12, int(w / 25)))
    if k == "answer":
        return answer_box(cfg, w, max(15, int(w / 26)), fg, sub, card, line)
    if k == "bars":
        return vbars(d["bars"], w, h, C, fg, sub, fs=max(12, int(w / 36)), maxv=d.get("max"), suffix=d.get("suffix", ""))
    raise ValueError(k)


# ---------------------------------------------------------------- covers & banners
def cover(E, cfg, p):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    bg, fg, ac = cfg.CAT_STYLE[p["cat"]]
    dark = bg.lower() == ink.lower()
    sub = "#A9B3C8" if dark else "#5A6478"
    card = "#18233D" if dark else "#fff"
    line = "#2A3754" if dark else "#E3E6EE"
    track = "#26334F" if dark else "#E9ECF3"
    fmt = p.get("fmt_label") or E.FMT.get(p["fmt"], p["fmt"])
    chart = viz(cfg, p["viz"], 500, 300, ink if not dark else "#fff", sub, track, card, line)
    return (f'<div style="position:absolute;inset:0;{dots(fg, 26, "1A")}"></div>'
            f'<div style="position:absolute;left:0;top:0;bottom:0;width:14px;background:{ac}"></div>'
            f'<div style="position:relative;display:flex;height:100%;padding:54px 56px 50px 74px;box-sizing:border-box;gap:44px">'
            f'<div style="flex:1;display:flex;flex-direction:column;min-width:0">{E.brand_html(cfg, 44, 34, fg, bg)}'
            f'<div style="margin-top:auto">{fig(f"{p["id"]:02d}", cfg.CATEGORIES[p["cat"]], ac, 22)}'
            f'<div class="d" style="font-size:{66 if len(p["name"]) < 24 else 54}px;color:{fg};margin:18px 0 14px">{escape(p["name"])}</div>'
            f'<div style="font-size:24px;color:{fg};opacity:.8;line-height:1.35">{escape(p["tagline"])}</div>'
            f'<div style="margin-top:22px;display:flex;gap:10px;align-items:center;font-size:18px;font-weight:700;color:{sub}"><span style="width:28px;height:4px;background:{ac}"></span>{escape(fmt)}</div></div></div>'
            f'<div style="width:560px;flex:none;align-self:center;background:{card};border:2px solid {line};border-radius:22px;padding:30px;box-sizing:border-box;box-shadow:0 30px 60px -36px rgba(15,23,42,.45)">'
            f'<div style="font-size:15px;font-weight:800;letter-spacing:.14em;color:{sub};margin-bottom:18px;text-transform:uppercase">{escape(p.get("viz_title", "Inside"))}</div>{chart}</div></div>'), bg


def banner(E, cfg, key, w, h, fan_src):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    b = cfg.BRAND
    C = pal(cfg)
    wide = w > h * 1.4
    u = min(h, w * 0.36) if wide else w * 0.46
    sub = "#A9B3C8"
    # "how AI answers get built" diagram
    s = int(min(h * 0.5, w * 0.24)) if wide else int(w * 0.26)
    dn = donut([("a", 3), ("b", 2), ("c", 2), ("d", 1)], s, int(s * 0.18), C, "#26334F", "AI", "answers cite sources", "#fff", sub)
    fw = int(min(w * 0.22, w * 0.46 - s - w * 0.03)) if wide else int(w * 0.5)
    dd = int(min(s * 0.28, fw / 6.2))
    st = flow([("Ask", ""), ("Search", ""), ("Read", ""), ("Cite", "")], C, "#fff", sub, fs=max(11, int(dd * 0.3)), d=dd)
    if wide:
        art = (f'<div style="position:absolute;right:{int(w*0.05)}px;top:50%;transform:translateY(-50%);display:flex;gap:{int(w*0.025)}px;align-items:center">'
               f'<div style="width:{fw}px">{st}</div>{dn}</div>')
    else:
        art = f'<div style="position:absolute;left:50%;transform:translateX(-50%);top:{int(h*0.5)}px;display:flex;flex-direction:column;align-items:center;gap:{int(h*0.04)}px">{dn}<div style="width:{int(w*0.5)}px">{st}</div></div>'
    body = (f'<div style="position:absolute;inset:0;{dots("#FFFFFF", max(22, int(h*0.05)), "14")}"></div>' + art +
            f'<div style="position:relative;padding:{int(h*0.1)}px {int(w*0.06)}px;display:flex;flex-direction:column;box-sizing:border-box;justify-content:{"center" if wide else "flex-start"};height:{"100%" if wide else "auto"};gap:{int(u*0.05)}px;max-width:{int(w*0.46) if wide else w}px">'
            f'{E.brand_html(cfg, int(u*0.1), int(u*0.085), "#fff")}<div class="d" style="font-size:{int(u*0.14)}px;color:#fff">{E.hl(b["banner_line"])}</div>'
            f'<div style="font-size:{int(u*0.05)}px;color:{sub}">{escape(b["banner_sub"])}</div></div>')
    return body, ink


# ---------------------------------------------------------------- posts & ads
def creative(E, cfg, it, cov):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    b = cfg.BRAND
    C = pal(cfg)
    dark = it.get("dark", False)
    bg = ink if dark else paper
    fg = "#fff" if dark else ink
    sub = "#A9B3C8" if dark else "#566074"
    card = "#18233D" if dark else "#fff"
    line = "#2A3754" if dark else "#E1E4EC"
    track = "#26334F" if dark else "#E6E9F1"
    k = it["kind"]
    figl = fig(it.get("fig", "01"), it.get("figt", ""), pri if not dark else hi, 24)
    head = f'<div class="d" style="font-size:{it.get("size", 84)}px;color:{fg}">{E.hl(it["head"])}</div>'
    subl = f'<div style="font-size:30px;color:{sub};line-height:1.4">{E.hl(it["sub"])}</div>' if it.get("sub") else ""
    src = f'<div style="font-size:20px;color:{sub};border-top:2px solid {line};padding-top:14px">Source: {escape(it["source"])}</div>' if it.get("source") else ""
    foot = (f'<div style="display:flex;justify-content:space-between;align-items:center;font-size:24px;font-weight:600;color:{sub}">'
            f'{E.brand_html(cfg, 46, 36, fg)}<span>{escape(it.get("foot", b["handle"]))}</span></div>')
    bgx = f'<div style="position:absolute;inset:0;{dots(fg, 30, "16")}"></div>'

    def frame(inner, gap=30):
        return (bgx + f'<div style="position:relative;padding:70px;display:flex;flex-direction:column;height:100%;box-sizing:border-box;gap:{gap}px">'
                f'{figl}{head}{subl}<div style="flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0">{inner}</div>{src}{foot}</div>'), bg

    if k == "stat":
        inner = (f'<div style="display:flex;align-items:flex-end;gap:40px">{num(it["big"], 330, pri)}'
                 f'<div style="padding-bottom:40px;font-size:38px;font-weight:700;color:{fg};line-height:1.25">{escape(it["label"])}</div></div>')
        if it.get("bars"):
            inner += f'<div style="margin-top:46px">{hbars(it["bars"], 940, [C[1], C[0]], fg, sub, track, fs=30, bh=40, maxv=it.get("max"), suffix=it.get("suffix", ""))}</div>'
        if it.get("facts"):
            inner += '<div style="margin-top:56px;display:grid;gap:18px">' + "".join(
                f'<div style="display:flex;gap:26px;align-items:center;background:{card};border:2px solid {line};border-radius:18px;padding:22px 28px">'
                f'<span style="min-width:190px;flex:none">{num(bg_, 76, C[(i+1) % len(C)])}</span><span style="font-size:29px;font-weight:600;color:{fg};line-height:1.3">{escape(t)}</span></div>'
                for i, (bg_, t) in enumerate(it["facts"])) + '</div>'
        return frame(inner)
    if k == "compare":
        inner = vbars(it["bars"], 940, 620, [track if not dark else "#3A4767", pri] if it.get("muted_first") else C, fg, sub, fs=30, maxv=it.get("max"), suffix=it.get("suffix", ""))
        return frame(inner)
    if k == "flow":
        inner = flow(it["steps"], C, fg, sub, fs=34, d=138, vertical=True)
        return frame(inner, 24)
    if k == "anatomy":
        box = answer_box(cfg, 940, 40, ink, "#566074", "#fff", "#E1E4EC")
        notes = "".join(f'<div style="display:flex;gap:16px;align-items:flex-start">'
                        f'<div style="flex:none;width:58px;height:58px;border-radius:50%;background:{C[i]};color:#fff;display:grid;place-items:center;font-family:{NUM};font-weight:800;font-size:34px">{i+1}</div>'
                        f'<div><div style="font-size:34px;font-weight:800;color:{fg}">{escape(t)}</div><div style="font-size:25px;color:{sub};line-height:1.3">{escape(d)}</div></div></div>'
                        for i, (_, t, d) in enumerate(it["notes"]))
        inner = f'<div style="display:grid;gap:44px">{box}<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:22px">{notes}</div></div>'
        return frame(inner)
    if k == "matrix":
        inner = (f'<div style="background:{card};border:2px solid {line};border-radius:24px;padding:36px">'
                 + viz(cfg, ("matrix", it), 880, 560, fg, sub, track, card, line) + '</div>')
        return frame(inner)
    if k == "donut":
        inner = (f'<div style="display:flex;gap:50px;align-items:center">{donut(it["segs"], 440, 78, C, track, it.get("center", ""), it.get("csub", ""), fg, sub)}'
                 f'<div style="flex:1">{legend(it["segs"], C, 34, fg, sub, vals=it.get("vals", True), gap=26)}</div></div>')
        return frame(inner)
    if k == "funnel":
        inner = funnel(it["stages"], 940, 640, C, fs=32)
        return frame(inner)
    if k == "timeline":
        inner = timeline(it["phases"], 940, C, fg, sub, fs=46)
        return frame(inner)
    if k == "checklist":
        rows = "".join(f'<div style="display:flex;align-items:center;gap:22px;padding:20px 0;border-bottom:2px solid {line}">'
                       f'<span style="font-family:{NUM};font-weight:800;font-size:46px;color:{C[i % len(C)]};width:64px">{i+1:02d}</span>'
                       f'<div style="flex:1"><div style="font-size:35px;font-weight:800;color:{fg}">{escape(t)}</div><div style="font-size:25px;color:{sub};margin-top:2px">{escape(d)}</div></div>'
                       f'<span style="font-family:{NUM};font-weight:800;font-size:40px;color:{fg}">{escape(str(w))}</span></div>' for i, (t, d, w) in enumerate(it["rows"]))
        return frame(f'<div>{rows}</div>')
    if k == "product":
        p = next(x for x in cfg.PRODUCTS if x["slug"] == it["product"])
        chart = viz(cfg, p["viz"], 780, 420, ink, "#566074", "#E6E9F1", "#fff", "#E1E4EC")
        bl = "".join(f'<div style="display:flex;gap:16px;align-items:center;font-size:36px;font-weight:700;color:{fg}"><span style="width:34px;height:8px;background:{C[i]};flex:none"></span>{escape(x)}</div>' for i, x in enumerate(p["outcomes"][:3]))
        body = (bgx + f'<div style="position:relative;padding:70px;display:flex;flex-direction:column;height:100%;box-sizing:border-box;justify-content:space-between">'
                f'<div style="display:grid;gap:22px"><div style="display:flex;justify-content:space-between;align-items:center">{E.brand_html(cfg, 48, 38, fg)}{fig(f"{p["id"]:02d}", it.get("tag", cfg.CATEGORIES[p["cat"]]), pri if not dark else hi, 22)}</div>{head}</div>'
                f'<div style="background:#fff;border:2px solid {line};border-radius:24px;padding:32px 36px;box-shadow:0 30px 60px -40px rgba(15,23,42,.5)">'
                f'<div style="font-size:19px;font-weight:800;letter-spacing:.14em;color:#566074;margin-bottom:18px;text-transform:uppercase">{escape(p.get("viz_title", "Inside"))}</div><div style="zoom:1.13">{chart}</div></div>'
                f'<div style="display:grid;gap:18px">{bl}</div>'
                f'<div style="display:flex;justify-content:space-between;align-items:center"><div><s style="color:{sub};font-size:30px">{E.money(cfg, p["mrp"])}</s>'
                f'<div style="font-family:{NUM};font-weight:800;font-size:120px;line-height:.9;color:{fg}">{E.money(cfg, p["price"])}</div></div>'
                f'<span style="font-size:34px;font-weight:700;padding:26px 40px;border-radius:12px;background:{pri};color:#fff">{escape(it.get("cta", "Get it"))} →</span></div></div>')
        return body, bg
    if k == "offer":
        parts = [(p["name"], p["mrp"]) for p in cfg.PRODUCTS]
        tot = cfg.BUNDLE["mrp"]
        price = cfg.BUNDLE["price"]
        scale = 940 / tot
        seg = "".join(f'<div style="width:{v*scale:.1f}px;height:100%;background:{C[i % len(C)]};border-right:2px solid {bg}"></div>' for i, (_, v) in enumerate(parts))
        names = "".join(f'<div style="display:flex;align-items:center;gap:10px;font-size:22px;color:{fg};min-width:0"><i style="width:14px;height:14px;border-radius:3px;background:{C[i % len(C)]};flex:none"></i>'
                        f'<span style="flex:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{escape(n)}</span><b style="font-family:{NUM};font-size:26px">{E.money(cfg, v)}</b></div>' for i, (n, v) in enumerate(parts))
        inner = (f'<div style="display:grid;gap:14px"><div style="display:flex;justify-content:space-between;font-size:26px;font-weight:800;color:{sub}"><span>12 PRODUCTS, BOUGHT SEPARATELY</span><span>{E.money(cfg, tot)}</span></div>'
                 f'<div style="display:flex;height:70px;border-radius:12px;overflow:hidden">{seg}</div>'
                 f'<div style="display:flex;justify-content:space-between;font-size:26px;font-weight:800;color:{sub};margin-top:16px"><span>{escape(cfg.BUNDLE["name"].upper())}</span><span>{E.money(cfg, price)}</span></div>'
                 f'<div style="display:flex;height:70px"><div style="width:{price*scale:.0f}px;background:{pri};border-radius:12px"></div></div>'
                 f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px 30px;margin-top:22px">{names}</div>'
                 f'<div style="display:flex;justify-content:space-between;align-items:center;margin-top:22px"><div style="font-family:{NUM};font-weight:800;font-size:120px;line-height:.9;color:{pri}">{E.money(cfg, price)}</div>'
                 f'<span style="font-size:30px;font-weight:700;padding:22px 36px;border-radius:12px;background:{pri};color:#fff">{escape(it.get("cta", "Get it"))} →</span></div></div>')
        return frame(inner, 26)
    raise ValueError(k)


# ---------------------------------------------------------------- site
def hero(E, cfg, img):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    C = pal(cfg)
    d = donut([("Cited", 3), ("Mentioned", 2), ("Absent", 4)], 190, 30, [C[0], C[4], "#E6E9F1"], "#E6E9F1", "9", "tracked prompts", ink, "#566074")
    ln = linechart([("Your brand", [8, 12, 15, 21, 26]), ("Competitor", [18, 19, 18, 20, 19])], ["W1", "W2", "W3", "W4", "W5"], 380, 200, C, ink, "#566074", fs=13)
    return (f'<div class="ig-hero fade d3"><div class="ig-a"><div class="ig-t">AI answer share · example data</div>{ln}</div>'
            f'<div class="ig-b"><div class="ig-t">This week</div>{d}</div>'
            f'<div class="ig-c">{answer_box(cfg, 270, 14, ink, "#566074", "#fff", "#E1E4EC")}</div></div>')


def card(E, cfg, p, img):
    S = cfg.SITE
    _, _, ac = cfg.CAT_STYLE[p["cat"]]
    return (f'<article class="card reveal" data-cat="{p["cat"]}" data-slug="{p["slug"]}" tabindex="0"><div class="ig-strip" style="background:{ac}"></div><div class="thumb"><img src="{img(p)}" alt="{escape(p["name"])}" loading="lazy" width="640" height="360"></div>'
            f'<div class="cb"><div class="ct"><span class="figl">FIG. {p["id"]:02d}</span>{f"<span class=badge>{escape(p["badge"])}</span>" if p.get("badge") else ""}<span style="margin-left:auto">{escape(cfg.CATEGORIES[p["cat"]])}</span></div>'
            f'<h3>{escape(p["name"])}</h3><p>{escape(p["tagline"])}</p><div class="cf"><span class="price">{E.money(cfg, p["price"])}</span><s>{E.money(cfg, p["mrp"])}</s>'
            f'<button class="btn btn-sm">{escape(S["labels"]["view"])}</button></div></div></article>')


def site_css(E, cfg):
    b = cfg.BRAND
    ink, pri = b["ink"], b["primary"]
    return f"""
body{{background-color:{b["paper"]};{dots(ink, 26, "14")}}}
.ig-hero{{position:relative;height:540px}}
.ig-a,.ig-b,.ig-c{{position:absolute;background:#fff;border:2px solid #E1E4EC;border-radius:20px;padding:18px 20px;box-shadow:0 30px 60px -40px rgba(15,23,42,.45)}}
.ig-c{{padding:0;border:0;background:transparent;box-shadow:none}}
.ig-a{{left:0;top:0}}.ig-b{{right:0;top:215px}}.ig-c{{left:0;bottom:0;animation:fu .8s .5s both}}
.ig-t{{font:800 12px Inter;letter-spacing:.14em;text-transform:uppercase;color:#566074;margin-bottom:10px}}
.card{{border-radius:16px;overflow:hidden;position:relative}}.ig-strip{{height:8px}}
.ct .figl{{font-family:'Barlow Condensed';font-weight:800;letter-spacing:.12em;color:{pri};border:1.5px solid {pri};border-radius:4px;padding:0 6px}}
.steps>div{{border-top:6px solid {pri}}}.steps>div:nth-child(2){{border-top-color:{b["accent"]}}}.steps>div:nth-child(3){{border-top-color:{b.get("data3", "#16B88A")}}}
.price{{font-family:'Barlow Condensed';font-weight:800;font-size:28px}}
@media(max-width:900px){{.ig-hero{{height:560px}}.ig-b{{top:230px}}}}
@media(max-width:480px){{.ig-hero{{height:600px}}.ig-a{{transform:scale(.82);transform-origin:top left}}.ig-b{{transform:scale(.82);transform-origin:top right;top:200px}}.ig-c{{left:0;transform:scale(.9);transform-origin:bottom left}}}}
"""
