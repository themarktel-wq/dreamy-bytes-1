#!/usr/bin/env python3
"""Usage: python3 -I listing_intl.py INTL-BATCH-0N -> LISTING-COPY.csv in that folder (marketplace-ready title, short description, tags, USD price)."""
import os, sys, csv, re
D = os.path.dirname(os.path.abspath(__file__)) + '/../out/' + sys.argv[1]
FM = {'xlsx': ('Excel & Google Sheets Template', ['excel template', 'google sheets template', 'spreadsheet']), 'docx': ('Printable PDF + Word', ['printable pdf', 'word template', 'us letter', 'a4'])}
def desc(slug):
    L = open(f'{D}/{slug}/README.md', encoding='utf-8').read().splitlines()
    t = [l for l in L[1:] if l.strip() and not l.startswith('#')][:2]; s = ' '.join(t)
    return s if len(s) <= 300 else s[:300].rsplit(' ', 1)[0] + '...'
rows = list(csv.DictReader(open(D + '/MANIFEST.csv')))
with open(D + '/LISTING-COPY.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['slug', 'listing_title', 'short_description', 'tags', 'price_usd', 'price_rs', 'category', 'format'])
    for r in rows:
        lab, ft = FM['xlsx'] if 'xlsx' in r['format'] else FM['docx']
        title = f"{r['title']} | {lab}"
        if len(title) > 140: title = r['title']
        tags = [r['niche'].lower(), r['type_id'].replace('-', ' '), r['category'].lower()] + ft + ['small business' if r['group'] not in ('i-family',) else 'family organizer', 'instant download', 'digital download', 'usd']
        seen = []; [seen.append(t) for t in tags if t and t not in seen]
        w.writerow([r['slug'], title, desc(r['slug']), ';'.join(seen[:13]), r['price_usd'], r['price_rs'], r['category'], r['format']])
print(len(rows), 'listings')
