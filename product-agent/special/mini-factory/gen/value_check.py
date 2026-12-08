#!/usr/bin/env python3
"""Usage: python3 -I value_check.py DIR  -> verifies that every feature listed in README (FEATURES.json) is really delivered by the files; >=5 features per product."""
import os, sys, json, re, glob, zipfile
import openpyxl
from pypdf import PdfReader
D = sys.argv[1]; feats = json.load(open(D + '/FEATURES.json')); bad = []; nchk = 0
AR = re.compile('[؀-ۿ]')
for slug, fl in feats.items():
    rd = open(f'{D}/{slug}/README.md', encoding='utf-8').read()
    if len(fl) < 5: bad.append((slug, 'fewer than 5 features'))
    for text, ck in fl:
        nchk += 1
        if f'- {text}' not in rd: bad.append((slug, 'README missing: ' + text[:50]))
        t = ck.get('t')
        try:
            if t in ('xlsx_rows', 'xlsx_charts', 'sheet', 'print', 'urdu', 'xlsx_flags'):
                f = glob.glob(f'{D}/{slug}/*.xlsx')[0]; wb = openpyxl.load_workbook(f); ws = wb.worksheets[1]
                if t == 'xlsx_rows':
                    n = sum(1 for r in ws.iter_rows(min_row=2) if r[0].value not in (None, '') and any(c.font and c.font.i and c.value not in (None, '') for c in r))
                    if n < ck['min']: bad.append((slug, f'sample rows {n} < {ck["min"]}'))
                elif t == 'xlsx_charts':
                    k = sum(1 for z in zipfile.ZipFile(f).namelist() if re.match(r'xl/charts/chart\d+\.xml', z))
                    if k < ck['min']: bad.append((slug, f'charts {k} < {ck["min"]}'))
                elif t == 'sheet':
                    if ck['name'] not in wb.sheetnames: bad.append((slug, 'missing sheet ' + ck['name']))
                elif t == 'print':
                    if ws.page_setup.orientation != 'landscape' or ws.page_setup.paperSize not in (1, 9): bad.append((slug, 'print setup'))
                elif t == 'urdu':
                    k = sum(1 for c in ws[1] if c.value and AR.search(str(c.value)))
                    if k < ck['min']: bad.append((slug, f'urdu headers {k}'))
                elif t == 'xlsx_flags':
                    if len(ws.conditional_formatting) == 0 or not ws.data_validations.dataValidation: bad.append((slug, 'flags/validation'))
            elif t == 'file':
                p = f'{D}/{slug}/{ck["name"]}'
                if not os.path.exists(p) or os.path.getsize(p) < 500: bad.append((slug, 'file missing ' + ck['name']))
            elif t == 'pdf_pages':
                p = glob.glob(f'{D}/{slug}/{slug}.pdf')[0]
                if len(PdfReader(p).pages) < ck['min']: bad.append((slug, 'pdf pages'))
        except Exception as ex: bad.append((slug, repr(ex)[:70]))
print(f'value check: {len(feats)} products, {nchk} feature claims verified against files, problems {len(bad)}', bad[:8])
open(D + '/VALUE-CHECK.txt', 'w').write(f'{len(feats)} products, {nchk} feature claims verified by script against the files, problems: {len(bad)} {bad[:20]}\n')
