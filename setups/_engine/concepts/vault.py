"""Concept: vault (v2) — editorial, built on the client's own brand (Digital VAULT.).
Warm ivory paper, ink black (the logo colour), one signal-orange accent used sparingly. Anton (the logo face)
in mixed case for display, Inter Tight for text. Real-looking file mockups (paper, phone chat, spreadsheet)
sit on the paper like objects. The website itself is hand-built in the setup's SITE_EXTRA."""
from html import escape
import re

PAPER, PAPER2, CARD, INK, INK2, MUTED, LINE, ACC = "#F1EEE7", "#E7E2D6", "#FFFFFF", "#111110", "#2A2926", "#6A655C", "#D9D3C6", "#F2542D"
CAT = {"auto": "#F2542D", "agents": "#2F7D5B", "content": "#3557D4", "biz": "#9A7330"}
NODE = {"trigger": "Trigger", "ai": "AI step", "action": "Action", "check": "You check"}
D = "'Anton','Impact','Arial Narrow',sans-serif"
T = "'Inter Tight','Inter',sans-serif"
MONO = "'Space Mono',ui-monospace,monospace"
SH = "0 1px 0 rgba(17,17,16,.04),0 30px 60px -28px rgba(60,45,20,.38)"


def wm(px, color=INK, sub=False):
    s = (f'<span style="display:inline-flex;flex-direction:column;align-items:flex-start;line-height:1;color:{color}">'
         f'<span style="font-family:{D};font-size:{px}px;letter-spacing:.01em;white-space:nowrap">Digital VAULT.</span>')
    if sub:
        s += f'<span style="font-family:Lexend,{T};font-size:{px*0.28:.0f}px;margin-top:{px*0.08:.0f}px;opacity:.9">Unlock Your Potential</span>'
    return s + "</span>"


def acc_text(text, color=ACC):
    return re.sub(r"\[\[(.+?)\]\]", lambda m: f'<span style="color:{color}">{m.group(1)}</span>', escape(text))


# ---------------------------------------------------------------- mockups
def mock_pdf(p, cfg, acc):
    lines = lambda ws, c="#E6E2D9": "".join(f'<div style="height:7px;border-radius:4px;background:{c};margin:10px 0;width:{w}%"></div>' for w in ws)
    back = (f'<div style="position:absolute;left:66px;top:0;width:262px;height:366px;background:{INK};border-radius:6px;transform:rotate(7deg);box-shadow:{SH};padding:24px 22px;box-sizing:border-box">'
            f'<div style="font-family:{MONO};font-size:9px;letter-spacing:.14em;color:#A39E93">THE PROMPT</div>'
            f'<div style="margin-top:10px;font-family:{MONO};font-size:9.5px;line-height:1.6;color:#EDEAE3">{escape(p["prompt"][:190])}…</div>{lines((86, 70, 92, 64), "#2C2B28")}</div>')
    steps = "".join(f'<div style="display:flex;gap:8px;align-items:flex-start;padding:7px 0;border-top:1px solid #ECE8DF">'
                    f'<span style="font-family:{D};font-size:13px;color:{acc if k == "ai" else INK};width:14px">{j+1}</span>'
                    f'<div><div style="font-family:{MONO};font-size:7.5px;letter-spacing:.12em;color:{MUTED};text-transform:uppercase">{NODE.get(k, k)}</div>'
                    f'<div style="font-family:{T};font-size:10.5px;font-weight:600;color:{INK};line-height:1.25;margin-top:1px">{escape(t)}</div></div></div>' for j, (k, t) in enumerate(p["flow"]))
    front = (f'<div style="position:absolute;left:0;top:18px;width:270px;height:376px;background:#FFFDF8;border-radius:6px;transform:rotate(-3deg);box-shadow:{SH};padding:20px 20px 16px;box-sizing:border-box;display:flex;flex-direction:column">'
             f'<div style="display:flex;justify-content:space-between;align-items:center">{wm(12)}<span style="font-family:{MONO};font-size:8px;color:{MUTED}">DV-{p["id"]:02d}</span></div>'
             f'<div style="height:3px;width:34px;background:{acc};margin:16px 0 10px"></div>'
             f'<div style="font-family:{D};font-size:22px;line-height:1.02;color:{INK}">{escape(p["name"])}</div>'
             f'<div style="font-family:{T};font-size:9.5px;color:{MUTED};margin:6px 0 10px;line-height:1.4">{escape(p["tagline"])}</div>'
             f'<div style="margin-top:auto">{steps}</div></div>')
    return f'<div style="position:relative;width:340px;height:410px">{back}{front}</div>'


def mock_chat(p, cfg, acc):
    q, a = p.get("chat", ("Is this available?", "Yes — in stock. Shall I book it?"))
    bub = lambda t, me: (f'<div style="align-self:{"flex-end" if me else "flex-start"};max-width:84%;background:{"#D9FDD3" if me else "#fff"};color:#111;border-radius:11px;'
                         f'{"border-top-right-radius:3px" if me else "border-top-left-radius:3px"};padding:8px 10px;font-family:{T};font-size:11.5px;line-height:1.38;box-shadow:0 1px 1px rgba(0,0,0,.1)">{escape(t)}</div>')
    return (f'<div style="width:246px;height:470px;background:{INK};border-radius:40px;padding:9px;box-sizing:border-box;transform:rotate(-3deg);box-shadow:{SH},0 50px 70px -40px rgba(60,45,20,.5)">'
            f'<div style="height:100%;border-radius:32px;overflow:hidden;background:#EFEAE2;display:flex;flex-direction:column;font-family:{T}">'
            f'<div style="background:#fff;padding:24px 14px 10px;display:flex;align-items:center;gap:9px;border-bottom:1px solid #E6E1D7">'
            f'<span style="width:30px;height:30px;border-radius:50%;background:{INK};color:#fff;display:grid;place-items:center;font-family:{D};font-size:11px">DV.</span>'
            f'<div><div style="font-size:12.5px;font-weight:700;color:{INK}">{escape(p.get("chat_name", "Your business"))}</div><div style="font-size:9.5px;color:{CAT["agents"]}">AI assistant · online</div></div></div>'
            f'<div style="flex:1;padding:14px 10px;display:flex;flex-direction:column;gap:8px">{bub(q, False)}{bub(a, True)}'
            f'<div style="align-self:center;margin-top:6px;background:{INK};color:#fff;font-size:9.5px;border-radius:999px;padding:4px 10px">{escape(p["flow"][2][1])}</div></div>'
            f'<div style="background:#fff;padding:8px 10px;display:flex;gap:8px;align-items:center"><span style="flex:1;background:#F2EFE9;border-radius:999px;padding:7px 10px;font-size:10px;color:#9A958B">Message</span>'
            f'<span style="width:26px;height:26px;border-radius:50%;background:{INK}"></span></div></div></div>')


def mock_xlsx(p, cfg, acc):
    cols = p.get("mock_cols", ["Item", "Value", "Rate", "Result"])
    rows = p.get("mock_rows", [])
    head = "".join(f'<div style="background:#F3F0E9;font-size:10px;font-weight:700;color:{MUTED};padding:8px">{escape(c)}</div>' for c in cols)
    body = ""
    for r in rows:
        for j, v in enumerate(r):
            if j == len(r) - 1:
                hot = v in ("HIGH", "CANCEL", "CHECK")
                body += (f'<div style="padding:6px 8px;border-top:1px solid #EFEBE3"><span style="display:inline-block;border-radius:4px;padding:3px 7px;font-size:9px;font-weight:800;letter-spacing:.04em;'
                         f'background:{acc if hot else "#EFEBE3"};color:{"#fff" if hot else INK2}">{escape(v)}</span></div>')
            else:
                body += f'<div style="padding:8px;font-size:10.5px;color:{INK2};border-top:1px solid #EFEBE3">{escape(v)}</div>'
    tabs = "".join(f'<span style="padding:4px 9px;border-radius:4px;{"background:#fff;color:" + INK + ";box-shadow:0 1px 2px rgba(0,0,0,.08)" if i == 0 else ""}">{escape(t)}</span>' for i, t in enumerate(p.get("mock_tabs", ["Sheet"])))
    return (f'<div style="width:420px;background:#FFFDF8;border-radius:10px;overflow:hidden;transform:rotate(-2.5deg);box-shadow:{SH};font-family:{T}">'
            f'<div style="padding:11px 13px;display:flex;gap:8px;align-items:center;font-size:12px;font-weight:700;color:{INK};border-bottom:1px solid #EFEBE3">'
            f'<span style="width:10px;height:10px;border-radius:2px;background:#1F7A4D"></span>{escape(p["name"])}.xlsx<span style="margin-left:auto;font-family:{MONO};font-size:8.5px;color:{MUTED}">fx auto</span></div>'
            f'<div style="display:grid;grid-template-columns:1.6fr repeat({len(cols)-1},1fr)">{head}{body}</div>'
            f'<div style="display:flex;gap:6px;padding:8px 10px;background:#F3F0E9;font-size:9.5px;color:{MUTED};font-weight:600">{tabs}</div></div>')


def mock_docx(p, cfg, acc):
    items = "".join(f'<div style="display:flex;gap:9px;align-items:flex-start;margin:9px 0"><span style="font-family:{D};font-size:12px;color:{acc if i == 1 else INK};width:16px">{i:02d}</span>'
                    f'<div style="flex:1"><div style="height:7px;border-radius:4px;background:#D6D0C3;width:{w}%"></div><div style="height:6px;border-radius:4px;background:#ECE8DF;width:{w-20}%;margin-top:5px"></div></div></div>'
                    for i, w in zip(range(1, 7), (88, 74, 92, 68, 84, 78)))
    return (f'<div style="position:relative;width:330px;height:410px"><div style="position:absolute;left:52px;top:0;width:264px;height:366px;background:{PAPER2};border-radius:6px;transform:rotate(6deg);box-shadow:{SH}"></div>'
            f'<div style="position:absolute;left:0;top:18px;width:278px;height:380px;background:#FFFDF8;border-radius:6px;transform:rotate(-3deg);box-shadow:{SH};padding:22px 22px;box-sizing:border-box">'
            f'<div style="display:flex;justify-content:space-between;align-items:center">{wm(12)}<span style="font-family:{MONO};font-size:8px;color:{MUTED}">.DOCX</span></div>'
            f'<div style="height:3px;width:34px;background:{acc};margin:16px 0 10px"></div>'
            f'<div style="font-family:{D};font-size:22px;line-height:1.02;color:{INK}">{escape(p["name"])}</div>{items}</div></div>')


MOCK = {"pdf": mock_pdf, "xlsx": mock_xlsx, "docx": mock_docx, "chat": mock_chat}
FMTL = {"pdf": "PDF blueprint", "xlsx": "Excel workbook", "docx": "Word template"}


def mockup(p, cfg):
    kind = "chat" if p["cat"] == "agents" and p["fmt"] == "pdf" else p["fmt"]
    return MOCK[kind](p, cfg, CAT[p["cat"]]), kind


# ---------------------------------------------------------------- covers (1280×720)
def cover(E, cfg, p):
    acc = CAT[p["cat"]]
    n = len(p["name"])
    fs = 80 if n < 18 else (70 if n < 25 else 60)
    mock, kind = mockup(p, cfg)
    zoom = {"xlsx": 1.3, "chat": 1.18}.get(kind, 1.28)
    return (f'<div style="position:absolute;right:-60px;top:50%;width:700px;height:700px;margin-top:-350px;border-radius:50%;background:{PAPER2}"></div>'
            f'<div style="position:absolute;inset:0;padding:54px 62px;display:flex;gap:30px;font-family:{T}">'
            f'<div style="flex:1.1;display:flex;flex-direction:column;min-width:0">'
            f'<div style="display:flex;align-items:center;justify-content:space-between">{wm(28)}<span style="font-family:{MONO};font-size:14px;color:{MUTED}">DV-{p["id"]:02d}</span></div>'
            f'<div style="display:flex;align-items:center;gap:10px;margin-top:58px;font-size:15px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:{MUTED}">'
            f'<i style="width:10px;height:10px;border-radius:50%;background:{acc}"></i>{escape(cfg.CATEGORIES[p["cat"]])}</div>'
            f'<div style="font-family:{D};font-size:{fs}px;line-height:1.0;color:{INK};margin-top:14px;letter-spacing:.003em">{escape(p["name"])}</div>'
            f'<div style="font-size:23px;line-height:1.4;color:#4A463F;margin-top:16px;max-width:540px">{escape(p["tagline"])}</div>'
            f'<div style="margin-top:auto;display:flex;align-items:center;gap:16px">'
            f'<span style="background:{INK};color:#fff;border-radius:999px;padding:10px 20px;font-family:{D};font-size:28px;letter-spacing:.02em">{E.money(cfg, p["price"])}</span>'
            f'<span style="font-size:17px;font-weight:600;color:{MUTED}">{FMTL[p["fmt"]]} · instant delivery</span></div></div>'
            f'<div style="flex:1;display:flex;align-items:center;justify-content:center"><div style="zoom:{zoom}">{mock}</div></div></div>'), PAPER


def banner(E, cfg, key, w, h, fan_src):
    b = cfg.BRAND
    wide = w > h * 1.4
    if wide:
        u = min(h, w * 0.42)
        cw = int(w * 0.24)
        fan = "".join(f'<img src="{s}" style="position:absolute;width:{cw}px;left:{[0, .44, .2][i]*cw:.0f}px;top:{[0, .22, .46][i]*cw:.0f}px;transform:rotate({[-5, 4, -1][i]}deg);border-radius:10px;box-shadow:{SH}">' for i, s in enumerate(fan_src))
        body = (f'<div style="position:absolute;inset:0;display:flex;align-items:center;padding:0 {int(w*0.06)}px;font-family:{T}"><div style="width:50%">'
                f'{wm(int(u*0.13), sub=True)}<div style="font-family:{D};font-size:{int(u*0.13)}px;line-height:1.02;color:{INK};margin-top:{int(u*0.09)}px">{acc_text(b["banner_line"])}</div>'
                f'<div style="font-size:{int(u*0.042)}px;color:{MUTED};margin-top:{int(u*0.04)}px">{escape(b["banner_sub"])}</div></div></div>'
                f'<div style="position:absolute;right:{int(w*0.04)}px;top:{int(h*0.5 - cw*0.4)}px;width:{int(cw*1.48)}px;height:{int(cw*0.95)}px">{fan}</div>')
        return f'<div style="position:absolute;right:-{int(h*0.2)}px;top:50%;width:{int(h*1.5)}px;height:{int(h*1.5)}px;margin-top:-{int(h*0.75)}px;border-radius:50%;background:{PAPER2}"></div>' + body, PAPER
    u = w * 0.62
    cw = int(w * 0.62)
    fan = "".join(f'<img src="{s}" style="position:absolute;width:{cw}px;left:{[0, .36, .16][i]*cw:.0f}px;top:{[0, .32, .64][i]*cw:.0f}px;transform:rotate({[-5, 4, -1][i]}deg);border-radius:12px;box-shadow:{SH}">' for i, s in enumerate(fan_src))
    body = (f'<div style="position:absolute;inset:0;padding:{int(h*0.09)}px {int(w*0.08)}px;font-family:{T}">{wm(int(u*0.17), sub=True)}'
            f'<div style="font-family:{D};font-size:{int(u*0.16)}px;line-height:1.02;color:{INK};margin-top:{int(u*0.12)}px">{acc_text(b["banner_line"])}</div>'
            f'<div style="font-size:{int(u*0.055)}px;color:{MUTED};margin-top:{int(u*0.05)}px">{escape(b["banner_sub"])}</div></div>'
            f'<div style="position:absolute;left:{int((w - cw*1.36)/2)}px;top:{int(h*0.47)}px;width:{int(cw*1.36)}px;height:{int(cw*1.3)}px">{fan}</div>'
            f'<div style="position:absolute;left:{int(w*0.08)}px;right:{int(w*0.08)}px;bottom:{int(h*0.05)}px;display:flex;justify-content:space-between;border-top:2px solid {INK};padding-top:20px;font-family:{T};font-size:{int(w*0.032)}px;font-weight:600;color:{INK}">'
            f'<span>Order on WhatsApp</span><span>{escape(b["handle"])}</span></div>')
    return f'<div style="position:absolute;left:50%;top:58%;width:{int(w*1.3)}px;height:{int(w*1.3)}px;margin-left:-{int(w*0.65)}px;border-radius:50%;background:{PAPER2}"></div>' + body, PAPER


# ---------------------------------------------------------------- posts & ads (1080×1350)
def creative(E, cfg, it, cov):
    b = cfg.BRAND
    k = it["kind"]
    dark = it.get("dark", False)
    bg, fg, mu, ln = (INK, "#EDEAE3", "#A39E93", "#2C2B28") if dark else (PAPER, INK, MUTED, LINE)
    acc = CAT.get(it.get("cat"), ACC)
    top = (f'<div style="display:flex;align-items:center">{wm(40, fg)}'
           f'<span style="margin-left:auto;display:inline-flex;align-items:center;gap:10px;font-family:{T};font-size:21px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:{mu}">'
           f'<i style="width:11px;height:11px;border-radius:50%;background:{acc}"></i>{escape(it.get("tag", k))}</span></div>')
    head = f'<div style="font-family:{D};font-size:{it.get("size", 112)}px;line-height:1.0;color:{fg};letter-spacing:.003em">{acc_text(it["head"], acc)}</div>'
    sub = f'<div style="font-family:{T};font-size:31px;line-height:1.42;color:{mu};max-width:880px">{escape(it["sub"])}</div>' if it.get("sub") else ""
    foot = (f'<div style="display:flex;align-items:center;border-top:2px solid {fg};padding-top:22px;font-family:{T};font-size:23px;font-weight:600;color:{fg}">'
            f'<span>{escape(b["handle"])}</span><span style="margin-left:auto">{escape(it.get("foot", "Order on WhatsApp · instant delivery"))}</span></div>')

    def frame(inner):
        deco = f'<div style="position:absolute;right:-260px;bottom:-200px;width:860px;height:860px;border-radius:50%;background:{"#1B1A18" if dark else PAPER2}"></div>'
        return (f'{deco}<div style="position:relative;height:100%;box-sizing:border-box;padding:64px 66px 54px;display:flex;flex-direction:column;gap:30px;font-family:{T}">{top}{head}{sub}'
                f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0">{inner}</div>{foot}</div>'), bg

    card_bg = "#1B1A18" if dark else CARD
    if k == "flow":
        rows = "".join(f'<div style="display:flex;gap:26px;align-items:center;background:{INK if kk == "ai" and not dark else (ACC if kk == "ai" else card_bg)};'
                       f'border-radius:22px;padding:28px 32px;box-shadow:{SH if not dark else "none"}">'
                       f'<span style="font-family:{D};font-size:54px;color:{"#fff" if kk == "ai" else acc};width:44px">{i+1}</span>'
                       f'<div><div style="font-size:19px;letter-spacing:.14em;text-transform:uppercase;font-weight:600;color:{"rgba(255,255,255,.7)" if kk == "ai" else mu}">{NODE.get(kk, kk)}</div>'
                       f'<div style="font-size:35px;font-weight:700;margin-top:4px;color:{"#fff" if kk == "ai" else fg}">{escape(t)}</div></div></div>' for i, (kk, t) in enumerate(it["nodes"]))
        return frame(f'<div style="display:grid;gap:18px;max-width:820px">{rows}</div>')
    if k == "list":
        rows = "".join(f'<div style="display:flex;gap:28px;align-items:baseline;padding:22px 0;border-top:2px solid {ln}">'
                       f'<span style="font-family:{D};font-size:46px;color:{acc};width:60px">{i+1:02d}</span><span style="font-size:37px;font-weight:600;color:{fg}">{escape(x)}</span></div>' for i, x in enumerate(it["items"]))
        return frame(f'<div style="border-bottom:2px solid {ln}">{rows}</div>')
    if k == "compare":
        l, r = it["left"], it["right"]
        L = "".join(f'<div style="padding:20px 0;border-top:2px solid {ln};font-size:29px;color:{mu}">{escape(a)}</div>' for a, _ in it["rows"])
        R = "".join(f'<div style="padding:20px 0;border-top:2px solid #E8E3D8;font-size:29px;font-weight:700;color:{INK}">{escape(c)}</div>' for _, c in it["rows"])
        return frame(f'<div style="display:grid;grid-template-columns:1fr 1.15fr;gap:26px;align-items:start">'
                     f'<div style="padding:28px 6px"><div style="font-family:{D};font-size:40px;color:{mu};margin-bottom:12px">{escape(l)}</div>{L}</div>'
                     f'<div style="background:{CARD};border-radius:26px;padding:28px 30px;box-shadow:{SH}"><div style="font-family:{D};font-size:40px;color:{INK};margin-bottom:12px">{escape(r)}</div>{R}</div></div>')
    if k == "product":
        p = next(x for x in cfg.PRODUCTS if x["slug"] == it["product"])
        inner = (f'<img src="{cov(p["slug"])}" style="width:100%;border-radius:22px;display:block;box-shadow:{SH}">'
                 f'<div style="display:flex;align-items:center;gap:20px;margin-top:40px"><div style="font-family:{D};font-size:96px;line-height:1;color:{fg}">{E.money(cfg, p["price"])}</div>'
                 f'<span style="font-size:24px;color:{mu};max-width:260px;line-height:1.3">one-time · instant delivery</span>'
                 f'<span style="margin-left:auto;background:{fg};color:{bg};border-radius:999px;padding:22px 34px;font-weight:700;font-size:28px">{escape(it.get("cta", "Order now"))} →</span></div>')
        return frame(inner)
    if k == "offer":
        thumbs = "".join(f'<img src="{cov(p["slug"])}" style="width:100%;border-radius:10px;display:block;box-shadow:0 12px 24px -16px rgba(0,0,0,.6)">' for p in cfg.PRODUCTS[:9])
        total = sum(p["price"] for p in cfg.PRODUCTS)
        inner = (f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:14px;transform:rotate(-2deg)">{thumbs}</div>'
                 f'<div style="display:flex;align-items:center;gap:22px;margin-top:44px"><div style="font-family:{D};font-size:112px;line-height:1;color:{fg}">{E.money(cfg, cfg.BUNDLE["price"])}</div>'
                 f'<span style="font-size:24px;color:{mu};line-height:1.3">all 25 · {E.money(cfg, total)}<br>if bought one by one</span>'
                 f'<span style="margin-left:auto;background:{ACC};color:#fff;border-radius:999px;padding:22px 34px;font-weight:700;font-size:28px">{escape(it.get("cta", "Order"))} →</span></div>')
        return frame(inner)
    if k == "brand":
        rows = "".join(f'<div style="display:flex;align-items:center;gap:22px;padding:22px 0;border-top:2px solid {ln}"><span style="font-family:{D};font-size:30px;color:{mu};width:52px">0{i+1}</span>'
                       f'<i style="width:14px;height:14px;border-radius:50%;background:{CAT[c]}"></i><span style="font-family:{D};font-size:48px;color:{fg}">{escape(n)}</span>'
                       f'<span style="margin-left:auto;font-size:24px;color:{mu}">{sum(1 for p in cfg.PRODUCTS if p["cat"] == c)} products</span></div>' for i, (c, n) in enumerate(cfg.CATEGORIES.items()))
        return frame(f'<div style="border-bottom:2px solid {ln}">{rows}</div>')
    raise ValueError(k)
