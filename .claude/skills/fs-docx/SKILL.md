---
name: fs-docx
description: Generate MPERS-compliant audited financial statements (.docx) and TB-to-FS mapping Excel. Use when the user requests /fs-docx, asks to generate financial statements, or during engagement completion when the audited FS document needs to be produced.
user-invocable: true
argument-hint: "[engagement_folder]"
---

# Financial Statements .docx Generator (`/fs-docx`)

Generates production-ready MPERS-compliant **audited** financial statements as a Word document (.docx) and a TB-to-FS mapping Excel file.

## What This Skill Produces

1. **`G_Financial_Statements/[Company] - FS FYE [Year].docx`** — Complete audited financial statements containing:
   - Cover page with (AUDITED) label
   - Table of Contents
   - Corporate Information
   - Directors' Report (4 pages, AUDITORS section — not audit exemption)
   - Statement by Directors (Section 251(2))
   - Statutory Declaration (Section 251(1)(b))
   - Statement of Financial Position (SOFP)
   - Statement of Comprehensive Income (SOCI)
   - Statement of Changes in Equity (SOCE)
   - Statement of Cash Flows (SOCF) — if data available
   - Notes to the Financial Statements (auto-numbered, only for non-zero sections)

2. **`G_Financial_Statements/[Company] - TB to FS Mapping FYE [Year].xlsx`** — Full account-level mapping with:
   - All TB accounts listed
   - FS section assignment (SOFP/SOCI)
   - FS caption mapping
   - Note reference numbers
   - Working paper cross-references (C1-C10, D1-D12, E1-E8)
   - Mapping status (Mapped / Manual Review)
   - Reconciliation summary

## How to Execute

### Step 1: Locate the engagement folder
- Use the argument if provided (e.g., `/fs-docx Clients/AWP_ABC_Sdn_Bhd_FYE2025`)
- Otherwise detect the active engagement from context

### Step 2: Verify prerequisites
- `master_data.json` must exist in the engagement folder
- `source/` folder should contain TB file(s) for the mapping Excel

### Step 3: Run the generator script
```bash
cd "<project_root>"
python ".claude/skills/fs-docx/generate_fs_docx.py" "<engagement_folder>"
```

The script:
1. Reads `master_data.json` and builds the `fs_data` dict for FSEngine
2. Generates the .docx financial statements via `tools.fs_engine.FSEngine`
3. Generates the TB-to-FS mapping Excel via openpyxl
4. Outputs both files to `G_Financial_Statements/`

### Step 4: Verify outputs
- Check that the .docx file exists in `G_Financial_Statements/`
- Check that the TB mapping Excel exists in `G_Financial_Statements/`
- Report any warnings (missing data, placeholder usage)

## Data Mapping — master_data.json → fs_data

The bridge script (`generate_fs_docx.py`) transforms `master_data.json` into the structured `fs_data` dict that FSEngine expects:

### Company
- `md["company"]["name"]` → `fs_data["company"]["name"]` (uppercased)
- `md["company"]["registration_no"]` → `fs_data["company"]["reg_no"]`
- `md["directors"]` → list of director names
- Uses `[PLACEHOLDER]` for any missing fields

### SOFP
- Each section (non_current_assets, current_assets, equity, non_current_liabilities, current_liabilities) is converted to a list of line items with type/desc/note/current/prior
- Zero-balance items are skipped
- Headers, subtotals, and totals are auto-generated

### SOCI
- Revenue, COGS, gross profit, other income, admin expenses, finance costs, tax
- Zero items skipped

### SOCE
- Opening balances → comprehensive income → closing balances
- Columns: description, Share Capital, Retained Earnings, Total

### SOCF
- Operating, investing, financing activities from `md["scf"]`

### Notes
- Auto-numbered sequentially
- Only generated for sections with data
- PPE schedule from `md["ppe_schedule"]`
- Standard MPERS boilerplate for basis of preparation and accounting policies

### Notes Page Layout — `new_page` Flag

Each note dict has a `"new_page"` flag that controls whether it gets its own page with a full header block (Registration No, company name, "NOTES TO THE FINANCIAL STATEMENTS").

**Rules:**
- `"new_page": True` — **Only for major sections** that deserve a fresh page: General Information, Basis of Preparation, Significant Accounting Policies, and PPE Schedule (large table). These get a page break + full notes header.
- `"new_page": False` — **For all short notes** (Other Receivables, Deposits, Related Company, Director, Cash, Share Capital, Holding Company, Other Income, Admin Expenses, Tax, RPT, Directors' Remuneration). These flow continuously on the same page with just a 12pt gap — no page break, no duplicate header.

**Why:** Without this, each small note (even 2-line ones) gets its own full page with a repeated header block, creating massive blank space and unnecessary pages. Short notes should flow together like a normal document.

## TB Mapping Excel

### Keyword matching for account classification:
| Keywords | FS Section | WP Ref |
|----------|-----------|--------|
| land, building, property, motor vehicle, equipment, furniture | SOFP / PPE | C1 |
| trade receivable | SOFP / Trade receivables | C6 |
| other receivable, deposit, prepayment | SOFP / Other receivables | C7 |
| related company, intercompany (asset) | SOFP / Related party | C8 |
| cash, bank | SOFP / Cash and bank | C9 |
| share capital | SOFP / Share capital | D1 |
| retained earning, accumulated | SOFP / Retained earnings | D3 |
| holding company, loan (liability) | SOFP / Borrowings | D5 |
| trade payable | SOFP / Trade payables | D7 |
| other payable, accrual | SOFP / Other payables | D8 |
| director (liability) | SOFP / Director balances | D9 |
| revenue, sales | SOCI / Revenue | E1 |
| cost of sales, cogs | SOCI / COGS | E2 |
| other income, interest income | SOCI / Other income | E3 |
| admin, general, depreciation, salary, rental | SOCI / Admin expenses | E4 |
| selling, marketing | SOCI / S&D expenses | E5 |
| finance cost, interest expense | SOCI / Finance costs | E7 |
| tax | SOCI / Tax expense | E8 |

Unmapped accounts are highlighted yellow with "Manual Review" status.

## Important Notes

- The .docx uses `(AUDITED)` label — this is for **audited** engagements
- Directors' Report page 4 has **AUDITORS** section (not AUDIT EXEMPTION)
- `[FIRM NAME]`, `[SIGNING PARTNER]`, `[DATE]` placeholders for partner sign-off
- No compilation report is included (this is an audit, not a compilation)
- All monetary figures come from `master_data.json` — no hardcoding
- This replaces the old `/fs` skill entirely — no more G1-G7 markdown files
