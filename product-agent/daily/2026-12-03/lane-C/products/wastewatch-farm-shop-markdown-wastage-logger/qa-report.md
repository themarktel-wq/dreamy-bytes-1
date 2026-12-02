# QA: WasteWatch: Farm Shop Markdown and Wastage Logger

**Tested**
- Playwright (Chromium) suite tools/tests/d20261203_wastewatch.test.js: 38 checks pass (calculation edge cases incl. over-allocation, zero quantity, no item, no shelf life; sample-shop totals checked against an independent calculation; category and reason tables; prompts and the prompt-window setting; best markdown day; markdown % setting; flagged rows excluded from totals; add batch via the UI; CSV content and formula-injection protection; HTML escaping; persistence after reload; backup and restore round trip; bad backup refused; no horizontal overflow at 390 px; no console errors).

**NOT tested**
- Chromium only: not tested in Safari, Firefox or on a real phone
- Browser storage can be cleared by the browser: use the JSON backup regularly
- The best markdown day describes past batches only; it is not a demand forecast and was only checked on made-up sample data
- Not a food-safety tool: it does not know date-label or food-safety rules

State: pass
