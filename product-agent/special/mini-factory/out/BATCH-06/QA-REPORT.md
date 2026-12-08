# QA report

- XLSX structure (Start here sheet, A4 landscape print setup + titles, dropdown/number validation, colour-flag rules, 8+ sample rows, 4+ tips + how-to): 127 checked, problems: 0 []; sheets without dropdown/number validation (text/date-only layouts): 0; without colour-flag rules (no status columns): 2

- XLSX recalculated in LibreOffice: 127 files, 21660 formulas, files with errors: 0 []

- DOCX converted to PDF by LibreOffice: 8/8; native PDFs read: 151; bad: []

- README first/last line + cover (palette, <=900x675): 135 folders, problems: []

- check_unique (type+niche, title similarity, content hash, vault slugs, caps): 135 rows checked, 0 violations

Not tested: opening in real Microsoft Excel/Word; formulas using TODAY() depend on the open date; imports into the Vantix vault.
