# Mini-factory PROGRESS (update at every push; a wake-up should read this first)

Branch: claude/brave-shannon-wlas1c (never open a PR; never touch product-agent/daily lanes). Output dir (gitignored, zips/manifests committed with git add -f): out/
Generator: gen/ (engine.py, build_batch.py, build_v3.py value layer, run_batch.py for batch>=4, qa_batch.py, visual_qa.py, value_check.py, make_bundles2.py, qa_bundles.py, upgrade_pack.py). Strategy/dedup: STRATEGY/ (check_unique.py).

## Done
- BATCH-01 300 (v1 quality; 30 upgraded in BATCH-01-v2), BATCH-02 300 premium, BATCH-03 325, BUNDLES-01 69 bundles, UPGRADE-PACK 115 products (v3 value layer: worked example, help, Urdu headers, quick-start, filled example, low-ink PDF, USAGE-GUIDE.pdf).
- Total unique (type,niche) products: 925. check_unique over all manifests must stay at 0 violations (niche cap 25, type cap 12/8).

## Standing order (from user via parent)
Run autonomously, quality first, loop: BATCH-04 (new niches/types with v3 layer) -> BUNDLES-02 (15-25, no product in >3 bundles overall; BUNDLES-01 already used up to 3 on 595 products, see BUNDLE-MAP.csv) -> BATCH-05+ only while genuinely NEW valid combos exist. After each ~100 products/pack: commit+push, zip (<=30MB, unzip -tq), send_message parent with paths/counts/tested-untested.

## Next
- BATCH-04: new niches in gen/niche_data4.txt (group|pk in line), new types in gen/types_extra.txt + gen/t8.py, rules in gen/rules4.py, run `python3 -I gen/run_batch.py 4`.

## Known issues / honest limits
- Real Excel and real Google Sheets not tested (LibreOffice only). Urdu headings limited to 16 confident words.
- Cheat-sheet facts not independently verified. Prices are proposals. Nothing imported into the vault.

## BATCH-04 (done)
482 products (7 categories), zips out/BATCH-04-part1..3.zip (<=26 MB, unzip -tq OK). Gates: LibreOffice recalc 0 errors (343 xlsx, 32k formulas), docx->pdf 140/140, value check 0 problems, check_unique 0 violations, visual QA every 4th at 110 dpi (VIEW-*.png). Not tested: real Excel/Google Sheets. Home and Family quota was short (taxonomy exhausted). Next: BUNDLES-02.

## BUNDLES-02 (done)
18 bundles in out/BUNDLES-02 (zip out/BUNDLES-02.zip, 16 MB, unzip -tq OK); 151/198 members from BATCH-04; max reuse 3 across both bundle sets. Next: BATCH-05 only if capacity check finds genuinely new valid combos (needs new niches/types).

## BATCH-05 (done)
287 products (leftover valid combos in checklist/cheat-sheet/content/health/kids types; 25 nonsense combos filtered after visual review, 1 more dropped by value check). Zips out/BATCH-05-part1..3.zip. Gates: LO recalc 0 errors (73 xlsx), docx->pdf 211/211, value check 0 problems, check_unique 0 violations, visual QA every 4th @110dpi (VIEW-05 shows one product since dropped). Curated valid combos are now exhausted; BATCH-06 needs genuinely new niches+types.

## Capacity check after BATCH-05
193 builders; 69 types are at the 12-per-type cap and only ~124 have any room, mostly 1-5 slots in kids/event/health types that do not fit the remaining niches. Further products would need NEW types AND new niches together (about 10+ builders, 16 niches ~ 120-150 products). That is BATCH-06 if wanted: not started, to avoid padding. Totals: 1,694 unique products, 87 bundles, 115 upgrades.

## BATCH-06 (done)
135 products from 12 NEW functionally-distinct types (qist instalments, worker wages, supplier quote comparison, savings goals, zakat worksheet, warranty register, job-offer comparison, project milestones, loan schedule, trip budget, salah/Quran tracker, meeting actions) + 11 new niches. zip out/BATCH-06.zip. Gates: LO recalc 0 errors (127 xlsx, 21.6k formulas), value check 0 problems, check_unique 0, loan PMT/FV schedule verified by hand (500k/14%/24m = 24,006). Loan/zakat defaults now vary per niche (was clone risk). Next: final consolidation (MANIFEST-ALL, LISTING-COPY, QUALITY-NOTES).

## UPGRADE-PACK-2 + consolidation (done)
771 older products rebuilt with the v3 value layer (same slugs, +Rs 50/100): out/UPGRADE-PACK-2-part1..6.zip (22 MB each, product folders at zip top level). Gates: LO recalc 0 errors (286 xlsx), docx->pdf 461/461, value check 0 problems after dropping 17 that failed, check_unique 0. Master files: out/MANIFEST-ALL.csv (1,916 rows = 1,829 products + 87 bundles, latest version+zip), out/LISTING-COPY.csv, out/QUALITY-NOTES.md. NEXT: INTERNATIONAL strategy (STRATEGY-INTL/) then INTL-BATCH-01..

## INTL-BATCH-01 (done)
427 products, 38 NEW types, 141 of 146 new international niches used. out/INTL-BATCH-01-part1..3.zip (21/21/11 MB, product folders at zip top level), out/INTL-BATCH-01/{MANIFEST.csv,LISTING-COPY.csv,FEATURES.json,QA-REPORT.md,VIEW-*.png}. Strategy: STRATEGY-INTL/. Gates: LO recalc 0 errors (332 xlsx, 43k formulas), docx->pdf 96/96, value check 0 problems, uniqueness 0 violations, visual QA every 4th @110dpi. Engine got a LOC dict (paper, money format, names) so PK defaults are unchanged. NEXT: INTL-BATCH-02 (more niches+types), INTL-BUNDLES-01 (USD 12.99-34.99).

## INTL-BUNDLES-01 (done)
32 bundles (18 audience clusters, Vol.1 + Vol.2 where enough products), USD 20.99-34.99 (price about 60% of the singles' sum), 238 member slots, each INTL product in max 1 bundle. out/INTL-BUNDLES-01-part1..2.zip (bundle folders at top level, 18+2 MB) + out/INTL-BUNDLES-01/{MANIFEST.csv,BUNDLE-MAP.csv,LISTING-COPY.csv,QA-REPORT.md,contact sheet}. 596 member files re-open OK. NEXT: INTL-BATCH-02 (new types+niches).
