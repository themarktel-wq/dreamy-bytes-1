"""Setup 18 — Replywright (International): AI cold outreach system — lists, AI personalisation, copy, deliverability, follow-ups. Concept: brutalist."""
import filegen

BRAND = dict(
    name="Replywright", wordmark="replywright", domain="replywright.com", market="intl", concept="brutalist",
    extra_fonts=["Archivo:wght@500;700;800;900", "Space Mono:wght@400;700"],
    tagline="Cold outreach that earns replies — AI research, human judgement",
    promise="A cold outreach system: course, ICP & list builder, lead research guide, AI personalisation prompts, cold email copy library, follow-up sequence planner, reply scripts, deliverability checklist, compliance guide, campaign metrics tracker, pricing calculator and a 30-day launch plan.",
    name_story="'Reply' + 'wright' (a maker, as in playwright) — someone who crafts emails people actually answer.",
    primary="#FF5DA2", accent="#5B8CFF", highlight="#FFE14D", green="#3BE08A", ink="#000000", paper="#FFF8E7", soft="#FFE9B8",
    display_font="Archivo", handle="@replywright",
    support="Questions? Reply to your receipt email — we answer within 1 business day.",
    license_note="Personal/agency licence: use with your own campaigns and clients. Reselling or sharing the kit files is not allowed.",
    contact_line="hello@replywright.com",
    banner_line="Fewer emails. [[More replies.]]",
    banner_sub="AI cold outreach system · course + 11 tools",
    banners={"x-header": (1500, 500), "youtube-banner": (2560, 1440), "og-image": (1200, 630), "linkedin-banner": (1584, 396)},
)

CATEGORIES = {"learn": "Learn", "list": "Lists", "write": "Write", "run": "Run"}
CAT_STYLE = {"learn": ("#FFE14D", "#000", "#FF5DA2"), "list": ("#5B8CFF", "#000", "#FFE14D"),
             "write": ("#FF5DA2", "#000", "#3BE08A"), "run": ("#3BE08A", "#000", "#5B8CFF")}

COURSE = """
# Course map
8 modules, each ending with an **assignment**. Goal: run cold outreach that's relevant, legal and deliverable — small, well-researched lists, AI-assisted personalisation you check by hand, honest follow-ups and clean metrics.

> You need: a business email on a domain you control, a spreadsheet, an AI assistant (ChatGPT, Claude, Gemini or similar) and a sending tool or plain inbox. No scraping of personal data you're not allowed to use.

## Module 1 — What cold outreach is (and isn't)
- One relevant message to the right person at a business, with a clear reason you're writing **to them**.
- Not: mass blasts, misleading subject lines, purchased lists of unknown origin.
- Results vary by offer, market and list quality. No reply-rate promises.

**Assignment:** write one sentence: who you help, with what result, and why now.

## Module 2 — Ideal customer and lists
**Ideal Customer & List Builder**: define fit (industry, size, region) and a **signal** (hiring, new location, funding, launch). Score each lead A/B/C. Small lists of A-leads beat big lists.

## Module 3 — Research and signals
**Lead Research & Signals Guide**: where public business signals live (company news, job posts, press releases, product pages) and what not to use.

## Module 4 — AI personalisation, human-checked
**AI Personalisation Prompts**: turn research notes into one specific opening line and a relevant reason. Rule: AI drafts, you verify every fact. Never invent mutual connections, compliments or details.

## Module 5 — Copy that gets replies
**Cold Email Copy Library**: short frameworks (observation → problem → offer → easy ask), subject lines, CTAs. Plain text, under ~120 words, one ask.

## Module 6 — Follow-ups and replies
**Follow-up Sequence Planner** + **Reply Handling Scripts**: 3–5 touches over ~2 weeks, each adding value; stop at the first "no".

## Module 7 — Deliverability and compliance
**Deliverability Setup Checklist**: authentication (SPF, DKIM, DMARC), domains, volumes, list hygiene; Google's sender guidelines ask senders to keep spam rates below 0.1% and never reach 0.3%.
**Compliance Guide**: CAN-SPAM, GDPR/UK GDPR and CASL basics — general information, not legal advice.

## Module 8 — Measure and scale (or sell it as a service)
**Campaign Metrics Tracker**, **Pricing Calculator**, **30-Day Launch Plan**.

---
# Honest notes
- Respect opt-outs immediately. Keep records of where each lead came from.
- Laws differ by country; get local advice for regulated industries or large programmes.
"""

RESEARCH = """
# Lead Research & Signals Guide
## Good public business signals
| Signal | Where | Angle |
|---|---|---|
| Hiring for a role | Company careers page, job boards | "Teams adding X usually face Y" |
| New location / expansion | Press releases, company news | Setup/scale problems |
| Product launch | Company blog, changelog | Launch-stage needs |
| Funding announcement | Press, company site | Growth plans |
| Tech change | Public job posts mentioning tools | Integration/migration |
| Event talk / article | Conference pages, company blog | Reference their idea |

## 10-minute research routine (per A-lead)
1. Company site: what they sell, to whom.
2. News/blog: anything in the last 90 days?
3. Careers page: what roles are open?
4. The person's public professional profile: role, time in role.
5. Write 3 notes: signal, likely problem, why you.

## Don't use
- Personal life details (family, health, home address, personal social posts).
- Data from sources whose terms forbid it, or bought lists you can't trace.
- Anything you can't verify.

## Record keeping
Log source + date for each lead (needed for GDPR-style "where did you get my data?" questions).
"""

PERSONAL = """
# AI Personalisation Prompts
Paste your **offer block** first. Replace [brackets]. Verify every fact the AI outputs.

## Offer block
```
I help [who] achieve [result] by [how]. Proof I can share: [real, permitted proof or none].
Tone: plain, friendly, short. No flattery, no hype, no invented facts.
```

## 1. Research → notes
"From these notes about [Company] (copied from their site/news): [notes]. List: the most relevant recent signal, one likely problem it creates for a [role], and one question I could ask. Only use the notes."

## 2. Opening line
"Write 3 opening lines (max 22 words) that reference this signal: [signal]. Specific, not complimentary. No 'I hope this finds you well'."

## 3. Relevance bridge
"Connect the signal to my offer in one sentence, without claiming results I haven't listed."

## 4. Full first email
"Write a cold email under 110 words: opening line, problem, offer in one sentence, one low-effort ask (e.g. 'worth a look?'). Plain text. Add a one-line opt-out: 'Not relevant? Reply no and I won't follow up.'"

## 5. Subject lines
"Give 8 subject lines, 2–5 words, lowercase, specific to [signal]. No clickbait, no 'Re:' or 'Fwd:' tricks."

## 6. Follow-ups
"Write follow-ups for day 3, 7 and 14. Each adds something new (a resource, a question, a short example). Final one closes the loop politely."

## 7. Batch mode (spreadsheet)
"For each row (company, signal, role), write an opening line in column D. If the signal is empty or unclear, write NEEDS RESEARCH instead of guessing."

## 8. Quality check
"Review this email: flag any claim that isn't supported by my notes, anything that sounds templated, and any spam-trigger phrasing."

## 9. Reply classifier
"Classify these replies as Interested / Not now / Not interested / Unsubscribe / Wrong person / Out of office, and suggest a next step for each."

## 10. Tone variants
"Rewrite this email for a [founder / ops manager / marketing lead] — same facts, different emphasis."

## Guardrails
- Don't paste personal data into AI tools unless your privacy notice and tool settings allow it.
- If the AI invents a detail, delete it. Never send unchecked batches.
"""

COPY = """
# Cold Email Copy Library
## 6 frameworks
1. **Observation → Problem → Offer → Ask**
2. **Question → Context → Offer → Ask**
3. **Peer example → Relevance → Ask** (only real, permitted examples)
4. **Resource first** — share something useful, then a soft ask
5. **Problem list** — 3 short bullets they might recognise, ask which applies
6. **Referral ask** — "Who handles [x]? Happy to send it their way."

## 20 subject lines (patterns)
your [new site/role/launch] · [topic] at [company] · quick question about [x] · [signal] → [area] · idea for [team] · [city] depot · after [event] · [role] hiring · re your [article] (only if it's real) · [problem] question · scheduling at [company] · [metric] in [area] · onboarding [x] · [tool] migration · for [first name] · question for [team] · [product] launch · [quarter] plans · small idea · [topic] checklist

## 15 calls to action
Worth a look? · Open to a 15-minute call next week? · Should I send the 1-page version? · Who's the right person for this? · Is this on your radar this quarter? · Want the checklist? · Am I off base? · Would a short example help? · Reply "yes" and I'll send details. · Is [problem] a priority or not right now? · Happy to share how others handle it — useful? · Shall I close the loop? · Worth exploring? · Any interest? · Better timing next quarter?

## Sample (Observation → Problem → Offer → Ask)
Subject: your leeds depot
Hi [Name] — saw the Leeds depot opening in your March hiring post. Teams adding a site often hit scheduling clashes in the first few weeks. We set up shift templates and handover checklists for multi-site ops teams. Worth a 15-minute look?
[Signature with full name, company, postal address]
Not relevant? Reply "no" and I won't follow up.

## Rules
- One person, one reason, one ask. Plain text. No attachments on first email.
- Never fake "Re:", fake urgency or invented familiarity.
"""

DELIV = """
# Deliverability Setup Checklist
Check your providers' current documentation — requirements change.

## 1. Domain & authentication
[ ] Send from a domain you own (consider a separate outreach subdomain/domain that clearly belongs to you)
[ ] SPF record published
[ ] DKIM signing enabled
[ ] DMARC record published (start with p=none and monitor reports)
[ ] Custom tracking domain if your tool uses link tracking (or turn tracking off)

## 2. Google & Yahoo sender guidelines (bulk senders)
[ ] Authenticate (SPF/DKIM/DMARC per their docs)
[ ] Keep user-reported spam rate below 0.1%; never let it reach 0.3% (Google Email sender guidelines)
[ ] Easy unsubscribe; one-click unsubscribe headers for marketing/promotional mail
[ ] Monitor with Google Postmaster Tools

## 3. Mailbox hygiene
[ ] Real sender name and reply-able address
[ ] Signature with company and postal address
[ ] Start with low daily volumes per mailbox and increase gradually
[ ] Plain text, few links, no attachments on first touch

## 4. List hygiene
[ ] Verify emails before sending; remove hard bounces immediately
[ ] Remove role/catch-all addresses you can't verify
[ ] Suppression list for opt-outs, shared across all mailboxes/tools

## 5. Monitoring (Campaign Metrics Tracker)
[ ] Bounce rate per campaign — pause and clean the list if it climbs above your threshold
[ ] Replies of "spam"/complaints — stop and review targeting
[ ] Placement tests before big sends

## Red flags
Purchased lists · misleading subjects · images-only emails · sudden volume spikes · ignoring opt-outs
"""

COMPLIANCE = """
# Compliance Guide: CAN-SPAM, GDPR, CASL basics
General information, not legal advice. Laws change; for regulated sectors or big programmes, get local legal advice.

## United States — CAN-SPAM (FTC)
- Don't use false or misleading header information or deceptive subject lines.
- Identify the message as an ad (where applicable) and include your valid physical postal address.
- Tell recipients how to opt out, and honour opt-outs promptly (the FTC guide says within 10 business days).
- You're responsible even if you hire someone else to send.

## EU / UK — GDPR, UK GDPR, ePrivacy / PECR
- B2B outreach often relies on **legitimate interest**: document a balancing test, keep it relevant to the person's role.
- Rules for emailing individuals vs corporate addresses differ by country (e.g. UK PECR treats corporate subscribers differently from sole traders).
- Be transparent: who you are, where you got their data, how to object. Respond to objections and data requests.
- Keep records of data sources; minimise data.

## Canada — CASL
- Generally requires consent (express or implied) for commercial electronic messages, with identification and unsubscribe.
- Implied consent can come from conspicuous publication of a business address with no "no unsolicited messages" statement, if the message is relevant to their role — check details.

## Practical rules for every campaign
1. Real identity, real address, honest subject.
2. One-line opt-out in every email; honour immediately; shared suppression list.
3. Relevant to the recipient's business role.
4. Log source + date for each contact.
5. Delete data you no longer need.
"""

REPLIES = """
# Reply Handling Scripts

## Interested
"Great — here are two times: [A] or [B] (your time zone). Or pick one here: [link]. I'll send a short agenda."

## Not now
"Thanks for letting me know. Mind if I check back in [month]? If something changes, just reply here."

## Not interested
"Understood — thanks for replying. I won't follow up." → add to suppression list.

## Unsubscribe / stop
No reply needed (or a one-line confirmation). Add to suppression list immediately, across all tools.

## Wrong person
"Thanks! Who'd be the right person for [topic]? Happy to keep it short."

## Price question
"Depends on [scope]. Typical range is [range]. A 15-minute call is the fastest way to give you a real number."

## Objection: "Send more info"
"Sure — here's a 1-page overview: [link]. Which part matters most for you: [a], [b] or [c]?"

## Objection: "We already use [competitor/in-house]"
"Makes sense. Most teams we talk to do. Is there one part of it you'd improve if you could?"

## Out of office
Pause the sequence; resume after the return date.

## Complaint ("how did you get my email?")
"I found your work address on [source] on [date] and wrote because of [reason]. I've removed your details and won't contact you again." → remove, log.

## Reply tracker columns
Date · Lead · Category · Next step · Due · Owner
"""


def icp(path, p, cfg):
    ex = [["Example Logistics Co.", "example.com", "Logistics", 120, "UK", "Hiring ops managers", "Ops lead", "Yes", "Yes", "Yes", "Yes", None, None],
          ["Example SaaS Ltd", "example.org", "Software", 35, "US", "", "Founder", "Yes", "No", "Yes", "No", None, None],
          ["Example Clinic Group", "example.net", "Healthcare", 400, "IE", "New location", "Practice manager", "No", "Yes", "Yes", "Yes", None, None]]
    filegen.xlsx(path, cfg.BRAND, "Ideal Customer & List Builder", [
        dict(name="Leads", intro="Each lead scores 25 per 'Yes' (industry fit, size fit, region fit, recent signal). A = 75+, B = 50+, C = rest. Example rows are fictional — delete them. Log your source.",
             headers=["Company", "Website", "Industry", "Employees", "Region", "Signal (public)", "Contact role", "Industry fit?", "Size fit?", "Region fit?", "Signal?", "Fit score", "Priority", "Source + date"],
             rows=[r + [""] for r in ex], fill_rows=97, widths=[26, 18, 14, 10, 8, 26, 18, 10, 9, 10, 9, 9, 9, 22],
             dropdowns={"H": ["Yes", "No"], "I": ["Yes", "No"], "J": ["Yes", "No"], "K": ["Yes", "No"]},
             formulas={"L": '=IF(A{r}="","",25*COUNTIF(H{r}:K{r},"Yes"))', "M": '=IF(A{r}="","",IF(L{r}>=75,"A",IF(L{r}>=50,"B","C")))'},
             highlight_rules={"M": ("equal", '"A"', "D4F7E2")}),
        dict(name="ICP", intro="Define your ideal customer before building lists.", headers=["Question", "Your answer"],
             rows=[["Industries", ""], ["Company size (employees)", ""], ["Regions", ""], ["Buyer role(s)", ""], ["Problem you solve", ""], ["Signals that mean 'now'", ""], ["Disqualifiers", ""]],
             widths=[30, 60]),
    ])


def sequence(path, p, cfg):
    steps = [[1, 0, "Email", "First touch: signal + problem + one ask", ""], [2, 3, "Email (reply in thread)", "Short bump with one new detail", ""],
             [3, 7, "Email", "Useful resource / example", ""], [4, 10, "Profile view / connect (manual, optional)", "Only if relevant; no automation", ""],
             [5, 14, "Email", "Close the loop politely", ""]]
    filegen.xlsx(path, cfg.BRAND, "Follow-up Sequence Planner", [
        dict(name="Sequence", intro="Put the start date in Settings!B5. Send dates fill in. Stop the sequence at any reply, opt-out or bounce.",
             headers=["Step", "Day", "Channel", "Purpose", "Subject / angle", "Send date"], rows=[s + [None] for s in steps], fill_rows=5,
             widths=[6, 6, 30, 40, 30, 12], date_cols=["F"], formulas={"F": '=IF(B{r}="","",Settings!$B$5+B{r})'}),
        dict(name="Settings", intro="Campaign start date.", headers=["Setting", "Value"], rows=[["Start date", "2026-12-07"]], widths=[20, 14], date_cols=["B"]),
    ])


def metrics(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Campaign Metrics Tracker", [
        dict(name="Campaigns", intro="One row per campaign. Rates use 'Sent' as the base. Health compares against YOUR thresholds in Settings (adjust them). Example rows are fictional.",
             headers=["Campaign", "Sent", "Bounced", "Replies", "Positive", "Meetings", "Opt-outs", "Bounce %", "Reply %", "Positive %", "Meeting %", "Health"],
             rows=[["Example: Ops leads UK (A-list)", 180, 3, 14, 5, 2, 1] + [None] * 5, ["Example: Broad SaaS list", 600, 41, 6, 1, 0, 9] + [None] * 5,
                   ["Example: Clinic groups IE", 120, 2, 2, 0, 0, 0] + [None] * 5],
             fill_rows=37, widths=[32, 8, 9, 9, 9, 9, 9, 10, 9, 10, 10, 13],
             formulas={"H": '=IF(OR(A{r}="",B{r}=""),"",IFERROR(C{r}/B{r},""))', "I": '=IF(OR(A{r}="",B{r}=""),"",IFERROR(D{r}/B{r},""))',
                       "J": '=IF(OR(A{r}="",B{r}=""),"",IFERROR(E{r}/B{r},""))', "K": '=IF(OR(A{r}="",B{r}=""),"",IFERROR(F{r}/B{r},""))',
                       "L": '=IF(OR(A{r}="",B{r}=""),"",IF(H{r}>Settings!$B$5,"FIX LIST",IF(I{r}<Settings!$B$6,"REWRITE","OK")))'},
             pct_cols=["H", "I", "J", "K"], highlight_rules={"L": ("equal", '"FIX LIST"', "F8D7DA")}, totals={"B": "sum", "C": "sum", "D": "sum", "E": "sum", "F": "sum", "G": "sum"}),
        dict(name="Settings", intro="Your own thresholds — not industry benchmarks. Adjust after a few campaigns.", headers=["Setting", "Value"],
             rows=[["Max bounce rate", 0.03], ["Min reply rate", 0.02]], widths=[22, 10], pct_cols=["B"]),
    ])


def pricing(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Outreach Service Pricing Calculator", [
        dict(name="Clients", intro="For agencies/freelancers selling outreach as a service. One row per client/package. Example rows are fictional.",
             headers=["Client / package", "Monthly price", "Leads researched / mo", "Minutes per lead", "Copy + setup hrs / mo", "Reporting + calls hrs", "Hourly value", "Tools / data per mo",
                      "Hours / month", "Monthly cost", "Margin", "Margin %", "Verdict"],
             rows=[["Example: Starter (200 leads)", 1500, 200, 6, 6, 3, 50, 150, None, None, None, None, None],
                   ["Example: Growth (400 leads)", 3200, 400, 5, 8, 4, 50, 250, None, None, None, None, None],
                   ["Example: Done-for-you (600 leads)", 5500, 600, 5, 10, 6, 50, 400, None, None, None, None, None]],
             fill_rows=17, widths=[32, 12, 12, 10, 12, 12, 10, 12, 11, 12, 10, 9, 13],
             formulas={"I": '=IF(A{r}="","",C{r}*D{r}/60+E{r}+F{r})', "J": '=IF(A{r}="","",I{r}*G{r}+H{r})', "K": '=IF(A{r}="","",B{r}-J{r})',
                       "L": '=IF(A{r}="","",IFERROR(K{r}/B{r},""))', "M": '=IF(A{r}="","",IF(L{r}<Settings!$B$5,"RAISE PRICE",IF(L{r}<Settings!$B$6,"OK","HEALTHY")))'},
             pct_cols=["L"], money_cols=["B", "G", "H", "J", "K"], money_fmt='"$"#,##0', highlight_rules={"M": ("equal", '"RAISE PRICE"', "F8D7DA")}),
        dict(name="Settings", intro="Minimum and target margin above your hourly value.", headers=["Setting", "Value"], rows=[["Minimum margin", 0.15], ["Target margin", 0.3]], widths=[22, 10], pct_cols=["B"]),
    ])


def plan30(path, p, cfg):
    plan = ["Module 1: one-sentence offer", "Module 2: write your ICP", "List: 50 companies", "Score leads A/B/C", "Module 3: research 10 A-leads",
            "Module 7: domain + SPF/DKIM/DMARC", "Suppression list + signature", "Module 4: offer block + prompts", "Opening lines for 10 leads", "Module 5: write email v1",
            "Peer review + quality check prompt", "Module 6: plan follow-ups", "Reply scripts ready", "Compliance guide check", "Send batch 1 (small)",
            "Research 15 more A-leads", "Handle replies", "Send batch 2", "Day-3 follow-ups", "Metrics tracker update",
            "Rewrite weakest part", "Send batch 3", "Day-7 follow-ups", "Book calls", "Review bounces + opt-outs",
            "Day-14 close-the-loop", "Module 8: metrics review", "Pricing (if selling service)", "Write playbook v2", "Plan next 30 days"]
    filegen.xlsx(path, cfg.BRAND, "30-Day Outbound Launch Plan", [
        dict(name="Plan", intro="30 days, one milestone a day. Put your start date in B5 — the rest fills in. Keep volumes small while you learn.",
             headers=["Day", "Date", "Milestone", "Hours", "Done?", "Notes"],
             rows=[[i, "2026-12-07" if i == 1 else f"=B{3 + i}+1", t, 2 if i % 4 else 3, "No", ""] for i, t in enumerate(plan, 1)],
             date_cols=["B"], widths=[6, 12, 36, 8, 8, 30], dropdowns={"E": ["Yes", "No"]},
             totals={"D": "sum", "E": '=TEXT(COUNTIF(E{a}:E{b},"Yes")/30,"0%")&" done"'}),
    ])


PRODUCTS = [
    dict(id=1, slug="cold-outreach-course", name="Cold Outreach Course", cat="learn", fmt="pdf", price=79, mrp=149, badge="Start here",
         tagline="8 modules — lists, research, AI personalisation, copy, deliverability.",
         desc="Relevant, legal, deliverable outreach: ICP and lists, research, AI-assisted personalisation you verify, copy, follow-ups, compliance and metrics.",
         outcomes=["A repeatable system", "Cleaner lists", "Honest metrics"], includes=["8 modules", "Assignments", "Honest notes", "System map"], content=COURSE),
    dict(id=2, slug="icp-list-builder", name="ICP & List Builder", cat="list", fmt="xlsx", price=29, mrp=59, badge="Popular",
         tagline="Score every lead A/B/C on fit and a real signal.",
         desc="Lead sheet with fit dropdowns, auto score and priority, plus an ICP worksheet and a source log column.",
         outcomes=["Smaller, better lists", "Clear priorities", "Source records"], includes=["100-lead sheet", "Fit score", "ICP worksheet"], content=icp),
    dict(id=3, slug="lead-research-signals-guide", name="Lead Research Guide", cat="list", fmt="pdf", price=29, mrp=59,
         tagline="Public business signals, a 10-minute routine, what not to use.",
         desc="Six signal types and angles, a per-lead research routine, a do-not-use list and record keeping.",
         outcomes=["Real reasons to write", "Faster research", "Privacy-safe"], includes=["Signals table", "10-min routine", "Don't-use list"], content=RESEARCH),
    dict(id=4, slug="ai-personalisation-prompts", name="AI Personalisation Prompts", cat="write", fmt="pdf", price=39, mrp=79, badge="Popular",
         tagline="Research notes → opening lines → full email. You verify.",
         desc="An offer block and 10 prompts from notes to subject lines, follow-ups, batch mode and quality checks — with guardrails against invented facts.",
         outcomes=["Specific first lines", "Faster drafting", "No invented facts"], includes=["Offer block", "10 prompts", "Batch mode", "Guardrails"], content=PERSONAL),
    dict(id=5, slug="cold-email-copy-library", name="Cold Email Copy Library", cat="write", fmt="pdf", price=29, mrp=59,
         tagline="6 frameworks, 20 subject patterns, 15 CTAs, a full sample.",
         desc="Short frameworks, subject line patterns and low-effort calls to action, plus a sample email and copy rules.",
         outcomes=["Shorter emails", "Clear asks", "Less templated"], includes=["6 frameworks", "20 subjects", "15 CTAs"], content=COPY),
    dict(id=6, slug="follow-up-sequence-planner", name="Follow-up Sequence Planner", cat="write", fmt="xlsx", price=19, mrp=39,
         tagline="5 steps over 14 days — send dates from one start date.",
         desc="Step, day, channel, purpose and angle with auto send dates and a stop rule.",
         outcomes=["Consistent follow-ups", "No over-sending", "Clear timing"], includes=["5-step plan", "Auto dates", "Stop rules"], content=sequence),
    dict(id=7, slug="deliverability-checklist", name="Deliverability Checklist", cat="run", fmt="pdf", price=29, mrp=59, badge="Must-have",
         tagline="SPF, DKIM, DMARC, spam-rate limits, list hygiene.",
         desc="Domain and authentication, Google/Yahoo sender guidelines, mailbox and list hygiene, monitoring and red flags.",
         outcomes=["Inbox, not spam", "Protected domain", "Clean lists"], includes=["5 sections", "Sender guidelines", "Red flags"], content=DELIV),
    dict(id=8, slug="compliance-guide", name="Compliance Guide", cat="run", fmt="pdf", price=29, mrp=59,
         tagline="CAN-SPAM, GDPR/UK GDPR and CASL basics — general info.",
         desc="What each law generally expects for B2B outreach, plus five practical rules for every campaign. Not legal advice.",
         outcomes=["Fewer risks", "Respected opt-outs", "Clear records"], includes=["US · EU/UK · Canada", "5 practical rules", "Record keeping"], content=COMPLIANCE),
    dict(id=9, slug="campaign-metrics-tracker", name="Campaign Metrics Tracker", cat="run", fmt="xlsx", price=29, mrp=59,
         tagline="Bounce, reply, positive and meeting rates with a health flag.",
         desc="Campaign rows with auto rates and a FIX LIST / REWRITE / OK flag against your own thresholds.",
         outcomes=["Spot list problems", "Know what to fix", "Honest reporting"], includes=["40-campaign log", "Auto rates", "Health flag"], content=metrics),
    dict(id=10, slug="reply-handling-scripts", name="Reply Handling Scripts", cat="write", fmt="docx", price=19, mrp=39,
         tagline="Interested, not now, no, wrong person, complaints.",
         desc="Editable replies for every common response, including how to handle 'how did you get my email?' and a reply tracker.",
         outcomes=["Faster replies", "Polite exits", "Clean suppression"], includes=["10 scripts", "Complaint reply", "Tracker columns"], content=None),
    dict(id=11, slug="outreach-pricing-calculator", name="Outreach Pricing Calculator", cat="run", fmt="xlsx", price=29, mrp=59,
         tagline="Sell outreach as a service — margin per client.",
         desc="Leads, research minutes, setup and reporting hours, tools and price give margin and a RAISE PRICE / OK / HEALTHY verdict.",
         outcomes=["No underpriced retainers", "Clear packages", "Confident quotes"], includes=["20-row sheet", "Verdict formula", "Settings"], content=pricing),
    dict(id=12, slug="30-day-outbound-plan", name="30-Day Outbound Plan", cat="learn", fmt="xlsx", price=19, mrp=39,
         tagline="Setup first, small batches, then review.",
         desc="The course as a 30-day schedule with hours, auto dates and progress.",
         outcomes=["Daily focus", "Safe ramp-up", "First calls"], includes=["30 milestones", "Auto dates", "Progress"], content=plan30),
]
for _p in PRODUCTS:
    if _p["slug"] == "reply-handling-scripts":
        _p["content"] = lambda path, p, cfg: filegen.docx(path, cfg.BRAND, "Reply Handling Scripts", REPLIES)

BUNDLE = dict(name="Replywright System Pass", tagline="Course + 11 tools for relevant, legal, deliverable cold outreach.",
              price=149, mrp=sum(p["mrp"] for p in PRODUCTS))

SITE = dict(
    lang="en",
    bar="System Pass: course + 11 tools for [[$149]]",
    kicker="AI cold outreach system",
    h1=("Fewer emails.", "More replies."),
    lead="Small, researched lists. AI-assisted first lines you verify. Short copy, honest follow-ups, authentication and compliance basics. [[Course + 11 tools.]]",
    trust=["Instant download", "Deliverability first", "No reply-rate promises"],
    hero_covers=["cold-outreach-course", "ai-personalisation-prompts", "deliverability-checklist"],
    how_title="List. Write. Land.",
    steps=[("List with a reason", "ICP scoring and public business signals — A-leads only."),
           ("Write like a human", "AI personalisation prompts, copy library, follow-ups and reply scripts."),
           ("Land in the inbox", "SPF/DKIM/DMARC, spam-rate limits, compliance and metrics.")],
    products_title="1 course. 11 tools.",
    products_sub="Learn, lists, write, run — click any product to see inside.",
    bundle_points=["Cold Outreach Course", "All 11 tools (PDF, Excel, Word)", "10 AI prompts + 6 frameworks", "Free updates"],
    faq_title="Questions",
    faq=[("Is cold email legal?", "In many places B2B outreach is allowed with conditions (honest identity, address, opt-out, relevance; consent rules in some countries). The compliance guide covers basics — not legal advice."),
         ("Does AI write everything?", "No. AI drafts from your research notes; you verify every fact and send in small batches."),
         ("What reply rate will I get?", "No promises — it depends on offer, list and market. The tracker shows what to fix."),
         ("Do I need a special tool?", "No. A business inbox and a spreadsheet are enough to start. Sending tools help at higher volume."),
         ("Can I sell this as a service?", "Yes — the pricing calculator helps you price retainers."),
         ("Refunds?", "If the files don't open or aren't as described, email us within 14 days.")],
    labels=dict(all="All", view="View", includes="What's inside", buy="Buy now", bundle_link="See the System Pass", nav_products="Products",
                nav_how="How it works", nav_bundle="System Pass", cta1="Browse the kit", save="Save", one_time="One-time payment · instant download",
                buy_bundle="Get the System Pass"),
    og_banner="og-image",
)

GOOG = "Google Email sender guidelines FAQ (support.google.com/mail/answer/14229414)"
POSTS = [
    dict(slug="launch", kind="shout", tag="launch", no="01/09", head="Fewer emails. [[More replies.]]", size=128,
         sub="An AI cold outreach system — researched lists, human-checked personalisation, clean deliverability.", chips=["List", "Personalise", "Send", "Follow up"]),
    dict(slug="spam-rate", kind="stat", tag="deliverability", no="02/09", head="Two numbers to [[know]]", size=112,
         stats=[("<0.1%", "spam rate Google asks bulk senders to stay under"), ("0.3%", "the rate Google says never to reach")], source=GOOG,
         body="Small, relevant lists keep complaints low. Blasts don't."),
    dict(slug="email", kind="email", tag="anatomy", no="03/09", head="A cold email [[that works]]", size=104, bg="#FFE14D", hc="#FF5DA2",
         to="ops lead · regional logistics co.", subject="your leeds depot",
         body=["Saw the Leeds depot opening in your [[March hiring post]].", "Teams adding a site often hit scheduling clashes in week two.",
               "We set up shift templates for multi-site ops teams. Worth a 15-minute look?"], note="1 reason · 1 problem · 1 ask"),
    dict(slug="versus", kind="versus", tag="copy", no="04/09", head="Spam vs [[relevant]]", size=120,
         left=("Spam", ["10,000 bought emails", "'Hope you're well'", "Fake 'Re:' subject", "Invented compliments", "No opt-out"]),
         right=("Relevant", ["200 researched A-leads", "A real public signal", "Honest subject", "Facts you verified", "One-line opt-out"])),
    dict(slug="sequence", kind="sequence", tag="follow-ups", no="05/09", head="Follow up. [[Don't pester.]]", size=104, bg="#5B8CFF", hc="#FFE14D",
         steps=[("Day 0", "First touch", "signal + problem + one ask"), ("Day 3", "Bump", "one new detail, same thread"), ("Day 7", "Value", "a resource or example"),
                ("Day 14", "Close loop", "polite exit — stop at any 'no'")]),
    dict(slug="auth", kind="rules", tag="setup", no="06/09", head="Before you [[send]]", size=120,
         rules=[("SPF", "say which servers can send for you"), ("DKIM", "sign your messages"), ("DMARC", "publish a policy, start at p=none"),
                ("Opt-out", "every email, honoured fast"), ("Small batches", "ramp volume gradually")], source="Check your providers' docs — requirements change."),
    dict(slug="system", kind="grid", tag="system", no="07/09", head="The [[4-part]] system", size=116,
         tiles=[("List", "ICP score + real signal"), ("Personalise", "AI drafts, you verify"), ("Send", "authenticated, small batches"), ("Follow up", "3–5 touches, then stop")]),
    dict(slug="ai-rule", kind="shout", tag="ai rule", no="08/09", head="AI drafts. [[You verify.]]", size=132, bg="#FF5DA2", hc="#FFE14D",
         sub="Never invent a mutual connection, a compliment or a result. If you can't check it, cut it.", chips=["No fake Re:", "No fake facts", "No blasts"]),
    dict(slug="pass", kind="offer", tag="offer", no="09/09", head="Course + 11 tools. [[$149]]", size=104, cta="Get it"),
]
CAPTIONS = [
    "Fewer emails. More replies. ✉️\nReplywright: an AI cold outreach system — researched lists, human-checked personalisation, clean deliverability. Course + 11 tools. Link in bio.\n#coldemail #outbound #b2bsales",
    "Two numbers: Google's sender guidelines ask bulk senders to keep spam rates below 0.1% and never reach 0.3%. Relevance is a deliverability strategy.\n#emaildeliverability #coldoutreach",
    "Anatomy of a cold email: one real reason, one problem, one ask — and a one-line opt-out. Save this. 📌\n#copywriting #sales",
    "Spam vs relevant. 200 researched leads beat 10,000 bought ones.\n#leadgeneration #b2b",
    "Follow up, don't pester: day 0, 3, 7, 14 — each adds something — and stop at any 'no'.\n#salesprospecting",
    "Before you send: SPF, DKIM, DMARC, opt-out, small batches.\n#deliverability #emailmarketing",
    "The 4-part system: list, personalise, send, follow up.\n#outboundsales #growth",
    "AI drafts. You verify. Never invent a connection, compliment or result.\n#ai #sales #ethics",
    "System Pass: course + 11 tools for $149 — ICP builder, research guide, AI prompts, copy library, sequences, reply scripts, deliverability, compliance, metrics, pricing, 30-day plan.\n#replywright",
]
POSTING_NOTE = ("Posting plan: LinkedIn + X first (B2B audience), then Instagram and Threads. Post 1 on launch day, then one a day. "
                "Show your own campaigns' process, never other people's emails or data.")

ADS = [
    dict(slug="course", kind="product", product="cold-outreach-course", tag="course", no="AD 01", head="Cold email [[done right]]", size=104, cta="Get the course"),
    dict(slug="pass", kind="offer", tag="offer", no="AD 02", head="Course + 11 tools. [[$149]]", size=104, cta="Get it"),
    dict(slug="spam-rate", kind="stat", tag="deliverability", no="AD 03", bg="#FFE14D", hc="#FFFFFF", head="Under [[0.1%]]", size=130,
         stats=[("<0.1%", "spam rate Google asks bulk senders to stay under"), ("0.3%", "never reach it")], source=GOOG),
    dict(slug="prompts", kind="product", product="ai-personalisation-prompts", tag="ai prompts", no="AD 04", head="First lines [[that are true]]", size=96, cta="Get the prompts"),
    dict(slug="versus", kind="versus", tag="copy", no="AD 05", head="Stop [[blasting]]", size=130,
         left=("Blast", ["Bought list", "Generic opener", "No opt-out"]), right=("System", ["A-leads + signal", "Verified first line", "One-line opt-out"])),
    dict(slug="deliverability", kind="product", product="deliverability-checklist", tag="setup", no="AD 06", head="Inbox, [[not spam]]", size=118, cta="Get the checklist"),
    dict(slug="icp", kind="product", product="icp-list-builder", tag="lists", no="AD 07", head="Score leads [[A/B/C]]", size=110, cta="Get the builder"),
    dict(slug="ai-rule", kind="shout", tag="ai rule", no="AD 08", bg="#3BE08A", hc="#FFE14D", head="AI drafts. [[You verify.]]", size=132,
         sub="Prompts + checks so nothing invented reaches an inbox.", chips=["Prompts", "Quality check", "Guardrails"]),
    dict(slug="agency", kind="product", product="outreach-pricing-calculator", tag="agency", no="AD 09", head="Sell outreach. [[Price it right.]]", size=96, cta="Get the calculator"),
]
AD_COPY = [
    ("Relevant, legal, deliverable cold outreach: lists, research, AI personalisation you verify, copy, follow-ups, metrics. 8 modules.", "Cold Outreach Course", "Learn more"),
    ("Course + 11 tools: ICP builder, research guide, AI prompts, copy library, sequences, reply scripts, deliverability, compliance, metrics, pricing, plan. $149.", "Replywright System Pass", "Shop now"),
    ("Google's sender guidelines: keep spam rates below 0.1%, never reach 0.3%. Relevance keeps you there.", "Know your numbers", "Learn more"),
    ("10 prompts from research notes to verified first lines, subjects and follow-ups.", "AI Personalisation Prompts", "Shop now"),
    ("Bought lists and generic openers burn domains. Researched A-leads don't.", "Stop blasting", "Learn more"),
    ("SPF, DKIM, DMARC, spam-rate limits, list hygiene, monitoring.", "Deliverability Checklist", "Shop now"),
    ("Score every lead on fit + a real signal. A-leads first.", "ICP & List Builder", "Shop now"),
    ("AI drafts, you verify — prompts and checks so nothing invented gets sent.", "AI drafts. You verify.", "Learn more"),
    ("Leads, minutes per lead, setup and reporting hours vs price — margin and verdict.", "Outreach Pricing Calculator", "Shop now"),
]
AD_NOTE = ("Campaign: Sales (or Leads → landing page). US, UK, CA, AU, IE, 24–55, interests: sales, B2B marketing, entrepreneurship, freelancing (or Advantage+). "
           "$20–40/day; start with ads 01, 02, 03, 08. No reply-rate or revenue claims.")

RESEARCH_SUMMARY = ("**Why this niche:** B2B teams and freelancers want pipeline; AI makes mass emailing easy but inbox providers tightened bulk-sender rules (Google asks for spam rates under 0.1%). "
                    "Replywright teaches small, researched, compliant outreach with AI assistance and human checks.")
LAUNCH_LOCAL = ""
LAUNCH_INTL = """1. **Checkout** — create the 12 products + System Pass on Gumroad / Lemon Squeezy / Payhip; upload files from `01-Products`.
2. **Website** — replace the `#buy-<slug>` links in `02-Website/index.html` with your checkout links, then drag the folder onto app.netlify.com/drop.
3. **Proof** — run the system on your own offer for 30 days; share the process, not other people's data.
4. **Socials** — logo + banners from `03-Logo-and-Banners`; post the 9 posts with captions (LinkedIn + X first).
5. **Ads** — ads 01, 02, 03, 08 (`Ad-Copy.pdf`), Sales objective, $20–40/day."""
OPEN_ITEMS = ("- Name check: web search found no product named 'Replywright' (3 Dec 2026; similar-sounding: Reply.io, Outboundy); do a trademark check.\n"
              "- Domain replywright.com and handles not purchased; checkout links are `#buy-<slug>` placeholders.\n"
              "- Sender guidelines and laws change — re-check Google/Yahoo docs, FTC CAN-SPAM guide, ICO/EDPB and CRTC pages before updates. Not legal advice.")
