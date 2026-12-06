from openpyxl import load_workbook
import datetime as dt
for name, keep in (('edge09a.xlsx', False), ('edge09b.xlsx', True)):
    wb = load_workbook('A09.xlsx'); c = wb['Clients']; rf = wb['Referrals']
    for r in range(5, 205):
        for k in range(1, 7): c.cell(r, k).value = None; rf.cell(r, k).value = None
    wb['Settings']['B4'].value = dt.date(2026, 12, 6); wb['Settings']['B6'].value = dt.date(2026, 1, 1); wb['Settings']['B7'].value = dt.date(2026, 12, 6)
    if keep:  # boundary dates: ended on period start and period end; started on the period start; zero-hour client
        rows = [('B1', dt.date(2025, 6, 1), dt.date(2026, 1, 1), 10, 'Website', 'Cost'), ('B2', dt.date(2025, 6, 1), dt.date(2026, 12, 6), 10, 'Website', 'Cost'), ('B3', dt.date(2026, 1, 1), None, 0, 'Website', None), ('B4', dt.date(2026, 12, 7), None, 5, 'Website', None)]
        for i, row in enumerate(rows):
            for k, v in enumerate(row, 1):
                if v is not None: c.cell(5 + i, k, v)
        rf.cell(5, 1, dt.date(2026, 1, 1)); rf.cell(5, 2, 'Website'); rf.cell(5, 3, 10); rf.cell(5, 4, 'Declined'); rf.cell(5, 5, 'No caregiver available'); rf.cell(5, 6, 'N')
        rf.cell(6, 1, dt.date(2025, 12, 31)); rf.cell(6, 2, 'Website'); rf.cell(6, 3, 10); rf.cell(6, 4, 'Accepted')
    wb.save(name)
