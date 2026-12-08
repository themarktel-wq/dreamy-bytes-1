# QA: SEO Content Brief Builder

Tested (Playwright, Chromium, 34 checks, all pass):
- Empty brief is 0% with 14 missing items; the example brief is 100%; removing the deadline gives 93% (13 of 14) and lists it; max below min fails the word-count item
- Meta counters: 60/60 and 155/155 are fine, 61/60 and 156/155 turn red and count as missing
- Competitor helper: counts 1000, 1500, 2000 give average 1500 and range 1350 to 1650; empty input asks for counts
- Outline: up, down, up on the first item (no-op), delete
- Markdown export has title, H2/H3 outline, link anchors, competitor gaps, meta counters; plain text has no Markdown symbols; Download .md filename and content; JSON export and import roundtrip
- Library: new, duplicate, delete, persistence after reload; print shows the brief only; no horizontal overflow at 390px wide
- A real bug was found and fixed during testing: clipboard write failures were not caught and the page claimed "Copied"; it now falls back and reports honestly

NOT tested:
- Real clipboard in a normal browser window (the test browser blocks clipboard access, so only the prepared text and the fallback message were checked)
- Firefox, Safari, mobile browsers

Test script: daily/2026-12-05/lane-B/tests/test_contentbrief.js (kept outside the product folder)
Deviation from spec: none

State: pass
