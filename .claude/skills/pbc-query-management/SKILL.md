---
name: pbc-query-management
description: Manage PBC checklists and audit query tracking for Malaysian statutory audits. Use when the user requests /pbc or /query, asks about outstanding documents, PBC status, audit queries, or needs to generate, update, or track PBC items and client queries.
user-invocable: true
argument-hint: "[action]"
---

# PBC & Query Management

## Query Tracking Template

```
OUTSTANDING QUERIES LIST
Client: [Name]
Year End: [Date]
As at: [Current Date]

| No | W/P Ref | Query Description | Raised By | Date Raised | Client Response | Status | Resolution Date |
|----|---------|-------------------|-----------|-------------|-----------------|--------|-----------------|
| 1  | C1.3    | [Description]     | [Name]    | [Date]      | [Response]      | Open   |                 |
```

## Formal PBC Request Letter

When generating the H1 PBC Checklist, the formal PBC request letter (T2) is available via `/templates T2`. The T2 template auto-populates the document list from H1 and provides a ready-to-sign letter addressed to the directors requesting all PBC items with a specified deadline.

---

## PBC Checklist Categories

### Statutory Documents
| No | Document | Required |
|----|----------|----------|
| 1 | Certificate of Incorporation | Yes |
| 2 | Constitution/M&A | Yes |
| 3 | Form 24/49 (Current) | Yes |
| 4 | Board Resolutions | Yes |
| 5 | Minutes of AGM/EGM | Yes |
| 6 | SSM Company Profile | Yes |
| 7 | Business Licenses | If applicable |

### Financial Records
| No | Document | Required |
|----|----------|----------|
| 1 | Trial Balance | Yes |
| 2 | General Ledger | Yes |
| 3 | Bank Statements (Full Year) | Yes |
| 4 | Bank Reconciliations | Yes |
| 5 | Fixed Asset Register | Yes |
| 6 | Debtor Listing/Aging | Yes |
| 7 | Creditor Listing/Aging | Yes |
| 8 | Inventory Listing | If applicable |
| 9 | Intercompany Reconciliations | If applicable |

### Supporting Documents
| No | Document | Required |
|----|----------|----------|
| 1 | Sales Invoices (sample) | Yes |
| 2 | Purchase Invoices (sample) | Yes |
| 3 | Payment Vouchers (sample) | Yes |
| 4 | Payroll Records | Yes |
| 5 | Contracts & Agreements | If applicable |
| 6 | Title Deeds/Grant | If applicable |

### Tax & Compliance
| No | Document | Required |
|----|----------|----------|
| 1 | Tax Computation | Yes |
| 2 | CP204 Estimates & Receipts | Yes |
| 3 | Form C (prior year) | Yes |
| 4 | EPF Statements (Form A) | Yes |
| 5 | SOCSO/EIS Statements | Yes |
| 6 | SST Returns | If applicable |

### Confirmations
| No | Document | Required |
|----|----------|----------|
| 1 | Bank Confirmation | Auditor to send |
| 2 | Debtor Confirmations | Sampling |
| 3 | Creditor Confirmations | Sampling |
| 4 | Related Party Confirmations | Yes |
| 5 | Lawyer's Confirmation | If applicable |

## Query Management Workflow

1. **Raise** - Document query with W/P reference, description, date
2. **Track** - Update status (Open/Pending/Closed)
3. **Follow up** - Set deadlines, escalate unresolved items
4. **Resolve** - Record client response, close with resolution date
5. **Summarize** - Include in completion memo for unresolved items

---

## PBC-to-Working Paper Mapping (ISA Traceability)

### Enhanced PBC Checklist Format

Every PBC item MUST include a "Required for WP Ref" column linking it to the working paper that needs it:

### Statutory Documents
| No | Document | Required | Required for WP Ref | Status | Date Received |
|----|----------|----------|-------------------|--------|--------------|
| 1 | Certificate of Incorporation | Yes | A3, A7 | | |
| 2 | Constitution/M&A | Yes | A3, A7 | | |
| 3 | Form 24/49 (Current) | Yes | A3, D1, F3 | | |
| 4 | Board Resolutions | Yes | A3, D9, F3 | | |
| 5 | Minutes of AGM/EGM | Yes | A3, D1, D2, F2 | | |
| 6 | SSM Company Profile | Yes | A3, F3 | | |
| 7 | Business Licenses | If applicable | A3, A7 | | |

### Financial Records
| No | Document | Required | Required for WP Ref | Status | Date Received |
|----|----------|----------|-------------------|--------|--------------|
| 1 | Trial Balance | Yes | ALL WPs | | |
| 2 | General Ledger | Yes | ALL WPs | | |
| 3 | Bank Statements (Full Year + Jan post-YE) | Yes | C9, F2 | | |
| 4 | Bank Reconciliations | Yes | C9 | | |
| 5 | Fixed Asset Register | Yes | C1 | | |
| 6 | Debtor Listing/Aging | Yes | C6 | | |
| 7 | Creditor Listing/Aging | Yes | D7 | | |
| 8 | Inventory Listing | If applicable | C5 | | |
| 9 | Intercompany Reconciliations | If applicable | C8, D10, F3 | | |

### Supporting Documents
| No | Document | Required | Required for WP Ref | Status | Date Received |
|----|----------|----------|-------------------|--------|--------------|
| 1 | Sales Invoices (sample) | Yes | E1 | | |
| 2 | Purchase Invoices (sample) | Yes | E2, E4 | | |
| 3 | Payment Vouchers (sample) | Yes | E4, D7 | | |
| 4 | Payroll Records | Yes | E4, D8 | | |
| 5 | Contracts & Agreements | If applicable | C6, D5, D6, E1 | | |
| 6 | Title Deeds/Grant | If applicable | C1, C2 | | |

### Tax & Compliance
| No | Document | Required | Required for WP Ref | Status | Date Received |
|----|----------|----------|-------------------|--------|--------------|
| 1 | Tax Computation (CY) | Yes | E8, D11, D12 | | |
| 2 | CP204 Estimates & Receipts | Yes | D11, E8 | | |
| 3 | Form C (prior year) | Yes | E8, D11 | | |
| 4 | EPF Statements (Form A) | Yes | E4, D8 | | |
| 5 | SOCSO/EIS Statements | Yes | E4, D8 | | |
| 6 | SST Returns | If applicable | D7, E2 | | |

### Confirmations
| No | Document | Required | Required for WP Ref | Status | Date Received |
|----|----------|----------|-------------------|--------|--------------|
| 1 | Bank Confirmation | Auditor to send | C9 | | |
| 2 | Debtor Confirmations | Material balances | C6 | | |
| 3 | Creditor Confirmations | Material balances | D7 | | |
| 4 | Related Party Confirmations | Yes | D9, D10, F3 | | |
| 5 | Lawyer's Confirmation | If litigation exists | F4 | | |

---

## Going Concern PBC Items

The following PBC items are MANDATORY when going concern indicators are identified:

| No | Document | Priority | Required for WP Ref | Purpose |
|----|----------|----------|-------------------|---------|
| 1 | **Director's Written Support Letter** | CRITICAL | F1, F7 | Written undertaking to continue financial support and not demand repayment |
| 2 | **Cash Flow Projections** | HIGH | F1 | Management's forward-looking cash flow forecast (minimum 12 months) |
| 3 | **Post-YE Bank Statements** | HIGH | F1, F2, C9 | Verify post-YE cash position and activity |
| 4 | **Post-YE Management Accounts** | HIGH | F1, F2 | Subsequent financial performance data |
| 5 | **Business Plan / Strategy Document** | MEDIUM | F1, A3 | Management's plans for the business |
| 6 | **Loan/Facility Correspondence** | MEDIUM | F1, D5 | Status of borrowing facilities, covenant compliance |
| 7 | **Director's Personal Financial Statement** | MEDIUM | F1 | Evidence of director's ability to provide financial support |
| 8 | **Minutes Post-YE** | MEDIUM | F1, F2 | Board discussions on going concern |

---

## PBC Follow-Up and Escalation Framework

### Escalation Timeline

| Day | Action | Responsible | Documentation |
|-----|--------|-------------|---------------|
| **Day 0** | PBC request sent to client | Audit team | PBC request letter with deadline |
| **Day 7** | First follow-up (email/call) | Audit team | Follow-up email documented |
| **Day 14** | Second follow-up + escalate to engagement partner | Audit manager | Escalation email to partner |
| **Day 21** | Formal letter to client directors | Engagement partner | Written notice of outstanding items |
| **Day 28+** | Assess scope limitation impact | Engagement partner | Document in F8 and impact on report |

### Impact Assessment for Outstanding PBC

When PBC items remain outstanding at completion stage, document:

| Outstanding Item | WP Affected | Can Alternative Procedures Be Performed? | Impact on Conclusion | Impact on Audit Report |
|-----------------|------------|----------------------------------------|---------------------|----------------------|
| [PBC item] | [WP ref] | [Yes — describe / No] | [Can conclude / Cannot conclude] | [None / Scope limitation / Qualified / Disclaimer] |

### Scope Limitation Decision Framework

| Scenario | Response |
|----------|---------|
| PBC item received late but before completion | Complete procedures; no report impact |
| PBC item not received; alternative procedures successful | Document alternative procedures; no report impact |
| PBC item not received; alternatives insufficient; immaterial | Document limitation; no report modification |
| PBC item not received; alternatives insufficient; material but not pervasive | Qualified opinion (scope limitation) |
| PBC item not received; alternatives insufficient; material and pervasive | Disclaimer of opinion |

---

## Excel (.xlsx) Generation — MANDATORY Dual Output

Every engagement MUST produce BOTH markdown (.md) for the HTML viewer AND Excel (.xlsx) for client/team sharing. Use Python with openpyxl.

### H1_PBC_Checklist.xlsx

Generate using openpyxl with the following structure:

```python
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

wb = openpyxl.Workbook()
ws = wb.active
ws.title = "PBC Checklist"

# Headers
headers = ["#", "Document", "Category", "Working Paper Ref", "Status", "Date Received", "Notes"]
header_fill = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")

for col, header in enumerate(headers, 1):
    cell = ws.cell(row=1, column=col, value=header)
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

# Status dropdown validation
status_validation = DataValidation(
    type="list",
    formula1='"Not Received,Received,N/A"',
    allow_blank=True
)
status_validation.error = "Please select: Not Received, Received, or N/A"
ws.add_data_validation(status_validation)
# Apply to Status column (E2:E200)
status_validation.add("E2:E200")

# Populate rows from PBC checklist categories above
# Each row: [item_no, document_name, category, wp_ref, "Not Received", "", ""]

# Column widths
ws.column_dimensions["A"].width = 5
ws.column_dimensions["B"].width = 40
ws.column_dimensions["C"].width = 20
ws.column_dimensions["D"].width = 20
ws.column_dimensions["E"].width = 15
ws.column_dimensions["F"].width = 15
ws.column_dimensions["G"].width = 30

# Auto-filter
ws.auto_filter.ref = f"A1:G{ws.max_row}"

wb.save("H_Engagement_Tracker/H1_PBC_Checklist.xlsx")
```

**Categories to populate:** Statutory Documents, Financial Records, Supporting Documents, Tax & Compliance, Confirmations (from tables above). Skip items where the related WP area has zero balance in master_data.json.

### H2_Query_Log.xlsx

```python
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Query Log"

headers = ["Query #", "Date Raised", "Working Paper Ref", "Query Description",
           "Raised By", "Assigned To", "Priority", "Status", "Response", "Date Resolved"]

# Same header styling as H1

# Priority dropdown: High / Medium / Low
priority_validation = DataValidation(
    type="list",
    formula1='"High,Medium,Low"',
    allow_blank=True
)
ws.add_data_validation(priority_validation)
priority_validation.add("G2:G200")

# Status dropdown: Open / Pending / Closed
status_validation = DataValidation(
    type="list",
    formula1='"Open,Pending,Closed"',
    allow_blank=True
)
ws.add_data_validation(status_validation)
status_validation.add("H2:H200")

# Conditional formatting for Priority
from openpyxl.formatting.rule import CellIsRule
ws.conditional_formatting.add("G2:G200",
    CellIsRule(operator="equal", formula=['"High"'],
              fill=PatternFill(start_color="FF0000", end_color="FF0000", fill_type="solid"),
              font=Font(color="FFFFFF", bold=True)))
ws.conditional_formatting.add("G2:G200",
    CellIsRule(operator="equal", formula=['"Medium"'],
              fill=PatternFill(start_color="FFA500", end_color="FFA500", fill_type="solid")))
ws.conditional_formatting.add("G2:G200",
    CellIsRule(operator="equal", formula=['"Low"'],
              fill=PatternFill(start_color="92D050", end_color="92D050", fill_type="solid")))

# Conditional formatting for Status
ws.conditional_formatting.add("H2:H200",
    CellIsRule(operator="equal", formula=['"Open"'],
              fill=PatternFill(start_color="FF0000", end_color="FF0000", fill_type="solid"),
              font=Font(color="FFFFFF")))
ws.conditional_formatting.add("H2:H200",
    CellIsRule(operator="equal", formula=['"Closed"'],
              fill=PatternFill(start_color="92D050", end_color="92D050", fill_type="solid")))

# Column widths
widths = {"A": 10, "B": 14, "C": 18, "D": 45, "E": 15, "F": 15, "G": 12, "H": 12, "I": 40, "J": 14}
for col, w in widths.items():
    ws.column_dimensions[col].width = w

ws.auto_filter.ref = f"A1:J{ws.max_row}"

wb.save("H_Engagement_Tracker/H2_Query_Log.xlsx")
```

**Pre-populate queries:** Standard queries arising from working papers — unexplained variances >5% in analytical review, missing supporting documents for sampled items, unconfirmed bank/debtor/creditor balances, unusual journal entries identified in B2, related party transaction disclosures, tax computation differences, subsequent events requiring adjustment.

## Proactive Audit Update Workflow

When a client provides a document (PBC item) or a reply to an audit query, the AI agent MUST execute this proactive synchronization workflow:

### Step 1: Information Extraction & Validation
1. **Analyze the input:** Determine which PBC item (H1) or Query (H2) the information relates to.
2. **Extract Data:** Parse the provided document or text for specific data points (e.g., invoice amounts, dates, board resolution decisions, revised account balances).
3. **Cross-Verify:** Compare the new information against existing data in `master_data.json` and the General Ledger.

### Step 2: Global Propagation (The "Ripple Effect")
The agent MUST proactively update every component affected by the new information:

| Component | Update Action |
|-----------|---------------|
| **master_data.json** | Update any relevant variables (e.g., `company.directors`, `sofp.accruals`, `audit.materiality`). This is the priority as it drives all `{{variables}}`. |
| **Tracking Logs (H1/H2)** | Update status to "Received" or "Closed". Add "Received Date" and a summary of the evidence obtained in the "Notes/Response" column of the Excel and Markdown versions. |
| **Primary Working Paper** | Navigate to the "Required for WP Ref" (e.g., C1 for Property, E4 for Expenses). Update the **Audit Procedures** (mark as done), **Assertion Table** (update conclusion), and **Issues Noted** (clear if resolved). |
| **Sub-Working Papers** | If the info relates to a TOD sample (e.g., E4/5), update the specific sub-WP with the actual document details and result. |
| **Financial Statements (.docx)** | If the info changes a financial figure, regenerate the `.docx` using `fs-docx` to ensure the printed report matches the new `master_data.json`. |
| **TB-to-FS Mapping (.xlsx)** | Update the mapping Excel if new account categories or reclassifications are identified. |

### Step 3: Consistency Check
- Run a global search for any hardcoded or stale references to the old info.
- Verify that all cross-references `[REF](#awp:REF)` remain valid.
- Regenerate the **Engagement Dashboard (H3)** to reflect the updated completion percentage.

### Integration Rules

1. **Generate .md FIRST** — the markdown versions provide the high-level summary and headers for the viewer.
2. **Generate .xlsx SECOND** — Excel files must contain the SAME data as the markdown versions.
3. **MANDATORY: Embed XLSX Preview in .md** — After generating both, you MUST embed a WYSIWYG HTML table preview of the Excel file at the bottom of the `.md` file using the `/embed-attachment` pattern.
4. **Proactive Updates** — Do not wait for the user to ask "please update C1". If a client provides the C1 SPA, automatically update H1, H2, master_data, and C1 in one turn.
5. **Both files go in** `H_Engagement_Tracker/`
6. **File names are fixed:** `H1_PBC_Checklist.xlsx` and `H2_Query_Log.xlsx` — do not rename.

### Cleanup Rule
When embedding the XLSX preview in H1 and H2, remove the redundant detailed markdown tables from the `.md` file to avoid duplication. Keep the headers, summary tables (PBC Summary / Query Summary), and objectives, then place the full detailed list inside the HTML preview section.
