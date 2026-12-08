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
