"""Assembles each product into one self-contained HTML file: python3 build.py"""
import os, glob, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
css = open(f'{HERE}/src/kit.css', encoding='utf-8').read()
kit = open(f'{HERE}/src/kit.js', encoding='utf-8').read()
os.makedirs(f'{HERE}/dist', exist_ok=True)
for f in sorted(glob.glob(f'{HERE}/src/p*.js')):
    name = os.path.basename(f)[:-3]
    src = open(f, encoding='utf-8').read()
    m = re.search(r'/\*META(.*?)\*/', src, re.S)
    meta = dict(l.split('=', 1) for l in (m.group(1).strip().splitlines() if m else []))
    title = meta.get('title', name)
    accent = meta.get('accent', '#6d5efc')
    html = f'''<!doctype html><html lang="en" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{meta.get('desc', '')}"><style>:root{{--accent:{accent};--accent2:{meta.get('accent2', '#22d3ee')}}}\n{css}</style></head><body><div id="app"><noscript>This tool needs JavaScript.</noscript></div><script>\n{kit}\n</script><script>\n{src}\n</script></body></html>'''
    open(f'{HERE}/dist/{name}.html', 'w', encoding='utf-8').write(html)
    print(name, round(len(html) / 1024), 'KB')
