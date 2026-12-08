# QA report: BUNDLES (15 starter kits)

- Built by make_bundles.py from products in BATCH-01 (v2 versions where upgraded), BATCH-02 and BATCH-03; files are unchanged copies. 8-12 files each, priced Rs 799-1,499 (about half the sum of the single prices; the README states the single-price sum).
- Checked: every README starts with '# ' and ends 'Price: Rs X (USD Y)' at 280/USD; every cover is a palette PNG <= 900x675; BUNDLES.zip passes unzip -tq; included files are the already-QA'd product files (XLSX 0 formula errors, DOCX/PDF/HTML pass in their batch reports).
- Looked at: all 15 bundle covers (contact-sheet-bundles.png) and the README file lists of kiryana, freelancer, hostel-owner and homemaker. First attempt gave irrelevant files (e.g. social analytics in the kiryana pack), so relevance rules (allowed categories per bundle + excluded types) were added and 25 support products were built to fill thin niches.
- Not checked: each bundle's usefulness as a purchase (no market data); the freelancer pack is the thinnest (8 files, discount only about 20%).
- Manifest: MANIFEST.csv has bundle=BUNDLE, files_count, individual_sum_rs and included_slugs.
