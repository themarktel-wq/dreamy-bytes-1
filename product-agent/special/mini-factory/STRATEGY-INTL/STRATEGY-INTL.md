# INTERNATIONAL STRATEGY (English-speaking buyers: US / UK / Canada / Australia / UAE + global remote workers)

Honest caution first: the international market (Etsy, Gumroad, Creative Market, Shopify) is crowded and prices are low. So this set avoids the saturated generics (basic budget planner, habit tracker, to-do list) and favours **niche-specific professional tools with a worked example**: the buyer should be able to say "this is for my exact job".

## Niches: 146 (groups: {'i-sellers': 6, 'i-food': 10, 'i-property': 9, 'i-trades': 13, 'i-remote': 13, 'i-career': 11, 'i-health': 9, 'i-fitness': 6, 'i-creative': 11, 'i-events': 6, 'i-community': 7, 'i-family': 19, 'i-services': 20, 'i-education': 6})
Sellers (Etsy/Shopify/Amazon/eBay/POD/dropship), food & cottage business, property (agents, managers, landlords, Airbnb), trades, remote freelancers (writers, VAs, designers, devs, editors, bookkeepers, translators, tutors), careers & job seekers, health professionals and students (nurses, CNAs, therapists, dental, pharmacy tech, billers), fitness & studios, creators (photographers, podcasters, YouTubers, authors, course creators), events, community orgs (nonprofits, church, PTA, HOA, youth sports), families (new parents, homeschool, ADHD-friendly, seniors/caregivers, military spouses, relocation, expats, students), services (pet, daycare, notary, tax prep, insurance, mortgage, designers, organisers). Full list: niches_intl.txt.

## Types: 38 NEW builders (no reuse of the Pakistan builders: they carry Rs amounts, Pakistani names and local wording)
Money/admin: sales-tax/VAT tracker, self-employed expense log, mileage log, invoice aging, quarterly set-aside planner, marketplace fee/profit calculator, inventory reorder, listing planner, 3-tier proposal builder, retainer hours, licence/CE tracker, vendor contract payments, rental income/expense, maintenance requests, content repurposing, networking follow-up, required-hours log, writing progress, budget by paycheck, bill due dates, debt payoff, subscription audit, semester deadlines, address change, meal plan + grocery, holiday gift budget, job-search sprint, food temperature log, equipment maintenance. Printables: rental turnover, project brief, client onboarding, caregiver notebook, relocation countdown, interview STAR stories, daily focus, weekly reset, event run of show. Each is functionally distinct from the 205 Pakistan builders (calculation or workflow, not a re-skin). List: types_intl.txt.
Tax/medical/legal wording rule: templates and trackers only, never advice (disclaimers in every file; no rates promised, user types their own rates).

## Dedup rule
Unique by (type, niche) across ALL 1,829 existing products and across INTL batches (`gen/check_unique_intl.py`), slugs not in the vault, same-niche type-name similarity < 0.8, max 12 per type, max 10 per niche. International versions of an existing Pakistan type+niche are allowed only if materially different (currency, units, terminology, paper size): none were needed because all INTL types are new.

## Localisation
USD default, `$#,##0.00` money format (type any currency: note on every sheet), US Letter landscape print setup that fits one page wide (also prints on A4), PDFs delivered in US Letter AND A4 (`-a4.pdf`) plus a low-ink mono PDF, dd-mmm-yyyy dates (unambiguous in US/UK), plain-English labels, no Urdu, Western sample names, Google-Sheets-friendly formulas only (SUM, IF, SUMIF, VLOOKUP, EDATE, NPER, COUNTIF). Not done: a live USD/GBP/EUR/AED switch cell (a number format cannot follow a cell; left as a note), imperial/metric toggle (mileage uses one distance unit you choose on the Rate sheet).

## Pricing
USD 3.99 to 9.99 per single product (docs 3.99-5.99, spreadsheets 4.99-9.99). README price line keeps the vault format `Price: Rs X (USD Y)` at Rs 280/USD rounded to the nearest Rs 10. Bundles planned at USD 12.99-34.99 (INTL-BUNDLES, after the first batches).

## Value layer and QA (same as Pakistan v3)
Worked example sheet, Help sheet, Start-here with as-of date, dashboard + charts, USAGE-GUIDE.pdf, low-ink PDF, README feature claims verified by script (`value_check.py`), LibreOffice recalc 0 errors, visual QA every 4th product at 110 dpi, uniqueness check. Not tested: real Excel / Google Sheets.

## Output
`out/INTL-BATCH-0N-partK.zip` (product folders at the ZIP TOP LEVEL, <=25 MB each) + `out/INTL-BATCH-0N/MANIFEST.csv`, `LISTING-COPY.csv`, `FEATURES.json`, `QA-REPORT.md`, `VIEW-*.png` contact sheets.
