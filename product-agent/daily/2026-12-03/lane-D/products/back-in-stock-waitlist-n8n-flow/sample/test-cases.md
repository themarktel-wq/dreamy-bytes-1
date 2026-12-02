# Test cases run in the simulator (all passed)

Each case feeds fake Stock and Waitlist rows to the workflow and checks which nodes run and what the email, the Mark notified update and the log contain.

1. plant back in stock: one email, request marked notified and logged
2. plant still out of stock (qty 0): nobody emailed
3. already notified: not emailed again
4. opt-out values (yes, STOP, y) all respected
5. opt-out on any row of a customer stops all their notes
6. one customer waiting for two plants gets ONE email listing both
7. same customer, email in different case, grouped into one note
8. only waiting customers of the restocked plant are emailed
9. daily cap of 2: only the 2 longest-waiting customers get a note
10. cap counts customers already emailed today
11. cap already used up today: nobody more is emailed
12. notified yesterday does not use up today's cap
13. invalid email, blank plant and unknown plant are skipped
14. minimum qty setting: qty 2 with minimum 3 is not "in stock"
15. minimum qty setting: qty 3 with minimum 3 is emailed
16. blank, text or negative qty is not treated as stock
17. empty waitlist sheet
18. empty stock sheet
19. no price or link: email has no empty brackets
20. first come first served ordering by requested date

These were run in a local simulator with mocked Google Sheets and email. They were not run in a real n8n.
