"""Build a single-page version of the site for publishing as a claude.ai artifact.

Usage: python3 tools/build-artifact.py OUT.html
CSS and JS are inlined; images stay in assets/ and are published alongside the page.
The page uses an in-memory router because artifact hosts only allow plain #names in the URL.
"""
import re, sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
html = (root / 'index.html').read_text()
core_js = '\n'.join((root / s).read_text() for s in ['core/memstore.js', 'core/core.js', 'core/seed-images.js'])
demo_js = (root / 'js/demo.js').read_text()
css = (root / 'css/style.css').read_text()
body = html.split('<body>', 1)[1].split('<script src=', 1)[0]
scripts = re.findall(r'<script src="([^"]+)"></script>', html)
js = '\n'.join((root / s).read_text() for s in scripts if s != 'js/main.js')
main_js = (root / 'js/main.js').read_text()
out = f'''<title>Lahore Mobile</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="Wholesale mobile accessories for Lahore shops: panels, glass, covers, chargers and earbuds.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;700;800&family=IBM+Plex+Sans:wght@400;500;600;700&family=Noto+Nastaliq+Urdu:wght@500&display=swap">
<style>
{css}
</style>
{body}
<script>window.LM_MEMORY_ROUTER = true; window.LM_DEMO = true;</script>
<script>
{core_js}
</script>
<script>
{js}
{demo_js}
{main_js}
</script>
'''
pathlib.Path(sys.argv[1]).write_text(out)
print('wrote', sys.argv[1], len(out) // 1024, 'KB')
