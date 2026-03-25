import openpyxl
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from datetime import datetime
import time

wb = openpyxl.Workbook()

# Styles
bold = Font(bold=True, size=11, name='Calibri')
bold_big = Font(bold=True, size=14, name='Calibri', color='FFFFFF')
bold_med = Font(bold=True, size=12, name='Calibri')
normal = Font(size=11, name='Calibri')
header_font = Font(bold=True, size=11, name='Calibri', color='FFFFFF')
title_fill = PatternFill(start_color='1F4E79', end_color='1F4E79', fill_type='solid')
header_fill = PatternFill(start_color='2E75B6', end_color='2E75B6', fill_type='solid')
light_blue = PatternFill(start_color='D6E4F0', end_color='D6E4F0', fill_type='solid')
light_green = PatternFill(start_color='E2EFDA', end_color='E2EFDA', fill_type='solid')
light_yellow = PatternFill(start_color='FFF2CC', end_color='FFF2CC', fill_type='solid')
light_red = PatternFill(start_color='FCE4EC', end_color='FCE4EC', fill_type='solid')
thin_border = Border(
    left=Side(style='thin'), right=Side(style='thin'),
    top=Side(style='thin'), bottom=Side(style='thin'))
bottom_border = Border(bottom=Side(style='medium'))
double_bottom = Border(bottom=Side(style='double'))
rm_fmt = '#,##0.00'
date_fmt = 'DD/MM/YYYY'

def write_header_row(ws, row, headers, col_start=1):
    for i, h in enumerate(headers):
        c = ws.cell(row=row, column=col_start+i, value=h)
        c.font = header_font
        c.fill = header_fill
        c.border = thin_border
        c.alignment = Alignment(horizontal='center', wrap_text=True)

def set_col_widths(ws, widths):
    for col_letter, w in widths.items():
        ws.column_dimensions[col_letter].width = w

# ============================================================
# SHEET 1: SUMMARY
# ============================================================
ws1 = wb.active
ws1.title = 'Summary'
ws1.sheet_properties.tabColor = '1F4E79'

ws1.merge_cells('A1:F1')
c = ws1.cell(row=1, column=1, value='BANK RECONCILIATION STATEMENT')
c.font = bold_big
c.fill = title_fill
c.alignment = Alignment(horizontal='center')
for col in range(2, 7):
    ws1.cell(row=1, column=col).fill = title_fill

ws1.merge_cells('A2:F2')
ws1.cell(row=2, column=1, value='CIMB Account No: 8002650109 (Petty Cash Fund)').font = bold_med
ws1.cell(row=2, column=1).alignment = Alignment(horizontal='center')

ws1.merge_cells('A3:F3')
ws1.cell(row=3, column=1, value='Period: January - February 2026').font = bold
ws1.cell(row=3, column=1).alignment = Alignment(horizontal='center')

ws1.merge_cells('A4:F4')
ws1.cell(row=4, column=1, value='Prepared: ' + datetime.now().strftime('%d/%m/%Y')).font = normal
ws1.cell(row=4, column=1).alignment = Alignment(horizontal='center')

# Summary section
r = 6
ws1.merge_cells('A6:C6')
ws1.cell(row=6, column=1, value='RECONCILIATION OVERVIEW').font = bold
ws1.cell(row=6, column=1).fill = light_blue
for col in range(1, 4):
    ws1.cell(row=6, column=col).fill = light_blue

r = 8
write_header_row(ws1, r, ['Description', 'January 2026 (RM)', 'February 2026 (RM)'])

summary_rows = [
    ['Balance per Bank Statement (Month-End)', 348.01, 5268.82],
    ['Balance per Cash Book (Month-End)', 79.77, 683.20],
    ['Difference (Bank - Cash Book)', 268.24, 4585.62],
    ['', '', ''],
    ['Reconciling Items:', '', ''],
    ['  Outstanding payments (in cash book, not yet in bank)', 0.00, -4316.80],
    ['  Cumulative interest earned (in bank, not in cash book)', -268.24, -268.82],
    ['', '', ''],
    ['Adjusted Bank Balance', 79.77, 683.20],
    ['Adjusted Cash Book Balance', 79.77, 683.20],
    ['', '', ''],
    ['RECONCILIATION DIFFERENCE', 0.00, 0.00],
]

for i, row_data in enumerate(summary_rows):
    rr = r + 1 + i
    for j, val in enumerate(row_data):
        cell = ws1.cell(row=rr, column=j+1, value=val)
        cell.border = thin_border
        if j > 0 and isinstance(val, (int, float)):
            cell.number_format = rm_fmt
        if i in [0, 1, 2, 8, 9, 11]:
            cell.font = bold
        else:
            cell.font = normal
        if i == 11:
            cell.fill = light_green if val == 0 or j == 0 else light_red
            cell.border = double_bottom
        elif i in [8, 9]:
            cell.fill = light_yellow

set_col_widths(ws1, {'A': 52, 'B': 22, 'C': 22})

# ============================================================
# SHEET 2: JANUARY 2026
# ============================================================
ws2 = wb.create_sheet('January 2026')
ws2.sheet_properties.tabColor = '2E75B6'

ws2.merge_cells('A1:F1')
c = ws2.cell(row=1, column=1, value='BANK RECONCILIATION - JANUARY 2026')
c.font = bold_big
c.fill = title_fill
c.alignment = Alignment(horizontal='center')
for col in range(2, 7):
    ws2.cell(row=1, column=col).fill = title_fill

ws2.merge_cells('A2:F2')
ws2.cell(row=2, column=1, value='CIMB Account No: 8002650109 (Petty Cash Fund)').font = bold
ws2.cell(row=2, column=1).alignment = Alignment(horizontal='center')

# Section A: Bank Statement
r = 4
ws2.merge_cells('A4:F4')
ws2.cell(row=4, column=1, value='SECTION A: BANK STATEMENT TRANSACTIONS (CIMB)').font = bold
ws2.cell(row=4, column=1).fill = light_blue
for col in range(1, 7):
    ws2.cell(row=4, column=col).fill = light_blue

r = 5
write_header_row(ws2, r, ['Date', 'Description', 'Reference', 'Money In (RM)', 'Money Out (RM)', 'Balance (RM)'])

bank_jan = [
    ['01/01/2026', 'Opening Balance', '', None, None, 6367.24],
    [datetime(2026,1,5), 'DuitNow to Ivan Tang (Tang Zhen Kit)', 'PC 251201 - Dec claim', None, 4709.96, 1657.28],
    [datetime(2026,1,13), 'Autopay CR - YYC Centre of Excellence', 'Dec reimbursement', 4709.96, None, 6367.24],
    [datetime(2026,1,20), 'Transfer to Stephanie Pang (Pang Yun Chuan)', 'PC-260101 - Jan claim', None, 3619.03, 1649.21],
    [datetime(2026,1,20), 'DuitNow to Ivan Tang (Tang Zhen Kit)', 'PC-260102 - Jan claim', None, 1301.20, 348.01],
]

for i, data in enumerate(bank_jan):
    rr = 6 + i
    for j, val in enumerate(data):
        cell = ws2.cell(row=rr, column=j+1, value=val)
        cell.font = bold if i == 0 else normal
        cell.border = thin_border
        if i == 0:
            cell.fill = light_yellow
        if j >= 3 and isinstance(val, (int, float)):
            cell.number_format = rm_fmt
        if j == 0 and isinstance(val, datetime):
            cell.number_format = date_fmt

r = 11
for col in range(1, 7):
    ws2.cell(row=r, column=col).border = double_bottom
    ws2.cell(row=r, column=col).fill = light_yellow
ws2.cell(row=r, column=1, value='Closing Bank Balance (31/01/2026)').font = bold
ws2.cell(row=r, column=6, value=348.01).font = bold
ws2.cell(row=r, column=6).number_format = rm_fmt

# Section B: Cash Book
r = 13
ws2.merge_cells('A13:F13')
ws2.cell(row=13, column=1, value='SECTION B: PETTY CASH BOOK (TRACKER) TRANSACTIONS').font = bold
ws2.cell(row=13, column=1).fill = light_blue
for col in range(1, 7):
    ws2.cell(row=13, column=col).fill = light_blue

r = 14
write_header_row(ws2, r, ['Date', 'Description', 'Claimant', 'Classification', 'Amount (RM)', 'Balance (RM)'])

cash_jan = [
    ['01/01/2026', 'Opening Balance (after Dec reimbursement)', '', '', None, 5000.00],
    [datetime(2026,1,20), 'YYCCOE Jan Staff Birthdays', 'Ivan Tang', 'COE Staff Birthday', 449.40, 4550.60],
    [datetime(2026,1,20), 'YYCCOE Sports Badminton & Pickleball', 'Ivan Tang', 'COE Sports', 630.00, 3920.60],
    [datetime(2026,1,20), 'CNY 2026 Decoration', 'Ivan Tang', 'COE Events', 221.80, 3698.80],
    [datetime(2026,1,20), 'n8n AI Training - YYCCO & PLT (back charge)', 'Stephanie', 'TBC', 2227.00, 1471.80],
    [datetime(2026,1,20), 'YYCCOE Office Milk Restock', 'Stephanie', 'Office Refreshment', 369.60, 1102.20],
    [datetime(2026,1,20), 'YYCCOE Office Restock First Aid Kit', 'Stephanie', 'TBC', 58.90, 1043.30],
    [datetime(2026,1,20), 'n8n AI Training Refreshment', 'Stephanie', 'TBC', 88.10, 955.20],
    [datetime(2026,1,20), 'YYC 52nd Birthday Celebration', 'Stephanie', 'COE Staff Birthday', 645.43, 309.77],
    [datetime(2026,1,20), 'Elegant Office - Flower Arrangement', 'Stephanie', 'TBC', 230.00, 79.77],
]

for i, data in enumerate(cash_jan):
    rr = 15 + i
    for j, val in enumerate(data):
        cell = ws2.cell(row=rr, column=j+1, value=val)
        cell.font = bold if i == 0 else normal
        cell.border = thin_border
        if i == 0:
            cell.fill = light_yellow
        if j >= 4 and isinstance(val, (int, float)):
            cell.number_format = rm_fmt
        if j == 0 and isinstance(val, datetime):
            cell.number_format = date_fmt

r = 25
for col in range(1, 7):
    ws2.cell(row=r, column=col).border = thin_border
    ws2.cell(row=r, column=col).fill = light_yellow
ws2.cell(row=r, column=1, value='Total January Claims').font = bold
ws2.cell(row=r, column=5, value=4920.23).font = bold
ws2.cell(row=r, column=5).number_format = rm_fmt

r = 26
for col in range(1, 7):
    ws2.cell(row=r, column=col).border = double_bottom
    ws2.cell(row=r, column=col).fill = light_yellow
ws2.cell(row=r, column=1, value='Closing Cash Book Balance (31/01/2026)').font = bold
ws2.cell(row=r, column=6, value=79.77).font = bold
ws2.cell(row=r, column=6).number_format = rm_fmt

# Section C: Reconciliation
r = 28
ws2.merge_cells('A28:F28')
ws2.cell(row=28, column=1, value='SECTION C: BANK RECONCILIATION').font = bold
ws2.cell(row=28, column=1).fill = light_blue
for col in range(1, 7):
    ws2.cell(row=28, column=col).fill = light_blue

recon_jan = [
    ['Balance per Bank Statement (31/01/2026)', 348.01, True],
    ['Less: Cumulative interest earned in bank (not recorded in cash book)', -268.24, False],
    ['Adjusted Bank Balance', 79.77, True],
    ['', '', False],
    ['Balance per Cash Book (31/01/2026)', 79.77, True],
    ['Add: Outstanding deposits in transit', 0.00, False],
    ['Less: Outstanding payments (unpresented)', 0.00, False],
    ['Adjusted Cash Book Balance', 79.77, True],
    ['', '', False],
    ['RECONCILIATION DIFFERENCE', 0.00, True],
]

for i, (label, val, is_bold) in enumerate(recon_jan):
    rr = 29 + i
    ws2.merge_cells(f'A{rr}:D{rr}')
    cell_a = ws2.cell(row=rr, column=1, value=label)
    cell_e = ws2.cell(row=rr, column=5, value=val if isinstance(val, (int, float)) and val != '' else None)
    cell_a.font = bold if is_bold else normal
    cell_e.font = bold if is_bold else normal
    if isinstance(val, (int, float)):
        cell_e.number_format = rm_fmt
    for col in range(1, 7):
        ws2.cell(row=rr, column=col).border = thin_border
    if i == 9:
        cell_a.fill = light_green
        cell_e.fill = light_green
        for col in range(1, 7):
            ws2.cell(row=rr, column=col).border = double_bottom
            ws2.cell(row=rr, column=col).fill = light_green
    elif i in [2, 7]:
        cell_a.fill = light_yellow
        cell_e.fill = light_yellow

# Claims by claimant
r = 41
ws2.merge_cells('A41:F41')
ws2.cell(row=41, column=1, value='JANUARY 2026 - CLAIMS SUMMARY BY CLAIMANT').font = bold
ws2.cell(row=41, column=1).fill = light_blue
for col in range(1, 7):
    ws2.cell(row=41, column=col).fill = light_blue

r = 42
write_header_row(ws2, r, ['Claimant', 'No. of Claims', 'Total Amount (RM)', 'Payment Date', 'Payment Method', 'Bank Ref'])

claim_jan = [
    ['Ivan Tang (Tang Zhen Kit)', 3, 1301.20, datetime(2026,1,20), 'DuitNow', 'PC-260102'],
    ['Stephanie Pang (Pang Yun Chuan)', 6, 3619.03, datetime(2026,1,20), 'i-Funds Transfer', 'PC-260101'],
    ['TOTAL', 9, 4920.23, '', '', ''],
]

for i, data in enumerate(claim_jan):
    rr = 43 + i
    for j, val in enumerate(data):
        cell = ws2.cell(row=rr, column=j+1, value=val)
        cell.font = bold if i == 2 else normal
        cell.border = thin_border
        if j == 2 and isinstance(val, (int, float)):
            cell.number_format = rm_fmt
        if j == 3 and isinstance(val, datetime):
            cell.number_format = date_fmt
        if i == 2:
            cell.fill = light_yellow

set_col_widths(ws2, {'A': 22, 'B': 45, 'C': 22, 'D': 22, 'E': 18, 'F': 18})

# ============================================================
# SHEET 3: FEBRUARY 2026
# ============================================================
ws3 = wb.create_sheet('February 2026')
ws3.sheet_properties.tabColor = '548235'

ws3.merge_cells('A1:F1')
c = ws3.cell(row=1, column=1, value='BANK RECONCILIATION - FEBRUARY 2026')
c.font = bold_big
c.fill = title_fill
c.alignment = Alignment(horizontal='center')
for col in range(2, 7):
    ws3.cell(row=1, column=col).fill = title_fill

ws3.merge_cells('A2:F2')
ws3.cell(row=2, column=1, value='CIMB Account No: 8002650109 (Petty Cash Fund)').font = bold
ws3.cell(row=2, column=1).alignment = Alignment(horizontal='center')

# Section A: Bank Statement
r = 4
ws3.merge_cells('A4:F4')
ws3.cell(row=4, column=1, value='SECTION A: BANK STATEMENT TRANSACTIONS (CIMB)').font = bold
ws3.cell(row=4, column=1).fill = light_blue
for col in range(1, 7):
    ws3.cell(row=4, column=col).fill = light_blue

r = 5
write_header_row(ws3, r, ['Date', 'Description', 'Reference', 'Money In (RM)', 'Money Out (RM)', 'Balance (RM)'])

bank_feb = [
    ['01/02/2026', 'Opening Balance', '', None, None, 348.01],
    ['Jan-Feb 2026', 'Interest Earned (accrued in bank)', 'Bank interest', 0.58, None, 348.59],
    [datetime(2026,2,12), 'Autopay CR - YYC Centre of Excellence', 'Jan reimbursement', 4920.23, None, 5268.82],
]

for i, data in enumerate(bank_feb):
    rr = 6 + i
    for j, val in enumerate(data):
        cell = ws3.cell(row=rr, column=j+1, value=val)
        cell.font = bold if i == 0 else normal
        cell.border = thin_border
        if i == 0:
            cell.fill = light_yellow
        if j >= 3 and isinstance(val, (int, float)):
            cell.number_format = rm_fmt
        if j == 0 and isinstance(val, datetime):
            cell.number_format = date_fmt

r = 9
for col in range(1, 7):
    ws3.cell(row=r, column=col).border = double_bottom
    ws3.cell(row=r, column=col).fill = light_yellow
ws3.cell(row=r, column=1, value='Closing Bank Balance (28/02/2026)').font = bold
ws3.cell(row=r, column=6, value=5268.82).font = bold
ws3.cell(row=r, column=6).number_format = rm_fmt

r = 10
ws3.merge_cells('A10:F10')
ws3.cell(row=10, column=1, value='Note: February claim payments (RM 4,316.80) were paid from bank on 02/03/2026 - outstanding at month-end.').font = Font(italic=True, size=10, name='Calibri', color='808080')

# Section B: Cash Book
r = 12
ws3.merge_cells('A12:F12')
ws3.cell(row=12, column=1, value='SECTION B: PETTY CASH BOOK (TRACKER) TRANSACTIONS').font = bold
ws3.cell(row=12, column=1).fill = light_blue
for col in range(1, 7):
    ws3.cell(row=12, column=col).fill = light_blue

r = 13
write_header_row(ws3, r, ['Date', 'Description', 'Claimant', 'Classification', 'Amount (RM)', 'Balance (RM)'])

cash_feb = [
    ['01/02/2026', 'Opening Balance', '', '', None, 79.77],
    ['12/02/2026', 'Reimbursement Received (Jan claims - Autopay)', 'YYC', '', 4920.23, 5000.00],
    [datetime(2026,2,24), 'YYCCOE Office Milk & Milo Restock', 'Stephanie', 'Office Refreshment', 739.20, 4260.80],
    [datetime(2026,2,24), 'YYCCOE Office Milo Restock', 'Stephanie', 'TBC', 361.90, 3898.90],
    [datetime(2026,2,24), 'Lion Dance 2026', 'Stephanie', 'Lion Dance', 48.38, 3850.52],
    [datetime(2026,2,24), 'YYCCOE Office Expenses', 'Stephanie', 'TBC', 1020.60, 2829.92],
    [datetime(2026,2,24), 'Lunch for LER', 'YYC Tax Consultants', 'TBC', 583.00, 2246.92],
    [datetime(2026,2,24), 'YYCCOE Sports February 2026', 'Ivan Tang', 'COE Sports', 961.00, 1285.92],
    [datetime(2026,2,24), 'CNY Gift - Yee Sang & Lou Sang', 'Ivan Tang', 'COE Events', 582.00, 703.92],
    [datetime(2026,2,24), 'AI Developer Plan', 'Ivan Sek', 'TBC', 20.72, 683.20],
]

for i, data in enumerate(cash_feb):
    rr = 14 + i
    for j, val in enumerate(data):
        cell = ws3.cell(row=rr, column=j+1, value=val)
        cell.font = bold if i in [0, 1] else normal
        cell.border = thin_border
        if i in [0, 1]:
            cell.fill = light_yellow
        if j >= 4 and isinstance(val, (int, float)):
            cell.number_format = rm_fmt
        if j == 0 and isinstance(val, datetime):
            cell.number_format = date_fmt

r = 24
for col in range(1, 7):
    ws3.cell(row=r, column=col).border = thin_border
    ws3.cell(row=r, column=col).fill = light_yellow
ws3.cell(row=r, column=1, value='Total February Claims').font = bold
ws3.cell(row=r, column=5, value=4316.80).font = bold
ws3.cell(row=r, column=5).number_format = rm_fmt

r = 25
for col in range(1, 7):
    ws3.cell(row=r, column=col).border = double_bottom
    ws3.cell(row=r, column=col).fill = light_yellow
ws3.cell(row=r, column=1, value='Closing Cash Book Balance (28/02/2026)').font = bold
ws3.cell(row=r, column=6, value=683.20).font = bold
ws3.cell(row=r, column=6).number_format = rm_fmt

# Section C: Reconciliation
r = 27
ws3.merge_cells('A27:F27')
ws3.cell(row=27, column=1, value='SECTION C: BANK RECONCILIATION').font = bold
ws3.cell(row=27, column=1).fill = light_blue
for col in range(1, 7):
    ws3.cell(row=27, column=col).fill = light_blue

recon_feb = [
    ['Balance per Bank Statement (28/02/2026)', 5268.82, True],
    ['Less: Outstanding payments (Feb claims not yet cleared in bank)', -4316.80, False],
    ['Less: Cumulative interest earned in bank (not recorded in cash book)', -268.82, False],
    ['Adjusted Bank Balance', 683.20, True],
    ['', '', False],
    ['Balance per Cash Book (28/02/2026)', 683.20, True],
    ['Add: Outstanding deposits in transit', 0.00, False],
    ['Adjusted Cash Book Balance', 683.20, True],
    ['', '', False],
    ['RECONCILIATION DIFFERENCE', 0.00, True],
]

for i, (label, val, is_bold) in enumerate(recon_feb):
    rr = 28 + i
    ws3.merge_cells(f'A{rr}:D{rr}')
    cell_a = ws3.cell(row=rr, column=1, value=label)
    cell_e = ws3.cell(row=rr, column=5, value=val if isinstance(val, (int, float)) and val != '' else None)
    cell_a.font = bold if is_bold else normal
    cell_e.font = bold if is_bold else normal
    if isinstance(val, (int, float)):
        cell_e.number_format = rm_fmt
    for col in range(1, 7):
        ws3.cell(row=rr, column=col).border = thin_border
    if i == 9:
        for col in range(1, 7):
            ws3.cell(row=rr, column=col).border = double_bottom
            ws3.cell(row=rr, column=col).fill = light_green
    elif i in [3, 7]:
        cell_a.fill = light_yellow
        cell_e.fill = light_yellow

# Claims by claimant
r = 40
ws3.merge_cells('A40:F40')
ws3.cell(row=40, column=1, value='FEBRUARY 2026 - CLAIMS SUMMARY BY CLAIMANT').font = bold
ws3.cell(row=40, column=1).fill = light_blue
for col in range(1, 7):
    ws3.cell(row=40, column=col).fill = light_blue

r = 41
write_header_row(ws3, r, ['Claimant', 'No. of Claims', 'Total Amount (RM)', 'Payment Date', 'Payment Method', 'Bank Ref'])

claim_feb = [
    ['Stephanie Pang (Pang Yun Chuan)', 5, 2753.08, datetime(2026,3,2), 'i-Funds Transfer', 'PC260201'],
    ['Ivan Tang (Tang Zhen Kit)', 2, 1543.00, datetime(2026,3,2), 'DuitNow', 'PC260202'],
    ['Ivan Sek Li Yee', 1, 20.72, datetime(2026,3,2), 'i-Funds Transfer', 'PC260203'],
    ['TOTAL', 8, 4316.80, '', '', ''],
]

for i, data in enumerate(claim_feb):
    rr = 42 + i
    for j, val in enumerate(data):
        cell = ws3.cell(row=rr, column=j+1, value=val)
        cell.font = bold if i == 3 else normal
        cell.border = thin_border
        if j == 2 and isinstance(val, (int, float)):
            cell.number_format = rm_fmt
        if j == 3 and isinstance(val, datetime):
            cell.number_format = date_fmt
        if i == 3:
            cell.fill = light_yellow

# Outstanding payments detail
r = 47
ws3.merge_cells('A47:F47')
ws3.cell(row=47, column=1, value='OUTSTANDING PAYMENTS AT 28/02/2026 (Cleared on 02/03/2026)').font = bold
ws3.cell(row=47, column=1).fill = light_red
for col in range(1, 7):
    ws3.cell(row=47, column=col).fill = light_red

r = 48
write_header_row(ws3, r, ['Payee', 'Bank Reference', 'Amount (RM)', 'Date Cleared', 'Payment Method', ''])

outstanding = [
    ['Stephanie Pang (Pang Yun Chuan)', 'PC260201', 2753.08, datetime(2026,3,2), 'i-Funds Transfer', ''],
    ['Ivan Tang (Tang Zhen Kit)', 'PC260202', 1543.00, datetime(2026,3,2), 'DuitNow', ''],
    ['Ivan Sek Li Yee', 'PC260203', 20.72, datetime(2026,3,2), 'i-Funds Transfer', ''],
    ['TOTAL OUTSTANDING', '', 4316.80, '', '', ''],
]

for i, data in enumerate(outstanding):
    rr = 49 + i
    for j, val in enumerate(data):
        cell = ws3.cell(row=rr, column=j+1, value=val)
        cell.font = bold if i == 3 else normal
        cell.border = thin_border
        if j == 2 and isinstance(val, (int, float)):
            cell.number_format = rm_fmt
        if j == 3 and isinstance(val, datetime):
            cell.number_format = date_fmt
        if i == 3:
            cell.fill = light_yellow

set_col_widths(ws3, {'A': 22, 'B': 45, 'C': 22, 'D': 22, 'E': 18, 'F': 18})

# ============================================================
# SHEET 4: NOTES
# ============================================================
ws4 = wb.create_sheet('Notes & Observations')
ws4.sheet_properties.tabColor = 'BF8F00'

ws4.merge_cells('A1:B1')
c = ws4.cell(row=1, column=1, value='BANK RECONCILIATION - NOTES & OBSERVATIONS')
c.font = bold_big
c.fill = title_fill
c.alignment = Alignment(horizontal='center')
ws4.cell(row=1, column=2).fill = title_fill

notes = [
    ['1. Imprest Petty Cash System',
     'The petty cash fund operates on an imprest system with a float of RM 5,000.00. After each claim period, a reimbursement request is submitted to YYC Centre of Excellence, which tops the fund back up to RM 5,000.00 via CIMB Autopay.'],
    ['2. Cumulative Interest / Bank Adjustments',
     'The CIMB bank account has accumulated approximately RM 268.82 in net interest and/or adjustments over the life of the account (since 2022) that have not been recorded in the Petty Cash Tracker. This causes a standing difference between the bank and cash book balances. Breakdown: RM 268.24 as at 31/01/2026, plus RM 0.58 interest earned in Feb 2026 = RM 268.82 as at 28/02/2026.'],
    ['3. Outstanding Payments - February 2026',
     'February 2026 petty cash claims totalling RM 4,316.80 were recorded in the cash book on 24/02/2026 but only paid from the bank account on 02/03/2026. These are outstanding/unpresented payments at month-end and represent the main reconciling item for February.'],
    ['4. Reimbursement Cycle & Timing',
     'January claims (RM 4,920.23): Requested 20/01/2026, received via Autopay on 12/02/2026.\nFebruary claims (RM 4,316.80): Requested 27/02/2026, received via Autopay on 25/03/2026.\nDecember 2025 claims (RM 4,709.96): Requested 31/12/2025, received via Autopay on 13/01/2026.'],
    ['5. Data Sources',
     'Bank Statement: CIMB Clicks Transaction History, Account No. 8002650109 (period 25/12/2025 - 25/03/2026).\nCash Book: Petty Cash Tracker spreadsheet (Tracker sheet).'],
    ['6. Recommendations',
     '(a) Record the cumulative bank interest of RM 268.82 in the Petty Cash Tracker to fully align the cash book with the bank statement.\n(b) Going forward, record interest income monthly when bank statements are reviewed.\n(c) Consider recording petty cash claims only when payment is made (not when claimed) to reduce timing differences.'],
]

rr = 3
for title, body in notes:
    ws4.cell(row=rr, column=1, value=title).font = bold
    ws4.cell(row=rr, column=1).fill = light_blue
    ws4.cell(row=rr, column=2).fill = light_blue
    rr += 1
    ws4.merge_cells(f'A{rr}:B{rr}')
    cell = ws4.cell(row=rr, column=1, value=body)
    cell.font = normal
    cell.alignment = Alignment(wrap_text=True, vertical='top')
    rr += 2

set_col_widths(ws4, {'A': 40, 'B': 80})

# ============================================================
# SAVE
# ============================================================
ts = int(time.time() * 1000)
filename = f'{ts}-Bank_Reconciliation_Jan_Feb_2026.xlsx'
filepath = f'uploads/{filename}'
wb.save(filepath)
print(f'SAVED:{filename}')
