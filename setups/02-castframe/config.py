"""Setup 02 — Castframe (International): AI UGC video ads course + kit."""
import filegen

BRAND = dict(
    name="Castframe", wordmark="castframe", domain="castframe.studio", market="intl",
    tagline="Make UGC-style video ads with AI — in an afternoon",
    promise="A course and toolkit for making UGC-style video ads with AI actors and video tools: hooks, scripts, prompts, testing trackers and client kits.",
    name_story="'Cast' (your AI actors) + 'frame' (every shot of the ad) — sounds like a creative studio, works as a .com/.studio brand.",
    primary="#FF4D2E", accent="#7C5CFF", highlight="#C6F432", ink="#0E0F13", paper="#F7F5F0", soft="#FFE9E3",
    display_font="Plus Jakarta Sans", whatsapp="", handle="@castframe.studio",
    support="Questions? Email hello@castframe.studio — replies within one business day.",
    license_note="Single-user licence. Use for your own brands and client work; do not resell or share the files.",
    contact_line="hello@castframe.studio",
    banner_line="UGC ads with [[AI actors]], done right",
    banner_sub="Course + 11 tools · hooks · scripts · prompts · testing",
    banners={"x-linkedin-header": (1500, 500), "facebook-cover": (1640, 624), "youtube-banner": (2560, 1440), "og-image": (1200, 630), "instagram-square": (1080, 1080)},
)

CATEGORIES = {"course": "Course", "scripts": "Hooks & Scripts", "production": "Production", "testing": "Testing & Scale"}
CAT_STYLE = {"course": ("#0E0F13", "#FFFFFF", "#C6F432"), "scripts": ("#FF4D2E", "#FFFFFF", "#0E0F13"),
             "production": ("#7C5CFF", "#FFFFFF", "#C6F432"), "testing": ("#F7F5F0", "#0E0F13", "#FF4D2E")}

MASTERCLASS = """
# How this course works
Seven short modules. Each one ends with an **action step** you finish before moving on. By the end you will have produced, launched and read the results of your first batch of AI UGC-style ads.

> You need: a product (yours or a client's), a Meta ad account, and access to one AI avatar/video tool and one AI image tool. Free trials are enough to start.

## Module 1 — What AI UGC ads are (and aren't)
UGC-style ads look like a creator filmed them on a phone: face to camera, natural voice, quick cuts, captions. **AI UGC** produces that format with AI avatars ("AI actors"), AI voice and AI-generated B-roll — or a mix of AI and real footage.
- **Where it shines:** testing many hooks and angles fast, localising ads into new languages, producing variations when creative fatigue hits.
- **Where real creators still win:** demonstrations that need real hands on the real product, testimonials, trust-heavy categories (health, finance).
- **The rule:** an AI actor may *present* your product. It must never *pretend to be a real customer* who used it. (See the Compliance Checklist.)

**Action:** Write one sentence on what your ad will do: "In 20 seconds, [AI presenter] shows [buyer] how [product] solves [problem]."

## Module 2 — Research angles in 45 minutes
1. Read 30 reviews of your product and competitors (Amazon, Trustpilot, Reddit). Copy exact phrases about **pain**, **desire**, **objection**.
2. Open the Meta Ad Library, search 3 competitors, note ads that have been **running 30+ days** — longevity usually means they work.
3. Fill the **Ad Angle Matrix** (spreadsheet): 5 angles × 3 awareness levels.

**Action:** Pick 3 angles to test first.

## Module 3 — Hooks and scripts
- The first 2 seconds decide the ad. Use the **Hook Library** (50 hooks in 8 types).
- Script shape for 20–35 seconds: **Hook → Problem → Product moment → Proof → Offer → CTA.**
- Write like people talk: short sentences, contractions, one idea per line. Read it aloud.

**Action:** Write 3 scripts (one per angle) with the **Script Templates**, each with 3 alternative hooks = 9 variations.

## Module 4 — Producing with AI
| Step | Tool type | Tip |
|---|---|---|
| Presenter | AI avatar tool (e.g. HeyGen, Synthesia, Creatify, Arcads) | Choose an actor who fits the buyer; avoid "too perfect" studio looks |
| Voice | Built-in or AI voice tool | Slightly faster than default; natural pauses |
| B-roll | AI video (e.g. Veo, Sora, Kling, Runway) or real product clips | Real product shots for anything the buyer must trust |
| Edit | CapCut / Premiere / Descript | Captions on, cuts every 2–3 s, music low |

- Use the **AI Video Prompt Pack** for B-roll and scene prompts.
- Plan every ad with the **Storyboard Templates** — 6 frames is enough.
- Export 9:16 (Reels/Stories) and 4:5 (Feed), 1080p, captions burned in.

**Action:** Produce 6 ads (2 per angle) and check them against the **uncanny checklist** below.

## Module 5 — Launch on Meta
- Campaign: Sales, Advantage+ audience, one ad set, **6 ads**, budget about 2–3× your target cost per purchase per day.
- Use the **Meta Ad Copy Swipe File** for primary text and headlines.
- Turn on the AI disclosure/labels where Meta's tools ask, and follow the **Compliance Checklist**.

## Module 6 — Read the results
Log every ad in the **Creative Testing Tracker**. It calculates:
- **Hook rate** = 3-second video plays ÷ impressions (aim 25%+ as a starting benchmark)
- **Hold rate** = ThruPlays ÷ 3-second plays
- **CTR**, **CPA**, **ROAS**
Kill an ad when it has spent ~1.5× target CPA with no purchase; iterate the hook of ads with good hold rate but weak hook rate.

## Module 7 — Scale and sell the skill
- Winners → 5 new hooks on the same body. Fatigue → new angle.
- Offer AI UGC as a service with the **Client Service Kit** (pricing calculator, proposal, delivery checklist).

---
# Uncanny checklist (check every ad)
[ ] Lips match the audio, no frozen eyes or odd blinks
[ ] Hands do not hold the product unnaturally (cut to real product B-roll instead)
[ ] Background and lighting look like a phone video, not a studio render
[ ] Voice has natural pace and pauses
[ ] On-screen captions are correct
[ ] No claims you cannot prove; no fake "I've used this for months" lines

# Benchmarks — a starting point, not a promise
| Metric | Starting benchmark | If below |
|---|---|---|
| Hook rate | 25–30% | New first 2 seconds |
| Hold rate | 10–15% | Tighter middle, faster product moment |
| CTR (link) | 1% | Stronger offer / CTA |
| CPA | ≤ target | Test new angle |
Benchmarks vary widely by niche, price and offer. Use your own account history as the real baseline.
"""

HOOKS = """
# 50 hooks for UGC-style ads
Swap the [brackets]. Test hooks in batches of 3 on the same body script — the hook is the cheapest thing to change and the biggest lever.

## Problem callout (7)
1. "If your [problem] gets worse every [time], watch this."
2. "Nobody told me [problem] was caused by [cause]."
3. "Stop doing [common habit] if you want [result]."
4. "This is for anyone who's tired of [pain]."
5. "I was about to give up on [goal] until…"
6. "[Audience], your [thing] doesn't have to [pain]."
7. "The real reason your [thing] keeps [failing]."

## Curiosity (7)
8. "I didn't expect this to actually work."
9. "This tiny thing replaced my [bigger thing]."
10. "Here's what nobody shows you about [category]."
11. "The [product type] everyone's quietly switching to."
12. "Wait for the [result] at the end."
13. "I tested [number] [products] so you don't have to."
14. "This is weirdly satisfying."

## Contrarian (6)
15. "Unpopular opinion: you don't need [expensive thing]."
16. "[Popular advice] is wrong. Here's why."
17. "Don't buy [category] until you see this."
18. "Expensive doesn't mean better — look."
19. "I stopped [habit] and here's what happened." (only if true for the brand story)
20. "Everyone's doing [trend] wrong."

## Demonstration (7)
21. "Watch what happens when I [action]."
22. "[Product] vs [alternative] — same test."
23. "30 seconds. That's all it takes."
24. "Here's [product] after [time/usage]." (real footage only)
25. "Let me show you how I use it."
26. "Three ways to use [product]."
27. "Before you scroll — look at this [detail]."

## Listicle (6)
28. "3 things I wish I knew before buying [category]."
29. "5 signs you need [solution]."
30. "The 3 [category] I'd buy again."
31. "2 mistakes that make [problem] worse."
32. "4 reasons [audience] love this."
33. "Everything in my [routine] under $[x]."

## Offer & urgency — only when true (6)
34. "This is the first time [brand] has done [offer]."
35. "If you've been waiting for [product] to go on sale…"
36. "Free shipping ends [day]."
37. "They restocked [product] — finally."
38. "Bundle and save — here's what's inside."
39. "Your first [product] for $[x]."

## Social / authority — never invented (6)
40. "[Number] people bought this last month." (real number only)
41. "Dermatologists/experts explain why [ingredient] works." (only with a real, cited source)
42. "Our founder made this because…"
43. "Here's what's actually in it."
44. "Made in [place] — here's how."
45. "Why we spent [time] on one [detail]."

## Pattern interrupt (5)
46. "OK, this is going to sound strange, but…"
47. "Put your phone down for 10 seconds."
48. (Visual) Product dropped into frame + text: "this changed my [routine]"
49. "POV: you finally found a [product] that [benefit]."
50. "Quick question — do you [problem]?"

> AI actors present products; they don't share personal experiences they never had. Rewrite "I used this for 3 months" style hooks as presenter lines ("Here's what happens after 3 months of use, from our testing data") — and only with real data.
"""

PROMPTS = """
# AI video & image prompt pack
Works with most text-to-video (Veo, Sora, Kling, Runway, Luma) and image tools (Midjourney, Ideogram, GPT-Image, Flux). Exact syntax differs; the structure below is what matters.

## Prompt structure
**[Shot type] of [subject] [action] in [setting], [lighting], [camera], [mood], [format].**
Example: "Handheld close-up of a woman's hands opening a matte white skincare box on a bathroom counter, soft morning window light, slight camera shake like a phone video, calm and fresh, vertical 9:16."

## B-roll prompts (20)
1. Handheld phone shot of [product] on a kitchen counter, morning light, steam from a coffee cup in the background, 9:16.
2. Slow push-in on [product] label, shallow depth of field, natural daylight.
3. Overhead flat lay of [product] with everyday items (keys, phone, sunglasses), soft shadows.
4. Person walking out of a front door with [product] in a tote bag, golden hour, handheld.
5. Close-up of water droplets on [product] bottle, bathroom, bright and clean.
6. Desk setup with laptop and [product], cozy lamp light, evening.
7. Gym bag being packed with [product], quick cuts style.
8. Car interior, [product] in a cup holder, sunlight through windshield.
9. Kids' hands reaching for [product] on a table, warm home lighting.
10. Unboxing on a bed, top-down, phone-camera look.
11. Before/after split-screen layout of a messy vs organised [space] (illustrative only).
12. Macro texture shot of [material/ingredient].
13. Product rotating on a turntable, seamless pastel background.
14. Hands typing on a phone, notification popping up — "[app/product] reminder".
15. Pouring [product] into a glass, slow motion.
16. Outdoor picnic with [product], dappled sunlight.
17. Night-time routine: lamp switching off next to [product].
18. Shelf restock: hands placing several [product] units.
19. Traveller packing [product] into carry-on, airport window light.
20. Close-up smile reaction (generic, no testimonial claim), natural light.

## AI actor direction prompts
- "Presenter, late 20s, casual hoodie, sitting in a bright bedroom, talks to camera like a FaceTime call, friendly and slightly excited."
- "Presenter in a car (parked), phone-on-dashboard angle, relaxed, honest tone."
- "Presenter in a kitchen, holding a mug, conversational, pauses naturally."
- Voice: "Natural pace, 160–170 words per minute, light emphasis on the product name, no announcer voice."

## Image prompts for static ads & thumbnails
- "Bold UGC-style ad thumbnail: [product] held up to camera, blurred home background, big caption space at top, vertical 4:5."
- "Clean comparison layout: [product] vs generic alternative, labelled, flat colours."
- "Lifestyle photo, [buyer] using [product] at [place], candid, shot on phone."

## Negative prompts / fixes
- Add: "no extra fingers, no text artefacts, no logos other than [brand]."
- If hands look wrong, cut to a real product clip instead of re-generating forever.
- Keep product shots **real** when the buyer needs to judge colour, size or texture.

> Check each tool's licence for commercial use, and don't generate real people, celebrities or competitors' trademarks.
"""

SWIPE = """
# Meta ad copy swipe file
Primary text under ~125 characters shows without "See more". Headlines 27–40 characters. Write 3 primary texts + 3 headlines per ad and let Meta rotate them.

## Primary text formulas
1. **Hook + benefit + CTA:** "Tired of [pain]? [Product] [benefit] in [time]. Try it risk-free →"
2. **Question + answer:** "Why does [problem] keep happening? Usually it's [cause]. [Product] fixes that."
3. **Mini story:** "We built [product] because [founder reason]. Today it helps [audience] [benefit]."
4. **List:** "✓ [benefit 1] ✓ [benefit 2] ✓ [benefit 3] — all in one [product]."
5. **Offer:** "[Offer] this week only. [Product] — [one-line benefit]."
6. **Objection killer:** "Worried it won't fit/work? [Guarantee/return policy]."
7. **Comparison:** "Same [result] as [expensive alternative], at [fraction] of the price."
8. **Proof (real only):** "[Real stat or verified review excerpt]. See why."

## Headline formulas
- "[Benefit] in [time]"
- "The [category] for [audience]"
- "[Offer] — ends [day]"
- "Finally, a [product] that [benefit]"
- "Try [product] risk-free"

## Examples (fictional skincare brand "Lumé")
| Primary text | Headline |
|---|---|
| Dry skin by 3pm? Lumé locks in moisture all day with one pump. | All-day hydration, one pump |
| We tested 40 formulas before this one. Lightweight, no residue. | The moisturiser that disappears |
| Free shipping + 30-day returns. Try Lumé risk-free. | Try Lumé risk-free |

## CTA buttons by goal
| Goal | Button |
|---|---|
| Purchase | Shop now |
| High-ticket / consideration | Learn more |
| Lead form | Sign up / Get quote |
| App | Install now |

> Avoid personal-attribute phrasing that Meta's policies prohibit (e.g. "Are you overweight?"). Speak about the product and the situation, not the person's traits.
"""

COMPLIANCE = """
# AI UGC compliance checklist
AI-generated presenters are allowed on Meta, but how you use them matters. This checklist keeps ads honest and reduces rejections. It is practical guidance, **not legal advice** — rules change, so check the current Meta Advertising Standards and your local consumer-protection rules.

## Honesty
[ ] The AI actor presents the product; it is **not** portrayed as a real customer with personal results
[ ] No invented testimonials, reviews, star ratings or "verified buyer" claims
[ ] Statistics and expert statements are real and you can show the source
[ ] Before/after visuals are real or clearly labelled as illustrative
[ ] Prices, discounts and deadlines are true when the ad runs

## Disclosure
[ ] Use AI labels/disclosure where Meta's tools or policies require it (photorealistic AI content, and always for social-issue, electoral or political ads)
[ ] Consider a small on-screen "AI presenter" note — it costs little and builds trust
[ ] Paid creator content (real creators) uses the Paid Partnership label

## Rights
[ ] Avatar/voice tool licence allows commercial ads
[ ] No cloning of a real person's face or voice without written consent
[ ] Music is licensed for ads (Meta Sound Collection or a licensed library)
[ ] No competitor trademarks or celebrity likeness

## Meta policy hot spots
[ ] No personal-attribute targeting language ("You're struggling with debt?")
[ ] Health/weight-loss: no unrealistic outcomes, no before/after that implies guaranteed results
[ ] Financial products & employment: follow special ad category rules
[ ] Landing page matches the ad's promise and price

## When an ad is rejected
1. Read the exact policy cited in Ads Manager / Account Quality.
2. Fix the creative or copy (don't just re-upload).
3. Request a review only if you believe it was a mistake.
"""

def masterclass_workbook_note():
    return MASTERCLASS


def testing_tracker(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Creative Testing Tracker", [
        dict(name="Ads", intro="Paste daily or lifetime numbers from Ads Manager (columns: impressions, 3-sec plays, ThruPlays, link clicks, spend, purchases, revenue). Rates and verdict calculate automatically. Set your target CPA in cell R2 (top right).",
             headers=["Ad name", "Angle", "Hook #", "Format", "Impressions", "3-sec plays", "ThruPlays", "Link clicks", "Spend ($)", "Purchases", "Revenue ($)",
                      "Hook rate", "Hold rate", "CTR", "CPA ($)", "ROAS", "Verdict"],
             rows=[["A1-H1 dry skin", "Pain", 1, "9:16", 12000, 3600, 540, 150, 180, 5, 290, None, None, None, None, None, None],
                   ["A1-H2 3pm", "Pain", 2, "9:16", 10500, 2100, 260, 80, 160, 1, 58, None, None, None, None, None, None],
                   ["A2-H1 40 formulas", "Founder", 1, "4:5", 9000, 2970, 470, 120, 140, 4, 232, None, None, None, None, None, None]],
             fill_rows=80, widths=[22, 12, 8, 8, 12, 11, 11, 11, 10, 10, 11, 10, 10, 8, 10, 8, 14],
             formulas={"L": '=IFERROR(F{r}/E{r},"")', "M": '=IFERROR(G{r}/F{r},"")', "N": '=IFERROR(H{r}/E{r},"")', "O": '=IFERROR(I{r}/J{r},"")',
                       "P": '=IFERROR(K{r}/I{r},"")',
                       "Q": '=IF(A{r}="","",IF(AND(J{r}=0,I{r}>=1.5*Ads!$R$2),"KILL",IF(J{r}=0,"WAIT",IF(I{r}/J{r}<=Ads!$R$2,"SCALE",IF(L{r}<0.25,"NEW HOOK","ITERATE")))))'},
             pct_cols=["L", "M", "N"], money_cols=["I", "K", "O"], money_fmt='#,##0.00',
             dropdowns={"B": ["Pain", "Desire", "Objection", "Founder", "Comparison", "Offer", "Demo"], "D": ["9:16", "4:5", "1:1"]},
             highlight_rules={"Q": ("equal", '"KILL"', "F8D7DA")},
             totals={"E": "sum", "F": "sum", "G": "sum", "H": "sum", "I": "sum", "J": "sum", "K": "sum"}),
    ])
    from openpyxl import load_workbook
    wb = load_workbook(path)
    ws = wb["Ads"]
    ws["R1"] = "Target CPA ($)"
    ws["R2"] = 45
    ws.column_dimensions["R"].width = 14
    wb.save(path)


def angle_matrix(path, p, cfg):
    levels = ["Problem-unaware", "Problem-aware", "Solution-aware"]
    angles = ["Pain relief", "Desire / identity", "Objection busting", "Founder story", "Comparison"]
    filegen.xlsx(path, cfg.BRAND, "Ad Angle Matrix", [
        dict(name="Matrix", intro="One row per angle × awareness level. Write the core message and one hook. Score each (1–5) — the sheet ranks what to test first.",
             headers=["Angle", "Awareness level", "Core message", "Hook idea", "Pain strength 1-5", "Proof available 1-5", "Ease to produce 1-5", "Score", "Rank", "Test?"],
             rows=[[a, l, "", "", 3, 3, 3, None, None, ""] for a in angles for l in levels],
             widths=[18, 18, 40, 36, 12, 12, 12, 8, 7, 8],
             formulas={"H": "=E{r}*2+F{r}+G{r}", "I": "=RANK(H{r},$H$5:$H$19)"},
             dropdowns={"J": ["Yes", "Later", "No"]}),
        dict(name="Review mining", intro="Paste exact customer phrases from reviews (yours and competitors'). Tag them — they become hooks and copy.",
             headers=["Source", "Exact phrase", "Type", "Angle it supports", "Used in ad?"], rows=[], fill_rows=60, widths=[16, 60, 12, 18, 10],
             dropdowns={"C": ["Pain", "Desire", "Objection", "Result", "Comparison"], "E": ["Yes", "No"]}),
    ])


def brief_builder(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "UGC Ad Brief Builder", [
        dict(name="Brief", intro="Fill column B. Column C assembles a ready-to-paste brief for an editor, a creator or your AI tool.",
             headers=["Field", "Your input", "Output line"],
             rows=[["Product", "Lumé daily moisturiser", '="Product: "&B5'],
                   ["Buyer", "Women 25–40 with dry skin, busy mornings", '="Buyer: "&B6'],
                   ["Angle", "Pain relief — dry skin by 3pm", '="Angle: "&B7'],
                   ["Hook (2 sec)", "Dry skin by 3pm? Watch this.", '="Open with: “"&B8&"”"'],
                   ["Key benefit", "Moisture that lasts all day, one pump", '="Main point: "&B9'],
                   ["Proof", "Lab test: 24h hydration (link)", '="Proof to show: "&B10'],
                   ["Offer", "Free shipping + 30-day returns", '="Offer: "&B11'],
                   ["CTA", "Tap Shop now", '="Close with: "&B12'],
                   ["Length (sec)", 25, '="Length: "&B13&" seconds"'],
                   ["Format", "9:16 + 4:5", '="Formats: "&B14'],
                   ["Presenter", "AI presenter, late 20s, casual, bedroom", '="Presenter: "&B15'],
                   ["Words budget", "=ROUND(B13*2.6,0)", '="Script length: about "&B16&" words"'],
                   ["Must avoid", "No 'I used this for months' claims; no before/after", '="Avoid: "&B17'],
                   ["FULL BRIEF", "", '=C5&CHAR(10)&C6&CHAR(10)&C7&CHAR(10)&C8&CHAR(10)&C9&CHAR(10)&C10&CHAR(10)&C11&CHAR(10)&C12&CHAR(10)&C13&CHAR(10)&C14&CHAR(10)&C15&CHAR(10)&C16&CHAR(10)&C17']],
             widths=[18, 50, 70]),
    ])
    from openpyxl import load_workbook
    from openpyxl.styles import Alignment
    wb = load_workbook(path); ws = wb["Brief"]
    ws["C18"].alignment = Alignment(wrap_text=True, vertical="top"); ws.row_dimensions[18].height = 220
    wb.save(path)


def sprint(path, p, cfg):
    plan = ["Pick product + offer", "Review mining (30 reviews)", "Ad Library: 3 competitors", "Fill angle matrix", "Choose 3 angles",
            "Write 3 scripts", "Write 9 hooks", "Storyboard 3 ads", "Generate B-roll", "Produce AI presenter takes",
            "Edit 6 ads + captions", "Uncanny + compliance check", "Write copy (3 texts × 3 headlines)", "Launch test campaign", "Read day-1 data (no changes)",
            "Day-3 read: kill/keep", "New hooks for best body", "Produce 4 hook variants", "Launch round 2", "Read + log",
            "Angle 4 script", "Localise winner (new language)", "Static/image ad variants", "Retargeting ad", "Weekly review",
            "Scale winner budget +20%", "Iterate fatigued ads", "Document what worked", "Package as case study", "Plan next month"]
    filegen.xlsx(path, cfg.BRAND, "30-Day AI UGC Sprint", [
        dict(name="Sprint", intro="Set the start date in B5. Mark each day done — progress updates automatically.",
             headers=["Day", "Date", "Task", "Time (min)", "Done?", "Notes"],
             rows=[[i, "2026-12-07" if i == 1 else f"=B{3 + i}+1", t, 45 if i % 5 else 30, "No", ""] for i, t in enumerate(plan, 1)],
             date_cols=["B"], widths=[6, 13, 40, 10, 8, 30], dropdowns={"E": ["Yes", "No"]},
             totals={"D": "sum", "E": '=TEXT(COUNTIF(E{a}:E{b},"Yes")/30,"0%")&" done"'}),
    ])


SCRIPTS = """
# UGC script templates for AI presenters
Each template is 20–35 seconds (≈ 55–90 words). Fill the [brackets], read it aloud, cut every word that isn't needed. Write the 3 hook options first.

## Template 1 — Problem → Solution (25s)
| Beat | Line | Visual |
|---|---|---|
| Hook (0–2s) | "[Problem callout hook]" | Presenter close-up, text on screen |
| Problem (2–7s) | "Every [time], [pain happens]. I get it — [relatable detail]." | B-roll of the problem |
| Product (7–15s) | "This is [product]. It [how it works in one line]." | Real product in hand / on table |
| Proof (15–21s) | "[Real proof: test result, guarantee, number of customers]." | Proof on screen |
| CTA (21–25s) | "[Offer]. Tap below to [action]." | Product + offer text |

## Template 2 — 3 reasons (30s)
- Hook: "3 reasons [audience] are switching to [product]."
- Reason 1: [benefit] + visual
- Reason 2: [benefit] + visual
- Reason 3: [objection answered] + visual
- CTA: "[Offer] — link below."

## Template 3 — Founder voice, AI presenter as host (30s)
- Hook: "Here's why [brand] made [product]."
- "Our founder [real reason]. We tested [real detail]."
- "So we made [product]: [key benefit]."
- "[Offer]. Try it."
> Present it as the brand's story ("our founder"), never as the AI presenter's own life.

## Template 4 — Comparison (25s)
- Hook: "[Alternative] vs [product] — same test."
- Show the test (real footage).
- "Here's the difference: [result]."
- CTA.

## Template 5 — Objection killer (20s)
- Hook: "'Will [product] work for [situation]?' — let's answer it."
- Answer with facts + policy.
- CTA: "[Guarantee]. Tap Shop now."

## Template 6 — How-to (30s)
- Hook: "How to [result] in [time] with [product]."
- Steps 1–3 with visuals.
- CTA.

---
# Variation worksheet
| Script | Hook A | Hook B | Hook C |
|---|---|---|---|
| T1 Problem→Solution | | | |
| T2 3 reasons | | | |
| T3 Founder | | | |

# Voice direction cheat sheet
- Pace: 160–170 wpm. Pause after the hook.
- Emphasis on the benefit word, not the brand name.
- Smile in the voice on the CTA.
"""

STORYBOARD = """
# Storyboard templates
Plan every ad in 6 frames before generating anything. Saves credits and edits.

## 6-frame storyboard (20–30s)
| Frame | Time | Shot | Line / text | Source (AI / real) |
|---|---|---|---|---|
| 1 | 0–2s | Presenter close-up | Hook | AI presenter |
| 2 | 2–6s | Problem B-roll | Problem line | AI B-roll |
| 3 | 6–12s | Product reveal | Product line | Real product |
| 4 | 12–18s | Product in use | Benefit | Real / AI |
| 5 | 18–23s | Proof | Proof text | Screen graphic |
| 6 | 23–28s | Offer + CTA | CTA | Presenter + offer card |

## Shot list checklist
[ ] Vertical 9:16 safe zones respected (keep text away from top 14% and bottom 20%)
[ ] Captions on every line
[ ] Product visible by second 6
[ ] Brand/logo appears at least once, ideally on the product itself
[ ] Last frame works as a static image (for thumbnails)

## Blank storyboards
| Frame | Time | Shot | Line / text | Source |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |
| 6 | | | | |

---
| Frame | Time | Shot | Line / text | Source |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |
| 6 | | | | |

## Editing recipe (CapCut / Premiere)
1. Lay presenter track, cut every pause.
2. Drop B-roll over every sentence that describes something visual.
3. Auto-captions → fix errors → bold the keyword per line.
4. Music at −20 dB under voice.
5. Export 1080×1920 and 1080×1350.
"""

CLIENT_KIT = """
# AI UGC client service kit
For freelancers and agencies selling AI UGC-style ads. Prices below are **example structures**, not market guarantees — set yours from your costs and results.

## Packages (example)
| Package | Includes | Example price |
|---|---|---|
| Starter test | 3 angles × 2 hooks = 6 ads, 2 formats, copy | $[600–900] |
| Growth | 12 ads/month, testing report, iterations | $[1,500–2,500]/month |
| Localisation | Winner ads in 3 extra languages | $[x] per ad |

## Proposal template
**Project:** AI UGC-style video ads for [brand]
**Goal:** Find 2–3 winning angles for [product] on Meta within [30] days.
**Scope:**
- Research: review mining, competitor ad library audit, angle matrix
- Production: [6] ads (9:16 + 4:5), captions, 3 primary texts + 3 headlines each
- Reporting: hook rate, hold rate, CTR, CPA per ad, recommendations
**Timeline:** research [3] days → first drafts [5] days → revisions [2] days
**Revisions:** [2] rounds per batch
**Client provides:** product samples or footage, brand guidelines, ad account access, offer details
**Compliance:** AI presenters are not presented as real customers; all claims supplied or approved by the client.
**Investment:** $[x], 50% to start, 50% on delivery.

## Discovery call questions
1. What does a customer usually say right before buying?
2. What are the top 3 reasons people return or don't buy?
3. Which ads have worked before — and why do you think so?
4. Target CPA / ROAS?
5. Any claims we are not allowed to make?
6. Which markets/languages?

## Delivery checklist
- Files named: Brand_Angle_Hook_Format_v1.mp4
- Copy doc with 3 texts + 3 headlines per ad
- Testing plan (budget, structure, kill rules)
- Source prompts saved for future variations

## Pricing calculator (fill in)
| Item | Hours | Your rate | Cost |
|---|---|---|---|
| Research | | | |
| Scripts | | | |
| Production & tools | | | |
| Editing | | | |
| Reporting | | | |
| **Total** | | | |
Add 20–30% buffer for revisions.
"""

PRODUCTS = [
    dict(id=1, slug="ai-ugc-ads-masterclass", name="AI UGC Ads Masterclass", cat="course", fmt="pdf", price=49, mrp=99, badge="Start here",
         tagline="7 modules from research to scaling winning AI UGC ads.",
         desc="The core course workbook: what AI UGC ads are, angle research, hooks and scripts, producing with AI tools, launching on Meta, reading results and scaling — each module with an action step.",
         outcomes=["Produce your first 6 AI UGC ads", "Launch a clean Meta test", "Know what to kill, iterate or scale"],
         includes=["7 modules + action steps", "AI production workflow table", "Uncanny-valley checklist", "Benchmark table"], content=MASTERCLASS),
    dict(id=2, slug="ugc-hook-library", name="50-Hook Library", cat="scripts", fmt="pdf", price=19, mrp=39, badge="Bestseller",
         tagline="50 proven hook structures in 8 types — swap the brackets.",
         desc="Problem callouts, curiosity, contrarian, demos, listicles, honest offers, authority and pattern interrupts — written so AI presenters stay honest.",
         outcomes=["Never start from a blank page", "Test 3 hooks per body script", "Stay compliant with AI presenters"],
         includes=["50 hooks", "8 hook types", "Honesty rewrite rules"], content=HOOKS),
    dict(id=3, slug="ugc-script-templates", name="UGC Script Templates", cat="scripts", fmt="docx", price=24, mrp=49,
         tagline="6 editable 20–35s scripts with beats, lines and visuals.",
         desc="Editable Word/Docs file: problem-solution, 3 reasons, founder story, comparison, objection killer and how-to scripts, plus a variation worksheet and voice direction.",
         outcomes=["Write a script in 10 minutes", "Make 9 variations from 3 scripts", "Direct AI voices properly"],
         includes=["6 script templates", "Variation worksheet", "Voice direction cheat sheet"], content=None),
    dict(id=4, slug="ai-video-prompt-pack", name="AI Video & Image Prompt Pack", cat="production", fmt="pdf", price=29, mrp=59, badge="AI",
         tagline="B-roll, presenter and thumbnail prompts that look like phone footage.",
         desc="Prompt structure, 20 B-roll prompts, AI actor direction, image prompts for statics and thumbnails, plus fixes for common AI glitches.",
         outcomes=["Natural, phone-style B-roll", "Better AI presenter takes", "Fewer wasted credits"],
         includes=["Prompt formula", "20 B-roll prompts", "Presenter direction", "Negative prompts & fixes"], content=PROMPTS),
    dict(id=5, slug="storyboard-templates", name="Storyboard Templates", cat="production", fmt="docx", price=19, mrp=39,
         tagline="Plan every ad in 6 frames before you generate anything.",
         desc="Editable 6-frame storyboard, shot-list checklist with 9:16 safe zones, blank boards and an editing recipe for CapCut/Premiere.",
         outcomes=["Fewer re-generations", "Product on screen by second 6", "Consistent edits"],
         includes=["6-frame template", "Shot-list checklist", "Blank boards", "Editing recipe"], content=None),
    dict(id=6, slug="creative-testing-tracker", name="Creative Testing Tracker", cat="testing", fmt="xlsx", price=29, mrp=59, badge="Popular",
         tagline="Hook rate, hold rate, CTR, CPA, ROAS — and a verdict per ad.",
         desc="Spreadsheet where you paste Ads Manager numbers; it calculates hook rate, hold rate, CTR, CPA and ROAS and labels each ad KILL / WAIT / NEW HOOK / ITERATE / SCALE against your target CPA.",
         outcomes=["Decide in minutes, not hours", "Spot weak hooks vs weak bodies", "Consistent kill rules"],
         includes=["80-ad log", "Auto metrics", "Verdict formula", "Totals"], content=testing_tracker),
    dict(id=7, slug="ad-angle-matrix", name="Ad Angle Matrix", cat="testing", fmt="xlsx", price=19, mrp=39,
         tagline="5 angles × 3 awareness levels, scored and ranked.",
         desc="Plan angles before scripts: core message, hook idea, scores and automatic ranking — plus a review-mining sheet to collect real customer phrases.",
         outcomes=["Know which angle to test first", "Use real customer language", "Stop random creative"],
         includes=["Angle matrix with ranking", "Review-mining sheet"], content=angle_matrix),
    dict(id=8, slug="ugc-ad-brief-builder", name="UGC Ad Brief Builder", cat="production", fmt="xlsx", price=19, mrp=39,
         tagline="Fill 13 fields, get a copy-paste brief for editors or AI tools.",
         desc="A spreadsheet that assembles a full ad brief (product, buyer, angle, hook, proof, offer, CTA, length, word budget, presenter, must-avoid) into one block.",
         outcomes=["Clear briefs every time", "Correct script length", "Fewer revisions"],
         includes=["Brief form", "Auto-assembled brief", "Word-budget formula"], content=brief_builder),
    dict(id=9, slug="meta-ad-copy-swipe-file", name="Meta Ad Copy Swipe File", cat="scripts", fmt="pdf", price=19, mrp=39,
         tagline="8 primary-text formulas, headlines and CTA choices.",
         desc="Formulas for primary text and headlines, worked examples for a fictional brand, and the right CTA button for each goal — with policy-safe phrasing.",
         outcomes=["3 texts + 3 headlines per ad, fast", "Policy-safe wording", "Right CTA per goal"],
         includes=["8 primary-text formulas", "Headline formulas", "Worked examples", "CTA table"], content=SWIPE),
    dict(id=10, slug="ai-ugc-compliance-checklist", name="AI UGC Compliance Checklist", cat="course", fmt="pdf", price=19, mrp=39,
         tagline="Honesty, disclosure, rights and Meta policy hot spots.",
         desc="A practical pre-launch checklist so AI presenters are used honestly: no fake testimonials, correct AI labels, licences and consent, and common Meta policy traps.",
         outcomes=["Fewer rejections", "No fake-testimonial risk", "Clean rights & licences"],
         includes=["Honesty checks", "Disclosure checks", "Rights checks", "Rejection playbook"], content=COMPLIANCE),
    dict(id=11, slug="client-service-kit", name="AI UGC Client Service Kit", cat="testing", fmt="docx", price=39, mrp=79,
         tagline="Packages, proposal, discovery questions and delivery checklist.",
         desc="For freelancers and agencies: example package structures, an editable proposal, discovery-call questions, delivery checklist and a pricing worksheet.",
         outcomes=["Pitch AI UGC as a service", "Send a proposal today", "Deliver like an agency"],
         includes=["Package table", "Proposal template", "Discovery questions", "Pricing worksheet"], content=None),
    dict(id=12, slug="30-day-ai-ugc-sprint", name="30-Day AI UGC Sprint", cat="course", fmt="xlsx", price=19, mrp=39,
         tagline="A day-by-day plan from first research to a scaled winner.",
         desc="30 daily tasks with time estimates, auto dates and progress tracking — the course turned into a schedule.",
         outcomes=["Finish what you start", "Two test rounds in 30 days", "A documented case study"],
         includes=["30 tasks", "Auto dates", "Progress total"], content=sprint),
]

_DOCX = {"ugc-script-templates": ("UGC Script Templates", SCRIPTS), "storyboard-templates": ("Storyboard Templates", STORYBOARD),
         "client-service-kit": ("AI UGC Client Service Kit", CLIENT_KIT)}
for _p in PRODUCTS:
    if _p["slug"] in _DOCX:
        _t, _m = _DOCX[_p["slug"]]
        _p["content"] = (lambda t, m: lambda path, p, cfg: filegen.docx(path, cfg.BRAND, t, m))(_t, _m)

BUNDLE = dict(name="Castframe Studio Pass", tagline="The full course + all 11 tools. Everything you need to make, test and sell AI UGC ads.",
              price=129, mrp=sum(p["mrp"] for p in PRODUCTS))

SITE = dict(
    lang="en",
    bar="Studio Pass — all 12 for [[$129]]",
    kicker="AI UGC ads course + toolkit",
    h1=("UGC-style video ads,", "made with AI."),
    lead="A short course and 11 tools to research angles, write hooks, produce ads with AI presenters, test them on Meta and scale the winners — [[honestly]].",
    trust=["Instant download", "Works with any AI video tool", "Lifetime updates to v1"],
    hero_covers=["ai-ugc-ads-masterclass", "creative-testing-tracker", "ugc-hook-library"],
    how_title="From blank page to winning ad",
    steps=[("Learn the system", "Seven short modules with an action step each — no 10-hour videos."),
           ("Produce with templates", "Hooks, scripts, prompts, storyboards and briefs that plug into any AI tool."),
           ("Test & scale", "Paste your Meta numbers — the tracker tells you what to kill, iterate or scale.")],
    products_title="One course. Eleven tools.",
    products_sub="Filter by course, hooks & scripts, production or testing. Click any product to see what's inside.",
    bundle_points=["AI UGC Ads Masterclass", "All 11 tools (PDF, Sheets, Docs)", "Client Service Kit to sell it as a service", "Free updates to version 1"],
    faq_title="Questions",
    faq=[("Which AI tools do I need?", "Any AI avatar/video tool and one image tool. The templates are tool-agnostic — free trials are enough to start."),
         ("Do I need to show my face?", "No. That's the point — AI presenters and B-roll, with real product shots where trust matters."),
         ("Is this allowed on Meta?", "AI-generated ads are allowed, with labels where Meta requires them. The Compliance Checklist shows how to stay honest: AI presenters never pose as real customers."),
         ("Will this guarantee results?", "No. Nobody can honestly guarantee ad results. You get a proven process and tools; outcomes depend on your product, offer and testing."),
         ("What format are the files?", "PDF guides, Excel/Google Sheets with working formulas, and editable Word/Google Docs templates."),
         ("Refunds?", "If a file doesn't open or something's missing, email us and we'll fix it. Because files are delivered instantly, refunds are handled case by case.")],
    labels=dict(all="All", view="View", includes="What's inside", buy="Buy now", bundle_link="Get the Studio Pass", nav_products="Products",
                nav_how="How it works", nav_bundle="Studio Pass", cta1="Browse products", save="Save", one_time="One-time payment · instant download",
                buy_bundle="Get the Studio Pass"),
    og_banner="og-image",
)

POSTS = [
    dict(slug="launch", kind="hero", tag="NEW", head="UGC ads with [[AI actors]] — done right.", sub="A short course + 11 tools to make, test and scale AI UGC-style ads.",
         covers=["ai-ugc-ads-masterclass", "ugc-hook-library", "creative-testing-tracker"]),
    dict(slug="ai-vs-real", kind="compare", dark=False, head="AI UGC vs [[creator UGC]]", left="AI presenter", right="Real creator",
         rows=[("Many hooks in hours", "Real hands-on demos"), ("Easy localisation", "Authentic testimonials"), ("Low cost per variation", "Trust-heavy categories"), ("Must not fake reviews", "Needs usage rights")]),
    dict(slug="hook-types", kind="list", head="8 hook types that [[stop the scroll]]", size=80,
         rows=[("Problem callout", "Name the pain in 2 seconds"), ("Curiosity", "Open a loop"), ("Contrarian", "Challenge the obvious"), ("Demonstration", "Show, don't tell"),
               ("Pattern interrupt", "Break the feed rhythm")]),
    dict(slug="metrics", kind="quote", head="The only 3 numbers you [[read first]]", size=84,
         quote="Hook rate = 3-sec plays ÷ impressions\nHold rate = ThruPlays ÷ 3-sec plays\nCPA      = spend ÷ purchases",
         sub="The Creative Testing Tracker does it [[for you]].", covers=["creative-testing-tracker", "ad-angle-matrix"]),
    dict(slug="myth", kind="myth", dark=False, head="AI UGC [[myth]]", myth="AI actors can say they used the product", fact="Presenters present. Real proof comes from real data and real customers"),
    dict(slug="six-frames", kind="list", head="Plan every ad in [[6 frames]]", size=84,
         rows=[("Hook", "0–2s presenter"), ("Problem", "2–6s B-roll"), ("Product", "By second 6"), ("Proof", "Real data on screen"), ("Offer + CTA", "Last frame works as a thumbnail")]),
    dict(slug="tools-fan", kind="covers", head="Every tool in [[one place]]", covers=["ai-video-prompt-pack", "ugc-script-templates", "storyboard-templates"],
         sub="Prompts, scripts, storyboards, briefs, trackers."),
    dict(slug="service", kind="hero", tag="FOR FREELANCERS", head="Sell AI UGC as a [[service]].", sub="Packages, proposal, discovery questions and delivery checklist.",
         covers=["client-service-kit", "ugc-ad-brief-builder", "meta-ad-copy-swipe-file"]),
    dict(slug="studio-pass", kind="offer", tag="STUDIO PASS", head="All 12 for [[one]] price", sub="Course + 11 tools · instant download"),
]
CAPTIONS = [
    "AI UGC-style ads are everywhere on Meta right now — but most look fake and get skipped.\nCastframe is a short course + 11 tools to do it properly: angles, hooks, scripts, prompts, testing.\nLink in bio. #ugcads #aiads #metaads #performancemarketing",
    "AI presenter or real creator? Honest answer: both.\nUse AI for speed and variations; real creators for demos and testimonials.\nSave this for your next creative plan. #ugc #creativestrategy",
    "8 hook types that stop the scroll 👇 (we show 5 here — all 8 + 50 examples are in the Hook Library)\nWhich one do you use most? #adcreative #hooks",
    "Before you change budgets, read 3 numbers: hook rate, hold rate, CPA.\nWeak hook rate → new first 2 seconds. Weak hold → tighter middle.\n#facebookads #mediabuying",
    "The fastest way to get an AI ad rejected (or lose trust): let the AI actor claim they used the product.\nPresenters present. Proof comes from real data.\n#adcompliance #aiethics",
    "Storyboard first, generate second. 6 frames = fewer wasted credits and cleaner edits.\nTemplate in the Castframe toolkit. #videoediting #capcut",
    "Prompts, scripts, storyboards, briefs, trackers — every AI UGC tool in one place.\n#aitools #contentcreation",
    "Freelancers: AI UGC is a service brands are asking for.\nThe Client Service Kit gives you packages, a proposal and a delivery checklist.\n#freelancing #agencylife",
    "Studio Pass: the course + all 11 tools for $129 (value $609).\nInstant download. Works with any AI video tool.\n#castframe #ugcads",
]
POSTING_NOTE = ("Posting plan: Instagram + Facebook + LinkedIn. Post 1 on launch day, then one per day. Reels: turn each post into a 15-second talking-head or "
                "screen-recording reel. Stories daily with polls ('AI or real?'). Reply to every comment within the first hour.")

ADS = [
    dict(slug="masterclass", kind="product", product="ai-ugc-ads-masterclass", tag="COURSE", head="AI UGC ads, [[start to scale]]", cta="Start now"),
    dict(slug="studio-pass", kind="offer", tag="STUDIO PASS", head="Course + 11 tools. [[$129]].", sub="Make, test and sell AI UGC ads"),
    dict(slug="hooks", kind="product", product="ugc-hook-library", head="50 hooks. [[$19]].", cta="Get hooks"),
    dict(slug="tracker", kind="product", product="creative-testing-tracker", dark=False, head="Kill, iterate or [[scale]]?", cta="Get tracker"),
    dict(slug="no-face", kind="hero", tag="NO CAMERA NEEDED", head="Video ads without [[filming]] a thing.", sub="AI presenters + real product shots, the honest way.",
         covers=["ai-video-prompt-pack", "storyboard-templates", "ai-ugc-ads-masterclass"]),
    dict(slug="prompts", kind="product", product="ai-video-prompt-pack", head="B-roll that looks [[real]]", cta="Get prompts"),
    dict(slug="freelancers", kind="product", product="client-service-kit", dark=False, head="Sell AI UGC to [[clients]]", cta="Get the kit"),
    dict(slug="why-ads-fail", kind="list", head="Why AI ads [[flop]]", size=90,
         rows=[("Uncanny presenter", "Uncanny checklist"), ("Weak first 2 seconds", "50-hook library"), ("No testing system", "Testing tracker")],
         covers=["ugc-hook-library", "creative-testing-tracker", "ai-ugc-compliance-checklist"]),
    dict(slug="scripts", kind="product", product="ugc-script-templates", head="Scripts in [[10 minutes]]", cta="Get scripts"),
]
AD_COPY = [
    ("Learn to make UGC-style video ads with AI — research, hooks, production, Meta testing and scaling. 7 short modules.", "AI UGC Ads Masterclass — $49", "Learn more"),
    ("The full AI UGC system: course + 11 tools (hooks, scripts, prompts, trackers, client kit). Instant download.", "Studio Pass — all 12 for $129", "Shop now"),
    ("Stuck on the first 2 seconds? 50 hook structures in 8 types, written for AI presenters.", "50-Hook Library — $19", "Shop now"),
    ("Paste your Ads Manager numbers. Get hook rate, hold rate, CPA, ROAS and a verdict per ad.", "Creative Testing Tracker", "Shop now"),
    ("No camera, no creators, no studio. AI presenters + real product shots — and a process to test them.", "Make video ads without filming", "Learn more"),
    ("20 B-roll prompts, presenter direction and glitch fixes for any AI video tool.", "AI Video & Image Prompt Pack", "Shop now"),
    ("Brands want AI UGC. Packages, proposal, discovery questions and delivery checklist — ready to send.", "AI UGC Client Service Kit", "Shop now"),
    ("Most AI ads flop for 3 reasons: uncanny presenters, weak hooks, no testing. Fix all three.", "Fix your AI ads", "Learn more"),
    ("6 editable 20–35s script templates with beats, lines and visuals.", "UGC Script Templates — $24", "Shop now"),
]
AD_NOTE = ("Campaign: Sales (website), Advantage+ audience, US/UK/CA/AU + English-speaking markets. Start $30–60/day with ads 01, 02, 05 and 08. "
           "Interests are optional; if used: performance marketing, Facebook Ads, e-commerce, freelancing, content creation. "
           "These ads are themselves static product ads — once live, turn the best into AI UGC videos with the kit. No income claims.")

RESEARCH_SUMMARY = ("**Why this niche:** advertisers are moving AI-generated, UGC-style video ads with avatars and voiceovers from testing into real use, and Meta itself is adding "
                    "avatar/voice UGC-style generation tools (eMarketer; Social Media Examiner; trends.vc). Marketers want a reliable process and honest guardrails — "
                    "Castframe sells exactly that: a short course plus the working tools.")
LAUNCH_LOCAL = ""
LAUNCH_INTL = """1. **Checkout** — create the 12 products + Studio Pass on Gumroad, Lemon Squeezy or Payhip; upload the files from `01-Products`.
2. **Links** — in `02-Website/index.html` replace each `#buy-<slug>` with the product's checkout URL (search for `#buy-`), and `#buy-all-access` with the Studio Pass link.
3. **Host** — drag `02-Website` onto app.netlify.com/drop (free) or Vercel; connect castframe.studio (or your chosen domain).
4. **Socials** — Instagram, Facebook, LinkedIn: profile picture + banners from `03-Logo-and-Banners`, then post the 9 posts with captions.
5. **Ads** — start with ads 01, 02, 05, 08 (see `Ad-Copy.pdf`), $30–60/day, Sales objective with the Meta pixel on the checkout.
6. **Email** — collect buyers' emails (the checkout does this) and send a 3-email onboarding: welcome, Module 1 action step, Studio Pass upgrade."""
OPEN_ITEMS = ("- Name check was a web search (no conflict found for 'Castframe'); run a trademark search (USPTO/EUIPO) before heavy spend.\n"
              "- Domain castframe.studio and handles not purchased — check availability; support email is a placeholder.\n"
              "- Checkout links are placeholders (`#buy-<slug>`).\n"
              "- Market evidence comes from industry articles, many from tool vendors — directional, not sales data.")
