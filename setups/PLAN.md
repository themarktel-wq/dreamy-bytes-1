# 10 Digital-Product Setups — Work Plan

Owner request (2026-12-01): starting **2 Dec 2026**, run **5 work sessions every morning between 07:00 and 12:00 Pakistan time**, and build **10 complete digital-product setups — 5 for Pakistan (local) and 5 international**. Deliver **everything together in this chat** at the end (not piece by piece).

Schedule: sessions at 07:07, 08:07, 09:07, 10:07 and 11:07 PKT on 2 Dec and 3 Dec (10 build sessions = 1 setup per session), then a **final delivery session on 3 Dec at 11:55 PKT** that packages and sends everything.

## Niche rules (owner's words: "niches aise hone chahiye jo worldwide ya Pak mein Meta ke through achhe sale ho rahe hon — jaise AI automations, AI SaaS, courses etc.")
- Pick niches with evidence they sell **through Meta (Facebook/Instagram) ads** right now: e.g. Meta Ad Library activity (many long-running ads), creator/course launches, marketplace bestsellers. Cite sources in each setup's research doc.
- Mix of formats across setups: AI automation packs, AI SaaS-style tool kits (prompt apps, GPT/assistant packs, templates that work like mini-tools), courses/cohort-style video-course kits (scripts + slides + workbooks), template bundles.
- **Do not repeat** the niches already built: Skillstack (Pakistan online earning/AI skills) and Flowcrate (international n8n AI workflows). Adjacent is fine if the audience/offer is clearly different.
- Local (Pakistan): PKR pricing, JazzCash/Easypaisa, WhatsApp ordering, Roman Urdu + English copy, Pakistani examples.
- International: USD pricing, Gumroad/Lemon Squeezy/Payhip, English copy, global examples.
- Session 1 finalises the list of 10 niches in the table below (with one-line evidence each), then builds setup 01.

## What every setup must contain (folder `setups/NN-slug/`)
1. `research.md` — niche, target buyer, why it sells on Meta (evidence + links), competitors & price points, positioning.
2. **Brand** — international-quality name (checked for obvious conflicts via web search), tagline, palette, fonts, logo (SVG + PNG dark/light + profile picture).
3. **12 products** — real, usable product files (PDF guides/workbooks, spreadsheets with working formulas, Word/Docs templates, prompt packs, n8n workflow JSON, course scripts/slides, Notion-style markdown templates…) — no empty placeholders. Plus a bundle offer.
4. **Website** — single-page storefront (hero, product grid with cover images, filters, product pop-ups, bundle, FAQ, subtle text animations, mobile-friendly). Local: WhatsApp checkout. International: `#buy-<slug>` placeholders for checkout links.
5. **Creatives** — 12 product covers, banners (FB/IG cover or X/LinkedIn header, YouTube, OG), **9 posts** (1080×1350) + captions, **9 ads** (1080×1350) + ad copy.
6. **Website video** — short walkthrough MP4 (≤ 4 MB, 720p).
7. `00-START-HERE.pdf` — what's inside, products & prices, how to launch.
8. One zip `dist/<Brand>-Setup.zip` (target ≤ 15 MB).

Reuse and adapt tooling from `flowcrate/tools/` (site, brand, covers, packaging, video recorder) and `tools/` (PDF engine, spreadsheet/doc builders). Check every product file opens/renders, every site has no console errors, and every image is looked at before delivery.

## Rules for each session
- Take the **first setup with status `todo`**, set it to `in-progress`, build it completely, then set it to `done` with the zip path. Commit and push after each setup (branch `claude/lucid-goodall-2g1gq2`).
- If a session finds a setup `in-progress` from an interrupted session, finish that one first.
- **Do not send files to the owner during build sessions** — only the final delivery session sends everything, together.
- Keep total work honest: if something couldn't be done or tested, note it in the setup's `research.md` under "Open items".

## Status
| # | Market | Niche (finalised in session 1) | Brand | Status | Zip |
|---|---|---|---|---|---|
| 01 | Local (PK) | | | todo | |
| 02 | International | | | todo | |
| 03 | Local (PK) | | | todo | |
| 04 | International | | | todo | |
| 05 | Local (PK) | | | todo | |
| 06 | International | | | todo | |
| 07 | Local (PK) | | | todo | |
| 08 | International | | | todo | |
| 09 | Local (PK) | | | todo | |
| 10 | International | | | todo | |

## Final delivery session (3 Dec, 11:55 PKT)
Verify all 10 zips exist and open; build one summary PDF (`setups/ALL-SETUPS-SUMMARY.pdf`: niche, brand, products & prices, folder contents for each); then send in this chat: the summary PDF, the 10 zips, and the 10 website videos — all together in one message — with a short Roman Urdu summary of what was built and anything left open.
