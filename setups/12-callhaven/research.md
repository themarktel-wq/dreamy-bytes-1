# 12 — Callhaven (International) · AI voice agent agency kit
Batch 2, concept **phone-call** (`_engine/concepts/phone-call.py`).

## Niche & buyer
- **Buyers:** freelancers, marketers and small agencies who want to build and sell AI receptionists (inbound voice agents) to local businesses such as dental, HVAC, law, real estate, salons, restaurants, med spas and auto repair.
- **Offer:** an 8-module course plus 11 tools:
  - prompt library
  - 8 niche call flows
  - missed-call ROI calculator (Excel)
  - pricing & margin calculator (Excel)
  - onboarding kit (Word)
  - proposal & agreement templates (Word)
  - QA scorecard (Excel)
  - compliance guide
  - outreach & demo playbook (Word)
  - tool-stack guide
  - 30-day plan (Excel)
- **Pricing:** $19–69 per product; Agency Pass $149 (value $778).

## Evidence of demand (directional, not sales data)
- **Udemy courses:**
  - "Build an AI Voice Agent Agency (no code, Retell AI + n8n)": https://www.udemy.com/course/build-an-ai-voice-agent-agency-no-code-retell-ai-n8n/
  - "AI Automation Agency: sell AI agents to local businesses": https://www.udemy.com/course/ai-automation-agency-sell-ai-agents-to-local-businesses/
- **Coursera:** "Vapi AI voice receptionist with n8n": https://www.coursera.org/learn/vapi-ai-voice-receptionist-n8n
- **Fiverr:** many "AI receptionist / Vapi / Retell" gigs, e.g. https://fiverr.com/gropop/build-an-ai-voice-agent-receptionist-or-caller-using-vapi-retell-ai
- **Stat used in posts:** "28% of calls to businesses go unanswered on average", from CallRail (Sept 2025, vendor data), labelled as such.
  - https://www.callrail.com/blog/missed-calls-cost-businesses-more-than-ever
  - The often-quoted "62%" traces to a small 2016 study, so I did not use it.

## Compliance basis
- **FCC Declaratory Ruling FCC 24-17 (Feb 2024):** AI-generated voices are "artificial" under the TCPA, so outbound AI-voice calls need prior consent.
  - https://www.fcc.gov/document/fcc-makes-ai-generated-voices-robocalls-illegal
  - Orrick: https://www.orrick.com/insights/2024/02/Did-the-FCC-Really-Ban-AI-Generated-Voice-Calls-No-But-Restrictions-Apply
- **Kit rule:** inbound + opted-in reminders only, **no AI cold calling**, AI disclosure at the start of every call, recording-consent notes, HIPAA caution.

## Brand
- **Callhaven:** "call" + "haven". A web search on 3 Dec 2026 found no product with this name (similar but different: CallHippo, Callab AI).
- **Palette:** teal `#14B8A6`, violet `#8B5CF6`, mint `#99F6E4`, ink `#0A0F1F`.
- **Font:** Onest (new).

## Visual concept
- **phone-call:** everything is drawn as phone UI:
  - covers: phone call screens with rings and waveforms
  - posts:
    - incoming-call screens
    - call transcripts
    - owner notifications
    - 6-step call-flow diagram
    - big sourced stat with waveform
    - pricing tiers
  - website: phone hero with floating notifications, cards with live dots
- All calls and businesses are labelled demo/fictional. No vendor logos.

## Honesty
- No income claims.
- ROI calculator uses the client's own numbers and is labelled an estimate.
- Example packages are labelled examples.
- Compliance guide is general information, not legal advice.

## QA
- Spreadsheets recalculated with no errors. Spot checks:
  - ROI example: 600 calls → $6,300 at risk, 12.7× price.
  - Margin verdicts OK/OK/RAISE PRICE match the 40%/60% thresholds.
  - QA summary shows "Keep testing" until 40 tests are scored.
- Website:
  - no console errors
  - 390 px mobile width
  - filters: all 12 · course 2 · build 3 · sell 4 · run 3
- All images viewed. Fixed:
  - footer overlapping the phone on call posts
  - small content on flow, notification and pricing posts
  - top-bar price unreadable (white on mint); fixed in the engine for all setups
- Bundle value: $778.

## Open items
- Trademark check; domain callhaven.co; checkout links are `#buy-<slug>` placeholders.
