"""Setup 10 — Promptdeck (International): AI marketing prompt system — guide, brand context kit, 290+ prompts, calendar and library."""
import filegen

BRAND = dict(
    name="Promptdeck", wordmark="promptdeck", domain="promptdeck.co", market="intl",
    tagline="The AI marketing prompt system — on-brand content in minutes",
    promise="A complete AI marketing prompt system for small businesses, marketers and freelancers: a prompting guide, brand context kit, prompt packs for social, ads, email, SEO, images, research and launches, plus a content calendar, prompt library and QA checklist.",
    name_story="'Prompt' + 'deck' — a deck of ready prompts you deal from for every marketing job. Short, memorable, works as a .co brand.",
    primary="#C026D3", accent="#F59E0B", highlight="#67E8F9", ink="#1A1033", paper="#FBF8FF", soft="#F5D0FE",
    display_font="Schibsted Grotesk", whatsapp="", handle="@promptdeck.co",
    support="Questions? Email hello@promptdeck.co — replies within one business day.",
    license_note="Single-user licence. Use the prompts for your own and client work; do not resell or share the files.",
    contact_line="hello@promptdeck.co",
    banner_line="AI marketing prompts that sound like [[you]]",
    banner_sub="Guide + 11 packs & tools · social · ads · email · SEO · images",
    banners={"x-linkedin-header": (1500, 500), "facebook-cover": (1640, 624), "youtube-banner": (2560, 1440), "og-image": (1200, 630), "instagram-square": (1080, 1080)},
)

CATEGORIES = {"start": "Start Here", "copy": "Copy Prompts", "growth": "Strategy & Visuals", "system": "Systems"}
CAT_STYLE = {"start": ("#1A1033", "#FFFFFF", "#67E8F9"), "copy": ("#C026D3", "#FFFFFF", "#67E8F9"),
             "growth": ("#F59E0B", "#1A1033", "#FFFFFF"), "system": ("#F5D0FE", "#1A1033", "#C026D3")}

GUIDE = """
# How to use Promptdeck
Generic prompts give generic content. Promptdeck works in three layers:
1. **Context** — your brand, buyer and offer, written once in the **Brand Voice & Context Kit** and pasted (or saved as custom instructions/project knowledge) before any prompt.
2. **Prompt** — a specific job from one of the packs.
3. **Edit & QA** — you make it true, specific and yours, using the **AI Content QA Checklist**.

Works with ChatGPT, Claude, Gemini, Copilot and similar tools.

## The prompt formula: R-C-T-F-E
| Part | What it is | Example |
|---|---|---|
| **R**ole | Who the AI should act as | "You are a direct-response copywriter for small e-commerce brands." |
| **C**ontext | Brand, buyer, offer, constraints | Paste your Context Kit |
| **T**ask | One clear job | "Write 5 Instagram captions announcing our winter sale." |
| **F**ormat | Length, structure, tone | "Each under 80 words, 1 emoji max, end with a question." |
| **E**xamples | What good looks like | "Here are 2 captions that performed well: ..." |

## 8 rules for better outputs
1. **One job per prompt.** Chain prompts instead of one giant request.
2. **Give real material.** Reviews, FAQs, product specs and past winners beat adjectives.
3. **Ask for options.** "Give 10, then pick the best 3 and explain why."
4. **Iterate, don't restart.** "Make #2 shorter and more specific to busy parents."
5. **Set constraints.** Word counts, banned words, reading level.
6. **Ask it to ask you.** "Before writing, ask me up to 5 questions you need answered."
7. **Never trust facts blindly.** AI can invent statistics, quotes and features — check everything.
8. **Save winners.** Log prompts that work in the **Prompt Library Tracker**.

## Chaining: from idea to campaign
1. Research prompt (Customer Research pack) → buyer language
2. Strategy prompt → angles and offer
3. Copy prompts (social / ads / email) → drafts
4. Image prompts → visuals
5. QA checklist → publish

## Set up your AI tool once
- **ChatGPT:** Custom instructions or a Project with your Context Kit as a file.
- **Claude:** a Project with your Context Kit in project knowledge.
- **Gemini:** a Gem with your Context Kit in the instructions.

## Your first hour
| Minutes | Do |
|---|---|
| 0–20 | Fill the Brand Voice & Context Kit |
| 20–30 | Save it in your AI tool |
| 30–45 | Run 3 social prompts and 1 email prompt |
| 45–60 | Edit with the QA checklist; log the best prompts |

---
# Honest note
Prompts speed up drafting; they don't replace knowing your customer. Results depend on your offer, product and distribution. We make **no income claims**.
"""

CONTEXT_KIT = """
# Brand Voice & Context Kit
Fill this once. Paste it before any prompt, or save it in your AI tool's custom instructions/project knowledge.

## 1. Business
| Field | Your answer |
|---|---|
| Business name | |
| What we sell (one sentence) | |
| Price range | |
| Where we sell (site, marketplaces, local) | |
| What makes us different (3 points, provable) | |

## 2. Ideal customer
| Field | Your answer |
|---|---|
| Who they are (role/life stage) | |
| Main problem we solve | |
| What they've tried before | |
| Top 3 objections | |
| Words they use (from reviews/DMs) | |

## 3. Offer
| Field | Your answer |
|---|---|
| Main product/offer | |
| Key benefit → proof | |
| Guarantee / returns (exact policy) | |
| Current promotion (if any) | |

## 4. Voice
| Field | Your answer |
|---|---|
| 3 words that describe our voice | e.g. warm, expert, plain-spoken |
| We sound like… | e.g. a helpful friend who knows the topic |
| We never sound like… | e.g. hype, corporate, pushy |
| Words we use | |
| Words we never use | e.g. "revolutionary", "game-changer" |
| Emojis? | none / some / lots |
| Reading level | e.g. simple, 8th grade |

## 5. Rules
- Never invent statistics, testimonials, awards or features.
- No guarantees of results; follow advertising rules for our category.
- Spell [brand] as [exact spelling].

---
# Context prompt (paste before tasks)
"You are the marketing assistant for [Business]. Use this context for every task:
[paste sections 1–5]
Before writing, check: Is it specific to our customer? Does it sound like our voice? Is every claim true per the context? If information is missing, ask me instead of guessing."
"""

SOCIAL = """
# Social Media Prompt Pack — 60 prompts
Paste your Context Kit first. [Brackets] are yours to fill.

## Ideas & planning (10)
1. "Give me 30 post ideas for [platform] for [month], split across these pillars: [education, behind the scenes, social proof, offer, community]. One line each."
2. "List 20 questions our customers ask before buying. Turn each into a post idea."
3. "What are 10 myths in [industry]? For each, a post idea that corrects it with our perspective."
4. "Suggest 10 'this or that' posts for our audience."
5. "Turn this blog/video into 8 social posts for different platforms: [paste]."
6. "Give me 12 seasonal hooks for [season/holiday] relevant to [product]."
7. "Suggest 10 behind-the-scenes post ideas for a [business type]."
8. "Create a 4-week content series called [name] that teaches [topic] in 8 posts."
9. "List 15 user-generated content prompts we could ask customers to post."
10. "Based on these top-performing posts [paste], suggest 10 similar ideas — different angles, same appeal."

## Captions (15)
11. "Write 5 Instagram captions for [post idea]. Hook in the first line, under 100 words, end with a question."
12. "Rewrite this caption 3 ways: shorter, funnier, more expert: [paste]."
13. "Write a LinkedIn post (150–200 words) sharing a lesson about [topic], first-person founder voice, no hashtags in the body."
14. "Write an X/Threads thread (6 posts) explaining [topic] simply."
15. "Write a carousel: 8 slides, slide 1 a strong hook, 1 idea per slide, last slide CTA to [action]."
16. "Write a product spotlight caption for [product] using the problem → feature → feeling structure."
17. "Write a customer story post from this real review: [paste]. Keep their words, add context."
18. "Write a caption for a before/after style post about [process] — no exaggerated claims."
19. "Write 5 caption openers that create curiosity without clickbait for [topic]."
20. "Write a 'we made a mistake' / transparency post about [situation]."
21. "Write a launch-day caption for [product] with 3 key benefits and the offer [offer]."
22. "Write a caption inviting people to [event/live], with date, time and what they'll learn."
23. "Write a community question post that gets comments from [audience]."
24. "Write 5 short captions (under 20 words) for Reels about [topic]."
25. "Turn these bullet points into a story-style caption: [paste]."

## Short video scripts (15)
26. "Write a 30-second Reel/TikTok script: hook (0–2s), problem, 3 quick tips, CTA. Include on-screen text."
27. "Write 10 hooks for a short video about [topic]. Mix question, bold statement, and 'POV'."
28. "Write a 'day in the life' video script for [business], 45 seconds."
29. "Write a product demo script showing [product] solving [problem] in 20 seconds."
30. "Write a '3 mistakes' video script for [audience] about [topic]."
31. "Write a duet/stitch reply script responding to the common belief that [belief]."
32. "Write a talking-head script answering the FAQ: [question], 40 seconds, conversational."
33. "Write a 'how we make it' process video script with 6 shots."
34. "Write a trend adaptation: take the format [describe trend] and apply it to [product] tastefully."
35. "Write a customer FAQ series: 5 scripts of 20 seconds each."
36. "Write a founder story video script, 60 seconds, honest and specific."
37. "Write on-screen text overlays (max 6 words each) for this script: [paste]."
38. "Write 3 endings for this video that loop back to the start: [paste]."
39. "Suggest B-roll shots for this script: [paste]."
40. "Turn this long video transcript into 5 short clip scripts with timestamps: [paste]."

## Engagement & community (10)
41. "Write 10 friendly replies to common comments: [paste comments]."
42. "Write a polite reply to this negative comment that addresses the concern and moves to DMs: [paste]."
43. "Write 5 poll questions for Stories about [topic]."
44. "Write a giveaway post with clear rules (follow platform rules, no 'tag 10 friends')."
45. "Write a DM reply template for people asking '[question]'."
46. "Write a welcome message for new followers who DM us."
47. "Write 5 'reply to comment with video' ideas from these comments: [paste]."
48. "Write a pinned post introducing who we are and what we post."
49. "Write a collaboration pitch DM to [creator type] — short, specific, respectful."
50. "Write 10 Story frames for a Q&A day about [topic]."

## Optimisation (10)
51. "Here are my last 10 posts with reach and saves: [paste]. What patterns do you see? Suggest 3 experiments."
52. "Rewrite this caption to improve the first line's scroll-stopping power: [paste]."
53. "Suggest 15 relevant hashtags for [post], mix of broad and niche, no banned or spammy tags."
54. "Write alt text for this image description: [describe]."
55. "Turn this caption into a version for LinkedIn, one for Instagram and one for Facebook: [paste]."
56. "Make this post more specific: replace vague words with concrete details: [paste]."
57. "Check this caption for claims that might need proof or could break ad/platform rules: [paste]."
58. "Suggest 5 CTAs that fit this post better than 'link in bio': [paste]."
59. "Create a posting schedule for 3 posts/week across [platforms] with the content mix."
60. "Write a monthly content review template: what to measure, questions to ask."
"""

ADS = """
# Ad Copy Prompt Pack — 50 prompts (Meta, Google, TikTok)
Paste your Context Kit first. Follow each platform's advertising policies; never invent claims, reviews or scarcity.

## Research & angles (8)
1. "List 10 ad angles for [product]: pain, desire, objection, comparison, social proof, founder, offer, curiosity. One-line message each."
2. "Analyse these competitor ads [paste]. What angles and hooks are they using? What's missing that we could own?"
3. "From these reviews [paste], extract the exact phrases customers use about problems, results and objections."
4. "Write 5 unique selling propositions for [product], each provable from this context."
5. "Map our buyer's awareness level and suggest the right message for unaware, problem-aware and solution-aware audiences."
6. "Suggest 5 offers that increase perceived value without deep discounts."
7. "What objections would stop someone buying [product]? Write an ad angle to address each."
8. "Turn our best organic post [paste] into 3 ad angles."

## Meta ads (16)
9. "Write 3 primary texts (short, medium, long) for [angle]. Hook in the first line."
10. "Write 10 headlines under 40 characters for [product]."
11. "Write 5 descriptions under 30 characters."
12. "Write primary text using Problem–Agitate–Solve, under 90 words."
13. "Write a testimonial-led ad from this real review: [paste] (keep wording, get permission)."
14. "Write a carousel ad: 5 cards, headline + one line each."
15. "Write a 20-second UGC-style script with hook, problem, product moment, proof, CTA."
16. "Write 10 first-2-second hooks for a video ad about [product]."
17. "Write a retargeting ad for people who viewed [product] but didn't buy — address the top objection."
18. "Write an ad for a limited-time offer [offer, end date] without false urgency."
19. "Write 3 versions of this ad for different audiences: [audience A, B, C]: [paste]."
20. "Write a lead ad intro and 3 qualifying form questions for [service]."
21. "Write a 'Send message' ad that invites people to chat about [topic]."
22. "Write an ad that compares us honestly with [alternative] on 3 criteria."
23. "Rewrite this ad so it doesn't call out personal attributes (Meta policy): [paste]."
24. "Write image ad text overlays (max 7 words) for 5 concepts."

## Google Search ads (10)
25. "Write 15 responsive search ad headlines (max 30 characters) for [keyword theme]."
26. "Write 4 descriptions (max 90 characters)."
27. "Suggest 20 keywords (exact/phrase) and 15 negative keywords for [product]."
28. "Write sitelink titles and descriptions for 4 pages: [pages]."
29. "Write callout extensions (max 25 characters) — 8 options."
30. "Group these keywords into ad groups with a theme each: [paste]."
31. "Write ad copy for a competitor-alternative campaign without using their trademark in the ad text."
32. "Write a landing page headline and subheadline that match this ad: [paste]."
33. "Write Performance Max asset text: 5 headlines, 5 long headlines, 5 descriptions."
34. "Review this search ad for relevance to the keyword [keyword] and improve it: [paste]."

## TikTok & YouTube (8)
35. "Write a TikTok ad script that feels native: casual, fast, on-screen text, 15 seconds."
36. "Write 5 Spark Ad caption options for this organic video: [describe]."
37. "Write a YouTube pre-roll script with the brand and benefit in the first 5 seconds."
38. "Write 3 bumper ad (6-second) concepts."
39. "Write a creator brief for a paid partnership: deliverables, key messages, do's and don'ts, disclosure."
40. "Write 10 TikTok hooks using 'POV', 'Things I wish I knew', and 'Stop scrolling if'."
41. "Write a YouTube video ad for [product] using the tutorial format."
42. "Adapt this Meta ad for TikTok's tone: [paste]."

## Testing & optimisation (8)
43. "Here are my ad results [paste]. Which ads should I pause, iterate or scale, and why?"
44. "This ad has a good CTR but low conversion: [paste]. List 6 likely reasons and fixes."
45. "Generate 5 new hooks for my winning ad body: [paste]."
46. "Create a 2-week creative testing plan for 3 angles × 3 hooks."
47. "Write a hypothesis for each of these tests: [list]."
48. "Suggest naming conventions for campaigns, ad sets and ads."
49. "Summarise this week's ad performance for a client in 5 plain sentences: [paste numbers]."
50. "Check this ad for policy risks: health claims, financial claims, before/after, personal attributes: [paste]."
"""

EMAIL = """
# Email Marketing Prompt Pack — 45 prompts
Paste your Context Kit first. Email only people who opted in; include an unsubscribe link and your business address.

## Sequences (12)
1. "Write a 5-email welcome sequence for new subscribers to [brand]: story, best content, social proof, objection, offer. Subject + preview + body for each."
2. "Write a 3-email abandoned cart sequence for [product] — helpful, not pushy."
3. "Write a 3-email browse abandonment sequence."
4. "Write a 4-email post-purchase sequence: thank you, how to use, check-in, review request."
5. "Write a 3-email win-back sequence for customers inactive 90 days."
6. "Write a 5-email product launch sequence: tease, open, benefit deep-dive, FAQ, last call."
7. "Write a 3-email webinar sequence: invite, reminder, replay."
8. "Write a 7-email nurture sequence for [service] leads, one useful lesson each."
9. "Write a 3-email referral programme sequence."
10. "Write a birthday/anniversary email with a small gift."
11. "Write a 2-email back-in-stock sequence."
12. "Write a 3-email onboarding sequence for a [software/course] buyer."

## Newsletters (10)
13. "Write a weekly newsletter: 1 main story, 3 quick tips, 1 product mention, 1 question for readers."
14. "Turn this blog post into a newsletter (300 words) with a strong subject line: [paste]."
15. "Write a 'founder's note' newsletter about [lesson]."
16. "Write a curated newsletter: 5 links on [topic] with a one-line take each: [paste links]."
17. "Write a 'behind the scenes' newsletter about how we [process]."
18. "Write a customer-spotlight newsletter from this real story: [paste]."
19. "Write a seasonal newsletter for [season] tying in [product]."
20. "Write a 'myth vs fact' newsletter about [topic]."
21. "Write a short plain-text email that sounds personal, asking subscribers one question."
22. "Write a monthly roundup: best posts, new products, what's coming."

## Subject lines & previews (8)
23. "Write 20 subject lines for this email: [paste]. Mix curiosity, benefit, personal and urgency (true urgency only)."
24. "Write preview text that complements (not repeats) each subject line."
25. "Write 10 subject lines under 40 characters."
26. "Write 5 subject lines without words likely to trigger spam filters."
27. "A/B test idea: write 2 subject lines testing curiosity vs benefit."
28. "Personalise these subject lines with merge tags: [paste]."
29. "Write emoji and no-emoji versions of 5 subject lines."
30. "Rank these subject lines by likely open rate and explain: [paste]."

## Promotions (8)
31. "Write a sale announcement email for [offer] ending [date]."
32. "Write a 'last chance' email that's honest about the deadline."
33. "Write a bundle offer email explaining the value of [bundle]."
34. "Write a free-shipping weekend email."
35. "Write a VIP early-access email."
36. "Write a gift guide email with 5 products for different recipients."
37. "Write a pre-order email for [product]."
38. "Write a price-increase notice email that's respectful and clear."

## Optimisation (7)
39. "Here are my email stats [paste]. What should I test next?"
40. "Rewrite this email for skimmers: short paragraphs, bold key lines, one CTA: [paste]."
41. "Cut this email by 40% without losing the main point: [paste]."
42. "Make this CTA button text more specific: [paste]."
43. "Suggest 5 segments for our list and one email idea per segment."
44. "Write a re-permission email asking inactive subscribers if they still want to hear from us."
45. "Check this email for compliance: unsubscribe, address, honest subject, claims: [paste]."
"""

SEO = """
# SEO & Blog Prompt Pack — 40 prompts
Paste your Context Kit first. Use AI to research and draft — add your own expertise, examples and checks so content is genuinely helpful.

## Keyword & topic research (8)
1. "List 40 questions [audience] search for about [topic]. Group by intent: learn, compare, buy."
2. "Create a topic cluster: 1 pillar page and 12 supporting articles for [topic]."
3. "Suggest long-tail keywords for [product] that a small site could rank for."
4. "For the keyword [keyword], what is the searcher's intent and what must the page include to satisfy it?"
5. "Compare the top-ranking pages' structure from these headings [paste]. What's missing?"
6. "Suggest 10 'X vs Y' and 'best X for Y' articles for our niche."
7. "Map these keywords to existing pages or new pages: [paste]."
8. "Suggest 10 local SEO content ideas for a [business] in [city]."

## Outlines & drafts (12)
9. "Create a detailed outline for '[title]': H2s, H3s, key points, examples to include, FAQs."
10. "Write the introduction (under 120 words) that states the answer early."
11. "Draft section [H2] using these notes and my experience: [paste]. Mark places needing a source with [SOURCE]."
12. "Write a comparison table for [A] vs [B] on 6 criteria."
13. "Write a step-by-step how-to section for [task]."
14. "Write 6 FAQs with concise answers for [topic]."
15. "Add 3 original examples or mini case studies to this draft based on [our experience]: [paste]."
16. "Write a conclusion with a clear next step."
17. "Rewrite this section to be simpler and more specific: [paste]."
18. "Write a product-led paragraph that naturally mentions [product] where it truly helps."
19. "Turn this podcast/video transcript into a blog post outline: [paste]."
20. "Write a glossary of 15 terms for [topic]."

## On-page SEO (10)
21. "Write 5 title tags (under 60 characters) for [page]."
22. "Write 3 meta descriptions (under 155 characters)."
23. "Suggest a URL slug."
24. "Suggest 5 internal links from this article to our other pages: [list pages]."
25. "Write image alt text for these images: [describe]."
26. "Suggest schema markup types for this page and why."
27. "Write a product page description (150 words) with benefits, specs and FAQs."
28. "Write a category page intro (100 words) for [category]."
29. "Check this draft for keyword stuffing and unnatural phrasing: [paste]."
30. "Write an 'About' page that builds trust: who we are, why, proof."

## Refresh & repurpose (10)
31. "This article dropped in traffic: [paste]. Suggest updates to make it more current and complete."
32. "Turn this article into a newsletter, a LinkedIn post and 3 tweets."
33. "Create a downloadable checklist from this article."
34. "Write a YouTube script from this blog post."
35. "Find outdated statements in this article that I should verify: [paste]."
36. "Suggest a better H1 and intro for this underperforming post: [paste]."
37. "Combine these two overlapping articles into one outline: [paste]."
38. "Write a press-friendly summary of our original data: [paste]."
39. "Suggest 5 link-worthy content ideas (tools, data, guides) for our niche."
40. "Write outreach emails offering this resource to relevant sites — personal and brief."
"""

IMAGES = """
# AI Image Prompt Pack — 40 prompts for marketing visuals
For Midjourney, DALL·E/ChatGPT images, Gemini/Imagen, Ideogram, Firefly and similar. Check each tool's commercial-use terms. Product images must look like the real product — never misrepresent what customers receive.

## Prompt formula
**[Subject] + [setting] + [lighting] + [style/medium] + [composition] + [colour palette] + [aspect ratio] + [what to avoid]**

## Product shots (10)
1. "[Product] on a clean [colour] seamless background, soft studio lighting, subtle shadow, centred, e-commerce style, 1:1."
2. "[Product] on a natural wood surface with morning window light, minimal props, shallow depth of field, 4:5."
3. "Flat lay of [product] with [3 related props], top-down, pastel palette, lots of negative space for text, 4:5."
4. "[Product] floating with splash of [ingredient/water], high-speed photography style, dark background, 1:1."
5. "Close-up macro detail of [product texture/material], soft light, premium feel."
6. "[Product] in hand, natural skin tones, outdoor daylight, candid feel, 9:16."
7. "Lineup of [3 product variants] in a row, studio lighting, consistent shadows, 16:9."
8. "[Product] packaging unboxing moment, tissue paper, warm light, top-down."
9. "[Product] on a bathroom/kitchen/desk shelf in a modern home, styled, 4:5."
10. "Seasonal: [product] with [holiday] decor, cosy lighting, 4:5."

## Lifestyle & people (8)
11. "[Persona] using [product] at [place], candid, natural light, documentary style, diverse and realistic."
12. "Small team working in a bright modern office, laptops, plants, authentic, no logos, 16:9."
13. "Customer enjoying [result/feeling] at home, warm tones, unposed."
14. "Hands typing on a laptop next to coffee and a notebook, overhead, minimal."
15. "Fitness/wellness scene with [product], morning light, motivating but realistic."
16. "Parent and child [activity] with [product], soft colours, genuine moment."
17. "Founder portrait style illustration (not a real person), confident, friendly, studio backdrop."
18. "Remote worker in a café using [product], shallow depth of field."

## Social & ad creatives (12)
19. "Bold flat-colour background in [brand colours] with abstract shapes, empty centre for product, 1:1."
20. "Minimal gradient background [colour→colour] with grain, space for headline at top, 4:5."
21. "Split-screen concept: left messy [problem], right clean [solution], same angle, 4:5."
22. "3D clay-style icon set representing [5 concepts], consistent style, pastel."
23. "Isometric illustration of [process/workflow], clean lines, brand colours."
24. "Quote card background: soft paper texture, subtle botanical corner, lots of space."
25. "Carousel cover background: bold [colour] with large abstract arrow, 4:5."
26. "Event announcement background: confetti, [brand colour], space for date and title."
27. "Infographic-style illustration of [concept] with 3 icons, flat vector."
28. "Seasonal sale background: [season] elements, festive but clean, space for '% off' text."
29. "Behind-the-scenes illustration of [workspace], cosy, hand-drawn style."
30. "Thumbnail background: high contrast, dramatic lighting on [object], space on the left for text, 16:9."

## Brand & web (5)
31. "Hero image for a [business] website: [scene], wide, calm, space on the left for headline, 16:9."
32. "Abstract brand pattern using [shapes] in [colours], seamless tile."
33. "Blog header illustration for an article about [topic], flat vector, brand colours."
34. "Team/culture illustration (no real faces), friendly, inclusive."
35. "Mockup of [product] on a laptop/phone screen, clean desk, 16:9."

## Fixes & negative prompts (5)
36. "Remove text, watermarks, extra fingers, distorted logos, blurry details."
37. "Make the lighting softer and more natural; reduce saturation 20%."
38. "Keep the same composition but change the background to [colour/scene]."
39. "Generate 4 variations with different camera angles: eye level, top-down, 45°, close-up."
40. "Create a consistent style guide prompt so all future images match: [describe style]."

---
# Rules
- Don't generate realistic images of real people without consent, or imply endorsements.
- Label AI-generated imagery where platforms or laws require it.
- Add text in a design tool (Canva, Figma) — AI text in images is often wrong.
"""

RESEARCH = """
# Customer Research & Strategy Prompts — 40 prompts
Use real data wherever possible: reviews, survey answers, sales calls, DMs, support tickets. AI organises and spots patterns — you verify.

## Customer understanding (10)
1. "From these reviews [paste], list pains, desired outcomes, objections and exact phrases. Group by theme with counts."
2. "Create an ideal customer profile for [product] using this data: [paste]. Mark assumptions clearly."
3. "Write 3 buyer personas with goals, frustrations, buying triggers and where they hang out — based only on this data: [paste]."
4. "Write a jobs-to-be-done statement for each main reason people buy [product]."
5. "Draft a 10-question customer survey to learn why people bought and what almost stopped them."
6. "Write 12 interview questions for a 20-minute customer call."
7. "Summarise these interview transcripts into insights and quotes: [paste]."
8. "Map the customer journey from first awareness to repeat purchase. Where might we lose people?"
9. "List the alternatives our customers consider (including doing nothing) and why they'd choose each."
10. "Translate our features into customer outcomes: [list features]."

## Competitor & market (8)
11. "Compare these 3 competitors' websites [paste text] on offer, price, promise, proof and tone. Where's our gap?"
12. "Analyse these competitor reviews [paste]. What do customers wish they did better?"
13. "Create a positioning map with 2 axes that matter to our buyers; place us and 4 competitors."
14. "Write a SWOT for [business] based on this context."
15. "List trends in [industry] that could affect our customers this year — mark which need verification."
16. "Suggest 5 underserved customer segments in [market]."
17. "What questions would a sceptical buyer ask before choosing us over [competitor]?"
18. "Summarise this market report [paste] into 5 implications for our marketing."

## Positioning & messaging (10)
19. "Write 5 positioning statements: For [who], who [need], [brand] is the [category] that [benefit], unlike [alternative]."
20. "Create a messaging hierarchy: one-line promise, 3 pillars, proof points for each."
21. "Write 10 taglines (under 7 words) and explain the idea behind each."
22. "Write our brand story in 150 words: origin, belief, what we do, who for."
23. "Write an elevator pitch (30 seconds) for [audience]."
24. "Turn our value proposition into a homepage hero: headline, subheadline, 3 bullets, CTA."
25. "Find the 'enemy' (the old way, the frustration) our brand stands against."
26. "Write objection-handling copy for the 5 main objections."
27. "Create a 'why us' section with 4 provable reasons."
28. "Check this messaging for jargon and vague claims; make it concrete: [paste]."

## Offers & pricing (6)
29. "Suggest 5 offer structures (bundle, tier, trial, guarantee, bonus) for [product] and the risk of each."
30. "Design good/better/best tiers for [product] with what's in each."
31. "Write a guarantee that's fair to customers and sustainable for us."
32. "Suggest lead magnets that attract buyers (not freebie seekers) for [product]."
33. "Calculate the break-even customer acquisition cost from: price [x], margin [y]%, repeat rate [z]."
34. "Suggest 5 ways to increase average order value without discounting."

## Planning (6)
35. "Create a 90-day marketing plan with 3 goals, channels, weekly actions and metrics."
36. "Prioritise these marketing ideas with ICE scoring (impact, confidence, ease): [paste]."
37. "Write OKRs for our marketing this quarter."
38. "Create a monthly marketing report template."
39. "Suggest 5 experiments to find our best acquisition channel on a small budget."
40. "Write a one-page marketing brief for [campaign]."
"""

LAUNCH = """
# Launch Campaign Prompt Workflow — 14 days
A chained sequence of prompts that takes a product, offer or event from idea to launch. Paste your Context Kit first, then run the prompts in order, feeding each output into the next.

## Day 1–2: Foundation
**Prompt 1 — Launch brief:** "Help me write a launch brief for [product/offer]: goal, audience, key message, offer, deadline, channels, success metric. Ask me questions first."
**Prompt 2 — Angles:** "From this brief [paste], give 6 launch angles and pick the 3 strongest with reasons."
**Prompt 3 — Messaging:** "Write the core launch message: headline, subheadline, 5 benefits with proof, 5 FAQs."

## Day 3–4: Assets
**Prompt 4 — Landing page:** "Write a landing page: hero, problem, solution, how it works, benefits, proof, offer, FAQ, final CTA."
**Prompt 5 — Visual plan:** "List 10 visuals we need (social, ads, email headers) with an image prompt for each."
**Prompt 6 — Video:** "Write 3 short video scripts: teaser, demo, launch-day."

## Day 5–9: Warm-up (pre-launch)
**Prompt 7 — Teaser content:** "Write 5 teaser posts that build curiosity without revealing everything."
**Prompt 8 — Waitlist:** "Write a waitlist sign-up page and a 2-email waitlist sequence."
**Prompt 9 — Behind the scenes:** "Write 3 behind-the-scenes posts about creating [product]."

## Day 10: Launch day
**Prompt 10 — Launch email:** "Write the launch email to the waitlist and the full list."
**Prompt 11 — Launch posts:** "Write launch posts for [platforms], each adapted to the platform."
**Prompt 12 — Ads:** "Write 3 ad variations (one per angle) with headlines."

## Day 11–13: Momentum
**Prompt 13 — FAQ & objections:** "Write an FAQ email and 3 posts answering the objections people raised: [paste comments/DMs]."
**Prompt 14 — Social proof:** "Turn these early customer reactions [paste, with permission] into posts."

## Day 14: Close & review
**Prompt 15 — Last call:** "Write an honest last-call email and post for [deadline]."
**Prompt 16 — Review:** "Here are the results [paste]. Write a launch retrospective: what worked, what didn't, 5 lessons for next time."

## Launch checklist
[ ] Offer and deadline are real
[ ] Landing page tested on mobile
[ ] Tracking set up (pixel, UTM links)
[ ] Emails scheduled; unsubscribe working
[ ] Customer support replies ready
[ ] All claims checked
"""

QA = """
# AI Content QA Checklist
Run every AI-assisted piece through this before publishing.

## Truth
[ ] Every statistic, quote, date and feature checked against a real source
[ ] No invented testimonials, reviews, awards or customer names
[ ] Product claims match what customers actually get
[ ] Prices, offers and deadlines are current and real

## Brand
[ ] Sounds like our voice (Context Kit), not generic AI
[ ] No banned words or clichés ("unlock", "elevate", "game-changer" unless on-brand)
[ ] Specific details added: names, numbers, examples, our experience
[ ] Reading level matches our audience

## Rules & compliance
[ ] Advertising rules for our category (health, finance, etc.) followed
[ ] Paid partnerships and affiliate links disclosed (e.g. FTC rules in the US, ASA/CAP in the UK)
[ ] Email: consent, unsubscribe link, business address
[ ] Platform policies (Meta, Google, TikTok) respected
[ ] AI-generated images/video labelled where required
[ ] No copyrighted material copied; images properly licensed

## Quality
[ ] One clear message and one CTA
[ ] First line earns attention
[ ] Spelling, grammar, links checked
[ ] Mobile-friendly formatting

## Red flags
| Red flag | Fix |
|---|---|
| "Studies show…" with no study | Find the source or remove |
| Superlatives ("the best", "#1") | Prove or soften |
| Fake urgency ("only 2 left") | Only if true |
| Generic phrases anyone could write | Add our specifics |
| AI "hallucinated" features | Check against product spec |
"""


def calendar(path, p, cfg):
    pillars = [["Education", "Social pack #11–25, SEO #9"], ["Behind the scenes", "Social pack #7, #28"], ["Social proof", "Social pack #17, Ads #13"],
               ["Offer", "Ads pack #9–12, Email #31"], ["Community", "Social pack #23, #43"]]
    formats = ["Carousel", "Reel / short video", "Single image", "Story series", "Text post"]
    filegen.xlsx(path, cfg.BRAND, "Content Calendar Generator", [
        dict(name="Calendar", intro="Set the start date in B5 — 30 days of dates, platforms, pillars, formats and suggested prompts fill in automatically. Write topics and hooks, then track status.",
             headers=["Day", "Date", "Platform", "Pillar", "Format", "Prompt to use", "Topic", "Hook (first line)", "Status"],
             rows=[[i, "2026-12-07" if i == 1 else f"=B{3 + i}+1",
                    f'=CHOOSE(MOD(A{4 + i}-1,3)+1,Setup!$B$5,Setup!$B$6,Setup!$B$7)',
                    f'=INDEX(Pillars!$A$5:$A$9,MOD(A{4 + i}-1,5)+1)',
                    f'=INDEX(Formats!$A$5:$A$9,MOD(A{4 + i}+1,5)+1)',
                    f'=INDEX(Pillars!$B$5:$B$9,MOD(A{4 + i}-1,5)+1)', "", "", "Idea"] for i in range(1, 31)],
             date_cols=["B"], dropdowns={"I": ["Idea", "Drafted", "Designed", "Scheduled", "Posted"]},
             highlight_rules={"I": ("equal", '"Posted"', "D1FAE5")},
             totals={"I": '=COUNTIF(I{a}:I{b},"Posted")&" / 30 posted"'},
             widths=[6, 13, 12, 18, 18, 28, 30, 34, 11]),
        dict(name="Setup", intro="Your 3 main platforms (the calendar rotates through them).", headers=["Slot", "Platform"],
             rows=[["Platform 1", "Instagram"], ["Platform 2", "LinkedIn"], ["Platform 3", "TikTok"]], widths=[14, 18]),
        dict(name="Pillars", intro="Your 5 content pillars and the Promptdeck prompts that suit each. Edit freely.", headers=["Pillar", "Suggested prompts"],
             rows=pillars, widths=[22, 36]),
        dict(name="Formats", intro="Formats the calendar rotates through.", headers=["Format"], rows=[[f] for f in formats], widths=[22]),
    ])


def library(path, p, cfg):
    rows = [["IG caption — problem first", "Social", "ChatGPT", "Write 5 Instagram captions for [idea]. Hook first line, <100 words, end with a question.", 14, 4.5, "2026-11-28", "Best with 2 example captions"],
            ["Meta primary text — PAS", "Ads", "Claude", "Write primary text using Problem–Agitate–Solve, under 90 words.", 9, 4.0, "2026-11-25", ""],
            ["Welcome sequence", "Email", "ChatGPT", "Write a 5-email welcome sequence...", 2, 5.0, "2026-11-10", "Used for launch"],
            ["Product shot — wood surface", "Images", "Midjourney", "[Product] on a natural wood surface with morning window light...", 6, 3.5, "2026-11-20", "Add --style raw"]]
    filegen.xlsx(path, cfg.BRAND, "Prompt Library Tracker", [
        dict(name="Library", intro="Save prompts that work. Rate each use 1–5. Score rewards high ratings and repeated use; rank shows your best prompts.",
             headers=["Prompt name", "Category", "Tool", "Prompt text", "Times used", "Avg rating (1-5)", "Last used", "Notes", "Score", "Rank", "Days since used"],
             rows=[r + [None, None, None] for r in rows], fill_rows=96, date_cols=["G"],
             formulas={"I": '=IF(A{r}="","",ROUND(F{r}*(1+MIN(E{r},20)/20),2))', "J": '=IF(A{r}="","",RANK(I{r},$I$5:$I$104))',
                       "K": '=IF(G{r}="","",TODAY()-G{r})'},
             dropdowns={"B": ["Social", "Ads", "Email", "SEO", "Images", "Research", "Launch", "Other"], "C": ["ChatGPT", "Claude", "Gemini", "Copilot", "Midjourney", "Other"]},
             widths=[28, 10, 11, 60, 10, 12, 12, 26, 8, 7, 12]),
    ])


PRODUCTS = [
    dict(id=1, slug="ai-marketing-prompt-guide", name="AI Marketing Prompt System", cat="start", fmt="pdf", price=39, mrp=79, badge="Start here",
         tagline="The R-C-T-F-E formula, 8 rules, chaining and setup for any AI tool.",
         desc="The guide that makes every pack work: the three-layer system (context, prompt, QA), the prompt formula, rules for better output, chaining from idea to campaign, and how to set up ChatGPT, Claude or Gemini.",
         outcomes=["Better output from any AI tool", "Content that sounds like you", "A repeatable workflow"],
         includes=["Prompt formula", "8 rules", "Chaining workflow", "First-hour plan"], content=GUIDE),
    dict(id=2, slug="brand-voice-context-kit", name="Brand Voice & Context Kit", cat="start", fmt="docx", price=19, mrp=39, badge="Must-have",
         tagline="Fill once, paste everywhere — the secret to on-brand AI content.",
         desc="Editable worksheet for business, customer, offer, voice and rules — plus the context prompt to paste before any task or save in custom instructions.",
         outcomes=["No more generic AI copy", "Consistent brand voice", "Faster prompts"],
         includes=["5-section worksheet", "Voice table", "Context prompt"], content=None),
    dict(id=3, slug="social-media-prompts", name="Social Media Prompt Pack", cat="copy", fmt="pdf", price=24, mrp=49, badge="Bestseller",
         tagline="60 prompts: ideas, captions, short-video scripts, engagement, optimisation.",
         desc="Prompts for Instagram, TikTok, LinkedIn, X and Facebook — from monthly ideas to Reels scripts, comment replies and performance reviews.",
         outcomes=["A month of ideas in minutes", "Scroll-stopping hooks", "Scripts for short video"],
         includes=["60 prompts", "5 sections", "Platform-specific formats"], content=SOCIAL),
    dict(id=4, slug="ad-copy-prompts", name="Ad Copy Prompt Pack", cat="copy", fmt="pdf", price=24, mrp=49,
         tagline="50 prompts for Meta, Google and TikTok ads — plus testing.",
         desc="Research angles, write primary text, headlines, RSA assets, video scripts and creator briefs — and analyse results — with policy-safe guardrails.",
         outcomes=["More angles to test", "Policy-safe copy", "Faster iterations"],
         includes=["50 prompts", "Meta, Google, TikTok/YouTube", "Testing prompts"], content=ADS),
    dict(id=5, slug="email-marketing-prompts", name="Email Marketing Prompt Pack", cat="copy", fmt="pdf", price=19, mrp=39,
         tagline="45 prompts: sequences, newsletters, subject lines, promotions.",
         desc="Welcome, abandoned cart, post-purchase, win-back and launch sequences, newsletters, subject lines and promos — with compliance reminders.",
         outcomes=["Sequences written in an afternoon", "Better open rates", "Consistent newsletters"],
         includes=["45 prompts", "12 sequence prompts", "Subject line lab"], content=EMAIL),
    dict(id=6, slug="seo-blog-prompts", name="SEO & Blog Prompt Pack", cat="copy", fmt="pdf", price=19, mrp=39,
         tagline="40 prompts: keyword research, outlines, drafts, on-page and refresh.",
         desc="Research topics and intent, outline and draft helpful articles, write titles and meta descriptions, and refresh content — with your expertise added.",
         outcomes=["Topic clusters that make sense", "Helpful, original articles", "Clean on-page SEO"],
         includes=["40 prompts", "Topic cluster prompt", "Refresh prompts"], content=SEO),
    dict(id=7, slug="ai-image-prompts", name="AI Image Prompt Pack", cat="growth", fmt="pdf", price=24, mrp=49, badge="AI",
         tagline="40 prompts for product shots, lifestyle, ad creatives and web.",
         desc="A prompt formula and 40 prompts for marketing visuals in any image tool — plus fixes, negative prompts and honest-use rules.",
         outcomes=["Studio-style product shots", "On-brand ad backgrounds", "Fewer wasted generations"],
         includes=["Prompt formula", "40 prompts", "Fixes & rules"], content=IMAGES),
    dict(id=8, slug="customer-research-strategy-prompts", name="Customer Research & Strategy Prompts", cat="growth", fmt="pdf", price=24, mrp=49,
         tagline="40 prompts: customers, competitors, positioning, offers, planning.",
         desc="Turn reviews, interviews and competitor pages into insights, positioning, messaging, offers and a 90-day plan.",
         outcomes=["Know your customer's words", "Clear positioning", "A real marketing plan"],
         includes=["40 prompts", "Positioning templates", "Planning prompts"], content=RESEARCH),
    dict(id=9, slug="content-calendar-generator", name="Content Calendar Generator", cat="system", fmt="xlsx", price=19, mrp=39, badge="Popular",
         tagline="30 days of dates, platforms, pillars, formats and prompts — automatic.",
         desc="Set a start date and your platforms; the sheet rotates platforms, pillars and formats and suggests which prompts to use. Track every post to 'Posted'.",
         outcomes=["Never wonder what to post", "Balanced content mix", "Visible progress"],
         includes=["30-day calendar", "Editable pillars & formats", "Status tracking"], content=calendar),
    dict(id=10, slug="prompt-library-tracker", name="Prompt Library Tracker", cat="system", fmt="xlsx", price=19, mrp=39,
         tagline="Save, rate and rank the prompts that work for you.",
         desc="A personal prompt library: category, tool, prompt text, uses and ratings — with an automatic score and rank so your best prompts rise to the top.",
         outcomes=["Reuse winners", "Team-ready prompt library", "Know what works"],
         includes=["100-row library", "Score + rank", "Days since used"], content=library),
    dict(id=11, slug="launch-campaign-workflow", name="Launch Campaign Prompt Workflow", cat="growth", fmt="pdf", price=24, mrp=49,
         tagline="16 chained prompts for a 14-day launch — plus a checklist.",
         desc="From launch brief to retrospective: angles, messaging, landing page, visuals, teasers, launch day, momentum and last call — prompts in order.",
         outcomes=["A complete launch plan", "Every asset drafted", "Lessons captured"],
         includes=["16 chained prompts", "14-day timeline", "Launch checklist"], content=LAUNCH),
    dict(id=12, slug="ai-content-qa-checklist", name="AI Content QA Checklist", cat="start", fmt="pdf", price=15, mrp=29,
         tagline="Truth, brand, compliance and quality checks before you publish.",
         desc="A pre-publish checklist for AI-assisted content: fact-checking, brand voice, disclosure and advertising rules, quality and a red-flags table.",
         outcomes=["No embarrassing AI errors", "Compliant marketing", "Content that sounds human"],
         includes=["4-section checklist", "Red-flags table"], content=QA),
]

_DOCX = {"brand-voice-context-kit": ("Brand Voice & Context Kit", CONTEXT_KIT)}
for _p in PRODUCTS:
    if _p["slug"] in _DOCX:
        _t, _m = _DOCX[_p["slug"]]
        _p["content"] = (lambda t, m: lambda path, p, cfg: filegen.docx(path, cfg.BRAND, t, m))(_t, _m)

BUNDLE = dict(name="Promptdeck Complete", tagline="The guide + all 11 packs and tools. 290+ prompts and the system to use them.",
              price=99, mrp=sum(p["mrp"] for p in PRODUCTS))

SITE = dict(
    lang="en",
    bar="Promptdeck Complete — all 12 for [[$99]]",
    kicker="AI marketing prompt system",
    h1=("AI marketing prompts", "that sound like you."),
    lead="A prompting guide, a brand context kit and 290+ tested prompts for social, ads, email, SEO, images, research and launches — plus a calendar and library to [[run it all]].",
    trust=["Instant download", "ChatGPT · Claude · Gemini", "Lifetime updates to v1"],
    hero_covers=["ai-marketing-prompt-guide", "social-media-prompts", "content-calendar-generator"],
    how_title="Context. Prompt. Publish.",
    steps=[("Set your context once", "Fill the Brand Voice & Context Kit and save it in your AI tool."),
           ("Deal a prompt", "Pick from 290+ prompts for the job in front of you."),
           ("Check and publish", "QA checklist, calendar and prompt library keep it on track.")],
    products_title="One system. Twelve parts.",
    products_sub="Filter by start here, copy prompts, strategy & visuals or systems. Click any product to see what's inside.",
    bundle_points=["AI Marketing Prompt System guide", "All 11 packs & tools (PDF, Sheets, Docs)", "290+ prompts", "Free updates to version 1"],
    faq_title="Questions",
    faq=[("Which AI tools does it work with?", "ChatGPT, Claude, Gemini, Copilot and others for text; Midjourney, ChatGPT images, Gemini, Ideogram or Firefly for images."),
         ("I'm not a marketer — will this help?", "Yes. It's built for small business owners and freelancers. Start with the guide and the Context Kit."),
         ("Isn't this just a list of prompts?", "No — the Context Kit makes outputs on-brand, the guide teaches chaining, and the calendar and library turn prompts into a routine."),
         ("Will it guarantee more sales?", "No. Prompts speed up good marketing; results depend on your offer, product and distribution. We make no income claims."),
         ("What format are the files?", "PDF guides, Excel/Google Sheets with working formulas, and an editable Word/Google Docs kit."),
         ("Refunds?", "If a file doesn't open or something's missing, email us and we'll fix it. Because files are delivered instantly, refunds are handled case by case.")],
    labels=dict(all="All", view="View", includes="What's inside", buy="Buy now", bundle_link="Get Promptdeck Complete", nav_products="Products",
                nav_how="How it works", nav_bundle="Complete", cta1="Browse products", save="Save", one_time="One-time payment · instant download",
                buy_bundle="Get Promptdeck Complete"),
    og_banner="og-image",
)

POSTS = [
    dict(slug="launch", kind="hero", tag="NEW", head="AI marketing prompts that sound like [[you]].", sub="A prompting guide, brand context kit and 290+ prompts.",
         covers=["ai-marketing-prompt-guide", "social-media-prompts", "content-calendar-generator"]),
    dict(slug="generic-vs-context", kind="compare", dark=False, head="Generic prompt vs [[context + prompt]]", left="Generic prompt", right="Context + prompt",
         rows=[("Sounds like everyone", "Sounds like your brand"), ("Vague benefits", "Your customer's words"), ("Invents details", "Uses your real facts"), ("Rewrite from scratch", "Light edit, publish")]),
    dict(slug="formula", kind="quote", head="The prompt [[formula]]", size=88,
         quote="Role     → who the AI is\nContext  → your brand + buyer\nTask     → one clear job\nFormat   → length, tone, structure\nExamples → what good looks like",
         sub="Full guide in [[Promptdeck]].", covers=["ai-marketing-prompt-guide", "brand-voice-context-kit"]),
    dict(slug="rules", kind="list", head="5 rules for [[better AI copy]]", size=80,
         rows=[("One job per prompt", "Chain, don't cram"), ("Give real material", "Reviews beat adjectives"), ("Ask for options", "10, then pick 3"),
               ("Iterate", "Don't restart"), ("Check every fact", "AI can invent")]),
    dict(slug="myth", kind="myth", dark=False, head="AI content [[myth]]", myth="Better prompts mean you can skip editing", fact="AI drafts fast. You make it true, specific and yours"),
    dict(slug="whats-inside", kind="list", head="290+ prompts for [[every job]]", size=80,
         rows=[("Social", "60 prompts"), ("Ads", "50 prompts"), ("Email", "45 prompts"), ("SEO & blog", "40 prompts"), ("Images + research", "80 prompts")]),
    dict(slug="tools-fan", kind="covers", head="Prompts + [[systems]]", covers=["content-calendar-generator", "prompt-library-tracker", "ai-content-qa-checklist"],
         sub="Calendar, library, QA checklist."),
    dict(slug="launch-workflow", kind="hero", tag="LAUNCH WORKFLOW", head="A 14-day launch in [[16 prompts]].", sub="Brief → assets → teasers → launch day → last call.",
         covers=["launch-campaign-workflow", "email-marketing-prompts", "ad-copy-prompts"]),
    dict(slug="complete", kind="offer", tag="PROMPTDECK COMPLETE", head="All 12 for [[one]] price", sub="Guide + 11 packs & tools · instant download"),
]
CAPTIONS = [
    "Tired of AI copy that sounds like everyone else's?\nPromptdeck: a prompting guide, a brand context kit and 290+ marketing prompts.\nLink in bio. #aiprompts #chatgpt #marketingtips #smallbusiness",
    "Same AI tool, very different results. The difference is context.\nSave this before your next prompt. #promptengineering #contentmarketing",
    "The prompt formula: Role, Context, Task, Format, Examples.\nWhich part do you usually skip? 👇 #chatgptprompts #claudeai",
    "5 rules for better AI copy — #5 is the one most people skip.\n#copywriting #aiwriting",
    "Myth: great prompts mean no editing.\nReality: AI drafts fast — you make it true, specific and yours.\n#marketing #ai",
    "290+ prompts for social, ads, email, SEO, images and research. Every marketing job covered.\n#marketingtools #aitools",
    "Prompts are step one. The calendar, library and QA checklist turn them into a routine.\n#contentcalendar #productivity",
    "Launching something? 16 chained prompts take you from brief to last call in 14 days.\n#productlaunch #emailmarketing",
    "Promptdeck Complete: the guide + all 11 packs & tools for $99 (value $548).\nInstant download. Works with ChatGPT, Claude and Gemini.\n#promptdeck #aimarketing",
]
POSTING_NOTE = ("Posting plan: Instagram + LinkedIn + X + Pinterest + TikTok. Post 1 on launch day, then one per day. Show prompts in action: screen-record a prompt "
                "with and without the Context Kit — the before/after sells itself. Offer one free prompt per post in the caption.")

ADS = [
    dict(slug="system", kind="product", product="ai-marketing-prompt-guide", tag="GUIDE", head="AI copy that sounds like [[you]]", cta="Start now"),
    dict(slug="complete", kind="offer", tag="PROMPTDECK COMPLETE", head="290+ prompts. [[$99]].", sub="Guide + 11 packs & tools"),
    dict(slug="social", kind="product", product="social-media-prompts", dark=False, head="A month of posts in [[an hour]]", cta="Get prompts"),
    dict(slug="ads", kind="product", product="ad-copy-prompts", head="More angles. [[Faster tests.]]", cta="Get prompts"),
    dict(slug="context", kind="hero", tag="THE MISSING PIECE", head="Generic AI copy? Add [[context]].", sub="Fill the Brand Voice Kit once — every prompt gets better.",
         covers=["brand-voice-context-kit", "ai-marketing-prompt-guide", "social-media-prompts"]),
    dict(slug="images", kind="product", product="ai-image-prompts", head="Product shots [[without a studio]]", cta="Get prompts"),
    dict(slug="calendar", kind="product", product="content-calendar-generator", dark=False, head="Never wonder [[what to post]]", cta="Get calendar"),
    dict(slug="why-ai-copy-fails", kind="list", head="Why AI copy [[falls flat]]", size=90,
         rows=[("No context", "Brand Voice Kit"), ("Vague prompts", "290+ specific prompts"), ("No checking", "QA checklist")],
         covers=["brand-voice-context-kit", "social-media-prompts", "ai-content-qa-checklist"]),
    dict(slug="email", kind="product", product="email-marketing-prompts", head="Email sequences in [[an afternoon]]", cta="Get prompts"),
]
AD_COPY = [
    ("The prompting system for marketers: context, formula, chaining and setup for ChatGPT, Claude or Gemini.", "AI Marketing Prompt System — $39", "Learn more"),
    ("Guide + brand context kit + 290+ prompts for social, ads, email, SEO, images, research and launches. Instant download.", "Promptdeck Complete — $99", "Shop now"),
    ("60 prompts for ideas, captions, Reels scripts and engagement — plan a month of content in an hour.", "Social Media Prompt Pack", "Shop now"),
    ("50 prompts for Meta, Google and TikTok ads — angles, copy, scripts and testing.", "Ad Copy Prompt Pack", "Shop now"),
    ("Why does AI copy sound generic? Missing context. Fill the Brand Voice Kit once and every prompt improves.", "The missing piece in AI marketing", "Learn more"),
    ("40 prompts for product shots, lifestyle scenes and ad backgrounds in any image tool.", "AI Image Prompt Pack — $24", "Shop now"),
    ("30 days of platforms, pillars, formats and prompts — set a start date and go.", "Content Calendar Generator", "Shop now"),
    ("AI copy falls flat for 3 reasons: no context, vague prompts, no checking. Fix all three.", "Fix your AI copy", "Learn more"),
    ("Welcome, cart, post-purchase, win-back and launch sequences — plus subject lines.", "Email Marketing Prompt Pack — $19", "Shop now"),
]
AD_NOTE = ("Campaign: Sales (website), Advantage+ audience, US/UK/CA/AU + English-speaking markets. Start $30–60/day with ads 01, 02, 05 and 08. "
           "Optional interests: small business, social media marketing, ChatGPT, copywriting, entrepreneurship. Lead magnet idea: give 10 prompts free for email sign-up, "
           "then sell Complete in the welcome sequence. No income claims.")

RESEARCH_SUMMARY = ("**Why this niche:** AI prompt libraries for marketing are a large, actively-sold category (e.g. God of Prompt lists 700+ marketing prompts; "
                    "monday.com, ClickUp, HubSpot-style guides and many paid packs compete). Most sell volume; Promptdeck sells a *system* — context kit, "
                    "formula, chaining, calendar, library and QA — so outputs are on-brand and usable.")
LAUNCH_LOCAL = ""
LAUNCH_INTL = """1. **Checkout** — create the 12 products + Promptdeck Complete on Gumroad, Lemon Squeezy or Payhip; upload the files from `01-Products`.
2. **Links** — in `02-Website/index.html` replace each `#buy-<slug>` with the product's checkout URL (search for `#buy-`), and `#buy-all-access` with the Complete link.
3. **Host** — drag `02-Website` onto app.netlify.com/drop (free) or Vercel; connect promptdeck.co (or your chosen domain).
4. **Socials** — Instagram, LinkedIn, X, Pinterest, TikTok: profile picture + banners from `03-Logo-and-Banners`, then post the 9 posts with captions.
5. **Lead magnet** — publish 10 free prompts (from the Social pack) as an email opt-in; send a 3-email sequence ending with the Complete offer.
6. **Ads** — start with ads 01, 02, 05, 08 (see `Ad-Copy.pdf`), $30–60/day, Sales objective with the Meta pixel on the checkout."""
OPEN_ITEMS = ("- 'Promptworks' (planned) is an existing software consultancy (PromptWorks, Philadelphia) and a prompt-management tool, so it was replaced. No conflict found for 'Promptdeck' (web search, 3 Dec 2026); run a trademark search before heavy spend.\n"
              "- Domain promptdeck.co and handles not purchased; support email is a placeholder.\n"
              "- Checkout links are placeholders (`#buy-<slug>`).\n"
              "- AI tool features change; prompts are tool-agnostic.")
