"""Setup 20 — Haloframe (International): AI product photography studio — product photos & lifestyle scenes with AI for
e-commerce brands, in-house or as a service. Concept: glass-gradient."""
import filegen

BRAND = dict(
    name="Haloframe", wordmark="haloframe", domain="haloframe.studio", market="intl", concept="glass-gradient",
    extra_fonts=["Sora:wght@400;600;700;800"],
    tagline="Studio-grade product images with AI — accurate, on-brand, marketplace-ready",
    promise="An AI product photography system: course, studio prompt library, shot list planner, lighting & scene recipes, marketplace image spec checklist, accuracy & retouch checklist, brand visual style guide, batch production tracker, client pricing calculator, proposal & outreach scripts, AI image disclosure & ethics guide and a 30-day studio launch plan.",
    name_story="'Halo' (the soft rim of light around a well-lit product) + 'frame' (the shot) — every product, framed in good light.",
    primary="#7B5CFF", accent="#FF8A6B", highlight="#5FE3D0", green="#2FBF8F", ink="#1B1433", paper="#FAF8FF", soft="#EEE8FF",
    display_font="Sora", jpeg=True, handle="@haloframe",
    support="Questions? Reply to your receipt email — we answer within 1 business day.",
    license_note="Personal/studio licence: use with your own products and your clients' products. Reselling or sharing the kit files is not allowed.",
    contact_line="hello@haloframe.studio",
    banner_line="Product photos, [[in a new light.]]",
    banner_sub="AI product photography system · course + 11 tools",
    banners={"x-header": (1500, 500), "youtube-banner": (2560, 1440), "og-image": (1200, 630), "linkedin-banner": (1584, 396)},
)

CATEGORIES = {"learn": "Learn", "shoot": "Shoot", "edit": "Edit", "sell": "Sell"}
CAT_STYLE = {"learn": ("#7B5CFF", "#FFFFFF", "#FFD3A8"), "shoot": ("#3D7BFF", "#FFFFFF", "#5FE3D0"),
             "edit": ("#FF6FB5", "#FFFFFF", "#FFE1C7"), "sell": ("#2FBF8F", "#FFFFFF", "#B9A5FF")}

AMZ = "Amazon Seller Central — Product image requirements (sellercentral.amazon.com, help G1881)"

COURSE = """
# Course map
8 modules, each ending with an **assignment**. Goal: produce accurate, on-brand product images with AI — clean packshots, lifestyle scenes and ad creatives — for your own store or for paying clients.

> You need: the real product (or the client's clean reference photos), a phone camera, a window or a cheap LED light, a white card, and an AI image tool that supports image references or editing (several mainstream tools do). No expensive studio required.

## Module 1 — What AI product photography is (and isn't)
- **Is:** using a real photo of the real product, then generating or editing the **scene** around it: background, surface, props, light, mood.
- **Isn't:** inventing a product that doesn't exist, changing its colour, size, ingredients or label, or faking results.
- The golden rule of this course: **the product in the image must match the product the customer receives.**

**Assignment:** pick 3 products. Write what must never change for each (colour, shape, label text, size, finish).

## Module 2 — Reference photos that AI can work with
- Shoot the product straight-on, 3/4 and top-down. Soft window light, white card opposite the window as fill.
- Fill the frame, keep the label sharp, avoid mixed light (daylight + yellow bulbs).
- Clean the product: dust and fingerprints get copied into every scene.
- Shoot at the highest resolution your phone allows. Keep originals in a `00-reference` folder.

**Assignment:** shoot a reference set (3 angles) for each of your 3 products.

## Module 3 — Shot lists and briefs
**Shot List Planner**: every image has a job (main image, scale, detail, lifestyle, ad). Plan the set before generating anything — 7 images per product is a strong default for a listing.

## Module 4 — Prompting scenes
**Studio Prompt Library** + **Lighting & Scene Recipes**: describe surface, background, light direction, mood, props and camera — never the product's own features (those come from the reference). One change at a time.

## Module 5 — Accuracy, cleanup and consistency
**Accuracy & Retouch Checklist**: compare every output against the reference — colour, proportions, label text, logo, cap/closure, count. Fix or discard. **Brand Visual Style Guide**: one palette, surface set and light recipe per brand so a catalogue looks like one shoot.

## Module 6 — Marketplace-ready files
**Marketplace Image Spec Checklist**: main-image rules (e.g. Amazon asks for a pure white background, RGB 255,255,255, for main images), fill, size, file naming. Always check each marketplace's current rules.

## Module 7 — Production at volume
**Batch Production Tracker**: one row per image — status, revision count, accuracy check, delivery.

## Module 8 — Sell it as a service (optional)
**Client Pricing Calculator**, **Proposal & Outreach Scripts**, **AI Image Disclosure & Ethics Guide**, **30-Day Studio Launch Plan**.

---
# Honest notes
- Results depend on your tool, your reference photos and your checks. No sales or income promises.
- Tools change fast. The workflow (reference → scene → check → deliver) stays the same.
- Some platforms and clients require AI-generated or AI-edited images to be labelled. Ask, and follow their rules.
"""

PROMPTS = """
# Studio Prompt Library
How to use: upload or attach your **reference photo**, then use a prompt below. Replace the [brackets]. Describe the **scene**, not the product — the product comes from the reference.

> Accuracy line to add to every prompt: *"Keep the product exactly as in the reference image: same shape, colour, label text, logo and proportions. Do not add or remove parts."*

## Clean packshots
1. **Pure white packshot** — "Place the product from the reference on a seamless pure white background, soft even studio light from the front-left, a very soft natural shadow under it, centred, product filling most of the frame. [Accuracy line]"
2. **Soft grey sweep** — "Product on a light grey paper sweep, large softbox overhead, gentle gradient from light to mid grey behind, crisp edges, no props. [Accuracy line]"
3. **Floating hero** — "Product floating slightly above a pale [colour] surface with a soft contact shadow below, clean minimal studio, high-key light. [Accuracy line]"

## Surfaces & podiums
4. **Stone podium** — "Product on a round [travertine / marble / concrete] podium, warm side light from the right, long soft shadow, pale [colour] backdrop. [Accuracy line]"
5. **Acrylic blocks** — "Product on stacked frosted acrylic blocks, coloured gels [lilac + peach] lighting the background, glossy reflection below. [Accuracy line]"
6. **Fabric drape** — "Product resting on draped [linen / satin] fabric in [colour], window light from the left, shallow depth of field. [Accuracy line]"

## Lifestyle scenes
7. **Bathroom shelf** — "Product on a clean bathroom shelf beside a folded towel and a small plant, morning window light, calm neutral tones, product in focus. [Accuracy line]"
8. **Kitchen counter** — "Product on a [wood / marble] kitchen counter, ingredients related to [category] softly out of focus behind, natural daylight. [Accuracy line]"
9. **Desk setup** — "Product on a minimal desk with a notebook and coffee cup, soft afternoon light, muted palette, product sharp in the foreground. [Accuracy line]"
10. **Outdoor** — "Product on a [rock / wooden bench / sand] outdoors at golden hour, warm rim light, background softly blurred. [Accuracy line]"

## Mood & seasonal
11. **Gradient glow** — "Product on a glossy surface against a soft mesh gradient of [colour 1] and [colour 2], gentle glow behind the product, premium mood. [Accuracy line]"
12. **Water & splash** — "Product standing in shallow clear water with small ripples, cool light from above, fresh clean mood. [Accuracy line] Do not put water on the label."
13. **Seasonal** — "Product with subtle [winter / spring / festive] props around it, props smaller than the product and not covering the label. [Accuracy line]"

## Ad formats
14. **Copy space** — "Product placed in the right third of the frame, clean empty space on the left for a headline, soft [colour] background. [Accuracy line]"
15. **Scale shot** — "Product held in a hand / placed next to a [common object] to show real size, natural light. Keep real-world proportions. [Accuracy line]"

## Fixing prompts (editing a result)
- "Keep everything the same; only make the background slightly warmer."
- "Remove the extra item on the left; keep everything else unchanged."
- "Make the shadow under the product softer and shorter."
- "The label text is wrong — restore the label exactly as in the reference image."

## Rules
- One change per edit. Keep a note of what worked in the Style Guide.
- If the label or logo comes out wrong, **composite the real product photo** in an editor rather than accepting a distorted label.
- Never prompt for real people's likeness, celebrity look-alikes or other brands' logos.
"""

LIGHT = """
# Lighting & Scene Recipes
Ten recipes you can describe to an AI tool **and** recreate with a window and a white card when you shoot references.

| # | Recipe | Light | Background | Mood | Best for |
|---|---|---|---|---|---|
| 1 | High-key white | Large soft front light + fill | Pure white | Clean, clinical | Main images |
| 2 | Window side light | Soft light from one side | Off-white / linen | Natural, calm | Skincare, food |
| 3 | Rim / halo light | Light from behind, edges glow | Dark or gradient | Premium, dramatic | Bottles, glass |
| 4 | Hard sun | Small hard light, crisp shadows | Bright colour | Summer, bold | Drinks, fashion |
| 5 | Top-down flat lay | Even overhead light | Textured surface | Organised | Kits, sets |
| 6 | Gel colour | Coloured light on background | Grey wall | Modern, playful | Tech, beauty |
| 7 | Golden hour | Warm low light | Outdoor blur | Lifestyle | Outdoor gear |
| 8 | Low-key | One soft light, deep shadows | Black | Luxury | Fragrance, jewellery |
| 9 | Reflection floor | Soft overhead | Glossy surface | Sleek | Electronics |
| 10 | Mesh gradient glow | Soft front + coloured glow behind | Gradient | Premium digital | Ads, socials |

## How to describe light to AI
- **Direction:** from the left / right / above / behind.
- **Softness:** soft, diffused, large softbox vs hard, crisp, direct sun.
- **Colour:** warm, neutral, cool, coloured gel [colour].
- **Shadow:** soft contact shadow, long shadow to the right, no visible shadow.

## Phone reference setup (5 minutes)
1. Table next to a window, no direct sun on the product.
2. White card or paper on the opposite side as fill.
3. Turn off ceiling lights (mixed colour).
4. Tap to focus on the label; lower exposure slightly to keep highlights.
5. Shoot straight-on, 3/4 and top-down.

## Scene consistency
Pick **one** recipe per catalogue or campaign and write it into the Brand Visual Style Guide. Consistent light is what makes AI images look like one professional shoot.
"""

SPECS = """
# Marketplace Image Spec Checklist
Rules change — always check each marketplace's current help pages before you deliver. Items below marked **Amazon** come from Amazon Seller Central's product image requirements (help G1881) as of December 2026.

## Main image (Amazon)
- [ ] **Pure white background** (RGB 255, 255, 255).
- [ ] Shows the product actually for sale — no accessories that aren't included.
- [ ] No text, logos, borders, watermarks or colour blocks added on top.
- [ ] Product fills most of the frame (Amazon's guidance uses about **85%** of the image area for many categories).
- [ ] Sharp, in focus, realistic colour.
- [ ] Recommended at least **1000 px** on the longest side so zoom works.
- [ ] File: JPEG (preferred), TIFF, PNG or non-animated GIF; sRGB colour.

## Additional images (all marketplaces)
- [ ] Different angles, scale, detail/texture, in-use/lifestyle, packaging, what's in the box.
- [ ] Lifestyle scenes show the product accurately and at real size.
- [ ] Infographics: readable on a phone, no claims you can't support.
- [ ] Same light and colour treatment across the set.

## Own store / Shopify / Etsy / Daraz-style marketplaces
- [ ] Square (1:1) or the platform's preferred ratio for all images in a collection.
- [ ] Consistent background across the catalogue.
- [ ] Compressed for web (aim for fast loading) while staying sharp.
- [ ] Alt text describing the product.

## Social & ads
- [ ] 4:5 (1080 × 1350) for feed, 9:16 (1080 × 1920) for stories/reels, 1:1 as backup.
- [ ] Space for headline; product not covered by text.
- [ ] Ad claims match the product page.

## File naming
`brand_product_variant_shot-type_v01.jpg` — e.g. `brand_serum_30ml_main_v01.jpg`.

## Accuracy before upload
- [ ] Every image passed the **Accuracy & Retouch Checklist**.
- [ ] If the platform requires AI-content labels, they're set.
"""

ACCURACY = """
# Accuracy & Retouch Checklist
AI tools can quietly change a product: a different cap, extra text, a wrong colour, an extra item. Run this checklist on **every** image before it goes to a client or a listing. Put the reference photo and the output side by side at 100% zoom.

## 1. Product accuracy (fail = fix or discard)
- [ ] **Colour** matches the reference (check in good light; compare on two screens if possible).
- [ ] **Shape and proportions** match — height vs width, cap size, curve.
- [ ] **Label text** is identical — every word, number and symbol. No invented words.
- [ ] **Logo** is correct and not distorted.
- [ ] **Parts/count** correct — no extra cap, pump, item or missing piece.
- [ ] **Finish** — matte stays matte, glossy stays glossy, transparent stays transparent.
- [ ] **Size** in scale/lifestyle shots is realistic.

## 2. Scene quality
- [ ] Light direction is consistent between product and scene.
- [ ] Shadow exists and makes sense (contact shadow under the product).
- [ ] Reflections are believable; no product reflected wrongly.
- [ ] No warped background lines, melted props or odd hands.
- [ ] No other brands' logos or readable text in the scene.

## 3. Retouch & cleanup
- [ ] Remove dust, edge halos and stray pixels.
- [ ] Clean the white background to pure white for main images.
- [ ] Composite the real label/photo when AI distorts it.
- [ ] Crop and centre to the spec.
- [ ] Export at the target size, sRGB.

## 4. Sign-off
| Image | Reference | Accuracy OK | Scene OK | Retouched | Checked by | Date |
|---|---|---|---|---|---|---|
| | | | | | | |

> If you're unsure whether an image misrepresents the product, don't use it.
"""

ETHICS = """
# AI Image Disclosure & Ethics Guide
General information for e-commerce sellers and studios — **not legal advice**. Rules differ by country and platform; check the ones that apply to you.

## 1. The core principle: accurate representation
Consumer protection and advertising rules in many countries (for example the US FTC's truth-in-advertising principles and the UK's advertising codes) expect ads and product images not to mislead. An AI scene is fine; **an image that makes the product look different from what the customer receives is not.**
- Don't change colour, size, ingredients, materials, quantity or what's included.
- Don't show results the product can't deliver (before/after effects, fake "in use" outcomes).
- Don't add certifications, awards, badges or claims that aren't real.

## 2. People, likeness and endorsements
- Don't generate real people, celebrities or look-alikes.
- Don't create fake customers, fake reviews or fake testimonials in images.
- AI-generated models: avoid implying a real person used or endorses the product.

## 3. Other brands and intellectual property
- No other brands' logos, packaging or trade dress in scenes.
- Use reference images you own or that the client has the rights to.
- Check your AI tool's terms for commercial use of outputs.

## 4. Disclosure
- Some platforms and marketplaces ask sellers to label AI-generated or AI-altered content, especially in ads or where realism matters. Follow their current policies.
- With clients: state in the proposal that images are AI-assisted and that you check accuracy against the real product.
- When unsure, a short note such as "Scene created with AI; product shown as sold" is honest and simple.

## 5. Client agreement clauses (plain-English ideas)
- Client confirms they own or may use the reference photos and brand assets.
- Client approves every final image for accuracy before publishing.
- Studio will not alter product features, claims or packaging.

## 6. Red flags — decline the job
- "Make it look bigger / a different colour than it is."
- "Add a certification badge" that the product doesn't have.
- "Put [famous person] holding it."
"""

STYLE = """
# Brand Visual Style Guide (template)
Fill one of these per brand. It keeps every AI image consistent — across tools, batches and months.

## 1. Brand basics
- Brand name: ____________________
- Products / categories: ____________________
- Three words for the mood: ________ · ________ · ________
- Customers: ____________________

## 2. Colour
| Role | Colour name | HEX |
|---|---|---|
| Main background | | |
| Secondary background | | |
| Accent / props | | |
| Avoid | | |

## 3. Light recipe
- Recipe (from Lighting & Scene Recipes): ____________________
- Light direction: ____________________
- Shadow style: ____________________

## 4. Surfaces & props
- Approved surfaces: ____________________
- Approved props: ____________________
- Never use: ____________________

## 5. Composition
- Main image framing: ____________________
- Lifestyle framing: ____________________
- Ad copy-space side: ____________________

## 6. Prompt blocks that worked
Paste the exact prompt text that produced approved images.
1. ____________________
2. ____________________
3. ____________________

## 7. Product lock list
What must never change for each product (colour, label, cap, size, finish):
| Product | Must never change |
|---|---|
| | |

## 8. Approval
Approved by: ____________ Date: ____________
"""

PROPOSAL = """
# Proposal & Outreach Scripts
Editable. Replace the [brackets]. Keep every message honest: no income promises and no "guaranteed sales".

## 1. Short outreach message (email / DM)
Hi [name] — I make product images for [category] brands with an AI-assisted workflow: your real product, new studio and lifestyle scenes, checked for accuracy against the product. I put together one free example from your public [product] photo (attached / link). If it's useful, I can quote a set for [number] products. — [your name]

## 2. Follow-up (5 days later)
Hi [name], following up on the sample scene for [product]. Happy to adapt the style to your brand colours. Should I send a quote for a 7-image listing set?

## 3. Discovery questions
1. Which products and how many?
2. Where will images be used (marketplace, own site, ads, social)?
3. Do you have clean reference photos, or should we shoot them?
4. Any brand guidelines, colours or competitors' styles to avoid copying?
5. Platform rules on AI labels you need to follow?
6. Deadline and approval process?

## 4. Proposal
**Project:** AI-assisted product images for [brand]
**Scope:** [X] products × [Y] images (main white, angles, detail, lifestyle, ad crops)
**Process:** reference photos → style guide → first set for approval → full batch → accuracy check → delivery
**Revisions:** [2] rounds per image
**Accuracy promise:** every image checked against the real product; we don't alter colour, size, label or what's included.
**Disclosure:** images are created with AI assistance; client approves each image before publishing.
**Delivery:** JPEG/PNG at marketplace and social sizes, named per spec.
**Price:** [price] — 50% to start, 50% on delivery.
**Timeline:** [X] working days after reference photos.

## 5. Delivery message
Hi [name], your images are ready: [link]. Each one is checked against the product photos you sent. Please review colour and label text on your side too before publishing. Tell me any changes within [X] days.

## 6. Handling "can you make it look bigger / different?"
Thanks — I can make it look premium with light, angle and scene, but I can't change the product's real size, colour or features, because buyers would receive something different from the photo. Here's an angle that gives it more presence instead: [option].
"""


def shotlist(path, p, cfg):
    shots = [["Example Serum 30 ml", "Main", "Pure white packshot", "Front, product ~85% of frame", "Pure white", "1:1", "No"],
             ["Example Serum 30 ml", "Angle", "3/4 view on white", "Show cap + side", "Pure white", "1:1", "No"],
             ["Example Serum 30 ml", "Scale", "In hand", "Real size", "Bathroom blur", "1:1", "No"],
             ["Example Serum 30 ml", "Detail", "Dropper close-up", "Texture", "Soft grey", "1:1", "No"],
             ["Example Serum 30 ml", "Lifestyle", "Bathroom shelf, morning light", "Calm", "Shelf + towel", "1:1", "No"],
             ["Example Serum 30 ml", "Ad", "Gradient glow, copy space left", "Premium", "Lilac/peach mesh", "4:5", "No"],
             ["Example Serum 30 ml", "Story", "Water ripple", "Fresh", "Shallow water", "9:16", "No"]]
    filegen.xlsx(path, cfg.BRAND, "Shot List Planner", [
        dict(name="Shot list", intro="Plan every image before you generate. One row per image. Example rows are fictional — delete them. 'Done?' turns the row green.",
             headers=["Product", "Shot type", "Scene / description", "Purpose / note", "Background / props", "Ratio", "Done?", "Pixels (long side)"],
             rows=[s + [None] for s in shots], fill_rows=73, widths=[22, 11, 32, 26, 20, 7, 8, 12],
             dropdowns={"B": ["Main", "Angle", "Scale", "Detail", "Lifestyle", "In-use", "Packaging", "Ad", "Story"], "F": ["1:1", "4:5", "9:16", "16:9"], "G": ["Yes", "No"]},
             formulas={"H": '=IF(A{r}="","",IF(F{r}="1:1",2000,IF(F{r}="4:5",1350,IF(F{r}="9:16",1920,1920))))'},
             highlight_rules={"G": ("equal", '"Yes"', "D4F7E2")}),
        dict(name="Summary", intro="Images planned and done per shot type.", headers=["Shot type", "Planned", "Done"],
             rows=[[t, f'=COUNTIF(\'Shot list\'!B:B,"{t}")', f'=COUNTIFS(\'Shot list\'!B:B,"{t}",\'Shot list\'!G:G,"Yes")'] for t in ["Main", "Angle", "Scale", "Detail", "Lifestyle", "In-use", "Packaging", "Ad", "Story"]],
             widths=[14, 10, 10], totals={"B": "sum", "C": "sum"}),
    ])


def tracker(path, p, cfg):
    st = ["Reference in", "Generating", "Accuracy check", "Retouch", "Client review", "Approved", "Delivered"]
    ex = [["Example Brand", "Serum 30 ml — main", "2026-12-07", "Approved", 1, "Yes", None, None],
          ["Example Brand", "Serum 30 ml — lifestyle", "2026-12-07", "Client review", 2, "Yes", None, None],
          ["Example Brand", "Candle — ad 4:5", "2026-12-08", "Approved", 0, "No", None, None],
          ["Example Store", "Mug — scale shot", "2026-12-09", "Generating", 4, "No", None, None]]
    filegen.xlsx(path, cfg.BRAND, "Batch Production Tracker", [
        dict(name="Images", intro="One row per image. Days open counts from 'Started'. Rows with more revisions than your limit (Settings) are flagged. Example rows are fictional.",
             headers=["Client", "Image", "Started", "Status", "Revisions", "Accuracy checked?", "Days open", "Flag"],
             rows=ex, fill_rows=96, widths=[18, 30, 12, 16, 10, 12, 10, 18], date_cols=["C"],
             dropdowns={"D": st, "F": ["Yes", "No"]},
             formulas={"G": '=IF(A{r}="","",IF(D{r}="Delivered","",MAX(0,Settings!$B$6-C{r})))',
                       "H": '=IF(A{r}="","",IF(AND(D{r}="Approved",F{r}<>"Yes"),"CHECK ACCURACY",IF(E{r}>Settings!$B$5,"TOO MANY REVISIONS","OK")))'},
             highlight_rules={"H": ("equal", '"CHECK ACCURACY"', "F8D7DA")}),
        dict(name="Status", intro="Images per status.", headers=["Status", "Images"], rows=[[s, f'=COUNTIF(Images!D:D,"{s}")'] for s in st], widths=[18, 10], totals={"B": "sum"}),
        dict(name="Settings", intro="Revision limit per image and today's date (replace with =TODAY() if you prefer).", headers=["Setting", "Value"],
             rows=[["Revision limit", 3], ["Today", "2026-12-10"]], widths=[20, 14], date_cols=["B"]),
    ])


def pricing(path, p, cfg):
    filegen.xlsx(path, cfg.BRAND, "Client Pricing Calculator", [
        dict(name="Quotes", intro="For studios selling AI product photography. One row per quote. Example rows are fictional. Verdict compares margin with Settings.",
             headers=["Client / package", "Products", "Images per product", "Price per image", "Minutes per image", "Revision minutes per image", "Hourly value", "Tools per month (share)",
                      "Total images", "Project price", "Hours", "Cost", "Margin", "Margin %", "Verdict"],
             rows=[["Example: Starter listing set", 5, 7, 35, 25, 10, 40, 30] + [None] * 7,
                   ["Example: Catalogue refresh", 20, 5, 30, 18, 8, 40, 60] + [None] * 7,
                   ["Example: Ad creative pack", 4, 10, 25, 30, 12, 40, 40] + [None] * 7],
             fill_rows=17, widths=[30, 9, 10, 10, 10, 12, 10, 12, 10, 12, 9, 10, 10, 9, 13],
             formulas={"I": '=IF(A{r}="","",B{r}*C{r})', "J": '=IF(A{r}="","",I{r}*D{r})', "K": '=IF(A{r}="","",I{r}*(E{r}+F{r})/60)',
                       "L": '=IF(A{r}="","",K{r}*G{r}+H{r})', "M": '=IF(A{r}="","",J{r}-L{r})', "N": '=IF(A{r}="","",IFERROR(M{r}/J{r},""))',
                       "O": '=IF(A{r}="","",IF(N{r}<Settings!$B$5,"RAISE PRICE",IF(N{r}<Settings!$B$6,"OK","HEALTHY")))'},
             pct_cols=["N"], money_cols=["D", "G", "H", "J", "L", "M"], money_fmt='"$"#,##0', highlight_rules={"O": ("equal", '"RAISE PRICE"', "F8D7DA")}),
        dict(name="Settings", intro="Minimum and target margin above your hourly value.", headers=["Setting", "Value"], rows=[["Minimum margin", 0.15], ["Target margin", 0.35]], widths=[22, 10], pct_cols=["B"]),
    ])


def plan30(path, p, cfg):
    plan = ["Module 1: product lock lists", "Module 2: shoot references (3 products)", "Compare AI tools on one product", "Module 3: shot list for product 1", "Module 4: 5 white packshots",
            "Accuracy checklist on all 5", "Lighting recipes: test 3", "Lifestyle scenes (product 1)", "Module 5: Brand Style Guide v1", "Retouch + composite practice",
            "Module 6: marketplace specs", "Full 7-image set: product 1", "Full set: product 2", "Full set: product 3", "Module 7: batch tracker set up",
            "Portfolio page (own products only)", "Ethics guide + disclosure line", "Module 8: pricing calculator", "Write proposal template", "List 20 small brands",
            "Make 3 free sample scenes", "Send 10 outreach messages", "Follow-ups", "Discovery calls", "Send first quote",
            "Deliver first paid set (or own store)", "Collect feedback (no fake reviews)", "Improve style guide", "Review hours vs price", "Plan next 30 days"]
    filegen.xlsx(path, cfg.BRAND, "30-Day Studio Launch Plan", [
        dict(name="Plan", intro="30 days, one milestone a day. Put your start date in B5 — the rest fills in.",
             headers=["Day", "Date", "Milestone", "Hours", "Done?", "Notes"],
             rows=[[i, "2026-12-07" if i == 1 else f"=B{3 + i}+1", t, 2 if i % 4 else 3, "No", ""] for i, t in enumerate(plan, 1)],
             date_cols=["B"], widths=[6, 12, 38, 8, 8, 30], dropdowns={"E": ["Yes", "No"]},
             totals={"D": "sum", "E": '=TEXT(COUNTIF(E{a}:E{b},"Yes")/30,"0%")&" done"'}),
    ])


PRODUCTS = [
    dict(id=1, slug="ai-product-photo-course", name="AI Product Photo Course", cat="learn", fmt="pdf", price=79, mrp=149, badge="Start here",
         tagline="8 modules — references, prompts, accuracy, specs, clients.",
         desc="From phone reference photos to accurate studio and lifestyle images: shot lists, scene prompts, accuracy checks, marketplace specs and selling it as a service.",
         outcomes=["A repeatable workflow", "Accurate images", "Marketplace-ready files"], includes=["8 modules", "Assignments", "Honest notes", "System map"], content=COURSE),
    dict(id=2, slug="studio-prompt-library", name="Studio Prompt Library", cat="shoot", fmt="pdf", price=39, mrp=79, badge="Popular",
         tagline="15 scene prompts + fixing prompts + an accuracy line.",
         desc="Packshots, podiums, lifestyle, mood and ad formats — prompts that describe the scene and keep the product exactly as in the reference.",
         outcomes=["Faster scenes", "Fewer distorted labels", "Consistent style"], includes=["15 scene prompts", "Fix prompts", "Accuracy line"], content=PROMPTS),
    dict(id=3, slug="shot-list-planner", name="Shot List Planner", cat="shoot", fmt="xlsx", price=19, mrp=39,
         tagline="Every image has a job — plan the set first.",
         desc="Shot list with shot-type and ratio dropdowns, auto pixel targets, a done flag and a summary by shot type.",
         outcomes=["Complete listings", "No wasted generations", "Clear briefs"], includes=["80-row planner", "Auto pixel target", "Summary tab"], content=shotlist),
    dict(id=4, slug="lighting-scene-recipes", name="Lighting & Scene Recipes", cat="shoot", fmt="pdf", price=29, mrp=59,
         tagline="10 light recipes for AI prompts and phone references.",
         desc="High-key, window, rim, hard sun, flat lay, gel, golden hour, low-key, reflection and gradient glow — plus a 5-minute phone setup.",
         outcomes=["Better light", "One look per brand", "Better references"], includes=["10 recipes", "Light vocabulary", "Phone setup"], content=LIGHT),
    dict(id=5, slug="marketplace-image-spec-checklist", name="Marketplace Spec Checklist", cat="sell", fmt="pdf", price=19, mrp=39, badge="Must-have",
         tagline="Main-image rules, sizes, ratios and file naming.",
         desc="Amazon main-image rules (pure white RGB 255,255,255, no added text), additional images, own-store, social sizes and naming.",
         outcomes=["Fewer rejected images", "Consistent catalogues", "Correct sizes"], includes=["Main-image rules", "Social sizes", "Naming"], content=SPECS),
    dict(id=6, slug="accuracy-retouch-checklist", name="Accuracy & Retouch Checklist", cat="edit", fmt="pdf", price=29, mrp=59, badge="Must-have",
         tagline="Catch wrong colours, labels and extra parts.",
         desc="Side-by-side checks for colour, proportions, label text, logo, parts and finish, then scene quality, retouch and sign-off.",
         outcomes=["Honest images", "Fewer returns", "Client trust"], includes=["4-part checklist", "Sign-off table", "Composite rule"], content=ACCURACY),
    dict(id=7, slug="brand-visual-style-guide", name="Brand Visual Style Guide", cat="edit", fmt="docx", price=29, mrp=59,
         tagline="Colour, light, props and prompts — one look per brand.",
         desc="Editable template for each brand: palette, light recipe, surfaces, composition, prompt blocks that worked and a product lock list.",
         outcomes=["Catalogues that match", "Repeatable results", "Faster batches"], includes=["8 sections", "Prompt log", "Lock list"], content=None),
    dict(id=8, slug="batch-production-tracker", name="Batch Production Tracker", cat="edit", fmt="xlsx", price=19, mrp=39,
         tagline="Status, revisions and accuracy check per image.",
         desc="One row per image with status dropdowns, days open, revision limit and a CHECK ACCURACY flag, plus a status summary.",
         outcomes=["Nothing slips", "Revision control", "Checked deliveries"], includes=["100-image log", "Flags", "Status summary"], content=tracker),
    dict(id=9, slug="client-pricing-calculator", name="Client Pricing Calculator", cat="sell", fmt="xlsx", price=29, mrp=59,
         tagline="Price per image vs your real hours.",
         desc="Products, images, minutes and revision time, hourly value and tools give margin and a RAISE PRICE / OK / HEALTHY verdict.",
         outcomes=["No underpriced jobs", "Clear packages", "Confident quotes"], includes=["20-quote sheet", "Verdict formula", "Settings"], content=pricing),
    dict(id=10, slug="proposal-outreach-scripts", name="Proposal & Outreach Scripts", cat="sell", fmt="docx", price=19, mrp=39,
         tagline="Outreach, discovery, proposal, delivery — editable.",
         desc="Short outreach and follow-up, six discovery questions, a proposal with accuracy and disclosure lines, and how to decline misleading edits.",
         outcomes=["First clients", "Clear scope", "Honest terms"], includes=["6 scripts", "Proposal template", "Discovery questions"], content=None),
    dict(id=11, slug="ai-image-ethics-guide", name="AI Image Ethics Guide", cat="learn", fmt="pdf", price=19, mrp=39,
         tagline="Accurate representation, likeness, IP and disclosure.",
         desc="What not to change, people and endorsements, other brands' IP, disclosure, client clauses and red-flag jobs. General info, not legal advice.",
         outcomes=["Fewer risks", "Honest listings", "Clear client terms"], includes=["6 sections", "Clause ideas", "Red flags"], content=ETHICS),
    dict(id=12, slug="30-day-studio-launch-plan", name="30-Day Studio Launch Plan", cat="learn", fmt="xlsx", price=19, mrp=39,
         tagline="References first, a portfolio, then first clients.",
         desc="The course as a 30-day schedule with hours, auto dates and progress.",
         outcomes=["Daily focus", "A real portfolio", "First quote sent"], includes=["30 milestones", "Auto dates", "Progress"], content=plan30),
]
for _p in PRODUCTS:
    if _p["slug"] == "brand-visual-style-guide":
        _p["content"] = lambda path, p, cfg: filegen.docx(path, cfg.BRAND, "Brand Visual Style Guide", STYLE)
    if _p["slug"] == "proposal-outreach-scripts":
        _p["content"] = lambda path, p, cfg: filegen.docx(path, cfg.BRAND, "Proposal & Outreach Scripts", PROPOSAL)

BUNDLE = dict(name="Haloframe Studio Pass", tagline="Course + 11 tools for accurate, on-brand AI product images.",
              price=149, mrp=sum(p["mrp"] for p in PRODUCTS))

SITE = dict(
    lang="en",
    bar="Studio Pass: course + 11 tools for [[$149]]",
    kicker="AI product photography system",
    h1=("Product photos,", "in a new light."),
    lead="Your real product, new studio and lifestyle scenes made with AI — checked for accuracy, built to marketplace specs. For your own store or for clients. [[Course + 11 tools.]]",
    trust=["Instant download", "Accuracy-first workflow", "No sales promises"],
    hero_covers=["ai-product-photo-course", "studio-prompt-library", "accuracy-retouch-checklist"],
    how_title="Reference. Scene. Check.",
    steps=[("Shoot a reference", "Phone, window light, white card — 3 angles of the real product."),
           ("Generate the scene", "Prompt library, light recipes and a shot list — the scene changes, the product doesn't."),
           ("Check and deliver", "Accuracy checklist, marketplace specs, tracker and client pricing.")],
    products_title="1 course. 11 tools.",
    products_sub="Learn, shoot, edit, sell — click any product to see inside.",
    bundle_points=["AI Product Photo Course", "All 11 tools (PDF, Excel, Word)", "15 scene prompts + 10 light recipes", "Free updates"],
    faq_title="Questions",
    faq=[("Which AI tool do I need?", "Any mainstream image tool that accepts a reference image or edits photos. The workflow and prompts are tool-agnostic."),
         ("Do I need a camera or studio?", "No. A phone, a window and a white card are enough for reference photos."),
         ("Is it OK to sell AI product images?", "Yes, when the product is shown accurately and you follow platform and client rules on AI content. The ethics guide covers the basics — not legal advice."),
         ("Will marketplaces accept the images?", "The spec checklist covers common rules (e.g. Amazon's pure white main image). Rules change — always check the current help pages."),
         ("How much can I earn?", "No promises. The pricing calculator helps you set prices that cover your real time."),
         ("Refunds?", "If the files don't open or aren't as described, email us within 14 days.")],
    labels=dict(all="All", view="View", includes="What's inside", buy="Buy now", bundle_link="See the Studio Pass", nav_products="Products",
                nav_how="How it works", nav_bundle="Studio Pass", cta1="Browse the kit", save="Save", one_time="One-time payment · instant download",
                buy_bundle="Get the Studio Pass"),
    og_banner="og-image",
)

POSTS = [
    dict(slug="launch", kind="hero", tag="launch", no="01/09", head="Product photos, [[in a new light.]]", size=92, obj="bottle", mesh=0,
         caption="Your real product + AI scenes + an accuracy check. Course + 11 tools."),
    dict(slug="before-after", kind="before_after", tag="reference → scene", no="02/09", head="Same product. [[New scene.]]", size=88, mesh=1, obj="jar",
         labels=["Phone reference", "AI studio scene"], note="The scene changes. The product never does — colour, label and size stay exact."),
    dict(slug="white-bg", kind="specs", tag="marketplace", no="03/09", head="Main image [[rules]]", size=96, mesh=2,
         rows=[("255,255,255", "pure white background (RGB) for Amazon main images"), ("~85%", "of the frame filled by the product (Amazon guidance)"),
               ("No text", "no logos, watermarks or badges added on top")], source=AMZ),
    dict(slug="prompt", kind="prompt", tag="prompt", no="04/09", head="Prompt the [[scene]], not the product", size=80, mesh=3,
         prompt="Place the product from the reference on a round travertine podium, warm side light from the right, pale lilac backdrop. [[Keep the product exactly as in the reference: shape, colour, label text.]]",
         tags=["Surface", "Light", "Backdrop", "Accuracy line"]),
    dict(slug="workflow", kind="steps", tag="workflow", no="05/09", head="The [[4-step]] studio", size=92, mesh=0,
         steps=[("Reference", "3 angles, window light"), ("Scene", "prompt surface + light"), ("Check", "colour, label, parts"), ("Deliver", "specs + naming")]),
    dict(slug="accuracy", kind="checklist", tag="accuracy", no="06/09", head="Before you [[deliver]]", size=96, mesh=1,
         items=["Colour matches the reference", "Label text identical", "Logo not distorted", "No extra or missing parts", "Real-world size"]),
    dict(slug="scenes", kind="grid", tag="one product", no="07/09", head="One product. [[Four looks.]]", size=88, mesh=2,
         cells=[("White packshot", 4, "bottle"), ("Podium", 0, "bottle"), ("Lifestyle", 3, "bottle"), ("Ad glow", 1, "bottle")]),
    dict(slug="honest", kind="checklist", tag="ethics", no="08/09", head="AI scene: yes. [[Fake product: no.]]", size=82, mesh=3,
         items=["Don't change size or colour", "Don't add fake badges", "No celebrity look-alikes", "No fake reviews in images", "Disclose where required"]),
    dict(slug="pass", kind="offer", tag="offer", no="09/09", head="Course + 11 tools. [[$149]]", size=88, mesh=0, cta="Get it"),
]
CAPTIONS = [
    "Product photos, in a new light. ✨\nHaloframe: your real product, AI studio and lifestyle scenes, an accuracy check on every image. Course + 11 tools. Link in bio.\n#productphotography #aiphotography #ecommerce",
    "Same product. New scene. The background, light and props change — the colour, label and size never do.\n#aiproductphotography #productphoto",
    "Amazon main images: pure white background (RGB 255,255,255), product filling most of the frame (Amazon's guidance uses ~85%), no added text or logos. Check current rules before uploading. 📌\n#amazonseller #ecommercetips",
    "Prompt the scene, not the product. Surface + light + backdrop + an accuracy line. Save this prompt.\n#aiprompts #productphotography",
    "The 4-step studio: reference → scene → check → deliver.\n#workflow #ecommercebusiness",
    "Before you deliver: colour, label text, logo, parts, real size. Every image, every time.\n#qualitycontrol #productimages",
    "One product, four looks: white packshot, podium, lifestyle, ad glow. Plan them in the shot list first.\n#shopify #brandphotography",
    "AI scene: yes. Fake product: no. Accurate images build trust — and avoid returns.\n#ethicalai #ecommerce",
    "Studio Pass: course + 11 tools for $149 — prompt library, shot list, light recipes, marketplace specs, accuracy checklist, style guide, tracker, pricing, proposals, ethics guide, 30-day plan.\n#haloframe",
]
POSTING_NOTE = ("Posting plan: Instagram + Pinterest first (visual audience), then LinkedIn and Threads. Post 1 on launch day, then one a day. "
                "Show your own products or client work you have permission to share — never other brands' images.")

ADS = [
    dict(slug="course", kind="product", product="ai-product-photo-course", tag="course", no="AD 01", head="Studio photos, [[no studio]]", size=84, mesh=0, cta="Get the course"),
    dict(slug="pass", kind="offer", tag="offer", no="AD 02", head="Course + 11 tools. [[$149]]", size=88, mesh=1, cta="Get it"),
    dict(slug="before-after", kind="before_after", tag="reference → scene", no="AD 03", head="From phone photo [[to studio scene]]", size=76, mesh=2, obj="bottle",
         labels=["Phone reference", "AI scene"], note="Accuracy-checked against the real product."),
    dict(slug="prompts", kind="product", product="studio-prompt-library", tag="prompts", no="AD 04", head="15 scene [[prompts]]", size=92, mesh=3, cta="Get the prompts"),
    dict(slug="specs", kind="specs", tag="marketplace", no="AD 05", head="Fewer [[rejected]] images", size=88, mesh=0,
         rows=[("255,255,255", "pure white main-image background"), ("~85%", "product fill (Amazon guidance)"), ("1:1 · 4:5 · 9:16", "every size in one checklist")], source=AMZ),
    dict(slug="accuracy", kind="product", product="accuracy-retouch-checklist", tag="accuracy", no="AD 06", head="Catch the [[wrong label]]", size=88, mesh=1, cta="Get the checklist"),
    dict(slug="scenes", kind="grid", tag="one product", no="AD 07", head="One product. [[Four looks.]]", size=88, mesh=2,
         cells=[("White", 4, "jar"), ("Podium", 0, "jar"), ("Lifestyle", 3, "jar"), ("Ad", 1, "jar")]),
    dict(slug="hero", kind="hero", tag="studio", no="AD 08", head="Your product, [[beautifully lit]]", size=86, obj="tube", mesh=3,
         caption="Prompt library · light recipes · accuracy checks · marketplace specs."),
    dict(slug="agency", kind="product", product="client-pricing-calculator", tag="studio business", no="AD 09", head="Sell it. [[Price it right.]]", size=88, mesh=0, cta="Get the calculator"),
]
AD_COPY = [
    ("From phone reference photos to accurate studio and lifestyle images with AI. 8 modules: prompts, accuracy checks, marketplace specs, clients.", "AI Product Photo Course", "Learn more"),
    ("Course + 11 tools: prompt library, shot list, light recipes, specs, accuracy checklist, style guide, tracker, pricing, proposals, ethics, plan. $149.", "Haloframe Studio Pass", "Shop now"),
    ("Your real product, a new scene — checked against the product so colour, label and size stay exact.", "Phone photo → studio scene", "Learn more"),
    ("15 scene prompts (packshots, podiums, lifestyle, ads) + fixing prompts + an accuracy line.", "Studio Prompt Library", "Shop now"),
    ("Main-image rules (pure white RGB 255,255,255, no added text), sizes, ratios and naming in one checklist.", "Marketplace Spec Checklist", "Shop now"),
    ("Side-by-side checks for colour, label text, logo, parts and finish before any image goes live.", "Accuracy & Retouch Checklist", "Shop now"),
    ("One product, four looks — planned in a shot list, made consistent with a style guide.", "One product. Four looks.", "Learn more"),
    ("Light recipes, prompts and checks for premium product images without a studio.", "Beautifully lit", "Learn more"),
    ("Images, minutes per image, revisions and tools vs price — margin and verdict per quote.", "Client Pricing Calculator", "Shop now"),
]
AD_NOTE = ("Campaign: Sales (or Traffic → landing page). US, UK, CA, AU, IE, 22–50, interests: e-commerce, Shopify, Amazon seller, Etsy, product photography, small business (or Advantage+). "
           "$20–40/day; start with ads 02, 03, 05, 08. No income or sales claims; use your own product images in the ads.")

RESEARCH_SUMMARY = ("**Why this niche:** every online seller needs many product images (main, angles, lifestyle, ads) and AI image tools now edit scenes around a real product photo. "
                    "Marketplaces have strict main-image rules (Amazon: pure white RGB 255,255,255 background, no added text), so a workflow that keeps images accurate and on-spec is valuable — in-house or as a service.")
LAUNCH_LOCAL = ""
LAUNCH_INTL = """1. **Checkout** — create the 12 products + Studio Pass on Gumroad / Lemon Squeezy / Payhip; upload files from `01-Products`.
2. **Website** — replace the `#buy-<slug>` links in `02-Website/index.html` with your checkout links, then drag the folder onto app.netlify.com/drop.
3. **Portfolio** — run the workflow on your own products (or products you have permission for) and post real before/after pairs.
4. **Socials** — logo + banners from `03-Logo-and-Banners`; post the 9 posts with captions (Instagram + Pinterest first).
5. **Ads** — ads 02, 03, 05, 08 (`Ad-Copy.pdf`), Sales objective, $20–40/day."""
OPEN_ITEMS = ("- Name check: web search found no product named 'Haloframe' (3 Dec 2026; similar-sounding: LumenPro AI product photos app); do a trademark check.\n"
              "- Domain haloframe.studio and handles not purchased; checkout links are `#buy-<slug>` placeholders.\n"
              "- Marketplace image rules and AI-content labelling policies change — re-check Amazon Seller Central (G1881) and each platform before updates. Ethics guide is not legal advice.")
