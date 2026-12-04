"""Concept: vault — the client's own black/white brand (Digital VAULT.). Near-black canvas, Anton display type,
white "highlighter" blocks, brushed-silver light, white paper mockups that pop off the dark. Calm, premium motion:
line + word reveals, staggered scroll reveals, a slow vault-dial ring behind a crossfading hero slider, count-up stats."""
from html import escape
import re

BG, CARD, CARD2, LINE, MUTED, SOFT = "#0C0F14", "#141921", "#1B212B", "#262E3A", "#8D96A5", "#C9CFD8"
ACC = {"auto": "#7CC4FF", "agents": "#6FE3B4", "content": "#FFB27C", "biz": "#C4B5FF"}
NODE = {"trigger": "TRIGGER", "ai": "AI STEP", "action": "ACTION", "check": "YOU CHECK"}
D = "'Anton','Impact','Arial Narrow',sans-serif"
MONO = "'Space Mono',ui-monospace,monospace"
GRID = ("background-color:#0C0F14;background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),"
        "linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);background-size:64px 64px")


def wm(px, color="#fff", sub=False):
    """The client's wordmark: Digital VAULT. (+ optional 'Unlock Your Potential')."""
    s = f'<span style="display:inline-flex;flex-direction:column;align-items:center;line-height:1;color:{color}">' \
        f'<span style="font-family:{D};font-size:{px}px;letter-spacing:.01em;white-space:nowrap">Digital VAULT.</span>'
    if sub:
        s += f'<span style="font-family:Lexend,Inter,sans-serif;font-size:{px*0.3:.0f}px;margin-top:{px*0.06:.0f}px;letter-spacing:.01em;opacity:.95">Unlock Your Potential</span>'
    return s + "</span>"


def hlw(text, ink=BG):
    """[[x]] → white highlighter block with dark text."""
    return re.sub(r"\[\[(.+?)\]\]", lambda m: f'<span style="background:#fff;color:{ink};padding:0 .12em;box-decoration-break:clone;-webkit-box-decoration-break:clone">{m.group(1)}</span>', escape(text))


def glow():
    return ('<div style="position:absolute;right:-260px;top:-300px;width:900px;height:900px;border-radius:50%;background:radial-gradient(circle,rgba(255,255,255,.13),transparent 62%)"></div>'
            '<div style="position:absolute;left:-200px;bottom:-320px;width:700px;height:700px;border-radius:50%;background:radial-gradient(circle,rgba(160,175,200,.10),transparent 62%)"></div>')


def dial(size, op=.12):
    """Concentric 'vault dial' rings."""
    ticks = "".join(f'<line x1="100" y1="6" x2="100" y2="{14 if i % 5 else 20}" stroke="#fff" stroke-width="{1.4 if i % 5 else 2.4}" transform="rotate({i*6} 100 100)"/>' for i in range(60))
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 200 200" style="opacity:{op}"><circle cx="100" cy="100" r="96" fill="none" stroke="#fff" stroke-width="1.2"/>'
            f'<circle cx="100" cy="100" r="70" fill="none" stroke="#fff" stroke-width="1" stroke-dasharray="3 5"/><circle cx="100" cy="100" r="44" fill="none" stroke="#fff" stroke-width="1.2"/>{ticks}</svg>')


def node(kind, title, acc, fs=14, w=None):
    hot = kind == "ai"
    bg = "#fff" if hot else CARD2
    tc = BG if hot else "#fff"
    lc = BG if hot else acc
    return (f'<div style="background:{bg};border:1.5px solid {"#fff" if hot else LINE};border-radius:{fs*0.8:.0f}px;padding:{fs*0.7:.0f}px {fs*0.9:.0f}px;{f"width:{w}px;" if w else ""}box-sizing:border-box;'
            f'{"box-shadow:0 0 0 6px rgba(255,255,255,.08),0 20px 40px -18px rgba(0,0,0,.7);" if hot else ""}">'
            f'<div style="font-family:{MONO};font-size:{fs*0.68:.0f}px;letter-spacing:.14em;color:{lc};font-weight:700">{NODE.get(kind, kind.upper())}</div>'
            f'<div style="font-family:Inter,sans-serif;font-weight:700;font-size:{fs:.0f}px;color:{tc};margin-top:{fs*0.25:.0f}px;line-height:1.22">{escape(title)}</div></div>')


def flow(nodes, acc, fs=14, gap=16, w=None):
    out = []
    for i, (k, t) in enumerate(nodes):
        if i:
            out.append(f'<div style="width:2px;height:{gap}px;margin:0 auto;background:linear-gradient(#fff,{LINE})"></div>')
        out.append(node(k, t, acc, fs, w))
    return "".join(out)


# ---------------------------------------------------------------- file mockups (white paper on dark — they pop)
def mock_pdf(p, cfg, acc):
    lines = lambda ws, c="#E4E7EC": "".join(f'<div style="height:8px;border-radius:4px;background:{c};margin:11px 0;width:{w}%"></div>' for w in ws)
    back = (f'<div style="position:absolute;left:62px;top:0;width:268px;height:372px;background:{BG};border:1px solid #2B3340;border-radius:8px;transform:rotate(8deg);box-shadow:0 30px 50px -26px rgba(0,0,0,.8);padding:24px 22px;box-sizing:border-box">'
            f'<div style="font-family:{D};font-size:17px;color:#fff">THE PROMPT</div><div style="margin-top:12px;border-left:3px solid {acc};background:{CARD2};padding:10px 12px;font-family:{MONO};font-size:9.5px;line-height:1.55;color:{SOFT}">'
            f'{escape(p["prompt"][:170])}…</div>{lines((88, 72, 94, 66, 80), "#262E3A")}</div>')
    nodes = "".join((f'<div style="width:2px;height:9px;margin:0 auto;background:#C9CFD8"></div>' if j else "")
                    + f'<div style="border-radius:8px;padding:7px 9px;{"background:" + BG + ";color:#fff" if k == "ai" else "background:#F1F3F6;color:" + BG}">'
                      f'<div style="font-family:{MONO};font-size:8px;letter-spacing:.12em;font-weight:700;{"color:" + acc if k == "ai" else "color:#6A7282"}">{NODE.get(k, k.upper())}</div>'
                      f'<div style="font-family:Inter,sans-serif;font-size:10.5px;font-weight:700;margin-top:2px;line-height:1.2">{escape(t)}</div></div>' for j, (k, t) in enumerate(p["flow"]))
    front = (f'<div style="position:absolute;left:0;top:16px;width:272px;height:378px;background:#fff;border-radius:8px;transform:rotate(-4deg);box-shadow:0 44px 70px -24px rgba(0,0,0,.9);overflow:hidden;display:flex;flex-direction:column">'
             f'<div style="background:{BG};padding:16px 18px 14px"><div style="display:flex;align-items:center;justify-content:space-between">{wm(13)}<span style="font-family:{MONO};font-size:8.5px;color:{acc}">DV-{p["id"]:02d}</span></div>'
             f'<div style="font-family:{D};color:#fff;font-size:21px;line-height:1.05;text-transform:uppercase;margin-top:10px">{escape(p["name"])}</div></div>'
             f'<div style="padding:12px 16px;flex:1;display:flex;flex-direction:column"><div style="font-family:{MONO};font-size:8.5px;letter-spacing:.12em;color:#6A7282;margin-bottom:7px">THE WORKFLOW</div>{nodes}'
             f'<div style="margin-top:auto;display:flex;gap:6px">' + "".join(f'<span style="flex:1;height:6px;border-radius:3px;background:{c}"></span>' for c in ("#E4E7EC", "#E4E7EC", acc)) + '</div></div></div>')
    return f'<div style="position:relative;width:350px;height:410px">{back}{front}</div>'


def mock_chat(p, cfg, acc):
    """Phone with a chat: customer asks, AI answers, handoff tag."""
    q, a = p.get("chat", ("Is this available in medium?", "Yes! Medium is in stock — Rs 3,500 with delivery in 3–4 days. Shall I book it?"))
    bub = lambda t, me: (f'<div style="align-self:{"flex-end" if me else "flex-start"};max-width:82%;background:{"#DCF8C6" if me else "#fff"};color:#111;border-radius:12px;'
                         f'{"border-top-right-radius:3px" if me else "border-top-left-radius:3px"};padding:8px 10px;font-size:11.5px;line-height:1.35;box-shadow:0 1px 1px rgba(0,0,0,.12)">{escape(t)}</div>')
    return (f'<div style="width:250px;height:470px;background:#05070A;border-radius:38px;padding:10px;box-sizing:border-box;transform:rotate(-4deg);box-shadow:0 0 0 2px #2B3340,0 50px 80px -24px rgba(0,0,0,.95)">'
            f'<div style="height:100%;border-radius:30px;overflow:hidden;background:#ECE5DD;display:flex;flex-direction:column;font-family:Inter,sans-serif">'
            f'<div style="background:{BG};color:#fff;padding:22px 14px 10px;display:flex;align-items:center;gap:9px"><span style="width:30px;height:30px;border-radius:50%;background:#fff;color:{BG};display:grid;place-items:center;font-family:{D};font-size:12px">DV.</span>'
            f'<div><div style="font-size:12.5px;font-weight:700">{escape(p.get("chat_name", "Your business"))}</div><div style="font-size:9.5px;color:{acc}">AI assistant · online</div></div></div>'
            f'<div style="flex:1;padding:12px 10px;display:flex;flex-direction:column;gap:8px">{bub(q, False)}{bub(a, True)}'
            f'<div style="align-self:center;margin-top:4px;background:rgba(12,15,20,.85);color:#fff;font-size:9.5px;border-radius:999px;padding:4px 10px">✓ {escape(p["flow"][2][1])}</div></div>'
            f'<div style="background:#F6F6F6;padding:8px 10px;display:flex;gap:8px;align-items:center"><span style="flex:1;background:#fff;border-radius:999px;padding:7px 10px;font-size:10px;color:#999">Message</span>'
            f'<span style="width:26px;height:26px;border-radius:50%;background:#25D366"></span></div></div></div>')


def mock_xlsx(p, cfg, acc):
    cols = p.get("mock_cols", ["Item", "Value", "Rate", "Result"])
    rows = p.get("mock_rows", [("Example A", "12", "1.5", "OK"), ("Example B", "4", "3", "HIGH"), ("Example C", "30", "0.8", "OK"), ("Example D", "9", "2", "CHECK"), ("Example E", "15", "1", "OK")])
    head = "".join(f'<div style="background:#EEF1F5;font-size:10.5px;font-weight:700;color:#4A5262;padding:7px 8px">{escape(c)}</div>' for c in cols)
    body = ""
    for r in rows:
        for j, v in enumerate(r):
            if j == len(r) - 1:
                good = v in ("OK", "KEEP", "PAID", "YES")
                body += (f'<div style="padding:5px 8px;border-top:1px solid #EEF0F3"><span style="display:inline-block;border-radius:5px;padding:3px 7px;font-size:9.5px;font-weight:800;'
                         f'background:{"#E3F6EA" if good else BG};color:{"#1D7A3E" if good else "#fff"}">{escape(v)}</span></div>')
            else:
                body += f'<div style="padding:8px;font-size:10.5px;color:#2D333D;border-top:1px solid #EEF0F3">{escape(v)}</div>'
    return (f'<div style="width:410px;background:#fff;border-radius:12px;overflow:hidden;transform:rotate(-3deg);box-shadow:0 44px 70px -24px rgba(0,0,0,.9)">'
            f'<div style="background:{BG};color:#fff;font-size:12px;font-weight:700;padding:10px 12px;display:flex;gap:8px;align-items:center;font-family:Inter,sans-serif">'
            f'<span style="width:9px;height:9px;border-radius:2px;background:#21A366"></span>{escape(p["name"])}.xlsx<span style="margin-left:auto;font-family:{MONO};font-size:9px;color:{acc}">AUTO FORMULAS</span></div>'
            f'<div style="display:grid;grid-template-columns:1.6fr repeat({len(cols)-1},1fr)">{head}{body}</div>'
            f'<div style="display:flex;gap:6px;padding:8px 10px;background:#F6F7F9;font-size:9.5px;color:#6A7282;font-weight:600">'
            + "".join(f'<span style="padding:3px 8px;border-radius:4px;{"background:#fff;color:#111;box-shadow:0 1px 2px rgba(0,0,0,.1)" if i == 0 else ""}">{escape(t)}</span>' for i, t in enumerate(p.get("mock_tabs", ["Sheet", "Summary", "Settings"])))
            + '</div></div>')


def mock_docx(p, cfg, acc):
    lines = "".join(f'<div style="height:7px;border-radius:4px;background:#E4E7EC;margin:9px 0;width:{w}%"></div>' for w in (92, 70, 84, 60))
    items = "".join(f'<div style="display:flex;gap:8px;align-items:flex-start;margin:8px 0"><span style="font-family:{MONO};font-size:9px;font-weight:700;background:{BG};color:#fff;border-radius:4px;padding:2px 5px">{i:02d}</span>'
                    f'<div style="flex:1"><div style="height:7px;border-radius:4px;background:#C9CFD8;width:{w}%"></div><div style="height:6px;border-radius:4px;background:#E4E7EC;width:{w-18}%;margin-top:5px"></div></div></div>'
                    for i, w in zip(range(1, 6), (88, 76, 92, 70, 84)))
    return (f'<div style="position:relative;width:330px;height:400px"><div style="position:absolute;left:46px;top:0;width:270px;height:370px;background:#F1F3F6;border-radius:8px;transform:rotate(7deg);box-shadow:0 30px 50px -26px rgba(0,0,0,.8)"></div>'
            f'<div style="position:absolute;left:0;top:16px;width:282px;height:374px;background:#fff;border-radius:8px;transform:rotate(-3deg);box-shadow:0 44px 70px -24px rgba(0,0,0,.9);padding:24px 22px;box-sizing:border-box">'
            f'<div style="display:flex;justify-content:space-between;align-items:center">{wm(13, BG)}<span style="font-family:{MONO};font-size:9px;color:#6A7282">.DOCX</span></div>'
            f'<div style="font-family:{D};font-size:22px;line-height:1.05;color:{BG};margin:14px 0 4px;text-transform:uppercase">{escape(p["name"])}</div>{lines}{items}</div></div>')


MOCK = {"pdf": mock_pdf, "xlsx": mock_xlsx, "docx": mock_docx, "chat": mock_chat}
FMTL = {"pdf": "PDF blueprint", "xlsx": "Excel workbook", "docx": "Word template"}


# ---------------------------------------------------------------- covers & banners
def cover(E, cfg, p):
    acc = ACC[p["cat"]]
    n = len(p["name"])
    fs = 74 if n < 18 else (64 if n < 25 else 56)
    mock = MOCK["chat" if p["cat"] == "agents" and p["fmt"] == "pdf" else p["fmt"]](p, cfg, acc)
    return (f'<div style="position:absolute;inset:0;{GRID}"></div>{glow()}<div style="position:absolute;right:80px;top:50%;width:640px;height:640px;margin-top:-320px;border-radius:50%;background:radial-gradient(circle,{acc}40,transparent 62%)"></div>'
            f'<div style="position:absolute;right:-150px;top:50%;transform:translateY(-50%)">{dial(720, .08)}</div>'
            f'<div style="position:absolute;inset:0;padding:50px 58px;display:flex;gap:26px;font-family:Inter,sans-serif">'
            f'<div style="flex:1.12;display:flex;flex-direction:column;min-width:0">'
            f'<div style="display:flex;align-items:center;gap:12px">{wm(30)}</div>'
            f'<div style="display:flex;gap:10px;margin-top:34px"><span style="display:inline-flex;align-items:center;gap:8px;border:1.5px solid {LINE};border-radius:999px;padding:7px 15px;font-size:17px;font-weight:600;color:{SOFT}">'
            f'<i style="width:9px;height:9px;border-radius:50%;background:{acc};box-shadow:0 0 10px {acc}"></i>{escape(cfg.CATEGORIES[p["cat"]])}</span>'
            f'<span style="font-family:{MONO};font-size:16px;color:{MUTED};align-self:center">DV-{p["id"]:02d}</span></div>'
            f'<div style="font-family:{D};font-size:{fs}px;line-height:1.02;color:#fff;margin-top:20px;text-transform:uppercase;letter-spacing:.005em">{escape(p["name"])}</div>'
            f'<div style="font-size:23px;line-height:1.38;color:{SOFT};margin-top:14px;max-width:560px">{escape(p["tagline"])}</div>'
            f'<div style="display:flex;flex-direction:column;gap:8px;margin-top:22px">' + "".join(f'<span style="font-size:18.5px;font-weight:600;color:#fff"><b style="color:{acc}">✓</b> {escape(x)}</span>' for x in p["includes"][1:4]) + '</div>'
            f'<div style="margin-top:auto;display:flex;align-items:center;gap:14px"><span style="background:#fff;color:{BG};border-radius:12px;padding:10px 18px;font-family:{D};font-size:30px;letter-spacing:.02em">{E.money(cfg, p["price"])}</span>'
            f'<span style="font-weight:600;font-size:18px;color:{MUTED}">{FMTL[p["fmt"]]} · instant delivery</span></div></div>'
            f'<div style="flex:1;display:flex;align-items:center;justify-content:center"><div style="zoom:{1.32 if p["fmt"] == "xlsx" else (1.22 if p["cat"] == "agents" and p["fmt"] == "pdf" else 1.3)}">{mock}</div></div></div>'), BG


def banner(E, cfg, key, w, h, fan_src):
    b = cfg.BRAND
    wide = w > h * 1.4
    u = min(h, w * 0.42) if wide else w * 0.5
    cw = int(w * 0.25) if wide else int(w * 0.48)
    fan = "".join(f'<img src="{s}" style="position:absolute;width:{cw}px;left:{[0, .4, .16][i]*cw:.0f}px;top:{[0, .2, .44][i]*cw:.0f}px;transform:rotate({[-6, 5, -1][i]}deg);border-radius:14px;border:1px solid #2B3340;box-shadow:0 30px 60px -24px rgba(0,0,0,.9)">' for i, s in enumerate(fan_src))
    head = (f'<div>{wm(int(u*0.15), sub=True)}</div>'
            f'<div style="font-family:{D};font-size:{int(u*0.12)}px;line-height:1.22;color:#fff;margin-top:{int(u*0.08)}px;text-transform:uppercase">{hlw(b["banner_line"])}</div>'
            f'<div style="font-size:{int(u*0.045)}px;color:{SOFT};margin-top:{int(u*0.035)}px">{escape(b["banner_sub"])}</div>')
    if wide:
        body = (f'<div style="position:absolute;inset:0;display:flex;align-items:center;padding:0 {int(w*0.06)}px;font-family:Inter,sans-serif"><div style="width:52%">{head}</div></div>'
                f'<div style="position:absolute;right:{int(w*0.04)}px;top:{int(h*0.5 - cw*0.42)}px;width:{int(cw*1.45)}px;height:{int(cw*0.95)}px">{fan}</div>')
    else:
        u = w * 0.62
        cw = int(w * 0.6)
        head = (f'<div>{wm(int(u*0.17), sub=True)}</div>'
                f'<div style="font-family:{D};font-size:{int(u*0.15)}px;line-height:1.22;color:#fff;margin-top:{int(u*0.1)}px;text-transform:uppercase">{hlw(b["banner_line"])}</div>'
                f'<div style="font-size:{int(u*0.055)}px;color:{SOFT};margin-top:{int(u*0.04)}px">{escape(b["banner_sub"])}</div>')
        fan = "".join(f'<img src="{s}" style="position:absolute;width:{cw}px;left:{[0, .42, .2][i]*cw:.0f}px;top:{[0, .3, .62][i]*cw:.0f}px;transform:rotate({[-6, 5, -1][i]}deg);border-radius:16px;border:1px solid #2B3340;box-shadow:0 30px 60px -24px rgba(0,0,0,.9)">' for i, s in enumerate(fan_src))
        body = (f'<div style="position:absolute;inset:0;padding:{int(h*0.1)}px {int(w*0.08)}px;font-family:Inter,sans-serif;text-align:center">{head}</div>'
                f'<div style="position:absolute;left:{int((w - cw*1.42)/2)}px;top:{int(h*0.5)}px;width:{int(cw*1.42)}px;height:{int(cw*1.2)}px">{fan}</div>'
                f'<div style="position:absolute;left:0;right:0;bottom:{int(h*0.06)}px;text-align:center;font-family:Inter,sans-serif;font-size:{int(w*0.035)}px;color:#fff;font-weight:600">Order on WhatsApp · {escape(b["handle"])}</div>')
    return f'<div style="position:absolute;inset:0;{GRID}"></div>{glow()}<div style="position:absolute;right:-{int(h*0.4)}px;top:-{int(h*0.3)}px">{dial(int(h*1.6), .07)}</div>' + body, BG


# ---------------------------------------------------------------- posts & ads (1080×1350)
def creative(E, cfg, it, cov):
    b = cfg.BRAND
    k = it["kind"]
    acc = ACC.get(it.get("cat", "auto"), "#fff")
    top = (f'<div style="display:flex;align-items:center">{wm(40)}'
           f'<span style="margin-left:auto;font-family:{MONO};font-size:20px;letter-spacing:.08em;color:#fff;border:1.5px solid #3A4350;border-radius:999px;padding:7px 16px;text-transform:uppercase">{escape(it.get("tag", k))}</span></div>')
    head = f'<div style="font-family:{D};font-size:{it.get("size", 104)}px;line-height:1.22;color:#fff;text-transform:uppercase;letter-spacing:.005em">{hlw(it["head"])}</div>'
    sub = f'<div style="font-size:30px;line-height:1.4;color:{SOFT}">{escape(it["sub"])}</div>' if it.get("sub") else ""
    foot = (f'<div style="display:flex;align-items:center;font-size:22px;color:{MUTED};font-weight:600"><span>{escape(b["handle"])}</span>'
            f'<span style="margin-left:auto">{escape(it.get("foot", "Order on WhatsApp · instant delivery"))}</span></div>')

    def frame(inner, zoom=1):
        return (f'<div style="position:absolute;inset:0;{GRID}"></div>{glow()}<div style="position:absolute;right:-300px;bottom:-300px">{dial(900, .07)}</div>'
                f'<div style="position:relative;height:100%;box-sizing:border-box;padding:60px 64px 50px;display:flex;flex-direction:column;gap:30px;font-family:Inter,sans-serif">{top}{head}{sub}'
                f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0"><div style="zoom:{it.get("zoom", zoom)}">{inner}</div></div>{foot}</div>'), BG

    if k == "flow":
        return frame(f'<div style="width:620px;margin:0 auto">{flow(it["nodes"], acc, fs=30, gap=30)}</div>')
    if k == "list":
        rows = "".join(f'<div style="display:flex;gap:22px;align-items:center;padding:20px 0;border-top:{1.5 if i else 0}px solid {LINE}">'
                       f'<span style="font-family:{D};font-size:40px;color:{BG};background:#fff;border-radius:10px;width:62px;text-align:center;line-height:62px">{i+1}</span>'
                       f'<span style="font-size:34px;font-weight:600;color:#fff">{escape(x)}</span></div>' for i, x in enumerate(it["items"]))
        return frame(f'<div style="background:{CARD};border:1.5px solid {LINE};border-radius:28px;padding:16px 36px">{rows}</div>')
    if k == "compare":
        l, r = it["left"], it["right"]
        rows = "".join(f'<div style="display:grid;grid-template-columns:1fr 1fr;border-top:1.5px solid {LINE}"><div style="padding:20px 24px;color:{MUTED};font-size:28px">✕ {escape(a)}</div>'
                       f'<div style="padding:20px 24px;color:{BG};background:#fff;font-weight:700;font-size:28px">✓ {escape(c)}</div></div>' for a, c in it["rows"])
        return frame(f'<div style="border:1.5px solid {LINE};border-radius:26px;overflow:hidden;background:{CARD}"><div style="display:grid;grid-template-columns:1fr 1fr;font-family:{D};font-size:34px;text-transform:uppercase">'
                     f'<div style="padding:20px 24px;color:{MUTED}">{escape(l)}</div><div style="padding:20px 24px;background:#fff;color:{BG}">{escape(r)}</div></div>{rows}</div>')
    if k == "product":
        p = next(x for x in cfg.PRODUCTS if x["slug"] == it["product"])
        inner = (f'<img src="{cov(p["slug"])}" style="width:100%;border-radius:22px;display:block;border:1.5px solid {LINE};box-shadow:0 50px 90px -30px rgba(0,0,0,.9)">'
                 f'<div style="display:flex;align-items:center;gap:20px;margin-top:40px"><div style="font-family:{D};font-size:92px;line-height:1;color:#fff">{E.money(cfg, p["price"])}</div>'
                 f'<s style="font-size:30px;color:{MUTED}">{E.money(cfg, p["mrp"])}</s><span style="margin-left:auto;background:#fff;color:{BG};border-radius:999px;padding:20px 32px;font-weight:800;font-size:28px">{escape(it.get("cta", "Order now"))} →</span></div>')
        return frame(inner)
    if k == "offer":
        names = "".join(f'<span style="border:1.5px solid {LINE};border-radius:999px;padding:7px 14px;font-size:18px;color:{SOFT};background:{CARD}">{escape(p["name"])}</span>' for p in cfg.PRODUCTS)
        inner = (f'<div style="display:flex;flex-wrap:wrap;gap:8px">{names}</div>'
                 f'<div style="display:flex;align-items:center;gap:22px;margin-top:38px"><s style="font-size:32px;color:{MUTED}">{E.money(cfg, cfg.BUNDLE["mrp"])}</s>'
                 f'<div style="font-family:{D};font-size:110px;line-height:1;color:#fff">{E.money(cfg, cfg.BUNDLE["price"])}</div>'
                 f'<span style="margin-left:auto;background:#fff;color:{BG};border-radius:999px;padding:20px 32px;font-weight:800;font-size:28px">{escape(it.get("cta", "Order"))} →</span></div>')
        return frame(inner)
    if k == "brand":
        inner = (f'<div style="text-align:center">{wm(150, sub=True)}<div style="margin:56px auto 0;display:flex;gap:14px;justify-content:center;flex-wrap:wrap">'
                 + "".join(f'<span style="border:1.5px solid {LINE};background:{CARD};border-radius:999px;padding:12px 22px;font-size:26px;color:#fff;font-weight:600"><i style="display:inline-block;width:11px;height:11px;border-radius:50%;background:{ACC[c]};margin-right:10px"></i>{escape(n)}</span>' for c, n in cfg.CATEGORIES.items())
                 + '</div></div>')
        return frame(inner)
    raise ValueError(k)


# ---------------------------------------------------------------- website
def hero(E, cfg, img):
    ps = [next(x for x in cfg.PRODUCTS if x["slug"] == s) for s in cfg.SITE["hero_slides"]]
    sl = "".join(f'<a class="dv-slide{" on" if i == 0 else ""}" href="products/{p["slug"]}.html"><img src="{img(p)}" alt="{escape(p["name"])}" width="640" height="360"{"" if i == 0 else " loading=lazy"}>'
                 f'<span class="dv-cap"><b>{escape(p["name"])}</b><em>{E.money(cfg, p["price"])}</em></span></a>' for i, p in enumerate(ps))
    dots = "".join(f'<button class="dv-dot{" on" if i == 0 else ""}" aria-label="Slide {i+1}"></button>' for i in range(len(ps)))
    return (f'<div class="dv-hero fade d3"><div class="dv-dial" aria-hidden="true">{dial(560, 1)}</div>'
            f'<div class="dv-frame"><div class="dv-track">{sl}</div><div class="dv-dots">{dots}</div></div></div>')


def card(E, cfg, p, img):
    S = cfg.SITE
    return (f'<article class="card reveal" data-cat="{p["cat"]}" data-slug="{p["slug"]}" tabindex="0" style="--acc:{ACC[p["cat"]]}"><a class="dv-link" href="products/{p["slug"]}.html" aria-label="{escape(p["name"])}"></a>'
            f'<div class="thumb"><img src="{img(p)}" alt="{escape(p["name"])} — {escape(p["tagline"])}" loading="lazy" width="640" height="360"></div>'
            f'<div class="cb"><div class="ct"><span class="dv-no">DV-{p["id"]:02d}</span>{f"<span class=badge>{escape(p["badge"])}</span>" if p.get("badge") else ""}'
            f'<span class="dv-cat"><i></i>{escape(cfg.CATEGORIES[p["cat"]])}</span></div>'
            f'<h3>{escape(p["name"])}</h3><p>{escape(p["tagline"])}</p><div class="cf"><span class="price">{E.money(cfg, p["price"])}</span><s>{E.money(cfg, p["mrp"])}</s>'
            f'<span class="btn btn-sm">{escape(S["labels"]["view"])} <b class="arr">→</b></span></div></div></article>')


def site_css(E, cfg):
    return f"""
:root{{--bg:{BG};--card:{CARD};--card2:{CARD2};--line:{LINE};--muted:{MUTED};--soft:{SOFT};--ink:#fff;--paper:{BG}}}
body{{background:{BG};color:#E8EBF0}}
h1,h2,h3{{font-family:{D};font-weight:400;letter-spacing:.005em;text-transform:uppercase;line-height:1.04}}
.card h3{{font-family:Inter,sans-serif;text-transform:none;font-weight:700;letter-spacing:-.02em;font-size:19px;line-height:1.25}}
.bar{{background:#fff;color:{BG};font-weight:500}}.bar .hl{{background:{BG};color:#fff;padding:0 .3em}}.bar a{{color:{BG};font-weight:700}}
.nav{{background:rgba(12,15,20,.78);border-bottom:1px solid {LINE}}}.logo svg{{display:none}}.logo span{{font-family:{D};font-weight:400;font-size:27px;letter-spacing:.01em;color:#fff}}
.nav nav{{color:{MUTED}}}.nav nav a:hover{{color:#fff}}
.btn{{background:#fff;color:{BG};border-radius:12px;font-weight:700;position:relative;overflow:hidden}}.btn.ghost{{background:transparent;color:#fff;border:1.5px solid #3A4350}}.btn.ghost:hover{{border-color:#fff}}
.btn.wa{{background:#25D366;color:#04210F}}.btn .arr{{display:inline-block;transition:transform .3s}}.btn:hover .arr,.card:hover .arr{{transform:translateX(4px)}}
.hero{{padding:78px 0 64px;position:relative;{GRID}}}.hero::before{{content:"";position:absolute;right:-20%;top:-40%;width:80%;height:120%;background:radial-gradient(circle,rgba(255,255,255,.09),transparent 60%);pointer-events:none}}
.hero h1{{font-size:clamp(46px,6.6vw,92px);line-height:1.02;margin:22px 0 20px}}.hero h1 .hl{{background:#fff;color:{BG};padding:0 .12em}}
.hero .lead{{color:{SOFT}}}.hero .lead .hl{{background:none;color:#fff;font-weight:600;padding:0}}.trust{{color:{MUTED}}}
.pill{{background:{CARD};border-color:{LINE};color:#fff}}.pill b{{background:#fff;color:{BG}}}
.dv-sheen{{background:linear-gradient(100deg,{BG} 40%,#7A8495 50%,{BG} 60%);background-size:250% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:sheen 1.6s 1.1s ease-out both}}
@keyframes sheen{{from{{background-position:100% 0}}to{{background-position:0 0}}}}
.marquee{{background:{CARD};border-color:{LINE}}}.track span{{font-family:{D};font-weight:400;text-transform:uppercase;letter-spacing:.02em;color:{SOFT}}}.track span::before{{color:#fff}}
.eyebrow{{color:{MUTED};font-family:'Space Mono',monospace;font-weight:700}}.head h2{{font-size:clamp(34px,4.6vw,60px)}}.head p{{color:{MUTED}}}
.steps>div{{background:{CARD};border:1px solid {LINE};border-radius:20px;transition:border-color .4s,transform .4s}}.steps>div:hover{{border-color:#4A5462;transform:translateY(-4px)}}
.steps b{{font-family:'Space Mono',monospace;color:#fff;background:{CARD2};border:1px solid {LINE};border-radius:8px;padding:3px 8px;font-size:13px}}.steps h3{{font-size:28px;margin:14px 0 6px}}.steps p{{color:{MUTED}}}
.chip{{background:transparent;border-color:{LINE};color:{SOFT}}}.chip.on,.chip:hover{{background:#fff;border-color:#fff;color:{BG}}}
.card{{background:{CARD};border:1px solid {LINE};border-radius:20px;position:relative;transition:transform .45s cubic-bezier(.2,.8,.2,1),border-color .45s,box-shadow .45s}}
.card:hover{{transform:translateY(-6px);border-color:#465060;box-shadow:0 30px 60px -30px rgba(0,0,0,.9)}}.thumb{{background:{BG}}}
.dv-link{{position:absolute;inset:0;z-index:2;border-radius:inherit}}.card p{{color:{MUTED}}}.ct{{align-items:center}}.dv-no{{font-family:'Space Mono',monospace;color:#fff}}
.ct .badge{{background:#fff;color:{BG}}}.dv-cat{{margin-left:auto;display:inline-flex;align-items:center;gap:6px;color:{MUTED}}}.dv-cat i{{width:7px;height:7px;border-radius:50%;background:var(--acc)}}
.price{{white-space:nowrap;font-family:{D};font-weight:400;letter-spacing:.02em;color:#fff}}.cf s{{color:#5E6776}}.card .btn-sm{{background:{CARD2};color:#fff;border:1px solid {LINE}}}.card:hover .btn-sm{{background:#fff;color:{BG}}}
.dv-stats{{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:{LINE};border:1px solid {LINE};border-radius:20px;overflow:hidden;margin-top:34px}}
.dv-stats>div{{background:{CARD};padding:26px 22px}}.dv-stats b{{display:block;font-family:{D};font-weight:400;font-size:44px;color:#fff;line-height:1}}.dv-stats span{{color:{MUTED};font-size:14px}}
.bundle{{background:{CARD};border:1px solid {LINE};position:relative;overflow:hidden}}.bundle::after{{content:"";position:absolute;right:-180px;top:-180px;width:520px;height:520px;border-radius:50%;border:1px dashed rgba(255,255,255,.14);animation:spin 80s linear infinite;pointer-events:none}}
.bundle h2{{font-size:clamp(36px,4.8vw,62px)}}.bundle p{{color:{SOFT}}}.bundle .pill{{background:{CARD2}!important}}
.pb{{background:#fff!important;color:{BG};position:relative;z-index:1}}.pb .big{{font-family:{D};font-weight:400;letter-spacing:.01em;color:{BG}}}.pb s,.pb p{{color:#5E6776;opacity:1}}
.faq details{{background:{CARD};border-color:{LINE};transition:border-color .3s}}.faq details[open]{{border-color:#4A5462}}.faq summary::after{{color:#fff}}.faq p{{color:{SOFT}}}
footer{{border-color:{LINE}}}.foot p{{color:{MUTED}}}
.dv-hero{{position:relative;display:grid;place-items:center;padding:30px 0}}
.dv-dial{{position:absolute;inset:50% auto auto 50%;width:560px;height:560px;margin:-280px 0 0 -280px;opacity:.16;animation:spin 90s linear infinite;pointer-events:none}}.dv-dial svg{{width:100%;height:100%}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
.dv-frame{{position:relative;width:100%;background:{CARD};border:1px solid {LINE};border-radius:22px;padding:12px;box-shadow:0 50px 100px -40px rgba(0,0,0,.95)}}
.dv-track{{position:relative;aspect-ratio:16/9;border-radius:14px;overflow:hidden}}
.dv-slide{{position:absolute;inset:0;opacity:0;transform:scale(1.04);transition:opacity .9s ease,transform 1.2s cubic-bezier(.2,.8,.2,1)}}.dv-slide.on{{opacity:1;transform:none;z-index:1}}
.dv-slide img{{width:100%;height:100%;object-fit:cover;display:block}}
.dv-cap{{position:absolute;left:10px;right:10px;bottom:10px;display:flex;justify-content:space-between;gap:10px;align-items:center;background:rgba(12,15,20,.82);backdrop-filter:blur(8px);border:1px solid {LINE};color:#fff;border-radius:11px;padding:9px 13px;font-size:14px}}
.dv-cap em{{font-style:normal;font-family:{D};letter-spacing:.03em;font-size:17px}}
.dv-dots{{display:flex;gap:7px;justify-content:center;margin-top:12px}}.dv-dot{{width:8px;height:8px;border-radius:99px;background:#3A4350;padding:0;transition:width .4s,background .4s}}.dv-dot.on{{width:26px;background:#fff}}
.dv-progress{{position:fixed;left:0;top:0;height:2px;width:100%;transform-origin:0 50%;transform:scaleX(0);background:#fff;z-index:100}}
.w{{display:inline-block;opacity:0;transform:translateY(.5em);transition:opacity .6s,transform .6s cubic-bezier(.2,.8,.2,1)}}.w.in{{opacity:1;transform:none}}
.modal{{background:rgba(0,0,0,.7)}}.mb{{background:{CARD};color:#E8EBF0;border:1px solid {LINE}}}
@media(max-width:900px){{.dv-stats{{grid-template-columns:1fr 1fr}}.dv-dial{{width:420px;height:420px;margin:-210px 0 0 -210px}}.hero{{padding-top:48px}}}}
@media (prefers-reduced-motion:reduce){{.w{{opacity:1;transform:none}}.dv-slide{{transition:none}}.dv-dial,.bundle::after{{animation:none}}.dv-sheen{{animation:none;color:{BG};background:none}}}}
"""


def site_js(E, cfg):
    S = cfg.SITE
    stats = "".join(f'<div><b data-n="{n}" data-s="{escape(s)}">{n}{escape(s)}</b><span>{escape(t)}</span></div>' for n, s, t in S["stats"])
    return r"""
(function(){
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const bar = document.createElement('div'); bar.className = 'dv-progress'; document.body.appendChild(bar);
  addEventListener('scroll', () => { const h = document.documentElement; bar.style.transform = 'scaleX(' + (h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight)) + ')'; }, { passive: true });
  const hl = document.querySelector('.hero h1 .hl'); if (hl) hl.innerHTML = '<span class="dv-sheen">' + hl.innerHTML + '</span>';
  // stats band under the how-it-works steps
  const how = document.querySelector('#how'); if (how) { const s = document.createElement('div'); s.className = 'dv-stats reveal'; s.innerHTML = '""" + stats.replace("'", "\\'") + r"""'; how.appendChild(s); }
  // word reveal for section headings
  document.querySelectorAll('.sec h2').forEach(el => { el.innerHTML = el.textContent.trim().split(/\s+/).map((w, i) => '<span class="w" style="transition-delay:' + i * 60 + 'ms">' + w.replace(/[&<>]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;'}[c])) + '</span>').join(' '); });
  const count = el => { const n = +el.dataset.n, s = el.dataset.s, t0 = performance.now(); if (RM) return; const f = t => { const k = Math.min(1, (t - t0) / 1300), e = 1 - Math.pow(1 - k, 3); el.textContent = Math.round(n * e) + s; if (k < 1) requestAnimationFrame(f); }; requestAnimationFrame(f); };
  const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting) return; const t = e.target;
    t.classList.add('in'); t.querySelectorAll('.w').forEach(w => w.classList.add('in')); t.querySelectorAll('[data-n]').forEach(count); io.unobserve(t); }), { threshold: .2 }) : null;
  document.querySelectorAll('.sec h2, .dv-stats').forEach(el => io ? io.observe(el) : (el.classList.add('in'), el.querySelectorAll('.w').forEach(w => w.classList.add('in'))));
  document.querySelectorAll('.steps>div').forEach((el, i) => el.style.transitionDelay = i * 120 + 'ms');
  // hero crossfade slider
  const s = [...document.querySelectorAll('.dv-slide')], d = [...document.querySelectorAll('.dv-dot')]; let k = 0, tm;
  const go = n => { s[k].classList.remove('on'); d[k] && d[k].classList.remove('on'); k = (n + s.length) % s.length; s[k].classList.add('on'); d[k] && d[k].classList.add('on'); };
  const auto = () => { clearInterval(tm); tm = setInterval(() => go(k + 1), 4200); };
  d.forEach((x, i) => x.onclick = () => { go(i); auto(); }); if (s.length > 1 && !RM) auto();
  // cards open their own product page
  const g = document.getElementById('grid'); if (g) g.addEventListener('click', e => { const c = e.target.closest('.card'); if (c) { e.stopImmediatePropagation(); location.href = 'products/' + c.dataset.slug + '.html'; } }, true);
})();
"""
