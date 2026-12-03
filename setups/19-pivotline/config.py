"""Setup 19 — Pivotline (Pakistan): Excel + AI for jobs — formulas, cleaning, dashboards and interviews with ChatGPT/Copilot, in Urdu. Concept: swiss-poster."""
import random
import filegen

BRAND = dict(
    name="Pivotline", wordmark="pivotline", domain="pivotline.pk", market="local", concept="swiss-poster",
    extra_fonts=["Inter Tight:wght@400;500;600;700;800", "IBM Plex Mono:wght@400;500;600"],
    tagline="Excel + AI seekho — job ke liye tayyar ho jao",
    promise="An Excel + AI course and practice kit for students and job seekers in Pakistan: formula practice workbook, AI prompt pack, data-cleaning workbook, dashboard and payroll templates, pivot guide, interview questions, CV kit, portfolio projects, job tracker and a 30-day plan.",
    name_story="'Pivot' (Excel ki sab se kaam ki cheez — aur career ka mor) + 'line' (seedhi raah).",
    primary="#E2231A", accent="#111111", highlight="#ECEAE3", ink="#111111", paper="#F3F2EE", soft="#E3E1DA",
    display_font="Inter Tight", whatsapp="923147352474", handle="@pivotline.pk", foot_note="Excel + AI · Urdu",
    support="Questions? WhatsApp 0314-7352474 — hum madad karenge.",
    license_note="Personal use licence. Sharing or reselling the course files is not allowed.",
    contact_line="WhatsApp: 0314-7352474 · JazzCash / Easypaisa / Bank transfer",
    banner_line="Excel + AI. [[Job ready.]]",
    banner_sub="Urdu course + 11 practice tools",
    banners={"facebook-cover": (1640, 624), "youtube-banner": (2560, 1440), "og-image": (1200, 630), "instagram-square": (1080, 1080)},
)

CATEGORIES = {"learn": "Seekho", "formulas": "Formulas & AI", "dash": "Dashboards", "jobs": "Job Kit"}
CAT_STYLE = {"learn": ("#F3F2EE", "#111111", "#E2231A"), "formulas": ("#111111", "#FFFFFF", "#E2231A"),
             "dash": ("#E2231A", "#FFFFFF", "#111111"), "jobs": ("#E3E1DA", "#111111", "#E2231A")}

COURSE = """
# Course ka naqsha
10 modules, har module ke saath **practice file**. Goal: office jobs, internships aur freelancing ke liye Excel ki asal skills — formulas, data cleaning, pivot tables, dashboards — aur ChatGPT/Copilot jaise AI tools se kaam tez karna.

> Aapko chahiye: laptop, Excel (ya free Google Sheets / LibreOffice), ek AI assistant (ChatGPT, Copilot, Gemini ya similar) aur roz 1 ghanta.

## Module 1 — Excel ki bunyad
Cells, rows, columns, formats, sorting, filters, freeze panes, tables (Ctrl+T). **Practice:** Formula Practice Workbook — Data sheet explore karo.

## Module 2 — 20 zaroori formulas
SUM, AVERAGE, COUNT/COUNTA, MIN/MAX, IF, AND/OR, SUMIFS, COUNTIFS, AVERAGEIFS, ROUND, TEXT, LEFT/RIGHT/MID, TRIM, PROPER, UPPER/LOWER, CONCAT/&, INDEX + MATCH, XLOOKUP (Excel 365/2021), IFERROR, TODAY.
**Practice:** 20 tasks — har jawab khud check hota hai.

## Module 3 — AI ko formula likhne do (lekin samjho)
**Excel + AI Prompt Pack**: "Mera data A2:F200 mein hai… mujhe ye chahiye…" Har formula ko chhote data par test karo; AI ghalat range ya function de sakta hai.

## Module 4 — Data cleaning
**Data Cleaning Workbook**: extra spaces, ghalat capitalisation, phone numbers (+92 / 03xx), duplicates, ghalat dates.

## Module 5 — Pivot tables & charts
**Pivot Tables & Charts Guide**: summary, grouping by month, filters/slicers, sahi chart chunna.

## Module 6 — Dashboards
**Sales Dashboard Template**: SUMIFS summaries, target vs actual, chart. Ek page jo manager 30 second mein samajh le.

## Module 7 — Office templates
**Attendance & Payroll Template**: present days se gross aur net pay (tax/legal deductions ke liye apne HR/accountant se confirm karo).

## Module 8 — Interviews
**Excel Interview Questions**: 40 sawal + jawab + practical tests jo aksar diye jate hain.

## Module 9 — CV, LinkedIn aur portfolio
**CV & LinkedIn Skills Kit** + **Portfolio Project Briefs**: sirf woh skills likho jo aap ne practice ki hain; projects ka link do.

## Module 10 — Apply karo
**Job Application Tracker** + **30-Day Practice Plan**.

---
# Imandari ki baatein
- Microsoft & LinkedIn Work Trend Index 2024: 66% leaders ne kaha woh AI skills ke baghair hire nahi karenge; 75% knowledge workers AI use karte hain. Yeh survey hai — job ki guarantee nahi.
- Koi job ya salary guarantee nahi. Skill + practice + applications = mauqe.
- Company data AI tools mein paste karne se pehle company policy check karo.
"""

PROMPTS = """
# Excel + AI Prompt Pack — 60 prompts
Har prompt mein batao: **data kahan hai** (sheet, range), **columns ke naam**, **Excel version** (365/2019/Google Sheets) aur **kya result chahiye**. Phir jawab ko 5 rows par test karo.

## A. Formula likhwana (1–15)
1. "My data is in A1:F200 with headers Date, Region, Rep, Product, Units, Price. Give an Excel formula for total revenue (Units×Price) for Region = Lahore. Explain each part."
2. "Write a SUMIFS for revenue where Region is in cell H2 and month is in H3."
3. "Give a COUNTIFS that counts orders with Units ≥ 10 in Karachi."
4. "Write an INDEX/MATCH to get Price from Products!A:B for the product in D5. Also give the XLOOKUP version."
5. "IF formula: 'Bonus' if sales ≥ target in C2, else 'No bonus'."
6. "Extract first name from 'Ali Raza Khan' in A2."
7. "Convert 'ali raza' to 'Ali Raza' and remove extra spaces."
8. "Get month name from a date in A2."
9. "Days between two dates; working days only."
10. "Rank sales within each region."
11. "Running total in column G."
12. "Percentage of total for each row."
13. "Find duplicates in column B and flag them."
14. "Return 'Late' if submission date is after the deadline."
15. "Wrap this formula in IFERROR to show blank instead of errors."

## B. Formula samajhna / ghalti dhoondna (16–25)
16. "Explain this formula in simple Urdu/English step by step: [paste]."
17. "This formula gives #N/A: [paste]. Data looks like: [5 sample rows]. What's wrong?"
18. "Why does SUMIFS return 0 here?" 19. "Fix this #VALUE! error." 20. "Make this formula shorter." 21. "Make this work in Google Sheets." 22. "Is there a version without XLOOKUP for Excel 2016?" 23. "Explain absolute vs relative references with this example." 24. "Check this formula for wrong ranges." 25. "Convert this nested IF into IFS or a lookup table."

## C. Cleaning (26–35)
26. Remove extra spaces. 27. Standardise phone numbers to 03XXXXXXXXX. 28. Split full address into city. 29. Fix text-numbers. 30. Fix dates stored as text (DD/MM/YYYY). 31. Remove duplicates safely (keep first). 32. Standardise city names (LHR/lahore → Lahore). 33. Fill blanks with value above. 34. Extract email domain. 35. Highlight invalid CNIC length (13 digits).

## D. Pivot & dashboard (36–45)
36. "Which pivot table layout shows revenue by month and region?" 37. "Suggest 3 charts for this data and why." 38. "Write steps to add a slicer." 39. "Design a one-page sales dashboard: KPIs, charts, layout." 40. "Suggest conditional formatting rules for target vs actual." 41. "Group dates by month in a pivot." 42. "Show top 5 products." 43. "Calculate month-over-month growth." 44. "Make the chart readable: titles, labels, colours." 45. "Write a 3-line summary of this table for my manager."

## E. Jobs (46–60)
46. "Give me 10 Excel interview questions for a data entry / MIS / accounts role, with answers." 47. "Create a practice dataset (60 rows) for sales analysis." 48. "Check my answer to this interview task." 49. "Turn my project into 3 CV bullet points — only facts I give you." 50. "Write a LinkedIn headline for an Excel/data fresher (no exaggeration)." 51. "Mock interview me: one question at a time." 52. "Explain VLOOKUP vs XLOOKUP for an interview." 53. "Give a 7-day revision plan." 54. "What does an MIS executive do daily?" 55. "Draft a cover message for [role] at [company]." 56. "Questions I can ask the interviewer." 57. "Explain pivot tables to a non-technical manager." 58. "Make a checklist for a data-entry accuracy test." 59. "Give me a project idea using public Pakistani data (e.g. PBS tables)." 60. "Review my dashboard description for clarity."

## Copilot / AI in Excel note
Copilot in Excel ya doosre AI features aap ke Microsoft 365 plan par depend karte hain. Agar nahi hain to ChatGPT/Gemini mein sample data paste karke wahi prompts use karo — **sensitive data paste mat karo**.
"""

PIVOT = """
# Pivot Tables & Charts Guide
## Pivot table in 6 steps
1. Data ko table banao (Ctrl+T) — har column ka header, koi blank row nahi.
2. Insert → PivotTable → New worksheet.
3. Rows: Region · Columns: Month · Values: Sum of Revenue.
4. Date ko group karo: right-click → Group → Months (Google Sheets: Date-time group rules).
5. Filters/Slicers: Product, Rep.
6. Refresh jab data badle (Data → Refresh All).

## Common pivot sawal
| Sawal | Layout |
|---|---|
| Kis region mein sab se zyada sales? | Rows: Region · Values: Sum Revenue · Sort desc |
| Monthly trend? | Rows: Month · Values: Sum Revenue → line chart |
| Top 5 products? | Rows: Product · Value filter: Top 10 → 5 |
| Rep performance vs orders? | Rows: Rep · Values: Count of Orders, Sum Revenue |
| % of total? | Value field settings → Show values as % of Grand Total |

## Chart chunna
| Message | Chart |
|---|---|
| Comparison | Bar/column |
| Trend over time | Line |
| Part of whole (2–4 parts) | Stacked bar (pie sirf bohat kam parts ke liye) |
| Target vs actual | Column + target line / bullet |
| Distribution | Histogram |

## Dashboard rules
- Upar 3–4 KPI numbers, neeche 2–3 charts.
- Ek accent colour, baqi grey. Har chart ka seedha title ("Lahore leads Q2 sales").
- Source aur date likho.
"""

INTERVIEW = """
# Excel Interview Questions — 40 + practical tests
## Basics (1–10)
1. **Relative vs absolute reference?** A1 copy par badalta hai; $A$1 fix rehta hai; $A1/A$1 mixed.
2. **COUNT vs COUNTA?** COUNT numbers ginta hai; COUNTA non-blank cells.
3. **Freeze panes kyun?** Headers scroll karte waqt nazar aayein.
4. **Table (Ctrl+T) ke faide?** Auto-expand ranges, structured references, filters.
5. **Data validation?** Dropdowns/limits taa ke ghalat entry na ho.
6. **Conditional formatting example?** Target se kam sales red.
7. **Remove duplicates kaise?** Data → Remove Duplicates (pehle backup) ya COUNTIF flag.
8. **Sort vs filter?** Sort order badalta hai; filter rows chhupata hai.
9. **Paste special values?** Formulas ki jagah results paste.
10. **Shortcut: Ctrl+Shift+L?** Filters on/off.

## Formulas (11–25)
11. SUMIFS syntax? `=SUMIFS(sum_range, criteria_range1, criteria1, …)`
12. VLOOKUP ki limitations? Left lookup nahi, column number fix; INDEX/MATCH ya XLOOKUP behtar.
13. XLOOKUP example? `=XLOOKUP(E2, A:A, C:C, "Not found")`
14. IFERROR kab? Lookup na mile to blank/message.
15. Nested IF vs IFS? IFS parhne mein asaan (Excel 2019+).
16. TEXT function? `=TEXT(A2,"mmm-yyyy")`
17. TRIM aur CLEAN? Extra spaces / non-printing characters.
18. Unique values? UNIQUE (365) ya pivot/Remove duplicates.
19. Running total? `=SUM($B$2:B2)`
20. Weighted average? `=SUMPRODUCT(values,weights)/SUM(weights)`
21. Date difference? `=B2-A2`, working days `=NETWORKDAYS(A2,B2)`
22. Count blanks? COUNTBLANK.
23. Rank? `=RANK.EQ(B2,$B$2:$B$50)`
24. Percentage change? `=(New-Old)/Old`
25. Concatenate? `=A2&" "&B2` ya TEXTJOIN.

## Analysis (26–35)
26. Pivot table kya hai? 27. Pivot refresh? 28. Slicer? 29. Group by month? 30. Calculated field? 31. Chart for trend? 32. Dashboard kya hota hai? 33. Data cleaning steps? 34. Large data slow ho to? 35. Power Query kya hai (intro)?

## AI (36–40)
36. AI se formula kaise banwate ho — aur verify kaise karte ho? (Sample rows par test, edge cases.)
37. Company data AI mein paste karna theek hai? (Policy check; anonymise.)
38. Copilot in Excel kya kar sakta hai? (Plan par depend; formulas, summaries, charts suggest.)
39. AI ka jawab ghalat ho to? (Error samjho, range check, manual formula.)
40. Ek example jahan AI ne waqt bachaya? (Apna asal example do.)

## Practical tests (aksar diye jate hain)
- 100 rows sales data: region-wise total, top 3 reps, monthly chart — 30 minutes.
- Messy contact list saaf karo.
- VLOOKUP/XLOOKUP se do sheets jodo.
- Attendance se salary calculate karo.
Practice: Formula Practice Workbook + Data Cleaning Workbook.
"""

PORTFOLIO = """
# Portfolio Project Briefs — 6 projects
Har project: data → cleaning → analysis → dashboard → 3-line summary. Sample/public data use karo, kisi company ka private data nahi.

## 1. Sales dashboard (beginner)
Data: Sales Dashboard Template ka sample data. Deliver: KPIs, region chart, monthly trend, target vs actual.

## 2. Contact list cleaning (beginner)
Data: Data Cleaning Workbook. Deliver: before/after, steps list, duplicate report.

## 3. Attendance & payroll (intermediate)
Data: Payroll template. Deliver: monthly sheet, summary by department, notes on assumptions.

## 4. Public data analysis (intermediate)
Data: Pakistan Bureau of Statistics (PBS) ya kisi public source ki table. Deliver: cleaned table, 2 charts, source citation.

## 5. Expense tracker (intermediate)
Data: apna ya fictional 3-month expense data. Deliver: category pivot, monthly trend, budget vs actual.

## 6. Job market tracker (advanced)
Data: 50 job ads jo aap ne khud note kiye (role, city, skills). Deliver: top skills chart, city split — sirf public info.

## Present kaise karein
- Ek PDF/Google Drive folder: screenshot + file + 3-line summary.
- CV mein: "Built a sales dashboard (SUMIFS, pivot, charts) from 1,000-row sample data" — sirf sach.
"""

CVKIT = """
# CV & LinkedIn Skills Kit
## Skills section (sirf jo practice kiya)
| Level | Skills |
|---|---|
| Core | Formatting, sorting/filtering, tables, data validation |
| Formulas | SUMIFS, COUNTIFS, IF/IFS, INDEX-MATCH, XLOOKUP, TEXT, IFERROR |
| Analysis | Pivot tables, charts, conditional formatting |
| Cleaning | TRIM/PROPER, text-to-columns, duplicates, date fixes |
| AI | Using AI assistants to draft and verify formulas |

## CV bullet templates
- Built a [sales/attendance] dashboard in Excel using [SUMIFS, pivot tables, charts] on [size] sample records.
- Cleaned a [number]-row contact list: standardised names, phone numbers and removed duplicates.
- Created a payroll calculator for [number] employees with attendance-based pay.
- Used AI assistants to draft formulas and verified them against test cases.

## LinkedIn
**Headline:** Excel & data analysis | Dashboards · Pivot tables · Formulas | Open to [role] in [city]
**About (3 lines):** Who you are, what you practised, what role you want. Link portfolio.
**Featured:** 2–3 projects (screenshots + file links).

## Don'ts
- "Expert" mat likho agar 1 mahina hua hai. "Proficient"/"Working knowledge" behtar.
- Fake certificates ya fake experience bilkul nahi.

## Cover message template
"Assalam o Alaikum [Name], main [role] ke liye apply kar raha/rahi hoon. Maine Excel mein [project] banaya hai: [link]. Sales/attendance data par SUMIFS, pivot tables aur dashboards ki practice ki hai. Interview ke liye available hoon."
"""

REGIONS = ["Lahore", "Karachi", "Islamabad", "Multan", "Faisalabad"]
REPS = ["Ayesha", "Bilal", "Hamza", "Sana", "Usman", "Zara"]
PRODS = [("Notebook", 120), ("Pen pack", 80), ("Calculator", 950), ("File folder", 60), ("Stapler", 350)]


def _data_rows(n=60, seed=19):
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        m, d = 1 + i // 20, 1 + (i * 7) % 28
        p, price = PRODS[rnd.randrange(len(PRODS))]
        out.append([f"2026-{m:02d}-{d:02d}", REGIONS[rnd.randrange(5)], REPS[rnd.randrange(6)], p, rnd.randint(1, 25), price, None])
    return out


def practice(path, p, cfg):
    tasks = [("Total revenue (all rows)", "=SUM(Data!G5:G64)"), ("Total units sold", "=SUM(Data!E5:E64)"),
             ("Number of orders", "=COUNTA(Data!A5:A64)"), ("Average units per order (round 1)", "=ROUND(AVERAGE(Data!E5:E64),1)"),
             ("Largest single order revenue", "=MAX(Data!G5:G64)"), ("Smallest units in an order", "=MIN(Data!E5:E64)"),
             ("Revenue from Lahore", '=SUMIFS(Data!G5:G64,Data!B5:B64,"Lahore")'), ("Units sold in Karachi", '=SUMIFS(Data!E5:E64,Data!B5:B64,"Karachi")'),
             ("Orders from Islamabad", '=COUNTIF(Data!B5:B64,"Islamabad")'), ("Orders with 10+ units", '=COUNTIF(Data!E5:E64,">=10")'),
             ("Revenue by Ayesha in Lahore", '=SUMIFS(Data!G5:G64,Data!C5:C64,"Ayesha",Data!B5:B64,"Lahore")'),
             ("Calculator orders count", '=COUNTIF(Data!D5:D64,"Calculator")'), ("Average revenue of Notebook orders (round 0)", '=ROUND(AVERAGEIFS(Data!G5:G64,Data!D5:D64,"Notebook"),0)'),
             ("Price of Stapler (INDEX/MATCH from Products)", '=INDEX(Products!B5:B9,MATCH("Stapler",Products!A5:A9,0))'),
             ("Revenue in February (dates)", '=SUMIFS(Data!G5:G64,Data!A5:A64,">="&DATE(2026,2,1),Data!A5:A64,"<"&DATE(2026,3,1))'),
             ("Share of revenue from Lahore (round 3)", '=ROUND(SUMIFS(Data!G5:G64,Data!B5:B64,"Lahore")/SUM(Data!G5:G64),3)'),
             ("Units in orders by Bilal OR Sana", '=SUMIFS(Data!E5:E64,Data!C5:C64,"Bilal")+SUMIFS(Data!E5:E64,Data!C5:C64,"Sana")'),
             ("Number of different regions with Multan orders > 0 (1 or 0)", '=IF(COUNTIF(Data!B5:B64,"Multan")>0,1,0)'),
             ("Revenue of the first order (row 5)", "=Data!G5"), ("Total revenue rounded to nearest 1,000", "=ROUND(SUM(Data!G5:G64),-3)")]
    filegen.xlsx(path, cfg.BRAND, "Formula Practice Workbook", [
        dict(name="Practice", intro="20 tasks on the Data sheet. Write YOUR formula in column C. Column E tells you if it matches. Stuck? Unhide column D (answers) or ask AI — then understand it.",
             headers=["#", "Task", "Your answer (formula)", "Answer", "Check"],
             rows=[[i, t, None, f, None] for i, (t, f) in enumerate(tasks, 1)], widths=[5, 52, 24, 14, 13],
             formulas={"E": '=IF(C{r}="","",IF(ROUND(C{r},3)=ROUND(D{r},3),"Correct","Try again"))'},
             highlight_rules={"E": ("equal", '"Correct"', "D4F7E2")}),
        dict(name="Data", intro="Fictional sample sales data (60 orders, Jan–Mar 2026). Revenue = Units × Price.",
             headers=["Date", "Region", "Rep", "Product", "Units", "Price (Rs)", "Revenue (Rs)"], rows=_data_rows(), widths=[12, 12, 10, 14, 8, 11, 13],
             date_cols=["A"], formulas={"G": "=E{r}*F{r}"}, money_cols=["F", "G"], money_fmt='"Rs "#,##0', totals={"E": "sum", "G": "sum"}),
        dict(name="Products", intro="Price list (fictional).", headers=["Product", "Price (Rs)"], rows=[[a, b] for a, b in PRODS], widths=[16, 12],
             money_cols=["B"], money_fmt='"Rs "#,##0'),
    ])
    import openpyxl
    wb = openpyxl.load_workbook(path)
    wb["Practice"].column_dimensions["D"].hidden = True
    wb.save(path)


def cleaning(path, p, cfg):
    raw = [["  ali RAZA ", "0300 1234567", "lahore ", " Ali.Raza@Example.com"], ["SANA khan", "+92-321-7654321", "KARACHI", "sana.k@example.com "],
           ["usman  tariq", "92 333 1112223", "Islamabad", "USMAN@EXAMPLE.COM"], ["Ali Raza", "0300-1234567", "Lahore", "ali.raza@example.com"],
           [" zara ahmed", "0345 9876543", " multan", "zara@example.com"], ["Bilal Hussain ", "+92 300 5554443", "faisalabad", "bilal.h@example.com"],
           ["hamza IQBAL", "03015556667", "lahore", "hamza@example.com"], ["Sana Khan", "0321-7654321", "Karachi ", "sana.k@example.com"],
           ["ayesha  noor", "+92-312-4445556", "islamabad", "Ayesha@Example.com"], ["Usman Tariq", "0333-1112223", "ISLAMABAD", "usman@example.com"]]
    filegen.xlsx(path, cfg.BRAND, "Data Cleaning Workbook", [
        dict(name="Clean", intro="Messy contact list (fictional) in A–D. Columns E–J clean it with formulas. Paste your own messy data into A–D to reuse.",
             headers=["Name (raw)", "Phone (raw)", "City (raw)", "Email (raw)", "Name", "Phone digits", "Phone (03…)", "City", "Email", "Duplicate?"],
             rows=[r + [None] * 6 for r in raw], fill_rows=40, widths=[18, 17, 12, 24, 18, 15, 14, 12, 24, 12],
             formulas={"E": '=IF(A{r}="","",PROPER(TRIM(A{r})))', "F": '=IF(B{r}="","",SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(B{r}," ",""),"-",""),"+",""))',
                       "G": '=IF(F{r}="","",IF(LEFT(F{r},2)="92","0"&MID(F{r},3,20),F{r}))', "H": '=IF(C{r}="","",PROPER(TRIM(C{r})))',
                       "I": '=IF(D{r}="","",LOWER(TRIM(D{r})))', "J": '=IF(G{r}="","",IF(COUNTIF($G$5:G{r},G{r})>1,"Duplicate",""))'},
             highlight_rules={"J": ("equal", '"Duplicate"', "F8D7DA")}),
        dict(name="Steps", intro="What each formula does.", headers=["Column", "Formula idea"],
             rows=[["Name", "TRIM removes extra spaces; PROPER fixes capitals"], ["Phone digits", "SUBSTITUTE removes spaces, dashes and +"],
                   ["Phone (03…)", "Replace leading 92 with 0"], ["City", "TRIM + PROPER"], ["Email", "TRIM + LOWER"], ["Duplicate?", "COUNTIF on cleaned phone above and including this row"]],
             widths=[16, 60]),
    ])


def dashboard(path, p, cfg):
    rnd = random.Random(7)
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    data = [[m, r, rnd.randint(60, 180) * 1000] for m in months for r in REGIONS]
    filegen.xlsx(path, cfg.BRAND, "Sales Dashboard Template", [
        dict(name="Dashboard", intro="Summary updates from the Data sheet. Set monthly targets in column C. Sample data is fictional — replace with yours.",
             headers=["Month", "Sales (Rs)", "Target (Rs)", "vs Target", "Status"],
             rows=[[m, f'=SUMIFS(Data!$C$5:$C$64,Data!$A$5:$A$64,A{5+i})', 520000, None, None] for i, m in enumerate(months)],
             widths=[10, 14, 14, 11, 12], formulas={"D": '=IFERROR(B{r}/C{r}-1,"")', "E": '=IF(B{r}="","",IF(B{r}>=C{r},"On target","Below"))'},
             pct_cols=["D"], money_cols=["B", "C"], money_fmt='"Rs "#,##0', highlight_rules={"E": ("equal", '"Below"', "F8D7DA")}, totals={"B": "sum", "C": "sum"}),
        dict(name="By region", intro="Totals and share by region.", headers=["Region", "Sales (Rs)", "Share"],
             rows=[[r, f'=SUMIFS(Data!$C$5:$C$64,Data!$B$5:$B$64,A{5+i})', f'=IFERROR(B{5+i}/SUM($B$5:$B$9),0)'] for i, r in enumerate(REGIONS)],
             widths=[14, 14, 10], pct_cols=["C"], money_cols=["B"], money_fmt='"Rs "#,##0'),
        dict(name="Data", intro="One row per month and region (fictional).", headers=["Month", "Region", "Sales (Rs)"], rows=data, widths=[10, 14, 14],
             money_cols=["C"], money_fmt='"Rs "#,##0'),
    ])
    import openpyxl
    from openpyxl.chart import BarChart, Reference
    wb = openpyxl.load_workbook(path)
    ws = wb["Dashboard"]
    ch = BarChart()
    ch.title, ch.y_axis.title, ch.legend = "Monthly sales vs target", "Rs", None
    ch.add_data(Reference(ws, min_col=2, min_row=4, max_row=16), titles_from_data=True)
    ch.set_categories(Reference(ws, min_col=1, min_row=5, max_row=16))
    ch.width, ch.height = 18, 8
    ws.add_chart(ch, "G4")
    ws2 = wb["By region"]
    ch2 = BarChart()
    ch2.type, ch2.title, ch2.legend = "bar", "Sales by region", None
    ch2.add_data(Reference(ws2, min_col=2, min_row=4, max_row=9), titles_from_data=True)
    ch2.set_categories(Reference(ws2, min_col=1, min_row=5, max_row=9))
    ws2.add_chart(ch2, "E4")
    wb.save(path)


def payroll(path, p, cfg):
    emp = [["Example: Ayesha", "Admin", 45000, None, 24, 3000, 0], ["Example: Bilal", "Sales", 52000, None, 26, 5000, 2000],
           ["Example: Hamza", "Accounts", 60000, None, 22, 2000, 0], ["Example: Sana", "HR", 48000, None, 25, 2500, 1500]]
    filegen.xlsx(path, cfg.BRAND, "Attendance & Payroll Template", [
        dict(name="Payroll", intro="Working days come from Settings. Gross = Basic ÷ working days × days present + allowances. Net = Gross − deductions. Tax/EOBI/other legal deductions are NOT calculated — confirm with your HR/accountant.",
             headers=["Employee", "Department", "Basic salary (Rs)", "Working days", "Days present", "Allowances (Rs)", "Deductions (Rs)", "Gross (Rs)", "Net pay (Rs)", "Attendance %"],
             rows=[e + [None, None, None] for e in emp], fill_rows=46, widths=[20, 13, 15, 12, 12, 14, 14, 13, 13, 12],
             formulas={"D": '=IF(A{r}="","",Settings!$B$5)', "H": '=IF(A{r}="","",ROUND(C{r}/D{r}*E{r}+F{r},0))', "I": '=IF(A{r}="","",H{r}-G{r})',
                       "J": '=IF(A{r}="","",IFERROR(E{r}/D{r},""))'},
             money_cols=["C", "F", "G", "H", "I"], money_fmt='"Rs "#,##0', pct_cols=["J"], totals={"H": "sum", "I": "sum"},
             highlight_rules={"J": ("lessThan", "0.8", "FFF3CD")}),
        dict(name="Settings", intro="Working days this month.", headers=["Setting", "Value"], rows=[["Working days", 26]], widths=[18, 10]),
    ])


def jobs(path, p, cfg):
    stages = ["Saved", "Applied", "Test", "Interview", "Offer", "Rejected"]
    filegen.xlsx(path, cfg.BRAND, "Job Application Tracker", [
        dict(name="Applications", intro="One row per application. Follow-up date = applied + 7 days. Example rows are fictional.",
             headers=["Company", "Role", "City", "Source", "Applied", "Stage", "Follow-up", "Next step", "Notes"],
             rows=[["Example Traders", "Data Entry Officer", "Lahore", "Job portal", "2026-12-08", "Applied", None, "Prepare Excel test", ""],
                   ["Example Pvt Ltd", "MIS Assistant", "Karachi", "Referral", "2026-12-09", "Test", None, "Practise pivot tables", ""]],
             fill_rows=58, widths=[22, 22, 12, 14, 11, 11, 11, 26, 24], date_cols=["E", "G"],
             formulas={"G": '=IF(E{r}="","",E{r}+7)'}, dropdowns={"F": stages, "D": ["Job portal", "LinkedIn", "Referral", "Company site", "Walk-in", "Other"]}),
        dict(name="Summary", intro="Applications by stage.", headers=["Stage", "Count"],
             rows=[[s, f'=COUNTIF(Applications!$F$5:$F$64,A{5+i})'] for i, s in enumerate(stages)], widths=[14, 10], totals={"B": "sum"}),
    ])


def plan30(path, p, cfg):
    plan = ["Module 1: Excel basics", "Tables, sort, filter", "Module 2: SUM/AVERAGE/COUNT", "IF, AND/OR", "SUMIFS/COUNTIFS", "Practice tasks 1–10",
            "INDEX/MATCH + XLOOKUP", "Practice tasks 11–20", "Module 3: AI prompts", "AI: explain + fix formulas", "Module 4: data cleaning",
            "Cleaning workbook", "Module 5: pivot tables", "Charts", "Module 6: dashboard", "Build your dashboard", "Module 7: payroll template",
            "Portfolio project 1", "Portfolio project 2", "Module 8: interview Q 1–20", "Interview Q 21–40", "Timed practical test",
            "Module 9: CV skills", "LinkedIn profile", "Portfolio folder", "Module 10: tracker", "Apply: 5 jobs", "Apply: 5 more", "Mock interview with AI", "Review + next 30 days"]
    filegen.xlsx(path, cfg.BRAND, "30-Day Practice Plan", [
        dict(name="Plan", intro="30 din, roz ek milestone. B5 mein start date likho — baqi dates khud aa jayengi.",
             headers=["Day", "Date", "Milestone", "Hours", "Done?", "Notes"],
             rows=[[i, "2026-12-07" if i == 1 else f"=B{3 + i}+1", t, 1 if i % 4 else 2, "No", ""] for i, t in enumerate(plan, 1)],
             date_cols=["B"], widths=[6, 12, 32, 8, 8, 30], dropdowns={"E": ["Yes", "No"]},
             totals={"D": "sum", "E": '=TEXT(COUNTIF(E{a}:E{b},"Yes")/30,"0%")&" done"'}),
    ])


PRODUCTS = [
    dict(id=1, slug="excel-ai-course-urdu", name="Excel + AI Course (Urdu)", cat="learn", fmt="pdf", price=2999, mrp=5999, badge="Start here",
         tagline="10 modules — formulas, cleaning, pivots, dashboards, interviews.",
         desc="From basics to dashboards with AI assistants, each module tied to a practice file — Roman Urdu + English, with honest notes.",
         outcomes=["Job-ready Excel", "AI that you can verify", "A portfolio"], includes=["10 modules", "Practice files", "AI method", "Honest notes"], content=COURSE),
    dict(id=2, slug="formula-practice-workbook", name="Formula Practice Workbook", cat="formulas", fmt="xlsx", price=1499, mrp=2999, badge="Popular",
         tagline="20 tasks on real-looking data — answers check themselves.",
         desc="60-order sample dataset, a price list and 20 formula tasks (SUMIFS, COUNTIFS, INDEX/MATCH, dates) with an automatic Correct / Try again check.",
         outcomes=["Formula confidence", "Interview practice", "Instant feedback"], includes=["20 tasks", "Self-check", "60-row data", "Hidden answers"], content=practice),
    dict(id=3, slug="excel-ai-prompt-pack", name="Excel + AI Prompt Pack", cat="formulas", fmt="pdf", price=999, mrp=1999, badge="Popular",
         tagline="60 prompts for ChatGPT/Copilot — formulas, fixes, cleaning, jobs.",
         desc="Prompts that give the AI your data shape, version and goal — plus how to test the answer and what not to paste.",
         outcomes=["Faster formulas", "Fewer errors", "Better explanations"], includes=["60 prompts", "5 sections", "Testing rule"], content=PROMPTS),
    dict(id=4, slug="data-cleaning-workbook", name="Data Cleaning Workbook", cat="formulas", fmt="xlsx", price=999, mrp=1999,
         tagline="Names, +92 phones, cities, emails, duplicates — fixed by formula.",
         desc="A messy contact list cleaned step by step with TRIM, PROPER, SUBSTITUTE, LOWER and a COUNTIF duplicate flag; reusable for your data.",
         outcomes=["Clean lists", "Reusable method", "Test-ready"], includes=["Messy sample", "6 formulas", "Duplicate flag"], content=cleaning),
    dict(id=5, slug="sales-dashboard-template", name="Sales Dashboard Template", cat="dash", fmt="xlsx", price=1499, mrp=2999,
         tagline="Monthly sales vs target, regions and charts — SUMIFS powered.",
         desc="Data sheet feeds a monthly summary with target status and a region breakdown, each with a chart.",
         outcomes=["Manager-ready view", "Portfolio piece", "Reusable layout"], includes=["Monthly summary", "Region share", "2 charts"], content=dashboard),
    dict(id=6, slug="attendance-payroll-template", name="Attendance & Payroll Template", cat="dash", fmt="xlsx", price=999, mrp=1999,
         tagline="Days present → gross and net pay, attendance %.",
         desc="Attendance-based pay with allowances and deductions and a low-attendance highlight. Legal deductions are not calculated.",
         outcomes=["Office-ready skill", "Fewer manual errors", "Clear totals"], includes=["50 employees", "Settings", "Attendance %"], content=payroll),
    dict(id=7, slug="pivot-charts-guide", name="Pivot Tables & Charts Guide", cat="dash", fmt="pdf", price=999, mrp=1999,
         tagline="Pivot in 6 steps, common layouts, chart chooser, dashboard rules.",
         desc="Step-by-step pivots, five common business questions as layouts, a chart chooser and dashboard rules.",
         outcomes=["Fast summaries", "Right charts", "Clear dashboards"], includes=["6 steps", "Layouts table", "Chart chooser"], content=PIVOT),
    dict(id=8, slug="excel-interview-questions", name="Excel Interview Questions", cat="jobs", fmt="pdf", price=999, mrp=1999, badge="Must-have",
         tagline="40 questions with answers + common practical tests.",
         desc="Basics, formulas, analysis and AI questions with short answers, plus the practical tests employers often give.",
         outcomes=["Interview confidence", "Clear answers", "Test practice"], includes=["40 Q&A", "4 sections", "Practical tests"], content=INTERVIEW),
    dict(id=9, slug="cv-linkedin-skills-kit", name="CV & LinkedIn Skills Kit", cat="jobs", fmt="docx", price=799, mrp=1499,
         tagline="Honest skills section, CV bullets, headline, cover message.",
         desc="Editable skills table, CV bullet templates, LinkedIn headline/About/Featured and a cover message — no exaggeration.",
         outcomes=["Clear CV", "Better profile", "Honest claims"], includes=["Skills table", "CV bullets", "LinkedIn guide"], content=None),
    dict(id=10, slug="portfolio-project-briefs", name="Portfolio Project Briefs", cat="jobs", fmt="pdf", price=999, mrp=1999,
         tagline="6 projects from beginner to advanced — with what to deliver.",
         desc="Six project briefs using sample or public data, with deliverables and how to present them.",
         outcomes=["Proof of skill", "Interview stories", "Portfolio links"], includes=["6 briefs", "Deliverables", "Presentation tips"], content=PORTFOLIO),
    dict(id=11, slug="job-application-tracker", name="Job Application Tracker", cat="jobs", fmt="xlsx", price=799, mrp=1499,
         tagline="Stages, follow-up dates and a summary by stage.",
         desc="One row per application with source and stage dropdowns, automatic follow-up dates and a stage summary.",
         outcomes=["Organised search", "Timely follow-ups", "Clear picture"], includes=["60 rows", "Auto follow-up", "Stage summary"], content=jobs),
    dict(id=12, slug="30-day-practice-plan", name="30-Day Practice Plan", cat="learn", fmt="xlsx", price=799, mrp=1499,
         tagline="1–2 hours a day — formulas to applications in 30 days.",
         desc="The course as a 30-day schedule with hours, auto dates and progress.",
         outcomes=["Daily focus", "Steady progress", "Applications sent"], includes=["30 milestones", "Auto dates", "Progress"], content=plan30),
]
for _p in PRODUCTS:
    if _p["slug"] == "cv-linkedin-skills-kit":
        _p["content"] = lambda path, p, cfg: filegen.docx(path, cfg.BRAND, "CV & LinkedIn Skills Kit", CVKIT)

BUNDLE = dict(name="Pivotline Pro Pass", tagline="Course + 11 practice tools for Excel + AI jobs.", price=5999, mrp=sum(p["mrp"] for p in PRODUCTS))

SITE = dict(
    lang="en",
    bar="Pro Pass: course + 11 tools [[Rs 5,999]]",
    kicker="Excel + AI course · Urdu · Pakistan",
    h1=("Excel + AI.", "Job ready."),
    lead="Formulas, data cleaning, pivot tables, dashboards aur interviews — ChatGPT/Copilot ke saath, Roman Urdu + English mein. [[Har module ke saath practice file.]]",
    trust=["Instant WhatsApp delivery", "JazzCash · Easypaisa · Bank", "No job guarantees — real skills"],
    hero_covers=["excel-ai-course-urdu", "formula-practice-workbook", "sales-dashboard-template"],
    how_title="Practice. Build. Apply.",
    steps=[("Practice formulas", "20 self-checking tasks + 60 AI prompts jo aap verify karte ho."),
           ("Build real files", "Cleaning, dashboard, payroll — portfolio ke liye."),
           ("Apply with proof", "Interview Q&A, CV kit, project briefs aur job tracker.")],
    products_title="1 course. 11 tools.",
    products_sub="Seekho, formulas & AI, dashboards, job kit — click karo aur andar dekho.",
    bundle_points=["Excel + AI Course (Urdu)", "All 11 tools (Excel, PDF, Word)", "20 practice tasks + 60 prompts", "WhatsApp support"],
    faq_title="Sawal jawab",
    faq=[("Excel nahi aata — chalega?", "Haan. Module 1 basics se shuru hota hai; har module ke saath practice file hai."),
         ("Excel kharidna zaroori hai?", "Nahi. Files Google Sheets aur LibreOffice mein bhi khulti hain. XLOOKUP jaise kuch functions naye Excel mein hain — alternatives diye gaye hain."),
         ("Copilot zaroori hai?", "Nahi. ChatGPT, Gemini ya koi bhi AI assistant chalega. Sensitive data paste mat karo."),
         ("Job guarantee?", "Nahi. Hum skills, practice aur portfolio dete hain; job aap ki mehnat aur market par hai."),
         ("Files kaise milengi?", "Payment ke baad WhatsApp/email par, usually kuch minutes mein."),
         ("Payment?", "JazzCash, Easypaisa ya bank transfer — details WhatsApp par.")],
    labels=dict(all="All", view="View", includes="What's inside", buy="Order on WhatsApp", bundle_link="See the Pro Pass", nav_products="Products",
                nav_how="How it works", nav_bundle="Pro Pass", cta1="Browse products", save="Save", one_time="One-time payment · instant delivery",
                buy_bundle="Order Pro Pass on WhatsApp"),
    wa_text="Assalam o Alaikum! Mujhe Pivotline ka \"{name}\" ({price}) chahiye. Payment details bhej dein.",
    og_banner="og-image",
)

WTI = "Microsoft & LinkedIn, 2024 Work Trend Index (May 2024)"
POSTS = [
    dict(slug="launch", kind="steps", tag="launch", no="01/09", head="Excel + AI. [[Job ready.]]", size=118,
         steps=[("Formulas", "20 self-checking tasks"), ("AI prompts", "60 — aur verify karna"), ("Dashboards", "SUMIFS, pivots, charts"), ("Job kit", "Interview, CV, tracker")]),
    dict(slug="hiring", kind="number", tag="ai skills", no="02/09", head="Hiring ka [[naya rule]]", size=96, big="66%",
         caption="of leaders said they wouldn't hire someone without AI skills.", side="Survey of 31,000 people in 31 countries. A signal, not a job guarantee.", source=WTI),
    dict(slug="sumifs", kind="formula", tag="formula", no="03/09", head="Ek formula, [[teen sawal]]", size=96, formula='=SUMIFS([[G:G]], B:B, "Lahore", C:C, "Ayesha")', ffs=27,
         parts=[("G:G", "Jo cheez jodni hai — revenue"), ('B:B, "Lahore"', "Pehli shart — region Lahore"), ('C:C, "Ayesha"', "Doosri shart — rep Ayesha")],
         sheet=[["Region", "Rep", "Revenue"], ["Lahore", "Ayesha", "4,800"], ["Karachi", "Bilal", "3,200"], ["Lahore", "Ayesha", "2,400"]], hi=[[1, 2], [3, 2]]),
    dict(slug="ai-check", kind="compare", tag="ai method", no="04/09", head="AI likhe, [[aap check karo]]", size=96,
         left=("Sirf copy-paste", ["Range ghalat", "Version mismatch", "#N/A ka pata nahi", "Interview mein phans gaye"]),
         right=("Pivotline method", ["Data shape batao", "5 rows par test", "Formula samjho", "Interview mein samjha sako"])),
    dict(slug="cleaning", kind="cells", tag="cleaning", no="05/09", head="Ganda data, [[saaf result]]", size=96, fs=24,
         rows=[["Raw", "Clean"], ["  ali RAZA ", "Ali Raza"], ["+92-321-7654321", "03217654321"], ["KARACHI ", "Karachi"], ["0321-7654321", "Duplicate"]],
         hi=[(4, 1)], widths=["1fr", "1fr"], note="TRIM · PROPER · SUBSTITUTE · COUNTIF — [[Data Cleaning Workbook]]"),
    dict(slug="dashboard", kind="chart", tag="dashboard", no="06/09", head="Manager ko [[30 second]] mein", size=96,
         bars=[("Lhr", 148), ("Khi", 171), ("Isb", 96), ("Mul", 64), ("Fsd", 83)], hi_bar=1, note="Sample data (fictional), Rs '000. Ek accent colour — [[ek message]]."),
    dict(slug="interview", kind="list", tag="interview", no="07/09", head="Interview ke [[5 sawal]]", size=100,
         rows=[("Q01", "$A$1 vs A1", "Absolute vs relative"), ("Q12", "VLOOKUP limits", "INDEX/MATCH, XLOOKUP"), ("Q19", "Running total", "=SUM($B$2:B2)"),
               ("Q26", "Pivot table", "Summary in seconds"), ("Q36", "AI formula", "Kaise verify karte ho?")]),
    dict(slug="use", kind="number", tag="ai at work", no="08/09", head="AI [[already]] office mein hai", size=92, dark=True, big="75%",
         caption="of knowledge workers said they use AI at work.", side="Only 39% of users said their company had trained them on it.", source=WTI),
    dict(slug="pass", kind="offer", tag="offer", no="09/09", head="Course + 11 tools, [[ek price]]", size=92, cta="WhatsApp karo"),
]
CAPTIONS = [
    "Excel + AI. Job ready. 📊\nPivotline: Urdu course + 11 practice tools — formulas, cleaning, dashboards, interview prep. WhatsApp 0314-7352474.\n#excel #pakistanjobs #ai",
    "66% of leaders said they wouldn't hire someone without AI skills (Microsoft & LinkedIn Work Trend Index 2024). Survey hai, guarantee nahi — lekin signal saaf hai.\n#careers #skills",
    "SUMIFS: ek formula, teen sawal. Save karo aur practice workbook mein try karo. 📌\n#excelformulas #learnexcel",
    "AI formula likhe, aap check karo: data shape batao, 5 rows par test karo, phir samjho.\n#chatgpt #copilot #excel",
    "Ganda data → saaf result. TRIM, PROPER, SUBSTITUTE, COUNTIF.\n#datacleaning #excel",
    "Dashboard ka rule: ek accent colour, ek message. Manager ko 30 second mein samajh aaye.\n#dashboard #dataanalysis",
    "Interview ke 5 sawal jo aksar poochhe jate hain — jawab Interview Questions PDF mein.\n#interviewtips #jobs",
    "75% of knowledge workers said they use AI at work; sirf 39% ko company ne training di (WTI 2024). Training khud lo.\n#upskill #ai",
    "Pro Pass: course + 11 tools sirf Rs 5,999 — practice workbook, prompts, cleaning, dashboard, payroll, pivot guide, interview Q&A, CV kit, projects, tracker, plan.\nWhatsApp 0314-7352474.\n#pivotline",
]
POSTING_NOTE = ("Posting plan: Instagram + Facebook + TikTok + YouTube Shorts + LinkedIn. Post 1 launch day, phir roz ek. Reels: screen recording — formula 30 second mein. "
                "No job/salary claims; sirf apni practice files dikhao.")

ADS = [
    dict(slug="course", kind="product", product="excel-ai-course-urdu", tag="course", no="AD 01", head="Excel + AI, [[Urdu mein]]", size=96, cta="WhatsApp karo"),
    dict(slug="pass", kind="offer", tag="offer", no="AD 02", head="Course + 11 tools [[Rs 5,999]]", size=88, cta="WhatsApp karo"),
    dict(slug="hiring", kind="number", tag="ai skills", no="AD 03", red=True, head="AI skills = [[naya CV]]", size=96, big="66%",
         caption="of leaders said they wouldn't hire someone without AI skills.", side="Survey, not a guarantee. Skills you can prove matter.", source=WTI),
    dict(slug="practice", kind="product", product="formula-practice-workbook", tag="practice", no="AD 04", head="20 tasks. [[Khud check.]]", size=104, cta="WhatsApp karo"),
    dict(slug="sumifs", kind="formula", tag="formula", no="AD 05", head="SUMIFS [[samjho]]", size=110, formula='=SUMIFS([[G:G]], B:B, "Lahore")',
         parts=[("G:G", "Kya jodna hai"), ('B:B', "Kahan dekhna hai"), ('"Lahore"', "Kya dhoondna hai")]),
    dict(slug="prompts", kind="product", product="excel-ai-prompt-pack", tag="ai prompts", no="AD 06", head="AI se formula, [[sahi tareeqe se]]", size=88, cta="WhatsApp karo"),
    dict(slug="dashboard", kind="product", product="sales-dashboard-template", tag="dashboard", no="AD 07", dark=True, head="Portfolio ka [[pehla project]]", size=92, cta="WhatsApp karo"),
    dict(slug="interview", kind="product", product="excel-interview-questions", tag="interview", no="AD 08", head="Interview se [[pehle]]", size=104, cta="WhatsApp karo"),
    dict(slug="payroll", kind="product", product="attendance-payroll-template", tag="office", no="AD 09", head="Office ka [[asal kaam]]", size=100, cta="WhatsApp karo"),
]
AD_COPY = [
    ("Excel formulas, data cleaning, pivots, dashboards aur interviews — AI ke saath, Roman Urdu + English mein.", "Excel + AI Course (Urdu)", "Send WhatsApp message"),
    ("Course + 11 tools: practice workbook, 60 prompts, cleaning, dashboard, payroll, pivot guide, interview Q&A, CV kit, projects, tracker, plan. Rs 5,999.", "Pivotline Pro Pass", "Send WhatsApp message"),
    ("66% of leaders said they wouldn't hire someone without AI skills (Microsoft & LinkedIn, 2024). Skills you can prove.", "AI skills matter", "Learn more"),
    ("20 formula tasks on sample data — har jawab khud check hota hai.", "Formula Practice Workbook", "Send WhatsApp message"),
    ("SUMIFS ko 3 hisson mein samjho — phir khud likho.", "SUMIFS samjho", "Learn more"),
    ("60 prompts for ChatGPT/Copilot — formulas, fixes, cleaning, interviews — aur test karne ka tareeqa.", "Excel + AI Prompt Pack", "Send WhatsApp message"),
    ("Monthly sales vs target, regions, charts — portfolio-ready dashboard.", "Sales Dashboard Template", "Send WhatsApp message"),
    ("40 interview questions with answers + practical tests.", "Excel Interview Questions", "Send WhatsApp message"),
    ("Attendance se gross aur net pay — office ka asal kaam.", "Attendance & Payroll Template", "Send WhatsApp message"),
]
AD_NOTE = ("Campaign: Engagement → Messages (WhatsApp). Pakistan, 18–30, students + fresh graduates + job seekers (Advantage+). Rs 1,500–3,000/day; start with ads 01, 02, 03, 04. "
           "No job/salary guarantees.")

RESEARCH_SUMMARY = ("**Why this niche:** Excel is asked for in many office jobs; AI skills are now a hiring signal (Microsoft & LinkedIn 2024 Work Trend Index: 66% of leaders wouldn't hire without AI skills). "
                    "Pakistani students and job seekers want practical, Urdu-language training with practice files and interview prep.")
LAUNCH_LOCAL = """1. **Website** — drag `02-Website` onto app.netlify.com/drop (free).
2. **WhatsApp Business** on 0314-7352474: catalogue (12 products + Pro Pass), quick replies, labels.
3. **Delivery** — after payment, send files from `01-Products` (or a Google Drive link).
4. **Proof** — short screen reels: one formula in 30 seconds, one cleaning trick, one dashboard.
5. **Socials** — logo + banners from `03-Logo-and-Banners`; post the 9 posts with captions.
6. **Ads** — ads 01, 02, 03, 04 (`Ad-Copy.pdf`), Messages objective, Rs 1,500–3,000/day."""
LAUNCH_INTL = ""
OPEN_ITEMS = ("- Name check: web search found no product named 'Pivotline' (3 Dec 2026); do a trademark check.\n"
              "- Domain pivotline.pk and handles not purchased.\n"
              "- Excel/Copilot features depend on version and plan. Not affiliated with Microsoft. Payroll template excludes tax/legal deductions.")
