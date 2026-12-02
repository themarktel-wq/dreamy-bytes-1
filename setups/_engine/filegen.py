"""Branded spreadsheet (.xlsx) and Word (.docx) builders used by setup configs.

xlsx(path, brand, title, sheets)
  sheets = [{"name", "intro", "headers", "rows", "widths", "fill_rows", "formulas", "totals", "money_cols", "pct_cols",
             "dropdowns": {col_letter: [options]}}]
  - rows: list of lists; a string starting with "=" is a formula, "{r}" is replaced by the row number.
  - fill_rows: extra empty rows that still get the `formulas` (dict col_letter -> template with {r}).
  - totals: dict col_letter -> "sum" | "avg" | formula string with {a} {b} (first/last data row).
docx(path, brand, title, markup)  — markup: "# ", "## ", "- ", "1. ", "> ", "| a | b |", "---" (page break), plain paragraphs.
"""
import re
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule


def _hex(c):
    return c.lstrip("#").upper()


def xlsx(path, brand, title, sheets):
    wb = Workbook()
    wb.remove(wb.active)
    thin = Side(style="thin", color="E5E0D8")
    for sh in sheets:
        ws = wb.create_sheet(sh["name"][:31])
        ws.sheet_view.showGridLines = False
        ncol = len(sh["headers"])
        ws["A1"] = f"{brand['name']} · {title}"
        ws["A1"].font = Font(name="Calibri", size=16, bold=True, color=_hex(brand["primary"]))
        ws["A2"] = sh.get("intro", "")
        ws["A2"].font = Font(size=10, italic=True, color="6B6878")
        ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=max(ncol, 1))
        ws["A2"].alignment = Alignment(wrap_text=True, vertical="top")
        ws.row_dimensions[2].height = 30 if len(sh.get("intro", "")) > 90 else 18
        hr = 4
        for i, h in enumerate(sh["headers"], 1):
            c = ws.cell(row=hr, column=i, value=h)
            c.font = Font(bold=True, color="FFFFFF")
            c.fill = PatternFill("solid", fgColor=_hex(brand["ink"]))
            c.alignment = Alignment(vertical="center", wrap_text=True)
        ws.row_dimensions[hr].height = 28
        r = hr + 1
        rows = list(sh.get("rows", [])) + [[] for _ in range(sh.get("fill_rows", 0))]
        first = r
        for row in rows:
            for i, v in enumerate(row, 1):
                if isinstance(v, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", v):
                    import datetime
                    v = datetime.date.fromisoformat(v)
                if isinstance(v, str) and v.startswith("="):
                    v = v.replace("{r}", str(r))
                ws.cell(row=r, column=i, value=v)
            for col, f in sh.get("formulas", {}).items():
                cell = ws[f"{col}{r}"]
                if cell.value in (None, ""):
                    cell.value = f.replace("{r}", str(r))
            for i in range(1, ncol + 1):
                c = ws.cell(row=r, column=i)
                c.border = Border(bottom=thin)
                if (r - first) % 2:
                    c.fill = PatternFill("solid", fgColor=_hex(brand["soft"]))
            r += 1
        last = r - 1
        for col in sh.get("money_cols", []):
            for rr in range(first, last + 2):
                ws[f"{col}{rr}"].number_format = sh.get("money_fmt", '#,##0')
        for col in sh.get("date_cols", []):
            for rr in range(first, last + 1):
                ws[f"{col}{rr}"].number_format = "dd-mmm-yyyy"
        for col in sh.get("pct_cols", []):
            for rr in range(first, last + 2):
                ws[f"{col}{rr}"].number_format = "0.0%"
        if sh.get("totals"):
            ws.cell(row=r, column=1, value="TOTAL").font = Font(bold=True)
            for col, how in sh["totals"].items():
                f = {"sum": f"=SUM({col}{first}:{col}{last})", "avg": f"=IFERROR(AVERAGE({col}{first}:{col}{last}),0)"}.get(how)
                ws[f"{col}{r}"] = f or how.replace("{a}", str(first)).replace("{b}", str(last)).replace("{r}", str(r))
                ws[f"{col}{r}"].font = Font(bold=True)
            for i in range(1, ncol + 1):
                ws.cell(row=r, column=i).fill = PatternFill("solid", fgColor=_hex(brand["highlight"]))
        for col, opts in sh.get("dropdowns", {}).items():
            dv = DataValidation(type="list", formula1='"' + ",".join(opts) + '"', allow_blank=True)
            ws.add_data_validation(dv)
            dv.add(f"{col}{first}:{col}{last}")
        for col, (op, val, color) in sh.get("highlight_rules", {}).items():
            ws.conditional_formatting.add(f"{col}{first}:{col}{last}", CellIsRule(operator=op, formula=[val], fill=PatternFill("solid", fgColor=color)))
        for i, wdt in enumerate(sh.get("widths", [18] * ncol), 1):
            ws.column_dimensions[get_column_letter(i)].width = wdt
        ws.freeze_panes = ws.cell(row=hr + 1, column=1)
    wb.save(path)


def docx(path, brand, title, markup):
    from docx import Document
    from docx.enum.text import WD_BREAK
    from docx.shared import Pt, RGBColor

    def rgb(h):
        h = h.lstrip("#")
        return RGBColor(int(h[:2], 16), int(h[2:4], 16), int(h[4:], 16))

    d = Document()
    st = d.styles["Normal"]
    st.font.name = "Calibri"
    st.font.size = Pt(11)
    for lvl in (1, 2, 3):
        hs = d.styles[f"Heading {lvl}"]
        hs.font.color.rgb = rgb(brand["primary"] if lvl == 1 else brand["ink"])
    p = d.add_paragraph()
    run = p.add_run(f"{brand['name']} · {brand['domain']}")
    run.font.size = Pt(9)
    run.font.color.rgb = rgb("#6B6878")
    d.add_heading(title, 0).runs[0].font.color.rgb = rgb(brand["ink"])

    def add_inline(par, text):
        for part in re.split(r"(\*\*.+?\*\*)", text):
            if part.startswith("**") and part.endswith("**"):
                par.add_run(part[2:-2]).bold = True
            elif part:
                par.add_run(part)

    lines = markup.strip("\n").split("\n")
    i = 0
    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln.strip():
            i += 1
            continue
        if ln.startswith("# "):
            d.add_heading(ln[2:], 1)
        elif ln.startswith("## "):
            d.add_heading(ln[3:], 2)
        elif ln.startswith("- "):
            add_inline(d.add_paragraph(style="List Bullet"), ln[2:])
        elif re.match(r"^\d+\. ", ln):
            add_inline(d.add_paragraph(style="List Number"), re.sub(r"^\d+\. ", "", ln))
        elif ln.startswith("> "):
            par = d.add_paragraph()
            r_ = par.add_run(ln[2:])
            r_.italic = True
            r_.font.color.rgb = rgb(brand["primary"])
        elif ln.startswith("---"):
            d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        elif ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            t = d.add_table(rows=len(rows), cols=len(rows[0]))
            t.style = "Table Grid"
            for ri, row in enumerate(rows):
                for ci, val in enumerate(row[: len(rows[0])]):
                    cell = t.cell(ri, ci)
                    cell.text = ""
                    add_inline(cell.paragraphs[0], val)
                    if ri == 0:
                        for rr in cell.paragraphs[0].runs:
                            rr.bold = True
            d.add_paragraph()
            continue
        else:
            add_inline(d.add_paragraph(), ln)
        i += 1
    d.save(path)
