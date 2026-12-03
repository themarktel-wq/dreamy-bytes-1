"""Concept: terminal — dark code windows, prompt → output, file trees, diffs, deploy logs, JSON, test runs, status bars.
Mono type, syntax colours, generic editor/terminal chrome (no real-product UIs)."""
import re
from html import escape

MONO = "'JetBrains Mono',ui-monospace,Menlo,monospace"
SYN = dict(k="#C792EA", s="#C3E88D", c="#6B7A8F", f="#82AAFF", n="#F78C6C", g="#3DFFA2", r="#FF6B6B", y="#FFD166", d="#8A97A8", w="#F2F5F8", b="#7AA2FF")
PANEL, LINE, BG2 = "#111821", "#243142", "#0B1016"


def _c(cfg):
    b = cfg.BRAND
    return b["primary"], b["accent"], b["highlight"], b["ink"], b["paper"], b["soft"]


def tok(text):
    """Mini markup: {k:keyword} {s:string} {c:comment} {f:fn} {n:number} {g:green} {r:red} {y:yellow} {d:dim} {w:white} {b:blue} {h:highlight-block}."""
    out, i = "", 0
    for m in re.finditer(r"\{([kscfngrydwbh]):([^{}]*)\}", text):
        out += escape(text[i:m.start()])
        t, v = m.group(1), escape(m.group(2))
        if t == "h":
            out += f'<span style="background:{SYN["y"]};color:{BG2};padding:0 .2em;border-radius:3px">{v}</span>'
        else:
            out += f'<span style="color:{SYN[t]}">{v}</span>'
        i = m.end()
    return out + escape(text[i:])


def hlm(E, text, color=None):
    """[[x]] in headlines → green 'selected' block."""
    s = escape(text)
    return re.sub(r"\[\[(.+?)\]\]", lambda m: f'<span style="color:{color or SYN["g"]}">{m.group(1)}</span>', s)


def dots(sz=14):
    return "".join(f'<span style="width:{sz}px;height:{sz}px;border-radius:50%;background:{c};display:inline-block"></span>' for c in ("#FF5F57", "#FEBC2E", "#28C840"))


def win(title, inner, fs=22, pad=30, tabs=None, bg=PANEL, style=""):
    t = (f'<div style="display:flex;align-items:center;gap:{fs*0.45:.0f}px;padding:{fs*0.55:.0f}px {fs*0.8:.0f}px;border-bottom:1px solid {LINE};background:#0E141C">'
         f'<span style="display:flex;gap:{fs*0.35:.0f}px">{dots(fs*0.6)}</span>'
         + (("".join(f'<span style="font-family:{MONO};font-size:{fs*0.7:.0f}px;padding:{fs*0.15:.0f}px {fs*0.6:.0f}px;border-radius:6px;'
                     f'{"background:" + PANEL + ";color:" + SYN["w"] if i == 0 else "color:" + SYN["d"]}">{escape(x)}</span>' for i, x in enumerate(tabs))) if tabs else "")
         + f'<span style="margin-left:auto;font-family:{MONO};font-size:{fs*0.68:.0f}px;color:{SYN["d"]}">{escape(title)}</span></div>')
    return (f'<div style="background:{bg};border:1px solid {LINE};border-radius:{fs*0.6:.0f}px;overflow:hidden;box-shadow:0 30px 70px -30px rgba(0,0,0,.7);{style}">'
            f'{t}<div style="padding:{pad}px;font-family:{MONO};font-size:{fs}px;line-height:1.55;color:{SYN["w"]}">{inner}</div></div>')


def code(lines, fs=22, nums=True, start=1):
    rows = ""
    for i, ln in enumerate(lines):
        cls = ""
        if ln.startswith("+ "):
            cls, ln = "background:rgba(61,255,162,.10);", "{g:+ }" + ln[2:]
        elif ln.startswith("- "):
            cls, ln = "background:rgba(255,107,107,.10);", "{r:- }" + ln[2:]
        n = f'<span style="color:{SYN["c"]};width:{fs*1.8:.0f}px;flex:none;text-align:right;padding-right:{fs*0.8:.0f}px;opacity:.8">{start+i}</span>' if nums else ""
        rows += f'<div style="display:flex;{cls}white-space:pre-wrap;word-break:break-word">{n}<span style="flex:1">{tok(ln) or "&nbsp;"}</span></div>'
    return f'<div style="font-family:{MONO};font-size:{fs}px;line-height:1.6">{rows}</div>'


def tree(items, fs=22, note_color=None):
    """items: (depth, name, note) — depth 0 = root."""
    rows = ""
    for idx, (d, name, note) in enumerate(items):
        last = True
        for x in items[idx+1:]:
            if x[0] < d:
                break
            if x[0] == d:
                last = False
                break
        pre = "" if d == 0 else ("│   " * (d - 1)) + ("└── " if last else "├── ")
        folder = name.endswith("/")
        rows += (f'<div style="display:flex;gap:{fs*0.8:.0f}px;align-items:baseline;white-space:pre"><span><span style="color:{SYN["c"]}">{pre}</span>'
                 f'<span style="color:{SYN["b"] if folder else SYN["w"]};{"font-weight:700" if folder else ""}">{escape(name)}</span></span>'
                 + (f'<span style="margin-left:auto;white-space:normal;text-align:right;color:{note_color or SYN["c"]};font-size:{fs*0.8:.0f}px">// {escape(note)}</span>' if note else "") + '</div>')
    return f'<div style="font-family:{MONO};font-size:{fs}px;line-height:1.75">{rows}</div>'


def log(lines, fs=22):
    """lines: (status, text, meta) status in ok/run/warn/err/info."""
    sym = dict(ok=("✓", SYN["g"]), run=("›", SYN["b"]), warn=("!", SYN["y"]), err=("✗", SYN["r"]), info=("·", SYN["d"]))
    return "".join(f'<div style="display:flex;gap:{fs*0.7:.0f}px;align-items:baseline;padding:{fs*0.18:.0f}px 0"><span style="color:{sym[s][1]};font-weight:800;width:{fs*0.9:.0f}px;flex:none">{sym[s][0]}</span>'
                   f'<span style="flex:1">{tok(t)}</span>' + (f'<span style="color:{SYN["c"]};font-size:{fs*0.8:.0f}px">{escape(m)}</span>' if m else "") + '</div>'
                   for s, t, m in lines)


def prompt(cmd, fs=22, user="you@shipforge", path="~/project"):
    return (f'<div style="white-space:pre-wrap"><span style="color:{SYN["g"]};font-weight:700">{escape(user)}</span><span style="color:{SYN["d"]}">:</span>'
            f'<span style="color:{SYN["b"]}">{escape(path)}</span><span style="color:{SYN["d"]}">$ </span>{tok(cmd)}</div>')


def cursor(fs, color=None):
    return f'<span style="display:inline-block;width:{fs*0.55:.0f}px;height:{fs*0.95:.0f}px;background:{color or SYN["g"]};vertical-align:-{fs*0.12:.0f}px;margin-left:{fs*0.1:.0f}px"></span>'


def gridbg(color="#1B2532", step=36):
    return (f'<div style="position:absolute;inset:0;background-image:radial-gradient({color} 1.4px,transparent 1.6px);background-size:{step}px {step}px;opacity:.9"></div>'
            f'<div style="position:absolute;inset:0;background:radial-gradient(120% 70% at 85% 0%,rgba(61,255,162,.10),transparent 60%),radial-gradient(90% 60% at 0% 100%,rgba(122,162,255,.10),transparent 60%)"></div>')


def slug_file(p):
    ext = {"pdf": "pdf", "xlsx": "xlsx", "docx": "docx"}.get(p["fmt"], p["fmt"])
    return f'{p["id"]:02d}-{p["slug"]}.{ext}'


# ---------------------------------------------------------------- covers & banners
def cover(E, cfg, p):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    bg, fg, ac = cfg.CAT_STYLE[p["cat"]]
    fmt = p.get("fmt_label") or E.FMT.get(p["fmt"], p["fmt"])
    fs = 70 if len(p["name"]) < 22 else (60 if len(p["name"]) < 32 else 52)
    inc = "".join(f'<div style="padding:4px 0"><span style="color:{SYN["g"]}">✓</span> {escape(x)}</div>' for x in p["includes"][:4])
    left = (prompt(f"cat {{s:README.md}}", 23, path=f"~/{p['cat']}") +
            f'<div style="font-family:{MONO};font-weight:800;font-size:{fs}px;line-height:1.08;color:#fff;margin:18px 0 12px;letter-spacing:-.02em"><span style="color:{ac}"># </span>{escape(p["name"])}</div>'
            f'<div style="font-size:24px;color:{SYN["c"]};line-height:1.45">// {escape(p["tagline"])}</div>'
            f'<div style="margin-top:22px;font-size:27px;line-height:1.5;color:{SYN["w"]}">{inc}</div>')
    short = "-".join(p["slug"].split("-")[:2])[:16]
    files = [(0, f"{p['id']:02d}-{short}/", ""), (1, f"{short}.{p['fmt']}", ""), (1, "README.md", ""), (1, "examples/", ""), (2, "sample-1", ""), (1, "LICENSE.txt", "")]
    right = (f'<div style="font-size:15px;color:{SYN["d"]};letter-spacing:.12em;text-transform:uppercase;margin-bottom:10px">Explorer</div>{tree(files, 19)}'
             f'<div style="margin-top:auto;border:1px solid {LINE};border-radius:10px;padding:14px 16px;font-size:19px;color:{SYN["d"]}">'
             f'<div><span style="color:{SYN["k"]}">format</span>: <span style="color:{SYN["s"]}">"{escape(fmt)}"</span></div>'
             f'<div><span style="color:{SYN["k"]}">module</span>: <span style="color:{SYN["n"]}">{p["id"]:02d}</span><span style="color:{SYN["d"]}"> / 12</span></div></div>')
    inner = (f'<div style="display:flex;gap:30px;height:100%"><div style="flex:1;min-width:0;display:flex;flex-direction:column">{left}'
             f'<div style="margin-top:auto">{prompt("", 22, path="~/" + p["cat"])}{cursor(22)}</div></div>'
             f'<div style="width:330px;flex:none;border-left:1px solid {LINE};padding-left:26px;display:flex;flex-direction:column">{right}</div></div>')
    w = win(f'{cfg.BRAND["wordmark"]} — {p["slug"][:26]}', inner, 20, 30, tabs=["README.md", slug_file(p)[:24]], style="height:100%;box-sizing:border-box;display:flex;flex-direction:column")
    w = w.replace(f'<div style="padding:30px;font-family', f'<div style="flex:1;min-height:0;padding:30px;font-family', 1)
    return (f'{gridbg()}<div style="position:absolute;inset:34px 40px;display:flex;flex-direction:column">{w}</div>'
            f'<div style="position:absolute;left:40px;right:40px;top:34px;height:4px;background:{ac};border-radius:4px 4px 0 0"></div>'), BG2


def banner(E, cfg, key, w, h, fan_src):
    b = cfg.BRAND
    wide = w > h * 1.4
    u = min(h, w * 0.4) if wide else w * 0.5
    fs = max(12, int(u * (0.045 if wide else 0.036)))
    logl = log([("run", "{d:prompt:} \"booking site for a clinic\"", ""), ("ok", "pages, form, database", ""), ("ok", "mobile + SEO checks", ""),
                ("ok", "{g:live} → yoursite.netlify.app", "")], fs)
    term = win("terminal", logl, fs, int(fs * 1.2))
    head = (f'<div style="font-family:{MONO};font-weight:800;font-size:{int(u*0.12)}px;line-height:1.05;color:#fff;letter-spacing:-.03em">'
            f'<span style="color:{SYN["g"]}">&gt; </span>{hlm(E, b["banner_line"])}{cursor(int(u*0.12))}</div>'
            f'<div style="font-family:{MONO};font-size:{int(u*0.042)}px;color:{SYN["c"]};margin-top:{int(u*0.03)}px">// {escape(b["banner_sub"])}</div>')
    brand = f'<div style="margin-bottom:{int(u*0.04)}px">{E.brand_html(cfg, int(u*0.07), int(u*0.06), "#fff")}</div>'
    if wide:
        body = (f'<div style="position:absolute;inset:0;display:flex;align-items:center;gap:{int(w*0.04)}px;padding:0 {int(w*0.06)}px">'
                f'<div style="flex:1.15">{brand}{head}</div><div style="flex:1;max-width:{int(u*1.4)}px">{term}</div></div>')
    else:
        body = (f'<div style="position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;gap:{int(h*0.05)}px;padding:0 {int(w*0.08)}px">'
                f'<div>{brand}{head}</div>{term}</div>')
    return gridbg() + body, BG2


# ---------------------------------------------------------------- posts & ads
def creative(E, cfg, it, cov):
    pri, acc, hi, ink, paper, soft = _c(cfg)
    b = cfg.BRAND
    k = it["kind"]
    fs = it.get("fs", 26)
    head = (f'<div style="font-family:{MONO};font-weight:800;font-size:{it.get("size", 74)}px;line-height:1.08;color:#fff;letter-spacing:-.03em">'
            f'{hlm(E, it["head"])}</div>')
    sub = f'<div style="font-family:{MONO};font-size:27px;line-height:1.45;color:{SYN["c"]}">// {escape(it["sub"])}</div>' if it.get("sub") else ""
    tag = (f'<div style="display:flex;align-items:center;gap:14px;font-family:{MONO};font-size:22px;color:{SYN["d"]}">'
           f'<span style="color:{SYN["g"]};font-weight:700">{escape(b["wordmark"])}</span><span>~/{escape(it.get("path", "posts"))}</span>'
           f'<span style="margin-left:auto;border:1px solid {LINE};border-radius:999px;padding:6px 16px;color:{SYN["y"]}">{escape(it.get("tag", "#" + k))}</span></div>')
    foot = (f'<div style="display:flex;align-items:center;gap:22px;background:{acc};color:{BG2};font-family:{MONO};font-weight:700;font-size:20px;padding:12px 22px;border-radius:10px">'
            f'<span>⎇ main</span><span>● {escape(b["name"])}</span><span style="margin-left:auto">{escape(it.get("foot", b["handle"]))}</span><span>UTF-8</span></div>')

    ZD = dict(prompt=1.32, json=1.12, diff=1.22, log=1.38, tests=1.3, error=1.12, tree=1.3, offer=1.05, product=1.12)

    def frame(inner, z=None):
        z = z or ZD.get(k, 1)
        return (f'{gridbg()}<div style="position:relative;height:100%;box-sizing:border-box;padding:58px 62px 50px;display:flex;flex-direction:column;gap:26px">'
                f'{tag}{head}{sub}<div style="flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0"><div style="zoom:{it.get("zoom", z)}">{inner}</div></div>{foot}</div>'), BG2

    if k == "prompt":
        u = (f'<div style="display:flex;gap:16px;align-items:flex-start"><span style="background:{SYN["b"]};color:{BG2};font-weight:800;border-radius:8px;padding:2px 12px">YOU</span>'
             f'<div style="flex:1;color:#fff">{tok(it["ask"])}</div></div>')
        a = (f'<div style="display:flex;gap:16px;align-items:flex-start;margin-top:24px"><span style="background:{SYN["g"]};color:{BG2};font-weight:800;border-radius:8px;padding:2px 12px">AI</span>'
             f'<div style="flex:1">{log(it["out"], fs)}</div></div>')
        return frame(win(it.get("title", "ai-builder · chat"), u + a, fs, 34))
    if k == "tree":
        return frame(win(it.get("title", "explorer"), tree(it["items"], fs), fs, 34))
    if k == "diff":
        blocks = ""
        for label, lines in it["blocks"]:
            blocks += f'<div style="color:{SYN["c"]};margin:{8 if blocks else 0}px 0 8px">@@ {escape(label)} @@</div>{code(lines, fs, nums=False)}'
        return frame(win(it.get("title", "prompt.diff"), blocks, fs, 30))
    if k == "log":
        body = prompt(it.get("cmd", "forge run method"), fs) + f'<div style="margin-top:14px">{log(it["lines"], fs)}</div>'
        if it.get("done"):
            body += f'<div style="margin-top:18px;border-top:1px dashed {LINE};padding-top:16px;color:{SYN["g"]};font-weight:700">{tok(it["done"])}</div>'
        return frame(win(it.get("title", "terminal"), body, fs, 34))
    if k == "json":
        big = "".join(f'<div style="flex:1;border:1px solid {LINE};border-radius:14px;padding:24px 26px;background:{PANEL}">'
                      f'<div style="font-family:{MONO};font-weight:800;font-size:{it.get("big_fs", 80)}px;line-height:1;color:{[SYN["g"], SYN["y"], SYN["b"]][i]}">{escape(v)}</div>'
                      f'<div style="font-family:{MONO};font-size:22px;color:{SYN["w"]};margin-top:12px;line-height:1.4">{escape(l)}</div></div>' for i, (v, l) in enumerate(it["bigs"]))
        body = prompt(it.get("cmd", "curl -s facts.json | jq"), fs) + f'<div style="margin-top:12px">{code(it["json"], fs - 2, nums=False)}</div>'
        return frame(f'<div style="display:flex;gap:18px;margin-bottom:24px">{big}</div>' + win("facts.json", body, fs - 2, 28)
                     + f'<div style="font-family:{MONO};font-size:19px;color:{SYN["c"]};margin-top:14px">// source: {escape(it["source"])}</div>')
    if k == "tests":
        rows = log([("ok" if ok else "err", t, m) for ok, t, m in it["tests"]], fs)
        p_ = sum(1 for x in it["tests"] if x[0])
        f_ = len(it["tests"]) - p_
        summ = (f'<div style="margin-top:18px;border-top:1px dashed {LINE};padding-top:16px"><span style="background:{SYN["r"] if f_ else SYN["g"]};color:{BG2};font-weight:800;padding:2px 12px;border-radius:6px">'
                f'{"FAIL" if f_ else "PASS"}</span>  <span style="color:{SYN["g"]}">{p_} passed</span>, <span style="color:{SYN["r"]}">{f_} failed</span>'
                + (f'<div style="margin-top:10px;color:{SYN["y"]}">{tok(it["note"])}</div>' if it.get("note") else "") + '</div>')
        return frame(win(it.get("title", "pre-launch checks"), prompt(it.get("cmd", "forge check --before-client"), fs) + f'<div style="margin-top:14px">{rows}</div>' + summ, fs, 32))
    if k == "error":
        err = win("terminal", prompt(it.get("cmd", "npm run dev"), fs) + f'<div style="color:{SYN["r"]};margin-top:10px">{tok(it["err"])}</div>', fs, 26, bg="#1A1013")
        fix = win("ai-builder · chat", f'<div style="color:{SYN["c"]}">// fix prompt</div><div style="color:#fff">{tok(it["fix"])}</div>', fs, 26)
        ok = win("terminal", log(it["ok"], fs), fs, 26)
        arrow = f'<div style="text-align:center;font-family:{MONO};font-size:34px;color:{SYN["d"]};line-height:1.2;padding:6px 0">↓</div>'
        return frame(err + arrow + fix + arrow + ok)
    if k == "product":
        p = next(x for x in cfg.PRODUCTS if x["slug"] == it["product"])
        inc = "".join(f'<div><span style="color:{SYN["g"]}">✓</span> {escape(x)}</div>' for x in p["includes"][:4])
        body = (prompt(f"cat {{s:{p['slug'][:24]}/README.md}}", fs - 2) +
                f'<div style="font-weight:800;font-size:{fs*1.45:.0f}px;line-height:1.15;color:#fff;margin:16px 0 10px"><span style="color:{SYN["g"]}"># </span>{escape(p["name"])}</div>'
                f'<div style="color:{SYN["c"]};line-height:1.5">// {escape(p["desc"])}</div>'
                f'<div style="margin-top:18px;line-height:1.75">{inc}</div>'
                f'<div style="margin-top:22px;display:flex;align-items:center;justify-content:space-between;border-top:1px dashed {LINE};padding-top:20px">'
                f'<div><div style="color:{SYN["d"]};text-decoration:line-through;font-size:{fs*0.85:.0f}px">{E.money(cfg, p["mrp"])}</div>'
                f'<div style="font-weight:800;font-size:{fs*2.3:.0f}px;line-height:1;color:{SYN["y"]}">{E.money(cfg, p["price"])}</div></div>'
                f'<span style="background:{SYN["g"]};color:{BG2};font-weight:800;padding:18px 26px;border-radius:10px;font-size:{fs*0.95:.0f}px">{escape(it.get("cta", "Order now"))} →</span></div>')
        it2 = dict(it, path=f'{p["cat"]}/{p["id"]:02d}', tag=it.get("tag", E.FMT.get(p["fmt"], p["fmt"]).split(" ")[0]))
        tag = (f'<div style="display:flex;align-items:center;gap:14px;font-family:{MONO};font-size:22px;color:{SYN["d"]}">'
               f'<span style="color:{SYN["g"]};font-weight:700">{escape(b["wordmark"])}</span><span>~/{escape(it2["path"])}</span>'
               f'<span style="margin-left:auto;border:1px solid {LINE};border-radius:999px;padding:6px 16px;color:{SYN["y"]}">{escape(it2["tag"])}</span></div>')
        return frame(win(slug_file(p)[:34], body, fs, 34))
    if k == "offer":
        deps = "".join(f'<div style="display:flex;justify-content:space-between;gap:10px"><span><span style="color:{SYN["s"]}">"{escape(p["slug"][:30])}"</span><span style="color:{SYN["d"]}">:</span></span>'
                       f'<span style="color:{SYN["n"]}">"{E.money(cfg, p["mrp"])}"</span></div>' for p in cfg.PRODUCTS)
        body = (f'<div style="color:{SYN["d"]}">{{</div><div style="padding-left:28px"><div><span style="color:{SYN["s"]}">"name"</span>: <span style="color:{SYN["y"]}">"{escape(cfg.BUNDLE["name"])}"</span>,</div>'
                f'<div><span style="color:{SYN["s"]}">"includes"</span>: {{</div><div style="padding-left:28px;font-size:{fs*0.78:.0f}px;line-height:1.6">{deps}</div><div>}},</div></div>'
                f'<div style="color:{SYN["d"]}">}}</div>'
                f'<div style="margin-top:20px;display:flex;align-items:center;justify-content:space-between;border-top:1px dashed {LINE};padding-top:18px">'
                f'<div><div style="color:{SYN["d"]};text-decoration:line-through">{E.money(cfg, cfg.BUNDLE["mrp"])}</div>'
                f'<div style="font-weight:800;font-size:{fs*2.4:.0f}px;line-height:1;color:{SYN["y"]}">{E.money(cfg, cfg.BUNDLE["price"])}</div></div>'
                f'<span style="background:{SYN["g"]};color:{BG2};font-weight:800;padding:18px 26px;border-radius:10px">{escape(it.get("cta", "Order now"))} →</span></div>')
        return frame(win("bundle.json", body, fs, 30))
    raise ValueError(k)


# ---------------------------------------------------------------- site
def hero(E, cfg, img):
    S = cfg.SITE
    body = (prompt("forge new {s:\"clinic booking site\"}", 14) +
            f'<div style="margin-top:8px">{log([("run", "{d:reading spec.md}", "0.4s"), ("ok", "pages: home, services, booking, contact", "6.1s"), ("ok", "form → database table", "3.2s"),
                                               ("ok", "mobile check {g:390px}", "1.0s"), ("warn", "API key in code → moved to {y:.env}", ""), ("ok", "{g:deployed} → yoursite.netlify.app", "8.7s")], 14)}</div>'
            f'<div style="margin-top:10px">{prompt("", 14)}{cursor(14)}</div>')
    files = tree([(0, "clinic-site/", ""), (1, "src/", ""), (2, "pages/", ""), (2, "components/", ""), (1, ".env", ""), (1, "spec.md", ""), (1, "README.md", "")], 13)
    return (f'<div class="tm-hero fade d3"><div class="tm-side">{files}</div><div class="tm-main">{win("terminal — zsh", body, 15, 18)}</div></div>')


def card(E, cfg, p, img):
    S = cfg.SITE
    return (f'<article class="card reveal" data-cat="{p["cat"]}" data-slug="{p["slug"]}" tabindex="0"><div class="tm-bar"><i></i><i></i><i></i><span>{escape(slug_file(p)[:34])}</span></div>'
            f'<div class="thumb"><img src="{img(p)}" alt="{escape(p["name"])}" loading="lazy" width="640" height="360"></div>'
            f'<div class="cb"><div class="ct"><span class="tm-path">~/{escape(p["cat"])}</span>{f"<span class=badge>{escape(p["badge"])}</span>" if p.get("badge") else ""}<span style="margin-left:auto">{p["id"]:02d}/12</span></div>'
            f'<h3>{escape(p["name"])}</h3><p>{escape(p["tagline"])}</p><div class="cf"><span class="price">{E.money(cfg, p["price"])}</span><s>{E.money(cfg, p["mrp"])}</s>'
            f'<button class="btn btn-sm">{escape(S["labels"]["view"])}</button></div></div></article>')


def site_css(E, cfg):
    b = cfg.BRAND
    ink, pri, paper = b["ink"], b["primary"], b["paper"]
    return f"""
body{{background:{paper}}}
h1,h2,h3,.d,.price,.card h3{{font-family:{MONO}!important;letter-spacing:-.03em}}
.ct,.chip,.pill,.btn,.kicker,.tm-path{{font-family:{MONO}}}
.btn{{border-radius:8px;color:{ink};font-weight:700}}.btn.ghost{{color:{ink}}}.bundle .btn{{color:{ink}}}
.hero h1 .hl{{background:none;color:{ink};box-shadow:inset 0 -.32em 0 {pri}}}
.tm-hero{{display:grid;grid-template-columns:185px 1fr;background:{BG2};border-radius:14px;overflow:hidden;border:1px solid {LINE};box-shadow:0 40px 80px -40px rgba(0,0,0,.6)}}
.tm-side{{padding:16px 12px;border-right:1px solid {LINE};background:#0E141C;overflow:hidden}}.tm-main{{padding:14px}}.tm-main>div{{box-shadow:none!important}}
.card{{border-radius:12px;border:1px solid #D3DAE2;overflow:hidden}}.card .thumb{{border-radius:0}}
.tm-bar{{display:flex;align-items:center;gap:6px;background:{BG2};padding:9px 12px;font:12px {MONO};color:{SYN["d"]}}}.tm-bar i{{width:10px;height:10px;border-radius:50%;background:#FF5F57}}
.tm-bar i:nth-child(2){{background:#FEBC2E}}.tm-bar i:nth-child(3){{background:#28C840}}.tm-bar span{{margin-left:auto;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:70%}}
.tm-path{{color:{ink};font-weight:700}}.eyebrow,.kicker{{color:#0E8A55!important}}
.steps>div,.faq details,.chip{{border-radius:10px}}.steps>div{{border-left:4px solid {pri}}}
.chip.on,.chip:hover{{background:{BG2};color:{pri};border-color:{BG2}}}
.bundle{{border-radius:16px;background:{BG2};border:1px solid {LINE}}}
.bundle .pb{{background:#111821!important;border:1px solid {LINE};color:#fff}}.bundle .pb .big{{color:{SYN["y"]}}}.bundle .pb p,.bundle .pb s{{color:{SYN["d"]}}}
@media(max-width:700px){{.tm-hero{{grid-template-columns:1fr}}.tm-side{{display:none}}}}
"""
