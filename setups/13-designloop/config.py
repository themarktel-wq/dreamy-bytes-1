"""Setup 13 — Designloop (Pakistan): AI graphic design course — Canva + AI tools (Roman Urdu + English). Concept: sketchbook."""
import filegen

BRAND = dict(
    name="Designloop", wordmark="designloop", domain="designloop.pk", market="local", concept="sketchbook",
    extra_fonts=["Caveat:wght@500;700", "Playfair+Display:wght@700", "Poppins:wght@400;700", "Montserrat:wght@700", "Lora:wght@400"],
    tagline="Graphic design seekho — Canva + AI ke saath",
    promise="An AI graphic design course and toolkit for Pakistan: design principles, Canva + AI workflows, prompts, colour contrast checker, font pairs, layout blueprints, brand kit, client forms, pricing, tracker, portfolio and licence guidance.",
    name_story="'Design' + 'loop' — idea → sketch → design → feedback, again and again, faster with AI.",
    primary="#E8553D", accent="#3A86FF", highlight="#FFE066", ink="#1F1B16", paper="#FBF7EE", soft="#FFF1C1",
    display_font="Archivo", whatsapp="923147352474", handle="@designloop.pk",
    support="Questions? WhatsApp 0314-7352474 — hum madad karenge.",
    license_note="Personal use licence. Sharing or reselling the course files is not allowed.",
    contact_line="WhatsApp: 0314-7352474 · JazzCash / Easypaisa / Bank transfer",
    banner_line="Design seekho, [[AI ke saath]]",
    banner_sub="Course + 11 tools · Canva · AI images · branding · clients",
    banners={"facebook-cover": (1640, 624), "youtube-banner": (2560, 1440), "og-image": (1200, 630), "instagram-square": (1080, 1080)},
)

CATEGORIES = {"course": "Course", "design": "Design Basics", "ai": "AI & Canva", "clients": "Clients & Career"}
CAT_STYLE = {"course": ("#FBF7EE", "#1F1B16", "#E8553D"), "design": ("#EEF4FF", "#1F1B16", "#3A86FF"),
             "ai": ("#FFF6D8", "#1F1B16", "#FFE066"), "clients": ("#FDEDEA", "#1F1B16", "#E8553D")}

COURSE = """
# Course ka naqsha
10 modules, har module ke end par **practice task**. Goal: design ke basics pakke karna, Canva + AI tools se tez aur saaf kaam karna, aur portfolio ke saath pehle clients tak pahunchna.

> Aapko chahiye: laptop (ya achha phone + tablet), Canva free account (Pro baad mein), ek AI chat tool (ChatGPT/Claude/Gemini) aur roz 1–2 ghante.

## Module 1 — Design ka dimagh
AI achhi design nahi banata — **aap** banate ho. AI sirf tez karta hai. Pehle 6 basics:
| Principle | Matlab | Galti |
|---|---|---|
| Hierarchy | Sab se important cheez sab se bari/bold | Har cheez same size |
| Alignment | Har element kisi line se juda ho | Random jagah par text |
| Contrast | Text background se saaf alag | Halka text halki background par |
| Spacing | Saans lene ki jagah (white space) | Har kona bhara hua |
| Repetition | Same fonts/colours poori design mein | 5 fonts, 8 colours |
| Proximity | Related cheezein paas paas | Price aur product door door |

**Practice:** 3 design posts dhoondo aur har ek mein 6 principles dhoondo (**Design Principles Cheat Sheets**).

## Module 2 — Colour
- 60-30-10 rule: 60% main, 30% secondary, 10% accent.
- **Contrast check:** text aur background ka contrast ratio kam se kam 4.5:1 (normal text) — **Colour Palette & Contrast Workbook** khud calculate karti hai.
- Brand ke 3–5 colours, hex codes ke saath.

## Module 3 — Typography
- Max 2 fonts: ek heading, ek body. **Font Pairing Guide** mein 20 pairs.
- Urdu text ke liye Noto Nastaliq Urdu jaise proper Urdu fonts; Roman Urdu ke liye normal Latin fonts.
- Line length 45–75 characters, line height 1.3–1.6.

## Module 4 — Canva mastery
Brand Kit, grids aur frames, alignment tools, Magic Resize (Pro), background remover, animations, templates ko **customise** karna (copy-paste nahi).

## Module 5 — AI image tools
- Canva AI features (Magic Media, Magic Edit, Magic Expand — plan ke hisaab se), Adobe Firefly, ChatGPT images, Ideogram, Gemini.
- Prompt formula: **subject + style + composition + lighting + colours + aspect ratio** (**Canva + AI Prompt Pack**).
- AI text-in-image aksar galat hota hai — text Canva mein khud likho.

## Module 6 — Layouts jo kaam karte hain
**Post Layout Blueprints:** 30 formulas — announcement, offer, quote, carousel, before/after, product, event, hiring, thumbnail, story.

## Module 7 — Branding
Logo concepts (AI sirf ideas ke liye — final logo vector mein khud), colours, fonts, voice → **Brand Kit Template**.

## Module 8 — Client work
**Client Brief & Feedback Forms**, revisions ka system, file delivery (PNG, PDF print, source link), **Design Project Tracker**.

## Module 9 — Pricing aur portfolio
**Design Pricing Calculator** (hours × rate + revisions + rush), **Portfolio & Gig Kit** — Behance, Instagram, Fiverr/Upwork.

## Module 10 — Licence aur ethics
**Copyright, Licences & AI Use Guide:** fonts/images ka licence, AI images ka commercial use, kisi brand/artist ki copy nahi, client ko honest batana.

---
# Honest baat
- Design skill practice se aati hai — roz design banao, feedback lo.
- Hum earning ki guarantee nahi dete.
- Canva/AI tools ke features aur plans badalte rehte hain — current plan check karo.
"""

CHEATS = """
# Design Principles Cheat Sheets
Print karke desk par lagao.

## 1. Hierarchy — 3 levels
| Level | Kya | Size (post 1080px) |
|---|---|---|
| 1 | Headline / main message | 70–120 px |
| 2 | Sub-headline / key detail | 36–50 px |
| 3 | Body, CTA, handle | 24–32 px |

## 2. Alignment
- Ek strong left edge ya centre — mix mat karo.
- Canva: Position → Align; ruler aur margins on rakho.

## 3. Contrast
- Text/background contrast ≥ 4.5:1 (bara text ≥ 3:1).
- Photo par text: dark overlay 30–50% ya solid box.

## 4. Spacing
- Margins: post ke har taraf kam se kam 60–80 px.
- Group ke andar spacing < groups ke beech spacing.

## 5. Colour
- 60-30-10. Accent sirf CTA/important cheez par.

## 6. Type
- 2 fonts max. Bold heading + simple body.
- ALL CAPS sirf short labels.

## 7. Before you export — checklist
[ ] 3-second test: main message samajh aaya?
[ ] Spelling check (Urdu/English)
[ ] Contrast theek
[ ] Logo/handle ek jagah, chhota
[ ] Mobile par parh sakte ho
[ ] Sahi size aur format (PNG post, PDF print, JPG photo)

## Common sizes
| Use | Size (px) |
|---|---|
| Instagram post (portrait) | 1080 × 1350 |
| Instagram/FB story, reel cover | 1080 × 1920 |
| Facebook cover | 1640 × 624 (safe area centre) |
| YouTube thumbnail | 1280 × 720 |
| YouTube banner | 2560 × 1440 (safe 1546 × 423) |
| LinkedIn post | 1200 × 1200 / 1080 × 1350 |
| A4 print | 210 × 297 mm, 300 dpi, bleed 3 mm |
"""

PROMPTS = """
# Canva + AI Prompt Pack — 50 prompts
Formula: **subject + style + composition + lighting + colours + aspect ratio**. [Brackets] badlo. Output check karo: haath/ungliyan, text, logos, ajeeb details.

## Product & ecommerce (10)
1. "[Product] on a clean [colour] studio background, soft shadow, top-down, minimal, high detail, 1:1."
2. "[Product] lifestyle scene on a wooden table near a window, morning light, cozy, shallow depth of field, 4:5."
3. "Flat lay of [products] with [props], pastel [colour] background, even lighting, 4:5."
4. "Close-up texture shot of [material], macro, soft light."
5. "[Food item] on a [colour] plate, Pakistani home kitchen style, warm light, 45° angle."
6. "Empty podium in [colour] for product placement, studio light, 1:1." (Canva mein product khud lagao)
7. "Seasonal background for [Eid/Ramadan/winter sale], abstract, no text, [colours], 4:5."
8. "Gift box arrangement, festive, [colours], soft bokeh lights."
9. "Clothing on a hanger against a plain wall, natural light, minimal."
10. "Skincare bottle among [ingredients], fresh, clean, bright light."

## Social backgrounds & illustrations (10)
11. "Abstract gradient background, [colour] to [colour], soft grain, no text, 4:5."
12. "Flat vector illustration of [scene], simple shapes, [palette], white background."
13. "Isometric illustration of [concept], clean, [colours]."
14. "Paper-cut style illustration of [scene]."
15. "Minimal line icons set: [list], consistent stroke, black on white."
16. "Hand-drawn doodle frame, black ink, white background."
17. "Pattern of [motif] for background, seamless, [colours]."
18. "3D clay-style icon of [object], soft light, pastel."
19. "Watercolour texture background, [colour], light."
20. "Photo of a modern Pakistani [office/café/classroom], natural light, no people/with people."

## Text & copy for designs (10)
21. "[Offer] ke liye 10 short headlines (max 6 words), English + Roman Urdu."
22. "Is post ka 3-level text banao: headline, sub-line, CTA: [details]."
23. "Carousel ke 7 slides ka text: hook, 5 points, CTA: [topic]."
24. "Ye caption chhota aur catchy karo, 2 emojis max: [caption]."
25. "YouTube thumbnail ke liye 5 text options, 3–4 words: [video title]."
26. "Business card ke liye tagline options: [business]."
27. "Event poster ka text hierarchy: [event details]."
28. "Hiring post ka text: role, 3 requirements, apply method: [details]."
29. "Ye design copy check karo — spelling, clarity, CTA: [text]."
30. "Roman Urdu headline ko natural banao, desi tone: [text]."

## Canva AI features (10) — feature names/plans change, check your plan
31. Magic Write: "Write 5 Instagram captions for [brand] about [topic], friendly tone."
32. Magic Media (image): "[subject], [style], [lighting], [colours]."
33. Magic Edit: select area → "replace with [object]".
34. Magic Expand: photo ko 4:5 ya 9:16 mein expand karo.
35. Magic Eraser: unwanted object hatao.
36. Background Remover: product photo cutout.
37. Magic Resize: post → story → cover.
38. Translate: design ka text [language] mein.
39. Brand Kit: colours/fonts set karke template banao.
40. Magic Design: "A sale post for [shop] in [colours]" → phir customise.

## Branding & logos (10) — ideas only, final logo khud vector mein
41. "Logo concept ideas for [business]: 10 directions — symbol, wordmark, monogram."
42. "Moodboard description for a [style] brand: colours, textures, fonts, images."
43. "5 colour palettes (hex codes) for a [type] brand, with use notes."
44. "Brand voice: 5 adjectives + do/don't examples for [business]."
45. "Simple flat symbol of [object] for a logo, black on white, no text."
46. "Name + tagline ideas for [business]." (trademark khud check karo)
47. "Business card layout ideas, front/back, for [brand]."
48. "Social media highlight icons set for [topics], line style."
49. "Packaging label design ideas for [product]."
50. "Critique this design description like a senior designer: [describe]."
"""

FONTS = """
# Font Pairing Guide — 20 pairs (all free Google Fonts)
Heading + body. Canva mein zyada tar available hain; na hon to Google Fonts se download karke Canva Pro mein upload (licence check).

| # | Heading | Body | Mood | Use |
|---|---|---|---|---|
| 1 | Playfair Display | Lora | Elegant | Fashion, bridal, food |
| 2 | Poppins | Poppins | Clean, modern | Tech, education |
| 3 | Montserrat | Open Sans | Strong, simple | Business, corporate |
| 4 | Archivo | Inter | Bold, editorial | Agencies, startups |
| 5 | Bebas Neue | Roboto | Loud | Sales, sports, events |
| 6 | Oswald | Lato | Compact | Posters |
| 7 | DM Serif Display | DM Sans | Premium | Real estate, salons |
| 8 | Raleway | Merriweather | Light + classic | Blogs, NGOs |
| 9 | Space Grotesk | Inter | Techy | SaaS, AI |
| 10 | Abril Fatface | Work Sans | Dramatic | Magazines |
| 11 | Fraunces | Manrope | Warm | Cafés, bakeries |
| 12 | Anton | Source Sans 3 | Impact | Thumbnails |
| 13 | Cormorant Garamond | Montserrat | Luxury | Jewellery |
| 14 | Rubik | Rubik | Friendly | Kids, apps |
| 15 | Syne | Inter | Creative | Studios |
| 16 | Josefin Sans | Nunito | Soft | Beauty |
| 17 | Archivo Black | Archivo | Heavy | Ads |
| 18 | Libre Baskerville | Source Sans 3 | Trust | Law, finance |
| 19 | Caveat (accent) | Poppins | Handwritten | Notes, highlights |
| 20 | Noto Nastaliq Urdu | Noto Sans | Urdu text | Urdu posts |

## Rules
- Body text kabhi decorative font mein nahi.
- Ek design mein max 2 fonts (+ ek accent rarely).
- Heading bold, body regular — weight se contrast.
"""

LAYOUTS = """
# Post Layout Blueprints — 30 formulas
Har blueprint: **kab use karo · structure · tip**. Canva mein grid on karke banao.

## Announcements & offers (8)
1. **Big offer:** headline top, product centre, price + CTA bottom. Tip: price sab se bara number.
2. **Split:** left photo, right text block. Tip: text side solid colour.
3. **Badge:** product + circle badge "20% OFF". Tip: badge accent colour.
4. **Countdown:** "3 days left" giant number. Tip: number 40% height.
5. **New arrival:** full photo, bottom strip text.
6. **Bundle:** 3 products row + total price.
7. **Free delivery:** icon + one line. Tip: simple.
8. **Eid/Ramadan:** pattern border + centre message (no clichés overload).

## Education & carousels (8)
9. **Hook slide:** 5–7 words + arrow "swipe".
10. **Numbered tips:** big number left, tip right.
11. **Myth vs fact:** two boxes, red/green.
12. **Checklist:** ticks + short lines.
13. **Step-by-step:** 1→2→3 with icons.
14. **Comparison table:** 2 columns.
15. **Quote:** big quote marks, name small.
16. **Summary slide:** recap + CTA.

## Brand & trust (7)
17. **Behind the scenes:** photo + handwritten note.
18. **Team/hiring:** role big, requirements list.
19. **Process:** 4 icons in a row.
20. **FAQ:** question bold, answer short.
21. **Before/after:** split vertical with labels. (Sirf apna asli kaam ya clearly labelled samples)
22. **Stats:** one sourced number giant + source small.
23. **Event:** date block + title + venue.

## Video & thumbnails (7)
24. **YouTube thumbnail:** face/object right, 3–4 words left, high contrast.
25. **Reel cover:** title centre, consistent style.
26. **Story poll:** question top, sticker middle.
27. **Story link:** "Tap" arrow to link sticker.
28. **Podcast cover:** square, name big, guest small.
29. **Webinar banner:** title, date/time, speaker.
30. **Highlight covers:** same icon style, brand colour.
"""

BRANDKIT = """
# Brand Kit Template
Client ke saath bharo — phir Canva Brand Kit mein daalo.

## 1. Basics
| Item | Answer |
|---|---|
| Brand name | |
| Tagline | |
| What we sell | |
| Who buys (age, city, interests) | |
| 3 competitors | |
| 3 brands we like the look of (inspiration, not copy) | |

## 2. Personality
5 adjectives: [ ] [ ] [ ] [ ] [ ]
We are … / We are not …

## 3. Logo
| Version | Use |
|---|---|
| Primary (full colour) | Website, posts |
| Mono (black/white) | Stamps, print |
| Icon only | Profile picture, favicon |
Clear space = height of logo symbol. Min size: 24 px digital / 15 mm print.

## 4. Colours
| Role | Name | HEX | Use |
|---|---|---|---|
| Primary | | | 60% |
| Secondary | | | 30% |
| Accent | | | 10% — CTAs |
| Dark text | | | |
| Light background | | | |
(Contrast check with the Colour Palette & Contrast Workbook.)

## 5. Fonts
| Role | Font | Weight | Size range |
|---|---|---|---|
| Heading | | | |
| Body | | | |
| Urdu (if needed) | | | |

## 6. Imagery
Photo style: [ ] bright [ ] moody [ ] lifestyle [ ] studio · Illustration style: · Icons: line / filled

## 7. Do / Don't
| Do | Don't |
|---|---|
| | |
"""

BRIEF = """
# Client Brief & Feedback Forms

## Design brief
| Question | Client answer |
|---|---|
| Project type (post, logo, flyer, thumbnail…) | |
| Goal (sell, inform, hire, event) | |
| Main message (one line) | |
| Must-have text (exact) | |
| Size/format + where used | |
| Brand colours/fonts/logo files | |
| References (links) + what you like in them | |
| What you don't want | |
| Deadline | |
| Budget/package | |
| Decision maker | |

## Revision rules (send before starting)
- Package includes [2] revision rounds.
- A round = one combined list of changes.
- New ideas after approval = new work (quoted separately).
- Final files after full payment.

## Feedback form (send with each draft)
| # | Where (top/middle/bottom) | Change requested | Why |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
Overall: [ ] Approved [ ] Small changes [ ] Needs another direction

## Delivery message
"Assalam o Alaikum! Final files attached: [PNG for posts, PDF for print, Canva link view/edit]. Fonts used: [ ]. Agar kuch aur chahiye to batayein — shukriya!"
"""

PORTFOLIO = """
# Portfolio & Gig Kit

## 6 portfolio projects (fictional brands — clearly labelled "concept")
| # | Project | Shows |
|---|---|---|
| 1 | Café brand kit + 3 posts | Branding, consistency |
| 2 | Clothing sale campaign (post, story, banner) | Offers, resizing |
| 3 | YouTube thumbnails × 6 | Contrast, hierarchy |
| 4 | Event poster + ticket | Print, typography |
| 5 | 7-slide educational carousel | Layout systems |
| 6 | Real estate flyer + business card | Print, trust |

## Where
- Instagram/Behance: same 6 projects, case-study captions (masla → idea → result).
- Fiverr gig gallery / Upwork portfolio.

## Gig titles
- "I will design scroll-stopping social media posts for your brand"
- "I will design YouTube thumbnails that get clicked" (no view guarantees)
- "I will create a complete brand kit for your small business"

## Packages (example)
| | Basic | Standard | Premium |
|---|---|---|---|
| Posts | 3 | 7 | 15 |
| Revisions | 1 | 2 | 3 |
| Source file (Canva link) | — | ✓ | ✓ |
| Delivery | 2 days | 3 days | 5 days |
Price apne Design Pricing Calculator se.

## Honest rules
[ ] Concept projects clearly labelled
[ ] No copied designs or other designers' work
[ ] AI images ka licence theek
"""

LICENCE = """
# Copyright, Licences & AI Use Guide
General guidance — legal advice nahi. Har tool ke current terms check karo.

## Fonts
- Google Fonts: commercial use ke liye free (SIL Open Font License).
- "Free for personal use" fonts client work mein **nahi**.

## Photos & elements
- Canva Free/Pro elements: Canva licence ke andar use; standalone resell (e.g. sirf element bechna) nahi.
- Unsplash/Pexels: free use, lekin logos/brands/recognisable logon ke saath dhyan.
- Google Images se utha ke use karna = copyright risk.

## AI images
- Har tool (Canva, Firefly, ChatGPT, Ideogram, Midjourney) ke apne commercial-use terms hain — plan ke hisaab se check karo.
- Kisi zinda artist ke style ki naqal, kisi brand ka logo/character, ya real insaan ki fake image mat banao.
- AI se bana logo trademark karwana mushkil ho sakta hai — final logo khud vector mein banao.
- Client ko batao ke AI tools use hue (agar poochein ya zaroori ho).

## Client files
- Final payment ke baad files/rights — brief mein likho.
- Portfolio mein client ka kaam dikhane se pehle ijazat lo.

## Checklist
[ ] Fonts commercial-OK
[ ] Images licensed / own / AI with commercial terms
[ ] No copied logos/characters
[ ] Client approval for portfolio use
"""


def contrast(path, p, cfg):
    def lum(col, r):
        ch = lambda i: f'(HEX2DEC(MID(SUBSTITUTE({col}{r},"#",""),{i},2))/255)'
        lin = lambda i: f'IF({ch(i)}<=0.03928,{ch(i)}/12.92,(({ch(i)}+0.055)/1.055)^2.4)'
        return f'(0.2126*{lin(1)}+0.7152*{lin(3)}+0.0722*{lin(5)})'
    filegen.xlsx(path, cfg.BRAND, "Colour Palette & Contrast Workbook", [
        dict(name="Contrast", intro="Text colour aur background colour ke HEX codes daalo (#RRGGBB). Contrast ratio aur WCAG verdict khud aata hai: normal text ke liye 4.5+, bare text ke liye 3+.",
             headers=["Pair name", "Text HEX", "Background HEX", "Contrast ratio", "Normal text", "Large text (24px+)", "Notes"],
             rows=[["Black on white", "#000000", "#FFFFFF", None, None, None, ""], ["Brand coral on cream", "#E8553D", "#FBF7EE", None, None, None, "Headlines only?"],
                   ["White on blue", "#FFFFFF", "#3A86FF", None, None, None, ""], ["Grey on white", "#999999", "#FFFFFF", None, None, None, "Too light for body"],
                   ["Ink on yellow", "#1F1B16", "#FFE066", None, None, None, ""]],
             fill_rows=35, widths=[26, 12, 15, 14, 12, 16, 28],
             formulas={"D": f'=IFERROR(IF(OR(B{{r}}="",C{{r}}=""),"",ROUND((MAX({lum("B", "{r}")},{lum("C", "{r}")})+0.05)/(MIN({lum("B", "{r}")},{lum("C", "{r}")})+0.05),2)),"check HEX")',
                       "E": '=IF(ISNUMBER(D{r}),IF(D{r}>=7,"AAA",IF(D{r}>=4.5,"AA PASS","FAIL")),"")',
                       "F": '=IF(ISNUMBER(D{r}),IF(D{r}>=4.5,"AAA",IF(D{r}>=3,"AA PASS","FAIL")),"")'},
             highlight_rules={"E": ("equal", '"FAIL"', "F8D7DA")}),
        dict(name="Palette", intro="Brand palette — 60/30/10 roles.", headers=["Role", "Colour name", "HEX", "Share", "Use"],
             rows=[["Primary", "Coral", "#E8553D", 0.1, "CTAs, highlights"], ["Secondary", "Ink", "#1F1B16", 0.3, "Text, headings"], ["Main background", "Cream", "#FBF7EE", 0.6, "Backgrounds"],
                   ["Support", "Blue", "#3A86FF", None, "Links, icons"], ["Highlight", "Yellow", "#FFE066", None, "Marker highlights"]],
             widths=[18, 16, 12, 9, 26], pct_cols=["D"]),
    ])


def pricing(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Design Pricing Calculator", [
        dict(name="Pricing", intro="Har deliverable ka price: hours × rate + revisions + rush. Apna hourly rate Settings mein. Example rows.",
             headers=["Deliverable", "Qty", "Hours each", "Revision hours", "Rush? (Yes/No)", "Tool cost (PKR)", "Base (PKR)", "Rush fee", "Price (PKR)", "Price per piece", "Price (USD)"],
             rows=[["Social posts", 7, 0.75, 1.5, "No", 0, None, None, None, None, None], ["YouTube thumbnail", 4, 1, 1, "Yes", 0, None, None, None, None, None],
                   ["Brand kit (logo concepts + colours + fonts)", 1, 10, 3, "No", 1000, None, None, None, None, None], ["Event poster (print)", 1, 3, 1, "No", 0, None, None, None, None, None]],
             fill_rows=26, widths=[34, 6, 10, 13, 12, 13, 12, 10, 12, 13, 11],
             formulas={"G": '=IF(A{r}="","",ROUND((B{r}*C{r}+D{r})*Settings!$B$5+F{r},0))', "H": '=IF(A{r}="","",IF(E{r}="Yes",ROUND(G{r}*Settings!$B$6,0),0))',
                       "I": '=IF(A{r}="","",ROUND((G{r}+H{r})/100,0)*100)', "J": '=IFERROR(ROUND(I{r}/B{r},0),"")', "K": '=IFERROR(ROUND(I{r}/Settings!$B$7,0),"")'},
             dropdowns={"E": ["Yes", "No"]}),
        dict(name="Settings", intro="Apna rate, rush % aur USD rate.", headers=["Setting", "Value"],
             rows=[["Hourly rate (PKR)", 1200], ["Rush fee %", 0.5], ["PKR per USD", 280]], widths=[22, 12]),
    ])
    import openpyxl
    wb = openpyxl.load_workbook(path)
    wb["Settings"]["B6"].number_format = "0%"
    for c in "GHIJ":
        for r in range(5, 35):
            wb["Pricing"][f"{c}{r}"].number_format = "#,##0"
    wb.save(path)


def tracker(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Design Project Tracker", [
        dict(name="Projects", intro="Har project ki row. Days left aur status colour khud. Example rows fictional.",
             headers=["Client", "Project", "Start", "Deadline", "Days left", "Status", "Revisions used", "Revisions included", "Over limit?", "Price (PKR)", "Paid?"],
             rows=[["Chai Corner (example)", "7 posts", "2026-12-02", "2026-12-06", None, "In progress", 1, 2, None, 6400, "50%"],
                   ["Noor Boutique (example)", "Sale campaign", "2026-12-03", "2026-12-10", None, "Brief", 0, 2, None, 12000, "No"]],
             fill_rows=58, date_cols=["C", "D"], widths=[24, 20, 12, 12, 10, 13, 14, 16, 12, 12, 9],
             formulas={"E": '=IF(D{r}="","",IF(F{r}="Delivered","—",D{r}-TODAY()))', "I": '=IF(G{r}="","",IF(G{r}>H{r},"YES — quote extra","No"))'},
             dropdowns={"F": ["Brief", "In progress", "Feedback", "Revisions", "Delivered"], "K": ["No", "50%", "Yes"]},
             highlight_rules={"I": ("equal", '"YES — quote extra"', "F8D7DA")}),
    ])


PRODUCTS = [
    dict(id=1, slug="ai-graphic-design-course", name="AI Graphic Design Course", cat="course", fmt="pdf", price=2990, mrp=5990, badge="Start here",
         tagline="10 modules — basics se Canva + AI aur clients tak.",
         desc="Roman Urdu + English course: design principles, colour, typography, Canva, AI image tools, layouts, branding, client work, pricing, portfolio aur licences.",
         outcomes=["Design basics pakke", "Canva + AI se tez kaam", "Portfolio + clients"],
         includes=["10 modules + practice tasks", "Principles table", "Honest expectations"], content=COURSE),
    dict(id=2, slug="design-principles-cheat-sheets", name="Design Principles Cheat Sheets", cat="design", fmt="pdf", price=990, mrp=1990, badge="Popular",
         tagline="Hierarchy, alignment, contrast, spacing + sizes.",
         desc="Print-ready cheat sheets for the 6 principles, colour and type rules, an export checklist and common social/print sizes.",
         outcomes=["Galtiyan khud pakro", "Sahi sizes", "Clean designs"],
         includes=["7 cheat sheets", "Export checklist", "Sizes table"], content=CHEATS),
    dict(id=3, slug="canva-ai-prompt-pack", name="Canva + AI Prompt Pack", cat="ai", fmt="pdf", price=1290, mrp=2490, badge="AI",
         tagline="50 prompts — images, backgrounds, copy, Canva AI, branding.",
         desc="Prompt formula and 50 prompts for product photos, backgrounds, illustrations, design copy, Canva AI features and branding ideas.",
         outcomes=["Behtar AI images", "Tez copy", "Canva AI ka sahi use"],
         includes=["50 prompts", "5 sections", "Prompt formula"], content=PROMPTS),
    dict(id=4, slug="colour-contrast-workbook", name="Colour Palette & Contrast Workbook", cat="design", fmt="xlsx", price=1290, mrp=2490,
         tagline="HEX daalo — contrast ratio aur PASS/FAIL khud.",
         desc="WCAG contrast checker in a spreadsheet (ratio, AA/AAA for normal and large text) plus a 60-30-10 brand palette sheet.",
         outcomes=["Parhne layak designs", "Professional palettes", "Client ko proof"],
         includes=["40-pair contrast checker", "Palette sheet"], content=contrast),
    dict(id=5, slug="font-pairing-guide", name="Font Pairing Guide", cat="design", fmt="pdf", price=990, mrp=1990,
         tagline="20 free Google Font pairs + Urdu font note.",
         desc="20 heading/body pairs with mood and best use, plus rules for using fonts well.",
         outcomes=["Font confusion khatam", "Premium look", "Commercial-safe fonts"],
         includes=["20 pairs table", "Rules"], content=FONTS),
    dict(id=6, slug="post-layout-blueprints", name="Post Layout Blueprints", cat="ai", fmt="pdf", price=1290, mrp=2490,
         tagline="30 layout formulas — offers, carousels, trust, thumbnails.",
         desc="30 proven layout structures with when-to-use and tips — build them in Canva on a grid.",
         outcomes=["Blank page ka darr khatam", "Consistent feed", "Tez kaam"],
         includes=["30 blueprints", "4 groups"], content=LAYOUTS),
    dict(id=7, slug="brand-kit-template", name="Brand Kit Template", cat="clients", fmt="docx", price=990, mrp=1990,
         tagline="Basics, personality, logo, colours, fonts, imagery.",
         desc="Editable brand guidelines template to fill with clients, then load into Canva Brand Kit.",
         outcomes=["Professional branding", "Clear client approvals", "Consistent designs"],
         includes=["7 sections", "Do/Don't table"], content=None),
    dict(id=8, slug="client-brief-forms", name="Client Brief & Feedback Forms", cat="clients", fmt="docx", price=990, mrp=1990,
         tagline="Brief, revision rules, feedback form, delivery message.",
         desc="Editable brief, revision rules, structured feedback form and a delivery message.",
         outcomes=["Kam revisions", "Clear scope", "Happy clients"],
         includes=["Brief form", "Revision rules", "Feedback form"], content=None),
    dict(id=9, slug="design-pricing-calculator", name="Design Pricing Calculator", cat="clients", fmt="xlsx", price=990, mrp=1990,
         tagline="Hours × rate + revisions + rush = fair price.",
         desc="Price per deliverable in PKR and USD with revision hours, rush fee and tool costs — rounded to the nearest 100.",
         outcomes=["Sasta kaam band", "Confident quotes", "USD prices bhi"],
         includes=["30-row calculator", "Settings"], content=pricing),
    dict(id=10, slug="design-project-tracker", name="Design Project Tracker", cat="clients", fmt="xlsx", price=990, mrp=1990,
         tagline="Deadlines, days left, revisions, payments.",
         desc="Track every project: days left, status, revisions used vs included (with an over-limit flag) and payment status.",
         outcomes=["Deadlines miss nahi", "Revisions control", "Payments yaad"],
         includes=["60-project tracker", "Over-limit flag"], content=tracker),
    dict(id=11, slug="portfolio-gig-kit", name="Portfolio & Gig Kit", cat="course", fmt="pdf", price=990, mrp=1990,
         tagline="6 portfolio projects, gig titles, packages.",
         desc="Which 6 concept projects to build, where to post them, gig titles and example packages — with honest rules.",
         outcomes=["Portfolio 2 hafte mein", "Gig ready", "Honest samples"],
         includes=["6-project plan", "Gig titles", "Packages table"], content=PORTFOLIO),
    dict(id=12, slug="licence-ai-use-guide", name="Copyright, Licences & AI Use Guide", cat="ai", fmt="pdf", price=990, mrp=1990, badge="Must-have",
         tagline="Fonts, photos, AI images, client files — kya allowed hai.",
         desc="Practical licence guidance for fonts, stock, Canva elements and AI images, plus client-file and portfolio rules.",
         outcomes=["Copyright masle se bachao", "Client ka bharosa", "Safe AI use"],
         includes=["Fonts/photos/AI sections", "Checklist"], content=LICENCE),
]

_DOCX = {"brand-kit-template": ("Brand Kit Template", BRANDKIT), "client-brief-forms": ("Client Brief & Feedback Forms", BRIEF)}
for _p in PRODUCTS:
    if _p["slug"] in _DOCX:
        _t, _m = _DOCX[_p["slug"]]
        _p["content"] = (lambda t, m: lambda path, p, cfg: filegen.docx(path, cfg.BRAND, t, m))(_t, _m)

BUNDLE = dict(name="Designloop Pro Pass", tagline="Course + 11 tools — principles, Canva + AI, colour, fonts, layouts, branding aur clients.",
              price=6999, mrp=sum(p["mrp"] for p in PRODUCTS))

SITE = dict(
    lang="en",
    bar="Pro Pass: course + 11 tools [[Rs 6,999]]",
    kicker="AI graphic design course · Pakistan",
    h1=("Design seekho,", "AI ke saath."),
    lead="Design principles, Canva + AI workflows, prompts, colour checker, font pairs, layouts, brand kit aur client tools — ek course aur 11 tools, [[Pakistan]] ke designers ke liye.",
    trust=["Instant WhatsApp delivery", "JazzCash · Easypaisa · Bank", "Roman Urdu + English"],
    hero_covers=["ai-graphic-design-course", "canva-ai-prompt-pack", "colour-contrast-workbook"],
    how_title="Basics. AI. Clients.",
    steps=[("Basics pakke karo", "6 principles, colour, fonts — cheat sheets aur contrast checker ke saath."),
           ("AI se tez banao", "Canva + AI prompts aur 30 layout blueprints."),
           ("Clients ke liye kaam", "Brief forms, brand kit, pricing, tracker aur portfolio kit.")],
    products_title="1 course. 11 tools.",
    products_sub="Course, design basics, AI & Canva, clients — click karo aur andar dekho.",
    bundle_points=["AI Graphic Design Course", "All 11 tools (PDF, Excel, Word)", "50 AI prompts", "WhatsApp support"],
    faq_title="Sawal jawab",
    faq=[("Bilkul beginner hoon — chalega?", "Haan. Course design ke basics se shuru hota hai, phir Canva aur AI tools."),
         ("Canva Pro zaroori hai?", "Nahi. Free Canva se shuru karo; kuch AI features ke liye Pro chahiye — course batata hai kaunse."),
         ("Photoshop/Illustrator?", "Course Canva + AI par focus karta hai. Logo final karne ke liye vector tool ka zikr hai."),
         ("Kya earning guarantee hai?", "Nahi. Skill practice se aati hai; course process, tools aur portfolio plan deta hai."),
         ("Files kaise milengi?", "Payment ke baad WhatsApp/email par, usually kuch minutes mein."),
         ("Payment?", "JazzCash, Easypaisa ya bank transfer — details WhatsApp par.")],
    labels=dict(all="All", view="View", includes="What's inside", buy="Order on WhatsApp", bundle_link="See the Pro Pass", nav_products="Products",
                nav_how="How it works", nav_bundle="Pro Pass", cta1="Browse products", save="Save", one_time="One-time payment · instant delivery",
                buy_bundle="Order Pro Pass on WhatsApp"),
    wa_text="Assalam o Alaikum! Mujhe Designloop ka \"{name}\" ({price}) chahiye. Payment details bhej dein.",
    og_banner="og-image",
)

POSTS = [
    dict(slug="launch", kind="sketch", tag="NEW!", head="Design seekho, [[AI ke saath]].", size=82, variant=0,
         notes=[("headline — sab se bara", 0, 300, 150, 330, 10), ("AI image yahan", 730, 60, 650, 140, 160), ("CTA — accent colour", 0, 560, 150, 620, -10)]),
    dict(slug="before-after", kind="beforeafter", head="Same content. [[Better]] design.", size=80, sub="Hierarchy + spacing + 2 fonts"),
    dict(slug="six-principles", kind="lined", head="Design ke [[6 rules]]", size=86,
         items=[("Hierarchy", "sab se important = sab se bara", True), ("Alignment", "har cheez ek line se", True), ("Contrast", "text saaf parha jaye", True),
                ("Spacing", "saans lene ki jagah", False), ("Repetition", "same fonts, same colours", False), ("Proximity", "related cheezein paas", False)]),
    dict(slug="palette", kind="palette", head="60 · 30 · [[10]] colour rule", size=84, sub="main · secondary · accent",
         swatches=[("#FBF7EE", "60% cream"), ("#1F1B16", "30% ink"), ("#E8553D", "10% coral")]),
    dict(slug="fonts", kind="fonts", head="Sirf [[2 fonts]]. Bas.", size=86,
         pairs=[("Playfair Display", "Lora", "elegant"), ("Montserrat", "Poppins", "clean"), ("Archivo", "Inter", "bold")]),
    dict(slug="ai-tip", kind="note", head="AI tip jo [[time bachaye]]", size=80, note_color="#FFE066", note_size=64, arrow=True,
         note="AI image mein text<br>mat likhwao —<br>aksar galat aata hai.<br><br>Text Canva mein<br>khud likho ✍"),
    dict(slug="contrast", kind="note", head="Ye text [[parh]] sakte ho?", size=84, note_color="#FFFFFF", note_size=58,
         note='<span style="color:#BDB6AA">Halka grey text = FAIL</span><br><span style="color:#1F1B16">Dark text = PASS ✓</span><br><br><span style="font-size:40px">Contrast 4.5 : 1 se kam nahi —<br>workbook khud check karta hai</span>'),
    dict(slug="layouts", kind="sketch", head="Blank page? [[30 layouts]] ready.", size=78, variant=1,
         notes=[("hook — 5 words", 0, 40, 150, 70, 10), ("visual yahan", 730, 260, 650, 330, 160), ("swipe →", 0, 600, 150, 640, -10)]),
    dict(slug="pro-pass", kind="offer", tag="PRO PASS", head="Course + 11 tools, [[ek price]]", size=76, cta="WhatsApp"),
]
CAPTIONS = [
    "Design ka dimagh + AI ki speed. ✏️\nDesignloop: AI graphic design course + 11 tools — Canva, AI images, colour, fonts, layouts, branding, clients.\nWhatsApp 0314-7352474\n#graphicdesignpakistan #canva #aidesign",
    "Same content, better design: hierarchy, spacing aur 2 fonts ka farq. Aap ki design kis taraf hai? 👇\n#designtips #canvatips",
    "Design ke 6 rules — save karo 📌 Hierarchy, alignment, contrast, spacing, repetition, proximity.\n#graphicdesign #learndesign",
    "60-30-10 rule: 60% main, 30% secondary, 10% accent. Accent sirf CTA par.\n#colortheory #branding",
    "Sirf 2 fonts. Heading bold, body simple. 20 free pairs guide mein.\n#typography #fonts",
    "AI tip: image mein text mat likhwao — Canva mein khud likho. Saaf aur sahi.\n#aiart #canvaai",
    "Halka grey text = parhna mushkil. Contrast 4.5:1 se kam nahi. Workbook HEX se khud check karti hai.\n#accessibility #designrules",
    "Blank page ka darr? 30 layout formulas — offers, carousels, thumbnails.\n#socialmediadesign #carousel",
    "Pro Pass: course + 11 tools — Rs 6,999. WhatsApp delivery, Roman Urdu + English.\nWhatsApp 0314-7352474\n#designloop #graphicdesign",
]
POSTING_NOTE = ("Posting plan: Instagram + Facebook + TikTok + Pinterest + YouTube Shorts. Post 1 launch day, phir roz ek. Har post ke saath 20–40 sec reel: "
                "Canva screen recording (before → after, AI background, contrast check). Before/after sirf apne concept designs ke.")

ADS = [
    dict(slug="course", kind="product", product="ai-graphic-design-course", tag="COURSE", head="Graphic design, [[step by step]]", size=76, cta="Order now"),
    dict(slug="pro-pass", kind="offer", tag="PRO PASS", head="Course + 11 tools. [[Rs 6,999]]", size=76, cta="WhatsApp"),
    dict(slug="before-after", kind="beforeafter", head="Ye farq [[seekho]].", size=86, sub="Basics + Canva + AI"),
    dict(slug="prompts", kind="product", product="canva-ai-prompt-pack", head="AI images jo [[kaam aayein]]", size=74, cta="Get prompts"),
    dict(slug="contrast", kind="product", product="colour-contrast-workbook", head="Contrast [[PASS]] ya FAIL?", size=76, cta="Get workbook"),
    dict(slug="beginner", kind="note", head="Beginner ho? [[Perfect.]]", size=86, note_color="#FFE066", note_size=60, arrow=True,
         note="1. Basics<br>2. Canva<br>3. AI tools<br>4. Portfolio<br>5. Clients"),
    dict(slug="layouts", kind="product", product="post-layout-blueprints", head="[[30 layouts]], blank page khatam", size=72, cta="Get layouts"),
    dict(slug="pricing", kind="product", product="design-pricing-calculator", head="Sasta kaam [[band]]", size=80, cta="Get calculator"),
    dict(slug="licence", kind="product", product="licence-ai-use-guide", head="Copyright se [[bacho]]", size=80, cta="Get guide"),
]
AD_COPY = [
    ("Graphic design seekho — principles, colour, fonts, Canva, AI images, layouts, branding, clients. 10 modules, Roman Urdu. Rs 2,990.", "AI Graphic Design Course", "Send WhatsApp message"),
    ("Course + 11 tools: cheat sheets, 50 AI prompts, contrast checker, font pairs, 30 layouts, brand kit, client forms, pricing. Rs 6,999.", "Designloop Pro Pass", "Send WhatsApp message"),
    ("Same content, better design — hierarchy, spacing, 2 fonts. Basics + Canva + AI.", "Learn the difference", "Learn more"),
    ("50 prompts for product photos, backgrounds, illustrations, design copy and Canva AI.", "Canva + AI Prompt Pack", "Send WhatsApp message"),
    ("HEX codes daalo — contrast ratio aur PASS/FAIL khud. Parhne layak designs.", "Colour Palette & Contrast Workbook", "Send WhatsApp message"),
    ("Beginner? Basics → Canva → AI tools → portfolio → clients. Step by step.", "Start graphic design", "Learn more"),
    ("30 layout formulas — offers, carousels, thumbnails, trust posts.", "Post Layout Blueprints", "Send WhatsApp message"),
    ("Hours × rate + revisions + rush — fair price, PKR aur USD.", "Design Pricing Calculator", "Send WhatsApp message"),
    ("Fonts, photos, AI images — kya allowed hai, kya nahi.", "Copyright, Licences & AI Use Guide", "Send WhatsApp message"),
]
AD_NOTE = ("Campaign: Engagement → Messages (WhatsApp). Pakistan, 17–35, students + freelancers + small business owners (Advantage+). Rs 1,500–3,000/day; start with ads 01, 02, 03, 06. "
           "No earning claims. Don't use Canva/Adobe logos or imply partnership.")

RESEARCH_SUMMARY = ("**Why this niche:** graphic design is a core freelancing skill in Pakistan — DigiSkills runs a free Graphic Design course, LUMSX sells a graphic design course (PKR 9,500), "
                    "Code for Pakistan teaches Canva's AI features, and Udemy has Urdu Canva/graphic design courses. Designloop combines design fundamentals with Canva + AI workflows and client tools.")
LAUNCH_LOCAL = """1. **Website** — drag `02-Website` onto app.netlify.com/drop (free).
2. **WhatsApp Business** on 0314-7352474: catalogue (12 products + Pro Pass), quick replies, labels.
3. **Delivery** — after payment, send files from `01-Products` (or a Google Drive link).
4. **Socials** — Instagram, Facebook, TikTok, Pinterest, YouTube: logo + banners from `03-Logo-and-Banners`; post the 9 posts with captions.
5. **Ads** — ads 01, 02, 03, 06 (`Ad-Copy.pdf`), Messages objective, Rs 1,500–3,000/day.
6. **Proof** — record Canva screen demos (before → after) on your own concept designs."""
LAUNCH_INTL = ""
OPEN_ITEMS = ("- Name check: web search found no product named 'Designloop' (3 Dec 2026); do a trademark check.\n"
              "- Domain designloop.pk and handles not purchased.\n"
              "- Canva/AI tool features and plans change; licence guide is general guidance. Not affiliated with Canva or Adobe.")
