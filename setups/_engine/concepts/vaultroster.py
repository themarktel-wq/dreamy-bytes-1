"""Concept: roster — Digi Vault. AI agents presented as hireable team members: each product is an agent profile card
(monogram tile, role, skills, tools, who it reports to, a short run log). Warm paper, near-black ink, one yellow
highlighter used like a reviewer's marker, soft pastel tiles per team. Schibsted Grotesk + Instrument Sans + DM Mono.
The website is hand-built in the setup's SITE_EXTRA."""
from html import escape
import re

PAPER, PAPER2, CARD, INK, INK2, MUT, LINE, HI = "#FAF9F6", "#F1EFE9", "#FFFFFF", "#111113", "#3B3B40", "#6E6D74", "#E4E1D9", "#FFD43B"
TEAM = {"growth": "#FFE3CC", "customer": "#D9ECFF", "mkt": "#F7DDF1", "ops": "#DCF2E2", "fin": "#E9E3FF"}
TEAM_INK = {"growth": "#9A4A12", "customer": "#1D5C99", "mkt": "#8E2D7C", "ops": "#226B3C", "fin": "#4B3BA8"}
H = "'Schibsted Grotesk','Inter',system-ui,sans-serif"
T = "'Instrument Sans','Inter',system-ui,sans-serif"
M = "'DM Mono',ui-monospace,monospace"
SH = "0 1px 0 rgba(17,17,19,.04),0 24px 60px -30px rgba(17,17,19,.28)"

GLYPH = {
    "target": '<circle cx="12" cy="12" r="8" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/>',
    "search": '<circle cx="11" cy="11" r="6.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M16 16l4.5 4.5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
    "reply": '<path d="M9 7 4 12l5 5M4 12h10a6 6 0 0 1 6 6v1" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
    "doc": '<path d="M7 3h7l4 4v14H7z M14 3v4h4 M10 12h5 M10 16h5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/>',
    "handshake": '<path d="M3 12l4-4 4 3 3-3 7 5-4 4-3-2-3 3-4-3-4 1z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
    "chat": '<path d="M4 5h16v11H9l-5 4z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M8 10h8M8 13h5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
    "door": '<path d="M5 21V4h10v17 M15 7h4v14 M12 13h.01" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
    "pulse": '<path d="M3 12h4l2-5 4 10 2-5h6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
    "star": '<path d="M12 4l2.4 4.9 5.4.8-3.9 3.8.9 5.4L12 16.4 7.2 18.9l.9-5.4L4.2 9.7l5.4-.8z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
    "bars": '<path d="M5 20V10M10 20V4M15 20v-7M20 20v-4" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
    "pen": '<path d="M4 20h4L19 9l-4-4L4 16z M13 7l4 4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
    "compass": '<circle cx="12" cy="12" r="8.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M15.5 8.5 13 13l-4.5 2.5L11 11z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
    "binoculars": '<circle cx="7" cy="15" r="3.5" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="17" cy="15" r="3.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M10.5 15h3M5 11l2-6h2l1 6M19 11l-2-6h-2l-1 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
    "calendar": '<rect x="4" y="5" width="16" height="15" rx="2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M4 10h16M8 3v4M16 3v4" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
    "inbox": '<path d="M4 13l2-8h12l2 8v6H4z M4 13h5l1 2h4l1-2h5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
    "notes": '<rect x="5" y="3" width="14" height="18" rx="2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M9 8h6M9 12h6M9 16h3" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
    "report": '<path d="M4 4h16v16H4z M8 15l3-3 2 2 4-5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/>',
    "receipt": '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z M9 8h6M9 12h6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/>',
    "ledger": '<path d="M5 4h14v16H5z M9 4v16 M12 9h4M12 13h4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/>',
    "people": '<circle cx="9" cy="9" r="3.2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M3.5 19c.8-3 3-4.5 5.5-4.5s4.7 1.5 5.5 4.5M16 6.5a3 3 0 0 1 0 5.6M17.5 14.6c1.6.6 2.6 2 3 4.4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
}


def glyph(name, size=24, color="currentColor"):
    return f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" style="color:{color};flex:none;display:block" aria-hidden="true">{GLYPH.get(name, GLYPH["target"])}</svg>'


def mark(size, inverse=False):
    bg, fg = ("#FFFFFF", "#111113") if inverse else ("#111113", "#FFFFFF")
    return (f'<svg viewBox="0 0 64 64" width="{size}" height="{size}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" style="flex:none;display:block">'
            f'<rect width="64" height="64" rx="18" fill="{bg}"/>'
            f'<path d="M45.5 22.5A16 16 0 1 0 48 32" fill="none" stroke="{fg}" stroke-width="5.5" stroke-linecap="round"/>'
            f'<circle cx="46.2" cy="22.9" r="5.4" fill="{HI}"/></svg>')


def wm(px, color=INK, inverse=False):
    return (f'<span style="display:inline-flex;align-items:center;gap:{px*0.32:.0f}px;font-family:{H};font-weight:700;font-size:{px}px;letter-spacing:-.04em;color:{color};line-height:1">'
            f'{mark(int(px*1.15), inverse)}<span>digivault</span></span>')


def hi(text):
    """[[word]] → yellow highlighter mark."""
    return re.sub(r"\[\[(.+?)\]\]", lambda m: f'<span style="background:linear-gradient(180deg,transparent 58%,{HI} 58%,{HI} 92%,transparent 92%);padding:0 .12em;box-decoration-break:clone;-webkit-box-decoration-break:clone">{m.group(1)}</span>', escape(text))


def tile(p, size=120):
    return (f'<div style="width:{size}px;height:{size}px;border-radius:{size*0.26:.0f}px;background:{TEAM[p["cat"]]};display:grid;place-items:center;color:{TEAM_INK[p["cat"]]};flex:none">'
            f'{glyph(p["glyph"], int(size*0.46))}</div>')


def chip(t, size=15, dark=False):
    return (f'<span style="display:inline-block;font-family:{T};font-size:{size}px;font-weight:500;padding:{size*0.36:.0f}px {size*0.72:.0f}px;border-radius:999px;'
            f'{"background:#26262B;color:#E9E7E1" if dark else "background:" + PAPER2 + ";color:" + INK2};white-space:nowrap">{escape(t)}</span>')


def runlog(lines, size=14, dark=False, n=4):
    c_txt, c_t = ("#E9E7E1", "#8B8A92") if dark else (INK2, "#9A98A0")
    rows = ""
    for i, (t, s, done) in enumerate(lines[:n]):
        dot = (f'<span style="width:{size*0.62:.0f}px;height:{size*0.62:.0f}px;border-radius:50%;flex:none;margin-top:{size*0.32:.0f}px;'
               + (f'background:{HI};box-shadow:0 0 0 {size*0.3:.0f}px rgba(255,212,59,.25)' if not done else "background:#2FA36B") + '"></span>')
        rows += (f'<div style="display:flex;gap:{size*0.7:.0f}px;align-items:flex-start;font-family:{M};font-size:{size}px;line-height:1.45;color:{c_txt}">'
                 f'<span style="color:{c_t};flex:none">{escape(t)}</span>{dot}<span>{escape(s)}</span></div>')
    return f'<div style="display:grid;gap:{size*0.55:.0f}px">{rows}</div>'


# ---------------------------------------------------------------- covers (1280×720): the agent's ID card
def cover(E, cfg, p):
    team = cfg.CATEGORIES[p["cat"]]
    n = len(p["name"])
    fs = 58 if n < 18 else (50 if n < 24 else 44)
    skills = "".join(chip(s, 15) for s in p["skills"][:3])
    tools = " · ".join(p["tools"][:4])
    card = (f'<div style="position:absolute;left:64px;top:60px;right:64px;bottom:60px;background:{CARD};border-radius:30px;box-shadow:{SH};display:flex;overflow:hidden;font-family:{T}">'
            f'<div style="width:300px;background:{TEAM[p["cat"]]};display:flex;flex-direction:column;align-items:flex-start;justify-content:space-between;padding:44px 40px">'
            f'<div style="width:150px;height:150px;border-radius:40px;background:rgba(255,255,255,.6);display:grid;place-items:center;color:{TEAM_INK[p["cat"]]}">{glyph(p["glyph"], 72)}</div>'
            f'<div><div style="font-family:{M};font-size:15px;letter-spacing:.12em;color:{TEAM_INK[p["cat"]]}">{p["code"]}</div>'
            f'<div style="font-family:{H};font-weight:700;font-size:22px;color:{INK};margin-top:6px">{escape(team)} team</div></div></div>'
            f'<div style="flex:1;padding:44px 48px 40px;display:flex;flex-direction:column;min-width:0">'
            f'<div style="display:flex;justify-content:space-between;align-items:center">{wm(26)}'
            f'<span style="font-family:{M};font-size:13px;letter-spacing:.12em;color:{MUT}">AI AGENT · n8n</span></div>'
            f'<div style="font-family:{H};font-weight:800;font-size:{fs}px;letter-spacing:-.045em;line-height:1.0;color:{INK};margin-top:44px">{escape(p["name"])}</div>'
            f'<div style="font-size:22px;line-height:1.4;color:{INK2};margin-top:14px;max-width:640px">{escape(p["role"])}</div>'
            f'<div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:24px">{skills}</div>'
            f'<div style="margin-top:26px;padding:16px 18px;border-radius:16px;background:{PAPER}">{runlog(p["run"][-3:], 14, False, 3)}</div>'
            f'<div style="margin-top:auto;display:flex;align-items:flex-end;justify-content:space-between;gap:24px;padding-top:24px;border-top:1px solid {LINE}">'
            f'<div><div style="font-family:{M};font-size:12px;letter-spacing:.12em;color:{MUT}">WORKS IN</div><div style="font-size:17px;font-weight:500;color:{INK};margin-top:6px">{escape(tools)}</div></div>'
            f'<div style="text-align:right"><div style="font-family:{M};font-size:12px;letter-spacing:.12em;color:{MUT}">REPORTS TO</div>'
            f'<div style="font-family:{H};font-weight:700;font-size:20px;color:{INK};margin-top:4px">{hi("[[You]]")} · asks before it acts</div></div></div></div></div>')
    return f'<div style="position:absolute;inset:0;background:{PAPER2}"></div>{card}', PAPER2


# ---------------------------------------------------------------- banners
def banner(E, cfg, key, w, h, fan_src):
    b = cfg.BRAND
    wide = w > h * 1.4
    if wide:
        u = min(h, w * 0.42)
        thin = h < w * 0.3
        tiles = "".join(f'<div style="display:flex;align-items:center;gap:{u*0.04:.0f}px;background:{CARD};border-radius:{u*0.06:.0f}px;padding:{u*0.035:.0f}px {u*0.05:.0f}px {u*0.035:.0f}px {u*0.035:.0f}px;box-shadow:{SH}">'
                        f'{tile(p, int(u*0.15))}<div><div style="font-family:{H};font-weight:700;font-size:{u*0.058:.0f}px;letter-spacing:-.03em;color:{INK}">{escape(p["name"])}</div>'
                        f'<div style="font-family:{M};font-size:{u*0.032:.0f}px;color:{MUT};margin-top:2px">{p["code"]} · asks before it acts</div></div></div>'
                        for p in [x for x in cfg.PRODUCTS if x["slug"] in cfg.SITE["hero_covers"]][: (3 if not thin else 2)])
        body = (f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:space-between;gap:{w*0.04:.0f}px;padding:0 {w*0.06:.0f}px;font-family:{T}">'
                f'<div style="flex:1">{wm(int(u*0.1))}<div style="font-family:{H};font-weight:800;font-size:{u*(0.14 if thin else 0.12):.0f}px;letter-spacing:-.045em;line-height:1.02;color:{INK};margin-top:{u*0.06:.0f}px">{hi(b["banner_line"])}</div>'
                f'<div style="font-size:{u*0.045:.0f}px;color:{MUT};margin-top:{u*0.035:.0f}px">{escape(b["banner_sub"])}</div></div>'
                f'<div style="display:flex;flex-direction:{"row" if thin else "column"};gap:{u*0.035:.0f}px">{tiles}</div></div>')
        return f'<div style="position:absolute;inset:0;background:{PAPER}"></div>' + body, PAPER
    u = w * 0.62
    ps = [x for x in cfg.PRODUCTS if x["slug"] in cfg.SITE["hero_covers"]]
    cards = "".join(f'<img src="{s}" style="width:{int(w*0.8)}px;border-radius:18px;box-shadow:{SH}">' for s in fan_src[:2])
    body = (f'<div style="position:absolute;inset:0;padding:{h*0.07:.0f}px {w*0.08:.0f}px;font-family:{T};display:flex;flex-direction:column">{wm(int(u*0.1))}'
            f'<div style="font-family:{H};font-weight:800;font-size:{u*0.15:.0f}px;letter-spacing:-.045em;line-height:1.02;color:{INK};margin-top:{u*0.12:.0f}px">{hi(b["banner_line"])}</div>'
            f'<div style="font-size:{u*0.05:.0f}px;color:{MUT};margin-top:{u*0.04:.0f}px;line-height:1.4">{escape(b["banner_sub"])}</div>'
            f'<div style="margin-top:{h*0.04:.0f}px;display:grid;gap:{w*0.03:.0f}px;justify-items:center">{cards}</div>'
            f'<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:center;font-size:{w*0.03:.0f}px;color:{INK};padding-top:22px;border-top:1px solid {LINE}">'
            f'<span>{escape(b["domain"])}</span><span style="font-family:{H};font-weight:700">Hire your first agent →</span></div></div>')
    return f'<div style="position:absolute;inset:0;background:{PAPER}"></div>' + body, PAPER


# ---------------------------------------------------------------- posts & ads (1080×1350)
def creative(E, cfg, it, cov):
    b = cfg.BRAND
    k = it["kind"]
    dark = it.get("dark", False)
    bg, fg, mu, ln, card = ("#111113", "#F3F1EC", "#A5A3AB", "#2A2A30", "#1B1B1F") if dark else (PAPER, INK, MUT, LINE, CARD)
    top = (f'<div style="display:flex;align-items:center">{wm(40, fg, inverse=dark)}<span style="margin-left:auto;font-family:{M};font-size:18px;letter-spacing:.14em;text-transform:uppercase;color:{mu}">{escape(it.get("tag", ""))}</span></div>')
    head = f'<div style="font-family:{H};font-weight:800;font-size:{it.get("size", 100)}px;letter-spacing:-.05em;line-height:1.0;color:{fg}">{hi(it["head"])}</div>'
    if dark:
        head = head.replace(f"color:{fg}", f"color:{fg}").replace(HI + " .4em", HI + " .4em")
    sub = f'<div style="font-size:30px;line-height:1.45;color:{mu};max-width:900px;font-family:{T}">{escape(it["sub"])}</div>' if it.get("sub") else ""
    foot = (f'<div style="display:flex;align-items:center;border-top:1px solid {ln};padding-top:22px;font-family:{T};font-size:23px;color:{fg}">'
            f'<span>{escape(b["domain"])}</span><span style="margin-left:auto;color:{mu}">{escape(it.get("foot", "Ready to deploy on n8n · asks before it acts"))}</span></div>')

    def frame(inner):
        return (f'<div style="position:relative;height:100%;box-sizing:border-box;padding:70px 72px 58px;display:flex;flex-direction:column;gap:30px">{top}{head}{sub}'
                f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0">{inner}</div>{foot}</div>'), bg

    if k == "profile":
        p = next(x for x in cfg.PRODUCTS if x["slug"] == it["product"])
        return frame(f'<img src="{cov(p["slug"])}" style="width:100%;border-radius:24px;box-shadow:{SH}">')
    if k == "run":
        p = next(x for x in cfg.PRODUCTS if x["slug"] == it["product"])
        inner = (f'<div style="background:{card};border-radius:28px;padding:36px 40px;box-shadow:{SH if not dark else "none"};border:1px solid {ln}">'
                 f'<div style="display:flex;align-items:center;gap:20px;margin-bottom:28px">{tile(p, 76)}<div><div style="font-family:{H};font-weight:700;font-size:34px;color:{fg};letter-spacing:-.03em">{escape(p["name"])}</div>'
                 f'<div style="font-family:{M};font-size:17px;color:{mu};margin-top:2px">{p["code"]} · live run</div></div></div>{runlog(p["run"], 21, dark, 6)}'
                 f'<div style="display:flex;gap:12px;margin-top:30px"><span style="background:{HI};color:#111113;border-radius:12px;padding:14px 24px;font-family:{H};font-weight:700;font-size:22px">Approve</span>'
                 f'<span style="border:1.5px solid {ln};color:{fg};border-radius:12px;padding:14px 24px;font-family:{H};font-weight:700;font-size:22px">Edit draft</span></div></div>')
        return frame(inner)
    if k == "list":
        rows = "".join(f'<div style="display:flex;gap:28px;align-items:baseline;padding:22px 0;border-top:1px solid {ln}">'
                       f'<span style="font-family:{M};font-size:22px;color:{mu};width:56px">{i+1:02d}</span><span style="font-family:{T};font-size:36px;font-weight:500;letter-spacing:-.02em;color:{fg}">{escape(x)}</span></div>' for i, x in enumerate(it["items"]))
        return frame(f'<div style="border-bottom:1px solid {ln}">{rows}</div>')
    if k == "team":
        cells = "".join(f'<div style="display:flex;flex-direction:column;gap:10px;background:{card};border:1px solid {ln};border-radius:16px;padding:12px">'
                        f'{tile(p, 40)}<div style="font-family:{H};font-weight:700;font-size:15px;line-height:1.15;letter-spacing:-.02em;color:{fg};height:35px;overflow:hidden">{escape(p["name"].replace(" Agent", ""))}</div></div>' for p in cfg.PRODUCTS)
        inner = (f'<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:8px">{cells}</div>'
                 f'<div style="display:flex;align-items:center;gap:22px;margin-top:30px"><div style="font-family:{H};font-weight:800;font-size:90px;letter-spacing:-.05em;line-height:1;color:{fg}">${cfg.BUNDLE["price"]}</div>'
                 f'<div style="font-family:{T};font-size:24px;color:{mu};line-height:1.35">all {len(cfg.PRODUCTS)} agents<br>one-time</div>'
                 f'<span style="margin-left:auto;background:{HI};color:#111113;border-radius:14px;padding:22px 32px;font-family:{H};font-weight:700;font-size:28px">{escape(it.get("cta", "Hire the team"))} →</span></div>')
        return frame(inner)
    if k == "product":
        p = next(x for x in cfg.PRODUCTS if x["slug"] == it["product"])
        inner = (f'<img src="{cov(p["slug"])}" style="width:100%;border-radius:22px;box-shadow:{SH}">'
                 f'<div style="display:flex;align-items:center;gap:22px;margin-top:40px"><div style="font-family:{H};font-weight:800;font-size:96px;letter-spacing:-.05em;line-height:1;color:{fg}">${p["price"]}</div>'
                 f'<span style="font-family:{T};font-size:24px;color:{mu};line-height:1.35">one-time<br>instant download</span>'
                 f'<span style="margin-left:auto;background:{HI};color:#111113;border-radius:14px;padding:22px 32px;font-family:{H};font-weight:700;font-size:28px">{escape(it.get("cta", "Hire this agent"))} →</span></div>')
        return frame(inner)
    raise ValueError(k)
