# QA report: Egg Carton Label and Compliance Checklist Pack

Result: PASS (delivered)

## What was tested
- Built with python-docx; re-opened with python-docx (tables and paragraphs load)
- Rendered to PDF with LibreOffice: exactly 8 pages as the README states; the 30-up sheet is one page with 30 "Pack date" fields; the 6-up sheet is one page with 6; the worksheet spans pages 2 to 3; no blank pages (a blank page after the 30-up sheet was found and fixed)
- Looked at the rendered images of both label pages: text fits in every cell, nothing overflows or is cut off
- Content check: the pack quotes no regulation text, states no state rule, and makes no claim that eggs or labels are safe or compliant; safe-handling statement is a placeholder that points to the state authority and 21 CFR 101.17(h)

## What was NOT tested
- Microsoft Word itself (only LibreOffice rendering); page breaks and table heights can shift slightly in Word
- Printing on real label stock or matching any brand's template (grids are generic, as the README says)
- Whether the questions cover every state's rules (they are a prompt for the seller to ask, not a legal checklist)
- Accessibility checks

Test: `python3 tools/docs/d20261203_egg_label_pack.py out.docx` then `soffice --headless --convert-to pdf` and count pages and "Pack date" per page.
