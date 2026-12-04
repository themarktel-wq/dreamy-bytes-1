# QA: Address Gate: COD Address Quality Checker

Tested (Playwright, Chromium, 27 checks, all pass):
- 8 sample address cases with hand-computed scores: complete (100), +92 and 0092 phone formats, landline rejected (80), city-only address (35), no number (80), no landmark (85), unknown city, city taken from the address text, Roman Urdu address (gali, mohalla, opposite)
- Duplicate phone is a warning and does not change the score
- UI: score, English and Roman Urdu messages for an incomplete address (asks missing questions only) and a complete one (asks for YES)
- Batch CSV with quoted commas, duplicate phone across formats, results CSV export
- Editable city list takes effect and persists after reload; reset; no horizontal overflow at 390px wide; no console errors

NOT tested:
- Real customer addresses; accuracy on local naming (many valid addresses will not match the keyword lists until you add your area words)
- Firefox, Safari, mobile browsers

Test script: daily/2026-12-04/lane-B/tests/test_addressgate.js (kept outside the product folder)
Deviation from spec: none (duplicate phone is a warning, not part of the score)

State: pass
