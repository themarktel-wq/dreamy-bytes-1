# QA: COD Confirm n8n Flow for Sheet-Based Stores

Tested (local simulator tools/n8n/d20261204_b06/sim.js with mocked Google Sheets, email, WhatsApp and SMS; 26 scenarios, all pass):
- Sending: new and "new" rows get the Roman Urdu message with name, order, amount; phone formats +92 with spaces, 0092, 0300..., ten digits, 92... all normalise to +923001234567; landline and empty phone are rejected (owner alert, status bad-phone, no message); already awaiting/confirmed/cancelled/no-reply rows are not messaged again; several orders in one run; blank rows and empty sheet
- Replies: YES, "Haan ji", ok confirm the newest awaiting order for that phone; NO / "nahi..." cancels and logs the customer's words; Twilio-style and WhatsApp Cloud API payloads; other text forwarded to the owner without changing the order; unknown numbers, already confirmed orders and empty bodies
- Timeouts: flagged "call before dispatch" after the wait time, still waiting before it, no auto-cancel unless enabled, other statuses and broken timestamps ignored
- Every expression and Code node is executed, including the disabled WhatsApp and SMS nodes (templates in both languages checked); no undefined/NaN in message text; sheet updates carry the right order_id and values
- Not tested here: the autoCancel = yes path (default is no; the cancel branch exists in the Decide code but has no simulator scenario)

NOT tested:
- A real n8n instance, real Google Sheets, SMTP, WhatsApp Cloud API or SMS provider
- WhatsApp template approval rules and delivery
- Time zones: timestamps are UTC

Generator: tools/n8n/d20261204_b06/build.py; tests: gen_tests.py and sim.js (kept outside the product folder)
Deviation from spec: three workflow files; polling the sheet instead of a Wait node; sheet row trigger replaced by a 15-minute schedule read

State: pass (simulator only)
