# QA: SEO Report Builder with AI-Visibility Section

Tested:
- Playwright (Chromium): MoM and YoY deltas checked by hand (clicks -10.13%, impressions +10.64%, leads +12%, position -6.67% counted as better, YoY +20.34%)
- Headline text and "why traffic changed" note logic, all 8 sections, 4 sparklines, local section hides when empty
- Edit changes the headline, add month and client, logo upload (data URL), brand colour, JSON roundtrip, reload persistence
- A4 PDF printed through Chromium: 2 pages; editor hidden in print; no horizontal overflow at 390 px

NOT tested:
- Safari/Firefox, real phones
- Real Search Console or GA4 data (nothing is connected: you type the numbers)
- Whether AI-Overview effects explain any real client drop

Test script: tests/test_seoreport.js (kept outside the product folder)

Deviation from spec: Report prints on 2 A4 pages with the example data (spec said print PDF; no page limit was set).

State: pass
