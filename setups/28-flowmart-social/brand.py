"""Flow Mart brand primitives: palette, fonts, vector logo, icons."""
BLACK = "#07060B"
INK = "#0E0C14"
CARD = "#14111D"
P1 = "#6D28D9"   # deep violet
P2 = "#8B5CF6"   # brand purple
P3 = "#A78BFA"   # light purple
P4 = "#C4B5FD"
LAV = "#F4F1FF"
WHITE = "#FFFFFF"
MUT = "#A19CB3"
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,500;0,600;0,700;0,800;1,700;1,800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">')


def bag(uid="a", face="#FFFFFF", side=None, f="#07060B", lines=True):
    """The bag-with-F mark, drawn on a 512 grid (no background)."""
    side = side or f"url(#side{uid})"
    sl = (f'<g fill="url(#spd{uid})"><rect x="38" y="238" width="118" height="26" rx="13"/><rect x="66" y="282" width="92" height="26" rx="13"/><rect x="92" y="326" width="64" height="26" rx="13"/></g>'
          if lines else "")
    return f'''<defs>
<linearGradient id="side{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{P3}"/><stop offset="1" stop-color="{P1}"/></linearGradient>
<linearGradient id="spd{uid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{P2}" stop-opacity="0"/><stop offset=".55" stop-color="{P2}"/><stop offset="1" stop-color="{P3}"/></linearGradient>
<linearGradient id="hdl{uid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{face}"/><stop offset="1" stop-color="{P4}"/></linearGradient>
</defs>{sl}
<path d="M218 196 C 218 120, 316 112, 322 188" fill="none" stroke="url(#hdl{uid})" stroke-width="22" stroke-linecap="round"/>
<path d="M332 186 L 404 206 L 392 408 L 318 418 Z" fill="{side}"/>
<path d="M178 186 L 344 186 L 320 418 L 150 418 Z" fill="{face}"/>
<g fill="{f}"><path d="M212 248 L 314 248 L 309 284 L 245 284 L 241 314 L 296 314 L 291 348 L 236 348 L 229 392 L 190 392 Z"/></g>'''


def mark(size=120, uid="m", glow=True):
    """App-icon mark: black rounded square, purple rim + gloss, bag inside."""
    g = f'<rect x="10" y="10" width="492" height="492" rx="118" fill="none" stroke="url(#rim{uid})" stroke-width="14"/>' if glow else ""
    return (f'<svg viewBox="0 0 512 512" width="{size}" height="{size}" xmlns="http://www.w3.org/2000/svg">'
            f'<defs><linearGradient id="rim{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{P3}"/><stop offset=".5" stop-color="{P1}"/><stop offset="1" stop-color="{P2}"/></linearGradient>'
            f'<linearGradient id="gl{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{P2}" stop-opacity=".55"/><stop offset=".45" stop-color="{P1}" stop-opacity=".08"/><stop offset=".46" stop-color="{P1}" stop-opacity="0"/></linearGradient>'
            f'<clipPath id="cl{uid}"><rect x="10" y="10" width="492" height="492" rx="118"/></clipPath></defs>'
            f'<rect x="10" y="10" width="492" height="492" rx="118" fill="{BLACK}"/><g clip-path="url(#cl{uid})"><path d="M0 0 H 400 C 260 60, 120 170, 0 330 Z" fill="url(#gl{uid})"/></g>{g}'
            f'<g transform="translate(48 22) scale(.9)">{bag(uid)}</g></svg>')


def bag_svg(size=120, uid="b", face="#FFFFFF", f="#07060B", lines=True):
    return f'<svg viewBox="0 0 512 512" width="{size}" height="{size}" xmlns="http://www.w3.org/2000/svg">{bag(uid, face, None, f, lines)}</svg>'


def wordmark(px=40, dark=True):
    c = WHITE if dark else INK
    return (f'<span style="font-family:Poppins;font-weight:800;font-style:italic;font-size:{px}px;letter-spacing:-.02em;line-height:1;white-space:nowrap;color:{c}">'
            f'Flow <span class="wmm" style="background:linear-gradient(90deg,{P2},{P3});-webkit-background-clip:text;background-clip:text;color:transparent;padding-right:.08em">Mart</span></span>')


def lockup(icon=64, px=34, dark=True, uid="l"):
    return f'<div style="display:flex;align-items:center;gap:{icon*0.22:.0f}px">{mark(icon, uid)}{wordmark(px, dark)}</div>'


_IC = {
    "form": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h3"/>',
    "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
    "ai": '<path d="M12 3l1.8 4.7L18.5 9.5l-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>',
    "sheet": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M4 9h16M4 15h16M10 3v18"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "chat": '<path d="M4 5h16v11H9l-5 4z"/>',
    "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "cart": '<circle cx="9" cy="20" r="1.4"/><circle cx="18" cy="20" r="1.4"/><path d="M2 3h3l2.6 12.2a1 1 0 0 0 1 .8h9.6a1 1 0 0 0 1-.8L21 7H6"/>',
    "star": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    "doc": '<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 14h8M8 18h5"/>',
    "bell": '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 21h4"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "filter": '<path d="M3 4h18l-7 9v6l-4 2v-8z"/>',
    "send": '<path d="M22 2 11 13M22 2l-7 20-4-9-9-4z"/>',
    "x": '<path d="M6 6l12 12M18 6 6 18"/>',
    "download": '<path d="M12 3v12M7 10l5 5 5-5M4 20h16"/>',
    "plug": '<path d="M9 2v6M15 2v6M6 8h12v4a6 6 0 0 1-12 0zM12 18v4"/>',
    "shield": '<path d="M12 3l8 3v6c0 5-3.5 8.5-8 10-4.5-1.5-8-5-8-10V6z"/><path d="m9 12 2 2 4-4"/>',
    "repeat": '<path d="M17 2l4 4-4 4M3 11V9a3 3 0 0 1 3-3h15M7 22l-4-4 4-4M21 13v2a3 3 0 0 1-3 3H3"/>',
    "invoice": '<path d="M6 2h12v20l-3-2-3 2-3-2-3 2z"/><path d="M9 7h6M9 11h6M9 15h4"/>',
}


def icon(name, size=28, color="currentColor", sw=2):
    return f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{_IC[name]}</svg>'
