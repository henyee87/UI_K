import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
import os

output_dir = os.path.dirname(os.path.abspath(__file__))

# ─── Common Styles ───
header_font = Font(name='Calibri', bold=True, size=11, color='FFFFFF')
header_fill = PatternFill(start_color='2F5496', end_color='2F5496', fill_type='solid')
data_font = Font(name='Calibri', size=10)
wrap_align = Alignment(wrap_text=True, vertical='top')
header_align = Alignment(wrap_text=True, vertical='center', horizontal='center')
thin_border = Border(
    left=Side(style='thin'), right=Side(style='thin'),
    top=Side(style='thin'), bottom=Side(style='thin')
)
cat_fill = PatternFill(start_color='D6E4F0', end_color='D6E4F0', fill_type='solid')
cat_font = Font(name='Calibri', bold=True, size=10)

# ════════════════════════════════════════════════════════════
# H1_PBC_Checklist.xlsx
# ════════════════════════════════════════════════════════════
wb1 = openpyxl.Workbook()
ws1 = wb1.active
ws1.title = "PBC Checklist"

# Title rows
ws1.merge_cells('A1:G1')
ws1['A1'] = 'ABC Sdn. Bhd. — PBC Checklist — FYE 31 May 2025'
ws1['A1'].font = Font(name='Calibri', bold=True, size=14, color='2F5496')
ws1.merge_cells('A2:G2')
ws1['A2'] = 'First Year Statutory Audit | MPERS | Director: Tan Leng Zai'
ws1['A2'].font = Font(name='Calibri', size=10, italic=True)
ws1.row_dimensions[1].height = 25
ws1.row_dimensions[2].height = 18

headers = ['No', 'Document', 'Category', 'W/P Ref', 'Status', 'Date Received', 'Notes']
col_widths = [6, 60, 22, 12, 16, 16, 30]

for col_idx, (h, w) in enumerate(zip(headers, col_widths), 1):
    cell = ws1.cell(row=4, column=col_idx, value=h)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = header_align
    cell.border = thin_border
    ws1.column_dimensions[get_column_letter(col_idx)].width = w

# PBC Data
pbc_data = [
    # Statutory Documents
    ('A. STATUTORY DOCUMENTS', None),
    (1, 'Memorandum & Articles of Association (Constitution)', 'Statutory', 'A7', 'Not Received', '', 'First year — obtain certified copy'),
    (2, 'Certificate of Incorporation (Form 9)', 'Statutory', 'A7', 'Not Received', '', 'SSM registration certificate'),
    (3, 'Form 13 — Change of Registered Office (if any)', 'Statutory', 'A7', 'Not Received', '', 'Confirm current registered address'),
    (4, 'Form 24 — Return of Allotment of Shares', 'Statutory', 'D1', 'Not Received', '', 'Share capital movements'),
    (5, 'Form 49 — Return Giving Particulars of Directors', 'Statutory', 'A7', 'Not Received', '', 'Verify director: Tan Leng Zai'),
    (6, 'Annual Return filed with SSM', 'Statutory', 'A7', 'Not Received', '', 'Latest annual return'),
    (7, 'Business License / Local Authority License', 'Statutory', 'A7', 'Not Received', '', 'If applicable for property holding'),
    (8, 'SSM Company Profile (latest)', 'Statutory', 'A7', 'Not Received', '', 'To verify company particulars'),
    (9, "Board of Directors' Resolutions (for FYE 2025)", 'Statutory', 'A7', 'Not Received', '', 'All BOD resolutions passed during the year'),
    (10, "Shareholders' Resolutions / AGM Minutes", 'Statutory', 'A7', 'Not Received', '', 'Including dividend declarations if any'),
    # Financial Records
    ('B. FINANCIAL RECORDS', None),
    (11, 'Trial Balance as at 31 May 2025', 'Financial Records', 'A3', 'Not Received', '', 'Current year — detailed by account code'),
    (12, 'Trial Balance as at 31 May 2024 (prior year)', 'Financial Records', 'A3', 'Not Received', '', 'First year audit — opening balances'),
    (13, 'General Ledger for FYE 31 May 2025', 'Financial Records', 'B2', 'Not Received', '', 'Full year GL for journal entry testing'),
    (14, 'General Ledger for FYE 31 May 2024 (prior year)', 'Financial Records', 'B2', 'Not Received', '', 'For opening balance verification'),
    (15, 'Management accounts / monthly financial reports', 'Financial Records', 'A3', 'Not Received', '', 'Monthly P&L and balance sheet if available'),
    (16, 'Chart of Accounts', 'Financial Records', 'A3', 'Not Received', '', 'Full list of account codes and descriptions'),
    (17, 'Bank Statements — RHB Bank (Jun 2024 – May 2025)', 'Financial Records', 'C9', 'Not Received', '', 'All months, all accounts'),
    (18, 'Bank Statements — RHB Bank (Jun 2025 – cut-off date)', 'Financial Records', 'F2', 'Not Received', '', 'For subsequent events review'),
    (19, 'Bank Reconciliation as at 31 May 2025', 'Financial Records', 'C9', 'Not Received', '', 'Per bank vs per book reconciliation'),
    (20, 'Fixed Asset Register as at 31 May 2025', 'Financial Records', 'C1', 'Not Received', '', 'Including cost, accum depreciation, NBV'),
    (21, 'Depreciation Schedule for FYE 2025', 'Financial Records', 'C1', 'Not Received', '', 'Rates and methods used'),
    # Supporting Docs - PPE
    ('C. SUPPORTING DOCUMENTS — PPE', None),
    (22, 'Sale & Purchase Agreement (SPA) for property', 'Supporting Docs', 'C1', 'Not Received', '', 'Investment property — verify cost and ownership'),
    (23, 'Property title / Grant / Strata title', 'Supporting Docs', 'C1', 'Not Received', '', 'Verify ownership transfer status'),
    (24, 'Property valuation report (if any)', 'Supporting Docs', 'C1', 'Not Received', '', 'For fair value assessment if applicable'),
    (25, 'Vehicle purchase documents (invoice, registration card)', 'Supporting Docs', 'C1', 'Not Received', '', 'Motor vehicle — verify cost and ownership'),
    (26, 'Vehicle registration card (JPJ)', 'Supporting Docs', 'C1', 'Not Received', '', 'Verify registered owner'),
    (27, 'Hire purchase agreement (if vehicle on HP)', 'Supporting Docs', 'C1', 'Not Received', '', 'Verify if any HP liability exists'),
    (28, 'Insurance policies — property', 'Supporting Docs', 'C1', 'Not Received', '', 'Fire, burglary, public liability'),
    (29, 'Insurance policies — motor vehicle', 'Supporting Docs', 'C1', 'Not Received', '', 'Comprehensive / third party'),
    (30, 'Rental / tenancy agreements', 'Supporting Docs', 'E1', 'Not Received', '', 'If property is rented out — revenue recognition'),
    # Supporting Docs - Other
    ('D. SUPPORTING DOCUMENTS — OTHER', None),
    (31, 'Deposit payment receipts / agreements', 'Supporting Docs', 'C6', 'Not Received', '', 'Deposits and prepayments — nature and recoverability'),
    (32, 'Supporting documents for other receivables', 'Supporting Docs', 'C7', 'Not Received', '', 'Nature, recoverability of RM 269,699'),
    (33, 'Intercompany invoices / agreements with ABC Holding Co, Ltd', 'Supporting Docs', 'C8/D10', 'Not Received', '', 'Terms, nature, and balances'),
    (34, 'Intercompany invoices / agreements with ABC Related Co Sdn. Bhd.', 'Supporting Docs', 'C8/D10', 'Not Received', '', 'Terms, nature, and balances'),
    (35, "Director's advance / loan documentation", 'Supporting Docs', 'C8/D9', 'Not Received', '', 'Tan Leng Zai — S228 compliance'),
    (36, 'Agent fee invoices / agreements', 'Supporting Docs', 'E4', 'Not Received', '', 'Verify nature and business purpose'),
    (37, 'Design fee invoices / agreements', 'Supporting Docs', 'E4', 'Not Received', '', 'Verify nature — capitalize vs expense'),
    (38, 'Secretarial fee invoices (Themis Corporate Secretary PLT)', 'Supporting Docs', 'E4', 'Not Received', '', 'Verify amount and period'),
    (39, 'Other expense invoices > materiality threshold', 'Supporting Docs', 'E4', 'Not Received', '', 'For substantive testing'),
    # Tax & Compliance
    ('E. TAX & COMPLIANCE', None),
    (40, 'Tax computation for YA 2025', 'Tax & Compliance', 'C10', 'Not Received', '', 'From YYC Management Services Sdn Bhd'),
    (41, 'Capital allowance schedule', 'Tax & Compliance', 'C10', 'Not Received', '', 'PPE qualifying expenditure'),
    (42, 'Form CP204 — Tax estimate for YA 2025', 'Tax & Compliance', 'C10', 'Not Received', '', 'Monthly instalment schedule'),
    (43, 'Form CP204 payment receipts', 'Tax & Compliance', 'C10', 'Not Received', '', 'Verify payments made'),
    (44, 'Prior year tax return (Form C) — YA 2024', 'Tax & Compliance', 'C10', 'Not Received', '', 'First year — verify opening tax position'),
    (45, 'Tax assessment notices / correspondence with IRB', 'Tax & Compliance', 'C10', 'Not Received', '', 'Any pending queries or assessments'),
    (46, 'SST registration status / exemption', 'Tax & Compliance', 'E1', 'Not Received', '', 'Confirm SST applicability'),
    (47, 'EA Forms for all 13 employees', 'Tax & Compliance', 'E4', 'Not Received', '', 'Verify payroll accuracy'),
    # Payroll
    ('F. PAYROLL & EMPLOYEE RECORDS', None),
    (48, 'Payroll records / payroll summary (Jun 2024 – May 2025)', 'Payroll', 'E4', 'Not Received', '', 'Monthly payroll for 13 employees'),
    (49, 'Employment contracts / letters of appointment', 'Payroll', 'E4', 'Not Received', '', 'For all 13 employees'),
    (50, 'EPF remittance statements (Jun 2024 – May 2025)', 'Payroll', 'E4', 'Not Received', '', 'Monthly contributions — all employees'),
    (51, 'SOCSO remittance statements (Jun 2024 – May 2025)', 'Payroll', 'E4', 'Not Received', '', 'Monthly contributions — all employees'),
    (52, 'EIS remittance statements (Jun 2024 – May 2025)', 'Payroll', 'E4', 'Not Received', '', 'Employment Insurance System'),
    (53, 'PCB (MTD) remittance statements (Jun 2024 – May 2025)', 'Payroll', 'E4', 'Not Received', '', 'Monthly tax deduction'),
    (54, 'List of employees without EPF/SOCSO registration', 'Payroll', 'E4', 'Not Received', '', 'Explain basis for non-registration'),
    # Confirmations
    ('G. CONFIRMATIONS', None),
    (55, 'Bank confirmation letter — RHB Bank', 'Confirmations', 'C9', 'Not Received', '', 'Balances, facilities, guarantees, signatories'),
    (56, 'Related party confirmation — ABC Holding Co, Ltd', 'Confirmations', 'C8/D10', 'Not Received', '', 'Balance, terms, nature of transactions'),
    (57, 'Related party confirmation — ABC Related Co Sdn. Bhd.', 'Confirmations', 'C8/D10', 'Not Received', '', 'Balance, terms, nature of transactions'),
    (58, "Director's confirmation — Tan Leng Zai", 'Confirmations', 'D9', 'Not Received', '', 'Advances, remuneration, benefits, RPT'),
    (59, 'Legal confirmation letter', 'Confirmations', 'F2', 'Not Received', '', 'Litigation, claims, contingencies'),
    (60, 'Letter of financial support from ABC Holding Co, Ltd', 'Confirmations', 'F1', 'Not Received', '', 'Going concern — if required'),
]

row = 5
for item in pbc_data:
    if item[1] is None:
        # Category header row
        ws1.merge_cells(start_row=row, start_column=1, end_row=row, end_column=7)
        cell = ws1.cell(row=row, column=1, value=item[0])
        cell.font = cat_font
        cell.fill = cat_fill
        cell.border = thin_border
        for c in range(2, 8):
            ws1.cell(row=row, column=c).fill = cat_fill
            ws1.cell(row=row, column=c).border = thin_border
    else:
        for col_idx, val in enumerate(item, 1):
            cell = ws1.cell(row=row, column=col_idx, value=val)
            cell.font = data_font
            cell.alignment = wrap_align
            cell.border = thin_border
    row += 1

# Status dropdown validation
status_dv = DataValidation(type='list', formula1='"Not Received,Received,N/A"', allow_blank=True)
status_dv.error = 'Please select: Not Received, Received, or N/A'
status_dv.errorTitle = 'Invalid Status'
ws1.add_data_validation(status_dv)
status_dv.add(f'E5:E{row-1}')

# Auto-filter
ws1.auto_filter.ref = f'A4:G{row-1}'

# Freeze panes
ws1.freeze_panes = 'A5'

# Print setup
ws1.sheet_properties.pageSetUpPr = openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True)

pbc_path = os.path.join(output_dir, 'H1_PBC_Checklist.xlsx')
wb1.save(pbc_path)
print(f"Created: {pbc_path}")


# ════════════════════════════════════════════════════════════
# H2_Query_Log.xlsx
# ════════════════════════════════════════════════════════════
wb2 = openpyxl.Workbook()
ws2 = wb2.active
ws2.title = "Query Log"

# Title
ws2.merge_cells('A1:J1')
ws2['A1'] = 'ABC Sdn. Bhd. — Audit Query Log — FYE 31 May 2025'
ws2['A1'].font = Font(name='Calibri', bold=True, size=14, color='2F5496')
ws2.merge_cells('A2:J2')
ws2['A2'] = 'First Year Statutory Audit | MPERS | All queries must be resolved before audit report signing'
ws2['A2'].font = Font(name='Calibri', size=10, italic=True)
ws2.row_dimensions[1].height = 25
ws2.row_dimensions[2].height = 18

q_headers = ['Query #', 'Date Raised', 'W/P Ref', 'Query Description', 'Raised By', 'Assigned To', 'Priority', 'Status', 'Response', 'Date Resolved']
q_widths = [10, 14, 10, 60, 14, 14, 12, 12, 40, 14]

for col_idx, (h, w) in enumerate(zip(q_headers, q_widths), 1):
    cell = ws2.cell(row=4, column=col_idx, value=h)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = header_align
    cell.border = thin_border
    ws2.column_dimensions[get_column_letter(col_idx)].width = w

query_data = [
    ('Q-001', '', 'F1', 'Going Concern — Letter of Financial Support: Provide letter from ABC Holding Co, Ltd confirming continued financial backing for at least 12 months from audit report date (ISA 570).', '[Auditor]', 'Client', 'High', 'Open', '', ''),
    ('Q-002', '', 'C8/D10', 'Related Party Transactions — Intercompany Terms: Provide documentation of terms for all intercompany balances with ABC Holding Co, Ltd and ABC Related Co Sdn. Bhd. Confirm interest-bearing, secured, settlement timeline (ISA 550).', '[Auditor]', 'Client', 'High', 'Open', '', ''),
    ('Q-003', '', 'D9', "Director's Advance — S228 Compliance: Provide documentation for amount owing by/to director Tan Leng Zai demonstrating compliance with S228 Companies Act 2016. If salary advance/expense reimbursement, provide supporting docs.", '[Auditor]', 'Client', 'High', 'Open', '', ''),
    ('Q-004', '', 'C1', 'PPE — Property Title Transfer Status: Confirm status of property title transfer. Provide SPA, stamp duty payment evidence, and confirm whether title transferred to ABC Sdn. Bhd.', '[Auditor]', 'Client', 'High', 'Open', '', ''),
    ('Q-005', '', 'C1', 'PPE — Vehicle Registration: Provide JPJ registration card for motor vehicle. Confirm vehicle registered under ABC Sdn. Bhd.', '[Auditor]', 'Client', 'Medium', 'Open', '', ''),
    ('Q-006', '', 'C9', 'Bank — Mandate Signatories: Confirm authorized bank signatories for all RHB Bank accounts. Provide latest bank mandate / board resolution.', '[Auditor]', 'Client', 'Medium', 'Open', '', ''),
    ('Q-007', '', 'C7', 'Other Receivables — Nature and Recoverability: Provide breakdown of other receivables RM 269,699 by nature and supporting documentation. Confirm recoverability and expected collection timeline.', '[Auditor]', 'Client', 'High', 'Open', '', ''),
    ('Q-008', '', 'E4', 'Payroll — Employees Without EPF/SOCSO: Provide list of employees without EPF/SOCSO, basis for non-registration, and evidence of exemption applications. Potential penalties under EPF Act 1991 and SOCSO Act 1969.', '[Auditor]', 'Client', 'High', 'Open', '', ''),
    ('Q-009', '', 'E4', 'Administrative Expenses — Agent Fee: Provide agreement/engagement letter and invoices for agent fees. Confirm nature of services, identity of agent, and whether agent is a related party.', '[Auditor]', 'Client', 'Medium', 'Open', '', ''),
    ('Q-010', '', 'E4', 'Administrative Expenses — Design Fee: Provide invoices for design fees. Confirm nature — if related to property improvement, assess capitalization vs expense treatment.', '[Auditor]', 'Client', 'Medium', 'Open', '', ''),
    ('Q-011', '', 'E4', 'Administrative Expenses — Secretarial Fee: Provide engagement letter and invoices from Themis Corporate Secretary PLT. Confirm fee covers current financial year (cut-off).', '[Auditor]', 'Client', 'Low', 'Open', '', ''),
    ('Q-012', '', 'D7/D8', 'Accruals — Completeness: Confirm completeness of accruals at 31 May 2025 — audit fee, tax agent fee (YYC), secretarial fee, utility accruals, other known unbilled expenses.', '[Auditor]', 'Client', 'Medium', 'Open', '', ''),
    ('Q-013', '', 'C10', 'Tax — Tax Computation and Capital Allowance: Provide YA 2025 tax computation from YYC Management Services Sdn Bhd including chargeable income computation, capital allowance schedule, and tax adjustments.', '[Auditor]', 'Client', 'High', 'Open', '', ''),
    ('Q-014', '', 'A3', 'Opening Balances — First Year Audit: Provide prior year TB (FYE 31 May 2024) and supporting docs for all material opening balances. Arrange predecessor auditor access per ISA 510 if applicable.', '[Auditor]', 'Client', 'High', 'Open', '', ''),
    ('Q-015', '', 'F2', 'Subsequent Events — Post Year-End: Provide details of significant events between 1 Jun 2025 and audit report date — new borrowings, asset disposals, legal claims, shareholding/directorship changes, going concern issues.', '[Auditor]', 'Client', 'Medium', 'Open', '', ''),
]

# Priority color coding
priority_colors = {
    'High': PatternFill(start_color='FCE4E4', end_color='FCE4E4', fill_type='solid'),
    'Medium': PatternFill(start_color='FFF2CC', end_color='FFF2CC', fill_type='solid'),
    'Low': PatternFill(start_color='E2EFDA', end_color='E2EFDA', fill_type='solid'),
}

for i, q in enumerate(query_data):
    r = 5 + i
    for col_idx, val in enumerate(q, 1):
        cell = ws2.cell(row=r, column=col_idx, value=val)
        cell.font = data_font
        cell.alignment = wrap_align
        cell.border = thin_border
    # Color the priority cell
    priority = q[6]
    if priority in priority_colors:
        ws2.cell(row=r, column=7).fill = priority_colors[priority]

last_row = 5 + len(query_data) - 1

# Priority dropdown
priority_dv = DataValidation(type='list', formula1='"High,Medium,Low"', allow_blank=True)
priority_dv.error = 'Please select: High, Medium, or Low'
ws2.add_data_validation(priority_dv)
priority_dv.add(f'G5:G{last_row}')

# Status dropdown
status_dv2 = DataValidation(type='list', formula1='"Open,Pending,Closed"', allow_blank=True)
status_dv2.error = 'Please select: Open, Pending, or Closed'
ws2.add_data_validation(status_dv2)
status_dv2.add(f'H5:H{last_row}')

# Auto-filter
ws2.auto_filter.ref = f'A4:J{last_row}'

# Freeze panes
ws2.freeze_panes = 'A5'

query_path = os.path.join(output_dir, 'H2_Query_Log.xlsx')
wb2.save(query_path)
print(f"Created: {query_path}")

print("\nDone — both Excel files generated successfully.")
