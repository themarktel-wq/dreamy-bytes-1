"""Concept: canvas-pro — clean US SaaS-store look. Light tinted backgrounds, white automation 'canvas' cards with
app-step nodes (generic icons, no real logos), success chips. Site: professional catalog cards with meta, conversion PDPs."""
from html import escape
import re

INK, BLUE, MINT, CORAL, MUTED, LINE = "#0E1116", "#2E5BFF", "#14B88F", "#FF6B4A", "#5B6472", "#E6E8EE"
TINT = {"start": ("#EEF2FF", "#DCE3FF", BLUE), "sales": ("#E8FBF4", "#CDF3E5", MINT), "marketing": ("#FFF1EB", "#FFDCCD", CORAL),
        "support": ("#F4EEFF", "#E4D7FF", "#7A4DFF"), "ops": ("#FFF8E5", "#FFEDB8", "#E0A100")}
ICON = {"trigger": ("⚡", "#FF6B4A"), "ai": ("AI", "#2E5BFF"), "crm": ("CRM", "#14B88F"), "sheet": ("▦", "#1F9D55"), "mail": ("@", "#E0A100"),
        "chat": ("✎", "#7A4DFF"), "doc": ("¶", "#5B6472"), "check": ("✓", "#14B88F"), "form": ("☰", "#FF6B4A"), "cal": ("◷", "#2E5BFF")}


def disp(cfg):
    return f"'{cfg.BRAND['display_font']}',Inter,sans-serif"


def hlx(text, color=BLUE):
    return re.sub(r"\[\[(.+?)\]\]", lambda m: f'<span style="color:{color}">{m.group(1)}</span>', escape(text))


def step(kind, label, u=1.0, status=True):
    g, c = ICON.get(kind, ICON["ai"])
    fs = 15 * u
    return (f'<div style="display:flex;align-items:center;gap:{11*u:.0f}px;background:#fff;border:1.5px solid {LINE};border-radius:{12*u:.0f}px;padding:{9*u:.0f}px {11*u:.0f}px;box-shadow:0 {4*u:.0f}px {14*u:.0f}px -{8*u:.0f}px rgba(14,17,22,.25)">'
            f'<span style="flex:none;width:{32*u:.0f}px;height:{32*u:.0f}px;border-radius:{9*u:.0f}px;background:{c};color:#fff;display:grid;place-items:center;font-weight:800;font-size:{(11 if len(g) > 2 else 14)*u:.0f}px;font-family:Inter,sans-serif">{g}</span>'
            f'<span style="font-weight:600;font-size:{fs:.0f}px;color:{INK};line-height:1.25;flex:1">{escape(label)}</span>'
            + (f'<span style="flex:none;font-size:{11*u:.0f}px;font-weight:700;color:{MINT};background:#E8FBF4;border-radius:999px;padding:{3*u:.0f}px {8*u:.0f}px">✓</span>' if status else "") + '</div>')


def canvas(nodes, u=1.0, w=330, title="Workflow · live"):
    rows = []
    for i, (k, t) in enumerate(nodes):
        if i:
            rows.append(f'<div style="width:2px;height:{14*u:.0f}px;margin:0 0 0 {26*u:.0f}px;background:repeating-linear-gradient({LINE} 0 3px,transparent 3px 6px);border-left:2px dashed #C9CEDA"></div>')
        rows.append(step(k, t, u))
    return (f'<div style="width:{w*u:.0f}px;background:#F8F9FB;border:1.5px solid {LINE};border-radius:{18*u:.0f}px;overflow:hidden;box-shadow:0 {30*u:.0f}px {60*u:.0f}px -{24*u:.0f}px rgba(14,17,22,.35)">'
            f'<div style="display:flex;align-items:center;gap:{6*u:.0f}px;padding:{10*u:.0f}px {14*u:.0f}px;background:#fff;border-bottom:1.5px solid {LINE}">'
            + "".join(f'<span style="width:{9*u:.0f}px;height:{9*u:.0f}px;border-radius:50%;background:{c}"></span>' for c in ("#FF5F57", "#FEBC2E", "#28C840"))
            + f'<span style="margin-left:{8*u:.0f}px;font-size:{12*u:.0f}px;font-weight:600;color:{MUTED}">{escape(title)}</span>'
              f'<span style="margin-left:auto;font-size:{11*u:.0f}px;font-weight:700;color:{MINT}">● Active</span></div>'
              f'<div style="padding:{16*u:.0f}px">{"".join(rows)}</div></div>')


# ---------------------------------------------------------------- covers & banners
def cover(E, cfg, p):
    t1, t2, ac = TINT[p["cat"]]
    n = len(p["name"])
    fs = 60 if n < 22 else (52 if n < 30 else 46)
    meta = f'{p.get("setup", "1–2 hrs")} setup · {p.get("level", "Beginner")}'
    return (f'<div style="position:absolute;inset:0;background:linear-gradient(135deg,{t1},{t2})"></div>'
            f'<div style="position:absolute;inset:0;background-image:linear-gradient({LINE}88 1px,transparent 1px),linear-gradient(90deg,{LINE}88 1px,transparent 1px);background-size:40px 40px;opacity:.55"></div>'
            f'<div style="position:absolute;inset:0;padding:52px 58px;display:flex;gap:28px;font-family:Inter,sans-serif">'
            f'<div style="flex:1.1;display:flex;flex-direction:column">'
            f'<div style="display:flex;gap:10px"><span style="background:{INK};color:#fff;font-weight:700;font-size:17px;border-radius:8px;padding:7px 12px">{escape(cfg.CATEGORIES[p["cat"]])}</span>'
            f'<span style="background:#fff;color:{ac};font-weight:700;font-size:17px;border-radius:8px;padding:7px 12px;border:1.5px solid {LINE}">{escape(p.get("kind_label", "Automation kit"))}</span></div>'
            f'<div style="font-family:{disp(cfg)};font-weight:800;font-size:{fs}px;line-height:1.03;letter-spacing:-.035em;color:{INK};margin-top:28px">{escape(p["name"])}</div>'
            f'<div style="font-size:24px;line-height:1.38;color:{MUTED};margin-top:14px">{escape(p["tagline"])}</div>'
            f'<div style="display:flex;flex-direction:column;gap:10px;margin-top:26px">' + "".join(f'<span style="display:flex;gap:10px;align-items:center;font-size:20px;font-weight:600;color:{INK}"><b style="width:24px;height:24px;border-radius:7px;background:{ac};color:#fff;display:grid;place-items:center;font-size:14px">✓</b>{escape(x)}</span>' for x in p["includes"][1:4]) + '</div>'
            f'<div style="margin-top:auto;display:flex;align-items:center;gap:14px"><span style="font-family:{disp(cfg)};font-weight:800;font-size:30px;color:{INK}">{E.money(cfg, p["price"])}</span>'
            f'<span style="font-size:19px;font-weight:600;color:{MUTED}">{escape(meta)}</span></div></div>'
            f'<div style="flex:1;display:flex;align-items:center;justify-content:center">{canvas(p["nodes"], 1.36, 330, p.get("canvas_title", "Workflow · live"))}</div></div>'), t1


def banner(E, cfg, key, w, h, fan_src):
    b = cfg.BRAND
    wide = w > h * 1.4
    u = min(h, w * 0.42) if wide else w * 0.5
    cv = canvas([("form", "New lead submitted"), ("ai", "AI scores + enriches"), ("crm", "CRM updated"), ("mail", "Personal reply drafted")], u / 380, 330)
    head = (f'<div style="margin-bottom:{int(u*0.05)}px">{E.brand_html(cfg, int(u*0.08), int(u*0.065), INK)}</div>'
            f'<div style="font-family:{disp(cfg)};font-weight:800;font-size:{int(u*0.13)}px;line-height:1.03;letter-spacing:-.035em;color:{INK}">{hlx(b["banner_line"])}</div>'
            f'<div style="font-size:{int(u*0.045)}px;color:{MUTED};margin-top:{int(u*0.03)}px">{escape(b["banner_sub"])}</div>')
    bg = f'<div style="position:absolute;inset:0;background:linear-gradient(135deg,#EEF2FF,#E8FBF4)"></div><div style="position:absolute;inset:0;background-image:linear-gradient({LINE} 1px,transparent 1px),linear-gradient(90deg,{LINE} 1px,transparent 1px);background-size:44px 44px;opacity:.5"></div>'
    if wide:
        body = f'<div style="position:absolute;inset:0;display:flex;align-items:center;gap:{int(w*0.05)}px;padding:0 {int(w*0.07)}px;font-family:Inter,sans-serif"><div style="flex:1.3">{head}</div><div style="flex:1;display:flex;justify-content:center">{cv}</div></div>'
    else:
        body = f'<div style="position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:{int(h*0.05)}px;padding:0 {int(w*0.08)}px;font-family:Inter,sans-serif"><div style="width:100%">{head}</div>{cv}</div>'
    return bg + body, "#EEF2FF"


# ---------------------------------------------------------------- posts & ads
def creative(E, cfg, it, cov):
    b = cfg.BRAND
    k = it["kind"]
    t1, t2, ac = TINT[it.get("tint", "start")]
    ZD = {"flow": 1.55, "compare": 1.2, "list": 1.25, "product": 1.0, "offer": 1.1}
    top = (f'<div style="display:flex;align-items:center;gap:14px">{E.brand_html(cfg, 46, 34, INK)}'
           f'<span style="margin-left:auto;background:#fff;border:1.5px solid {LINE};border-radius:999px;padding:7px 16px;font-size:20px;font-weight:700;color:{ac}">{escape(it.get("tag", k))}</span></div>')
    head = f'<div style="font-family:{disp(cfg)};font-weight:800;font-size:{it.get("size", 84)}px;line-height:1.03;letter-spacing:-.035em;word-spacing:.04em;color:{INK}">{hlx(it["head"], ac if ac != "#E0A100" else BLUE)}</div>'
    sub = f'<div style="font-size:30px;line-height:1.4;color:{MUTED}">{escape(it["sub"])}</div>' if it.get("sub") else ""
    foot = f'<div style="display:flex;align-items:center;font-size:21px;font-weight:600;color:{MUTED}"><span>{escape(b["domain"])}</span><span style="margin-left:auto">{escape(it.get("foot", "Instant download"))}</span></div>'

    def frame(inner):
        return (f'<div style="position:absolute;inset:0;background:linear-gradient(160deg,{t1},{t2})"></div><div style="position:absolute;inset:0;background-image:linear-gradient({LINE} 1px,transparent 1px),linear-gradient(90deg,{LINE} 1px,transparent 1px);background-size:54px 54px;opacity:.45"></div>'
                f'<div style="position:relative;height:100%;box-sizing:border-box;padding:56px 60px 48px;display:flex;flex-direction:column;gap:26px;font-family:Inter,sans-serif">{top}{head}{sub}'
                f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;align-items:stretch;min-height:0"><div style="zoom:{it.get("zoom", ZD.get(k, 1))}">{inner}</div></div>{foot}</div>'), t1

    if k == "flow":
        return frame(f'<div style="display:flex;justify-content:center">{canvas([tuple(n) for n in it["nodes"]], 1.0, 560, it.get("title", "Workflow · live"))}</div>')
    if k == "compare":
        L, R = it["left"], it["right"]
        col = lambda h, xs, good: (f'<div style="flex:1;background:{"#fff" if good else "rgba(255,255,255,.55)"};border:1.5px solid {LINE};border-radius:22px;padding:24px">'
                                   f'<div style="font-weight:800;font-size:26px;color:{MINT if good else MUTED};margin-bottom:10px">{escape(h)}</div>'
                                   + "".join(f'<div style="display:flex;gap:10px;padding:9px 0;border-top:1px solid {LINE};font-size:22px;color:{INK if good else MUTED}"><b style="color:{MINT if good else CORAL}">{"✓" if good else "✕"}</b>{escape(x)}</div>' for x in xs) + '</div>')
        return frame(f'<div style="display:flex;gap:18px">{col(L[0], L[1], False)}{col(R[0], R[1], True)}</div>')
    if k == "list":
        rows = "".join(f'<div style="display:flex;gap:18px;align-items:center;padding:15px 0;border-top:{1 if i else 0}px solid {LINE}"><span style="width:44px;height:44px;flex:none;border-radius:12px;background:{BLUE};color:#fff;display:grid;place-items:center;font-weight:800;font-size:20px">{i+1}</span>'
                       f'<span style="font-size:30px;font-weight:600;color:{INK}">{escape(x)}</span></div>' for i, x in enumerate(it["items"]))
        return frame(f'<div style="background:#fff;border:1.5px solid {LINE};border-radius:24px;padding:18px 30px;box-shadow:0 30px 60px -30px rgba(14,17,22,.3)">{rows}</div>')
    if k == "product":
        p = next(x for x in cfg.PRODUCTS if x["slug"] == it["product"])
        inner = (f'<img src="{cov(p["slug"])}" style="width:100%;border-radius:22px;display:block;border:1.5px solid {LINE};box-shadow:0 40px 80px -36px rgba(14,17,22,.45)">'
                 f'<div style="display:flex;align-items:center;gap:18px;margin-top:30px"><div style="font-family:{disp(cfg)};font-weight:800;font-size:84px;line-height:1;color:{INK}">{E.money(cfg, p["price"])}</div>'
                 f'<s style="font-size:30px;color:{MUTED}">{E.money(cfg, p["mrp"])}</s><span style="margin-left:auto;background:{INK};color:#fff;border-radius:14px;padding:20px 28px;font-weight:700;font-size:26px">{escape(it.get("cta", "Get the kit"))} →</span></div>')
        return frame(inner)
    if k == "offer":
        names = "".join(f'<div style="display:flex;justify-content:space-between;padding:7px 0;border-top:1px solid {LINE};font-size:20px;color:{INK}"><span>{escape(p["name"])}</span><span style="color:{MUTED}">{E.money(cfg, p["mrp"])}</span></div>' for p in cfg.PRODUCTS)
        inner = (f'<div style="background:#fff;border:1.5px solid {LINE};border-radius:24px;padding:22px 28px;box-shadow:0 30px 60px -30px rgba(14,17,22,.3)"><div style="font-family:{disp(cfg)};font-weight:800;font-size:30px;color:{INK};margin-bottom:8px">{escape(cfg.BUNDLE["name"])}</div>{names}'
                 f'<div style="display:flex;align-items:center;gap:18px;margin-top:18px"><s style="font-size:28px;color:{MUTED}">{E.money(cfg, cfg.BUNDLE["mrp"])}</s><div style="font-family:{disp(cfg)};font-weight:800;font-size:84px;line-height:1;color:{BLUE}">{E.money(cfg, cfg.BUNDLE["price"])}</div>'
                 f'<span style="margin-left:auto;background:{INK};color:#fff;border-radius:14px;padding:18px 26px;font-weight:700;font-size:25px">{escape(it.get("cta", "Get it"))} →</span></div></div>')
        return frame(inner)
    raise ValueError(k)


# ---------------------------------------------------------------- site
def hero(E, cfg, img):
    picks = [next(x for x in cfg.PRODUCTS if x["slug"] == s) for s in cfg.SITE["hero_slides"]]
    sl = "".join(f'<a class="cp-slide{" on" if i == 0 else ""}" href="products/{p["slug"]}.html"><img src="{img(p)}" alt="{escape(p["name"])}" width="640" height="360"></a>' for i, p in enumerate(picks))
    dots = "".join(f'<button class="cp-dot{" on" if i == 0 else ""}" aria-label="Show {escape(p["name"])}"></button>' for i, p in enumerate(picks))
    return (f'<div class="cp-hero fade d3"><div class="cp-win"><div class="cp-bar"><i></i><i></i><i></i><span>{escape(cfg.BRAND["wordmark"])} · library</span></div>'
            f'<div class="cp-track">{sl}</div></div><div class="cp-dots">{dots}</div>'
            f'<div class="cp-float cp-f1"><b>✓ 16 automation kits</b><span>Zapier · Make · n8n</span></div><div class="cp-float cp-f2"><b>Human-in-the-loop</b><span>review steps built in</span></div></div>')


def card(E, cfg, p, img):
    return (f'<article class="card reveal" data-cat="{p["cat"]}" data-slug="{p["slug"]}" tabindex="0"><a class="cp-link" href="products/{p["slug"]}.html" aria-label="{escape(p["name"])}"></a>'
            f'<div class="thumb"><img src="{img(p)}" alt="{escape(p["name"])} — {escape(p["tagline"])}" loading="lazy" width="640" height="360">{f"<span class=cp-badge>{escape(p["badge"])}</span>" if p.get("badge") else ""}</div>'
            f'<div class="cb"><div class="ct"><span>{escape(cfg.CATEGORIES[p["cat"]])}</span><span style="margin-left:auto">{escape(p.get("level", ""))}</span></div>'
            f'<h3>{escape(p["name"])}</h3><p>{escape(p["tagline"])}</p>'
            f'<ul class="cp-meta"><li>⏱ {escape(p.get("setup", ""))}</li><li>▦ {escape(p.get("files_label", ""))}</li><li>⚙ {escape(p.get("tools_short", ""))}</li></ul>'
            f'<div class="cf"><span class="price">{E.money(cfg, p["price"])}</span><s>{E.money(cfg, p["mrp"])}</s><span class="cp-save">Save {round(100 - 100 * p["price"] / p["mrp"])}%</span>'
            f'<span class="btn btn-sm">View kit</span></div></div></article>')


def site_css(E, cfg):
    d = disp(cfg)
    return f"""
body{{background:#F6F7F9;color:{INK}}}
h1,h2,h3,.card h3{{font-family:{d};font-weight:800!important;letter-spacing:-.035em}}
.bar{{background:{INK}}}.bar .hl{{background:none;color:#8FB0FF;padding:0}}
.hero{{background:linear-gradient(180deg,#fff, #F6F7F9)}}.hero h1 .hl{{background:none;color:{BLUE};padding:0}}.hero .lead .hl{{background:none;color:{INK};font-weight:700;padding:0}}
.btn{{background:{INK};border-radius:12px}}.btn.ghost{{background:#fff;color:{INK};border:1.5px solid {LINE}}}.hero .btn:not(.ghost){{background:{BLUE}}}
.pill{{background:#fff;border:1.5px solid {LINE}}}.pill b{{background:{BLUE};color:#fff}}
.marquee{{background:#fff;border-block:1.5px solid {LINE}}}.marquee .track span{{color:{INK}}}
.eyebrow{{color:{BLUE}}}
.grid{{gap:22px}}
.card{{border-radius:18px;border:1.5px solid {LINE};position:relative;background:#fff;transition:transform .3s cubic-bezier(.2,.8,.2,1),box-shadow .3s,border-color .3s}}
.card:hover{{transform:translateY(-6px);box-shadow:0 26px 50px -30px rgba(14,17,22,.45);border-color:#C9D3FF}}
.card .thumb{{position:relative;overflow:hidden;border-radius:16px 16px 0 0}}.card .thumb img{{transition:transform .5s cubic-bezier(.2,.8,.2,1)}}.card:hover .thumb img{{transform:scale(1.04)}}
.cp-link{{position:absolute;inset:0;z-index:2;border-radius:inherit}}
.cp-badge{{position:absolute;right:12px;bottom:12px;background:{INK};color:#fff;font-size:12px;font-weight:700;border-radius:8px;padding:5px 9px}}
.ct{{font-size:12.5px;color:{MUTED};font-weight:600}}
.cp-meta{{list-style:none;padding:0;margin:10px 0 4px;display:flex;flex-wrap:wrap;gap:6px}}.cp-meta li{{font-size:12px;color:{MUTED};background:#F3F4F7;border-radius:7px;padding:4px 8px}}
.cp-save{{font-size:12px;font-weight:700;color:{MINT};background:#E8FBF4;border-radius:7px;padding:3px 7px}}
.steps>div{{background:#fff;border:1.5px solid {LINE};border-radius:18px}}.steps b{{color:{BLUE}}}
.bundle{{background:{INK};border-radius:26px}}.bundle .pb{{background:#fff!important;color:{INK}}}.bundle .pb .big{{color:{BLUE}}}.bundle .pb .btn{{background:{BLUE};color:#fff}}.bundle .pb p,.bundle .pb s{{color:{MUTED}!important;opacity:1}}
.cp-hero{{position:relative;padding:18px 24px 30px}}
.cp-win{{background:#fff;border:1.5px solid {LINE};border-radius:20px;overflow:hidden;box-shadow:0 40px 80px -40px rgba(14,17,22,.45)}}
.cp-bar{{display:flex;align-items:center;gap:6px;padding:10px 14px;border-bottom:1.5px solid {LINE};font-size:12px;color:{MUTED};font-weight:600}}.cp-bar i{{width:9px;height:9px;border-radius:50%;background:#E3E5EA}}.cp-bar span{{margin-left:8px}}
.cp-track{{position:relative;aspect-ratio:16/9}}
.cp-slide{{position:absolute;inset:0;opacity:0;transform:translateX(40px) scale(.98);transition:opacity .6s,transform .7s cubic-bezier(.2,.8,.2,1)}}.cp-slide img{{width:100%;height:100%;object-fit:cover;display:block}}
.cp-slide.on{{opacity:1;transform:none}}.cp-slide.out{{opacity:0;transform:translateX(-40px) scale(.98)}}
.cp-dots{{display:flex;gap:7px;justify-content:center;margin-top:14px}}.cp-dot{{width:8px;height:8px;border-radius:99px;border:0;background:#CDD2DC;padding:0;cursor:pointer;transition:width .3s,background .3s}}.cp-dot.on{{width:24px;background:{BLUE}}}
.cp-float{{position:absolute;background:#fff;border:1.5px solid {LINE};border-radius:14px;padding:10px 14px;box-shadow:0 20px 40px -24px rgba(14,17,22,.45);display:flex;flex-direction:column;font-size:12px;color:{MUTED};animation:cpf 5s ease-in-out infinite}}
.cp-float b{{font-size:14px;color:{INK}}}.cp-f1{{left:-6px;bottom:10px}}.cp-f2{{right:0;top:-6px;animation-delay:-2.5s}}
@keyframes cpf{{50%{{transform:translateY(-8px)}}}}
.w{{display:inline-block;opacity:0;transform:translateY(.5em);transition:opacity .5s,transform .5s cubic-bezier(.2,.8,.2,1)}}.w.in{{opacity:1;transform:none}}
.cp-progress{{position:fixed;left:0;top:0;height:3px;width:100%;transform-origin:0 50%;transform:scaleX(0);background:{BLUE};z-index:100}}
@media(max-width:700px){{.cp-float{{display:none}}.cp-hero{{padding:10px 0 20px}}}}
@media (prefers-reduced-motion:reduce){{.w{{opacity:1;transform:none}}.cp-slide,.cp-float{{transition:none;animation:none}}}}
"""


SITE_JS = r"""
(function(){
  const bar = document.createElement('div'); bar.className = 'cp-progress'; document.body.appendChild(bar);
  addEventListener('scroll', () => { const h = document.documentElement; bar.style.transform = 'scaleX(' + (h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight)) + ')'; }, { passive: true });
  const split = el => { el.innerHTML = el.textContent.trim().split(/\s+/).map((w, i) => '<span class="w" style="transition-delay:' + i * 60 + 'ms">' + w.replace(/[&<>]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;'}[c])) + '</span>').join(' '); };
  const hs = document.querySelectorAll('.sec h2'); hs.forEach(split);
  const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.querySelectorAll('.w').forEach(w => w.classList.add('in')); io.unobserve(e.target); } }), { threshold: .3 }) : null;
  hs.forEach(el => io ? io.observe(el) : el.querySelectorAll('.w').forEach(w => w.classList.add('in')));
  const s = [...document.querySelectorAll('.cp-slide')], d = [...document.querySelectorAll('.cp-dot')]; let k = 0, t;
  const go = n => { s[k].classList.remove('on'); s[k].classList.add('out'); d[k].classList.remove('on'); const o = s[k]; setTimeout(() => o.classList.remove('out'), 700);
    k = (n + s.length) % s.length; s[k].classList.add('on'); d[k].classList.add('on'); };
  const auto = () => { clearInterval(t); t = setInterval(() => go(k + 1), 3400); };
  d.forEach((x, i) => x.onclick = () => { go(i); auto(); }); if (s.length > 1 && !matchMedia('(prefers-reduced-motion: reduce)').matches) auto();
  const g = document.getElementById('grid'); if (g) g.addEventListener('click', e => { const c = e.target.closest('.card'); if (c) { e.stopImmediatePropagation(); location.href = 'products/' + c.dataset.slug + '.html'; } }, true);
})();
"""


def site_js(E, cfg):
    return SITE_JS


# ================================================================ v2 motion layer (Orbit Digital): orbit hero, gradient headline, count-ups, tilt cards, shine CTAs
_css_v1, _js_v1 = site_css, SITE_JS

MOTION_CSS = """
.hero{position:relative;overflow:hidden}.hero .wrap{position:relative;z-index:1}
.orb-bg{position:absolute;inset:0;pointer-events:none;z-index:0;overflow:hidden}
.orb-blob{position:absolute;width:520px;height:520px;border-radius:50%;filter:blur(70px);opacity:.45;animation:blob 18s ease-in-out infinite}
.orb-blob.b1{background:#BFD0FF;left:-140px;top:-160px}.orb-blob.b2{background:#C8F5E6;right:-160px;top:120px;animation-delay:-6s}.orb-blob.b3{background:#FFD9CC;left:35%;bottom:-260px;animation-delay:-12s}
@keyframes blob{33%{transform:translate(60px,40px) scale(1.08)}66%{transform:translate(-40px,30px) scale(.95)}}
.orb-rings{position:absolute;right:-180px;top:50%;width:900px;height:900px;transform:translateY(-50%)}
.orb-ring{position:absolute;inset:0;margin:auto;border:1.5px dashed rgba(46,91,255,.18);border-radius:50%;animation:spin 40s linear infinite}
.orb-ring.r2{width:70%;height:70%;animation-duration:28s;animation-direction:reverse;border-color:rgba(20,184,143,.22)}.orb-ring.r3{width:42%;height:42%;animation-duration:18s;border-color:rgba(255,107,74,.2)}
.orb-ring i{position:absolute;top:-7px;left:50%;width:14px;height:14px;border-radius:50%;background:#2E5BFF;box-shadow:0 0 18px #2E5BFF}.orb-ring.r2 i{background:#14B88F;box-shadow:0 0 18px #14B88F}.orb-ring.r3 i{background:#FF6B4A;box-shadow:0 0 18px #FF6B4A}
@keyframes spin{to{transform:rotate(360deg)}}
.spot{position:absolute;width:520px;height:520px;border-radius:50%;background:radial-gradient(circle,rgba(46,91,255,.12),transparent 60%);pointer-events:none;transform:translate(-50%,-50%);transition:opacity .4s;z-index:0}
.hero h1 .hl{background:linear-gradient(90deg,#2E5BFF,#14B88F,#7A4DFF,#2E5BFF)!important;background-size:300% 100%!important;-webkit-background-clip:text!important;background-clip:text!important;color:transparent!important;animation:up .9s cubic-bezier(.2,.8,.2,1) .15s forwards,grad 6s linear 1s infinite}
@keyframes grad{to{background-position:300% 0}}
.btn{position:relative;overflow:hidden;transition:transform .25s cubic-bezier(.2,.8,.2,1),box-shadow .25s}.btn:hover{transform:translateY(-2px);box-shadow:0 14px 28px -14px rgba(46,91,255,.7)}
.btn::after{content:"";position:absolute;top:0;left:-60%;width:40%;height:100%;background:linear-gradient(100deg,transparent,rgba(255,255,255,.45),transparent);transform:skewX(-20deg);animation:shine 3.6s ease-in-out infinite}
.btn.ghost::after,.chip::after{display:none}
@keyframes shine{0%,60%{left:-60%}100%{left:130%}}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:56px}
.stats>div{background:#fff;border:1.5px solid #E6E8EE;border-radius:18px;padding:22px;text-align:center;opacity:0;transform:translateY(20px) scale(.97);transition:opacity .6s,transform .6s cubic-bezier(.2,.8,.2,1)}
.stats>div.in{opacity:1;transform:none}.stats b{display:block;font-family:'Plus Jakarta Sans',sans-serif;font-weight:800;font-size:40px;color:#0E1116;letter-spacing:-.03em}.stats span{font-size:14px;color:#5B6472}
.card{transform-style:preserve-3d;will-change:transform}.card .thumb::after{content:"";position:absolute;inset:0;background:linear-gradient(115deg,transparent 30%,rgba(255,255,255,.55) 50%,transparent 70%);transform:translateX(-120%);transition:transform .8s}
.card:hover .thumb::after{transform:translateX(120%)}
.reveal.card{transform:translateY(34px) scale(.98)}.reveal.card.in{transform:none}
.steps{position:relative}.steps::before{content:"";position:absolute;left:0;right:0;top:-18px;height:3px;border-radius:3px;background:linear-gradient(90deg,#2E5BFF,#14B88F);transform:scaleX(var(--p,0));transform-origin:0 50%;transition:transform .2s linear}
.steps b{display:inline-grid;place-items:center;width:40px;height:40px;border-radius:12px;background:#EEF2FF;transition:transform .5s cubic-bezier(.3,1.6,.5,1)}.steps>div.in b{animation:pop .6s cubic-bezier(.3,1.6,.5,1) both}
@keyframes pop{0%{transform:scale(.3)}100%{transform:scale(1)}}
.bundle{position:relative;isolation:isolate}.bundle::before{content:"";position:absolute;inset:-3px;border-radius:inherit;padding:3px;background:conic-gradient(from var(--a,0deg),#2E5BFF,#14B88F,#FF6B4A,#7A4DFF,#2E5BFF);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;z-index:1;pointer-events:none;animation:rot 6s linear infinite}
@property --a{syntax:'<angle>';inherits:false;initial-value:0deg}@keyframes rot{to{--a:360deg}}
.bundle .pb{animation:float 5s ease-in-out infinite}@keyframes float{50%{transform:translateY(-8px)}}
.marquee .track{animation-duration:38s}
.cp-win{transition:transform .2s linear}
.faq details{transition:background .3s,box-shadow .3s}.faq details[open]{box-shadow:0 18px 36px -26px rgba(14,17,22,.4)}
@media(max-width:700px){.stats{grid-template-columns:1fr 1fr}.orb-rings{right:-420px;opacity:.6}.spot{display:none}}
@media (prefers-reduced-motion:reduce){.orb-ring,.orb-blob,.btn::after,.bundle::before,.bundle .pb,.hero h1 .hl{animation:none!important}.stats>div{opacity:1;transform:none}}
"""

MOTION_JS = r"""
(function(){
  const rm = matchMedia('(prefers-reduced-motion: reduce)').matches, hero = document.querySelector('.hero');
  if (hero) { const bg = document.createElement('div'); bg.className = 'orb-bg';
    bg.innerHTML = '<div class="orb-blob b1"></div><div class="orb-blob b2"></div><div class="orb-blob b3"></div><div class="orb-rings"><div class="orb-ring"><i></i></div><div class="orb-ring r2"><i></i></div><div class="orb-ring r3"><i></i></div></div><div class="spot"></div>';
    hero.prepend(bg); const spot = bg.querySelector('.spot');
    hero.addEventListener('mousemove', e => { const r = hero.getBoundingClientRect(); spot.style.left = (e.clientX - r.left) + 'px'; spot.style.top = (e.clientY - r.top) + 'px'; });
    const win = document.querySelector('.cp-win');
    if (win && !rm) hero.addEventListener('mousemove', e => { const r = hero.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
      win.style.transform = `perspective(1000px) rotateY(${x * 6}deg) rotateX(${-y * 6}deg)`; }); }
  // stats band with count-up (real catalogue facts)
  const how = document.getElementById('how'), D = window.SETUP;
  if (how && D) { const cats = new Set(D.products.map(p => p.catName)).size;
    const st = document.createElement('div'); st.className = 'stats wrap';
    st.innerHTML = [[D.products.length, '', 'automation kits'], [3, '', 'platforms: Zapier · Make · n8n'], [cats, '', 'business areas'], [14, '-day', 'file guarantee']]
      .map(([n, s, l]) => `<div><b data-n="${n}" data-s="${s}">0${s}</b><span>${l}</span></div>`).join('');
    how.parentNode.insertBefore(st, how); }
  const count = el => { const n = +el.dataset.n, s = el.dataset.s, t0 = performance.now();
    const f = t => { const k = Math.min(1, (t - t0) / 1200); el.textContent = Math.round(n * (1 - Math.pow(1 - k, 3))) + s; if (k < 1) requestAnimationFrame(f); }; rm ? el.textContent = n + s : requestAnimationFrame(f); };
  const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); const b = e.target.querySelector('b[data-n]'); if (b) count(b); io.unobserve(e.target); } }), { threshold: .3 }) : null;
  document.querySelectorAll('.stats>div').forEach((el, i) => { el.style.transitionDelay = i * 110 + 'ms'; io ? io.observe(el) : (el.classList.add('in'), count(el.querySelector('b'))); });
  // 3D tilt on cards
  if (!rm && matchMedia('(hover:hover)').matches) document.querySelectorAll('.card').forEach(c => {
    c.addEventListener('mousemove', e => { const r = c.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
      c.style.transform = `perspective(900px) rotateY(${x * 7}deg) rotateX(${-y * 7}deg) translateY(-6px)`; });
    c.addEventListener('mouseleave', () => { c.style.transform = ''; }); });
  // steps progress line draws with scroll
  const steps = document.querySelector('.steps');
  if (steps) { const upd = () => { const r = steps.getBoundingClientRect(), p = Math.min(1, Math.max(0, (innerHeight - r.top) / (innerHeight * .8))); steps.style.setProperty('--p', p); };
    addEventListener('scroll', upd, { passive: true }); upd(); }
})();
"""


def site_css(E, cfg):
    return _css_v1(E, cfg) + MOTION_CSS


def site_js(E, cfg):
    return _js_v1 + MOTION_JS
