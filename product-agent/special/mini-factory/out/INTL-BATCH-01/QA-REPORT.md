# QA report

- XLSX structure (Start here sheet, A4 landscape print setup + titles, dropdown/number validation, colour-flag rules, 8+ sample rows, 4+ tips + how-to): 332 checked, problems: 0 []; sheets without dropdown/number validation (text/date-only layouts): 0; without colour-flag rules (no status columns): 0

- XLSX recalculated in LibreOffice: 332 files, 43367 formulas, files with errors: 0 []

- DOCX converted to PDF by LibreOffice: 96/96; native PDFs read: 716; bad: []

- README first/last line + cover (palette, <=900x675): 428 folders, problems: []

- check_unique (type+niche, title similarity, content hash, vault slugs, caps): 428 rows checked, 0 violations []

Not tested: opening in real Microsoft Excel/Word; formulas using TODAY() depend on the open date; imports into the Vantix vault.
