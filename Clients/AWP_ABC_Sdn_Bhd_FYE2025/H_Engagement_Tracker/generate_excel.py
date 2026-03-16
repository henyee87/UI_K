"""
Generate H1_PBC_Checklist.xlsx and H2_Query_Log.xlsx for ABC Sdn. Bhd. FYE 31 May 2025.
"""
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))

HEADER_FILL = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
HEADER_FONT = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
BODY_FONT = Font(name="Calibri", size=11)
THIN_BORDER = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin"),
)

# Conditional formatting fills
RED_FILL = PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid")
RED_FONT = Font(color="9C0006")
ORANGE_FILL = PatternFill(start_color="FFE0B2", end_color="FFE0B2", fill_type="solid")
ORANGE_FONT = Font(color="E65100")
GREEN_FILL = PatternFill(start_color="C6EFCE", end_color="C6EFCE", fill_type="solid")
GREEN_FONT = Font(color="006100")


def style_header(ws, num_cols):
    for col in range(1, num_cols + 1):
        cell = ws.cell(row=1, column=col)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = THIN_BORDER


def style_body(ws, num_rows, num_cols):
    for row in range(2, num_rows + 1):
        for col in range(1, num_cols + 1):
            cell = ws.cell(row=row, column=col)
            cell.font = BODY_FONT
            cell.border = THIN_BORDER
            cell.alignment = Alignment(vertical="top", wrap_text=True)


def generate_pbc():
    wb = Workbook()
    ws = wb.active
    ws.title = "PBC Checklist"

    headers = ["#", "Document", "Category", "Working Paper Ref", "Status", "Date Received", "Notes"]
    ws.append(headers)

    items = [
        # Statutory Documents
        (1, "Certificate of Incorporation", "Statutory Documents", "A3, A7", "Not Received", "", ""),
        (2, "Constitution / Memorandum & Articles of Association", "Statutory Documents", "A3, A7", "Not Received", "", ""),
        (3, "Form 24/49 (Current Directors & Shareholders)", "Statutory Documents", "A3, D1, F3", "Not Received", "", ""),
        (4, "Board Resolutions (FYE 2025)", "Statutory Documents", "A3, F3", "Not Received", "", ""),
        (5, "Minutes of AGM/EGM", "Statutory Documents", "A3, D1, F2", "Not Received", "", ""),
        (6, "SSM Company Profile (Latest)", "Statutory Documents", "A3, F3", "Not Received", "", ""),
        (7, "Business Licenses (if applicable)", "Statutory Documents", "A3, A7", "Not Received", "", ""),
        # Financial Records
        (8, "Trial Balance as at 31.05.2025", "Financial Records", "ALL WPs", "Received", "", ""),
        (9, "General Ledger for FYE 31.05.2025", "Financial Records", "ALL WPs", "Received", "", ""),
        (10, "Bank Statements - RHB (Full Year Jun 2024 - May 2025 + Jun 2025 post-YE)", "Financial Records", "C9, F2", "Not Received", "", ""),
        (11, "Bank Reconciliation as at 31.05.2025", "Financial Records", "C9", "Not Received", "", ""),
        (12, "Fixed Asset Register", "Financial Records", "C1", "Not Received", "", ""),
        (13, "Creditor Aging Report as at 31.05.2025", "Financial Records", "C6, D8", "Received", "", ""),
        (14, "Payroll Records / EA Forms", "Financial Records", "E4, D8", "Not Received", "", ""),
        # Supporting Documents
        (15, "Sale & Purchase Agreement - Property No.1 Jalan Eko Botani 2/12", "Supporting Documents", "C1", "Not Received", "", ""),
        (16, "Title Deed / Grant for Property", "Supporting Documents", "C1", "Not Received", "", ""),
        (17, "Motor Vehicle Registration Card (Toyota Alphard VG7733)", "Supporting Documents", "C1", "Not Received", "", ""),
        (18, "Motor Vehicle Insurance Policy", "Supporting Documents", "C1", 9, "", ""),
        (19, "Rental Agreement - Block C 08-01 Nusa Height", "Supporting Documents", "C4", "Not Received", "", ""),
        (20, "Professional Advisory Agreement - Elegant", "Supporting Documents", "C4", "Not Received", "", ""),
        (21, "Payment Vouchers (sample for substantive testing)", "Supporting Documents", "E4", "Not Received", "", ""),
        # Tax & Compliance
        (22, "Tax Computation (YA 2025)", "Tax & Compliance", "E8", "Not Received", "", ""),
        (23, "CP204 Estimates & Payment Receipts", "Tax & Compliance", "E8", "Not Received", "", ""),
        (24, "EPF Statements (Form A) - monthly", "Tax & Compliance", "E4, D8", "Not Received", "", ""),
        (25, "SOCSO / EIS Statements - monthly", "Tax & Compliance", "E4, D8", "Not Received", "", ""),
        # Confirmations
        (26, "Bank Confirmation - RHB", "Confirmations", "C9", "Not Received", "", "Auditor to send"),
        (27, "Related Party Confirmation - ABC Holding Co., Ltd", "Confirmations", "C5, D5, F3", "Not Received", "", "Auditor to send"),
        (28, "Related Party Confirmation - ABC Related Co Sdn. Bhd.", "Confirmations", "C5, F3", "Not Received", "", "Auditor to send"),
        (29, "Director Confirmation - Tan Leng Zai", "Confirmations", "C5, F3", "Not Received", "", "Auditor to send"),
    ]

    # Fix item 18 status (was accidentally set to 9)
    items[17] = (18, "Motor Vehicle Insurance Policy", "Supporting Documents", "C1", "Not Received", "", "")

    for item in items:
        ws.append(list(item))

    num_cols = len(headers)
    num_rows = len(items) + 1

    style_header(ws, num_cols)
    style_body(ws, num_rows, num_cols)

    # Column widths
    col_widths = [5, 55, 22, 20, 16, 16, 25]
    for i, w in enumerate(col_widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w

    # Status dropdown validation
    dv_status = DataValidation(
        type="list",
        formula1='"Not Received,Received,N/A"',
        allow_blank=True,
    )
    dv_status.error = "Please select a valid status"
    dv_status.errorTitle = "Invalid Status"
    ws.add_data_validation(dv_status)
    dv_status.add(f"E2:E{num_rows}")

    # Auto-filter
    ws.auto_filter.ref = f"A1:{get_column_letter(num_cols)}{num_rows}"

    # Freeze top row
    ws.freeze_panes = "A2"

    path = os.path.join(OUTPUT_DIR, "H1_PBC_Checklist.xlsx")
    wb.save(path)
    print(f"Created: {path}")


def generate_query_log():
    wb = Workbook()
    ws = wb.active
    ws.title = "Query Log"

    headers = [
        "Query #", "Date Raised", "Working Paper Ref", "Query Description",
        "Raised By", "Assigned To", "Priority", "Status", "Response", "Date Resolved"
    ]
    ws.append(headers)

    queries = [
        ("Q-001", "16/03/2026", "C1", "Obtain SPA and title deed for property No.1, Jalan Eko Botani 2/12 to verify ownership and cost", "Auditor", "Client", "High", "Open", "", ""),
        ("Q-002", "16/03/2026", "C1", "Verify land/building split ratio (30/70) - obtain valuation report or SPA breakdown", "Auditor", "Client", "High", "Open", "", ""),
        ("Q-003", "16/03/2026", "C5", "Obtain confirmation of balance from ABC Holding Co., Ltd (RM6,974,388.16 due to company)", "Auditor", "Client", "High", "Open", "", ""),
        ("Q-004", "16/03/2026", "C5", "Obtain confirmation of balance from ABC Related Co Sdn. Bhd. (RM3,914,933 due from)", "Auditor", "Client", "High", "Open", "", ""),
        ("Q-005", "16/03/2026", "C5", "Clarify nature of loan to ABC Related Co (RM3,950,000) - terms, interest rate, repayment schedule", "Auditor", "Client", "High", "Open", "", ""),
        ("Q-006", "16/03/2026", "C5", "Verify Section 228 compliance for director advance (RM25,000 to Tan Leng Zai)", "Auditor", "Client", "Medium", "Open", "", ""),
        ("Q-007", "16/03/2026", "C6", "Clarify nature of DE Creative Art Design debit balance (RM275,699) - advance or overpayment?", "Auditor", "Client", "High", "Open", "", ""),
        ("Q-008", "16/03/2026", "D8", "Confirm whether proposed accruals (RM38,284) from YYC should be booked as adjustments", "Auditor", "Client", "Medium", "Open", "", ""),
        ("Q-009", "16/03/2026", "F1", "Obtain financial support letter from ABC Holding Co., Ltd for going concern assessment", "Auditor", "Client", "High", "Open", "", ""),
        ("Q-010", "16/03/2026", "F1", "Obtain cash flow projections for 12 months from June 2025", "Auditor", "Client", "High", "Open", "", ""),
        ("Q-011", "16/03/2026", "D1", "Obtain latest SSM company profile to verify share capital and shareholders", "Auditor", "Client", "Medium", "Open", "", ""),
        ("Q-012", "16/03/2026", "C9", "Obtain post-YE bank statements (June 2025) for subsequent events review", "Auditor", "Client", "Medium", "Open", "", ""),
        ("Q-013", "16/03/2026", "E4", "Clarify nature of agent fee (RM20,680) and secretarial fee (RM20,985) - obtain invoices", "Auditor", "Client", "Medium", "Open", "", ""),
        ("Q-014", "16/03/2026", "F3", "Obtain directors' declaration on completeness of related party disclosures", "Auditor", "Client", "Medium", "Open", "", ""),
    ]

    for q in queries:
        ws.append(list(q))

    num_cols = len(headers)
    num_rows = len(queries) + 1

    style_header(ws, num_cols)
    style_body(ws, num_rows, num_cols)

    # Column widths
    col_widths = [10, 14, 18, 65, 12, 12, 10, 10, 40, 14]
    for i, w in enumerate(col_widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w

    # Priority dropdown
    dv_priority = DataValidation(type="list", formula1='"High,Medium,Low"', allow_blank=True)
    dv_priority.error = "Select High, Medium, or Low"
    ws.add_data_validation(dv_priority)
    dv_priority.add(f"G2:G{num_rows}")

    # Status dropdown
    dv_status = DataValidation(type="list", formula1='"Open,Pending,Closed"', allow_blank=True)
    dv_status.error = "Select Open, Pending, or Closed"
    ws.add_data_validation(dv_status)
    dv_status.add(f"H2:H{num_rows}")

    # Conditional formatting for Priority (column G)
    priority_col = f"G2:G{num_rows}"
    ws.conditional_formatting.add(priority_col, CellIsRule(
        operator="equal", formula=['"High"'], fill=RED_FILL, font=RED_FONT
    ))
    ws.conditional_formatting.add(priority_col, CellIsRule(
        operator="equal", formula=['"Medium"'], fill=ORANGE_FILL, font=ORANGE_FONT
    ))
    ws.conditional_formatting.add(priority_col, CellIsRule(
        operator="equal", formula=['"Low"'], fill=GREEN_FILL, font=GREEN_FONT
    ))

    # Conditional formatting for Status (column H)
    status_col = f"H2:H{num_rows}"
    ws.conditional_formatting.add(status_col, CellIsRule(
        operator="equal", formula=['"Open"'], fill=RED_FILL, font=RED_FONT
    ))
    ws.conditional_formatting.add(status_col, CellIsRule(
        operator="equal", formula=['"Closed"'], fill=GREEN_FILL, font=GREEN_FONT
    ))

    # Auto-filter
    ws.auto_filter.ref = f"A1:{get_column_letter(num_cols)}{num_rows}"

    # Freeze top row
    ws.freeze_panes = "A2"

    path = os.path.join(OUTPUT_DIR, "H2_Query_Log.xlsx")
    wb.save(path)
    print(f"Created: {path}")


if __name__ == "__main__":
    generate_pbc()
    generate_query_log()
    print("\nDone. Both Excel files generated successfully.")
