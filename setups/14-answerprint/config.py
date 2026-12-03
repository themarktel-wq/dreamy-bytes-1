"""Setup 14 — Answerprint (International): AI search visibility (GEO/AEO) kit — get a brand mentioned and cited in AI answers. Concept: infographic."""
import filegen

BRAND = dict(
    name="Answerprint", wordmark="answerprint", domain="answerprint.co", market="intl", concept="infographic",
    tagline="Get your brand into AI answers",
    promise="An AI search visibility (GEO/AEO) kit: course, 40-point audit, prompt library, tracking sheet, citation source map, content templates, schema pack, AI crawler guide, entity checklist, client report, pricing calculator and a 90-day roadmap.",
    name_story="'Answer' + 'print' — the footprint your brand leaves in AI answers.",
    primary="#2D5BFF", accent="#FF7A1A", highlight="#FFD23F", ink="#0E1630", paper="#F6F4EF", soft="#E4EAFF",
    data3="#16B88A", data4="#F2466F",
    display_font="Red Hat Display", extra_fonts=["Barlow Condensed:wght@600;700;800"], handle="@answerprint",
    support="Questions? Reply to your receipt email — we answer within 1 business day.",
    license_note="Personal/agency licence: use for your own brand or your clients. Reselling or sharing the kit files is not allowed.",
    contact_line="hello@answerprint.co",
    banner_line="Be the [[answer]] AI gives.",
    banner_sub="AI search visibility (GEO/AEO) kit · course + 11 tools",
    banners={"x-header": (1500, 500), "youtube-banner": (2560, 1440), "og-image": (1200, 630), "linkedin-banner": (1584, 396)},
)

CATEGORIES = {"learn": "Learn", "audit": "Audit", "optimise": "Optimise", "report": "Report & sell"}
CAT_STYLE = {"learn": ("#0E1630", "#FFFFFF", "#FFD23F"), "audit": ("#EEF2FF", "#0E1630", "#2D5BFF"),
             "optimise": ("#FFF4EA", "#0E1630", "#FF7A1A"), "report": ("#EAF8F2", "#0E1630", "#16B88A")}

STATS_NOTE = """
## Numbers used in this kit (with sources)
- Google users clicked a traditional result in **8%** of visits when an AI summary appeared vs **15%** without; links inside the summary were clicked in **1%** of visits — Pew Research Center, 22 July 2025 (March 2025 browsing data, 900 US adults; Google disputes the method).
- Google AI Overviews: **2 billion+ monthly users** — Alphabet Q2 2025 earnings call (July 2025).
- ChatGPT: **800 million weekly users** — OpenAI, October 2025.
- Gartner **predicted** traditional search engine volume would drop **25% by 2026** (press release, 19 Feb 2024) — a prediction, not a measurement.
- "GEO: Generative Engine Optimization" (Aggarwal et al., KDD 2024): content changes such as citing sources, adding quotations and statistics raised visibility in generative-engine answers by **up to 40%** in the authors' tests (up to 37% on Perplexity) — lab results that vary by domain.
"""

COURSE = """
# Course map
8 modules, each ending with an **action step**. Goal: measure how AI assistants talk about a brand today, fix what blocks it, earn more mentions and citations, and report progress honestly — for your own brand or as a service.

> Terms: **GEO** (generative engine optimisation) and **AEO** (answer engine optimisation) both mean improving how often and how accurately a brand appears in AI-generated answers — ChatGPT, Perplexity, Google AI Overviews and AI Mode, Gemini, Copilot, Claude and similar.

## Module 1 — How AI answers are built
- Most AI search answers are **retrieval-based**: the assistant turns the question into one or more searches, retrieves pages, then writes an answer and (often) cites sources.
- So the basics still matter: pages must be **crawlable, indexable, clear and trusted**. Google says there are no extra requirements to appear in AI Overviews or AI Mode beyond normal Search best practices.
- Two outcomes to track: **mentioned** (the brand is named) and **cited** (a link to the brand's page is shown as a source).

**Action:** ask 10 real buyer questions in 3 assistants and screenshot the answers.

## Module 2 — Prompt research
Use the **Buyer Prompt Library** (65 templates in 4 stages: Discover, Compare, Decide, Brand checks). Pick 20–50 prompts that real customers would ask. Avoid vanity prompts that include the brand name only.

**Action:** build your prompt list in the **AI Visibility Tracking Sheet**.

## Module 3 — Baseline tracking
Check each prompt in each assistant you care about, log mentioned / cited / position / competitors / sources. Answers vary run to run and by location and account — check on a schedule, log the date, and look at **trends**, not single answers.

**Action:** complete one full baseline run.

## Module 4 — The 40-point audit
The **AI Visibility Audit Workbook** scores 5 areas (weights): Crawl & access (20), Content & answers (30), Entity & structured data (20), Authority & mentions (20), Measurement (10).

**Action:** score the site and list the 10 cheapest fixes.

## Module 5 — Technical access
- Robots.txt: decide which AI crawlers may access the site (**AI Crawler & llms.txt Guide**). Blocking search crawlers can keep pages out of AI answers.
- Make key content available in HTML (not only behind scripts, logins or images), fast and indexable.
- **llms.txt** is a community proposal, not an official standard; no major assistant has confirmed relying on it. It's cheap to add — don't expect miracles from it.

## Module 6 — Answer-ready content
Use the **Answer-Ready Content Templates**: definitions, comparisons, best-for lists, how-tos, pricing explainers, FAQs, stats pages and case notes.
- Answer the question in the first 2–3 sentences, then add depth.
- Add **sources, quotations from named experts and specific numbers** — the GEO study found these helped most; keyword stuffing did not.
- Keep facts current and dated.

## Module 7 — Entity, schema and earned mentions
- Consistent name, description and facts everywhere (**Entity & Brand Consistency Checklist**).
- JSON-LD structured data (**Schema Markup Pack**) helps machines understand pages — it's not a ranking guarantee.
- AI answers often cite third-party pages: review sites, communities, directories, media. Use the **Citation Source Map** to find which sources are cited for your prompts and where the brand is missing. Earn presence honestly — **no fake reviews, no paid posts disguised as opinions, no spam**.

## Module 8 — Report and sell it as a service
Monthly: re-run the prompt set, update the tracking sheet, send the **Client Report Template**. Price packages with the **GEO Service Pricing Calculator**; plan the first 90 days with the **90-Day GEO Roadmap**.

---
# Honest notes
- No one can guarantee a brand will be mentioned or cited by any assistant. Models, retrieval and answers change often.
- Report trends over many prompts and runs, not single screenshots.
- Never promise rankings, traffic or revenue to a client.
""" + STATS_NOTE

PROMPTS = """
# Buyer Prompt Library — 65 templates
Replace [brackets]. Use the wording real customers use (sales calls, support tickets, reviews, forums). Track **non-branded** prompts most — they show whether assistants recommend you without being asked.

## Stage 1 — Discover (20)
1. What is the best way to [solve problem]?
2. How do I [achieve outcome] without [pain]?
3. What tools help with [job to be done]?
4. What should I look for in a [category]?
5. Is [category] worth it for a [type of business/person]?
6. What's the difference between [approach A] and [approach B]?
7. How much does [category] usually cost?
8. What are common mistakes when choosing a [category]?
9. How do [industry] companies handle [problem]?
10. Explain [concept] simply.
11. What are the pros and cons of [category]?
12. Do I need a [category] if I already use [tool]?
13. What's a beginner-friendly [category]?
14. What are alternatives to doing [task] manually?
15. How can a small team [outcome] faster?
16. What trends are changing [industry] this year?
17. Which [category] features matter most for [use case]?
18. How long does it take to [outcome] with a [category]?
19. What questions should I ask a [category] vendor?
20. Is there a free way to [outcome]?

## Stage 2 — Compare (20)
21. What are the best [category] for [use case]?
22. Top [category] for small businesses?
23. Best [category] for [industry]?
24. Best [category] in [country/city]?
25. Best [category] under [price]?
26. [Competitor] alternatives?
27. [Competitor] vs [Competitor 2] — which is better for [use case]?
28. Which [category] is easiest to use?
29. Which [category] has the best support?
30. Which [category] integrates with [tool]?
31. Most reliable [category] for [use case]?
32. Best [category] for beginners?
33. Best [category] for teams of [size]?
34. Best enterprise [category]?
35. Cheapest [category] that still does [feature]?
36. Which [category] is best for privacy/security?
37. Best [category] with [specific feature]?
38. Which [category] do experts recommend for [use case]?
39. Compare the top 5 [category] in a table.
40. What [category] do people on forums recommend for [use case]?

## Stage 3 — Decide (15)
41. Is [Brand] good for [use case]?
42. [Brand] pricing — is it worth it?
43. [Brand] reviews — what do customers say?
44. [Brand] vs [Competitor]?
45. Is [Brand] legit / safe?
46. What are the downsides of [Brand]?
47. Does [Brand] work with [tool]?
48. Who is [Brand] best for?
49. Can [Brand] handle [requirement]?
50. How do I get started with [Brand]?
51. Does [Brand] offer a free trial or refund?
52. Where is [Brand] based / who owns it?
53. What results can I expect from [Brand]? (watch for invented claims)
54. [Brand] customer support — how good is it?
55. Is [Brand] good value compared to [Competitor]?

## Stage 4 — Brand accuracy checks (10)
56. What is [Brand]?
57. What does [Brand] sell / do?
58. Who founded [Brand] and when?
59. What does [Brand] cost?
60. What are [Brand]'s main features?
61. Where can I buy [Brand]?
62. What is [Brand]'s refund policy?
63. Who are [Brand]'s competitors?
64. Summarise [Brand]'s reputation.
65. What's new at [Brand] this year?

## How to use
- Choose 20–50 prompts across all 4 stages; keep wording fixed between runs.
- Log every run in the tracking sheet with date, assistant and outcome.
- Stage 4 is for **accuracy**: wrong prices, old features or invented facts show where to fix your site, profiles and third-party listings.
"""

SCHEMA = """
# Schema Markup Pack — JSON-LD templates
Paste into the page's `<head>` (or via your CMS/SEO plugin). Replace [brackets], delete unused properties, and validate with Google's Rich Results Test and the Schema.org validator. **Only mark up what is visible and true on the page.**

> Structured data helps search engines and AI systems understand entities and facts. It does **not** guarantee rich results, rankings, mentions or citations. Google limited FAQ rich results to well-known government/health sites (Aug 2023) and removed HowTo rich results (Sept 2023) — the markup is still valid Schema.org.

## 1. Organization (home or about page)
```
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Organization",
 "name":"[Brand]","url":"https://[domain]","logo":"https://[domain]/logo.png",
 "description":"[One clear sentence: what you do, for whom]",
 "foundingDate":"[YYYY]","founder":{"@type":"Person","name":"[Name]"},
 "sameAs":["https://www.linkedin.com/company/[x]","https://x.com/[x]","https://www.youtube.com/@[x]"],
 "contactPoint":{"@type":"ContactPoint","contactType":"customer support","email":"[email]"}}
</script>
```

## 2. Product / SoftwareApplication
```
{"@context":"https://schema.org","@type":"Product","name":"[Product]",
 "description":"[Description]","brand":{"@type":"Brand","name":"[Brand]"},
 "image":"https://[domain]/[image].png",
 "offers":{"@type":"Offer","price":"[49.00]","priceCurrency":"USD","availability":"https://schema.org/InStock","url":"https://[domain]/[page]"}}
```
Add `aggregateRating` **only** if it reflects real, visible reviews on the page.

## 3. Service (agencies, consultants)
```
{"@context":"https://schema.org","@type":"Service","name":"[Service]",
 "provider":{"@type":"Organization","name":"[Brand]"},"areaServed":"[Country/Region]",
 "serviceType":"[Type]","description":"[What's included]"}
```

## 4. Article + author (blog/guides)
```
{"@context":"https://schema.org","@type":"Article","headline":"[Title]",
 "datePublished":"[YYYY-MM-DD]","dateModified":"[YYYY-MM-DD]",
 "author":{"@type":"Person","name":"[Author]","url":"https://[domain]/team/[author]"},
 "publisher":{"@type":"Organization","name":"[Brand]"}}
```

## 5. Person (author/expert pages)
```
{"@context":"https://schema.org","@type":"Person","name":"[Name]","jobTitle":"[Title]",
 "worksFor":{"@type":"Organization","name":"[Brand]"},"sameAs":["[LinkedIn URL]"],"knowsAbout":["[Topic 1]","[Topic 2]"]}
```

## 6. FAQPage (real FAQs shown on the page)
```
{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
 {"@type":"Question","name":"[Question]","acceptedAnswer":{"@type":"Answer","text":"[Answer]"}}]}
```

## 7. LocalBusiness
```
{"@context":"https://schema.org","@type":"LocalBusiness","name":"[Business]",
 "address":{"@type":"PostalAddress","streetAddress":"[Street]","addressLocality":"[City]","postalCode":"[ZIP]","addressCountry":"[CC]"},
 "telephone":"[+1...]","openingHours":"Mo-Fr 09:00-17:00","url":"https://[domain]"}
```

## 8. BreadcrumbList
```
{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
 {"@type":"ListItem","position":1,"name":"Home","item":"https://[domain]/"},
 {"@type":"ListItem","position":2,"name":"[Section]","item":"https://[domain]/[section]/"}]}
```

## Checklist
[ ] Same name, logo and description as on profiles and directories
[ ] `sameAs` lists only official profiles
[ ] Prices and dates match the visible page
[ ] Validated, no errors
"""

CRAWLERS = """
# AI Crawler & llms.txt Guide
Decide **on purpose** which AI systems may read your site. Crawler names and rules change — confirm on each company's official documentation before you publish changes.

## Main crawlers (as documented by each company, late 2025)
| Company | User-agent | Used for |
|---|---|---|
| OpenAI | OAI-SearchBot | Showing sites in ChatGPT search results |
| OpenAI | GPTBot | Collecting content that may be used to train models |
| OpenAI | ChatGPT-User | Visits triggered by a user's request |
| Anthropic | Claude-SearchBot | Search results in Claude |
| Anthropic | ClaudeBot | Model training |
| Anthropic | Claude-User | Visits triggered by a user's request |
| Perplexity | PerplexityBot | Indexing for Perplexity search results |
| Perplexity | Perplexity-User | Visits triggered by a user's request |
| Google | Googlebot | Google Search, including AI Overviews and AI Mode |
| Google | Google-Extended | A robots.txt token controlling use for Gemini models — it does **not** affect Google Search |
| Microsoft | Bingbot | Bing search, which also feeds Copilot answers |
| Apple | Applebot / Applebot-Extended | Siri/Spotlight search / control of training use |
| Common Crawl | CCBot | Open web crawl used by many datasets |

User-triggered agents may not follow robots.txt in the same way — check each vendor's current notes.

## Common policies
**A. Visible in AI search, no training (popular for brands):**
```
User-agent: OAI-SearchBot
Allow: /
User-agent: Claude-SearchBot
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: GPTBot
Disallow: /
User-agent: ClaudeBot
Disallow: /
User-agent: Google-Extended
Disallow: /
User-agent: CCBot
Disallow: /
```
**B. Fully open:** no AI-specific blocks (simplest for brands that want maximum exposure).
**C. Fully closed:** block all of the above — the brand will likely appear less in AI answers.

> Never block Googlebot or Bingbot unless you want to leave Google/Bing search entirely.

## Technical checks
[ ] Robots.txt doesn't block key pages; no accidental `noindex`
[ ] Important text is in the HTML (not only in images, PDFs behind forms, or client-side scripts)
[ ] Pages load fast; no bot-blocking firewall rules for the crawlers you allow (check your CDN/WAF settings)
[ ] XML sitemap submitted to Google Search Console and Bing Webmaster Tools
[ ] Server logs: confirm allowed crawlers actually visit

## llms.txt (optional)
A **proposed** convention (llmstxt.org, 2024): a Markdown file at `/llms.txt` that lists your most useful pages for AI tools. It is not an official standard and no major assistant has confirmed using it for search. If you add one, keep it short and accurate:
```
# [Brand]
> [One-sentence description]
## Key pages
- [Product](https://[domain]/product): what it does, pricing
- [Docs](https://[domain]/docs): setup guides
- [About](https://[domain]/about): company facts
```
"""

CONTENT = """
# Answer-Ready Content Templates
8 page templates written so both people and AI systems can lift a clear, correct answer. Rules for all of them:
- **Answer first:** the direct answer in the first 2–3 sentences.
- **Specific:** numbers, dates, named sources, named experts.
- **Honest:** include who it's *not* for and the downsides.
- **Fresh:** "Last updated: [date]" and a real review cycle.

## 1. Definition page — "What is [term]?"
- H1: What is [term]?
- 2-sentence definition (plain language).
- Why it matters (3 bullets) · How it works (steps) · Example · Common misconceptions · Sources.

## 2. Comparison — "[You] vs [Competitor]"
- One-paragraph verdict: who each is best for.
- Table: price, key features, integrations, support, limits — with dates.
- Fair notes on where the competitor is better. Sources for every claim about the competitor.

## 3. Best-for list — "Best [category] for [use case]"
- Selection criteria up front. 5–10 options, **including competitors**, each with "best for / not for".
- Disclose that you're one of the options.

## 4. How-to guide — "How to [task]"
- Outcome + time needed + tools. Numbered steps with one action each. Troubleshooting. Next steps.

## 5. Pricing explainer — "How much does [category] cost?"
- Price ranges with dates and sources. What changes the price. Your own pricing clearly marked.

## 6. FAQ hub
- Real questions from sales/support. 1–3 sentence answers, link to depth. Add FAQPage markup (real Q&A only).

## 7. Original data / stats page
- Method (sample, dates), key findings with charts, downloadable table, how to cite. Original data is one of the strongest reasons for others to cite you.

## 8. Expert Q&A / case notes
- Named expert with credentials. Quotes that answer specific questions. Real examples, with permission.

## Page checklist
| Check | Done |
|---|---|
| Direct answer in first 2–3 sentences | |
| Question-style H2s that match real prompts | |
| At least 2 sources / 1 named expert quote | |
| Numbers with dates | |
| Author + last-updated date | |
| Internal links to product/service pages | |
| Matching schema (Article, FAQPage, Product…) | |
"""

ENTITY = """
# Entity & Brand Consistency Checklist
AI systems build their picture of a brand from many sources. Contradictions (old prices, different descriptions, wrong founders) lead to vague or wrong answers. Fix the facts everywhere.

## 1. Brand fact sheet (fill this first)
| Fact | Official version |
|---|---|
| Brand name (exact spelling) | |
| One-sentence description | |
| Category / what you sell | |
| Founded (year), founders | |
| Headquarters / markets served | |
| Main products + current prices | |
| Key differentiators (3) | |
| Official website + support email | |
| Official social profiles | |

## 2. Website (10)
[ ] About page with the fact sheet details
[ ] Clear product/service pages with current prices
[ ] Team/author pages with real credentials
[ ] Contact page with address/email
[ ] Organization schema with sameAs
[ ] Consistent logo and name in title tags
[ ] Pricing page dated and current
[ ] Old products redirected or marked discontinued
[ ] Press/media page with boilerplate
[ ] Policies (refunds, privacy) easy to find

## 3. Profiles (8)
[ ] LinkedIn company page · [ ] X · [ ] YouTube · [ ] Instagram/Facebook · [ ] GitHub (if relevant) · [ ] Crunchbase-type company databases · [ ] App stores (if relevant) · [ ] Same description everywhere

## 4. Directories & listings (6)
[ ] Google Business Profile (local) · [ ] Bing Places · [ ] Apple Business Connect · [ ] Industry directories · [ ] Software review/listing sites · [ ] Marketplaces you sell on

## 5. Reviews (5)
[ ] Claimed profiles on main review sites · [ ] Reply to reviews · [ ] Ask real customers to review (no incentives that break site rules) · [ ] **Never** fake or buy reviews · [ ] Fix recurring complaints

## 6. Media & mentions (5)
[ ] Boilerplate for journalists · [ ] Expert quotes offered to media · [ ] Podcasts/guest articles · [ ] Correction requests for wrong facts · [ ] Wikipedia: only if genuinely notable, follow its conflict-of-interest rules — never write your own article

## Fix log
| Where | Wrong / outdated | Correct | Date fixed |
|---|---|---|---|
| | | | |
"""

REPORT = """
# AI Visibility Report — [Client] · [Month YYYY]

## 1. Summary (3 lines)
- Prompts tracked: [n] across [assistants]. Runs this month: [n].
- Mentioned in [x]% of checks (last month [y]%). Cited in [x]% (last month [y]%).
- Biggest change: [one sentence].

## 2. Scorecard
| Metric | Last month | This month | Change |
|---|---|---|---|
| Mention rate | | | |
| Citation rate | | | |
| Avg. position when mentioned | | | |
| Competitor 1 mention rate | | | |
| Competitor 2 mention rate | | | |
| Accuracy issues found | | | |

## 3. By assistant
| Assistant | Checks | Mentioned % | Cited % | Notes |
|---|---|---|---|---|
| | | | | |

## 4. Accuracy issues
| Prompt | What the assistant said | Correct fact | Fix in progress |
|---|---|---|---|
| | | | |

## 5. Work completed
- Technical: [e.g. robots.txt policy, schema added]
- Content: [pages published/updated]
- Mentions: [listings claimed, articles, reviews requested]

## 6. Next month
1. [Priority]
2. [Priority]
3. [Priority]

## Notes on method
AI answers vary between runs, locations and accounts. Results are trends across [n] prompts and [n] runs, not guarantees. Screenshots are kept in [folder].
"""


def audit(path, p, cfg):
    A = [("Crawl & access", [("Robots.txt allows the AI search crawlers you want", 3), ("No accidental noindex on key pages", 3), ("Key content in HTML, not only scripts/images", 3),
                             ("XML sitemap in Google Search Console + Bing Webmaster Tools", 2), ("Pages load fast on mobile", 2), ("CDN/firewall doesn't block allowed bots", 3),
                             ("Server logs show AI crawler visits", 2), ("Clean, descriptive URLs and titles", 2)]),
         ("Content & answers", [("Pages answer real buyer prompts directly", 5), ("Answer in first 2–3 sentences", 4), ("Comparison pages (fair, sourced)", 4), ("Best-for / use-case pages", 4),
                                ("Pricing explained with dates", 3), ("Sources, expert quotes and specific numbers", 4), ("Original data or research", 3), ("Last-updated dates, reviewed regularly", 3)]),
         ("Entity & structured data", [("Brand fact sheet agreed", 2), ("About page with clear facts", 3), ("Organization schema with sameAs", 3), ("Product/Service schema", 3),
                                       ("Author pages + Person schema", 2), ("Same description on all profiles", 3), ("Old/wrong facts corrected", 2), ("Valid markup, no errors", 2)]),
         ("Authority & mentions", [("Listed on main review sites (claimed)", 3), ("Real, recent reviews", 3), ("Present in industry directories", 2), ("Mentioned in 'best of' articles", 3),
                                   ("Active in relevant communities (honestly)", 2), ("Media mentions / expert quotes", 3), ("Present on sources AI cites for your prompts", 3), ("Partners/integrations pages link to you", 1)]),
         ("Measurement", [("Prompt list (20–50) agreed", 2), ("Baseline run logged", 2), ("Monthly tracking schedule", 1), ("Competitors tracked", 1),
                          ("AI referral traffic segmented in analytics", 1), ("Search Console/Bing data reviewed", 1), ("Accuracy issues logged", 1), ("Monthly report sent", 1)])]
    rows = [[area, chk, w, "No", None, ""] for area, items in A for chk, w in items]
    filegen.xlsx(path, cfg.BRAND, "AI Visibility Audit Workbook", [
        dict(name="Audit", intro="Score each check: Yes = full points, Partly = half, No = 0. Weights add up to 100. Change a weight only if you keep the total at 100.",
             headers=["Area", "Check", "Weight", "Status", "Points", "Notes / fix"], rows=rows, widths=[22, 52, 9, 10, 9, 40],
             formulas={"E": '=IF(D{r}="Yes",C{r},IF(D{r}="Partly",C{r}/2,0))'}, dropdowns={"D": ["Yes", "Partly", "No"]},
             highlight_rules={"D": ("equal", '"No"', "F8D7DA")}),
        dict(name="Score", intro="Updates automatically from the Audit sheet.", headers=["Area", "Max points", "Points", "Score %"],
             rows=[[a, f'=SUMIF(Audit!$A$5:$A$44,A{5+i},Audit!$C$5:$C$44)', f'=SUMIF(Audit!$A$5:$A$44,A{5+i},Audit!$E$5:$E$44)', f'=IFERROR(C{5+i}/B{5+i},0)'] for i, (a, _) in enumerate(A)]
             + [["TOTAL (out of 100)", "=SUM(B5:B9)", "=SUM(C5:C9)", "=IFERROR(C10/B10,0)"],
                ["Verdict", '=IF(C10>=75,"Strong",IF(C10>=50,"Fixable gaps","Start with the basics"))', "", ""]],
             widths=[26, 12, 10, 10], pct_cols=["D"]),
    ])


def tracker(path, p, cfg):
    eng = ["ChatGPT", "Perplexity", "Google AI Overviews", "Google AI Mode", "Gemini", "Copilot", "Claude"]
    ex = [["Example: best [category] for small teams", "Compare", "ChatGPT", "2026-12-07", "Yes", "No", 3, "Yes", "No", "review site, forum"],
          ["Example: best [category] for small teams", "Compare", "Perplexity", "2026-12-07", "Yes", "Yes", 2, "Yes", "Yes", "yourbrand.com, review site"],
          ["Example: [Competitor] alternatives", "Compare", "Google AI Overviews", "2026-12-07", "No", "No", None, "Yes", "No", "competitor blog"],
          ["Example: what is [Brand]?", "Brand check", "ChatGPT", "2026-12-07", "Yes", "Yes", 1, "No", "No", "yourbrand.com — price outdated"]]
    filegen.xlsx(path, cfg.BRAND, "AI Visibility Tracking Sheet", [
        dict(name="Checks", intro="One row per prompt × assistant × date. Score: cited = 2, mentioned = 1, absent = 0. Delete the example rows when you start.",
             headers=["Prompt", "Stage", "Assistant", "Date", "Brand mentioned?", "Brand cited (link)?", "Position (1 = first)", "Competitor 1?", "Competitor 2?", "Sources cited", "Score"],
             rows=[r + [None] for r in ex], fill_rows=196, widths=[40, 12, 20, 12, 11, 11, 10, 11, 11, 30, 8], date_cols=["D"],
             formulas={"K": '=IF(A{r}="","",IF(F{r}="Yes",2,IF(E{r}="Yes",1,0)))'},
             dropdowns={"B": ["Discover", "Compare", "Decide", "Brand check"], "C": eng, "E": ["Yes", "No"], "F": ["Yes", "No"], "H": ["Yes", "No"], "I": ["Yes", "No"]}),
        dict(name="Summary", intro="Share of checks where the brand / competitors appear. Updates automatically.",
             headers=["Assistant", "Checks", "Mentioned %", "Cited %", "Competitor 1 %", "Competitor 2 %"],
             rows=[[e, f'=COUNTIF(Checks!$C$5:$C$204,A{5+i})', f'=IFERROR(COUNTIFS(Checks!$C$5:$C$204,A{5+i},Checks!$E$5:$E$204,"Yes")/B{5+i},"")',
                    f'=IFERROR(COUNTIFS(Checks!$C$5:$C$204,A{5+i},Checks!$F$5:$F$204,"Yes")/B{5+i},"")',
                    f'=IFERROR(COUNTIFS(Checks!$C$5:$C$204,A{5+i},Checks!$H$5:$H$204,"Yes")/B{5+i},"")',
                    f'=IFERROR(COUNTIFS(Checks!$C$5:$C$204,A{5+i},Checks!$I$5:$I$204,"Yes")/B{5+i},"")'] for i, e in enumerate(eng)]
             + [["ALL ASSISTANTS", "=SUM(B5:B11)", '=IFERROR(COUNTIF(Checks!$E$5:$E$204,"Yes")/B12,"")', '=IFERROR(COUNTIF(Checks!$F$5:$F$204,"Yes")/B12,"")',
                 '=IFERROR(COUNTIF(Checks!$H$5:$H$204,"Yes")/B12,"")', '=IFERROR(COUNTIF(Checks!$I$5:$I$204,"Yes")/B12,"")']],
             widths=[22, 9, 13, 10, 14, 14], pct_cols=["C", "D", "E", "F"]),
    ])


def sources(path, p, cfg):
    types = ["Review site", "Forum / community", "Directory", "News / media", "Reference site", "Competitor site", "Own site", "Video", "Other"]
    ex = [["Example: [review site]/[category]", "Review site", 9, 4, "No", 2, None, "Claim profile, ask real customers for reviews"],
          ["Example: [forum]/thread-about-[category]", "Forum / community", 6, 3, "No", 3, None, "Answer helpfully as yourself — disclose affiliation"],
          ["Example: [magazine]/best-[category]", "News / media", 5, 2, "Outdated", 4, None, "Send updated facts to the editor"],
          ["Example: yourbrand.com/pricing", "Own site", 4, 3, "Yes", 1, None, "Update prices + date"]]
    filegen.xlsx(path, cfg.BRAND, "Citation Source Map", [
        dict(name="Sources", intro="From your tracking runs, list the pages assistants cite. Priority = prompts × assistants × gap factor ÷ effort (higher = do first). Gap: No = 1, Outdated = 0.7, Yes = 0.3.",
             headers=["Source page", "Type", "Prompts citing it", "Assistants citing it", "Brand present?", "Effort (1–5)", "Priority", "Honest action"],
             rows=[r for r in ex], fill_rows=56, widths=[40, 18, 11, 12, 11, 10, 9, 46],
             formulas={"G": '=IF(A{r}="","",IFERROR(ROUND(C{r}*D{r}*IF(E{r}="Yes",0.3,IF(E{r}="Outdated",0.7,1))/F{r},1),""))'},
             dropdowns={"B": types, "E": ["Yes", "No", "Outdated"], "F": ["1", "2", "3", "4", "5"]}),
        dict(name="By type", intro="Where citations come from for your prompts.", headers=["Source type", "Pages", "Total prompts citing", "Brand missing (No)"],
             rows=[[t, f'=COUNTIF(Sources!$B$5:$B$64,A{5+i})', f'=SUMIF(Sources!$B$5:$B$64,A{5+i},Sources!$C$5:$C$64)', f'=COUNTIFS(Sources!$B$5:$B$64,A{5+i},Sources!$E$5:$E$64,"No")'] for i, t in enumerate(types)],
             widths=[22, 9, 18, 18], totals={"B": "sum", "C": "sum", "D": "sum"}),
    ])


def pricing(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "GEO Service Pricing Calculator", [
        dict(name="Packages", intro="One row per package/client. Enter your real hours, tool costs and content costs. Example rows are fictional — set your own prices.",
             headers=["Package / client", "Setup fee", "Monthly price", "Prompts tracked", "Hours / month", "Your hourly value", "Tools / month", "Content pieces / mo", "Cost per piece",
                      "Monthly cost", "Monthly margin", "Margin %", "Verdict"],
             rows=[["Example: Audit + tracking", 750, 600, 30, 6, 50, 40, 0, 0, None, None, None, None],
                   ["Example: Growth (tracking + 4 pages)", 1000, 1800, 50, 12, 50, 60, 4, 150, None, None, None, None],
                   ["Example: Multi-brand", 2000, 6000, 120, 24, 50, 120, 8, 150, None, None, None, None]],
             fill_rows=17, widths=[32, 10, 12, 10, 10, 12, 10, 12, 11, 12, 12, 9, 13],
             formulas={"J": '=IF(A{r}="","",E{r}*F{r}+G{r}+H{r}*I{r})', "K": '=IF(A{r}="","",C{r}-J{r})', "L": '=IF(A{r}="","",IFERROR(K{r}/C{r},""))',
                       "M": '=IF(A{r}="","",IF(L{r}<Settings!$B$5,"RAISE PRICE",IF(L{r}<Settings!$B$6,"OK","HEALTHY")))'},
             pct_cols=["L"], money_cols=["B", "C", "F", "G", "I", "J", "K"], money_fmt='"$"#,##0',
             highlight_rules={"M": ("equal", '"RAISE PRICE"', "F8D7DA")}),
        dict(name="Settings", intro="Your minimum and target margins.", headers=["Setting", "Value"], rows=[["Minimum margin", 0.35], ["Target margin", 0.55]], widths=[22, 10], pct_cols=["B"]),
    ])


def roadmap(path, p, cfg):
    W = [("Measure", "Prompt research", "Pick 20–50 prompts across 4 stages; agree competitors"),
         ("Measure", "Baseline run", "Check every prompt in your chosen assistants; log in tracking sheet"),
         ("Measure", "40-point audit", "Score the site; list the 10 cheapest fixes"),
         ("Measure", "Source map", "List cited pages; mark where the brand is missing"),
         ("Fix", "Technical access", "Robots.txt policy, indexing, HTML content, sitemaps"),
         ("Fix", "Entity facts", "Fact sheet; fix website + top profiles; schema"),
         ("Fix", "Answer pages 1", "2 pages from templates for top Compare prompts"),
         ("Fix", "Answer pages 2", "2 pages: pricing explainer + FAQ hub"),
         ("Grow", "Reviews + listings", "Claim review/directory profiles; ask real customers"),
         ("Grow", "Mentions", "Expert quotes, guest articles, corrections to outdated sources"),
         ("Grow", "Original data", "One stats page or mini-survey others can cite"),
         ("Grow", "Re-run + report", "Full tracking run; compare to baseline; send report")]
    filegen.xlsx(path, cfg.BRAND, "90-Day GEO Roadmap", [
        dict(name="Roadmap", intro="12 weeks in 3 phases. Put your start date in B5 — the rest fills in.",
             headers=["Week", "Starts", "Phase", "Focus", "Tasks", "Hours", "Done?"],
             rows=[[i, "2026-12-07" if i == 1 else f"=B{3 + i}+7", ph, f, t, 6 if ph != "Measure" else 5, "No"] for i, (ph, f, t) in enumerate(W, 1)],
             date_cols=["B"], widths=[6, 12, 10, 20, 62, 7, 8], dropdowns={"G": ["Yes", "No"]},
             totals={"F": "sum", "G": '=TEXT(COUNTIF(G{a}:G{b},"Yes")/12,"0%")&" done"'}),
    ])


PRODUCTS = [
    dict(id=1, slug="ai-search-visibility-course", name="AI Search Visibility Course", cat="learn", fmt="pdf", price=69, mrp=129, badge="Start here",
         tagline="8 modules — measure, audit, fix, earn mentions, report.",
         desc="How AI answers are built, prompt research, baseline tracking, the 40-point audit, technical access, answer-ready content, entity/schema/mentions and selling it as a service — with sources and honest notes.",
         outcomes=["A clear GEO/AEO method", "A measured baseline", "Honest client promises"],
         includes=["8 modules + action steps", "Sourced numbers", "Honest notes"], content=COURSE,
         viz=("answer", {}), viz_title="Goal: be the cited answer"),
    dict(id=2, slug="ai-visibility-audit-workbook", name="AI Visibility Audit Workbook", cat="audit", fmt="xlsx", price=39, mrp=79, badge="Popular",
         tagline="40 checks, 5 weighted areas, a score out of 100.",
         desc="Score crawl access, content, entity/schema, authority and measurement. Yes/Partly/No dropdowns, auto points, area scores and a verdict.",
         outcomes=["A clear score", "Prioritised fixes", "Client-ready audit"],
         includes=["40 checks", "Weighted scoring", "Score sheet + verdict"], content=audit,
         viz=("gauge", dict(score=62, label="example score", bars=[("Crawl", 80), ("Content", 55), ("Entity", 60), ("Authority", 40), ("Measure", 70)])), viz_title="Audit score · example"),
    dict(id=3, slug="buyer-prompt-library", name="Buyer Prompt Library", cat="audit", fmt="pdf", price=29, mrp=59,
         tagline="65 prompt templates across 4 buying stages.",
         desc="Discover, Compare, Decide and Brand-accuracy prompts to build the list you track — plus how to choose and word them.",
         outcomes=["Prompts buyers really ask", "Non-branded focus", "Accuracy checks"],
         includes=["65 templates", "4 stages", "How to use"], content=PROMPTS,
         viz=("funnel", dict(stages=[("Discover", 20), ("Compare", 20), ("Decide", 15), ("Brand", 10)], note="65 templates in 4 stages")), viz_title="Prompts by stage"),
    dict(id=4, slug="citation-source-map", name="Citation Source Map", cat="audit", fmt="xlsx", price=29, mrp=59,
         tagline="Which pages AI cites — and where your brand is missing.",
         desc="Log cited pages by type, note if the brand is present, and get a priority score for honest outreach and fixes.",
         outcomes=["Know what AI trusts", "Priority list", "No spam tactics"],
         includes=["60-row map", "Priority formula", "Summary by type"], content=sources,
         viz=("donut", dict(segs=[("Review sites", 30), ("Forums", 25), ("Media", 20), ("Directories", 15), ("Own site", 10)], center="5", csub="source types · example", vals=False)), viz_title="Cited sources · example"),
    dict(id=5, slug="answer-ready-content-templates", name="Answer-Ready Content Templates", cat="optimise", fmt="docx", price=39, mrp=79, badge="Popular",
         tagline="8 page templates AI can quote correctly.",
         desc="Definition, comparison, best-for, how-to, pricing, FAQ, original data and expert Q&A templates with a page checklist.",
         outcomes=["Answer-first pages", "Sourced, specific content", "Faster writing"],
         includes=["8 templates", "Writing rules", "Page checklist"], content=None,
         viz=("tiles", dict(items=["Definition", "Comparison", "Best-for list", "How-to", "Pricing", "FAQ hub", "Original data", "Expert Q&A"], cols=4)), viz_title="8 templates"),
    dict(id=6, slug="schema-markup-pack", name="Schema Markup Pack", cat="optimise", fmt="pdf", price=29, mrp=59,
         tagline="8 JSON-LD templates for brands and agencies.",
         desc="Organization, Product, Service, Article, Person, FAQPage, LocalBusiness and BreadcrumbList templates with honest notes on what schema does and doesn't do.",
         outcomes=["Clear entities", "Valid markup", "Fewer wrong facts"],
         includes=["8 templates", "Validation steps", "Checklist"], content=SCHEMA,
         viz=("tiles", dict(items=["Organization", "Product", "Service", "Article", "Person", "FAQPage", "LocalBusiness", "Breadcrumbs"], cols=4)), viz_title="JSON-LD types"),
    dict(id=7, slug="ai-crawler-llms-txt-guide", name="AI Crawler & llms.txt Guide", cat="optimise", fmt="pdf", price=29, mrp=59,
         tagline="Who's crawling, what to allow, and robots.txt policies.",
         desc="The main AI crawlers and what each is for, 3 ready robots.txt policies, technical checks and an honest take on llms.txt.",
         outcomes=["A deliberate crawl policy", "No accidental blocks", "Clear trade-offs"],
         includes=["14 user-agents", "3 robots.txt policies", "llms.txt template"], content=CRAWLERS,
         viz=("flow", dict(steps=[("Allow", "robots.txt"), ("Crawl", "HTML"), ("Index", "pages"), ("Cite", "answers")])), viz_title="From crawl to citation"),
    dict(id=8, slug="entity-consistency-checklist", name="Entity & Brand Consistency Checklist", cat="optimise", fmt="docx", price=19, mrp=39,
         tagline="One set of brand facts — everywhere AI looks.",
         desc="Brand fact sheet plus 34 checks across website, profiles, directories, reviews and media, and a fix log.",
         outcomes=["Fewer wrong answers", "Consistent profiles", "Honest reviews"],
         includes=["Fact sheet", "34 checks", "Fix log"], content=None,
         viz=("bars", dict(bars=[("Website", 10), ("Profiles", 8), ("Directories", 6), ("Reviews", 5), ("Media", 5)])), viz_title="Checks per area"),
    dict(id=9, slug="ai-visibility-tracking-sheet", name="AI Visibility Tracking Sheet", cat="report", fmt="xlsx", price=39, mrp=79, badge="Must-have",
         tagline="Mentioned, cited, position — per prompt and assistant.",
         desc="Log every check with dropdowns; the summary shows mention and citation rates per assistant and for 2 competitors.",
         outcomes=["A real baseline", "Trends, not screenshots", "Competitor view"],
         includes=["200-row log", "7 assistants", "Auto summary"], content=tracker,
         viz=("matrix", dict(rows=["Best [category]…", "[Competitor] alternatives", "[Category] pricing", "What is [Brand]?"], cols=["ChatGPT", "Perplexity", "AI Overv.", "Copilot"],
                             cells=[[2, 1, 0, 1], [0, 1, 0, 0], [1, 2, 1, 0], [2, 2, 1, 1]])), viz_title="Prompt × assistant"),
    dict(id=10, slug="client-report-template", name="AI Visibility Client Report", cat="report", fmt="docx", price=29, mrp=59,
         tagline="A clear monthly report — trends, issues, next steps.",
         desc="Summary, scorecard, by-assistant table, accuracy issues, work completed, next month and a method note.",
         outcomes=["Clients see progress", "Honest reporting", "Retention"],
         includes=["6 sections", "Scorecard", "Method note"], content=None,
         viz=("line", dict(series=[("Brand", [10, 14, 19, 24]), ("Competitor", [22, 21, 23, 22])], labels=["M1", "M2", "M3", "M4"])), viz_title="Mention rate · example"),
    dict(id=11, slug="geo-service-pricing-calculator", name="GEO Service Pricing Calculator", cat="report", fmt="xlsx", price=29, mrp=59,
         tagline="Package price vs hours, tools and content — margin per client.",
         desc="Monthly cost, margin and verdict (RAISE PRICE / OK / HEALTHY) for each package using your real numbers.",
         outcomes=["No underpriced packages", "Known margin", "Confident pricing"],
         includes=["20-row sheet", "Verdict formula", "Settings"], content=pricing,
         viz=("stack", dict(rows=[("Monthly price (example)", "$1,800", [("Your time", 600), ("Content", 600), ("Tools", 60), ("Margin", 540)]), ("Audit + tracking (example)", "$600", [("Your time", 300), ("Tools", 40), ("Margin", 260)])], note="Cost + margin per package · example")), viz_title="Where the price goes"),
    dict(id=12, slug="90-day-geo-roadmap", name="90-Day GEO Roadmap", cat="learn", fmt="xlsx", price=19, mrp=39,
         tagline="12 weeks: measure, fix, grow — with auto dates.",
         desc="The course as a 12-week plan with tasks, hours, dates and progress.",
         outcomes=["Weekly focus", "A re-run in week 12", "Momentum"],
         includes=["12 weeks", "Auto dates", "Progress total"], content=roadmap,
         viz=("timeline", dict(phases=[("W1–4", "Measure", ["Prompts", "Baseline", "Audit"]), ("W5–8", "Fix", ["Access", "Entity", "Pages"]), ("W9–12", "Grow", ["Reviews", "Mentions", "Report"])])), viz_title="12 weeks"),
]

_DOCX = {"answer-ready-content-templates": ("Answer-Ready Content Templates", CONTENT), "entity-consistency-checklist": ("Entity & Brand Consistency Checklist", ENTITY),
         "client-report-template": ("AI Visibility Client Report", REPORT)}
for _p in PRODUCTS:
    if _p["slug"] in _DOCX:
        _t, _m = _DOCX[_p["slug"]]
        _p["content"] = (lambda t, m: lambda path, p, cfg: filegen.docx(path, cfg.BRAND, t, m))(_t, _m)

BUNDLE = dict(name="Answerprint Pro Kit", tagline="Course + 11 tools to measure and grow AI search visibility.",
              price=149, mrp=sum(p["mrp"] for p in PRODUCTS))

SITE = dict(
    lang="en",
    bar="Pro Kit: course + 11 tools for [[$149]]",
    kicker="AI search visibility (GEO/AEO) kit",
    h1=("Be the answer", "AI gives."),
    lead="Measure how ChatGPT, Perplexity and Google's AI features talk about a brand — then audit, fix and report. [[Course + 11 tools.]]",
    trust=["Instant download", "Sourced numbers only", "No ranking promises"],
    hero_covers=["ai-search-visibility-course", "ai-visibility-audit-workbook", "ai-visibility-tracking-sheet"],
    how_title="Measure. Fix. Grow.",
    steps=[("Measure", "Prompt library, tracking sheet and citation source map — a real baseline."),
           ("Fix", "40-point audit, crawler policy, schema, entity facts and answer-ready pages."),
           ("Grow & report", "Honest mentions, monthly client report, pricing and a 90-day roadmap.")],
    products_title="1 course. 11 tools.",
    products_sub="Learn, audit, optimise, report — click any product to see inside.",
    bundle_points=["AI Search Visibility Course", "All 11 tools (PDF, Excel, Word)", "65 buyer prompts", "Free updates"],
    faq_title="Questions",
    faq=[("What is GEO / AEO?", "Generative / answer engine optimisation: improving how often and how accurately a brand is mentioned and cited in AI answers."),
         ("Can you guarantee my brand gets cited?", "No — nobody can. AI answers change often. The kit helps you measure, fix what blocks you and track trends honestly."),
         ("Do I need to code?", "No. Schema and robots.txt templates are copy-paste; your CMS or developer can add them."),
         ("Which assistants does it cover?", "ChatGPT, Perplexity, Google AI Overviews and AI Mode, Gemini, Copilot and Claude — the method works for any assistant."),
         ("Can agencies use it?", "Yes — the audit, report and pricing calculator are built for client work under the agency licence."),
         ("Refunds?", "If the files don't open or aren't as described, email us within 14 days.")],
    labels=dict(all="All", view="View", includes="What's inside", buy="Buy now", bundle_link="See the Pro Kit", nav_products="Products",
                nav_how="How it works", nav_bundle="Pro Kit", cta1="Browse the kit", save="Save", one_time="One-time payment · instant download",
                buy_bundle="Get the Pro Kit"),
    og_banner="og-image",
)

PEW = "Pew Research Center, July 2025 (March 2025 browsing data, 900 US adults)"
POSTS = [
    dict(slug="clicks", kind="stat", fig="01", figt="The click gap", head="Fewer clicks when [[AI answers]]", size=80, big="8%", label="of visits clicked a result link when an AI summary appeared",
         bars=[("No AI summary", 15), ("With AI summary", 8)], max=16, suffix="%", source=PEW),
    dict(slug="anatomy", kind="anatomy", fig="02", figt="Anatomy of an AI answer", head="Mentioned vs [[cited]]", size=88,
         notes=[(30, "The prompt", "Real buyer wording"), (230, "Mention", "Your brand is named"), (430, "Citation", "Your page is the source")], sub="Track both — they're different wins."),
    dict(slug="how-built", kind="flow", fig="03", figt="How AI search answers", head="How an AI answer [[gets built]]", size=78,
         steps=[("Question", "A buyer asks in plain language"), ("Searches", "The assistant runs one or more searches"), ("Retrieval", "It reads pages it can crawl and trust"),
                ("Answer + sources", "It writes an answer and often cites pages")]),
    dict(slug="audit-weights", kind="donut", fig="04", figt="The 40-point audit", head="Where the [[100 points]] go", size=80,
         segs=[("Content & answers", 30), ("Crawl & access", 20), ("Entity & schema", 20), ("Authority & mentions", 20), ("Measurement", 10)], center="40", csub="checks"),
    dict(slug="prompt-funnel", kind="funnel", fig="05", figt="Prompt research", head="Track what buyers [[actually ask]]", size=78,
         stages=[("Discover", 20), ("Compare", 20), ("Decide", 15), ("Brand checks", 10)], sub="65 prompt templates in the library"),
    dict(slug="tracking", kind="matrix", dark=True, fig="06", figt="Tracking · example data", head="Prompt × assistant, [[every month]]", size=76,
         rows=["Best [category] for…", "[Competitor] alternatives", "[Category] pricing", "Is [Brand] legit?", "What is [Brand]?"], cols=["ChatGPT", "Perplexity", "AI Overv.", "Copilot"],
         cells=[[2, 1, 0, 1], [0, 1, 0, 0], [1, 2, 1, 0], [1, 1, 0, 1], [2, 2, 1, 1]]),
    dict(slug="crawlers", kind="checklist", fig="07", figt="Crawl policy", head="Know [[who's crawling]]", size=84, sub="Examples from vendors' docs — names change, check before you edit robots.txt.",
         rows=[("OAI-SearchBot", "OpenAI · ChatGPT search results", "SEARCH"), ("GPTBot", "OpenAI · model training", "TRAIN"), ("PerplexityBot", "Perplexity · search index", "SEARCH"),
               ("Google-Extended", "Gemini use · not Google Search", "TOKEN"), ("ClaudeBot", "Anthropic · model training", "TRAIN")]),
    dict(slug="roadmap", kind="timeline", fig="08", figt="90-day roadmap", head="12 weeks, [[3 phases]]", size=88,
         phases=[("W1–4", "Measure", ["Prompts", "Baseline", "Audit", "Sources"]), ("W5–8", "Fix", ["Crawling", "Entity", "Schema", "Pages"]),
                 ("W9–12", "Grow", ["Reviews", "Mentions", "Own data", "Report"])]),
    dict(slug="pro-kit", kind="offer", fig="09", figt="Pro Kit", head="Course + 11 tools, [[one price]]", size=74, cta="Get it"),
]
CAPTIONS = [
    "When Google showed an AI summary, users clicked a result link in 8% of visits vs 15% without one (Pew Research Center, July 2025). Being inside the answer matters.\nAnswerprint: the AI search visibility kit. Link in bio.\n#geo #aeo #aisearch",
    "Mentioned ≠ cited. A mention names your brand; a citation links your page as the source. Track both. 📌\n#generativeengineoptimization #seo",
    "How an AI search answer gets built: question → searches → retrieval → answer + sources. If AI can't crawl or trust your page, it can't cite it.\n#aiseo #perplexity #chatgpt",
    "The 40-point audit: content 30, crawl 20, entity & schema 20, authority 20, measurement 10. Save this. 📊\n#seoaudit #geo",
    "Track what buyers actually ask: Discover, Compare, Decide, Brand checks. 65 prompt templates in the library.\n#contentstrategy #aeo",
    "Prompt × assistant, every month — mentioned, cited or absent. (Example data.) Trends beat screenshots.\n#aivisibility #marketing",
    "Know who's crawling: search bots vs training bots vs tokens like Google-Extended. Decide on purpose. (Check vendors' docs — names change.)\n#robotstxt #technicalseo",
    "90 days: measure (wk 1–4), fix (wk 5–8), grow (wk 9–12). No ranking promises — just a method.\n#seo #geo",
    "Pro Kit: course + 11 tools for $149 — audit, prompts, tracking, source map, templates, schema, crawler guide, report, pricing, roadmap.\n#answerprint #aisearch",
]
POSTING_NOTE = ("Posting plan: LinkedIn + Instagram + Facebook + X. Post 1 on launch day, then one a day. LinkedIn carousels work well for posts 2, 3, 4 and 8. "
                "Example data is labelled — never present it as a client result.")

ADS = [
    dict(slug="course", kind="product", product="ai-search-visibility-course", tag="COURSE", head="Get your brand into [[AI answers]]", size=72, cta="Get the course"),
    dict(slug="pro-kit", kind="offer", fig="02", figt="Pro Kit", head="Course + 11 tools. [[$149]]", size=80, cta="Get it"),
    dict(slug="ai-overviews", kind="stat", dark=True, fig="03", figt="Scale", head="AI answers are [[mainstream]]", size=80, big="2B+", label="monthly users of Google AI Overviews",
         facts=[("800M", "weekly ChatGPT users — OpenAI, Oct 2025"), ("8% vs 15%", "result clicks with vs without an AI summary — Pew, Jul 2025")],
         source="Alphabet Q2 2025 earnings call (Jul 2025); OpenAI (Oct 2025); Pew Research Center (Jul 2025)"),
    dict(slug="audit", kind="product", product="ai-visibility-audit-workbook", head="Score AI visibility [[out of 100]]", size=72, cta="Get the audit"),
    dict(slug="tracking", kind="product", product="ai-visibility-tracking-sheet", head="Mentioned? Cited? [[Track it.]]", size=72, cta="Get the sheet"),
    dict(slug="research", kind="stat", fig="06", figt="Research", head="Content changes [[can help]]", size=80, big="40%", label="max. visibility lift in the GEO study's tests",
         facts=[("37%", "max. lift measured on Perplexity in the same study"), ("✓", "citing sources, quotes and statistics did best"), ("✗", "keyword stuffing did not help")],
         source="Aggarwal et al., 'GEO: Generative Engine Optimization', KDD 2024 — lab tests, results vary by domain"),
    dict(slug="templates", kind="product", product="answer-ready-content-templates", head="Pages AI can [[quote correctly]]", size=72, cta="Get the templates"),
    dict(slug="prompts", kind="product", product="buyer-prompt-library", head="65 prompts your [[buyers ask]]", size=72, cta="Get the library"),
    dict(slug="report", kind="product", product="client-report-template", dark=True, head="Report AI visibility [[honestly]]", size=72, cta="Get the report"),
]
AD_COPY = [
    ("Learn how AI answers are built and how to measure, audit and improve a brand's visibility in ChatGPT, Perplexity and Google's AI features. 8 modules.", "AI Search Visibility Course", "Learn more"),
    ("Course + 11 tools: audit, prompt library, tracking sheet, source map, content templates, schema, crawler guide, report, pricing and roadmap. $149.", "Answerprint Pro Kit", "Shop now"),
    ("Google AI Overviews has 2B+ monthly users (Alphabet, July 2025). Find out how AI answers talk about your brand.", "AI search is mainstream", "Learn more"),
    ("40 checks across 5 weighted areas, a score out of 100 and a verdict.", "AI Visibility Audit Workbook", "Shop now"),
    ("Log mentions, citations and positions per prompt and assistant — with competitor rates.", "AI Visibility Tracking Sheet", "Shop now"),
    ("A KDD 2024 study found citing sources, quotes and statistics raised visibility in AI answers by up to 40% in tests. Templates built on that.", "Content that AI can cite", "Learn more"),
    ("Definition, comparison, best-for, how-to, pricing, FAQ, data and expert Q&A templates.", "Answer-Ready Content Templates", "Shop now"),
    ("65 prompt templates across Discover, Compare, Decide and Brand checks.", "Buyer Prompt Library", "Shop now"),
    ("Monthly report: scorecard, by-assistant table, accuracy issues and next steps — no inflated claims.", "AI Visibility Client Report", "Shop now"),
]
AD_NOTE = ("Campaign: Sales (or Leads → landing page). US, UK, CA, AU, 24–55, interests: SEO, digital marketing, content marketing, marketing agency, ChatGPT (or Advantage+). "
           "$20–40/day; start with ads 01, 02, 04, 05. No ranking/traffic guarantees; keep sources on stat ads; label example data.")

RESEARCH_SUMMARY = ("**Why this niche:** AI answers now sit between buyers and websites — Google AI Overviews has 2B+ monthly users and Pew found fewer clicks when AI summaries appear. "
                    "Brands and agencies want to measure and improve AI visibility; Answerprint is an honest, tool-neutral GEO/AEO kit with sourced numbers.")
LAUNCH_LOCAL = ""
LAUNCH_INTL = """1. **Checkout** — create the 12 products + Pro Kit on Gumroad / Lemon Squeezy / Payhip; upload files from `01-Products`.
2. **Website** — replace the `#buy-<slug>` links in `02-Website/index.html` with your checkout links, then drag the folder onto app.netlify.com/drop.
3. **Proof the honest way** — run the kit on your own site and publish your own baseline (real data, dated).
4. **Socials** — logo + banners from `03-Logo-and-Banners`; post the 9 posts with captions (LinkedIn first).
5. **Ads** — ads 01, 02, 04, 05 (`Ad-Copy.pdf`), Sales objective, $20–40/day."""
OPEN_ITEMS = ("- Name check: web search found no product named 'Answerprint' (3 Dec 2026; similar: answerFORGE, Answerlift, Citewell); do a trademark check.\n"
              "- Domain answerprint.co and handles not purchased; checkout links are `#buy-<slug>` placeholders.\n"
              "- AI crawler names, assistant features and Google's rich-result rules change — re-check before each update.")
