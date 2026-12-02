# Nuc and Queen Preorder Waitlist Manager

A seller-side manager for spring nucs, queens and packages. Set an order cap per product, take deposits, let overflow orders join a waitlist automatically, assign pickup windows and print a pickup sheet showing the balance due.

**Features**
- Products with price, cap and deposit per unit
- Orders with status confirmed, waitlist, ready, picked up or cancelled; cap full means the order waits, a cancellation or a higher cap promotes waiting orders oldest first (an order that does not fit never blocks smaller ones behind it)
- Deposits received, discounts, balance due per order
- Pickup windows with "shift all by N days" for weather delays and a message template per order (copy and send yourself)
- Printable pickup sheet grouped by window
- Realized price report: units picked up, revenue, average per unit after discounts, discounts given, unsold cap
- CSV export; saved in your browser (localStorage)

**Who it is for:** Small producers selling roughly 10 to 100 nucs, queens or packages a season by pre-order.

**Needs:** Any modern browser. Open the HTML file; no install, no internet, no account. It does not take online payments or send messages: you copy the message text and send it yourself.

Price: PKR 8,120 / $29
