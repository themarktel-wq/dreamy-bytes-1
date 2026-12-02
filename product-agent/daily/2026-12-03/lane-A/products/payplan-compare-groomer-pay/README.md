# PayPlan Compare: Groomer Hourly vs Commission vs Greater-Of

A single-file tool for pet grooming salon owners with 1 to 5 groomers. Enter each groomer's hours, hourly floor, commission percent and bonus rule, add a real week of grooming tickets, and PayPlan Compare runs that week through four pay plans (hourly, commission, greater-of, and hourly plus a production bonus) so you can see what each groomer would earn, what the salon keeps and how it compares with today's plan before you announce a change. Open `index.html` in any browser. No install, no account, no subscription, works offline.

## What you get
- **Groomers:** name, paid hours per week, hourly floor rate, days worked per week, commission %, production bonus (an amount per dog above a threshold in the week) and the plan each is paid on now.
- **Tickets:** date, dog or service, service price, minutes and an optional tip, for any week. Tips are left out of the commission base unless you switch that on.
- **Plans:** A Hourly = hours x rate. B Commission = commission % x service revenue. C Greater-of = the higher of A and B for the week, or day by day if you choose (the daily floor is weekly hours / days worked x rate; days without tickets still get the floor). D Hourly + bonus = A + bonus x dogs above the threshold.
- **Comparison:** for each groomer and plan: pay, the change versus the current plan (red when the groomer would earn less), what the salon keeps (service revenue - pay, before other costs) and pay as a share of revenue; plus dogs per hour and revenue per hour. A salon card adds up all groomers.
- Week picker with previous / next, printable summary, comparison CSV, JSON backup and restore. Data stays in your browser.
- Two fictional sample groomers with 25 tickets so you can see it working; remove them with one click.
- An editable reference-notes box with example figures from public sources (commission of roughly 40-60% of the service price; a self-reported groomer base around $17.33 per hour). They are references for comparison only, not recommendations.

## Who it is for
Owners of grooming salons with 1-5 employee groomers who are thinking about changing a pay plan and want to see the numbers first.

## Good to know
- The tool shows arithmetic on the week you enter. It does not know your other costs, your local pay rules or how groomers will react, and it gives no employment-law advice. Minimum wage, overtime and how commission and tips must be treated differ by location: check yours.
- Sample numbers are fictional examples, not recommended pay.
- Groomer names and pay details are business data stored in your browser: protect your device and back up with Backup JSON.
- Tested in Chromium at desktop and 375 px phone width; not tested in Safari or Firefox.

Price: Rs 8,120 (USD 29)
