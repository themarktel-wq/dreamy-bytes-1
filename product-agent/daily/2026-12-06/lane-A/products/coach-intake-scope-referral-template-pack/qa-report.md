# QA report: Coach Intake, Scope-of-Practice Notice and Referral Template Pack (d20261206-A13)
Date: 2026-12-06. Everything under Tested was actually run.

## Tested
- Built with python-docx, converted to PDF with LibreOffice; `qa/test.py` ran 55 checks, 0 failed (`qa/test.txt`): all 7 DOCX and 7 PDF files exist and open; each DOCX has content and [bracket] fields; the disclaimer footer is present in each DOCX and on every PDF page (9 PDF pages in total, none over 3 per document); a scan of all text found no medical-advice wording (calorie, macro, dose, medicine names, "you should take", diet-plan wording and similar) and no undefined/None; the intake has ten yes/no health-readiness questions and routing text sending "yes" answers to a licensed professional; the scope notice states no diagnosis, treatment, cure or prevention and no prescribing of diets; the Start Here page cites the 47-state point as a summary and tells readers to check their own rules; the disclaimer page tells readers to have it reviewed.
- Rendered page images of the intake form were checked by eye after fixing the table column widths (the health questions were first squeezed into equal columns).

## Not tested
- Opening in Microsoft Word or Google Docs (only python-docx and LibreOffice were used); fonts may differ slightly.
- Legal suitability of any wording in any country or state: no lawyer review, and this is stated in the pack. Whether the health-readiness questions suit your insurer or professional body.
- Not market tested; evidence confidence is medium.

Result: PASS (shippable as templates; legal review is the buyer's responsibility).
