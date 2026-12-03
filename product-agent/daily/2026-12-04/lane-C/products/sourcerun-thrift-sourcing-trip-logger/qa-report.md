# QA: SourceRun: Thrift Sourcing Trip and Mileage Logger

**Tested**
- Playwright (Chromium) suite tools/tests/d20261204_sourcerun.test.js: 24 checks pass (multi-stop trips, per-store cost and revenue per sellable item, miles share and driving cost, monthly totals, verdicts incl. break-even and waiting for revenue, edit without duplicating, blank mileage rate, validation, persistence, HTML escaping, CSV rows, delete, JSON backup/restore, bad file rejected, demo data, no console errors, no page overflow at 390 px).

**NOT tested**
- Chromium only: not tested in Safari or Firefox or on a phone
- Mileage rates are not supplied: the user enters the rate that applies to them
- Not tested with real sourcing data
- Browser storage can be cleared: use Backup JSON

State: pass
