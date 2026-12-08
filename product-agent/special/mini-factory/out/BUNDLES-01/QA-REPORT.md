# QA report: BUNDLES-01

- 69 bundles, 705 member slots, 887 member files re-opened (xlsx via openpyxl, docx via python-docx, pdf via pypdf, html size check): problems 0 []

- README and START-HERE list every member title in the bundle folder; folders numbered in order; no duplicate member or type inside a bundle; product reuse max 3 (limit 3), over-limit: []

- Prices Rs 799-1599; price/sum ratio 0.57-0.7; 16 bundles are above 65% (Rs 799 floor on a small sum): fsc-pre-medical-student-bundle, government-job-aspirant-bundle, auto-workshop-bundle, makeup-artist-bundle, gp-family-clinic-bundle, pharmacy-owner-bundle, perfume-attar-seller-bundle, courier-agent-bundle, corporate-event-organiser-bundle, intermediate-entry-test-prep, css-competitive-exam-prep, job-seeker-cv-interview, teacher-admin-records, freelancer-money-time, real-estate-agent-pack, umrah-travel-prep

- BUNDLES-01-part1.zip: 50 bundles, 19 MB, No errors detected in compressed data of ../BUNDLES-01-part1.zip.

- BUNDLES-01-part2.zip: 19 bundles, 8 MB, No errors detected in compressed data of ../BUNDLES-01-part2.zip.

## What I looked at
- All 69 bundle covers on 3 contact sheets (contact-sheet-bundles-1..3.png) and one cover at full size (wedding planner). Covers are a collage of up to 12 member covers + bundle name + 'N files' badge.
- START-HERE.md of the kiryana bundle read in full; README/START-HERE lists were checked by script for every bundle.

## Patterns found and fixed
1. Awkward titles ('Wedding Planners Event Planning Kit', '... Pack Pack' slug) -> naming now 'Kind for Audience' (e.g. 'Starter Kit for Kiryana and General Stores') and slug fixed.
2. START-HERE headings lacked blank lines -> fixed.
3. First version of the 15 niche bundles had irrelevant files (social analytics in a kiryana pack) -> relevance rules per group, thin niches left out instead of padded.
4. 6 theme/niche packs could not reach 6 distinct relevant types and the price floor, so they were NOT built (see counts below).

## Honest limits
- Target was 60-100 bundles: 69 built = 42 single-niche bundles + 27 theme bundles (a theme bundle mixes niches of one trade/theme, e.g. 'Workshop and Technician Job Pack'). More would need new products, not more packaging.
- Price rule 55-65 percent of the single prices: 53 bundles are inside it; 16 sit at 66-70 percent because the Rs 799 floor applies to a small sum (listed above). Kids-printable-only packs were skipped because kids files are cheap (Rs 79-149) and cannot reach Rs 799 at 65 percent.
- A product appears in at most 3 bundles (max reached: 3). Member files are unchanged copies; every file was re-opened (887 files) but not re-QA'd visually.
- Price levels are my proposal, no market data. Not imported into the vault. This set REPLACES the earlier 15-bundle BUNDLES.zip (discard it).
