---
name: claim-form-extraction
description: Extract and process data from claim forms (expense claims, insurance claims, medical claims, staff reimbursements, petty cash claims). Reads PDF/Excel/image claim forms, extracts claimant details, line items, amounts, and outputs structured Excel summaries. Use when the user mentions claim forms, expense claims, reimbursement claims, claim extraction, or needs to process/digitize claim documents.
user-invocable: true
argument-hint: "[filepath or action]"
---

# Claim Form Extraction

Office Administrative Assistant skill for extracting and processing claim forms in an accounting firm context. Handles expense claims, insurance claims, medical claims, staff reimbursements, petty cash claims, and mileage claims.

## Dependencies

```bash
pip install pdfplumber openpyxl python-docx tabulate
```

## Workflow Overview

1. **Read** the claim form (PDF, Excel, Word, or image)
2. **Extract** structured data: claimant info, line items, amounts, dates, approvals
3. **Validate** totals and required fields
4. **Output** structured Excel summary with professional formatting

## Available Actions

### 1. Extract from PDF Claim Form (`/claim-form-extraction <filepath.pdf>`)

Extract claim details from PDF forms (scanned or digital):

```python
import pdfplumber
import re

def extract_claim_pdf(filepath):
    with pdfplumber.open(filepath) as pdf:
        full_text = ""
        all_tables = []
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                full_text += text + "\n"
            tables = page.extract_tables()
            all_tables.extend(tables)

    claim_data = {
        "claimant_name": extract_field(full_text, r"(?:Name|Claimant|Employee)\s*[:\-]?\s*(.+)"),
        "employee_id": extract_field(full_text, r"(?:Employee\s*(?:ID|No|Number)|Staff\s*(?:ID|No))\s*[:\-]?\s*(\S+)"),
        "department": extract_field(full_text, r"(?:Department|Dept|Division)\s*[:\-]?\s*(.+)"),
        "claim_date": extract_field(full_text, r"(?:Date|Claim\s*Date|Submission\s*Date)\s*[:\-]?\s*([\d/\-\.]+)"),
        "claim_number": extract_field(full_text, r"(?:Claim\s*(?:No|Number|Ref)|Reference)\s*[:\-]?\s*(\S+)"),
        "claim_type": extract_field(full_text, r"(?:Type|Category|Claim\s*Type)\s*[:\-]?\s*(.+)"),
        "claim_period": extract_field(full_text, r"(?:Period|Claim\s*Period|For\s*(?:the\s*)?(?:Month|Period))\s*[:\-]?\s*(.+)"),
    }

    line_items = extract_line_items(all_tables, full_text)

    total_pattern = r"(?:Total|Grand\s*Total|Amount\s*Claimed|Total\s*Claim)\s*[:\-]?\s*(?:RM\s*)?([\d,]+\.?\d*)"
    total_match = re.search(total_pattern, full_text, re.IGNORECASE)
    claim_data["total_claimed"] = float(total_match.group(1).replace(",", "")) if total_match else None

    claim_data["approved_by"] = extract_field(full_text, r"(?:Approved\s*[Bb]y|Authorised\s*[Bb]y|HOD)\s*[:\-]?\s*(.+)")
    claim_data["approval_date"] = extract_field(full_text, r"(?:Approval\s*Date|Date\s*Approved)\s*[:\-]?\s*([\d/\-\.]+)")

    return {"header": claim_data, "line_items": line_items}


def extract_field(text, pattern):
    match = re.search(pattern, text, re.IGNORECASE)
    return match.group(1).strip() if match else None


def extract_line_items(tables, full_text):
    line_items = []
    for table in tables:
        if not table or len(table) < 2:
            continue
        header_row = None
        for i, row in enumerate(table):
            row_text = " ".join(str(cell or "") for cell in row).lower()
            if any(kw in row_text for kw in ["date", "description", "amount", "item", "receipt", "rm"]):
                header_row = i
                break
        if header_row is not None:
            headers = [str(h or "").strip() for h in table[header_row]]
            for row in table[header_row + 1:]:
                if any(str(cell or "").strip() for cell in row):
                    item = {}
                    for j, header in enumerate(headers):
                        if j < len(row):
                            item[header] = str(row[j] or "").strip()
                    line_items.append(item)
    return line_items
```

### 2. Extract from Excel Claim Form (`/claim-form-extraction <filepath.xlsx>`)

Extract claim details from Excel-based claim forms:

```python
import openpyxl
import re

def extract_claim_excel(filepath):
    wb = openpyxl.load_workbook(filepath, data_only=True)
    ws = wb.active

    grid = {}
    for row in ws.iter_rows():
        for cell in row:
            if cell.value is not None:
                grid[(cell.row, cell.column)] = str(cell.value).strip()

    claim_data = {}
    for (r, c), value in grid.items():
        val_lower = value.lower()
        next_val = grid.get((r, c + 1)) or grid.get((r, c + 2))

        if any(kw in val_lower for kw in ["name", "claimant", "employee name"]):
            claim_data["claimant_name"] = next_val
        elif any(kw in val_lower for kw in ["employee id", "staff id", "emp no"]):
            claim_data["employee_id"] = next_val
        elif any(kw in val_lower for kw in ["department", "dept"]):
            claim_data["department"] = next_val
        elif any(kw in val_lower for kw in ["claim date", "date of claim", "submission date"]):
            claim_data["claim_date"] = next_val
        elif any(kw in val_lower for kw in ["claim no", "claim number", "reference"]):
            claim_data["claim_number"] = next_val
        elif any(kw in val_lower for kw in ["claim type", "type of claim", "category"]):
            claim_data["claim_type"] = next_val
        elif any(kw in val_lower for kw in ["period", "claim period", "for the month"]):
            claim_data["claim_period"] = next_val

    line_items = extract_excel_line_items(ws)

    for (r, c), value in grid.items():
        if "total" in value.lower():
            for offset in [1, 2, 3]:
                amt_val = grid.get((r, c + offset))
                if amt_val:
                    try:
                        claim_data["total_claimed"] = float(str(amt_val).replace(",", "").replace("RM", "").strip())
                        break
                    except ValueError:
                        continue

    return {"header": claim_data, "line_items": line_items}


def extract_excel_line_items(ws):
    line_items = []
    header_row = None
    headers = []
    for row in ws.iter_rows():
        row_values = [str(cell.value or "").strip() for cell in row]
        row_text = " ".join(row_values).lower()
        if header_row is None:
            if any(kw in row_text for kw in ["date", "description", "amount", "item", "receipt"]):
                header_row = row[0].row
                headers = row_values
                continue
        else:
            if "total" in row_text.lower() or all(v == "" for v in row_values):
                break
            if any(v for v in row_values):
                item = {}
                for j, header in enumerate(headers):
                    if header and j < len(row_values):
                        item[header] = row_values[j]
                line_items.append(item)
    return line_items
```

### 3. Batch Extract Multiple Claims (`/claim-form-extraction batch <folder>`)

Process multiple claim forms from a folder and consolidate into a single summary.

### 4. Generate Claim Summary Excel (`/claim-form-extraction summary`)

Output extracted claims as a professionally formatted Excel workbook with:
- **Claims Summary** sheet: One row per claim with claimant, department, date, type, total
- **Line Items Detail** sheet: All individual line items across all claims
- Grand total, auto-filter, freeze panes, professional formatting

```python
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from datetime import datetime

def generate_claim_summary(claims, output_path):
    wb = openpyxl.Workbook()
    ws_summary = wb.active
    ws_summary.title = "Claims Summary"

    header_font = Font(bold=True, color="FFFFFF", size=11)
    header_fill = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
    thin_border = Border(
        left=Side(style='thin'), right=Side(style='thin'),
        top=Side(style='thin'), bottom=Side(style='thin')
    )
    currency_format = '#,##0.00'

    ws_summary.merge_cells('A1:H1')
    title_cell = ws_summary['A1']
    title_cell.value = "CLAIM FORM EXTRACTION SUMMARY"
    title_cell.font = Font(bold=True, size=14, color="1F4E79")
    title_cell.alignment = Alignment(horizontal='center')

    ws_summary['A2'] = f"Generated: {datetime.now().strftime('%d/%m/%Y %H:%M')}"
    ws_summary['A2'].font = Font(italic=True, color="666666")

    summary_headers = ["No.", "Source File", "Claimant", "Employee ID", "Department",
                       "Claim Date", "Claim Type", "Total Claimed (RM)"]
    for col, header in enumerate(summary_headers, 1):
        cell = ws_summary.cell(row=4, column=col, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal='center', wrap_text=True)
        cell.border = thin_border

    grand_total = 0
    for i, claim in enumerate(claims, 1):
        h = claim.get("header", {})
        row = i + 4
        values = [
            i, claim.get("source_file", ""), h.get("claimant_name", ""),
            h.get("employee_id", ""), h.get("department", ""),
            h.get("claim_date", ""), h.get("claim_type", ""),
            h.get("total_claimed", 0),
        ]
        for col, val in enumerate(values, 1):
            cell = ws_summary.cell(row=row, column=col, value=val)
            cell.border = thin_border
            if col == 8 and isinstance(val, (int, float)):
                cell.number_format = currency_format
                grand_total += val

    total_row = len(claims) + 5
    ws_summary.cell(row=total_row, column=7, value="GRAND TOTAL").font = Font(bold=True)
    total_cell = ws_summary.cell(row=total_row, column=8, value=grand_total)
    total_cell.font = Font(bold=True)
    total_cell.number_format = currency_format
    total_cell.border = thin_border

    ws_detail = wb.create_sheet("Line Items Detail")
    detail_headers = ["Claim No.", "Claimant", "Item Date", "Description",
                      "Category", "Receipt No.", "Amount (RM)"]
    for col, header in enumerate(detail_headers, 1):
        cell = ws_detail.cell(row=1, column=col, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.border = thin_border

    detail_row = 2
    for claim in claims:
        h = claim.get("header", {})
        for item in claim.get("line_items", []):
            values = [
                h.get("claim_number", ""),
                h.get("claimant_name", ""),
                item.get("Date", item.get("date", "")),
                item.get("Description", item.get("description", item.get("Particulars", ""))),
                item.get("Category", item.get("category", item.get("Type", ""))),
                item.get("Receipt", item.get("receipt", item.get("Receipt No", item.get("Receipt No.", "")))),
                parse_amount(item.get("Amount", item.get("amount", item.get("Amount (RM)", item.get("RM", "0"))))),
            ]
            for col, val in enumerate(values, 1):
                cell = ws_detail.cell(row=detail_row, column=col, value=val)
                cell.border = thin_border
                if col == 7 and isinstance(val, (int, float)):
                    cell.number_format = currency_format
            detail_row += 1

    for ws in [ws_summary, ws_detail]:
        for col in ws.columns:
            max_len = max(len(str(cell.value or "")) for cell in col)
            ws.column_dimensions[col[0].column_letter].width = min(max_len + 4, 50)
        ws.auto_filter.ref = ws.dimensions
        ws.freeze_panes = ws.cell(row=2 if ws == ws_detail else 5, column=1)

    wb.save(output_path)
    return output_path


def parse_amount(value):
    if isinstance(value, (int, float)):
        return value
    try:
        cleaned = str(value).replace(",", "").replace("RM", "").replace(" ", "").strip()
        return float(cleaned) if cleaned else 0
    except (ValueError, TypeError):
        return 0
```

## Common Claim Form Types

| Claim Type | Typical Fields | Notes |
|------------|---------------|-------|
| **Expense Claim** | Date, description, category, amount, receipt no. | Most common; meals, transport, supplies |
| **Mileage Claim** | Date, from/to, distance (km), rate, amount | RM per km rate varies by company |
| **Petty Cash Claim** | Date, description, voucher no., amount | Usually small amounts with cash receipts |
| **Medical Claim** | Date, clinic/hospital, treatment, amount | May have annual limits |
| **Insurance Claim** | Policy no., incident date, description, amount | Often multi-page with supporting docs |
| **Overtime Claim** | Date, hours, rate, description | May need manager approval |

## Extraction Strategy

When processing a claim form:

1. **Identify format** - PDF (digital or scanned), Excel template, Word form
2. **Locate header fields** - Scan for label-value pairs (Name:, Date:, Dept:, etc.)
3. **Find line items table** - Look for tabular data with Date/Description/Amount columns
4. **Extract amounts** - Parse RM values, handle comma separators, validate totals
5. **Cross-check** - Compare sum of line items against stated total; flag discrepancies
6. **Handle variations** - Different companies use different layouts; adapt field matching

## Malaysian Conventions

- **Currency**: RM (Ringgit Malaysia), format as #,##0.00
- **Date format**: DD/MM/YYYY
- **GST/SST**: Check if tax amounts are included or separate
- **Mileage rates**: Typically RM0.50-RM0.60 per km (varies by employer)

## Output Standards

All output Excel files follow firm formatting:
1. **Header row**: Dark blue (#1F4E79) background, white bold text
2. **Monetary amounts**: #,##0.00 format with RM
3. **Dates**: DD/MM/YYYY format
4. **Auto-filter**: Enabled on header rows
5. **Freeze panes**: Headers frozen for scrolling
6. **Column widths**: Auto-fit with padding

## Error Handling

When extraction encounters issues:
- **Missing fields**: Mark as blank, note in output which fields were not found
- **Ambiguous amounts**: Flag for manual review
- **Total mismatch**: Highlight if sum of line items does not equal stated total
- **Unreadable PDF**: Suggest OCR processing or manual entry
