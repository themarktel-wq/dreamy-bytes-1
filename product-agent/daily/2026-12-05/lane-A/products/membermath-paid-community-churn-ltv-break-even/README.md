# MemberMath: Paid Community Churn, Lifetime Value and Break-Even

A single-file calculator for owners and managers of paid membership communities. Enter your price, new members per month, current members, monthly churn and costs, and MemberMath shows lifetime value, expected lifetime, where your membership settles, how many members cover your costs, a 12-month projection, what one or two points of better retention are worth, and a cohort table for the "cancels after one to three payments" problem, all from your own numbers. Open `index.html` in any browser. No install, no account, no subscription, works offline.

## What you get
- **Inputs:** monthly price (and an optional annual price with the share of members on it), new members per month, current members, monthly churn % (or the members at the start of a month and the cancellations, to compute it), early cancellations after payments 1, 2 and 3 (optional), platform / payment fee %, and fixed monthly costs (platform, tools, the manager time you want to count).
- **Results:** revenue per member per month, churn, expected lifetime (1 / churn), lifetime value after fees (ARPU x (1 - fees) / churn), the member count the community settles near (new members / churn), break-even members (fixed costs / (ARPU x (1 - fees))) and whether you are above or below it.
- **12-month projection:** members, MRR, fees, fixed costs, profit and cumulative profit using members next month = members x (1 - churn) + new members.
- **Retention uplift:** the same projection with churn lowered by 1 and 2 points: extra members, MRR, 12-month profit and LTV.
- **Cohort of 100 new members:** payments, share still paying, revenue after fees and cumulative revenue per member, with your early-cancel percentages for payments 1-3 if you enter them.
- An editable reference-notes box with unverified vendor and article context (monthly churn ranges quoted for different community models; an annual churn figure that is not comparable). CSV export of the projection, JSON backup and restore. Data stays in your browser.
- Example numbers (price 49, churn 5%, fees 5%, 200 members, 20 new a month) so you can see it working; clear them with one button.

## Who it is for
Owners and managers of paid communities (membership sites, coaching groups, cohort communities) who want their own retention math instead of copied benchmarks.

## Good to know
- Everything comes from the numbers you type. The model assumes steady churn and joins, no price changes, no refunds and no taxes. Annual and monthly churn are not comparable: use a monthly figure.
- The reference notes are not benchmarks for your community.
- Tested in Chromium at desktop and 375 px phone width; not tested in Safari or Firefox.

Price: Rs 8,120 (USD 29)
