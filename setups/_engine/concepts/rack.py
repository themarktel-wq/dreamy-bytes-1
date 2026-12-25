"""Concept: rack — Automora. Industrial-design hardware: brushed-aluminium faceplates, corner screws, engraved labels,
toggle switches, LEDs and a dark display that shows each workflow as silkscreened nodes. One signal colour (switch red),
one status colour (LED green) and a "patch cable" colour per department. IBM Plex Sans + Plex Mono.
The website is hand-built in the setup's SITE_EXTRA."""
from html import escape
import re

ALU, ALU2, INSET, INK, MUT, LINE = "#ECEAE5", "#DEDAD2", "#D3CFC6", "#17171A", "#6B6862", "#CFCAC0"
RED, GREEN, SCREEN, PHOS = "#E4412E", "#2EB872", "#141517", "#EDEAE3"
DEPT = {"sales": "#E4412E", "mkt": "#F2A516", "support": "#3B7BF6", "ops": "#2EB872", "admin": "#7C5CE0"}
F = "'IBM Plex Sans',system-ui,sans-serif"
M = "'IBM Plex Mono',ui-monospace,monospace"
BRUSH = ("background-color:#E9E7E1;background-image:repeating-linear-gradient(90deg,rgba(255,255,255,.22) 0 1px,transparent 1px 3px),"
         "linear-gradient(180deg,#F1EFEA 0%,#E4E1DA 100%)")
NODE = {"trigger": "TRIGGER", "ai": "AI STEP", "action": "ACTION", "check": "REVIEW", "data": "DATA"}


def mark(size, light=False):
    """Rotary-knob mark: dark rounded square, aluminium knob with ticks, red pointer."""
    bg, knob = ("#ECEAE5", "#17171A") if light else ("#17171A", "#ECEAE5")
    ticks = "".join(f'<line x1="32" y1="9.5" x2="32" y2="12.5" stroke="{knob}" stroke-width="1.6" stroke-linecap="round" transform="rotate({a} 32 32)" opacity="{.9 if a in (-135, 135) else .55}"/>'
                    for a in range(-135, 136, 30))
    return (f'<svg viewBox="0 0 64 64" width="{size}" height="{size}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" style="flex:none;display:block">'
            f'<rect width="64" height="64" rx="15" fill="{bg}"/>{ticks}<circle cx="32" cy="32" r="15.5" fill="{knob}"/>'
            f'<line x1="32" y1="32" x2="42.2" y2="21.8" stroke="{RED}" stroke-width="4.2" stroke-linecap="round"/><circle cx="32" cy="32" r="2.6" fill="{bg}"/></svg>')


def wm(px, color=INK, light=False):
    return (f'<span style="display:inline-flex;align-items:center;gap:{px*0.34:.0f}px;font-family:{F};font-weight:600;font-size:{px}px;letter-spacing:-.035em;color:{color};line-height:1">'
            f'{mark(int(px*1.18), light)}<span>automora</span></span>')


def red(text, color=RED):
    return re.sub(r"\[\[(.+?)\]\]", lambda m: f'<span style="color:{color}">{m.group(1)}</span>', escape(text))


def screw(x, y, s=18, rot=30):
    return (f'<span style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:50%;'
            f'background:radial-gradient(circle at 35% 30%,#FBFAF7,#B9B3A8 70%,#9E978B);box-shadow:inset 0 -1px 1px rgba(0,0,0,.25),0 1px 0 rgba(255,255,255,.8)">'
            f'<i style="position:absolute;left:18%;right:18%;top:50%;height:{max(1.5, s*0.1):.1f}px;margin-top:-1px;background:#7E776C;transform:rotate({rot}deg);border-radius:2px"></i></span>')


def toggle(on=True, w=64):
    h = int(w * 0.53)
    k = h - 8
    return (f'<span style="position:relative;display:inline-block;width:{w}px;height:{h}px;border-radius:{h}px;background:{RED if on else "#3A3A3F"};'
            f'box-shadow:inset 0 2px 4px rgba(0,0,0,.35),0 1px 0 rgba(255,255,255,.7)">'
            f'<i style="position:absolute;top:4px;{"right" if on else "left"}:4px;width:{k}px;height:{k}px;border-radius:50%;background:linear-gradient(180deg,#FFFFFF,#D9D5CD);box-shadow:0 2px 3px rgba(0,0,0,.35)"></i></span>')


def led(on=True, s=12, color=GREEN):
    c = color if on else "#8F8A80"
    glow = f",0 0 {s}px {c}" if on else ""
    return f'<span style="display:inline-block;width:{s}px;height:{s}px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,{c} 55%);box-shadow:inset 0 -1px 1px rgba(0,0,0,.3){glow}"></span>'


def plate(text, size=13, dark=False):
    return (f'<span style="display:inline-block;font-family:{M};font-size:{size}px;letter-spacing:.12em;text-transform:uppercase;padding:{size*0.35:.0f}px {size*0.7:.0f}px;border-radius:5px;'
            f'{"background:#2A2A2E;color:#D9D5CD" if dark else "background:#D9D5CD;color:#4A4640"};box-shadow:inset 0 1px 1px rgba(0,0,0,.18),0 1px 0 rgba(255,255,255,.7)">{escape(text)}</span>')


ICON = {"trigger": '<path d="M13 3 5 14h6l-1 7 8-11h-6z" fill="currentColor"/>',
        "ai": '<path d="M12 3l1.8 4.6L18.5 9l-4.7 1.6L12 15l-1.8-4.4L5.5 9l4.7-1.4z M18 15l.9 2.1 2.1.9-2.1.9-.9 2.1-.9-2.1-2.1-.9 2.1-.9z" fill="currentColor"/>',
        "action": '<path d="M4 12h12M12 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
        "check": '<path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>',
        "data": '<ellipse cx="12" cy="6" rx="7" ry="3" fill="none" stroke="currentColor" stroke-width="2"/><path d="M5 6v12c0 1.7 3.1 3 7 3s7-1.3 7-3V6M5 12c0 1.7 3.1 3 7 3s7-1.3 7-3" fill="none" stroke="currentColor" stroke-width="2"/>'}


def display(p, w=560, h=330, nodes_count=None):
    """Dark instrument display with the workflow silkscreened as three nodes."""
    flow = p["flow"]
    n = len(flow)
    gap = (w - 56) / n
    xs = [28 + gap * i + gap / 2 for i in range(n)]
    y = h * 0.47
    wires = "".join(f'<line x1="{xs[i]+34:.0f}" y1="{y:.0f}" x2="{xs[i+1]-34:.0f}" y2="{y:.0f}" stroke="#4A4C52" stroke-width="2" stroke-dasharray="4 5"/>'
                    f'<circle cx="{(xs[i]+xs[i+1])/2:.0f}" cy="{y:.0f}" r="3.5" fill="{RED}"/>' for i in range(n - 1))
    boxes = ""
    for i, (k, t) in enumerate(flow):
        hot = k == "ai"
        boxes += (f'<div style="position:absolute;left:{xs[i]-34:.0f}px;top:{y-34:.0f}px;width:68px;height:68px;border-radius:14px;display:grid;place-items:center;'
                  f'border:1.5px solid {RED if hot else "#55575E"};color:{RED if hot else PHOS};background:{"rgba(228,65,46,.08)" if hot else "transparent"}">'
                  f'<svg viewBox="0 0 24 24" width="28" height="28">{ICON.get(k, ICON["action"])}</svg></div>'
                  f'<div style="position:absolute;left:{xs[i]-(gap-12)/2:.0f}px;top:{y+44:.0f}px;width:{gap-12:.0f}px;text-align:center">'
                  f'<div style="font-family:{M};font-size:10.5px;letter-spacing:.14em;color:{RED if hot else "#8C8F96"}">{NODE.get(k, k.upper())}</div>'
                  f'<div style="font-family:{F};font-size:13px;font-weight:500;line-height:1.3;color:{PHOS};margin-top:4px">{escape(t)}</div></div>')
    count = f"{nodes_count} NODES" if nodes_count else "n8n WORKFLOW"
    return (f'<div style="position:relative;width:{w}px;height:{h}px;border-radius:16px;background:{SCREEN};overflow:hidden;'
            f'box-shadow:inset 0 3px 10px rgba(0,0,0,.7),0 0 0 6px #CFCAC0,0 0 0 7px rgba(0,0,0,.08),0 1px 0 7px rgba(255,255,255,.6)">'
            f'<div style="position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(255,255,255,.025) 0 1px,transparent 1px 3px)"></div>'
            f'<div style="position:absolute;left:18px;right:18px;top:14px;display:flex;justify-content:space-between;font-family:{M};font-size:11px;letter-spacing:.12em;color:#8C8F96">'
            f'<span>{escape(p["slug"])}.json</span><span style="display:flex;align-items:center;gap:8px">{led(True, 8)} RUNNING</span></div>'
            f'<svg style="position:absolute;inset:0" width="{w}" height="{h}">{wires}</svg>{boxes}'
            f'<div style="position:absolute;left:18px;bottom:14px;font-family:{M};font-size:11px;letter-spacing:.12em;color:#6E7178">{count} · IMPORT READY</div></div>')


def faceplate(inner, w, h, dept=None, pad=0):
    tab = f'<div style="position:absolute;left:0;right:0;top:0;height:8px;background:{DEPT[dept]}"></div>' if dept else ""
    return (f'<div style="position:absolute;inset:0;{BRUSH}">{tab}'
            + screw(22, 26) + screw(w - 40, 26, rot=-20) + screw(22, h - 44, rot=70) + screw(w - 40, h - 44, rot=10)
            + f'{inner}</div>')


# ---------------------------------------------------------------- covers (1280×720)
def cover(E, cfg, p):
    dn = cfg.CATEGORIES[p["cat"]]
    n = len(p["name"])
    fs = 64 if n < 20 else (56 if n < 26 else 48)
    nodes = cfg.NODE_COUNT.get(p["slug"]) if hasattr(cfg, "NODE_COUNT") else None
    inner = (f'<div style="position:absolute;inset:0;padding:62px 70px 58px;display:flex;gap:40px;font-family:{F}">'
             f'<div style="flex:1;display:flex;flex-direction:column;min-width:0">'
             f'<div style="display:flex;align-items:center;justify-content:space-between">{wm(30)}{plate(p["code"], 13)}</div>'
             f'<div style="display:flex;align-items:center;gap:10px;margin-top:54px;font-family:{M};font-size:14px;letter-spacing:.14em;text-transform:uppercase;color:{MUT}">'
             f'<i style="width:22px;height:6px;border-radius:3px;background:{DEPT[p["cat"]]}"></i>{escape(dn)} module</div>'
             f'<div style="font-size:{fs}px;font-weight:600;letter-spacing:-.04em;line-height:1.02;color:{INK};margin-top:14px">{escape(p["name"])}</div>'
             f'<div style="font-size:21px;line-height:1.45;color:#4A4640;margin-top:16px;max-width:520px">{escape(p["tagline"])}</div>'
             f'<div style="display:inline-grid;align-self:flex-start;grid-template-columns:repeat(3,auto);margin-top:30px;border-radius:10px;overflow:hidden;background:{INSET};box-shadow:inset 0 1px 2px rgba(0,0,0,.15),0 1px 0 rgba(255,255,255,.8)">'
             + "".join(f'<div style="padding:12px 18px;border-right:1px solid rgba(0,0,0,.07)"><div style="font-family:{M};font-size:11px;letter-spacing:.14em;color:{MUT}">{a}</div>'
                       f'<div style="font-size:16px;font-weight:600;color:{INK};margin-top:4px;white-space:nowrap">{escape(str(b))}</div></div>'
                       for a, b in (("TRIGGER", p.get("trigger", "Form")), ("NODES", nodes or "—"), ("OUTPUT", p.get("output", "Sheet + email"))))
             + '</div>'
             f'<div style="margin-top:auto;display:flex;align-items:center;gap:18px">{toggle(True, 70)}'
             f'<span style="font-family:{M};font-size:13px;letter-spacing:.12em;color:{MUT}">ON</span>'
             f'<span style="width:1px;height:28px;background:{LINE}"></span>{led(True, 13)}<span style="font-family:{M};font-size:13px;letter-spacing:.12em;color:{MUT}">n8n · OPENAI · SHEETS</span></div></div>'
             f'<div style="display:flex;align-items:center">{display(p, 540, 360, nodes)}</div></div>')
    return faceplate(inner, 1280, 720, p["cat"]), "#E9E7E1"


# ---------------------------------------------------------------- banners
def banner(E, cfg, key, w, h, fan_src):
    b = cfg.BRAND
    wide = w > h * 1.4
    if wide:
        u = min(h, w * 0.42)
        thin = h < w * 0.3
        cw = int(min(w * (0.17 if thin else 0.2), h * 0.62 * 16 / 9))
        rack = "".join(f'<img src="{s}" style="width:{cw}px;border-radius:8px;box-shadow:0 1px 0 rgba(255,255,255,.7),0 14px 24px -14px rgba(40,30,10,.55)">' for s in (fan_src if thin else fan_src[:2]))
        body = (f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:space-between;gap:{int(w*0.03)}px;padding:0 {int(w*0.055)}px;font-family:{F}">'
                f'<div style="flex:1">{wm(int(u*(0.1 if thin else 0.11)))}<div style="font-size:{int(u*(0.15 if thin else 0.12))}px;font-weight:600;letter-spacing:-.04em;line-height:1.02;color:{INK};margin-top:{int(u*0.06)}px">{red(b["banner_line"])}</div>'
                f'<div style="font-size:{int(u*0.045)}px;color:{MUT};margin-top:{int(u*0.035)}px">{escape(b["banner_sub"])}</div></div>'
                f'<div style="display:flex;gap:{int(cw*0.08)}px;padding:{int(cw*0.06)}px;border-radius:12px;background:{INSET};box-shadow:inset 0 2px 4px rgba(0,0,0,.18)">{rack}</div></div>')
        return faceplate(body, w, h), "#E9E7E1"
    u = w * 0.62
    cw = int(w * 0.5)
    rack = "".join(f'<img src="{s}" style="width:{cw}px;border-radius:12px;box-shadow:0 1px 0 rgba(255,255,255,.7),0 20px 34px -18px rgba(40,30,10,.55)">' for s in fan_src)
    body = (f'<div style="position:absolute;inset:0;padding:{int(h*0.075)}px {int(w*0.09)}px;font-family:{F};display:flex;flex-direction:column">{wm(int(u*0.1))}'
            f'<div style="font-size:{int(u*0.16)}px;font-weight:600;letter-spacing:-.045em;line-height:1.0;color:{INK};margin-top:{int(u*0.12)}px">{red(b["banner_line"])}</div>'
            f'<div style="font-size:{int(u*0.05)}px;color:{MUT};margin-top:{int(u*0.04)}px;line-height:1.4">{escape(b["banner_sub"])}</div>'
            f'<div style="margin:{int(h*0.04)}px auto 0;display:flex;flex-direction:column;gap:{int(w*0.025)}px;padding:{int(w*0.025)}px;border-radius:18px;background:{INSET};box-shadow:inset 0 2px 5px rgba(0,0,0,.18)">{rack}</div>'
            f'<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:center;font-size:{int(w*0.03)}px;color:{INK};padding-top:20px;border-top:1.5px solid {LINE}">'
            f'<span>{escape(b["domain"])}</span><span style="display:flex;align-items:center;gap:14px">{toggle(True, 70)} Flip it on</span></div></div>')
    return faceplate(body, w, h), "#E9E7E1"


# ---------------------------------------------------------------- posts & ads (1080×1350)
def creative(E, cfg, it, cov):
    b = cfg.BRAND
    k = it["kind"]
    dark = it.get("dark", False)
    fg, mu = (PHOS, "#9A9DA4") if dark else (INK, MUT)
    accent = DEPT.get(it.get("cat"), RED)
    top = (f'<div style="display:flex;align-items:center">{wm(40, fg, light=dark)}<span style="margin-left:auto">{plate(it.get("tag", k), 17, dark)}</span></div>')
    head = f'<div style="font-size:{it.get("size", 100)}px;font-weight:600;letter-spacing:-.045em;line-height:1.0;color:{fg}">{red(it["head"])}</div>'
    sub = f'<div style="font-size:30px;line-height:1.45;color:{mu};max-width:900px">{escape(it["sub"])}</div>' if it.get("sub") else ""
    foot = (f'<div style="display:flex;align-items:center;gap:16px;border-top:1.5px solid {"#34363C" if dark else LINE};padding-top:22px;font-size:23px;color:{fg}">'
            f'<span>{escape(b["domain"])}</span><span style="margin-left:auto;display:flex;align-items:center;gap:12px;color:{mu}">{led(True, 12)}{escape(it.get("foot", "Import · connect · flip it on"))}</span></div>')

    def frame(inner):
        if dark:
            bgh = (f'<div style="position:absolute;inset:0;background:{SCREEN}"></div>'
                   f'<div style="position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(255,255,255,.025) 0 1px,transparent 1px 3px)"></div>')
        else:
            bgh = f'<div style="position:absolute;inset:0;{BRUSH}"></div>' + screw(26, 26) + screw(1036, 26, rot=-20) + screw(26, 1306, rot=70) + screw(1036, 1306, rot=10)
        return (f'{bgh}<div style="position:relative;height:100%;box-sizing:border-box;padding:68px 72px 58px;display:flex;flex-direction:column;gap:30px;font-family:{F}">{top}{head}{sub}'
                f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0">{inner}</div>{foot}</div>'), (SCREEN if dark else "#E9E7E1")

    if k == "display":
        p = next(x for x in cfg.PRODUCTS if x["slug"] == it["product"])
        return frame(f'<div style="align-self:center;zoom:1.62">{display(p, 560, 340, cfg.NODE_COUNT.get(p["slug"]))}</div>')
    if k == "switches":
        rows = "".join(f'<div style="display:flex;align-items:center;gap:26px;padding:20px 26px;border-radius:18px;background:{"#1D1E22" if dark else "#E2DED6"};'
                       f'box-shadow:{"inset 0 1px 0 rgba(255,255,255,.04)" if dark else "inset 0 2px 3px rgba(0,0,0,.12),0 1px 0 rgba(255,255,255,.7)"}">'
                       f'{toggle(on, 74)}<span style="font-size:34px;font-weight:500;letter-spacing:-.02em;color:{fg}">{escape(t)}</span>'
                       f'<span style="margin-left:auto">{led(on, 14)}</span></div>' for t, on in it["items"])
        return frame(f'<div style="display:grid;gap:14px">{rows}</div>')
    if k == "list":
        rows = "".join(f'<div style="display:flex;gap:28px;align-items:baseline;padding:22px 0;border-top:1.5px solid {"#34363C" if dark else LINE}">'
                       f'<span style="font-family:{M};font-size:22px;color:{accent};width:56px">{i+1:02d}</span><span style="font-size:36px;font-weight:500;letter-spacing:-.02em;color:{fg}">{escape(x)}</span></div>' for i, x in enumerate(it["items"]))
        return frame(f'<div style="border-bottom:1.5px solid {"#34363C" if dark else LINE}">{rows}</div>')
    if k == "rack":
        cells = "".join(f'<div style="position:relative;border-radius:10px;padding:14px 14px 12px;{BRUSH};box-shadow:0 1px 0 rgba(255,255,255,.7),0 8px 14px -10px rgba(0,0,0,.45)">'
                        f'<i style="position:absolute;left:0;right:0;top:0;height:5px;border-radius:10px 10px 0 0;background:{DEPT[p["cat"]]}"></i>'
                        f'<div style="font-family:{M};font-size:11px;letter-spacing:.1em;color:{MUT}">{p["code"]}</div><div style="font-size:15px;font-weight:600;letter-spacing:-.02em;color:{INK};line-height:1.15;margin-top:6px;height:35px">{escape(p["name"])}</div>'
                        f'<div style="display:flex;align-items:center;justify-content:space-between;margin-top:10px">{toggle(True, 40)}{led(True, 9)}</div></div>' for p in cfg.PRODUCTS)
        inner = (f'<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:10px;padding:14px;border-radius:18px;background:{"#1D1E22" if dark else INSET};box-shadow:inset 0 2px 5px rgba(0,0,0,.25)">{cells}</div>'
                 f'<div style="display:flex;align-items:center;gap:24px;margin-top:34px"><div style="font-size:84px;font-weight:600;letter-spacing:-.05em;line-height:1;color:{fg}">{cfg.BUNDLE["us_label"]}</div>'
                 f'<div style="font-size:26px;color:{mu};line-height:1.35">{cfg.BUNDLE["pk_label"]} in Pakistan<br>all 25 workflows</div>'
                 f'<span style="margin-left:auto;background:{RED};color:#fff;border-radius:14px;padding:22px 32px;font-weight:600;font-size:28px;box-shadow:inset 0 -3px 0 rgba(0,0,0,.2)">{escape(it.get("cta", "Get the rack"))} →</span></div>')
        return frame(inner)
    if k == "product":
        p = next(x for x in cfg.PRODUCTS if x["slug"] == it["product"])
        price = (f'<div style="font-size:92px;font-weight:600;letter-spacing:-.05em;line-height:1;color:{fg}">{it.get("price") or "$" + str(p["us"])}</div>'
                 f'<span style="font-size:24px;color:{mu};line-height:1.35">one-time<br>instant download</span>')
        inner = (f'<img src="{cov(p["slug"])}" style="width:100%;border-radius:16px;display:block;box-shadow:0 1px 0 rgba(255,255,255,.6),0 30px 50px -28px rgba(0,0,0,.6)">'
                 f'<div style="display:flex;align-items:center;gap:22px;margin-top:40px">{price}'
                 f'<span style="margin-left:auto;background:{RED};color:#fff;border-radius:14px;padding:22px 32px;font-weight:600;font-size:28px;box-shadow:inset 0 -3px 0 rgba(0,0,0,.2)">{escape(it.get("cta", "Get it"))} →</span></div>')
        return frame(inner)
    raise ValueError(k)
