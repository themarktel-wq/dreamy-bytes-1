"""Text for the Flowcrate PDFs (Start here, Setup guide, Captions, Ad copy)."""
from catalog import PRODUCTS, BUNDLE, CATEGORIES, BRAND

_rows = "\n".join(f"| {p['id']:02d} | {p['name']} | {CATEGORIES[p['cat']]} | ${p['price']} | {p['tagline']} |" for p in PRODUCTS)

START = f"""# Flowcrate — Start here

**Flowcrate** · *{BRAND['tagline']}* · {BRAND['domain']}

A digital-products brand for the international market: **25 ready-to-run AI workflows** for n8n, a storefront, a brand kit, product covers, 9 launch posts and 9 ads.

## What's in this package
| Folder | What it is |
|---|---|
| `01-Products-AI-Workflows` | **The products.** 25 importable n8n workflow files (.json), a Google Sheets template with every tab, a website chat widget, a bonus PDF-invoice Apps Script and the customer setup guide |
| `02-Website` | The storefront: one-page site with all 25 products (with cover images), filters, search, product pop-ups, subtle text animations, bundle and FAQ. Open `index.html` to preview |
| `03-Logo-and-Banners` | Logo (SVG + PNG, dark & light), app icon, profile picture, X/Twitter header, LinkedIn banner, YouTube banner, website preview image, store cover |
| `04-Product-Covers` | 25 product covers (1280×720) for Gumroad / Lemon Squeezy / Payhip / Etsy listings |
| `05-Social-Posts` | 9 launch posts (1080×1350) + captions and a 30-day posting plan |
| `06-Ad-Creatives` | 9 ad creatives (1080×1350) + ad copy for each |
| `07-Website-Videos` | Website walkthrough videos (full preview, desktop, mobile) to share with clients and on socials |

## The brand
- **Name:** Flowcrate. A crate of ready workflows. Short, easy to say, and works in any language. Before launch, check the domain (`flowcrate.io` / `.com` / `.co`), social handles and a trademark search (e.g. USPTO / EUIPO).
- **Tagline:** Ready-to-run AI workflows. **Secondary line:** Import. Connect. Automate.
- **Colours:** Ink `#0B0C10`, Paper `#F5F4EF`, Volt `#D7FF3A` (highlights), Iris `#7B61FF` (brand), Coral `#FF6B4A` (accent).
- **Fonts:** Space Grotesk (headlines) + Inter (body). Both free on Google Fonts.
- **Logo:** a crate (cube) with a glowing node at the centre: a box of connected workflows.

## The 25 products
| # | Workflow | Category | Price | One-liner |
|---|---|---|---|---|
{_rows}

**Bundle:** {BUNDLE['name']} — **${BUNDLE['price']}** (total value ${BUNDLE['mrp']}).

## How each product was tested
- Every node and setting checked against n8n 2.47's own node definitions.
- All 25 workflows simulated end to end with sample data (AI and services mocked).
- All 25 imported into a real n8n instance (*"Successfully imported 25 workflows"*). Several were opened in the editor: no unknown nodes.
- Not tested: live runs with real OpenAI / Google / WhatsApp accounts (these need the buyer's own keys). Run one live test of each workflow yourself before selling.

## Launch in 5 steps
1. **Sell the files:** create a store on **Lemon Squeezy**, **Gumroad** or **Payhip** (they handle global card payments, VAT and file delivery).
   - Make 25 products plus the bundle.
   - For each product, upload the product's `.json` file, `Flowcrate-Sheets-Template.xlsx` and `00-SETUP-GUIDE.pdf`. Workflow 03 also gets the chat widget, and workflow 20 also gets the Apps Script.
   - Use the cover from `04-Product-Covers` as the product image.
   - For the bundle, upload the whole `01-Products-AI-Workflows` folder as a zip.
2. **Connect the website:** in `02-Website/index.html` every *Get the workflow* button links to `#buy-<slug>` (e.g. `#buy-ai-inbox-triage`) and the bundle to `#buy-all-access`. Replace these with your checkout links (search for `#buy-`). Then host the folder free on Netlify, Vercel, Cloudflare Pages or GitHub Pages.
3. **Set up profiles:** profile picture `logo/profile-picture.png`, X header, LinkedIn banner, YouTube banner.
4. **Post the 9 launch posts** (captions and order in `05-Social-Posts`).
5. **Run ads** with the 9 creatives (copy in `06-Ad-Creatives`). Start with ad 01 (bundle), 02 (inbox) and 03 (leads).

## Pricing logic
- **$19–49 per workflow:** priced by the time it saves and the services involved.
- **All-Access ${BUNDLE['price']}:** the main offer. Most buyers want several, and future workflows make it a long-term deal.
- **Upsell:** "Done-for-you setup" service at $99–299 per workflow (you or a freelancer imports and connects it for the buyer).

## Licence to give buyers
Personal and commercial use, including setting up for their own clients. No reselling or redistributing the workflow files. Free updates.

## Legal notes
n8n is a trademark of n8n GmbH; OpenAI, Google, WhatsApp, WordPress and ElevenLabs belong to their owners. The website footer already states Flowcrate is independent and not affiliated. Don't use their logos as if endorsed.
"""

SETUP = """# Flowcrate — Setup guide

Thank you for your purchase! Each workflow runs in **n8n** (n8n Cloud or self-hosted, version 2.x recommended).

## 1. Get n8n
- **Easiest:** create an account at n8n.io (n8n Cloud).
- **Free:** self-host the n8n community edition (Docker or npm). See docs.n8n.io.

## 2. Copy the Google Sheets template
Upload `Flowcrate-Sheets-Template.xlsx` to Google Drive → *Open with → Google Sheets* → *File → Save as Google Sheets*. Keep tab names and header rows exactly as they are.

## 3. Import the workflow
n8n → **Workflows** → **⋯ → Import from File** → choose the `.json` file. The whole workflow appears, with sticky notes explaining each step.

## 4. Fill in Settings
Open the **Settings** node (first Code node) and edit the values: business name, your email, AI model and any workflow-specific options (languages, feeds, job description, etc.).

## 5. Connect credentials
Click each node with a ⚠️ and create the credential:

| Service | How |
|---|---|
| **OpenAI** | platform.openai.com → API keys → create key → n8n *OpenAI* credential (used by the HTTP Request nodes) |
| **Google Sheets / Gmail / Drive / Tasks** | *Sign in with Google* (one click on n8n Cloud; self-hosted needs a Google Cloud OAuth client, see n8n docs) |
| **WhatsApp (02)** | Meta Business → WhatsApp → Cloud API: App ID + Secret for the trigger, access token for sending |
| **WordPress (10)** | WordPress → Users → Profile → *Application Passwords* → n8n WordPress credential |
| **ElevenLabs (12)** | n8n *Header Auth* credential: name `xi-api-key`, value = your API key |

## 6. Pick your sheet and folders
In every Google Sheets node choose your spreadsheet and the tab named on the node. In Drive nodes choose the folder (e.g. *Receipts*, *CVs*, *VoiceNotes*).

## 7. Test and activate
Click **Execute workflow** (form workflows open a form). Check the result in your sheet/inbox, then **Publish / Activate**.

## Workflow notes
- **01 Inbox Triage:** creates drafts only, so it never sends on its own.
- **02 WhatsApp:** run in *shadow mode* first (deactivate *Send WhatsApp reply* and read the `Chats` tab). Outside the 24-hour customer window, WhatsApp only allows approved template messages.
- **03 Chatbot:** activate the workflow, copy the **Production URL** of the webhook node into `03-chat-widget.html`, then paste the widget before `</body>` on your site.
- **06 Lead Gen:** review and send drafts yourself; send 10–20 a day; only use publicly listed business contacts and follow anti-spam laws (CAN-SPAM, GDPR).
- **10 Blog Writer:** posts are saved as WordPress *drafts*; always edit and fact-check before publishing.
- **13 RSS Newsletter:** edit the `feeds` list in Settings; swap the Gmail node for your newsletter platform to send to subscribers.
- **18 Translator:** the `languages` in Settings must match the column names in the `Translations` tab.
- **19 Receipts:** works with photos and screenshots (JPG/PNG).
- **20 Invoices:** set currency and payment details in Settings. `20-invoice-pdf-apps-script.gs` makes PDF invoices with Google Forms + Docs.
- **23 CV Screener:** decision support only. A human makes hiring decisions; check local employment and data-protection rules.

## Costs
n8n plan (or free self-hosting) + OpenAI API usage (pay-as-you-go; a single run usually costs cents) + any optional service you connect.

## Troubleshooting
| Problem | Fix |
|---|---|
| "Column not found" | Keep the sheet's header row identical to the template |
| Update node changes nothing | The row needs an `ID` (or `SKU`) value |
| OpenAI 401 / 429 | Wrong key, or no credit on your OpenAI account |
| "AI response was not valid JSON" | Set `model` in Settings to a current OpenAI chat model |
| Chat widget silent | Workflow not active, or you pasted the *test* URL instead of the production URL |

Need help? Email us with your order number.
"""

POSTS = """# Flowcrate — Captions & posting plan

Post in **reverse order** on Instagram (Post 9 first, Post 1 last) so the grid reads correctly. On LinkedIn and X post in normal order, one a day.

## Post 1 — Launch (post-01-launch.png)
25 AI workflows. Import in 60 seconds. ⚡
Flowcrate is a crate of ready-to-run n8n automations for your inbox, leads, content, support and finance. Each one is tested, with the prompts and setup notes included.
Link in bio → flowcrate.io
#n8n #aiautomation #nocode #automation #productivity

## Post 2 — Wired in (post-02-wired-in.png)
You don't need another AI tool.
You need AI plugged into the places your time actually goes: email, sheets, WhatsApp, your CRM.
That's what every Flowcrate workflow does. Which one would save you the most time? 👇
#ai #automation #smallbusiness

## Post 3 — Before / after (post-03-before-after.png)
Your inbox, before and after Workflow #01 📥
→ every email classified & summarised
→ reply drafts waiting in the right thread
→ urgent ones flagged first
→ nothing sent without you
Save this for your next inbox-zero attempt.

## Post 4 — Anatomy (post-04-anatomy.png)
Every good AI workflow has 5 parts:
1. Trigger: something happens
2. Context: your data, rules and FAQ
3. AI: classifies, writes, decides
4. Action: reply, draft, alert, update
5. Log: everything saved to a sheet
Skip step 2 and the AI makes things up. That's why every Flowcrate workflow feeds AI your own data.

## Post 5 — Start here (post-05-start-here.png)
Not sure where to start? Pick by business type:
🛍️ Online store → WhatsApp Assistant · Review Responder · Listing Generator
🤝 Agency / freelancer → Lead Qualifier · Call Prep · Proposal Writer
💻 SaaS / B2B → Ticket Classifier · Competitor Monitor · KPI Report
Comment your business type and we'll suggest your first workflow.

## Post 6 — Spotlight (post-06-spotlight-lead-qualifier.png)
Speed wins deals. Workflow #05 scores every inbound lead from 1 to 100, replies personally with your booking link, and pings you when a hot one lands, all within seconds of the form being submitted. 🔥

## Post 7 — Steal this prompt (post-07-steal-this-prompt.png)
Steal this prompt ✂️ (it's the brain of Workflow #11).
Paste any article and get a thread, a LinkedIn post, an Instagram caption, a newsletter blurb and a video script.
The workflow version also fetches the article and saves every post for you.
#chatgpt #prompts #contentmarketing

## Post 8 — Myth vs fact (post-08-myth.png)
Myth: AI automation needs a developer.
Fact: if you can fill a Google Sheet, you can run these workflows. Import → connect → fill one Settings box → go.

## Post 9 — Offer (post-09-all-access.png)
🚀 Launch offer: all 25 workflows + every future workflow for $149 (total value $1,615). One payment, free updates, commercial use for your clients.
Link in bio.

## 30-day plan after launch
| Week | Mon | Wed | Fri |
|---|---|---|---|
| 1 | Screen-record: importing a workflow in 60s | Carousel: 5 workflows for e-commerce | Spotlight: Inbox Triage |
| 2 | Tutorial: connect OpenAI to n8n | Prompt breakdown: Lead Qualifier | Customer use-case (real, with permission) |
| 3 | Spotlight: Receipt Extractor | "Build vs import" carousel | Live Q&A / short video |
| 4 | Spotlight: Competitor Monitor | Roundup: top 3 workflows of the month | Bundle reminder + new workflow teaser |

**Best channels:** LinkedIn and X (founders, agencies, ops people), YouTube (n8n tutorials get steady search traffic), Reddit communities about n8n and automation (follow their self-promotion rules), and the n8n community forum.
"""

ADS = """# Flowcrate — Ad copy (Meta / LinkedIn / X)

Rules: no income or productivity guarantees, no fake reviews, and don't use n8n/OpenAI/Google logos in a way that implies endorsement.

| Ad | Image | Primary text | Headline | CTA |
|---|---|---|---|---|
| 01 | ad-01-all-access.png | 25 ready-to-run AI workflows for n8n (inbox, leads, content, support, finance), plus every future workflow. One payment. | All 25 AI workflows — $149 | Shop now |
| 02 | ad-02-inbox-triage.png | Wake up to an inbox that's already sorted: every email classified and summarised, with reply drafts waiting in the right thread. Nothing is sent without you. | AI Inbox Triage for Gmail | Learn more |
| 03 | ad-03-lead-qualifier.png | Every inbound lead scored 1–100, answered personally with your booking link, and hot ones flagged to you within seconds. | Reply to leads before competitors | Shop now |
| 04 | ad-04-content-calendar.png | Fill one form and get 30 days of posts: hooks, captions, hashtags and Reel ideas, ready for Canva Bulk Create. | 30 days of content in one go | Shop now |
| 05 | ad-05-receipts.png | Snap a receipt. AI reads vendor, date, tax and total and adds a categorised row to your expenses sheet. | Bookkeeping without typing | Learn more |
| 06 | ad-06-whatsapp.png | Answer WhatsApp leads in seconds, using only your product sheet. It takes orders, logs every chat and hands tricky ones to you. | AI WhatsApp Sales Assistant | Shop now |
| 07 | ad-07-competitors.png | Know the day a competitor changes pricing, features or messaging. AI explains what changed and why it matters. | Competitor monitoring on autopilot | Learn more |
| 08 | ad-08-build-vs-import.png | Skip the blank n8n canvas. Every Flowcrate workflow comes tested, with prompts and setup notes inside, ready to run today. | 25 workflows from $19 | Shop now |
| 09 | ad-09-chatbot.png | A support agent that never sleeps: a chat widget that answers from your FAQ and saves every lead to a sheet. | AI support chatbot for your site | Shop now |

## Targeting ideas
- **Meta:** broad audiences with interest seeds such as small-business owners, e-commerce, marketing agencies and automation. Let the creatives do the targeting.
- **LinkedIn:** job titles like Founder, Operations Manager, Marketing Manager, Agency Owner. Company size 1–200.
- **X:** follower look-alikes of automation and no-code creators; keywords n8n, Zapier, Make, AI agents.

## Test plan
Week 1: ads 01, 02, 03, 08 at a small daily budget each. Keep the 2 with the lowest cost per purchase, then test 04–07 and 09 against them. Retarget site visitors with ad 01 (bundle).
"""
