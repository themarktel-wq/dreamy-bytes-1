"""Concept: nodeflow — dark canvas, workflow node graphs (trigger → AI → action), dotted grids, neon-lime wires.
Site: hero slider, word-by-word text animation, scroll progress + scroll reveals, per-product pages."""
from html import escape
import re

INK, LIME, BLUE, ORANGE, CARD, LINE = "#0B1020", "#C6FF3D", "#5B7CFF", "#FF7A45", "#151B2E", "#2A3350"
DOTS = f"background-color:{INK};background-image:radial-gradient(rgba(255,255,255,.09) 1.4px,transparent 1.4px);background-size:28px 28px"
NODE_C = {"trigger": ORANGE, "ai": LIME, "action": BLUE, "check": "#B48CFF"}


def disp(cfg):
    return f"'{cfg.BRAND['display_font']}',Inter,sans-serif"


def hlx(text, color=LIME):
    return re.sub(r"\[\[(.+?)\]\]", lambda m: f'<span style="color:{color}">{m.group(1)}</span>', escape(text))


def node(kind, title, sub="", fs=24, w=None):
    c = NODE_C.get(kind, LIME)
    return (f'<div style="background:{CARD};border:2px solid {LINE};border-radius:{fs*0.7:.0f}px;padding:{fs*0.6:.0f}px {fs*0.75:.0f}px;{f"width:{w}px;" if w else ""}box-sizing:border-box;'
            f'box-shadow:0 0 0 1px rgba(255,255,255,.03),0 {fs:.0f}px {fs*2:.0f}px -{fs:.0f}px rgba(0,0,0,.6);position:relative">'
            f'<div style="display:flex;align-items:center;gap:{fs*0.4:.0f}px"><span style="width:{fs*0.55:.0f}px;height:{fs*0.55:.0f}px;border-radius:50%;background:{c};box-shadow:0 0 {fs*0.6:.0f}px {c}"></span>'
            f'<span style="font-family:\'Space Mono\',monospace;font-size:{fs*0.55:.0f}px;letter-spacing:.12em;text-transform:uppercase;color:{c}">{escape(kind)}</span></div>'
            f'<div style="font-weight:700;font-size:{fs:.0f}px;color:#fff;margin-top:{fs*0.3:.0f}px;line-height:1.2">{escape(title)}</div>'
            + (f'<div style="font-size:{fs*0.62:.0f}px;color:#9AA3C0;margin-top:{fs*0.15:.0f}px;line-height:1.35">{escape(sub)}</div>' if sub else "") + '</div>')


def wire(vertical=False, size=40, fs=24):
    if vertical:
        return f'<div style="width:3px;height:{size}px;margin:0 auto;background:linear-gradient({LIME},{BLUE});box-shadow:0 0 10px {LIME}"></div>'
    return f'<div style="flex:none;width:{size}px;height:3px;background:linear-gradient(90deg,{LIME},{BLUE});box-shadow:0 0 10px {LIME};align-self:center"></div>'


def flow_h(nodes, fs=22, gap=34):
    out = []
    for i, n in enumerate(nodes):
        if i:
            out.append(wire(False, gap, fs))
        out.append(f'<div style="flex:1;min-width:0">{node(*n, fs=fs)}</div>')
    return f'<div style="display:flex;align-items:center">{"".join(out)}</div>'


def flow_v(nodes, fs=28, gap=34):
    out = []
    for i, n in enumerate(nodes):
        if i:
            out.append(wire(True, gap, fs))
        out.append(node(*n, fs=fs))
    return "".join(out)


def pflow(p):
    """3-node flow for a product from its 'flow' field or fallback."""
    f = p.get("flow") or [("trigger", "Input"), ("ai", "AI step"), ("action", "Output")]
    return [(k, t, "") for k, t in f]


# ---------------------------------------------------------------- covers & banners
def cover(E, cfg, p):
    fmt = p.get("fmt_label") or E.FMT.get(p["fmt"], p["fmt"])
    n = len(p["name"])
    fs = 62 if n < 22 else (54 if n < 30 else 46)
    return (f'<div style="position:absolute;inset:0;{DOTS}"></div>'
            f'<div style="position:absolute;right:-120px;top:-120px;width:520px;height:520px;border-radius:50%;background:radial-gradient(circle,{LIME}33,transparent 65%)"></div>'
            f'<div style="position:absolute;inset:0;padding:52px 58px;display:flex;flex-direction:column;font-family:Inter,sans-serif">'
            f'<div style="display:flex;align-items:center;gap:14px">{E.brand_html(cfg, 40, 30, "#fff")}<span style="margin-left:auto;font-family:\'Space Mono\',monospace;font-size:20px;color:{LIME}">WF-{p["id"]:02d} · {escape(fmt)}</span></div>'
            f'<div style="font-family:{disp(cfg)};font-weight:800;font-size:{fs}px;line-height:1.02;letter-spacing:-.03em;color:#fff;margin-top:34px;max-width:1000px">{escape(p["name"])}</div>'
            f'<div style="font-size:24px;color:#9AA3C0;margin-top:12px;max-width:980px">{escape(p["tagline"])}</div>'
            f'<div style="display:flex;flex-wrap:wrap;gap:10px;margin-top:26px">' + "".join(f'<span style="border:2px solid {LINE};border-radius:999px;padding:8px 16px;font-size:19px;color:#C9D0E6">{escape(x)}</span>' for x in p["includes"][:4]) + '</div>'
            f'<div style="margin-top:auto">{flow_h(pflow(p), 25, 44)}</div></div>'
            f'<div style="position:absolute;right:40px;top:150px;font-family:{disp(cfg)};font-weight:800;font-size:230px;line-height:1;color:rgba(255,255,255,.045)">{p["id"]:02d}</div>'), INK


def banner(E, cfg, key, w, h, fan_src):
    b = cfg.BRAND
    wide = w > h * 1.4
    u = min(h, w * 0.42) if wide else w * 0.5
    fl = flow_v([("trigger", "New WhatsApp order", ""), ("ai", "AI drafts reply + invoice", ""), ("action", "Sheet + customer updated", "")], fs=int(u * 0.055), gap=int(u * 0.06))
    head = (f'<div style="margin-bottom:{int(u*0.05)}px">{E.brand_html(cfg, int(u*0.08), int(u*0.065), "#fff")}</div>'
            f'<div style="font-family:{disp(cfg)};font-weight:800;font-size:{int(u*0.13)}px;line-height:1.02;letter-spacing:-.03em;color:#fff">{hlx(b["banner_line"])}</div>'
            f'<div style="font-size:{int(u*0.045)}px;color:#9AA3C0;margin-top:{int(u*0.03)}px">{escape(b["banner_sub"])}</div>')
    if wide:
        body = (f'<div style="position:absolute;inset:0;display:flex;align-items:center;gap:{int(w*0.04)}px;padding:0 {int(w*0.06)}px;font-family:Inter,sans-serif">'
                f'<div style="flex:1.2">{head}</div><div style="flex:1">{fl}</div></div>')
    else:
        body = (f'<div style="position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;gap:{int(h*0.05)}px;padding:0 {int(w*0.08)}px;font-family:Inter,sans-serif">'
                f'<div>{head}</div><div style="width:70%;margin:0 auto">{fl}</div></div>')
    return f'<div style="position:absolute;inset:0;{DOTS}"></div>' + body, INK


# ---------------------------------------------------------------- posts & ads
def creative(E, cfg, it, cov):
    b = cfg.BRAND
    k = it["kind"]
    ZD = {"flow": 1.3, "list": 1.25, "product": 1.0, "offer": 1.12, "stat": 1.2}
    top = (f'<div style="display:flex;align-items:center;gap:14px">{E.brand_html(cfg, 46, 34, "#fff")}'
           f'<span style="margin-left:auto;font-family:\'Space Mono\',monospace;font-size:21px;color:{LIME};border:2px solid {LIME};border-radius:999px;padding:6px 16px">{escape(it.get("tag", k))}</span></div>')
    head = f'<div style="font-family:{disp(cfg)};font-weight:800;font-size:{it.get("size", 84)}px;line-height:1.02;letter-spacing:-.03em;word-spacing:.06em;color:#fff">{hlx(it["head"])}</div>'
    sub = f'<div style="font-size:30px;line-height:1.4;color:#B6BED8">{escape(it["sub"])}</div>' if it.get("sub") else ""
    foot = (f'<div style="display:flex;align-items:center;font-family:\'Space Mono\',monospace;font-size:21px;color:#9AA3C0">'
            f'<span>{escape(b["domain"])}</span><span style="margin-left:auto">{escape(it.get("foot", "Order on WhatsApp"))}</span></div>')

    def frame(inner):
        return (f'<div style="position:absolute;inset:0;{DOTS}"></div><div style="position:absolute;left:-200px;bottom:-200px;width:700px;height:700px;border-radius:50%;background:radial-gradient(circle,{BLUE}40,transparent 65%)"></div>'
                f'<div style="position:relative;height:100%;box-sizing:border-box;padding:56px 60px 48px;display:flex;flex-direction:column;gap:28px;font-family:Inter,sans-serif">{top}{head}{sub}'
                f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0"><div style="zoom:{it.get("zoom", ZD.get(k, 1))}">{inner}</div></div>{foot}</div>'), INK

    if k == "flow":
        return frame(flow_v([tuple(n) for n in it["nodes"]], fs=it.get("fs", 30), gap=38))
    if k == "list":
        rows = "".join(f'<div style="display:flex;gap:20px;align-items:center;padding:16px 0;border-top:{2 if i else 0}px solid {LINE}">'
                       f'<span style="font-family:\'Space Mono\',monospace;font-size:26px;color:{LIME};width:56px">{i+1:02d}</span>'
                       f'<span style="font-size:32px;font-weight:600;color:#fff">{escape(x)}</span></div>' for i, x in enumerate(it["items"]))
        return frame(f'<div style="background:{CARD};border:2px solid {LINE};border-radius:28px;padding:20px 34px">{rows}</div>')
    if k == "stat":
        tiles = "".join(f'<div style="background:{CARD};border:2px solid {LINE};border-radius:26px;padding:28px"><div style="font-family:{disp(cfg)};font-weight:800;font-size:76px;line-height:1;color:{LIME}">{escape(a)}</div>'
                        f'<div style="font-size:26px;color:#fff;margin-top:12px;line-height:1.35">{escape(t)}</div></div>' for a, t in it["tiles"])
        return frame(f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:20px">{tiles}</div>')
    if k == "product":
        p = next(x for x in cfg.PRODUCTS if x["slug"] == it["product"])
        inner = (f'<img src="{cov(p["slug"])}" style="width:100%;border-radius:22px;display:block;box-shadow:0 40px 80px -30px rgba(0,0,0,.8);border:2px solid {LINE}">'
                 + "".join(f'<div style="display:inline-block;margin:18px 10px 0 0;border:2px solid {LINE};border-radius:999px;padding:8px 16px;font-size:21px;color:#C9D0E6">✓ {escape(x)}</div>' for x in p["includes"][1:4])
                 + f'<div style="display:flex;align-items:center;gap:20px;margin-top:40px"><div style="font-family:{disp(cfg)};font-weight:800;font-size:88px;line-height:1;color:#fff">{E.money(cfg, p["price"])}</div>'
                 f'<s style="font-size:30px;color:#6E7796">{E.money(cfg, p["mrp"])}</s><span style="margin-left:auto;background:{LIME};color:{INK};border-radius:999px;padding:20px 30px;font-weight:800;font-size:27px">{escape(it.get("cta", "Order now"))} →</span></div>')
        return frame(inner)
    if k == "offer":
        names = "".join(f'<span style="border:2px solid {LINE};border-radius:999px;padding:7px 14px;font-size:18px;color:#C9D0E6">{escape(p["name"])}</span>' for p in cfg.PRODUCTS)
        inner = (f'<div style="display:flex;flex-wrap:wrap;gap:8px">{names}</div>'
                 f'<div style="display:flex;align-items:center;gap:20px;margin-top:34px"><s style="font-size:30px;color:#6E7796">{E.money(cfg, cfg.BUNDLE["mrp"])}</s>'
                 f'<div style="font-family:{disp(cfg)};font-weight:800;font-size:96px;line-height:1;color:{LIME}">{E.money(cfg, cfg.BUNDLE["price"])}</div>'
                 f'<span style="margin-left:auto;background:{LIME};color:{INK};border-radius:999px;padding:20px 30px;font-weight:800;font-size:27px">{escape(it.get("cta", "Get it"))} →</span></div>')
        return frame(inner)
    raise ValueError(k)


# ---------------------------------------------------------------- site
def hero(E, cfg, img):
    slides = cfg.SITE["slides"]
    sl = "".join(f'<div class="nf-slide{" on" if i == 0 else ""}"><div class="nf-cap">{escape(t)}</div>'
                 + "".join((f'<div class="nf-wire"></div>' if j else "") + f'<div class="nf-node"><i style="background:{NODE_C[k]};box-shadow:0 0 12px {NODE_C[k]}"></i><small style="color:{NODE_C[k]}">{k}</small><b>{escape(n)}</b></div>' for j, (k, n) in enumerate(nodes))
                 + '</div>' for i, (t, nodes) in enumerate(slides))
    dots = "".join(f'<button class="nf-dot{" on" if i == 0 else ""}" aria-label="Slide {i+1}"></button>' for i in range(len(slides)))
    return f'<div class="nf-hero fade d3"><div class="nf-track">{sl}</div><div class="nf-dots">{dots}</div></div>'


def card(E, cfg, p, img):
    S = cfg.SITE
    return (f'<article class="card reveal" data-cat="{p["cat"]}" data-slug="{p["slug"]}" tabindex="0"><a class="nf-link" href="products/{p["slug"]}.html" aria-label="{escape(p["name"])}"></a>'
            f'<div class="thumb"><img src="{img(p)}" alt="{escape(p["name"])} — {escape(p["tagline"])}" loading="lazy" width="640" height="360"></div>'
            f'<div class="cb"><div class="ct"><span class="nf-no">WF-{p["id"]:02d}</span>{f"<span class=badge>{escape(p["badge"])}</span>" if p.get("badge") else ""}<span style="margin-left:auto">{escape(cfg.CATEGORIES[p["cat"]])}</span></div>'
            f'<h3>{escape(p["name"])}</h3><p>{escape(p["tagline"])}</p><div class="cf"><span class="price">{E.money(cfg, p["price"])}</span><s>{E.money(cfg, p["mrp"])}</s>'
            f'<span class="btn btn-sm">{escape(S["labels"]["view"])}</span></div></div></article>')


def site_css(E, cfg):
    d = disp(cfg)
    return f"""
body{{background:#F5F7FB}}
h1,h2,h3,.card h3{{font-family:{d};font-weight:800!important;letter-spacing:-.03em}}
.hero{{background:{INK};color:#fff;{DOTS.split(';',1)[1]}}}.hero .lead,.hero .trust{{color:#B6BED8}}.hero h1 .hl{{background:none;color:{LIME};padding:0}}
.hero .pill{{background:rgba(255,255,255,.06);border-color:#2A3350;color:#fff}}.hero .btn.ghost{{color:#fff;border-color:#3A4466;background:transparent}}
.btn{{background:{INK};border-radius:12px}}.hero .btn:not(.ghost),.bundle .btn{{background:{LIME};color:{INK}}}
.card{{border-radius:20px;position:relative;transition:transform .35s cubic-bezier(.2,.8,.2,1),box-shadow .35s}}.card:hover{{transform:translateY(-6px);box-shadow:0 24px 50px -28px rgba(11,16,32,.55)}}
.nf-link{{position:absolute;inset:0;z-index:2;border-radius:inherit}}.ct .nf-no{{font-family:'Space Mono',monospace;color:#3C5BE0;font-weight:700}}
.marquee{{background:{LIME};color:{INK}}}.marquee .track span{{color:{INK}}}
.steps>div{{border-radius:20px;background:#fff;border:2px solid #E4E8F2}}.steps b{{color:#3C5BE0;font-family:'Space Mono',monospace}}
.bundle{{background:{INK};border-radius:28px}}.bundle .pb{{background:{CARD}!important;border:2px solid {LINE};color:#fff}}.bundle .pb .big{{color:{LIME}}}
.eyebrow{{color:#3C5BE0;font-family:'Space Mono',monospace}}
.nf-progress{{position:fixed;left:0;top:0;height:3px;width:100%;transform-origin:0 50%;transform:scaleX(0);background:linear-gradient(90deg,{LIME},{BLUE});z-index:100}}
.nf-hero{{position:relative;background:{CARD};border:2px solid {LINE};border-radius:26px;padding:26px;min-height:420px;overflow:hidden;box-shadow:0 40px 90px -40px rgba(0,0,0,.8)}}
.nf-track{{position:relative;height:370px}}
.nf-slide{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;opacity:0;transform:translateX(60px);transition:opacity .6s,transform .6s cubic-bezier(.2,.8,.2,1)}}
.nf-slide.on{{opacity:1;transform:none}}.nf-slide.out{{opacity:0;transform:translateX(-60px)}}
.nf-cap{{font-family:'Space Mono',monospace;font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:{LIME};margin-bottom:16px}}
.nf-node{{width:min(320px,90%);background:{INK};border:2px solid {LINE};border-radius:16px;padding:12px 16px;display:grid;grid-template-columns:auto 1fr;gap:2px 10px;align-items:center}}
.nf-node i{{width:10px;height:10px;border-radius:50%}}.nf-node small{{font-family:'Space Mono',monospace;text-transform:uppercase;letter-spacing:.1em;font-size:11px}}.nf-node b{{grid-column:1/-1;color:#fff;font-size:16px}}
.nf-wire{{width:3px;height:22px;background:linear-gradient({LIME},{BLUE});box-shadow:0 0 8px {LIME};position:relative;overflow:hidden}}
.nf-slide.on .nf-wire::after{{content:"";position:absolute;left:0;top:-8px;width:3px;height:8px;background:#fff;animation:pulse 1.4s linear infinite}}
@keyframes pulse{{to{{top:24px}}}}
.nf-dots{{display:flex;gap:8px;justify-content:center;margin-top:8px}}.nf-dot{{width:9px;height:9px;border-radius:99px;border:0;background:#3A4466;padding:0;cursor:pointer;transition:width .3s}}.nf-dot.on{{width:26px;background:{LIME}}}
.w{{display:inline-block;opacity:0;transform:translateY(.6em);transition:opacity .55s,transform .55s cubic-bezier(.2,.8,.2,1)}}.in .w,.w.in{{opacity:1;transform:none}}
.para{{will-change:transform}}
@media (prefers-reduced-motion:reduce){{.w{{opacity:1;transform:none}}.nf-slide{{transition:none}}}}
"""


SITE_JS = r"""
(function(){
  // scroll progress bar
  const bar = document.createElement('div'); bar.className = 'nf-progress'; document.body.appendChild(bar);
  const onScroll = () => { const h = document.documentElement; bar.style.transform = 'scaleX(' + (h.scrollTop / Math.max(1, h.scrollHeight - h.clientHeight)) + ')';
    document.querySelectorAll('.para').forEach(el => { const r = el.getBoundingClientRect(); el.style.transform = 'translateY(' + (r.top - innerHeight / 2) * -0.06 + 'px)'; }); };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
  // word-by-word text animation for section headings
  const split = el => { el.innerHTML = el.textContent.trim().split(/\s+/).map((w, i) => '<span class="w" style="transition-delay:' + i * 70 + 'ms">' + w.replace(/[&<>]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;'}[c])) + '</span>').join(' '); };
  document.querySelectorAll('.sec h2, .nf-split').forEach(el => { split(el); });
  const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.querySelectorAll('.w').forEach(w => w.classList.add('in')); io.unobserve(e.target); } }), { threshold: .3 }) : null;
  document.querySelectorAll('.sec h2, .nf-split').forEach(el => io ? io.observe(el) : el.querySelectorAll('.w').forEach(w => w.classList.add('in')));
  document.querySelectorAll('.steps>div, .bundle, .faq details').forEach(el => el.classList.add('para'));
  // hero slider
  const s = [...document.querySelectorAll('.nf-slide')], d = [...document.querySelectorAll('.nf-dot')]; let k = 0, t;
  const go = n => { s[k].classList.remove('on'); s[k].classList.add('out'); d[k] && d[k].classList.remove('on'); const old = s[k];
    setTimeout(() => old.classList.remove('out'), 650); k = (n + s.length) % s.length; s[k].classList.add('on'); d[k] && d[k].classList.add('on'); };
  const auto = () => { clearInterval(t); t = setInterval(() => go(k + 1), 3600); };
  d.forEach((x, i) => x.onclick = () => { go(i); auto(); }); if (s.length > 1 && !matchMedia('(prefers-reduced-motion: reduce)').matches) auto();
  // cards open their own product page
  const g = document.getElementById('grid'); if (g) g.addEventListener('click', e => { const c = e.target.closest('.card'); if (c) { e.stopImmediatePropagation(); location.href = 'products/' + c.dataset.slug + '.html'; } }, true);
})();
"""


def site_js(E, cfg):
    return SITE_JS


# ================================================================ v2: bright product covers with real mockups + image hero slider
PAL = {"sales": [("#D9FF5C", "#9BE84A"), ("#C6FF3D", "#5FE3A1"), ("#E8FF8A", "#B6F03C")],
       "content": [("#FF9A5C", "#FFC46B"), ("#FF7A45", "#FF5D8F"), ("#FFB36B", "#FF8A5C")],
       "ops": [("#6B8BFF", "#9DB2FF"), ("#5B7CFF", "#53C7FF"), ("#7C6BFF", "#6B9BFF")],
       "freelance": [("#C3A3FF", "#F0B8FF"), ("#B48CFF", "#FF9ED8"), ("#D4BAFF", "#A3B8FF")]}
LIGHT_TXT = {"ops"}


def mock_pdf(p, cfg):
    nodes = "".join((f'<div style="width:3px;height:14px;margin:0 auto;background:{LIME}"></div>' if j else "")
                    + f'<div style="background:{CARD};border:1.5px solid {LINE};border-radius:9px;padding:7px 9px;font-size:12px;color:#fff;font-weight:700;text-align:left">'
                      f'<span style="color:{NODE_C[k]};font-family:Space Mono,monospace;font-size:9px;letter-spacing:.1em;display:block">{k.upper()}</span>{escape(t)}</div>'
                    for j, (k, t) in enumerate(p["flow"]))
    back = '<div style="position:absolute;left:34px;top:-14px;width:270px;height:380px;background:#fff;border-radius:10px;transform:rotate(7deg);box-shadow:0 20px 40px -20px rgba(0,0,0,.4);padding:30px 24px;box-sizing:border-box">' + "".join(f'<div style="height:9px;border-radius:5px;background:#E6E9F2;margin:12px 0;width:{w}%"></div>' for w in (80, 95, 70, 90, 60, 85, 75, 92, 66)) + '</div>'
    front = (f'<div style="position:absolute;left:0;top:0;width:270px;height:380px;background:{INK};border-radius:10px;transform:rotate(-5deg);box-shadow:0 40px 70px -24px rgba(0,0,0,.6);padding:22px 20px;box-sizing:border-box;display:flex;flex-direction:column;gap:10px">'
             f'<div style="display:flex;align-items:center;gap:6px;font-family:Manrope,sans-serif;font-weight:800;color:#fff;font-size:14px"><span style="width:8px;height:8px;border-radius:50%;background:{LIME}"></span>{escape(cfg.BRAND["wordmark"])}</div>'
             f'<div style="font-family:Manrope,sans-serif;font-weight:800;color:#fff;font-size:22px;line-height:1.08;letter-spacing:-.02em">{escape(p["name"])}</div>'
             f'<div style="margin-top:auto">{nodes}</div></div>')
    return f'<div style="position:relative;width:310px;height:390px">{back}{front}</div>'


def mock_xlsx(p, cfg):
    cols = 5
    head = "".join(f'<div style="background:#E9EDF7;font-size:10px;font-weight:700;color:#4A5370;padding:6px">{c}</div>' for c in "ABCDE")
    vals = [("Example row", "14", "2", "OK"), ("Example row", "6", "1", "REORDER"), ("Example row", "40", "1.5", "OK"), ("Example row", "9", "3", "HIGH"), ("Example row", "22", "2", "OK"), ("Example row", "3", "1", "REORDER")]
    rows = ""
    for a, b, c, d in vals:
        good = d == "OK"
        rows += (f'<div style="padding:7px 6px;font-size:10px;color:#333">{a}</div><div style="padding:7px 6px;font-size:10px;color:#333">{b}</div><div style="padding:7px 6px;font-size:10px;color:#333">{c}</div>'
                 f'<div style="padding:7px 6px;font-size:10px;color:#333">=f(x)</div><div style="padding:4px 6px"><span style="display:inline-block;border-radius:5px;padding:3px 6px;font-size:9px;font-weight:800;'
                 f'background:{"#DFF7D0" if good else "#FFD9D3"};color:{"#1E7A2E" if good else "#B4231A"}">{d}</span></div>')
    return (f'<div style="width:400px;background:#fff;border-radius:14px;overflow:hidden;transform:rotate(-3deg);box-shadow:0 40px 70px -24px rgba(0,0,0,.55)">'
            f'<div style="background:#1F7A45;color:#fff;font-size:12px;font-weight:700;padding:9px 12px;display:flex;gap:8px;align-items:center"><span style="width:9px;height:9px;border-radius:50%;background:#fff;opacity:.7"></span>{escape(p["name"])}.xlsx</div>'
            f'<div style="display:grid;grid-template-columns:1.6fr .7fr .7fr .8fr 1fr;border-top:1px solid #E6E9F2">{head}{rows}</div></div>')


def mock_docx(p, cfg):
    lines = "".join(f'<div style="height:8px;border-radius:4px;background:#E6E9F2;margin:10px 0;width:{w}%"></div>' for w in (90, 75, 85, 60, 88, 70, 80))
    return (f'<div style="width:290px;height:380px;background:#fff;border-radius:10px;transform:rotate(-4deg);box-shadow:0 40px 70px -24px rgba(0,0,0,.55);padding:26px 24px;box-sizing:border-box">'
            f'<div style="height:6px;width:60px;background:#2B5BD7;border-radius:3px"></div><div style="font-family:Manrope,sans-serif;font-weight:800;font-size:20px;color:{INK};margin:14px 0 6px">SOP template</div>'
            f'{lines}<div style="margin-top:16px;border:2px dashed #C9D2EA;border-radius:8px;padding:10px;font-size:11px;color:#6B7390">1. ________________<br>2. ________________<br>3. ________________</div></div>')


def cover(E, cfg, p):
    c1, c2 = PAL[p["cat"]][p["id"] % 3]
    light = p["cat"] in LIGHT_TXT
    tc, sc = ("#fff", "rgba(255,255,255,.88)") if light else (INK, "rgba(11,16,32,.75)")
    n = len(p["name"])
    fs = 66 if n < 20 else (58 if n < 27 else 50)
    mock = {"pdf": mock_pdf, "xlsx": mock_xlsx, "docx": mock_docx}[p["fmt"]](p, cfg)
    fmt = {"pdf": "PDF blueprint", "xlsx": "Excel workbook", "docx": "Word template"}[p["fmt"]]
    ang = (p["id"] * 37) % 180
    return (f'<div style="position:absolute;inset:0;background:linear-gradient({ang}deg,{c1},{c2})"></div>'
            f'<div style="position:absolute;inset:0;background-image:radial-gradient({"rgba(255,255,255,.25)" if light else "rgba(11,16,32,.12)"} 1.5px,transparent 1.5px);background-size:26px 26px"></div>'
            f'<div style="position:absolute;right:-80px;bottom:-120px;width:560px;height:560px;border-radius:50%;background:rgba(255,255,255,.28)"></div>'
            f'<div style="position:absolute;inset:0;padding:54px 60px;display:flex;gap:30px;font-family:Inter,sans-serif">'
            f'<div style="flex:1.15;display:flex;flex-direction:column">'
            f'<div style="display:flex;gap:10px;align-items:center"><span style="background:{INK};color:{LIME};font-family:Space Mono,monospace;font-weight:700;font-size:18px;border-radius:999px;padding:7px 14px">WF-{p["id"]:02d}</span>'
            f'<span style="background:rgba(255,255,255,.55);color:{INK};font-weight:700;font-size:18px;border-radius:999px;padding:7px 14px">{escape(cfg.CATEGORIES[p["cat"]])}</span></div>'
            f'<div style="font-family:{disp(cfg)};font-weight:800;font-size:{fs}px;line-height:1.02;letter-spacing:-.035em;color:{tc};margin-top:30px">{escape(p["name"])}</div>'
            f'<div style="font-size:25px;line-height:1.35;color:{sc};margin-top:16px">{escape(p["tagline"])}</div>'
            f'<div style="display:flex;flex-direction:column;gap:9px;margin-top:24px">' + "".join(f'<span style="font-size:20px;font-weight:600;color:{tc}">✓ {escape(x)}</span>' for x in p["includes"][1:4]) + '</div>'
            f'<div style="margin-top:auto;display:flex;align-items:center;gap:14px"><span style="background:{INK};color:#fff;border-radius:14px;padding:12px 18px;font-weight:800;font-size:26px;font-family:{disp(cfg)}">{E.money(cfg, p["price"])}</span>'
            f'<span style="font-weight:700;font-size:20px;color:{sc}">{fmt}</span></div></div>'
            f'<div style="flex:1;display:flex;align-items:center;justify-content:center"><div style="zoom:{1.42 if p["fmt"] == "xlsx" else 1.22}">{mock}</div></div></div>'), c1


_site_css_v1 = site_css


def hero(E, cfg, img):
    picks = cfg.SITE["hero_slides"]
    ps = [next(x for x in cfg.PRODUCTS if x["slug"] == s) for s in picks]
    sl = "".join(f'<a class="nf-slide{" on" if i == 0 else ""}" href="products/{p["slug"]}.html"><img class="nf-shot" src="{img(p)}" alt="{escape(p["name"])}" width="640" height="360">'
                 f'<span class="nf-bar"><b>{escape(p["name"])}</b><em>{E.money(cfg, p["price"])}</em></span></a>' for i, p in enumerate(ps))
    dots = "".join(f'<button class="nf-dot{" on" if i == 0 else ""}" aria-label="Slide {i+1}"></button>' for i in range(len(ps)))
    return f'<div class="nf-hero v2 fade d3"><div class="nf-track">{sl}</div><div class="nf-dots">{dots}</div></div>'


def site_css(E, cfg):
    return _site_css_v1(E, cfg) + f"""
.nf-hero.v2{{padding:16px;min-height:0;background:#151B2E}}.nf-hero.v2 .nf-track{{height:auto;aspect-ratio:16/9}}
.nf-hero.v2 .nf-slide{{display:block;text-decoration:none}}.nf-shot{{width:100%;height:100%;object-fit:cover;border-radius:16px;display:block}}
.nf-bar{{position:absolute;left:12px;right:12px;bottom:12px;display:flex;align-items:center;justify-content:space-between;gap:10px;background:rgba(11,16,32,.85);backdrop-filter:blur(8px);color:#fff;border-radius:12px;padding:10px 14px;font-size:15px}}
.hero .lead .hl{{background:none;color:{LIME};padding:0;font-weight:600}}
.nf-bar em{{font-style:normal;color:{LIME};font-weight:800}}
.card .thumb img{{transition:transform .5s cubic-bezier(.2,.8,.2,1)}}.card:hover .thumb img{{transform:scale(1.04)}}.card .thumb{{overflow:hidden}}
"""
