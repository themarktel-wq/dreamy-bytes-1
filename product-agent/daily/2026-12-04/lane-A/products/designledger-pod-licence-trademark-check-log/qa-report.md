# QA report: DesignLedger (d20261204-A07)
Test file: `tools/tests/d20261204a_designledger.test.js` (25 checks, all pass).

**Logic (node):** six flag combinations as specified: all Y/Y with proof and checks = green; commercial N = red; POD or commercial unknown = red; text without trademark check = amber; no proof (blank or spaces) = amber; a check with a concern = red. Also: no assets, missing platform or reverse check, check without date = amber; attribution wording rule; red designs list missing items; checklist items and the n/a trademark case; report counts; CSV formula-cell neutralising; backup validation.

**Browser (Playwright, Chromium only, 390 px):** no horizontal page overflow on 3 tabs; example designs flag as amber, red, red; live flag change when a check or asset is edited; add and delete assets, checks and designs; printable evidence sheet (print emulation, HTML escaped, PDF generated); persistence after reload; export round trip (backup, reset, restore gives identical data); CSV export; invalid file rejected; localStorage blocked; zero console errors. Phone screenshot viewed.

**Not tested:** Firefox and Safari; real printers or visual page-by-page check of the evidence sheet; real phones; use with real licences. The risk logic is a simple rule set over typed entries and cannot check actual licences or trademarks.
