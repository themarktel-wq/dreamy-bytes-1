"""Concept: market — Flow Mart, a premium international store of ready-made AI systems.
Deep green-black canvas, one lime signal colour, a pastel accent per shelf. Geist for UI and headlines (tight, confident),
Instrument Serif italic for the one emotional word, Geist Mono for codes. Product mockups are the hero of every visual:
an n8n-style node canvas for automations, a chat widget for agents, paper for playbooks, a real-looking sheet and doc.
The website itself is hand-built in the setup's SITE_EXTRA."""
from html import escape
import re

BG, BG2, PANEL, LINE, TXT, MUTED, LIME, EMER = "#0B1A14", "#0F231B", "#132A21", "#24402F", "#F2F5EF", "#9DB0A5", "#C9F25C", "#0F3D2E"
PAPER, INK, INKM = "#F7F7F3", "#0B1A14", "#5D6B63"
CAT = {"auto": "#C9F25C", "agents": "#8FD3FF", "growth": "#FFB86B", "ops": "#C9B8FF"}
NODE = {"trigger": "Trigger", "ai": "AI step", "action": "Action", "check": "Review", "data": "Data"}
G = "'Geist','Inter',system-ui,sans-serif"
SERIF = "'Instrument Serif',Georgia,serif"
MONO = "'Geist Mono',ui-monospace,monospace"
SH = "0 1px 0 rgba(255,255,255,.04) inset,0 40px 80px -40px rgba(0,0,0,.75)"
SHL = "0 1px 0 rgba(11,26,20,.04),0 30px 60px -30px rgba(11,26,20,.35)"


def mark(size, on="dark"):
    r, s = (LIME, INK) if on == "dark" else (EMER, LIME)
    return (f'<svg viewBox="0 0 64 64" width="{size}" height="{size}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" style="flex:none;display:block">'
            f'<rect width="64" height="64" rx="16" fill="{r}"/><path d="M17 22h8c8 0 8 20 16 20h6" fill="none" stroke="{s}" stroke-width="5.2" stroke-linecap="round"/>'
            f'<circle cx="17" cy="22" r="6" fill="{s}"/><circle cx="47" cy="42" r="6" fill="{s}"/></svg>')


def wm(px, color=TXT, on="dark"):
    return (f'<span style="display:inline-flex;align-items:center;gap:{px*0.32:.0f}px;color:{color};font-family:{G};font-weight:600;font-size:{px}px;letter-spacing:-.045em;line-height:1">'
            f'{mark(int(px*1.12), on)}<span>flowmart</span></span>')


def serif(text, color=LIME):
    """[[word]] → Instrument Serif italic accent."""
    return re.sub(r"\[\[(.+?)\]\]", lambda m: f'<span style="font-family:{SERIF};font-style:italic;font-weight:400;letter-spacing:-.01em;color:{color}">{m.group(1)}</span>', escape(text))


def grid_bg(op=.06):
    return (f'<div style="position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,{op}) 1.2px,transparent 1.4px);background-size:28px 28px"></div>')


# ---------------------------------------------------------------- mockups
ICON = {
    "trigger": '<path d="M13 3 5 14h6l-1 7 8-11h-6z" fill="currentColor"/>',
    "ai": '<path d="M12 3l1.8 4.6L18.5 9l-4.7 1.6L12 15l-1.8-4.4L5.5 9l4.7-1.4z M18 15l.9 2.1 2.1.9-2.1.9-.9 2.1-.9-2.1-2.1-.9 2.1-.9z" fill="currentColor"/>',
    "action": '<path d="M4 12h12M12 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
    "check": '<path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>',
    "data": '<ellipse cx="12" cy="6" rx="7" ry="3" fill="none" stroke="currentColor" stroke-width="2"/><path d="M5 6v12c0 1.7 3.1 3 7 3s7-1.3 7-3V6M5 12c0 1.7 3.1 3 7 3s7-1.3 7-3" fill="none" stroke="currentColor" stroke-width="2"/>',
}


def mock_canvas(p, cfg, acc, w=600):
    nodes = p["flow"]
    n = len(nodes)
    gap = (w - 60) / n
    xs = [30 + gap * i + gap / 2 for i in range(n)]
    y = 150
    paths = "".join(f'<path d="M{xs[i]+40:.0f} {y} C {xs[i]+gap/2:.0f} {y}, {xs[i+1]-gap/2:.0f} {y}, {xs[i+1]-40:.0f} {y}" stroke="{acc if nodes[i+1][0] == "ai" or nodes[i][0] == "ai" else "#5E7268"}" stroke-width="2.4" fill="none"/>'
                    f'<circle cx="{xs[i]+40:.0f}" cy="{y}" r="4" fill="#5E7268"/>' for i in range(n - 1))
    boxes = ""
    for i, (k, t) in enumerate(nodes):
        hot = k == "ai"
        boxes += (f'<div style="position:absolute;left:{xs[i]-40:.0f}px;top:{y-40}px;width:80px;height:80px;border-radius:18px;background:{"#17352A" if hot else "#F3F6F0"};'
                  f'border:2px solid {acc if hot else "#DCE4DD"};display:grid;place-items:center;box-shadow:{"0 0 0 6px " + acc + "22," if hot else ""}0 14px 26px -14px rgba(0,0,0,.7);color:{acc if hot else INK}">'
                  f'<svg viewBox="0 0 24 24" width="32" height="32">{ICON.get(k, ICON["action"])}</svg></div>'
                  f'<div style="position:absolute;left:{xs[i]-(gap-14)/2:.0f}px;top:{y+50}px;width:{gap-14:.0f}px;text-align:center;font-family:{G}">'
                  f'<div style="font-family:{MONO};font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:{acc if hot else MUTED}">{NODE.get(k, k)}</div>'
                  f'<div style="font-size:12.5px;font-weight:500;color:{TXT};line-height:1.3;margin-top:4px">{escape(t)}</div></div>')
    return (f'<div style="position:relative;width:{w}px;height:330px;border-radius:18px;background:{BG2};border:1px solid {LINE};overflow:hidden;box-shadow:{SH}">'
            f'{grid_bg(.07)}'
            f'<div style="position:absolute;left:0;right:0;top:0;height:46px;display:flex;align-items:center;gap:10px;padding:0 16px;border-bottom:1px solid {LINE};background:rgba(11,26,20,.7);font-family:{MONO};font-size:12px;color:{MUTED}">'
            f'<span style="width:9px;height:9px;border-radius:50%;background:#3A5246"></span><span style="width:9px;height:9px;border-radius:50%;background:#3A5246"></span>'
            f'<span style="margin-left:6px;color:{TXT}">{escape(p["slug"])}.json</span>'
            f'<span style="margin-left:auto;display:inline-flex;align-items:center;gap:7px">n8n-ready<span style="width:30px;height:16px;border-radius:9px;background:{acc};position:relative"><i style="position:absolute;right:2px;top:2px;width:12px;height:12px;border-radius:50%;background:{INK}"></i></span></span></div>'
            f'<svg style="position:absolute;inset:0" width="{w}" height="330">{paths}</svg>{boxes}'
            f'<div style="position:absolute;left:16px;bottom:14px;font-family:{MONO};font-size:11px;color:#6F8479">{sum(1 for x in (getattr(cfg, "WF_FILES", {}).get(p["slug"]) or {}).get("nodes", []) if not x["type"].endswith("stickyNote")) or n + 3} nodes · importable JSON · setup notes on canvas</div></div>')


def mock_chat(p, cfg, acc):
    q, a = p.get("chat", ("Hi! Can you help?", "Of course — what do you need?"))
    bub = lambda t, me: (f'<div style="align-self:{"flex-end" if me else "flex-start"};max-width:82%;background:{INK if me else "#EEF2EC"};color:{"#fff" if me else INK};border-radius:14px;'
                         f'{"border-bottom-right-radius:4px" if me else "border-bottom-left-radius:4px"};padding:10px 13px;font-family:{G};font-size:13px;line-height:1.42">{escape(t)}</div>')
    return (f'<div style="position:relative;width:400px">'
            f'<div style="width:380px;background:#FBFCFA;border-radius:20px;overflow:hidden;box-shadow:{SH};font-family:{G}">'
            f'<div style="background:{INK};color:#fff;padding:16px 18px;display:flex;align-items:center;gap:12px">{mark(34, "dark")}'
            f'<div><div style="font-size:14.5px;font-weight:600">{escape(p.get("chat_name", "Assistant"))}</div><div style="font-size:11.5px;color:{acc}">● AI agent · replies instantly</div></div></div>'
            f'<div style="padding:18px 16px 12px;display:flex;flex-direction:column;gap:10px;min-height:200px">{bub(q, False)}{bub(a, True)}'
            f'<div style="align-self:flex-start;display:flex;gap:6px;flex-wrap:wrap;margin-top:4px">'
            + "".join(f'<span style="border:1px solid #D8E0D9;border-radius:999px;padding:5px 10px;font-size:11.5px;color:{INKM}">{escape(s)}</span>' for s in p.get("chips", ["Talk to a person", "See pricing"]))
            + f'</div></div><div style="border-top:1px solid #E6ECE6;padding:12px 14px;display:flex;gap:10px;align-items:center"><span style="flex:1;font-size:12.5px;color:#93A099">Type a message…</span>'
            f'<span style="width:30px;height:30px;border-radius:10px;background:{acc};display:grid;place-items:center"><svg viewBox="0 0 24 24" width="16" height="16"><path d="M4 12h13M12 6l6 6-6 6" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/></svg></span></div></div>'
            f'<div style="position:absolute;right:-6px;bottom:-26px;background:{BG2};border:1px solid {LINE};border-radius:12px;padding:9px 12px;font-family:{MONO};font-size:11px;color:{MUTED};box-shadow:{SH}">'
            f'<span style="color:{acc}">{escape(p.get("endpoint", "POST /webhook/" + p["slug"][:20]).split(" ")[0])}</span> {escape(p.get("endpoint", "POST /webhook/" + p["slug"][:20]).split(" ", 1)[1])}</div></div>')


def mock_pdf(p, cfg, acc):
    sec = "".join(f'<div style="display:flex;gap:10px;align-items:flex-start;padding:9px 0;border-top:1px solid #E4E9E4">'
                  f'<span style="font-family:{MONO};font-size:10px;color:{INKM};width:18px;padding-top:2px">{j+1:02d}</span>'
                  f'<div style="flex:1"><div style="font-size:12px;font-weight:600;color:{INK};line-height:1.3">{escape(t)}</div>'
                  f'<div style="height:5px;border-radius:3px;background:#E6EBE6;margin-top:6px;width:{w}%"></div></div></div>'
                  for j, (t, w) in enumerate(zip(p.get("toc", [s[:46] for s in p["steps"][:4]]), (86, 70, 92, 64, 80))))
    back = (f'<div style="position:absolute;left:96px;top:0;width:290px;height:380px;background:{EMER};border-radius:8px;transform:rotate(6deg);box-shadow:{SH};padding:26px;box-sizing:border-box;font-family:{MONO}">'
            f'<div style="font-size:10px;letter-spacing:.14em;color:{acc}">PROMPT</div><div style="margin-top:10px;font-size:10.5px;line-height:1.65;color:#DDE7DF">{escape(p["prompt"][:170])}…</div></div>')
    front = (f'<div style="position:absolute;left:0;top:20px;width:300px;height:396px;background:#FBFCFA;border-radius:8px;transform:rotate(-3deg);box-shadow:{SH};padding:24px 24px 18px;box-sizing:border-box;font-family:{G}">'
             f'<div style="display:flex;justify-content:space-between;align-items:center">{wm(13, INK, "light")}<span style="font-family:{MONO};font-size:9px;color:{INKM}">FM-{p["id"]:02d}</span></div>'
             f'<div style="height:4px;width:36px;border-radius:2px;background:{acc};margin:20px 0 12px"></div>'
             f'<div style="font-size:23px;font-weight:600;letter-spacing:-.03em;line-height:1.08;color:{INK}">{escape(p["name"])}</div>'
             f'<div style="font-size:11px;color:{INKM};margin:8px 0 12px;line-height:1.45">{escape(p["tagline"])}</div>{sec}</div>')
    return f'<div style="position:relative;width:400px;height:430px">{back}{front}</div>'


def mock_xlsx(p, cfg, acc):
    cols = p.get("mock_cols", ["Item", "Value", "Rate", "Result"])
    rows = p.get("mock_rows", [])
    head = "".join(f'<div style="background:#EEF2EC;font-size:11px;font-weight:600;color:{INKM};padding:9px 10px">{escape(c)}</div>' for c in cols)
    body = ""
    for r in rows:
        for j, v in enumerate(r):
            if j == len(r) - 1:
                hot = v in ("SCALE", "KEEP", "HIGH", "WIN", "Yes")
                bad = v in ("KILL", "CANCEL", "LOW")
                body += (f'<div style="padding:7px 10px;border-top:1px solid #E8EDE8"><span style="display:inline-block;border-radius:6px;padding:3px 8px;font-size:10px;font-weight:700;letter-spacing:.03em;'
                         f'background:{acc if hot else ("#FBE3DE" if bad else "#EEF2EC")};color:{INK if hot else ("#A3321F" if bad else INKM)}">{escape(v)}</span></div>')
            else:
                body += f'<div style="padding:9px 10px;font-size:11.5px;color:{INK};border-top:1px solid #E8EDE8">{escape(v)}</div>'
    tabs = "".join(f'<span style="padding:5px 10px;border-radius:6px;{"background:#fff;color:" + INK + ";box-shadow:0 1px 2px rgba(0,0,0,.08)" if i == 0 else ""}">{escape(t)}</span>' for i, t in enumerate(p.get("mock_tabs", ["Sheet"])))
    return (f'<div style="width:500px;background:#FBFCFA;border-radius:14px;overflow:hidden;transform:rotate(-2deg);box-shadow:{SH};font-family:{G}">'
            f'<div style="padding:13px 15px;display:flex;gap:9px;align-items:center;font-size:13px;font-weight:600;color:{INK};border-bottom:1px solid #E8EDE8">'
            f'<span style="width:12px;height:12px;border-radius:3px;background:#1F7A4D"></span>{escape(p["name"])}.xlsx<span style="margin-left:auto;font-family:{MONO};font-size:10px;color:{INKM}">fx live formulas</span></div>'
            f'<div style="display:grid;grid-template-columns:1.7fr repeat({len(cols)-1},1fr)">{head}{body}</div>'
            f'<div style="display:flex;gap:6px;padding:9px 12px;background:#EEF2EC;font-size:10.5px;color:{INKM};font-weight:500">{tabs}</div></div>')


def mock_docx(p, cfg, acc):
    items = "".join(f'<div style="display:flex;gap:10px;align-items:flex-start;margin:10px 0"><span style="font-family:{MONO};font-size:10px;color:{INKM};width:18px">{i:02d}</span>'
                    f'<div style="flex:1"><div style="height:7px;border-radius:4px;background:#CFD8D1;width:{w}%"></div><div style="height:6px;border-radius:4px;background:#E6EBE6;width:{w-20}%;margin-top:6px"></div></div></div>'
                    for i, w in zip(range(1, 7), (88, 74, 92, 68, 84, 78)))
    return (f'<div style="position:relative;width:390px;height:430px"><div style="position:absolute;left:70px;top:0;width:290px;height:380px;background:#DDE5DE;border-radius:8px;transform:rotate(6deg);box-shadow:{SH}"></div>'
            f'<div style="position:absolute;left:0;top:20px;width:304px;height:400px;background:#FBFCFA;border-radius:8px;transform:rotate(-3deg);box-shadow:{SH};padding:24px;box-sizing:border-box;font-family:{G}">'
            f'<div style="display:flex;justify-content:space-between;align-items:center">{wm(13, INK, "light")}<span style="font-family:{MONO};font-size:9px;color:{INKM}">.DOCX</span></div>'
            f'<div style="height:4px;width:36px;border-radius:2px;background:{acc};margin:20px 0 12px"></div>'
            f'<div style="font-size:23px;font-weight:600;letter-spacing:-.03em;line-height:1.08;color:{INK}">{escape(p["name"])}</div>{items}</div></div>')


FMTL = {"zip": "n8n workflow + guide", "pdf": "PDF playbook", "xlsx": "Excel / Sheets", "docx": "Word / Docs"}


def mockup(p, cfg):
    acc = CAT[p["cat"]]
    if p["cat"] == "auto":
        return mock_canvas(p, cfg, acc), "canvas"
    if p["cat"] == "agents":
        return mock_chat(p, cfg, acc), "chat"
    return {"pdf": mock_pdf, "xlsx": mock_xlsx, "docx": mock_docx}[p["fmt"]](p, cfg, acc), p["fmt"]


# ---------------------------------------------------------------- covers (1280×720)
def cover(E, cfg, p):
    acc = CAT[p["cat"]]
    n = len(p["name"])
    fs = 66 if n < 20 else (58 if n < 27 else 50)
    mock, kind = mockup(p, cfg)
    zoom = {"canvas": 1.0, "chat": 1.08, "xlsx": 1.0, "pdf": 1.05, "docx": 1.05}[kind]
    chips = "".join(f'<span style="border:1px solid {LINE};border-radius:999px;padding:8px 14px;font-size:15px;color:{MUTED}">{escape(c)}</span>' for c in p.get("chips_cover", [FMTL[p["fmt"]]]))
    return (f'{grid_bg(.045)}<div style="position:absolute;right:-180px;top:-120px;width:820px;height:820px;border-radius:50%;background:radial-gradient(circle,{acc}26,transparent 62%)"></div>'
            f'<div style="position:absolute;inset:0;padding:52px 58px;display:flex;gap:28px;font-family:{G}">'
            f'<div style="flex:1;display:flex;flex-direction:column;min-width:0;max-width:520px">'
            f'<div style="display:flex;align-items:center;justify-content:space-between">{wm(30)}<span style="font-family:{MONO};font-size:14px;color:{MUTED}">FM-{p["id"]:02d}</span></div>'
            f'<div style="display:flex;align-items:center;gap:10px;margin-top:62px;font-family:{MONO};font-size:14px;letter-spacing:.14em;text-transform:uppercase;color:{acc}">'
            f'<i style="width:9px;height:9px;border-radius:50%;background:{acc}"></i>{escape(cfg.CATEGORIES[p["cat"]])}</div>'
            f'<div style="font-size:{fs}px;font-weight:600;line-height:1.02;letter-spacing:-.045em;color:{TXT};margin-top:16px">{escape(p["name"])}</div>'
            f'<div style="font-size:22px;line-height:1.45;color:{MUTED};margin-top:18px">{escape(p["tagline"])}</div>'
            f'<div style="margin-top:auto;display:flex;align-items:center;gap:10px;flex-wrap:wrap">'
            f'<span style="background:{LIME};color:{INK};border-radius:999px;padding:9px 18px;font-size:24px;font-weight:600;letter-spacing:-.02em">{E.money(cfg, p["price"])}</span>{chips}</div></div>'
            f'<div style="flex:1.1;display:flex;align-items:center;justify-content:center"><div style="zoom:{zoom}">{mock}</div></div></div>'), BG


# ---------------------------------------------------------------- banners
def banner(E, cfg, key, w, h, fan_src):
    b = cfg.BRAND
    wide = w > h * 1.4
    glow = f'<div style="position:absolute;right:-10%;top:-40%;width:{int(max(w, h)*0.8)}px;height:{int(max(w, h)*0.8)}px;border-radius:50%;background:radial-gradient(circle,{LIME}22,transparent 60%)"></div>'
    if wide:
        u = min(h, w * 0.4)
        cw = int(min(w * 0.25, h * 0.78 / 0.95 * 0.95))
        fan = "".join(f'<img src="{s}" style="position:absolute;width:{cw}px;left:{[0, .42, .2][i]*cw:.0f}px;top:{[0, .2, .42][i]*cw:.0f}px;transform:rotate({[-5, 4, -1][i]}deg);border-radius:12px;box-shadow:{SH};border:1px solid {LINE}">' for i, s in enumerate(fan_src))
        thin = h < w * 0.3
        body = (f'<div style="position:absolute;inset:0;display:flex;align-items:center;padding:0 {int(w*0.055)}px;font-family:{G}"><div style="width:{56 if thin else 50}%">'
                f'{wm(int(u*(0.1 if thin else 0.11)))}<div style="font-size:{int(u*(0.15 if thin else 0.13))}px;font-weight:600;letter-spacing:-.045em;line-height:1.02;color:{TXT};margin-top:{int(u*0.07)}px">{serif(b["banner_line"])}</div>'
                f'<div style="font-size:{int(u*0.045)}px;color:{MUTED};margin-top:{int(u*0.04)}px">{escape(b["banner_sub"])}</div></div></div>'
                f'<div style="position:absolute;right:{int(w*0.04)}px;top:{int(h*0.5 - cw*0.36)}px;width:{int(cw*1.45)}px;height:{int(cw*0.9)}px">{fan}</div>')
        return grid_bg(.045) + glow + body, BG
    u = w * 0.62
    cw = int(w * 0.64)
    fan = "".join(f'<img src="{s}" style="position:absolute;width:{cw}px;left:{[0, .34, .14][i]*cw:.0f}px;top:{[0, .3, .6][i]*cw:.0f}px;transform:rotate({[-5, 4, -1][i]}deg);border-radius:14px;box-shadow:{SH};border:1px solid {LINE}">' for i, s in enumerate(fan_src))
    body = (f'<div style="position:absolute;inset:0;padding:{int(h*0.08)}px {int(w*0.08)}px;font-family:{G}">{wm(int(u*0.11))}'
            f'<div style="font-size:{int(u*0.165)}px;font-weight:600;letter-spacing:-.045em;line-height:1.0;color:{TXT};margin-top:{int(u*0.14)}px">{serif(b["banner_line"])}</div>'
            f'<div style="font-size:{int(u*0.052)}px;color:{MUTED};margin-top:{int(u*0.05)}px;line-height:1.4">{escape(b["banner_sub"])}</div></div>'
            f'<div style="position:absolute;left:{int((w - cw*1.34)/2)}px;top:{int(h*0.47)}px;width:{int(cw*1.34)}px;height:{int(cw*1.2)}px">{fan}</div>'
            f'<div style="position:absolute;left:{int(w*0.08)}px;right:{int(w*0.08)}px;bottom:{int(h*0.05)}px;display:flex;justify-content:space-between;align-items:center;border-top:1px solid {LINE};padding-top:22px;font-family:{G};font-size:{int(w*0.03)}px;color:{TXT}">'
            f'<span>{escape(b["domain"])}</span><span style="background:{LIME};color:{INK};border-radius:999px;padding:12px 24px;font-weight:600">Browse 25 systems →</span></div>')
    return grid_bg(.045) + glow + body, BG


# ---------------------------------------------------------------- posts & ads (1080×1350)
def creative(E, cfg, it, cov):
    b = cfg.BRAND
    k = it["kind"]
    light = it.get("light", False)
    bg, fg, mu, ln, card = (PAPER, INK, INKM, "#DCE3DC", "#FFFFFF") if light else (BG, TXT, MUTED, LINE, PANEL)
    acc = CAT.get(it.get("cat"), LIME)
    sacc = EMER if light and acc == LIME else (acc if not light else INK)
    top = (f'<div style="display:flex;align-items:center">{wm(40, fg, "light" if light else "dark")}'
           f'<span style="margin-left:auto;display:inline-flex;align-items:center;gap:10px;font-family:{MONO};font-size:19px;letter-spacing:.14em;text-transform:uppercase;color:{mu}">'
           f'<i style="width:10px;height:10px;border-radius:50%;background:{acc}"></i>{escape(it.get("tag", k))}</span></div>')
    head = f'<div style="font-size:{it.get("size", 104)}px;font-weight:600;line-height:1.0;letter-spacing:-.05em;color:{fg}">{serif(it["head"], sacc)}</div>'
    sub = f'<div style="font-size:30px;line-height:1.45;color:{mu};max-width:880px">{escape(it["sub"])}</div>' if it.get("sub") else ""
    foot = (f'<div style="display:flex;align-items:center;border-top:1px solid {ln};padding-top:22px;font-size:23px;color:{fg}">'
            f'<span>{escape(b["domain"])}</span><span style="margin-left:auto;color:{mu}">{escape(it.get("foot", "Instant download · lifetime access"))}</span></div>')

    def frame(inner):
        deco = "" if light else grid_bg(.04) + f'<div style="position:absolute;right:-300px;top:-260px;width:900px;height:900px;border-radius:50%;background:radial-gradient(circle,{acc}22,transparent 60%)"></div>'
        return (f'{deco}<div style="position:relative;height:100%;box-sizing:border-box;padding:64px 66px 54px;display:flex;flex-direction:column;gap:30px;font-family:{G}">{top}{head}{sub}'
                f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0">{inner}</div>{foot}</div>'), bg

    if k == "canvas":
        p = next(x for x in cfg.PRODUCTS if x["slug"] == it["product"])
        return frame(f'<div style="zoom:1.68;align-self:center">{mock_canvas(p, cfg, acc, 600)}</div>')
    if k == "flow":
        rows = "".join(f'<div style="display:flex;gap:26px;align-items:center;background:{acc if kk == "ai" else card};border:1px solid {acc if kk == "ai" else ln};border-radius:22px;padding:26px 30px">'
                       f'<span style="font-family:{MONO};font-size:22px;color:{INK if kk == "ai" else mu};width:44px">0{i+1}</span>'
                       f'<div><div style="font-family:{MONO};font-size:17px;letter-spacing:.14em;text-transform:uppercase;color:{INK if kk == "ai" else mu}">{NODE.get(kk, kk)}</div>'
                       f'<div style="font-size:34px;font-weight:500;letter-spacing:-.02em;margin-top:4px;color:{INK if kk == "ai" else fg}">{escape(t)}</div></div></div>' for i, (kk, t) in enumerate(it["nodes"]))
        return frame(f'<div style="display:grid;gap:16px;max-width:860px">{rows}</div>')
    if k == "list":
        rows = "".join(f'<div style="display:flex;gap:28px;align-items:baseline;padding:22px 0;border-top:1px solid {ln}">'
                       f'<span style="font-family:{MONO};font-size:24px;color:{sacc};width:56px">{i+1:02d}</span><span style="font-size:36px;font-weight:500;letter-spacing:-.02em;color:{fg}">{escape(x)}</span></div>' for i, x in enumerate(it["items"]))
        return frame(f'<div style="border-bottom:1px solid {ln}">{rows}</div>')
    if k == "files":
        p = next(x for x in cfg.PRODUCTS if x["slug"] == it["product"])
        rows = "".join(f'<div style="display:flex;align-items:center;gap:20px;padding:20px 24px;border-top:1px solid {ln}">'
                       f'<span style="font-family:{MONO};font-size:16px;border-radius:8px;padding:6px 10px;background:{acc if j == 0 else "transparent"};border:1px solid {acc if j == 0 else ln};color:{INK if j == 0 else mu}">{escape(ext)}</span>'
                       f'<span style="font-size:30px;color:{fg};letter-spacing:-.02em">{escape(fn)}</span></div>' for j, (ext, fn) in enumerate(it.get("files") or cfg.FILES[p["slug"]]))
        return frame(f'<div style="background:{card};border:1px solid {ln};border-radius:24px;overflow:hidden"><div style="padding:18px 24px;font-family:{MONO};font-size:18px;color:{mu}">{escape(p["slug"])}.zip</div>{rows}</div>')
    if k == "product":
        p = next(x for x in cfg.PRODUCTS if x["slug"] == it["product"])
        inner = (f'<img src="{cov(p["slug"])}" style="width:100%;border-radius:22px;display:block;border:1px solid {ln};box-shadow:{SH}">'
                 f'<div style="display:flex;align-items:center;gap:20px;margin-top:40px"><div style="font-size:96px;font-weight:600;letter-spacing:-.05em;line-height:1;color:{fg}">{E.money(cfg, p["price"])}</div>'
                 f'<span style="font-size:24px;color:{mu};max-width:260px;line-height:1.3">one-time · instant download</span>'
                 f'<span style="margin-left:auto;background:{LIME};color:{INK};border-radius:999px;padding:22px 34px;font-weight:600;font-size:28px">{escape(it.get("cta", "Get it"))} →</span></div>')
        return frame(inner)
    if k == "offer":
        thumbs = "".join(f'<img src="{cov(p["slug"])}" style="width:100%;border-radius:10px;display:block;border:1px solid {ln}">' for p in cfg.PRODUCTS[:12])
        total = sum(p["price"] for p in cfg.PRODUCTS)
        inner = (f'<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:12px;transform:rotate(-2deg)">{thumbs}</div>'
                 f'<div style="display:flex;align-items:center;gap:22px;margin-top:46px"><div style="font-size:116px;font-weight:600;letter-spacing:-.055em;line-height:1;color:{fg}">{E.money(cfg, cfg.BUNDLE["price"])}</div>'
                 f'<span style="font-size:24px;color:{mu};line-height:1.35">all 25 systems<br>{E.money(cfg, total)} if bought separately</span>'
                 f'<span style="margin-left:auto;background:{LIME};color:{INK};border-radius:999px;padding:22px 34px;font-weight:600;font-size:28px">{escape(it.get("cta", "Get access"))} →</span></div>')
        return frame(inner)
    if k == "shelves":
        rows = "".join(f'<div style="display:flex;align-items:center;gap:22px;padding:24px 0;border-top:1px solid {ln}"><span style="font-family:{MONO};font-size:20px;color:{mu};width:52px">0{i+1}</span>'
                       f'<i style="width:14px;height:14px;border-radius:50%;background:{CAT[c]}"></i><span style="font-size:46px;font-weight:600;letter-spacing:-.04em;color:{fg}">{escape(n)}</span>'
                       f'<span style="margin-left:auto;font-size:23px;color:{mu}">{sum(1 for p in cfg.PRODUCTS if p["cat"] == c)} systems</span></div>' for i, (c, n) in enumerate(cfg.CATEGORIES.items()))
        return frame(f'<div style="border-bottom:1px solid {ln}">{rows}</div>')
    raise ValueError(k)
