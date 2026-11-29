# Design Budget and Markup Sheet

An Excel / Google Sheets workbook for solo interior designers who buy at trade prices and resell to clients. Enter each item once (list price, trade discount, shipping, and the markup you choose) and see your cost, the client price, profit and margin for every line, totals by category against the client's budget, the project total, and a payment schedule built from percentages you enter. Open it in Microsoft Excel, Google Sheets or LibreOffice. No macros, no add-ins, no subscription.

## What you get
- **Items sheet**: room, category, item, vendor, quantity, list price, trade discount %, shipping cost for the line, your markup % on cost. Grey columns show net cost each, line cost, client price, profit, margin on price and client price each. A flag marks any line where you left the markup blank (it would be priced at cost).
- **Categories sheet**: your own category list with an optional client budget for each, then cost, client price, profit, margin, budget minus client price and an Under / On / Over budget status, with a chart.
- **Summary sheet**: total cost, client price, profit, margin on price, markup on cost, lowest and highest line margin and the spread between them (to spot inconsistent pricing), overall budget variance, a check for client price that is not in any listed category, and how much of the total the payment schedule covers.
- **Schedule sheet**: milestones with a percentage and a due date each; amount due and running total, with a warning if the schedule is not 100%.
- **Inputs sheet**: project name, client, optional overall client budget (if blank, the sum of the category budgets is used).
- Start Here sheet with instructions. A fictional sample project (11 lines) so you can see it working; delete the yellow sample cells and enter your own.

## Who it is for
Solo interior designers and small studios who sell furnishings, lighting, rugs and window treatments at a markup and want to see margin per item and per project instead of guessing.

## Good to know
- **There are no default markup percentages.** Every markup, discount and schedule percentage in the sample is a fictional example, not a recommendation or an industry average. Enter your own.
- Markup is on your cost (net price plus shipping); margin is profit as a share of the client price. They are shown separately because they differ (a 40% markup is a 28.6% margin).
- Client price is before sales tax and before your design fees. Taxes, fees and contract terms depend on where you work: handle them separately. This is a planning and record-keeping tool, not tax, legal or accounting advice.
- Capacity: 40 item lines and 8 categories. To add more lines, insert rows inside the table range and copy the grey formulas down.
- Verified by recalculating in LibreOffice; not opened in Excel, Excel for Mac or Google Sheets in this build.

Price: Rs 6,720 (USD 24)
