"""Setup 16 — Bylineworks (International): LinkedIn ghostwriting with AI — course + templates to write for founders/executives as a service. Concept: editorial."""
import filegen

BRAND = dict(
    name="Bylineworks", wordmark="bylineworks", domain="bylineworks.co", market="intl", concept="editorial",
    extra_fonts=["Source Serif 4:ital,wght@0,400;0,600;1,400", "Libre Franklin:wght@500;600;700;800"],
    tagline="Ghostwrite LinkedIn posts for founders — with AI, in their voice",
    promise="A LinkedIn ghostwriting kit: course, voice interview kit, AI prompt library, hook & format library, content calendar, approval workflow, analytics tracker, pricing calculator, proposal, outreach scripts, ethics & platform-rules guide and a 30-day launch plan.",
    name_story="'Byline' + 'works' — the craft behind someone else's byline.",
    primary="#B3261E", accent="#1F3A5F", highlight="#F3DE8A", ink="#151515", paper="#F4F0E6", soft="#E8E1CF",
    display_font="Playfair Display", handle="@bylineworks",
    support="Questions? Reply to your receipt email — we answer within 1 business day.",
    license_note="Personal/agency licence: use with your own clients. Reselling or sharing the kit files is not allowed.",
    contact_line="hello@bylineworks.co",
    banner_line="Their voice. [[Your craft.]]",
    banner_sub="LinkedIn ghostwriting with AI · course + 11 tools",
    banners={"x-header": (1500, 500), "youtube-banner": (2560, 1440), "og-image": (1200, 630), "linkedin-banner": (1584, 396)},
)

CATEGORIES = {"learn": "Learn", "write": "Write", "run": "Run", "sell": "Sell"}
CAT_STYLE = {"learn": ("#F4F0E6", "#151515", "#B3261E"), "write": ("#FFFFFF", "#151515", "#B3261E"),
             "run": ("#E8E1CF", "#151515", "#1F3A5F"), "sell": ("#151515", "#F4F0E6", "#F3DE8A")}

COURSE = """
# Course map
8 modules, each ending with an **assignment**. Goal: offer LinkedIn ghostwriting to founders and executives — capture their voice, draft with AI without sounding like AI, run a clean approval workflow, report honestly and sign clients.

> You need: a laptop, an AI assistant (ChatGPT, Claude, Gemini or similar), a doc tool, a calendar and a call tool. Clients keep full control of their own LinkedIn accounts.

## Module 1 — The job
- A ghostwriter turns a client's ideas, stories and expertise into posts **they** approve and publish. The ideas and opinions must be theirs.
- Why it sells: busy experts have knowledge but no time. B2B buyers value good thought leadership, yet rate most of what they read as average (2024 Edelman–LinkedIn B2B Thought Leadership Impact Report: 30% call the overall quality mediocre, 13% very good or excellent).
- Typical buyers: founders, consultants, executives, partners at firms, coaches.

**Assignment:** write 5 posts for yourself using the method (your own proof).

## Module 2 — Voice capture
Use the **Voice Interview Kit**: 40 questions on story, beliefs, opinions, phrases, audience and no-go topics. Turn answers into a **voice profile** (tone, sentence length, words they use, words they'd never use).

## Module 3 — Drafting with AI (without sounding like AI)
- **AI Prompt Library for Ghostwriters**: idea mining from transcripts, outlines, first drafts in the voice profile, tightening, hook variants.
- AI drafts; **you** edit. Cut clichés, generic openers, emoji overload and fake certainty. Keep specific details only the client knows.
- Never invent stories, numbers, clients or results. If it didn't happen, it doesn't go in.

## Module 4 — Hooks and formats
**Hook & Post Format Library**: 50 hook templates and 12 formats (story, lesson list, contrarian take, framework, behind-the-scenes, myth vs fact…). Match format to the idea, not the other way round.

## Module 5 — Plan the calendar
**Content Calendar & Pillar Planner**: 3–5 pillars, 3 posts a week, status from idea to posted.

## Module 6 — Workflow, approval and platform rules
- **Approval & Revision Workflow**: weekly call → drafts → client edits → approval → client posts (or schedules with a tool they authorise).
- **Ethics, Disclosure & Platform Rules Guide**: LinkedIn's User Agreement asks members not to share their password or account — so never log in as your client. Comments and DMs come from the client personally unless they explicitly decide otherwise.

## Module 7 — Measure honestly
**Client Analytics Tracker**: impressions, reactions, comments, reposts and engagement rate by pillar and format. Report trends; don't promise "viral".

## Module 8 — Package, price and sell
**Pricing & Packages Calculator**, **Proposal & Contract Outline**, **Outreach Scripts**. Start with a small, clear offer (e.g. 8–12 posts a month) and a 3-month minimum.

---
# Honest notes
- No income or follower-growth guarantees. Results depend on the client's expertise, consistency and network.
- The client owns the ideas and approves every word. You're the editor, not the author of their opinions.
- Platform rules change — re-read LinkedIn's User Agreement and Professional Community Policies.
"""

PROMPTS = """
# AI Prompt Library for Ghostwriters
Use with any AI assistant. Paste the **voice profile** first, every time. Replace [brackets].

## 0. Voice profile block (paste at the start)
```
You are helping me edit LinkedIn posts for [Client], a [role] at [company/type].
Voice: [3 adjectives]. Sentence length: [short/mixed]. Uses words like: [list].
Never uses: [list — e.g. "game-changer", "delve", "in today's fast-paced world"].
Audience: [who]. Beliefs: [3 strong opinions]. No-go topics: [list].
Rules: never invent facts, numbers, clients or stories. Ask me if something is missing.
```

## 1. Idea mining from a call transcript
"From this transcript, list 12 post ideas. For each: the core insight in one sentence, the story or example the client actually told (quote it), and the best format. Don't add anything that isn't in the transcript."

## 2. Angle finder
"Give 5 different angles on this idea: [idea] — contrarian, lesson learned, how-to, behind-the-scenes, mistake. One sentence each."

## 3. Outline
"Outline a LinkedIn post on [idea] in [format]. Hook (max 2 lines), 3–5 body points using only the client's details, a closing line that invites comments. No hashtags."

## 4. First draft in voice
"Write the post from this outline in the voice profile. Max [180] words. Short paragraphs. No emojis unless the profile says so. Mark any place where you need a real detail with [ASK CLIENT]."

## 5. De-AI pass
"Edit this draft to remove generic AI phrasing: clichés, rule-of-three lists that sound templated, over-used transitions, vague claims. Keep meaning and voice. Show changes as a list."

## 6. Hook variants
"Write 8 alternative hooks (max 12 words each) for this post — curiosity, number, bold claim (only if true), question, story opener. No clickbait."

## 7. Tighten
"Cut this post by 25% without losing the specific details. Keep the first line."

## 8. Comment starters (for the client to use themselves)
"Suggest 5 thoughtful comment ideas [Client] could leave on posts about [topic] — add a perspective, not praise."

## 9. Repurpose
"Turn this long post into: a 5-slide carousel outline, a 3-line short post and a newsletter paragraph."

## 10. Monthly themes
"Based on these pillars [list] and this month's events [list], propose 12 post ideas with formats. Balance pillars."

## 11. Fact check request
"List every factual claim, number or name in this draft so I can verify it with the client."

## 12. Voice consistency check
"Compare this draft to the voice profile. Score 1–5 on tone, vocabulary, sentence rhythm and opinions. Point out lines that don't sound like [Client]."

## Guardrails
- Don't paste confidential client data into tools your client hasn't approved. Check their policy on AI tools.
- AI drafts are starting points; you and the client are responsible for every published word.
"""

HOOKS = """
# Hook & Post Format Library
## 12 formats
| # | Format | Best for |
|---|---|---|
| 1 | Story → lesson | Founder journey, mistakes |
| 2 | Lesson list (3–7) | Practical expertise |
| 3 | Contrarian take | Strong, honest opinions |
| 4 | Framework | Repeatable methods |
| 5 | Behind the scenes | Culture, process |
| 6 | Myth vs fact | Industry misconceptions |
| 7 | Before / after | Change in thinking or process |
| 8 | Question post | Community input |
| 9 | Case note (with permission) | Real client work |
| 10 | Industry news take | Timely opinion |
| 11 | Hiring / team | Team values |
| 12 | Milestone (humble) | Real achievements, credit others |

## 50 hook templates
1. I was wrong about [belief].
2. [Number] years in [industry] taught me one thing:
3. Most [role]s get [topic] backwards.
4. The best advice I ignored for [time]:
5. We almost [lost/quit/failed] because of [mistake].
6. Unpopular opinion: [opinion].
7. Here's the [framework] we use for [result area]:
8. [Number] questions I ask before [decision].
9. The [job/task] nobody talks about:
10. A [customer/employee] said something last week I can't stop thinking about.
11. Stop [common practice]. Do this instead:
12. What [number] [things] taught me about [topic]:
13. The hardest part of [role] isn't [obvious thing].
14. If I started [business/career] again, I'd [change].
15. [Topic] in one sentence:
16. Three words changed how we [process]:
17. The meeting that changed our [strategy]:
18. I asked [number] [people] about [topic]. Here's what they said:
19. Myth: [myth]. Reality: [reality].
20. Before [change]: [old]. After: [new].
21. We said no to [opportunity]. Here's why.
22. [Number]% of [our X] comes from [Y] (only real, checked numbers).
23. The simplest [tool/habit] in our company:
24. [Role]s: this one is for you.
25. I used to think [belief]. Then [event].
26. What nobody tells you about [milestone]:
27. Our [process] fits on one page:
28. The question I get most about [topic]:
29. [Number] mistakes I made with [topic] (so you don't have to):
30. Why we [unusual decision]:
31. A small change that saved us [time] a week:
32. The [industry] is changing. Here's what I'm watching:
33. Here's how we decide [decision type]:
34. My [first job/boss] taught me [lesson].
35. The difference between good and great [work]:
36. What I look for when hiring [role]:
37. We tested [thing] for [time]. Results:
38. A thank-you post (that's really about [lesson]):
39. Let's talk about [uncomfortable topic].
40. [Event] happened. Here's my honest take.
41. Every [role] should know these [number] [things]:
42. The one metric we watch for [area]:
43. [Number] books/ideas that shaped how I [do X]:
44. A client asked me [question]. My answer:
45. How we turned [problem] into [process]:
46. Things I'd tell my [younger self / first-time founder self]:
47. Why [popular advice] doesn't work for [situation]:
48. The [day/week] I almost [did X]:
49. Behind every [result] is a boring [habit]:
50. Question for [audience]: [specific question]?

## Rules
- Hooks must be true. No fake numbers, no invented drama.
- The first line should make sense on its own in the feed.
"""

OUTREACH = """
# Outreach Scripts for Ghostwriters
Personal, honest, short. Never automate connection requests or messages — LinkedIn's User Agreement prohibits bots and automated methods for sending messages and connecting.

## Before you reach out
- Post 3 times a week yourself for 4+ weeks (your proof).
- Pick 50 people who post irregularly but have real expertise.
- Read their last 10 posts and note one specific idea.

## 1. Comment first (week 1)
Leave 2–3 thoughtful comments on their posts (perspective, not praise).

## 2. Connection note
"Hi [Name] — your point about [specific idea] stuck with me. I write about [topic] too. Would be glad to connect."

## 3. First message (after they accept, only if relevant)
"Thanks for connecting, [Name]. I help [founders/partners] in [industry] turn their ideas into consistent LinkedIn posts — they approve and post everything themselves. If it's ever useful, I can send 3 post ideas pulled from your recent [talk/article/post]. No pressure either way."

## 4. If they say yes — the "3 ideas" doc
3 ideas, each with: hook, 3-line outline, why it fits their audience. Free, no strings.

## 5. Follow-up (once, after 7–10 days)
"Hi [Name], did the ideas land? Happy to turn one into a full draft so you can see the process."

## 6. Discovery call agenda (20 min)
1. Goals for LinkedIn (hiring, sales, credibility, community)
2. Time they can give (30–45 min a week for a call + approvals)
3. Topics they can talk about for hours
4. What they never want to post
5. Your process + next step (proposal)

## 7. Objections
| They say | You say |
|---|---|
| "Isn't this fake?" | "The ideas and stories are yours; I interview, draft and edit, you approve every word and post it yourself." |
| "I don't have time." | "That's the point — 30–45 minutes a week." |
| "Will it go viral?" | "No promises on reach. We aim for consistent, useful posts and track what works." |
| "Can't AI do this?" | "AI helps me draft faster. Your voice, judgement and stories are what make it work." |

## Email version (warm leads)
Subject: Ideas from your [talk/article]
"Hi [Name], I enjoyed your [talk/article] on [topic] — especially [detail]. I help experts turn ideas like that into regular LinkedIn posts in their own voice. Want 3 post ideas from it? — [Your name]"
"""

ETHICS = """
# Ethics, Disclosure & Platform Rules Guide
General guidance — not legal advice. Platform terms change; re-read them regularly.

## 1. What's fair in ghostwriting
- The client's **ideas, experience and opinions**; your interviewing, structure and editing.
- The client **approves every post** before it goes live.
- Never invent stories, achievements, numbers, testimonials or quotes.
- If the client is asked "do you write your own posts?", that's theirs to answer honestly — encourage them not to deny having help.

## 2. LinkedIn account access
- LinkedIn's User Agreement asks members to **keep their password secret** and **not share their account**, and prohibits using another person's account. So:
  - Never ask for or use a client's password.
  - The client posts themselves, or uses a scheduling tool **they** connect and authorise.
- Company Pages have official admin roles — use those for Page content.

## 3. Automation
- LinkedIn's User Agreement prohibits bots and other automated methods to access the services, add contacts or send messages. Don't use auto-connect, auto-DM, auto-comment or engagement pods.

## 4. Comments and DMs
- Engagement is personal. The client should write their own comments and DMs. If they choose to have help drafting, they still review and send them personally.

## 5. AI use
- Agree in writing whether AI tools may be used, which ones, and what client information may be shared with them.
- Don't paste confidential information (financials, client names, unreleased plans) into AI tools without permission.
- Check every fact AI suggests.

## 6. Confidentiality & portfolio
- NDAs are common — don't list clients publicly without written permission.
- Use **anonymised** samples ("Founder, B2B SaaS") or your own posts as portfolio.

## 7. Contract points (see Proposal & Contract Outline)
[ ] Scope (posts/month, calls, revisions) · [ ] Approval process · [ ] AI-use clause · [ ] Confidentiality · [ ] Ownership (client owns published posts) · [ ] Portfolio permission · [ ] Payment & notice period

## Sources to re-read
- LinkedIn User Agreement (sections on dos and don'ts)
- LinkedIn Professional Community Policies
"""

VOICE = """
# Voice Interview Kit
Run as a 60-minute recorded call (with permission). Then fill the voice profile.

## Part A — Story (10)
1. How did you get into this work?
2. What was the hardest year so far, and why?
3. A mistake that taught you the most?
4. A moment you were proud of — and who helped?
5. What did you believe 10 years ago that you don't now?
6. A customer/client story you tell often?
7. A decision most people disagreed with?
8. What does a normal week look like?
9. Who influenced how you work?
10. What are you building towards in the next 3 years?

## Part B — Opinions (10)
11. What does your industry get wrong?
12. Advice you think is overrated?
13. A trend you're sceptical about?
14. A trend you're excited about?
15. What would you change about how your role is taught?
16. What do clients misunderstand about your work?
17. Something you'd say that might upset competitors (politely)?
18. Your view on [hot topic in their industry]?
19. What should every [audience role] know?
20. A rule you always follow?

## Part C — Expertise (10)
21. The 3 frameworks/methods you use most?
22. Questions clients ask you repeatedly?
23. A process you could teach in 5 steps?
24. Numbers you track (and are happy to share)?
25. Tools you actually use?
26. Common mistakes you fix?
27. How you make hard decisions?
28. What separates good from great in your field?
29. A recent thing you learned?
30. What you'd teach a new hire on day 1?

## Part D — Voice & limits (10)
31. 3 words that describe how you speak?
32. Words or phrases you use a lot?
33. Words you'd never use?
34. Emojis: yes/no? Hashtags: yes/no?
35. Formal or casual?
36. Topics you won't post about?
37. People/companies never to mention?
38. Who's your ideal reader?
39. What should people feel after reading your posts?
40. How much personal life is OK to share?

## Voice profile
| Field | Notes |
|---|---|
| 3 tone adjectives | |
| Sentence style | |
| Signature phrases | |
| Never-use words | |
| Strong opinions (3) | |
| Go-to stories (5) | |
| Pillars (3–5) | |
| No-go topics | |
| Emojis / hashtags | |
| Approval contact & turnaround | |
"""

APPROVAL = """
# Approval & Revision Workflow

## Weekly rhythm
| Day | Step | Owner |
|---|---|---|
| Mon | 20–30 min idea call (recorded with permission) | Client + you |
| Tue | Drafts for next week (3 posts) | You |
| Wed | Drafts sent in one shared doc | You |
| Thu | Client comments/edits | Client |
| Fri | Final versions + approval | You → client |
| Next week | Client posts (or schedules via a tool they authorised) | Client |

## Status labels
Idea → Drafted → In review → Approved → Posted (→ Archived)

## Revision rules (put in the agreement)
- Up to [2] revision rounds per post.
- Feedback within [48] hours keeps the schedule.
- Major rewrites of approved ideas count as a new post.

## Draft doc template
| Field | Content |
|---|---|
| Post # / date | |
| Pillar · format | |
| Hook options (3) | |
| Draft | |
| Facts to verify | |
| Client notes | |
| Status | |

## Approval message template
"Hi [Name] — next week's 3 posts are ready in the doc: [link]. Please comment or tick 'Approved' by [day]. Facts to confirm are highlighted."

## Escalation
- No feedback in 5 days → polite reminder → pause the calendar (don't publish unapproved content).

## Monthly review (30 min)
- What resonated (from the analytics tracker), what didn't, next month's themes, any changes to voice or limits.
"""

PROPOSAL = """
# Proposal & Contract Outline (not legal advice)

## One-page proposal
**For:** [Client name, role]
**Goal:** [credibility / pipeline / hiring / community] through consistent LinkedIn posts in [Client]'s voice.

**What's included**
- Voice interview + voice profile (month 1)
- [12] posts per month (3 per week), [3] hook options each
- Weekly 30-minute idea call
- Shared draft doc + approval workflow
- Monthly analytics summary + review call

**What's not included:** posting from the client's account, DMs/comments on their behalf, paid ads, design-heavy carousels (optional add-on).

**Investment:** [$X] per month · [3]-month minimum · [optional onboarding fee $Y]
**Start date:** [date]

## Agreement outline (have a lawyer adapt)
1. Parties and term (minimum, renewal, notice period)
2. Scope and deliverables (above)
3. Client responsibilities: idea calls, timely feedback, accuracy of facts, publishing
4. Approval: nothing is published without client approval
5. AI tools: which tools may be used; no confidential data without consent
6. Confidentiality (mutual)
7. Ownership: client owns approved, published content; writer keeps general know-how/templates
8. Portfolio: only with written permission / anonymised
9. Fees, invoicing, late payment
10. Termination
11. Limitation of liability; no guarantee of reach, followers or revenue

## Monthly report template
| Metric | This month | Last month |
|---|---|---|
| Posts published | | |
| Avg impressions | | |
| Avg engagement rate | | |
| Top post (topic) | | |
| Best pillar | | |
| Notes / next month | | |
"""


def calendar(path, p, cfg):
    pillars = ["Lessons", "Industry takes", "Behind the scenes", "Frameworks", "Team & hiring"]
    formats = ["Story → lesson", "Lesson list", "Contrarian take", "Framework", "Behind the scenes", "Myth vs fact", "Before / after", "Question", "Case note", "News take", "Hiring", "Milestone"]
    rows = []
    for i in range(36):
        r = 5 + i
        date = "2026-12-07" if i == 0 else f"=B{r-1}+{3 if i % 3 == 0 else 2}"
        rows.append([i // 3 + 1, date, None, pillars[i % 5], formats[(i * 5) % 12], "", "Idea", ""])
    filegen.xlsx(path, cfg.BRAND, "Content Calendar & Pillar Planner", [
        dict(name="Calendar", intro="3 posts a week (Mon/Wed/Fri) for 12 weeks. Put the first Monday in B5 — dates fill in. Rename pillars in the Pillars sheet.",
             headers=["Week", "Date", "Day", "Pillar", "Format", "Hook / idea", "Status", "Link / notes"], rows=rows, widths=[7, 12, 7, 18, 18, 46, 12, 28],
             date_cols=["B"], formulas={"C": '=TEXT(B{r},"ddd")'},
             dropdowns={"D": pillars, "E": formats, "G": ["Idea", "Drafted", "In review", "Approved", "Posted"]}),
        dict(name="Pillars", intro="Balance across pillars and progress by status.", headers=["Pillar", "Planned", "Posted", "Share of plan"],
             rows=[[pl, f'=COUNTIF(Calendar!$D$5:$D$40,A{5+i})', f'=COUNTIFS(Calendar!$D$5:$D$40,A{5+i},Calendar!$G$5:$G$40,"Posted")', f'=IFERROR(B{5+i}/SUM($B$5:$B$9),0)'] for i, pl in enumerate(pillars)],
             widths=[22, 10, 10, 13], pct_cols=["D"], totals={"B": "sum", "C": "sum"}),
    ])


def analytics(path, p, cfg):
    ex = [["2026-12-07", "Lessons", "Story → lesson", "Example: the hire we got wrong", 4200, 96, 31, 4, "", None],
          ["2026-12-09", "Frameworks", "Framework", "Example: our 1-page planning doc", 2900, 58, 12, 6, "", None],
          ["2026-12-11", "Industry takes", "Contrarian take", "Example: why we stopped cold calls", 5100, 121, 47, 3, "", None]]
    filegen.xlsx(path, cfg.BRAND, "Client Analytics Tracker", [
        dict(name="Posts", intro="Copy numbers from LinkedIn post analytics ~7 days after posting. Engagement rate = (reactions + comments + reposts) ÷ impressions. Example rows are fictional — delete them.",
             headers=["Date", "Pillar", "Format", "Post (short)", "Impressions", "Reactions", "Comments", "Reposts", "Notes", "Engagement rate"],
             rows=ex, fill_rows=97, widths=[11, 16, 16, 40, 12, 10, 10, 9, 24, 13], date_cols=["A"],
             formulas={"J": '=IF(OR(D{r}="",E{r}=""),"",IFERROR((F{r}+G{r}+H{r})/E{r},""))'}, pct_cols=["J"]),
        dict(name="By pillar", intro="Averages per pillar (weighted engagement rate).", headers=["Pillar", "Posts", "Avg impressions", "Engagement rate"],
             rows=[[pl, f'=COUNTIF(Posts!$B$5:$B$104,A{5+i})', f'=IFERROR(AVERAGEIF(Posts!$B$5:$B$104,A{5+i},Posts!$E$5:$E$104),"")',
                    f'=IFERROR((SUMIF(Posts!$B$5:$B$104,A{5+i},Posts!$F$5:$F$104)+SUMIF(Posts!$B$5:$B$104,A{5+i},Posts!$G$5:$G$104)+SUMIF(Posts!$B$5:$B$104,A{5+i},Posts!$H$5:$H$104))/SUMIF(Posts!$B$5:$B$104,A{5+i},Posts!$E$5:$E$104),"")']
                   for i, pl in enumerate(["Lessons", "Industry takes", "Behind the scenes", "Frameworks", "Team & hiring"])],
             widths=[22, 8, 16, 16], pct_cols=["D"]),
    ])
    import openpyxl
    wb = openpyxl.load_workbook(path)
    for r in range(5, 10):
        wb["By pillar"][f"C{r}"].number_format = "#,##0"
    wb.save(path)


def pricing(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Pricing & Packages Calculator", [
        dict(name="Packages", intro="One row per package/client. Use your real hours. Example rows are fictional — set your own prices.",
             headers=["Package / client", "Monthly price", "Posts / month", "Hours per post", "Call hours / mo", "Admin hours / mo", "Your hourly value", "Tools / month",
                      "Hours / month", "Monthly cost", "Margin", "Margin %", "Verdict"],
             rows=[["Example: Starter (8 posts)", 1100, 8, 1.5, 2, 2, 60, 30, None, None, None, None, None],
                   ["Example: Standard (12 posts)", 2000, 12, 1.5, 2, 3, 60, 30, None, None, None, None, None],
                   ["Example: Exec (12 posts + carousels)", 3200, 12, 2.25, 3, 4, 60, 50, None, None, None, None, None]],
             fill_rows=17, widths=[32, 12, 10, 10, 11, 11, 12, 10, 11, 12, 10, 9, 13],
             formulas={"I": '=IF(A{r}="","",C{r}*D{r}+E{r}+F{r})', "J": '=IF(A{r}="","",I{r}*G{r}+H{r})', "K": '=IF(A{r}="","",B{r}-J{r})',
                       "L": '=IF(A{r}="","",IFERROR(K{r}/B{r},""))', "M": '=IF(A{r}="","",IF(L{r}<Settings!$B$5,"RAISE PRICE",IF(L{r}<Settings!$B$6,"OK","HEALTHY")))'},
             pct_cols=["L"], money_cols=["B", "G", "H", "J", "K"], money_fmt='"$"#,##0',
             highlight_rules={"M": ("equal", '"RAISE PRICE"', "F8D7DA")}),
        dict(name="Settings", intro="Minimum and target margin above your hourly value.", headers=["Setting", "Value"], rows=[["Minimum margin", 0.15], ["Target margin", 0.3]], widths=[22, 10], pct_cols=["B"]),
    ])


def plan30(path, p, cfg):
    plan = ["Module 1: the job", "Choose your niche (industry)", "Module 2: interview yourself", "Your voice profile", "Module 3: prompt library setup",
            "Write 3 posts for yourself", "Module 4: hooks + formats", "Post #1 (yours)", "Post #2", "Module 5: your calendar",
            "Post #3", "Pick 50 prospects", "Module 6: workflow docs", "Ethics guide + contract outline", "Comment on 10 prospect posts",
            "Post #4", "10 connection notes", "Post #5", "Module 7: analytics tracker", "3-ideas doc for 2 prospects",
            "Post #6", "Module 8: pricing", "Proposal template", "Discovery call(s)", "Post #7",
            "Follow-ups", "Send proposal", "Post #8", "Review your post analytics", "Next 30 days"]
    filegen.xlsx(path, cfg.BRAND, "30-Day Ghostwriting Launch Plan", [
        dict(name="Plan", intro="30 days, one milestone a day. Put your start date in B5 — the rest fills in.",
             headers=["Day", "Date", "Milestone", "Hours", "Done?", "Notes"],
             rows=[[i, "2026-12-07" if i == 1 else f"=B{3 + i}+1", t, 2 if i % 4 else 3, "No", ""] for i, t in enumerate(plan, 1)],
             date_cols=["B"], widths=[6, 12, 36, 8, 8, 30], dropdowns={"E": ["Yes", "No"]},
             totals={"D": "sum", "E": '=TEXT(COUNTIF(E{a}:E{b},"Yes")/30,"0%")&" done"'}),
    ])


PRODUCTS = [
    dict(id=1, slug="linkedin-ghostwriting-course", name="LinkedIn Ghostwriting Course", cat="learn", fmt="pdf", price=69, mrp=129, badge="Start here",
         tagline="8 modules — voice, AI drafting, workflow, pricing, clients.",
         desc="The job, voice capture, drafting with AI without sounding like AI, hooks and formats, calendars, approval and platform rules, honest analytics and selling — with honest notes.",
         outcomes=["A repeatable writing method", "Client-safe workflow", "A clear first offer"], includes=["8 modules + assignments", "AI drafting method", "Platform-rule notes", "Honest notes"], content=COURSE),
    dict(id=2, slug="voice-interview-kit", name="Voice Interview Kit", cat="write", fmt="docx", price=29, mrp=59, badge="Popular",
         tagline="40 questions and a voice profile that every draft is checked against.",
         desc="Editable interview guide in 4 parts (story, opinions, expertise, voice & limits) and a voice-profile table.",
         outcomes=["Drafts that sound like them", "Fewer rewrites", "Months of ideas"], includes=["40 questions", "4 parts", "Voice profile table"], content=None),
    dict(id=3, slug="ai-prompt-library-ghostwriters", name="AI Prompt Library for Ghostwriters", cat="write", fmt="pdf", price=39, mrp=79, badge="Popular",
         tagline="Idea mining, drafts in voice, de-AI pass, hooks, fact checks.",
         desc="A voice-profile block and 12 prompts for each step from transcript to final post — with guardrails against invented facts.",
         outcomes=["Faster first drafts", "Less AI-sounding copy", "No invented facts"], includes=["Voice profile block", "12 prompts", "Guardrails"], content=PROMPTS),
    dict(id=4, slug="hook-post-format-library", name="Hook & Post Format Library", cat="write", fmt="pdf", price=29, mrp=59,
         tagline="50 hook templates and 12 post formats.",
         desc="Formats from story→lesson to myth vs fact, each with when to use it, and 50 honest hook templates.",
         outcomes=["Stronger first lines", "Variety without gimmicks", "Faster outlines"], includes=["12 formats", "50 hooks", "Hook rules"], content=HOOKS),
    dict(id=5, slug="content-calendar-pillar-planner", name="Content Calendar & Pillar Planner", cat="run", fmt="xlsx", price=29, mrp=59,
         tagline="12 weeks × 3 posts, pillars, formats and status.",
         desc="Mon/Wed/Fri dates fill in from one start date; pillar and status dropdowns; pillar balance summary.",
         outcomes=["Never a blank week", "Balanced pillars", "Clear status"], includes=["36-post calendar", "Dropdowns", "Pillar summary"], content=calendar),
    dict(id=6, slug="approval-revision-workflow", name="Approval & Revision Workflow", cat="run", fmt="docx", price=29, mrp=59,
         tagline="Weekly rhythm, statuses, revision rules, templates.",
         desc="A weekly client rhythm, status labels, revision rules, draft-doc and approval-message templates and an escalation rule.",
         outcomes=["Nothing posts unapproved", "Fewer delays", "Calmer clients"], includes=["Weekly rhythm", "Revision rules", "Templates"], content=None),
    dict(id=7, slug="client-analytics-tracker", name="Client Analytics Tracker", cat="run", fmt="xlsx", price=29, mrp=59,
         tagline="Impressions, engagement rate and pillar averages.",
         desc="Log each post's numbers; engagement rate is calculated; the pillar sheet shows averages to guide next month.",
         outcomes=["Data-led reviews", "Honest reporting", "Know what works"], includes=["100-post log", "Engagement formula", "Pillar averages"], content=analytics),
    dict(id=8, slug="pricing-packages-calculator", name="Pricing & Packages Calculator", cat="sell", fmt="xlsx", price=29, mrp=59,
         tagline="Price vs hours per post, calls and admin — margin per client.",
         desc="Hours, cost, margin and a RAISE PRICE / OK / HEALTHY verdict for each package using your hourly value.",
         outcomes=["No underpriced retainers", "Clear packages", "Confident quotes"], includes=["20-row sheet", "Verdict formula", "Settings"], content=pricing),
    dict(id=9, slug="proposal-contract-outline", name="Proposal & Contract Outline", cat="sell", fmt="docx", price=29, mrp=59,
         tagline="One-page proposal, 11-point agreement outline, report table.",
         desc="Editable proposal with scope and exclusions, an agreement outline with AI-use, approval and ownership clauses (not legal advice), and a monthly report table.",
         outcomes=["Professional proposals", "Clear scope", "Fewer disputes"], includes=["Proposal", "Agreement outline", "Report template"], content=None),
    dict(id=10, slug="outreach-scripts-ghostwriters", name="Outreach Scripts for Ghostwriters", cat="sell", fmt="pdf", price=29, mrp=59,
         tagline="Comment-first outreach, the 3-ideas doc, calls, objections.",
         desc="Manual, personal outreach: comments, connection notes, a free 3-ideas offer, follow-up, a 20-minute discovery call and objection replies.",
         outcomes=["Warmer conversations", "No spam", "More discovery calls"], includes=["7 scripts", "Call agenda", "Objections table"], content=OUTREACH),
    dict(id=11, slug="ethics-platform-rules-guide", name="Ethics, Disclosure & Platform Rules Guide", cat="run", fmt="pdf", price=19, mrp=39, badge="Must-have",
         tagline="No password sharing, no automation, no invented stories.",
         desc="What's fair in ghostwriting, LinkedIn account and automation rules, comments and DMs, AI use, confidentiality and contract points — general guidance.",
         outcomes=["Client trust", "Account safety", "Clear boundaries"], includes=["7 sections", "Contract checklist", "Sources"], content=ETHICS),
    dict(id=12, slug="30-day-ghostwriting-launch-plan", name="30-Day Ghostwriting Launch Plan", cat="learn", fmt="xlsx", price=19, mrp=39,
         tagline="One milestone a day — your own posts first, then clients.",
         desc="The course as a 30-day schedule with hours, auto dates and progress.",
         outcomes=["Daily focus", "8 proof posts", "First proposals"], includes=["30 milestones", "Auto dates", "Progress"], content=plan30),
]

_DOCX = {"voice-interview-kit": ("Voice Interview Kit", VOICE), "approval-revision-workflow": ("Approval & Revision Workflow", APPROVAL),
         "proposal-contract-outline": ("Proposal & Contract Outline", PROPOSAL)}
for _p in PRODUCTS:
    if _p["slug"] in _DOCX:
        _t, _m = _DOCX[_p["slug"]]
        _p["content"] = (lambda t, m: lambda path, p, cfg: filegen.docx(path, cfg.BRAND, t, m))(_t, _m)

BUNDLE = dict(name="Bylineworks Studio Pass", tagline="Course + 11 tools to write, run and sell LinkedIn ghostwriting.",
              price=149, mrp=sum(p["mrp"] for p in PRODUCTS))

SITE = dict(
    lang="en",
    bar="Studio Pass: course + 11 tools for [[$149]]",
    kicker="LinkedIn ghostwriting with AI",
    h1=("Their voice.", "Your craft."),
    lead="Write LinkedIn posts for founders and executives — voice interviews, AI prompts that don't sound like AI, approval workflow, analytics, pricing and honest outreach. [[Course + 11 tools.]]",
    trust=["Instant download", "Client-safe workflow", "No growth promises"],
    hero_covers=["linkedin-ghostwriting-course", "voice-interview-kit", "ai-prompt-library-ghostwriters"],
    how_title="Capture. Draft. Approve.",
    steps=[("Capture the voice", "40-question interview and a voice profile every draft is checked against."),
           ("Draft with AI, edit like a pro", "Prompt library, 50 hooks and 12 formats — no invented facts."),
           ("Approve, publish, report", "Weekly workflow, calendar, analytics, pricing and proposals.")],
    products_title="1 course. 11 tools.",
    products_sub="Learn, write, run, sell — click any product to see inside.",
    bundle_points=["LinkedIn Ghostwriting Course", "All 11 tools (PDF, Excel, Word)", "12 AI prompts + 50 hooks", "Free updates"],
    faq_title="Questions",
    faq=[("Is ghostwriting honest?", "Yes, when the ideas and stories are the client's, they approve every word and post themselves. The ethics guide covers the boundaries."),
         ("Do I post from the client's account?", "No. LinkedIn asks members not to share passwords or accounts. Clients post themselves or use a scheduling tool they authorise."),
         ("Do I need to be a great writer?", "You need to be a good editor and interviewer. The prompts speed up drafting; the method keeps it sounding human."),
         ("Will clients get viral posts?", "No promises. The kit focuses on consistent, useful posts and honest tracking."),
         ("Which AI tool?", "Any — ChatGPT, Claude, Gemini or similar. Agree AI use with each client."),
         ("Refunds?", "If the files don't open or aren't as described, email us within 14 days.")],
    labels=dict(all="All", view="View", includes="What's inside", buy="Buy now", bundle_link="See the Studio Pass", nav_products="Products",
                nav_how="How it works", nav_bundle="Studio Pass", cta1="Browse the kit", save="Save", one_time="One-time payment · instant download",
                buy_bundle="Get the Studio Pass"),
    og_banner="og-image",
)

EDEL = "2024 Edelman–LinkedIn B2B Thought Leadership Impact Report"
POSTS = [
    dict(slug="launch", kind="pullquote", kicker="Special edition", head="Their voice. [[Your craft.]]", size=92, issue="Launch issue",
         quote="Busy experts have the ideas. You help them say it — [[in their own words]] — every week.", attr="The Bylineworks method"),
    dict(slug="quality-gap", kind="stat", kicker="The numbers", head="Buyers want it. [[Most of it is average.]]", size=74, issue="Data desk",
         stats=[("30%", "of B2B decision-makers call the overall quality of thought leadership they read mediocre"), ("13%", "rate it very good or excellent")], source=EDEL,
         body="That gap is the opportunity: experts with real insight, written up clearly, consistently and in their own voice."),
    dict(slug="anatomy", kind="anatomy", kicker="Anatomy of a post", head="What makes a post [[read]]", size=82, issue="Craft",
         parts=[("THE HOOK", "We almost lost our best client because of one [[sentence]] in a proposal.", "True, specific, makes sense alone in the feed."),
                ("THE BODY", "Three short paragraphs: what happened, what we changed, the new rule.", "Only details the client actually lived."),
                ("THE CLOSE", "What's one sentence you've rewritten that changed everything?", "Invite views, not 'agree?'")]),
    dict(slug="de-ai", kind="redline", kicker="The editor's desk", head="Make AI drafts sound [[human]]", size=80, issue="Craft",
         edits=[("In today's fast-paced world, leadership is a game-changer.", "Last Tuesday I cancelled our [[weekly all-hands]]. Here's why."),
                ("Here are 5 key takeaways to unlock your potential.", "Three things I'd tell my first-year self:"),
                ("We delve into the transformative power of feedback.", "Feedback works when it's [[specific and fast]].")]),
    dict(slug="method", kind="contents", kicker="In this issue", head="The [[5-step]] method", size=86, issue="Method",
         items=[("1", "Interview", "40 questions → a voice profile"), ("2", "Mine ideas", "From call transcripts, not thin air"), ("3", "Draft with AI", "Prompts with guardrails"),
                ("4", "Edit + approve", "Client signs off every word"), ("5", "Measure", "Pillars and formats that work")]),
    dict(slug="rules", kind="classifieds", kicker="House rules", head="Ghostwriting, [[the honest way]]", size=80, issue="Ethics", hi_box=0,
         ads=[("RULE 1", "Their ideas", "Stories and opinions come from the client. Never invent."), ("RULE 2", "Their approval", "Nothing posts without sign-off."),
              ("RULE 3", "Their account", "No password sharing. Clients post themselves."), ("RULE 4", "No bots", "No auto-DMs, auto-comments or pods.")]),
    dict(slug="hooks", kind="contents", kicker="Hook desk", head="Hooks that are [[true]]", size=86, issue="Craft",
         items=[("“", "I was wrong about [belief].", "Then show what changed"), ("“", "We said no to [opportunity].", "Then explain the principle"),
                ("“", "Myth: [myth]. Reality: [reality].", "Only if you can back it up"), ("“", "If I started again, I'd [change].", "Specific, not generic")]),
    dict(slug="workflow", kind="article", kicker="How it runs", head="A week with a [[client]]", size=86, issue="Workflow",
         body="Monday is a twenty-minute idea call. By Wednesday, three drafts sit in a shared doc, each with hook options and the facts to verify highlighted. Thursday the client edits; Friday they approve. Next week they post from their own account. Once a month, the analytics tracker shows which pillars and formats earned real conversation — and the plan adjusts.",
         pull="Nothing posts without the client's approval."),
    dict(slug="studio-pass", kind="offer", kicker="Subscribe", head="Course + 11 tools, [[one price]]", size=78, issue="Offer", cta="Get it"),
]
CAPTIONS = [
    "Busy experts have the ideas. Ghostwriters help them say it — in their own words — every week. ✍️\nBylineworks: LinkedIn ghostwriting with AI — course + 11 tools. Link in bio.\n#ghostwriting #linkedin #contentwriting",
    "30% of B2B decision-makers call most thought leadership mediocre; 13% rate it very good or excellent (2024 Edelman–LinkedIn report). That gap is the job.\n#thoughtleadership #b2bmarketing",
    "Anatomy of a post: a true, specific hook; a body built on real details; a close that invites views. Save this. 📌\n#linkedintips #copywriting",
    "Make AI drafts sound human: cut the clichés, add the real detail only your client knows.\n#aiwriting #editing",
    "The 5-step method: interview → mine ideas → draft with AI → edit + approve → measure.\n#ghostwriter #linkedincontent",
    "Ghostwriting, the honest way: their ideas, their approval, their account, no bots.\n#ethics #linkedin",
    "Hooks that are true beat hooks that are loud. 50 honest templates in the library.\n#hooks #writingtips",
    "A week with a client: Monday call, Wednesday drafts, Friday approval, they post. Nothing goes live unapproved.\n#freelancewriting #workflow",
    "Studio Pass: course + 11 tools for $149 — voice kit, prompts, hooks, calendar, workflow, analytics, pricing, proposal, outreach, ethics guide.\n#bylineworks #ghostwriting",
]
POSTING_NOTE = ("Posting plan: LinkedIn first (text posts + carousels of posts 3, 4, 5), then Instagram, X and Threads. Post 1 on launch day, then one a day. "
                "Use your own posts as proof — never publish client posts or names without written permission.")

ADS = [
    dict(slug="course", kind="product", product="linkedin-ghostwriting-course", head="Write for founders. [[In their voice.]]", size=72, cta="Get the course"),
    dict(slug="studio-pass", kind="offer", kicker="Subscribe", head="Course + 11 tools. [[$149]]", size=80, issue="Offer", cta="Get it"),
    dict(slug="quality-gap", kind="stat", dark=True, kicker="The numbers", head="The [[quality gap]] is your job", size=74, issue="Data desk",
         stats=[("30%", "of B2B decision-makers call most thought leadership mediocre"), ("13%", "call it very good or excellent")], source=EDEL),
    dict(slug="voice", kind="product", product="voice-interview-kit", head="40 questions. [[One voice.]]", size=80, cta="Get the kit"),
    dict(slug="prompts", kind="product", product="ai-prompt-library-ghostwriters", head="AI drafts that [[don't sound like AI]]", size=68, cta="Get the prompts"),
    dict(slug="de-ai", kind="redline", kicker="The editor's desk", head="Edit like [[a human]]", size=88, issue="Craft",
         zoom=1.4,
         edits=[("Unlock your potential with these 5 game-changing tips.", "Three things I'd tell my [[first-year self]]:"),
                ("In today's fast-paced world…", "Last Tuesday I cancelled our weekly all-hands.")]),
    dict(slug="hooks", kind="product", product="hook-post-format-library", head="[[50 hooks]], all true", size=82, cta="Get the library"),
    dict(slug="ethics", kind="product", product="ethics-platform-rules-guide", head="No passwords. [[No bots.]]", size=78, cta="Get the guide"),
    dict(slug="pricing", kind="product", product="pricing-packages-calculator", dark=True, head="Price retainers [[properly]]", size=78, cta="Get the calculator"),
]
AD_COPY = [
    ("Learn LinkedIn ghostwriting with AI: voice capture, drafting that sounds human, workflow, analytics and selling. 8 modules.", "LinkedIn Ghostwriting Course", "Learn more"),
    ("Course + 11 tools: voice kit, 12 AI prompts, 50 hooks, calendar, approval workflow, analytics, pricing, proposal, outreach, ethics guide. $149.", "Bylineworks Studio Pass", "Shop now"),
    ("30% of B2B decision-makers call most thought leadership mediocre (2024 Edelman–LinkedIn report). Help experts do better.", "The quality gap", "Learn more"),
    ("40 interview questions and a voice profile — drafts that sound like your client.", "Voice Interview Kit", "Shop now"),
    ("12 prompts from transcript to final post, with a de-AI pass and fact-check prompt.", "AI Prompt Library for Ghostwriters", "Shop now"),
    ("Turn generic AI drafts into specific, human posts — the editor's method.", "Edit like a human", "Learn more"),
    ("50 honest hook templates and 12 post formats.", "Hook & Post Format Library", "Shop now"),
    ("Account access, automation, AI use and confidentiality — ghostwriting done right.", "Ethics, Disclosure & Platform Rules Guide", "Shop now"),
    ("Hours per post, calls and admin vs price — margin and verdict per client.", "Pricing & Packages Calculator", "Shop now"),
]
AD_NOTE = ("Campaign: Sales (or Leads → landing page). US, UK, CA, AU, IE, 24–50, interests: copywriting, freelance writing, content marketing, LinkedIn (or Advantage+). "
           "$20–40/day; start with ads 01, 02, 03, 05. No income claims; no client names or screenshots of client posts.")

RESEARCH_SUMMARY = ("**Why this niche:** LinkedIn has 1B+ members and B2B buyers value thought leadership but rate most of it as mediocre (Edelman–LinkedIn 2024). "
                    "Founders hire ghostwriters; AI speeds drafting but sounds generic without a method. Bylineworks is a voice-first, ethics-first kit.")
LAUNCH_LOCAL = ""
LAUNCH_INTL = """1. **Checkout** — create the 12 products + Studio Pass on Gumroad / Lemon Squeezy / Payhip; upload files from `01-Products`.
2. **Website** — replace the `#buy-<slug>` links in `02-Website/index.html` with your checkout links, then drag the folder onto app.netlify.com/drop.
3. **Proof** — post 3×/week on your own LinkedIn using the method for 4 weeks before running ads.
4. **Socials** — logo + banners from `03-Logo-and-Banners`; post the 9 posts with captions (LinkedIn first).
5. **Ads** — ads 01, 02, 03, 05 (`Ad-Copy.pdf`), Sales objective, $20–40/day."""
OPEN_ITEMS = ("- Name check: web search found no product named 'Bylineworks' (3 Dec 2026); do a trademark check.\n"
              "- Domain bylineworks.co and handles not purchased; checkout links are `#buy-<slug>` placeholders.\n"
              "- LinkedIn's terms change — re-read the User Agreement before updates. Not affiliated with LinkedIn.")
