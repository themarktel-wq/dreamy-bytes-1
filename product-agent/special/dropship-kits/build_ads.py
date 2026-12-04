"""python3 build_ads.py -> dist/ads/<slug>/ (30 PNG ads 1080x1350 + captions.csv + video-scripts.txt)"""
import csv, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
src = open(f'{HERE}/store_template.html', encoding='utf-8').read()
art_js = src[src.index('const bg=(c1'):src.index('/* ---- state ---- */')]
art_js = re.sub(r'const art=.*?\n', '', art_js)  # drop the store-specific art() wrapper
tpl = open(f'{HERE}/ads_template.html', encoding='utf-8').read().replace('__ART__', art_js)
open(f'{HERE}/dist/_ads.html', 'w', encoding='utf-8').write(tpl)
import importlib.util
spec = importlib.util.spec_from_file_location('bs', f'{HERE}/build_stores.py'); bs = importlib.util.module_from_spec(spec); spec.loader.exec_module(bs)

# per product: pain (the usual annoyance), benefit (short), audience, step goal
X = {
 'pawpal-pet-store': {'p1': ('A leaky, bulky water bottle in your bag', 'Fresh water for your dog on every walk', 'dog owners', 'easier walks'), 'p2': ('Pet hair on every sofa and sleeve', 'Lift pet hair, rinse, reuse', 'pet owners', 'a fur-free sofa'), 'p3': ('Brushing that leaves hair stuck in the brush', 'One press releases the hair', 'dog and cat owners', 'a tidier brush'), 'p4': ('Hunting for a bowl on the trail', 'Two bowls that fold flat', 'hiking dog owners', 'stress-free trips'), 'p5': ('A heavy carrier for a short vet trip', 'A light carrier with airy mesh windows', 'cat and small-dog owners', 'easy vet visits'), 'p6': ('Meals gobbled in seconds', 'A calm, slower mealtime', 'dog owners', 'slower meals'), 'p7': ('Leash, bags and keys lost by the door', 'Everything for the walk in one place', 'dog owners', 'a ready-to-go hallway'), 'p8': ('Bowls sliding around the floor', 'Bowls at a comfortable height', 'pet owners', 'neater meals')},
 'nestwise-home-store': {'p1': ('A junk drawer you cannot find anything in', 'Neat zones in any drawer', 'anyone with a messy drawer', 'tidy drawers'), 'p2': ('A tangle of cables behind the desk', 'Hide the power strip and cables', 'home-office workers', 'a clean desk corner'), 'p3': ('A cupboard with wasted space', 'Double your shelf space', 'home cooks', 'more cupboard space'), 'p4': ('Coats and bags piled on a chair', 'Extra hooks, no drilling', 'renters and families', 'a clear entryway'), 'p5': ('A jumble under the sink', 'Use the awkward space', 'anyone with a small bathroom', 'a tidy sink cabinet'), 'p6': ('A fridge where leftovers get lost', 'See and find everything', 'busy households', 'an organised fridge'), 'p7': ('Shoes spread across the hallway', 'Shoes stored by the door', 'families', 'a clear hallway'), 'p8': ('A wardrobe that is full yet messy', 'Turn hanging space into shelves', 'anyone short on storage', 'a neat wardrobe')},
 'deskcraft-wfh-store': {'p1': ('Hunching over a low laptop screen', 'Raise your laptop to eye level', 'remote workers', 'a better setup'), 'p2': ('A scratched desk and slipping mouse', 'A smooth, protective desk mat', 'desk workers', 'a smoother desk'), 'p3': ('Squinting under bad lighting', 'Adjustable light for work and study', 'students and remote workers', 'better lighting'), 'p4': ('Cables sliding off the desk', 'Cables stay where you put them', 'anyone with a messy desk', 'tidy cables'), 'p5': ('Holding your phone during calls', 'Your phone, visible and steady', 'remote workers', 'hands-free calls'), 'p6': ('Feet with nowhere comfortable to rest', 'An adjustable place for your feet', 'desk workers', 'a comfier desk'), 'p7': ('A flat monitor and a cluttered desk', 'Raise the screen, gain storage', 'home-office workers', 'a roomier desk'), 'p8': ('Pens and notes everywhere', 'A place for every small thing', 'students and workers', 'an organised desk')},
}
HOOKS = ['Still putting up with {pain_l}?', '{benefit}.', 'Why {audience} are switching to this', 'Small fix, big difference: {benefit_l}', 'A simple answer to {pain_l}', 'Meet your new favourite: {product}', 'What if {benefit_l}?', '{product}: made for {audience}']
CTAS = ['Shop now', 'See it now', 'Get yours', 'Order today', 'Shop the range']
LOW = lambda s: s[0].lower() + s[1:]
def make_ads(s):
    x = X[s['slug']]; ads = []
    pid = [p['id'] for p in s['products']]
    layouts = [1, 4, 2, 3, 5, 6]
    for i in range(30):
        p = s['products'][i % 8]; pain, ben, aud, goal = x[p['id']]
        h = HOOKS[(i // 8 * 3 + i) % len(HOOKS)].format(pain_l=LOW(pain), benefit=ben, benefit_l=LOW(ben), audience=aud, product=p['name'])
        layout = layouts[(i + i // 8) % 6]
        pts = p['bullets'][:3]
        q = ben + "."
        ads.append(dict(n=i + 1, layout=layout, brand=s['brand'], product=p['name'], price=f"{s['currency']}{p['price']:.2f}", kind=p['kind'], acc=s['accent'], acc2=s['accent2'], hook=h, pain=pain, benefit=ben, points=pts, q=q, stepGoal=goal, cta=CTAS[i % 5], audience=aud, bullets=pts, pid=p['id']))
    return ads
def scripts(s, ads):
    out = [f"{s['brand']}: 10 short video scripts (UGC / demo style). Film real use of the real product. Never invent reviews or results.\n"]
    for i in range(10):
        a = ads[i]
        out.append(f"=== Script {i+1}: {a['product']} (15-20 sec) ===\n0-3s HOOK (to camera): \"{a['hook']}\"\n3-8s PROBLEM: show {a['pain'].lower()} happening in a normal home or outdoor scene.\n8-15s DEMO: show the {a['product']} doing its job: {a['points'][0].lower()}.\n15-20s CTA: say the benefit in your own words, then: \"{a['cta']}. Link below.\"\nShots to film: close-up of product, one real use, one detail shot, one packshot.\n")
    return '\n'.join(out)
def captions(s, ads, path):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['file', 'product', 'hook', 'primary_text', 'headline', 'description', 'cta'])
        for a in ads:
            pt = f"{a['hook']}\n\n{a['benefit']}. {a['points'][0]}.\nTracked shipping and a 30-day return promise.\n{a['price']}. {a['cta']}."
            w.writerow([f"ad-{a['n']:02d}.png", a['product'], a['hook'], pt, a['benefit'], f"{s['brand']}: {s['tagline']}", a['cta']])
if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'data'
    if mode == 'data':
        for s in bs.STORES:
            d = f"{HERE}/dist/ads/{s['slug']}"; os.makedirs(d, exist_ok=True)
            ads = make_ads(s)
            captions(s, ads, f'{d}/captions.csv'); open(f'{d}/video-scripts.txt', 'w', encoding='utf-8').write(scripts(s, ads))
            json.dump(ads, open(f'{d}/_ads.json', 'w'))
            print(s['slug'], len(ads), 'ads data')
    else:  # shrink PNGs after render_ads.js
        from PIL import Image
        for s in bs.STORES:
            d = f"{HERE}/dist/ads/{s['slug']}"
            for f in sorted(os.listdir(d)):
                if f.endswith('.png'):
                    fp = f'{d}/{f}'; Image.open(fp).convert('RGB').quantize(256, method=Image.MEDIANCUT, dither=Image.NONE).save(fp, optimize=True)
            print(s['slug'], round(sum(os.path.getsize(f'{d}/{f}') for f in os.listdir(d)) / 1024), 'KB')
