# QA report: Video Pipeline Board and Idea Runway

Result: PASS (delivered)

## What was tested
- 35 automated checks (Playwright + Chromium): runway maths (5 banked at 2 uploads per week = 2.5 weeks, below a 3-week target; moving one video to Scheduled gives 6 banked = 3 weeks, not low; Published leaves the runway), break planner (14 days at 2/week needs 4; 18 days needs 6 and is short 1; 28 days at 3/week needs 12, have 6, extra 1.5 per week; end before start rejected; break already started), insert order within a column, renaming a column, marking another column as counted, unknown column refused, CSV rows
- UI: real drag and drop of a card between columns (desktop width), tap-to-move with the "Move to..." select, state persisted after reload, checklist saved, break planner text, renamed column shown
- No page-level horizontal overflow at 390px on all 4 tabs (the board scrolls sideways inside its own container); no console errors; no undefined/NaN text
- One test expectation of mine was wrong (banked count) and was corrected; the drag test first failed because the card was grabbed on its menu, which is why it is grabbed by the title

## What was NOT tested
- Drag and drop on a real touch screen (phones should use "Move to...", which is tested); Safari, Firefox
- Hundreds of cards
- The runway counts finished videos only; it does not model time to finish them

Test command: `node tools/tests/d20261204_video_board.test.js <html>`
