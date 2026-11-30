# Garment Claim Calculator

A single-file calculator for dry cleaners and wash-and-fold shops that answers a lost or damaged garment claim consistently, under the shop's own written claim policy. Set your policy once (depreciation by age and expected life, a cleaning-charge refund, a cap per item, a cap per order, and a wash-and-fold cap based on weight and the per-pound charge), enter the claim, and get the reimbursement with the working shown and a printable decision letter. Open `index.html` in any browser. No install, no account, works offline; your data stays in this browser.

## What you get
- Policy settings you control: depreciation on or off, expected life in years for six categories (editable), minimum value kept (floor %), refund of the cleaning charge when an item is lost or ruined, cap per item, cap per order, wash-and-fold cap as a multiple of item weight times per-pound price, wording to print on letters
- Claim entry: customer, order number, item, category, claim type (for your log), age, price paid, damage extent %, service (dry cleaning or wash and fold), cleaning charge, item weight, per-pound price, amount already paid on the order, decision (approve or deny) and the reason for a denial
- Result: the reimbursement, the rule that limited it (if any) and every step of the working
- Printable decision letter (approval with the working, or denial with your reason), editable before printing
- Claim log with CSV export (spreadsheet formula injection guarded); saves in your browser; works offline; phone friendly

## How it works
Value kept = the larger of the floor % and 1 - age / expected life. Reimbursement = price paid x value kept x damage extent, plus the cleaning charge when the item is lost or ruined (extent 100%), then limited by the strictest of your caps. The per-order cap is reduced by what you have already paid on that order.

## Important: not legal advice
Consumer protection and claims rules differ by country and state (for example on notice of your policy, minimum reimbursement and time limits). The policy settings are placeholders: set them to match your own written policy and check what the law where you operate requires; ask a lawyer if unsure. The calculator applies the numbers you enter; it does not know the law, and it does not decide whether a claim is valid. Examples from public pages (one wash-and-fold service capping reimbursement at 10 times the item's weight times the per-pound charge, another at $750 per wash-and-fold order, and the common use of depreciated value) are illustrations only, not recommendations.

## Who it is for
Dry cleaners, laundromat drop-off services and wash-and-fold shops that handle damage and loss disputes ad hoc.

Price: Rs 7,000 (about USD 25), one-time. PKR is an approximate conversion at about Rs 280 per USD.
