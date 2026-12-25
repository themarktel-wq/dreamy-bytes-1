# 10 Digital-Product Setups — Work Plan

Owner request (2026-12-01): starting **2 Dec 2026**, run **5 work sessions every morning between 07:00 and 12:00 Pakistan time**, and build **10 complete digital-product setups — 5 for Pakistan (local) and 5 international**. Deliver **everything together in this chat** at the end (not piece by piece).

Schedule (updated 2 Dec): the 2 Dec morning slots were missed, so work started on 2 Dec ~11:40 PKT (niche list + setup 01). Scheduled sessions: 07:07, 08:07, 09:07, 10:07, 11:07 PKT on **3 Dec and 4 Dec** (trigger `trig_01VATuU6hz5xSxNhqe1uGXr7`) for setups 02–10 (+1 buffer session), then **final delivery on 4 Dec at 11:55 PKT** (trigger `trig_0197ftmWftpdNs9QzYKz6EVw`).

## Niche rules (owner's words: "niches aise hone chahiye jo worldwide ya Pak mein Meta ke through achhe sale ho rahe hon — jaise AI automations, AI SaaS, courses etc.")
- Pick niches with evidence they sell **through Meta (Facebook/Instagram) ads** right now: e.g. Meta Ad Library activity (many long-running ads), creator/course launches, marketplace bestsellers. Cite sources in each setup's research doc.
- Mix of formats across setups: AI automation packs, AI SaaS-style tool kits (prompt apps, GPT/assistant packs, templates that work like mini-tools), courses/cohort-style video-course kits (scripts + slides + workbooks), template bundles.
- **Do not repeat** the niches already built: Skillstack (Pakistan online earning/AI skills) and Flowcrate (international n8n AI workflows). Adjacent is fine if the audience/offer is clearly different.
- Local (Pakistan): PKR pricing, JazzCash/Easypaisa, WhatsApp ordering, Roman Urdu + English copy, Pakistani examples.
- International: USD pricing, Gumroad/Lemon Squeezy/Payhip, English copy, global examples.
- Session 1 finalises the list of 10 niches in the table below (with one-line evidence each), then builds setup 01.

Sources for niche choice: Gumroad trends 2026 (conversionproplus.com), Digital Applied AI products guide, Outfy Etsy bestsellers, Udemy Urdu course enrolments (see research chat 2 Dec). Seller blogs = directional, not sales data.

## What every setup must contain (folder `setups/NN-slug/`)
1. `research.md` — niche, target buyer, why it sells on Meta (evidence + links), competitors & price points, positioning.
2. **Brand** — international-quality name (checked for obvious conflicts via web search), tagline, palette, fonts, logo (SVG + PNG dark/light + profile picture).
3. **12 products** — real, usable product files (PDF guides/workbooks, spreadsheets with working formulas, Word/Docs templates, prompt packs, n8n workflow JSON, course scripts/slides, Notion-style markdown templates…) — no empty placeholders. Plus a bundle offer.
4. **Website** — single-page storefront (hero, product grid with cover images, filters, product pop-ups, bundle, FAQ, subtle text animations, mobile-friendly). Local: WhatsApp checkout. International: `#buy-<slug>` placeholders for checkout links.
5. **Creatives** — 12 product covers, banners (FB/IG cover or X/LinkedIn header, YouTube, OG), **9 posts** (1080×1350) + captions, **9 ads** (1080×1350) + ad copy.
6. **Website video** — short walkthrough MP4 (≤ 4 MB, 720p).
7. `00-START-HERE.pdf` — what's inside, products & prices, how to launch.
8. One zip `dist/<Brand>-Setup.zip` (target ≤ 15 MB).

**Engine:** each setup is `setups/NN-slug/config.py`; build with `python3 setups/_engine/engine.py setups/NN-slug` (→ `build/`, then copy zip + video to `setups/dist/`). See `setups/01-rangkit/config.py` as the reference config (products as markup strings for PDFs, callables using `filegen.xlsx/docx` for sheets/Word). Check: recalc xlsx with `soffice --headless --convert-to xlsx`, screenshot site, look at visuals.

Reuse and adapt tooling from `flowcrate/tools/` (site, brand, covers, packaging, video recorder) and `tools/` (PDF engine, spreadsheet/doc builders). Check every product file opens/renders, every site has no console errors, and every image is looked at before delivery.

## Rules for each session
- Take the **first setup with status `todo`**, set it to `in-progress`, build it completely, then set it to `done` with the zip path. Commit and push after each setup (branch `claude/lucid-goodall-2g1gq2`).
- If a session finds a setup `in-progress` from an interrupted session, finish that one first.
- **Do not send files to the owner during build sessions** — only the final delivery session sends everything, together.
- Keep total work honest: if something couldn't be done or tested, note it in the setup's `research.md` under "Open items".

## Naming & niche rules (owner feedback 2 Dec — IMPORTANT)
Owner rejected "Rangkit" (Urdu-mix name) and the soft niches (fashion kit, Notion templates, MDCAT, home business, property dealers).
- **Names:** web-check every name first (Reelhouse and Agentdesk were taken and replaced). Premium English compound names in the style of Skillstack / Flowcrate (two real English words, 8–11 letters, easy to say). No Urdu-mix, no cute misspellings. Quick web check for an obvious conflict in the same niche.
- **Niches:** only hot, high-ticket-feeling offers that sell on Meta now: AI tools/automation, AI-SaaS-style kits, and courses (course workbook + scripts + templates). Local setups are also English-branded (copy can mix Roman Urdu).

## Status
| # | Market | Niche | Brand | Status | Zip |
|---|---|---|---|---|---|
| 01 | Local (PK) | AI freelancing course (Urdu): sell AI-powered services on Fiverr & Upwork — replaced Rangkit (clothing kit, owner rejected) | Gigcraft | done | `setups/dist/Gigcraft-Setup.zip` (6.4 MB) |
| 02 | International | AI UGC video ads course + kit (make UGC-style ads with AI actors/video tools; for brands, freelancers, agencies) | Castframe | done | `setups/dist/Castframe-Setup.zip` (6.3 MB) |
| 03 | Local (PK) | AI content creator course (Urdu/English): AI reels, AI voice-over, faceless pages, CapCut + AI | Clipmint (Reelhouse taken) | done | `setups/dist/Clipmint-Setup.zip` (6.1 MB) |
| 04 | International | AI assistants pack for small businesses (Custom GPT / Claude Project configs, system prompts, knowledge files — AI-SaaS style) | Officemind (Agentdesk taken) | done | `setups/dist/Officemind-Setup.zip` (5.8 MB) |
| 05 | Local (PK) | E-commerce store launch course: Shopify + Daraz + Meta ads + COD ops | Storeline | done | `setups/dist/Storeline-Setup.zip` (6.6 MB) |
| 06 | International | Faceless YouTube with AI course kit (niche research, scripts, voice, editing, SEO, monetisation) | Channelstack (Tubeforge taken) | done | `setups/dist/Channelstack-Setup.zip` (6.5 MB) |
| 07 | Local (PK) | Meta Ads mastery course (Urdu) for freelancers & agency starters | Scalepoint (was Scalemint — avoid reusing "mint" after Clipmint) | done | `setups/dist/Scalepoint-Setup.zip` (6.5 MB) |
| 08 | International | AI automation agency starter kit (offers, proposals, pricing, client onboarding, demo workflows) | Flowsmith (Clientflow taken) | done | `setups/dist/Flowsmith-Setup.zip` (6.6 MB) |
| 09 | Local (PK) | AI WhatsApp chatbot & automation kit for Pakistani businesses (AI-SaaS style) | Replybase | done | `setups/dist/Replybase-Setup.zip` (6.3 MB) |
| 10 | International | AI marketing prompt system for marketers & creators (prompt OS + templates) | Promptdeck (Promptworks taken) | done | `setups/dist/Promptdeck-Setup.zip` (6.8 MB) |
| — | Buffer | Replace 01 with a stronger local niche + English name | Gigcraft | done | Rangkit zip/video removed from dist |

## Final delivery session — batch 1 (done early)
Owner asked on 3 Dec for one compressed zip of setups 01–10; sent in chat as `setups/All-10-Setups.zip` (38 MB, PNGs quantised, videos re-encoded). The old final-delivery prompt below is kept for reference only.

### (old) Final delivery session (4 Dec, 11:55 PKT)
Verify all 10 zips exist and open; build one summary PDF (`setups/ALL-SETUPS-SUMMARY.pdf`: niche, brand, products & prices, folder contents for each); then send in this chat: the summary PDF, the 10 zips, and the 10 website videos — all together in one message — with a short Roman Urdu summary of what was built and anything left open.


---
# BATCH 2 — setups 11–20 (owner request 3 Dec)
Owner feedback on batch 1: the creatives all use **the same concept** (fanned product cards, same cover layout, same post templates). **Every setup in batch 2 must have its own visual concept** — covers, banners, posts, ads and the website hero/cards must look clearly different from batch 1 and from each other. Same quality rules, checklist, naming rules and honesty rules as batch 1.

## How concepts work in the engine
- Set `BRAND["concept"] = "<name>"` and write `setups/_engine/concepts/<name>.py`. Any of these functions it defines replaces the default (E = engine module, use `E.hl`, `E.money`, `E.mark_svg`, `E.brand_html`, `escape`):
  - `cover(E, cfg, p) -> (html, bg)` — 1280×720 product cover
  - `banner(E, cfg, key, w, h, fan_src) -> (html, bg)` — banners
  - `creative(E, cfg, it, cov) -> (html, bg)` — 1080×1350 posts + ads (own `kind`s allowed — design the 9 posts/9 ads around the concept, not the batch-1 kinds)
  - `hero(E, cfg, img) -> html` (right side of the site hero), `card(E, cfg, p, img) -> html` (product card; keep `class="card reveal"`, `data-cat`, `data-slug`), `site_css(E, cfg) -> css` (appended)
  - `BRAND["extra_fonts"] = ["Caveat:wght@500;700", ...]` adds Google fonts.
- **Do not** reuse the fanned-cards look (3 rotated cover images) anywhere in batch 2. Real product visuals should be concept-native (UI screens, pages, charts, spreads, notes…).
- No fake reviews/testimonials/screenshots of results, no income claims, no real-brand impersonation (generic UIs only — no Amazon/Etsy/LinkedIn logos or exact UIs).

## Batch 2 status
| # | Market | Niche | Brand (web-check first) | Concept | Status | Zip |
|---|---|---|---|---|---|---|
| 11 | Local (PK) | Amazon virtual assistant (VA) course with AI, in Urdu — product research, listings, PPC basics, client hunting | Sellerpath | **ui-mockup** — creatives as clean generic app screens: dashboards, browser windows, chat panels, spreadsheet views; covers = device/window frames | done | `setups/dist/Sellerpath-Setup.zip` (6.1 MB) |
| 12 | International | AI voice agent agency kit — build & sell AI receptionists/phone agents to local businesses (Vapi/Retell-type tools) | Callhaven | **phone-call** — call screens, waveform, transcripts, iOS-style notifications, missed-call stats; covers = call-UI cards | done | `setups/dist/Callhaven-Setup.zip` (6.0 MB) |
| 13 | Local (PK) | AI graphic design course (Canva + AI image tools) for freelancers & small brands, Urdu | Designloop | **sketchbook** — paper texture, pencil sketches, handwriting font (Caveat), sticky notes, tape, highlighter; covers = sketchbook pages | done | `setups/dist/Designloop-Setup.zip` (7.9 MB) |
| 14 | International | AI search visibility (GEO/AEO) kit — get brands cited by ChatGPT/Perplexity/AI Overviews; audits, content templates, tracking | Answerprint | **infographic** — charts, flow diagrams, step arrows, data callouts, big stats (only sourced numbers); covers = mini-infographics | done | `setups/dist/Answerprint-Setup.zip` (6.2 MB) |
| 15 | Local (PK) | Print-on-demand with AI designs (Etsy/Redbubble/Amazon Merch-type) course, Urdu | Printloom | **retro-print** — risograph two-colour, halftone dots, grain, stamps, sticker shapes, merch mock-shapes (generic tee/mug outlines) | done | `setups/dist/Printloom-Setup.zip` (10.7 MB) |
| 16 | International | LinkedIn ghostwriting with AI — course + templates to write for founders/execs as a service | Bylineworks | **editorial** — magazine/newspaper: serif display, columns, rules, pull-quotes, issue numbers; covers = magazine covers | done | `dist/Bylineworks-Setup.zip` (6.3 MB) |
| 17 | Local (PK) | Vibe coding in Urdu — build websites/apps/SaaS with AI tools (Lovable/Bolt/Cursor-type) and sell to clients | Shipforge | **terminal** — dark code windows, prompts→output, file trees, mono font, syntax colours, deploy logs | done | `setups/dist/Shipforge-Setup.zip` (10.2 MB) |
| 18 | International | AI cold outreach system — lists, AI personalisation, cold email copy, deliverability, follow-ups (kit + course) | Replywright | **brutalist** — thick black borders, hard offset shadows, flat bright blocks, mono labels, oversized type | done | `setups/dist/Replywright-Setup.zip` (5.0 MB) |
| 19 | Local (PK) | Excel + AI for jobs — data analysis, dashboards, formulas with ChatGPT/Copilot; course for students & job seekers, Urdu | Pivotline | **swiss-poster** — strict grid, giant numbers, geometric blocks, one accent, cell/grid motifs | done | `setups/dist/Pivotline-Setup.zip` (5.2 MB) |
| 20 | International | AI product photography studio — product photos & lifestyle shots with AI for e-commerce brands (offer as a service or in-house) | Haloframe | **glass-gradient** — mesh gradients, frosted glass panels, soft glow, 3D-ish depth, studio-light feel | done | `setups/dist/Haloframe-Setup.zip` (6.9 MB) |

## Batch 2 schedule
- Build sessions: trigger `trig_01VATuU6hz5xSxNhqe1uGXr7` (hourly, see trigger). Each session: take the first batch-2 row `in-progress` or `todo`, build it fully (concept module first), QA (sites, sheets, **look at every image**), research.md, copy zip+video to `setups/dist/`, update this table, commit, push. Don't send files.
- Final delivery (trigger `trig_0197ftmWftpdNs9QzYKz6EVw`): build one compressed `setups/All-Batch2-Setups.zip` (quantise PNGs, re-encode videos, like batch 1), plus a short summary PDF, and send them together with a Roman Urdu summary.

## Final delivery — batch 2 (done 5 Dec)
All 10 batch-2 setups were done; all zips verified. Sent in chat: `setups/All-Batch2-Setups.zip` (43 MB — 356 PNGs quantised to 256 colours, videos re-encoded crf 30, zip -9) + `setups/BATCH2-SUMMARY.pdf` (niche, brand, concept, 12 products & prices per setup).

## Setup 26 — Automora (owner request, Dec 2026)
AI-workflows niche, owner-given name. 25 importable n8n workflows in 5 departments (Sales, Marketing, Support, Operations, Admin & Finance), Pakistan (PKR, WhatsApp) + US (USD, checkout) with a market switch. Concept `rack` (industrial hardware faceplates). Hand-built site (home + 25 product pages), 6 posts, 3 ads (PK + US), 4 banners, video. `setups/dist/Automora-Setup.zip`, `Automora-Website-Code.zip`, `Automora-Website-Preview.mp4`.

## Setup 27 — Autonoma (owner request, Dec 2026)
International (USD). 20 ready-to-deploy AI agents for n8n, presented as a roster of hireable team members in 5 teams (Growth, Customer, Marketing, Operations, Finance & People); every agent drafts or hands off and asks before it acts. Concept `roster` (agent ID cards, pastel team tiles, yellow highlighter). Hand-built site: home with live-run demo + 20 SEO-optimised product pages in `products/<slug>.html` with product images (fix: cards previously only filtered instead of opening pages; JSON-LD Product/Breadcrumb/FAQ, sitemap, robots, OG images). Full Team bundle $299 (single $39–$89). Checkout placeholders (mailto fallback). Name risk: an existing funded "Autonoma AI" (app-testing agents) — flagged to owner. `setups/dist/Autonoma-Setup.zip`, `Autonoma-Website-Code.zip`, `Autonoma-Website-Preview.mp4`.

## Flow Mart social kit (owner request, Dec 2026)
Owner's existing Flow Mart logo (black + purple bag with F) → vector logo pack, profile picture, 4 banners, 5 highlight covers, 30 days of posts (1080x1350), 6 ad concepts × 3 sizes (1x1, 4x5, 9x16 story-safe), playbook PDF (research, brand, calendar, ad copy, targeting) and calendar XLSX with captions. Generator: `setups/28-flowmart-social/` (`gen.py`, `extras.py`, copy in `content.py`). `setups/dist/Flow-Mart-Social-Kit.zip`.

## Setup 29 — Digi Vault (owner request, Dec 2026)
Exact duplicate of setup 27 (Autonoma) under the owner-given name Digi Vault: same 20 agents, site, visuals, posts, ads and video; codes DV-01…DV-20; domain placeholder digivault.io, hello@digivault.io, @digivault. Concept `vaultroster` (copy of `roster` with the new wordmark). Name check: a London crypto-custody firm trades as Digivault — flagged. `setups/dist/DigiVault-Setup.zip`, `DigiVault-Website-Code.zip`, `DigiVault-Video.mp4`.
