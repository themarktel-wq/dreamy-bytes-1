# Effective Labor Rate Tracker

A single-file tool for owner-operators of 2-4 bay auto repair shops. Your posted labor rate is what is on the sign; the effective rate is what the shop actually earns for each hour a technician works. Log each technician's day (labor sales, hours worked, hours billed) and the hours lost to waiting and comebacks, and see where the posted rate leaks. Open `index.html` in any browser. No install, no account, no subscription, works offline.

## What you get
- Daily entry per technician: labor sales, hours worked (clocked on jobs), hours billed / sold, and optional hours available (otherwise the technician's default, or a shop default).
- Definitions shown on screen: **effective labor rate** = labor sales / hours worked; **efficiency** = hours billed / hours worked; **productivity** = hours worked / hours available; **realized rate per billed hour** = labor sales / hours billed; **rate leak per worked hour** = posted rate - effective rate; **revenue gap** = posted rate x hours worked - labor sales. These are common shop terms: check them against how your own shop system defines them.
- Dashboard for last 7 or 30 days, this month, all entries or a custom range: KPIs, a technician comparison table, a weekly trend (weeks start Monday) and lost time by reason.
- Lost-time log with editable reasons (waiting for customer authorization, waiting for parts, comeback / rework, equipment problem, other). Lost hours are priced at your posted rate as an estimate.
- Printable report, entries and lost-time CSV export, JSON backup and restore. Data stays in your browser.
- Fictional sample data (2 technicians, 5 days) so you can see it working; remove it with one click.

## Who it is for
Owner-operators and managers of small independent repair shops who feel busy but not profitable and want to know whether the posted rate is the earned rate.

## Good to know
- The tool only knows what you type in. It does not connect to a shop-management system.
- Lost-time hours are a separate log for comparison: they are not subtracted from any other figure automatically.
- Percentages in the sample are fictional examples, not industry benchmarks.
- Technician names and pay-related figures are business data stored in your browser: protect your device and back up with Backup JSON.
- Tested in Chromium at desktop and 375 px phone width; not tested in Safari or Firefox.

Price: Rs 9,800 (USD 35)
