# QA report

- XLSX structure (Start here sheet, A4 landscape print setup + titles, dropdown/number validation, colour-flag rules, 8+ sample rows, 4+ tips + how-to): 343 checked, problems: 0 []; sheets without dropdown/number validation (text/date-only layouts): 2; without colour-flag rules (no status columns): 12

- XLSX recalculated in LibreOffice: 343 files, 32045 formulas, files with errors: 0 []

- DOCX converted to PDF by LibreOffice: 140/140; native PDFs read: 764; bad: []

- HTML in Chromium (load, click, no console/page errors): html 1 bad 0

- README first/last line + cover (palette, <=900x675): 484 folders, problems: []

- check_unique (type+niche, title similarity, content hash, vault slugs, caps): 484 rows checked, 0 violations

Not tested: opening in real Microsoft Excel/Word; formulas using TODAY() depend on the open date; imports into the Vantix vault.
