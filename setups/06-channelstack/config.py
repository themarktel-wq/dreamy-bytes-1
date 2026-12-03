"""Setup 06 — Channelstack (International): faceless YouTube with AI — course + toolkit (YPP-safe)."""
import filegen

BRAND = dict(
    name="Channelstack", wordmark="channelstack", domain="channelstack.io", market="intl",
    tagline="Build a faceless YouTube channel with AI — the original way",
    promise="A course and toolkit for building faceless YouTube channels with AI that stay monetisable: niche scoring, scripts, prompts, production, titles, thumbnails, analytics and YouTube's originality rules.",
    name_story="'Channel' + 'stack' — the full stack of systems behind a channel. Reads like a creator-tech brand and works as a .io domain.",
    primary="#E11D48", accent="#0EA5E9", highlight="#FACC15", ink="#0B0B12", paper="#F8F7F4", soft="#FFE4EA",
    display_font="Space Grotesk", whatsapp="", handle="@channelstack",
    support="Questions? Email hello@channelstack.io — replies within one business day.",
    license_note="Single-user licence. Use for your own channels and client channels; do not resell or share the files.",
    contact_line="hello@channelstack.io",
    banner_line="Faceless YouTube with [[AI]], built to last",
    banner_sub="Course + 11 tools · niches · scripts · prompts · analytics",
    banners={"x-linkedin-header": (1500, 500), "facebook-cover": (1640, 624), "youtube-banner": (2560, 1440), "og-image": (1200, 630), "instagram-square": (1080, 1080)},
)

CATEGORIES = {"course": "Course", "plan": "Plan & Niche", "create": "Script & Produce", "grow": "Grow & Monetise"}
CAT_STYLE = {"course": ("#0B0B12", "#FFFFFF", "#FACC15"), "plan": ("#0EA5E9", "#FFFFFF", "#0B0B12"),
             "create": ("#E11D48", "#FFFFFF", "#FACC15"), "grow": ("#F8F7F4", "#0B0B12", "#E11D48")}

COURSE = """
# How this course works
Eight short modules. Each ends with an **action step**. By the end you will have a scored niche, a branded channel, a production system and your first 10 videos planned — made with AI, but with **your own research, angle and judgement** in every video.

> The one rule of this course: AI does the heavy lifting, **you** add the value. YouTube's monetisation rules target mass-produced, repetitive, template-style videos. Channels that add original insight, research and editing are the ones that last.

## Module 1 — What "faceless with AI" really means
A faceless channel is one where the creator never appears on camera: voiceover + visuals (stock, screen recordings, animation, AI images/video, charts, maps).
- **AI is the assistant:** research summaries, outlines, script drafts, voice, B-roll, thumbnails, titles.
- **You are the editor-in-chief:** topic choice, fact-checking, angle, personal opinion, structure, final edit.
- **What gets demonetised:** near-identical videos at scale, reading other people's content, slideshows with robot voice and no commentary, misleading AI personas of real people.

**Action:** Write one sentence: "My channel helps [viewer] understand/do [topic] better than other channels because [your edge]."

## Module 2 — Pick a niche with the Niche Scorecard
Score 5–10 niche ideas on: **viewer demand, competition gap, ad value (RPM potential), AI suitability, originality room, your interest**.
- Good faceless niches usually explain, compare, teach or tell true stories: personal finance explainers, history, science, software tutorials, geography, business case studies, product comparisons.
- Avoid niches built only on reuploads, compilations, celebrity gossip or "AI reads Reddit" formats — they are the first to lose monetisation.
- RPM varies hugely by niche, audience country and season. Treat any RPM figure as a rough guess until you have your own data.

**Action:** Fill the **Niche Finder Scorecard** with at least 6 ideas and pick the top scorer.

## Module 3 — Set up the channel
Name, handle, logo, banner, About section, 3 starter playlists, upload defaults (description template, tags, category). Use the **Channel Launch Kit**.

**Action:** Publish a complete, branded channel page before your first video.

## Module 4 — Research and script with AI
Workflow per video (about 90 minutes once practised):
1. **Research** (20 min): AI summarises 3–5 real sources you choose. You verify facts and note one thing others miss.
2. **Outline** (10 min): hook → promise → 3–5 sections → payoff → next-video link.
3. **Draft** (15 min): AI drafts from your outline using the **Prompt Pack**.
4. **Rewrite** (30 min): add your opinion, examples, jokes, transitions. Read aloud. Cut 20%.
5. **Fact-check** (15 min): every number has a source in your notes.

Scripts run at roughly 140–160 words per minute of video. A 10-minute video ≈ 1,500 words.

**Action:** Write your first script with the **Script Templates**.

## Module 5 — Produce: voice, visuals, edit
| Step | Tool type | Tip |
|---|---|---|
| Voice | Your own voice, or an AI voice tool (e.g. ElevenLabs) | Natural pace, pauses after key points; check pronunciation |
| Visuals | Stock, screen recordings, charts, maps, AI images/video (e.g. Midjourney, Veo, Runway, Kling) | Change visuals every 3–6 s; show what you say |
| Edit | CapCut, DaVinci Resolve, Premiere, Descript | Captions, sound design, zooms, chapter titles |
| Music | YouTube Audio Library or licensed libraries | Low under voice; no unlicensed tracks |

Use the **Voice & Edit Playbook** for settings and a retention checklist.

**Action:** Produce video 1 and run the **Originality & Policy Checklist** before upload.

## Module 6 — Titles, thumbnails, SEO
- Title and thumbnail are one idea: the thumbnail shows it, the title says it — they shouldn't repeat each other.
- Use the **Title & Thumbnail Lab**: 60 title formulas and thumbnail rules.
- Description: 2 strong lines first, chapters, sources, links. Use the **SEO & Description Templates**.

**Action:** Make 3 title options and 2 thumbnails for video 1; choose with YouTube's built-in test & compare where available.

## Module 7 — Publish, read analytics, improve
Log each video in the **Channel Analytics Tracker**: impressions, CTR, views, average view duration, average % viewed, subscribers gained, revenue.
- **Low CTR** → title/thumbnail problem.
- **Good CTR, low average % viewed** → the first 30 seconds or the pacing.
- **Both good, few impressions** → topic demand; pick bigger topics in the niche.

**Action:** Review every video at 48 hours and at 28 days.

## Module 8 — Consistency and monetisation
- Pipeline: always have 3 videos in progress. Use the **Content Pipeline** sheet.
- YouTube Partner Program eligibility thresholds (subscribers + watch hours or Shorts views) are set by YouTube and change — check the official page.
- Income beyond ads: affiliate links relevant to the topic, digital products, sponsorships. Disclose paid promotions.
- Follow the **90-Day Channel Sprint** to keep momentum.

---
# Honest expectations
- Most channels take many months and dozens of videos before meaningful growth. This course gives you a process, not a promise.
- Results depend on niche, quality, consistency and luck. We make **no income claims**.
"""

PROMPTS = """
# AI Prompt Pack for YouTube
Works with ChatGPT, Claude, Gemini and similar tools. Replace [brackets]. Always paste **your own sources** — never ask AI for facts without checking them.

## 1. Topic research (6 prompts)
1. "I run a YouTube channel about [niche] for [viewer]. List 30 video topics viewers actively search for. For each: the question behind it, why it's interesting, and how competitive it likely is (low/medium/high). Mark the 10 best for a small channel."
2. "Here are the titles of the 20 most-viewed videos in my niche: [paste]. Group them into topic clusters and tell me which clusters are under-served."
3. "Turn this topic into 5 different angles: beginner, myth-busting, comparison, story, and 'what nobody tells you'. Topic: [topic]."
4. "Summarise these sources for a video script. Keep every number with its source. Flag anything the sources disagree on: [paste sources]."
5. "What are the 5 most common misconceptions about [topic]? Explain each in one sentence, and how I could verify it."
6. "Give me 10 questions a curious viewer would still have after watching a typical video on [topic]."

## 2. Outline and hook (5 prompts)
7. "Write 10 hooks (first 15 seconds) for a video titled '[title]'. Use: a surprising fact, a question, a bold claim I can prove, a story opening, and a stakes statement. No clickbait I can't pay off."
8. "Outline a [length]-minute video on [topic]: hook, promise, 4 sections with a mini-payoff each, final payoff, and a link to my next video on [next topic]."
9. "Where in this outline would viewers likely drop off? Suggest an open loop for each section: [paste outline]."
10. "Rewrite this intro so the promise is clear within 10 seconds: [paste]."
11. "Suggest 3 pattern interrupts (visual or story) for minutes 2, 5 and 8 of this outline."

## 3. Script drafting and rewriting (6 prompts)
12. "Using ONLY my outline and research notes below, draft a script at about [words] words, conversational, short sentences, second person. Add [VISUAL: ...] notes. Do not invent facts. [paste]"
13. "Rewrite this script to sound like a smart friend explaining, not a textbook. Keep facts identical: [paste]."
14. "Cut this script by 20% without losing any key point: [paste]."
15. "Add 3 places where I should give my own opinion or experience — mark them [YOUR TAKE] with a suggested question to answer."
16. "Check this script for claims that need a source. List them with the exact sentence: [paste]."
17. "Write chapter titles (under 40 characters) for this script: [paste]."

## 4. Visuals and B-roll (5 prompts)
18. "For each paragraph of this script, suggest a visual: stock search terms, chart idea, map, screen recording or AI image prompt: [paste]."
19. AI image: "Editorial illustration of [scene], [style: flat vector / 3D clay / cinematic photo], [colour palette], 16:9, no text, clean background for overlays."
20. AI video: "Slow cinematic push-in on [subject], [lighting], [mood], 5 seconds, 16:9, realistic, no people's faces in close-up."
21. Chart: "Turn this data into a simple bar/line chart description with title, axis labels and the one insight to highlight: [data]."
22. Map: "List the locations, order and labels for an animated map sequence explaining [event]."

## 5. Titles and thumbnails (5 prompts)
23. "Give me 20 titles under 60 characters for a video about [topic] for [viewer]. Mix curiosity, benefit, number and contrast. Flag any that overpromise."
24. "Score these titles 1–10 for clarity and curiosity, and explain the top 3: [paste]."
25. "Suggest 5 thumbnail concepts: main object, 0–4 words of text, emotion, colour contrast. The thumbnail must not repeat the title."
26. AI thumbnail background: "Bold, high-contrast image of [object], [colour] background, dramatic lighting, lots of empty space on the left for text, 16:9."
27. "Write a description: 2 hook lines, a 3-sentence summary, chapters from this script, and a sources section."

## 6. Repurposing (3 prompts)
28. "Pick the 3 most interesting 30–45-second moments from this script for Shorts. Rewrite each with a 2-second hook and a loop ending."
29. "Turn this script into a community post with a poll."
30. "Write a 150-word newsletter summary with one link back to the video."

---
# Guardrails
- Never let AI invent statistics, quotes or sources.
- Never generate a realistic AI version of a real person for your video.
- Label realistic synthetic content when YouTube's upload flow asks for it.
"""

TITLES = """
# Title & Thumbnail Lab
The thumbnail stops the scroll; the title confirms the click. Together they make one promise — and the video must keep it.

## 60 title formulas
### Curiosity (10)
1. Why [thing] Is [unexpected adjective]
2. The [Topic] Nobody Talks About
3. What Really Happened to [thing]
4. The Strange Reason [fact]
5. [Thing] Isn't What You Think
6. How [thing] Actually Works
7. The Hidden Cost of [thing]
8. Where Did [thing] Go?
9. The [Adjective] Truth About [topic]
10. Why Nobody [does thing] Anymore

### Number & list (10)
11. [N] [Topic] Mistakes Beginners Make
12. [N] [Things] That Changed [field]
13. I Ranked Every [thing] From Worst to Best
14. [N] Signs You [situation]
15. [N] Rules of [topic] (Explained Simply)
16. The [N] Best [things] for [goal] in [year]
17. [N] Facts About [topic] That Sound Fake
18. [N] [things] Ranked by [metric]
19. Every [category] Explained in [N] Minutes
20. [N] Ways to [goal] Without [pain]

### Contrast & comparison (10)
21. [A] vs [B]: Which Is Actually Better?
22. Cheap vs Expensive [thing]
23. [Old way] Is Dead. Do This Instead
24. Why [A] Beat [B]
25. [Thing] in [year 1] vs [year 2]
26. Rich vs Poor [habit]
27. Beginner vs Expert [skill]
28. What [amount] Gets You in [place]
29. [Country A] vs [Country B]: [topic]
30. The Best and Worst [things] of [year]

### Story (10)
31. How [person/company] Went From [A] to [B]
32. The Rise and Fall of [thing]
33. The Day [event] Changed [field]
34. How One [small thing] Caused [big thing]
35. The Man/Woman Who [unusual action]
36. Inside the [failure] That Cost [amount]
37. The Untold Story of [thing]
38. How [thing] Took Over the World
39. The Mistake That Ended [company]
40. [Event] Explained: What Really Happened

### Benefit & how-to (10)
41. How to [result] (Even if [obstacle])
42. The Easiest Way to [result]
43. [Skill] for Complete Beginners
44. Do This Before You [action]
45. Stop [mistake]. Do This Instead
46. How I Would [goal] If I Started Today
47. The Only [thing] Guide You Need
48. [Result] in [time]: Step by Step
49. Make [thing] Simple With This [method]
50. Everything You Need to Know About [topic]

### Stakes & question (10)
51. Is [thing] Worth It in [year]?
52. Should You [action]?
53. What Happens If [scenario]?
54. Can You Really [claim]?
55. Why Is [thing] So Expensive?
56. Is [popular thing] a Scam? (honest look)
57. What If [thing] Disappeared?
58. Why Are [people] [doing thing]?
59. How Long Can [thing] Last?
60. Who Actually [does thing]?

## Thumbnail rules
| Rule | Why |
|---|---|
| One focal object, big | Thumbnails are viewed at phone size |
| 0–4 words, not the title | Text adds information, it doesn't repeat |
| Strong contrast (light vs dark, complementary colours) | Stands out against the white/dark feed |
| Show the result, the conflict or the mystery | Gives the viewer a reason to click |
| Consistent style across the channel | Returning viewers recognise you |
| Check at 160 × 90 px | If you can't read it small, it fails |

## Thumbnail checklist
[ ] Readable at small size
[ ] Text ≤ 4 words, different from the title
[ ] No misleading imagery the video doesn't deliver
[ ] No realistic AI faces of real people
[ ] Tested against 2 alternatives where possible
"""

VOICE_EDIT = """
# Voice & Edit Playbook

## Voice
- **Your own voice** builds the most trust and is the strongest originality signal. A USB mic in a quiet, soft room is enough.
- **AI voice:** pick one voice and keep it consistent. Adjust stability and speed; add pauses with punctuation. Check names and numbers are pronounced correctly.
- Record or generate in sections (one per script section) so fixes are easy.

### Voice checklist
[ ] Pace about 140–160 words per minute
[ ] Pauses after key points
[ ] Pronunciation of names, places, numbers checked
[ ] Levels around -14 LUFS for the final mix, no clipping
[ ] Music 18–24 dB under voice

## Visual pacing
- Change what's on screen every 3–6 seconds.
- Show exactly what the voice says (a number → the number on screen).
- Mix sources: stock, screen recordings, charts, maps, AI images, AI video, text animations.
- Avoid using the same AI image style for 10 minutes — vary shot types.

## Edit recipe (any editor)
1. Lay the full voice track.
2. Cut silences and mistakes.
3. A-roll visuals per sentence.
4. Add zooms/pans on still images (5–10% movement).
5. On-screen text for key numbers and terms.
6. Sound design: whooshes on transitions, subtle risers before reveals.
7. Captions (styled, 2 lines max).
8. Chapter title cards.
9. End screen: 1 video + subscribe, last 20 seconds.
10. Export 1080p or 4K, 16:9; Shorts 1080 × 1920.

## Retention checklist
[ ] The promise is clear in 10 seconds
[ ] No long intro or logo sting
[ ] An open loop in each section
[ ] A pattern interrupt every 60–90 seconds
[ ] The payoff delivers what the title promised
[ ] End screen points to a related video

## Licensing
| Asset | Safe source |
|---|---|
| Music | YouTube Audio Library, licensed libraries |
| Stock | Licensed stock sites; keep receipts/licences |
| AI images/video | Check the tool's commercial-use terms |
| Others' clips | Only with permission or a strong, transformative fair-use case — get advice if unsure |
"""

POLICY = """
# Originality & Policy Checklist (YPP-safe)
YouTube's Partner Program rules target **inauthentic content**: mass-produced, repetitive or template-based videos with little variation, and some uses of AI personas. Faceless and AI-assisted channels can be monetised — when every video adds real value. Rules change; read YouTube's official monetisation policies before you apply and every few months.

## Before every upload
### Originality
[ ] The video has a clear angle, opinion or analysis that's mine
[ ] Research is from multiple sources, checked by me
[ ] It isn't the same template with only words swapped from my last videos
[ ] Visuals are varied and match the narration
[ ] If AI drafted the script, I rewrote it in my own voice

### AI use
[ ] No realistic AI person presented as a real person
[ ] Realistic synthetic or altered content labelled where YouTube's upload flow asks
[ ] AI voice is consistent and clearly a narrator, not impersonating anyone
[ ] AI tools' commercial-use terms allow this use

### Rights
[ ] Music licensed or from YouTube Audio Library
[ ] Stock footage licensed
[ ] No reuploaded clips from others without permission
[ ] Sources credited in the description

### Accuracy & trust
[ ] Every statistic has a source in my notes
[ ] Title and thumbnail match what the video delivers
[ ] Paid promotions disclosed with YouTube's paid-promotion setting
[ ] Health, finance or legal topics include a "not advice" note and careful wording

## Red flags — fix before uploading
| Red flag | Fix |
|---|---|
| 5+ videos with identical structure and visuals | Change format, add analysis segments |
| Script mostly reads someone else's article | Synthesise multiple sources, add your take |
| Robot voice over a slideshow of stills | Better voice, motion, charts, edits |
| Compilation of others' clips | Original visuals or licensed clips with commentary |
| Clickbait the video never pays off | Rewrite title/thumbnail to match |

## If monetisation is rejected
1. Read the reason in YouTube Studio.
2. Review your 10 most recent videos against this checklist.
3. Remove or privatise the weakest, improve the format.
4. Re-apply after the waiting period YouTube states.
"""

SCRIPTS = """
# Script Templates
Six formats. Each shows the beats, rough timing for a 10-minute video and example lines. [VISUAL] notes tell your editor what's on screen.

## 1. The Explainer
| Beat | Time | Purpose |
|---|---|---|
| Hook | 0:00–0:15 | Surprising fact or question |
| Promise | 0:15–0:30 | What they'll understand by the end |
| Context | 0:30–2:00 | Why this matters now |
| 3 key ideas | 2:00–8:00 | One section each, with a mini-payoff |
| Payoff | 8:00–9:30 | The full picture, your take |
| Next video | 9:30–10:00 | Link a related video |

Example hook: "Every time you tap your card, about [X] cents disappear. Here's where they go." [VISUAL: card tap, coins flying]

## 2. The Ranked List
Hook → criteria → items from #N to #1 (best last) → honourable mentions → your pick.
Tip: give each item a "why it's here" line and one surprising fact.

## 3. The True Story
Cold open on the most dramatic moment → rewind → rising action in 3 acts → turning point → outcome → lesson.
Tip: name sources on screen; tell the story, not the Wikipedia page.

## 4. The Comparison
"[A] vs [B]" → how we compare (3–5 criteria) → round by round → the verdict depends on → who should pick which.

## 5. The Tutorial
Result first (show it) → what you need → steps with screen recordings → common mistakes → recap.

## 6. The Myth-buster
Myth → why people believe it → evidence → what's actually true → how to use that.

---
# Script worksheet
| Field | Your notes |
|---|---|
| Working title | |
| Viewer | |
| Promise (one sentence) | |
| Hook (15 seconds) | |
| Section 1 | |
| Section 2 | |
| Section 3 | |
| My take / opinion | |
| Sources | |
| Next video to link | |

# Word budget
| Length | Words (approx.) |
|---|---|
| Short (45 s) | 110–130 |
| 5 min | 700–800 |
| 8 min | 1,150–1,250 |
| 10 min | 1,450–1,600 |
| 15 min | 2,200–2,400 |
"""

SEO = """
# SEO & Description Templates

## Description template
**Line 1–2 (visible above "more"):** [Restate the promise in a fresh way. Include the main keyword naturally.]

In this video: [3-sentence summary].

**Chapters**
0:00 [Hook]
0:30 [Section 1]
3:10 [Section 2]
6:20 [Section 3]
9:10 [Payoff]

**Sources**
- [Source 1 + link]
- [Source 2 + link]

**Watch next:** [related video link]

[Affiliate disclosure, if any: "Some links are affiliate links; I may earn a commission at no extra cost to you."]

## Tags & keywords
- Main keyword in title, first description line and spoken in the first 30 seconds.
- 5–10 tags: exact topic, variations, channel name. Tags matter little — don't spend more than a minute.

## Pinned comment template
"Quick summary: [one line]. What should I cover next — [option A] or [option B]?"

## Community post templates
1. Poll: "Next video: [A] / [B] / [C]?"
2. Behind the scenes: "This one took [N] sources to get right. The most surprising thing I found: [fact]."
3. Teaser: "Tomorrow: [title]. One clue: [image]."

## Playlists
| Playlist | Contains |
|---|---|
| Start here | Your 5 best videos for new viewers |
| [Topic cluster 1] | All videos in that cluster |
| [Topic cluster 2] | |
| Shorts | Best Shorts |

## End screen plan
- Element 1: "Best for viewer" video (YouTube picks) or a specific related video.
- Element 2: Subscribe.
- Last 20 seconds of narration should point to the next video, not say goodbye.
"""

LAUNCH_KIT = """
# Channel Launch Kit

## Name & handle
| Test | Yes/No |
|---|---|
| Easy to say and spell | |
| Tells the topic or the feeling | |
| Handle available on YouTube, Instagram, TikTok, X | |
| Domain available (optional) | |
| No trademark conflicts (search) | |

## Branding
- **Logo:** simple mark readable at 48 px; works in a circle.
- **Banner:** 2560 × 1440; keep text in the centre 1546 × 423 safe area.
- **Colours:** 2 brand colours + 1 accent for thumbnails.
- **Fonts:** one bold for thumbnails, one clean for overlays.

## About section template
"[Channel] explains [topic] for [viewer] — [what makes it different]. New videos every [day]. Business enquiries: [email]."

## Upload defaults (set once in YouTube Studio)
- Description template with sources & links sections
- Category, language, licence
- Comments: hold potentially inappropriate for review
- Altered/synthetic content: answer honestly per video

## First 10 videos plan
| # | Working title | Format | Cluster | Status |
|---|---|---|---|---|
| 1 | | Explainer | | |
| 2 | | Ranked list | | |
| 3 | | Story | | |
| 4 | | Comparison | | |
| 5 | | Explainer | | |
| 6 | | Myth-buster | | |
| 7 | | Story | | |
| 8 | | Tutorial | | |
| 9 | | Ranked list | | |
| 10 | | Explainer | | |

## Pre-launch checklist
[ ] Name, handle, logo, banner done
[ ] About + links filled
[ ] 3 playlists created
[ ] Upload defaults set
[ ] 3 videos ready before publishing the first
[ ] Posting schedule decided (e.g. 1 long video/week + 3 Shorts)
"""


def niche_scorecard(path, p, cfg):
    rows = [["Personal finance explainers", 5, 2, 5, 4, 4, 3],
            ["History stories", 4, 3, 3, 5, 4, 4],
            ["Software tutorials (no-code tools)", 4, 3, 4, 3, 4, 4],
            ["Geography & maps", 4, 3, 3, 5, 4, 3],
            ["Business case studies", 4, 3, 4, 4, 5, 4],
            ["Science explained", 4, 2, 3, 4, 4, 3]]
    filegen.xlsx(path, cfg.BRAND, "Niche Finder Scorecard", [
        dict(name="Scorecard", intro="Score each niche 1–5 (5 = best). Competition: 5 = easy (gap), 1 = crowded. Score weights demand, ad value and originality highest. Verdict: GO ≥ 75, MAYBE ≥ 60.",
             headers=["Niche idea", "Viewer demand", "Competition gap", "Ad value (RPM)", "AI suitability", "Originality room", "My interest", "Score /100", "Verdict", "Rank"],
             rows=[r + [None, None, None] for r in rows], fill_rows=14,
             formulas={"H": '=IF(A{r}="","",ROUND((B{r}*3+C{r}*2+D{r}*3+E{r}*2+F{r}*3+G{r}*2)/75*100,0))',
                       "I": '=IF(H{r}="","",IF(H{r}>=75,"GO",IF(H{r}>=60,"MAYBE","SKIP")))',
                       "J": '=IF(H{r}="","",RANK(H{r},$H$5:$H$24))'},
             highlight_rules={"I": ("equal", '"GO"', "D1FAE5")},
             widths=[34, 11, 12, 12, 11, 12, 10, 10, 9, 7]),
        dict(name="Competitor check", intro="For your top niche, list 10 channels. Note what they do well and the gap you can fill.",
             headers=["Channel", "Subscribers (approx.)", "Avg views (last 10)", "Upload frequency", "Format", "What they do well", "Gap I can fill"],
             rows=[], fill_rows=12, widths=[24, 14, 14, 14, 14, 34, 34]),
    ])


def pipeline(path, p, cfg):
    stages = ["Idea", "Research", "Script", "Voice", "Edit", "Thumbnail", "Scheduled", "Published"]
    rows = [["The hidden cost of tapping your card", "Explainer", "Money basics", "Published", "2026-12-01", "2026-12-08"],
            ["Every currency crisis explained", "Explainer", "Money history", "Edit", "2026-12-03", "2026-12-15"],
            ["Cheap vs expensive index funds", "Comparison", "Investing", "Script", "2026-12-05", "2026-12-22"],
            ["How one bank collapse changed rules", "Story", "Money history", "Research", "2026-12-06", "2026-12-29"]]
    filegen.xlsx(path, cfg.BRAND, "Content Pipeline", [
        dict(name="Pipeline", intro="One row per video. Update the stage as it moves. Days-left and status warnings calculate automatically.",
             headers=["Working title", "Format", "Cluster", "Stage", "Started", "Publish date", "Days left", "Progress", "Flag"],
             rows=[r + [None, None, None] for r in rows], fill_rows=40, date_cols=["E", "F"],
             formulas={"G": '=IF(F{r}="","",F{r}-TODAY())',
                       "H": '=IF(D{r}="","",TEXT((MATCH(D{r},Stages!$A$5:$A$12,0))/8,"0%"))',
                       "I": '=IF(OR(F{r}="",D{r}="Published"),"",IF(G{r}<0,"LATE",IF(AND(G{r}<=3,MATCH(D{r},Stages!$A$5:$A$12,0)<5),"AT RISK","")))'},
             dropdowns={"B": ["Explainer", "Ranked list", "Story", "Comparison", "Tutorial", "Myth-buster", "Short"], "D": stages},
             highlight_rules={"I": ("equal", '"LATE"', "F8D7DA")},
             widths=[38, 12, 16, 12, 12, 13, 10, 10, 10]),
        dict(name="Stages", intro="Pipeline stages in order (used by the Pipeline sheet).", headers=["Stage"], rows=[[x] for x in stages], widths=[20]),
        dict(name="Ideas bank", intro="Park every idea here. Score quickly; promote the best to the pipeline.",
             headers=["Idea", "Cluster", "Search demand 1-5", "My edge 1-5", "Score"], rows=[], fill_rows=60,
             formulas={"E": '=IF(A{r}="","",C{r}*D{r})'}, widths=[44, 16, 14, 12, 8]),
    ])


def analytics(path, p, cfg):
    rows = [["The hidden cost of tapping your card", "2026-12-08", 10.5, 42000, 2310, 3.6, 4.1, 38, 6.20],
            ["Every currency crisis explained", "2026-12-15", 14.0, 51000, 2040, 4.2, 4.0, 22, 7.80],
            ["Cheap vs expensive index funds", "2026-12-22", 9.0, 30000, 2400, 5.1, 3.0, 61, 9.10]]
    filegen.xlsx(path, cfg.BRAND, "Channel Analytics Tracker", [
        dict(name="Videos", intro="Copy numbers from YouTube Studio at 28 days. Average view duration in minutes (e.g. 4.1). The diagnosis tells you what to fix next. Example rows use made-up numbers.",
             headers=["Video", "Published", "Length (min)", "Impressions", "Views", "CTR %", "Avg view duration (min)", "Subs gained", "Revenue ($)",
                      "Avg % viewed", "RPM ($)", "Subs / 1k views", "Diagnosis"],
             rows=[r + [None, None, None, None] for r in rows], fill_rows=60, date_cols=["B"],
             formulas={"J": '=IFERROR(G{r}/C{r},"")', "K": '=IFERROR(I{r}/E{r}*1000,"")', "L": '=IFERROR(H{r}/E{r}*1000,"")',
                       "M": '=IF(A{r}="","",IF(F{r}<3,"Fix title/thumbnail",IF(J{r}<0.3,"Fix intro & pacing",IF(D{r}<5000,"Pick bigger topic","Make more like this"))))'},
             pct_cols=["J"], money_cols=["I", "K"], money_fmt='#,##0.00',
             highlight_rules={"M": ("equal", '"Make more like this"', "D1FAE5")},
             totals={"D": "sum", "E": "sum", "H": "sum", "I": "sum"},
             widths=[38, 12, 10, 12, 10, 8, 12, 10, 11, 10, 9, 10, 20]),
        dict(name="Monthly", intro="One row per month from YouTube Studio's overview.",
             headers=["Month", "Videos published", "Views", "Watch hours", "Subscribers (end)", "Revenue ($)", "Views per video"],
             rows=[["2026-12-01", 4, 123000, 8900, 1450, 0]], fill_rows=23, date_cols=["A"],
             formulas={"G": '=IFERROR(C{r}/B{r},"")'}, money_cols=["F"], money_fmt='#,##0.00', widths=[12, 14, 12, 12, 16, 12, 14]),
    ])


def sprint(path, p, cfg):
    plan = ["Fill niche scorecard (6 ideas)", "Competitor check: 10 channels", "Pick niche + channel promise", "Name, handle, logo", "Banner, About, playlists",
            "Ideas bank: 30 ideas", "Pick first 10 videos", "Research video 1", "Script video 1", "Voice video 1",
            "Edit video 1", "Thumbnail + titles video 1", "Originality checklist + upload", "Research + script video 2", "Produce video 2",
            "Publish video 2 + 3 Shorts", "48-hour review", "Video 3", "Video 4", "28-day review videos 1–2",
            "Improve format from data", "Videos 5–6", "Shorts batch (6)", "Videos 7–8", "Mid-sprint review",
            "Videos 9–10", "Community posts", "Analytics deep-dive", "Plan next 10 videos", "Document your system"]
    filegen.xlsx(path, cfg.BRAND, "90-Day Channel Sprint", [
        dict(name="Sprint", intro="30 milestones over 90 days (every 3 days). Set the start date in B5; dates follow. Mark done — progress updates.",
             headers=["#", "Target date", "Milestone", "Hours", "Done?", "Notes"],
             rows=[[i, "2026-12-07" if i == 1 else f"=B{3 + i}+3", t, 3 if i % 4 else 5, "No", ""] for i, t in enumerate(plan, 1)],
             date_cols=["B"], widths=[5, 13, 40, 8, 8, 30], dropdowns={"E": ["Yes", "No"]},
             totals={"D": "sum", "E": '=TEXT(COUNTIF(E{a}:E{b},"Yes")/30,"0%")&" done"'}),
    ])


PRODUCTS = [
    dict(id=1, slug="faceless-youtube-ai-course", name="Faceless YouTube with AI", cat="course", fmt="pdf", price=49, mrp=99, badge="Start here",
         tagline="8 modules from niche to monetisation — the original way.",
         desc="The core course: what faceless-with-AI really means, niche scoring, channel setup, AI research and scripting, production, titles and thumbnails, analytics and staying monetisable.",
         outcomes=["A scored niche and branded channel", "A 90-minute-per-video workflow", "Videos that pass YouTube's originality rules"],
         includes=["8 modules + action steps", "AI production workflow table", "Analytics diagnosis rules", "Honest expectations"], content=COURSE),
    dict(id=2, slug="niche-finder-scorecard", name="Niche Finder Scorecard", cat="plan", fmt="xlsx", price=24, mrp=49, badge="Popular",
         tagline="Score niche ideas on 6 factors and get GO / MAYBE / SKIP.",
         desc="Spreadsheet that weights demand, competition gap, ad value, AI suitability, originality room and interest into a score out of 100 with a verdict and rank — plus a competitor check sheet.",
         outcomes=["Pick a niche with data, not vibes", "Avoid demonetisation-prone niches", "Find the gap competitors leave"],
         includes=["Weighted scorecard", "Auto verdict + rank", "Competitor check sheet"], content=niche_scorecard),
    dict(id=3, slug="youtube-script-templates", name="Script Templates", cat="create", fmt="docx", price=24, mrp=49,
         tagline="6 proven video formats with beats, timing and word budgets.",
         desc="Editable templates for explainers, ranked lists, true stories, comparisons, tutorials and myth-busters, plus a script worksheet and a word-budget table.",
         outcomes=["Outline any video in 10 minutes", "Right length every time", "Formats that hold attention"],
         includes=["6 script formats", "Script worksheet", "Word-budget table"], content=None),
    dict(id=4, slug="youtube-ai-prompt-pack", name="AI Prompt Pack for YouTube", cat="create", fmt="pdf", price=29, mrp=59, badge="AI",
         tagline="30 prompts for research, scripts, visuals, titles and Shorts.",
         desc="Tested prompts for ChatGPT, Claude or Gemini across the whole workflow — with guardrails so AI never invents facts or fake people.",
         outcomes=["Research and draft 3× faster", "Better hooks and titles", "Repurpose every video into Shorts"],
         includes=["30 prompts in 6 stages", "AI image/video prompt formulas", "Guardrails"], content=PROMPTS),
    dict(id=5, slug="title-thumbnail-lab", name="Title & Thumbnail Lab", cat="grow", fmt="pdf", price=19, mrp=39, badge="Bestseller",
         tagline="60 title formulas + thumbnail rules that earn the click honestly.",
         desc="Title formulas in six types, thumbnail design rules, an AI background prompt and a pre-publish thumbnail checklist.",
         outcomes=["Higher CTR without clickbait", "Thumbnails readable on phones", "Consistent channel look"],
         includes=["60 title formulas", "Thumbnail rules table", "Thumbnail checklist"], content=TITLES),
    dict(id=6, slug="voice-edit-playbook", name="Voice & Edit Playbook", cat="create", fmt="pdf", price=19, mrp=39,
         tagline="Voice settings, visual pacing and a 10-step edit recipe.",
         desc="Own-voice and AI-voice settings, visual pacing rules, an editor-agnostic edit recipe, a retention checklist and a licensing table.",
         outcomes=["Professional-sounding narration", "Visuals that keep viewers watching", "No copyright strikes"],
         includes=["Voice checklist", "Edit recipe", "Retention checklist", "Licensing table"], content=VOICE_EDIT),
    dict(id=7, slug="content-pipeline", name="Content Pipeline", cat="plan", fmt="xlsx", price=19, mrp=39,
         tagline="Track every video from idea to published — with late flags.",
         desc="Pipeline sheet with 8 stages, progress %, days left and LATE / AT RISK flags, plus an ideas bank with quick scoring.",
         outcomes=["Never miss an upload day", "Always 3 videos in progress", "Ideas never get lost"],
         includes=["8-stage pipeline", "Auto progress + flags", "Ideas bank"], content=pipeline),
    dict(id=8, slug="channel-analytics-tracker", name="Channel Analytics Tracker", cat="grow", fmt="xlsx", price=29, mrp=59, badge="Popular",
         tagline="CTR, % viewed, RPM — and what to fix next, per video.",
         desc="Paste numbers from YouTube Studio; it calculates average % viewed, RPM and subs per 1k views and diagnoses each video: fix title/thumbnail, fix intro, pick bigger topic or make more like this.",
         outcomes=["Know exactly what to fix", "Spot your best formats", "Track monthly growth"],
         includes=["60-video log", "Auto diagnosis", "Monthly sheet"], content=analytics),
    dict(id=9, slug="originality-policy-checklist", name="Originality & Policy Checklist", cat="course", fmt="pdf", price=19, mrp=39, badge="Must-have",
         tagline="Stay monetisable: originality, AI labels, rights and red flags.",
         desc="A pre-upload checklist built around YouTube's inauthentic-content rules: originality, AI use and labels, licensing, accuracy, red flags and what to do if monetisation is rejected.",
         outcomes=["Fewer monetisation rejections", "Correct AI disclosure", "No copyright problems"],
         includes=["Pre-upload checklist", "Red-flag fixes table", "Rejection playbook"], content=POLICY),
    dict(id=10, slug="seo-description-templates", name="SEO & Description Templates", cat="grow", fmt="docx", price=19, mrp=39,
         tagline="Descriptions, chapters, pinned comments, playlists, end screens.",
         desc="Editable templates for descriptions with chapters and sources, pinned comments, community posts, playlist structure and an end-screen plan.",
         outcomes=["Upload in 10 minutes", "Better session time", "Clean, credible descriptions"],
         includes=["Description template", "Community post templates", "Playlist + end-screen plan"], content=None),
    dict(id=11, slug="channel-launch-kit", name="Channel Launch Kit", cat="plan", fmt="docx", price=19, mrp=39,
         tagline="Name, branding, About, upload defaults and first 10 videos.",
         desc="Name/handle test, branding specs, About template, upload defaults to set in Studio, a first-10-videos plan and a pre-launch checklist.",
         outcomes=["A complete channel before video 1", "Consistent branding", "A plan for 10 videos"],
         includes=["Name test", "Branding specs", "First 10 videos plan", "Pre-launch checklist"], content=None),
    dict(id=12, slug="90-day-channel-sprint", name="90-Day Channel Sprint", cat="course", fmt="xlsx", price=19, mrp=39,
         tagline="30 milestones over 90 days, from niche to 10 videos.",
         desc="The course as a schedule: 30 milestones every 3 days with hours, auto dates and progress tracking.",
         outcomes=["Finish what you start", "10 videos + Shorts in 90 days", "Two data reviews built in"],
         includes=["30 milestones", "Auto dates", "Progress total"], content=sprint),
]

_DOCX = {"youtube-script-templates": ("Script Templates", SCRIPTS), "seo-description-templates": ("SEO & Description Templates", SEO),
         "channel-launch-kit": ("Channel Launch Kit", LAUNCH_KIT)}
for _p in PRODUCTS:
    if _p["slug"] in _DOCX:
        _t, _m = _DOCX[_p["slug"]]
        _p["content"] = (lambda t, m: lambda path, p, cfg: filegen.docx(path, cfg.BRAND, t, m))(_t, _m)

BUNDLE = dict(name="Channelstack Creator Pass", tagline="The full course + all 11 tools. Everything to plan, produce and grow a faceless channel with AI.",
              price=129, mrp=sum(p["mrp"] for p in PRODUCTS))

SITE = dict(
    lang="en",
    bar="Creator Pass — all 12 for [[$129]]",
    kicker="Faceless YouTube course + toolkit",
    h1=("Faceless YouTube,", "built with AI."),
    lead="A short course and 11 tools to pick a niche, script and produce with AI, nail titles and thumbnails, read analytics — and stay [[monetisable]] under YouTube's originality rules.",
    trust=["Instant download", "Works with any AI tool", "Lifetime updates to v1"],
    hero_covers=["faceless-youtube-ai-course", "niche-finder-scorecard", "title-thumbnail-lab"],
    how_title="From idea to a channel that lasts",
    steps=[("Pick the right niche", "Score your ideas on demand, competition, ad value and originality room."),
           ("Produce with AI — your way", "Prompts, scripts and an edit recipe. AI does the heavy lifting; you add the value."),
           ("Read, fix, repeat", "Paste your Studio numbers — the tracker tells you what to fix next.")],
    products_title="One course. Eleven tools.",
    products_sub="Filter by course, plan & niche, script & produce or grow & monetise. Click any product to see what's inside.",
    bundle_points=["Faceless YouTube with AI course", "All 11 tools (PDF, Sheets, Docs)", "Originality & Policy Checklist", "Free updates to version 1"],
    faq_title="Questions",
    faq=[("Can AI faceless channels still get monetised?", "Yes — when videos add original value. YouTube's rules target mass-produced, repetitive content. The course and Originality Checklist are built around that."),
         ("Do I need to show my face or use my voice?", "No face needed. Your own voice is best for trust, but a consistent AI voice works when the content is original."),
         ("Which AI tools do I need?", "Any chat AI (ChatGPT, Claude, Gemini), a free video editor, and optionally an AI voice and image tool. Free plans are enough to start."),
         ("Will this make me money?", "We make no income promises. Growth takes months of consistent work; results depend on niche, quality and consistency."),
         ("What format are the files?", "PDF guides, Excel/Google Sheets with working formulas, and editable Word/Google Docs templates."),
         ("Refunds?", "If a file doesn't open or something's missing, email us and we'll fix it. Because files are delivered instantly, refunds are handled case by case.")],
    labels=dict(all="All", view="View", includes="What's inside", buy="Buy now", bundle_link="Get the Creator Pass", nav_products="Products",
                nav_how="How it works", nav_bundle="Creator Pass", cta1="Browse products", save="Save", one_time="One-time payment · instant download",
                buy_bundle="Get the Creator Pass"),
    og_banner="og-image",
)

POSTS = [
    dict(slug="launch", kind="hero", tag="NEW", head="Faceless YouTube with [[AI]] — built to last.", sub="A short course + 11 tools to plan, produce and grow a faceless channel.",
         covers=["faceless-youtube-ai-course", "niche-finder-scorecard", "channel-analytics-tracker"]),
    dict(slug="slop-vs-original", kind="compare", dark=False, head="AI slop vs [[AI-assisted]]", left="AI slop", right="AI-assisted",
         rows=[("Same template every video", "New angle every video"), ("AI invents the facts", "You verify the sources"), ("Robot voice on stills", "Real pacing and visuals"), ("Gets demonetised", "Stays monetisable")]),
    dict(slug="niche-factors", kind="list", head="Score a niche on [[6 factors]]", size=80,
         rows=[("Viewer demand", "Are people searching?"), ("Competition gap", "What's missing?"), ("Ad value", "Rough RPM potential"), ("Originality room", "Can you add a take?"),
               ("AI suitability", "Can AI help produce it?")]),
    dict(slug="diagnosis", kind="quote", head="Read your analytics in [[3 lines]]", size=84,
         quote="Low CTR         → fix title/thumbnail\nLow % viewed    → fix the first 30 s\nFew impressions → pick a bigger topic",
         sub="The Analytics Tracker does it [[for you]].", covers=["channel-analytics-tracker", "content-pipeline"]),
    dict(slug="myth", kind="myth", dark=False, head="Faceless YouTube [[myth]]", myth="Upload 3 AI videos a day and you'll get paid",
         fact="Mass-produced videos are exactly what YouTube demonetises. Fewer, better, original videos win"),
    dict(slug="workflow", kind="list", head="One video in [[90 minutes]]", size=84,
         rows=[("Research", "20 min · AI summarises, you verify"), ("Outline", "10 min · hook to payoff"), ("Draft", "15 min · AI from your outline"),
               ("Rewrite", "30 min · add your take"), ("Fact-check", "15 min · every number sourced")]),
    dict(slug="tools-fan", kind="covers", head="Every tool in [[one place]]", covers=["youtube-ai-prompt-pack", "youtube-script-templates", "voice-edit-playbook"],
         sub="Prompts, scripts, edit recipe, trackers."),
    dict(slug="titles", kind="hero", tag="TITLE & THUMBNAIL LAB", head="60 title formulas. [[Zero]] clickbait.", sub="Plus thumbnail rules that work at phone size.",
         covers=["title-thumbnail-lab", "seo-description-templates", "channel-launch-kit"]),
    dict(slug="creator-pass", kind="offer", tag="CREATOR PASS", head="All 12 for [[one]] price", sub="Course + 11 tools · instant download"),
]
CAPTIONS = [
    "Faceless YouTube with AI works — when AI is the assistant, not the author.\nChannelstack is a short course + 11 tools: niche scoring, scripts, prompts, editing, analytics and YouTube's originality rules.\nLink in bio. #facelessyoutube #youtubeautomation #aitools #contentcreator",
    "AI slop vs AI-assisted. One gets demonetised, one builds a channel.\nThe difference is you: your angle, your research, your edit.\nSave this. #youtubetips #aicontent",
    "Before you make video 1, score your niche on 6 factors 👇 (5 shown — all 6 are in the Niche Finder Scorecard)\nWhat niche are you considering? #youtubeniche #facelesschannel",
    "Your analytics in 3 lines:\nLow CTR → title/thumbnail. Low % viewed → first 30 seconds. Few impressions → bigger topic.\n#youtubeanalytics #youtubegrowth",
    "Myth: upload 3 AI videos a day and the money comes.\nReality: mass-produced videos are what YouTube demonetises. Fewer, better, original.\n#youtubepartnerprogram #youtubemonetization",
    "One video in 90 minutes: research, outline, draft, rewrite, fact-check.\nAI speeds up every step — you stay the editor.\n#scriptwriting #chatgpt",
    "Prompts, script templates, edit recipe, pipeline, analytics — every tool in one place.\n#aitools #videoediting",
    "60 title formulas. Zero clickbait. Thumbnail rules that work at phone size.\nThe Title & Thumbnail Lab is in the toolkit. #youtubethumbnail #youtubetitles",
    "Creator Pass: the course + all 11 tools for $129 (value $588).\nInstant download. Works with any AI tool.\n#channelstack #facelessyoutube",
]
POSTING_NOTE = ("Posting plan: Instagram + Facebook + YouTube Community + X. Post 1 on launch day, then one per day. Turn each post into a 30-second Short "
                "(screen recording + voiceover) — the brand should practise what it teaches. Reply to every comment within the first hour.")

ADS = [
    dict(slug="course", kind="product", product="faceless-youtube-ai-course", tag="COURSE", head="Faceless YouTube, [[start to monetised]]", cta="Start now"),
    dict(slug="creator-pass", kind="offer", tag="CREATOR PASS", head="Course + 11 tools. [[$129]].", sub="Plan, produce and grow with AI"),
    dict(slug="niche", kind="product", product="niche-finder-scorecard", dark=False, head="Pick a niche with [[data]]", cta="Get scorecard"),
    dict(slug="analytics", kind="product", product="channel-analytics-tracker", head="Know what to [[fix next]]", cta="Get tracker"),
    dict(slug="no-face", kind="hero", tag="NO CAMERA NEEDED", head="A YouTube channel without [[showing your face]].", sub="AI does the heavy lifting. You add the value.",
         covers=["youtube-ai-prompt-pack", "voice-edit-playbook", "faceless-youtube-ai-course"]),
    dict(slug="prompts", kind="product", product="youtube-ai-prompt-pack", head="30 prompts. [[3× faster]] scripts.", cta="Get prompts"),
    dict(slug="policy", kind="product", product="originality-policy-checklist", dark=False, head="Stay [[monetisable]]", cta="Get checklist"),
    dict(slug="why-channels-fail", kind="list", head="Why faceless channels [[fail]]", size=90,
         rows=[("Wrong niche", "Niche scorecard"), ("Mass-produced videos", "Originality checklist"), ("Guessing, not measuring", "Analytics tracker")],
         covers=["niche-finder-scorecard", "originality-policy-checklist", "channel-analytics-tracker"]),
    dict(slug="titles", kind="product", product="title-thumbnail-lab", head="60 titles. [[$19]].", cta="Get the lab"),
]
AD_COPY = [
    ("Learn to build a faceless YouTube channel with AI — niche, scripts, production, titles, analytics and YouTube's originality rules. 8 short modules.", "Faceless YouTube with AI — $49", "Learn more"),
    ("The full system: course + 11 tools (niche scorecard, prompts, scripts, analytics tracker, policy checklist). Instant download.", "Creator Pass — all 12 for $129", "Shop now"),
    ("Don't guess your niche. Score ideas on demand, competition, ad value and originality — get GO / MAYBE / SKIP.", "Niche Finder Scorecard", "Shop now"),
    ("Paste your YouTube Studio numbers. Get % viewed, RPM and a clear next step for every video.", "Channel Analytics Tracker", "Shop now"),
    ("No camera needed. AI handles research drafts, voice and visuals — you add the angle that makes it worth watching.", "Faceless YouTube, the original way", "Learn more"),
    ("30 tested prompts for research, scripts, visuals, titles and Shorts — with guardrails against invented facts.", "AI Prompt Pack for YouTube — $29", "Shop now"),
    ("YouTube demonetises mass-produced AI content. Check every upload for originality, AI labels and rights.", "Originality & Policy Checklist", "Shop now"),
    ("Most faceless channels fail for 3 reasons: wrong niche, mass-produced videos, no measuring. Fix all three.", "Why faceless channels fail", "Learn more"),
    ("60 title formulas in 6 types + thumbnail rules that work at phone size. No clickbait.", "Title & Thumbnail Lab — $19", "Shop now"),
]
AD_NOTE = ("Campaign: Sales (website), Advantage+ audience, US/UK/CA/AU + English-speaking markets. Start $30–60/day with ads 01, 02, 05 and 08. "
           "Optional interests: YouTube, content creation, video editing, side business. Ads say 'no income promises' implicitly — never add earnings figures. "
           "Meta may restrict 'make money' framing; keep copy about skills and tools.")

RESEARCH_SUMMARY = ("**Why this niche:** faceless/AI YouTube courses are a busy paid category (dozens of Udemy courses, several with thousands of students), "
                    "and YouTube's 2025–2026 'inauthentic content' policy updates created a clear need for a course that teaches the *original* way. "
                    "Channelstack's angle — AI-assisted, policy-safe, data-driven — is the differentiator.")
LAUNCH_LOCAL = ""
LAUNCH_INTL = """1. **Checkout** — create the 12 products + Creator Pass on Gumroad, Lemon Squeezy or Payhip; upload the files from `01-Products`.
2. **Links** — in `02-Website/index.html` replace each `#buy-<slug>` with the product's checkout URL (search for `#buy-`), and `#buy-all-access` with the Creator Pass link.
3. **Host** — drag `02-Website` onto app.netlify.com/drop (free) or Vercel; connect channelstack.io (or your chosen domain).
4. **Socials** — Instagram, Facebook, YouTube, X: profile picture + banners from `03-Logo-and-Banners`, then post the 9 posts with captions.
5. **Ads** — start with ads 01, 02, 05, 08 (see `Ad-Copy.pdf`), $30–60/day, Sales objective with the Meta pixel on the checkout.
6. **Email** — send a 3-email onboarding to buyers: welcome, Module 2 niche action step, Creator Pass upgrade."""
OPEN_ITEMS = ("- 'Tubeforge' (planned) is an existing AI extension for YouTube creators, so it was replaced. No conflict found for 'Channelstack' (web search, 3 Dec 2026); run a trademark search before heavy spend.\n"
              "- Domain channelstack.io and handles not purchased; support email is a placeholder.\n"
              "- Checkout links are placeholders (`#buy-<slug>`).\n"
              "- YouTube's monetisation rules change; re-read the official policy page before launch and update the checklist if needed.")
