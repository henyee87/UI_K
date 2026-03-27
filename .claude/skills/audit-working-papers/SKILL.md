---
name: audit-working-papers
description: Generate audit working papers with proper indexing, procedures, and lead schedules for Malaysian statutory audits. Use when the user requests /awp, asks to generate working papers for specific audit areas (PPE, bank, receivables, payables, revenue, etc.), or during full engagement generation.
user-invocable: true
argument-hint: "[area]"
---

# Audit Working Papers

## Standard Index System

```
SECTION A - PLANNING & ADMINISTRATION
  A1 - Engagement Letter          A2 - Planning Memorandum
  A3 - Understanding the Entity   A4 - Risk Assessment & Materiality
  A4-AR - Planning Analytical Review (ISA 315.6(b))
  A5 - Audit Strategy & Programme A6 - Time Budget
  A7 - Permanent File Updates

SECTION B - INTERNAL CONTROL EVALUATION
  B1 - Internal Control Questionnaire
  B2 - Journal Entry Testing (ISA 240)
  B3 - Walkthrough Tests          B4 - Control Deficiencies Summary

SECTION C - ASSETS (SUBSTANTIVE)
  C1 - Property, Plant & Equipment  C2 - Investment Properties
  C3 - Intangible Assets            C4 - Investments
  C5 - Inventories                  C6 - Trade Receivables
  C7 - Other Receivables & Prepayments  C8 - Amount Due from Related Parties
  C9 - Cash & Bank Balances         C10 - Tax Recoverable

SECTION D - EQUITY & LIABILITIES (SUBSTANTIVE)
  D1 - Share Capital       D2 - Reserves
  D3 - Retained Earnings   D4 - Non-controlling Interest
  D5 - Borrowings          D6 - Hire Purchase/Lease Liabilities
  D7 - Trade Payables      D8 - Other Payables & Accruals
  D9 - Amount Due to Directors   D10 - Amount Due to Related Parties
  D11 - Tax Payable        D12 - Deferred Tax

SECTION E - INCOME STATEMENT (SUBSTANTIVE)
  E1 - Revenue             E2 - Cost of Sales
  E3 - Other Income        E4 - Administrative Expenses
    E4.1 - SARP Fixed Rentals (ISA 520)
    E4.2 - 100% Examination (ISA 500)
  E5 - Selling & Distribution  E6 - Other Expenses
  E7 - Finance Costs       E8 - Tax Expense

SECTION F - COMPLETION
  F1 - Going Concern       F2 - Subsequent Events
  F3 - Related Party Transactions  F4 - Commitments & Contingencies
  F5 - Final Analytical Review (ISA 520)   F6 - Summary of Audit Differences (with embedded .xlsx for 4.1 AJE, 4.1A TB After Adjustment, 4.2 Unadjusted, 4.3 Classification)
  F7 - Management Representation Letter (.docx via python-docx + .md wrapper with embedded WYSIWYG preview)
  F8 - Completion Checklist  F9 - Audit Report

SECTION G - FINANCIAL STATEMENTS
  G1 - Financial Statements & TB-to-FS Mapping (viewer WP with embedded .docx and .xlsx previews)

SECTION H - ENGAGEMENT TRACKER
  H1 - PBC Checklist & Tracker (with embedded .xlsx preview)
  H2 - Audit Query Log (with embedded .xlsx preview)
  H3 - Engagement Status Dashboard

EMBEDDED DOCUMENTS (auto-attached during generation)
  Every .docx generated (confirmations, letters, templates) MUST be embedded into its parent
  working paper with download link + WYSIWYG inline preview using `/embed-attachment` pattern.
  Status lifecycle: UNSIGNED (auto-generated) → SIGNED (user uploads signed version).
  See `/embed-attachment` skill for complete document-to-WP mapping and replacement workflow.
```

After generating working papers, run `/templates all` to generate all required letters and document templates.

**MANDATORY: Auto-Embed All .docx into Working Papers**

Every .docx file generated during the engagement (confirmations, authorization letters, support letters, adjustment schedules, management letter, etc.) MUST be automatically embedded into its parent working paper with:
1. UNSIGNED status indicator
2. Blue download button
3. WYSIWYG inline preview (full document content as styled HTML)

See the `/embed-attachment` skill for the complete document-to-WP mapping table. Do NOT generate .docx files without embedding them.

When a user later uploads a signed version of any document, use the `/embed-attachment` signed replacement workflow to update the working paper (add green SIGNED button, update status, keep unsigned for audit trail).

## CRITICAL: Generation Order

Working papers MUST be generated in this strict order:

1. **master_data.json FIRST** — Extract ALL company info and financial figures from client documents into master_data.json before creating ANY .md working paper. This file is the single source of truth.
2. **Working papers SECOND** — Every .md file uses `{{variable}}` placeholders that resolve from master_data.json. If you generate WPs before master_data.json, the viewer cannot link variables.
3. **HTML viewer LAST** — The viewer auto-discovers all .md files via `/api/files`. Generate it after all WPs exist.

**Why this order matters:** The HTML viewer resolves `{{variable}}` placeholders at runtime from master_data.json. If working papers contain hardcoded figures instead of variables, the viewer's master data editor cannot update them, and changing a figure requires manually editing every file.

## CRITICAL: Exact Folder Names

You MUST use these exact folder names — do NOT invent alternatives:
- `A_Planning/` (NOT `A_Audit_Planning`)
- `B_Internal_Control/` (NOT `B_Execution`)
- `C_Assets/` (NOT `C_Completion` or `C_Balance_Sheet`)
- `D_Liabilities_Equity/` (NOT `D_Revenue` or `D_Equity`)
- `E_Income_Statement/` (NOT `E_Expenses`)
- `F_Completion/` (NOT `F_Assets`)
- `G_Financial_Statements/` (NOT `G_Liabilities` or `G_Outstanding`)
- `H_Engagement_Tracker/` (NOT `T_Templates`)

## Lead Schedule Format

Every working paper must follow this structure:

```
CLIENT: [Company Name]
YEAR END: [Date]
SUBJECT: [Account Area]
PREPARED BY: [Name]  DATE: [Date]
REVIEWED BY: [Name]  DATE: [Date]
WORKING PAPER REF: [Index]

OBJECTIVE:
- To verify [existence/completeness/accuracy/valuation/rights/obligations/presentation]

AUDIT PROCEDURES:
[ ] Procedure 1
[ ] Procedure 2

SCHEDULE:
                              Current Year    Prior Year    Movement
                                    RM            RM            RM
[Line items]                       XXX           XXX           XXX

CONCLUSION:
Based on procedures performed, [balance] is fairly stated / requires adjustment.

ISSUES NOTED:
1. [Issue] - Impact: [Amount] - Recommendation: [Action]

CROSS-REFERENCES:
- Trial Balance: [Ref]  - Financial Statements: [Ref]
```

## Standard Audit Procedures by Area

### PPE (C1)
| Assertion | Procedure |
|-----------|-----------|
| Existence | Physical verification, title documents |
| Completeness | Review repairs for potential capitalization |
| Accuracy | Verify cost to invoices, recalculate depreciation |
| Valuation | Assess impairment indicators, review useful life |
| Rights | Verify ownership documents, check for charges |
| Presentation | Proper classification, disclosure requirements |

**Depreciation method default:** For Malaysian private entities (MPERS), use **Straight Line** for ALL asset classes (property, motor vehicles, furniture, equipment, etc.). Reducing Balance is used for tax capital allowance computation only, NOT for financial reporting depreciation. Common rates:

| Asset Class | Rate | Method |
|------------|------|--------|
| Freehold land | Nil | Not depreciated |
| Buildings | 2% | Straight Line |
| Motor vehicles | 20% | Straight Line |
| Furniture & fittings | 10% | Straight Line |
| Office equipment | 10% | Straight Line |
| Computer equipment | 20-33% | Straight Line |
| Renovation | 10% | Straight Line |

### Related Party Receivables (C5) — Confirmation Letters MANDATORY

For ALL counterparty balances (related companies, directors, holding company), generate **pre-populated confirmation letters (.docx)** during initial engagement generation. Each confirmation must include:

1. **Balance confirmation** — closing balance per books as at year-end
2. **Transaction listing** — ALL individual transactions from the GL, with date, reference, description, debit, credit
3. **Terms and conditions** — request confirmation of interest rate, repayment terms, security, formal agreements
4. **S228 compliance** (for director balances) — specific confirmation of Companies Act compliance
5. **Reply form** — agree/disagree section with signature block

**Generation process:**
- Extract GL transactions from `source/` ledger file using Python/openpyxl
- Filter by RPT account codes (450-xxxx or equivalent)
- Group by counterparty
- Generate one .docx per counterparty using `python-docx`
- Embed into the C5 working paper using `/embed-attachment` (download link + WYSIWYG preview)

**Naming:** `C5_Confirmation_[Counterparty].docx` (e.g., `C5_Confirmation_Related_Company.docx`, `C5_Confirmation_Director.docx`)

**Same approach applies to:**
- **C9 (Bank)** — bank confirmation with balance and account details
- **D5 (Holding Company)** — confirmation of amount due TO holding company
- **D7 (Trade Payables)** — creditor confirmations if material

### Cash & Bank (C9)
| Assertion | Procedure |
|-----------|-----------|
| Existence | Bank confirmation, count cash on hand |
| Completeness | Review for unrecorded accounts, cutoff testing |
| Accuracy | Bank reconciliation review, agree to statements |
| Valuation | Review for restricted cash, foreign currency translation |
| Rights | Confirm no liens or restrictions |
| Presentation | Proper classification of cash equivalents |

### Trade Receivables (C6)
| Assertion | Procedure |
|-----------|-----------|
| Existence | Debtor confirmations, subsequent receipts |
| Completeness | Cutoff testing, credit note review |
| Accuracy | Aging analysis, recalculate totals |
| Valuation | Impairment assessment, ECL calculation (MFRS 9) |
| Rights | Review factoring arrangements |
| Presentation | Proper aging disclosure |

### Inventories (C5)
| Assertion | Procedure |
|-----------|-----------|
| Existence | Attend stock count, test counts |
| Completeness | Review for consignment stock, goods in transit |
| Accuracy | Price testing, clerical accuracy |
| Valuation | NRV assessment, obsolescence review |
| Rights | Verify ownership, check for pledges |
| Presentation | Proper classification |

### Trade Payables (D7)
| Assertion | Procedure |
|-----------|-----------|
| Existence | Review for overstated liabilities |
| Completeness | Search for unrecorded liabilities, cutoff testing |
| Accuracy | Creditor confirmations, statement reconciliation |
| Valuation | Review for disputed amounts |
| Obligations | Verify goods/services received |
| Presentation | Proper classification |

### Revenue (E1)
| Assertion | Procedure |
|-----------|-----------|
| Occurrence | Vouch to delivery documents, confirmations |
| Completeness | Cutoff testing, analytical review |
| Accuracy | Recalculate, agree to contracts |
| Cutoff | Test transactions around year end |
| Classification | Review for principal vs agent |
| Presentation | Proper disaggregation |

### Financial Statements (G1) — MANDATORY VIEWER WORKING PAPER

Generate `G_Financial_Statements/G1_Financial_Statements.md` for every engagement. This is the **viewer-facing working paper** that embeds the .docx FS and .xlsx mapping file. Sections:

1. **Consistency Cross-Check** — table comparing every SOFP and SOCI line item from `master_data.json` against the FS .docx, with WP Ref links and `[ ]` checkboxes. Include:
   - SOFP line items (all non-current assets, current assets, equity, liabilities)
   - SOCI line items (revenue, expenses, profit/loss)
   - Balancing checks (Total Assets = Total Equity + Total Liabilities; Loss = Retained Earnings for maiden year; TB debits = credits)

2. **Financial Statements (.docx)** — download button + **WYSIWYG inline preview** using `/embed-attachment` pattern:
   - Render SOFP and SOCI as formatted HTML tables inside a styled `<div>` container
   - All figures use `{{variable}}` placeholders
   - Show company header, "(AUDITED)" label, and full line-item breakdown

3. **TB-to-FS Mapping (.xlsx)** — download button + **WYSIWYG inline preview**:
   - Render full account-by-account mapping table: Account Code | Account Name | FS Section | FS Caption | WP Ref | Amount | Status
   - Include every TB account (not just summary — all 30+ individual expense codes under 9xx-xxxx)
   - Add reconciliation summary at bottom (Total Assets, Total Equity, Total Liabilities — Per TB vs Per FS vs Difference)
   - All amounts use `{{variable}}` placeholders, WP Refs use `[REF](#awp:REF)` clickable links

4. **Review Checklist** — 12-point checklist (SOFP agrees, SOCI agrees, balances, TB mapping complete, MPERS disclosures, RPT, going concern, etc.)

**Key rule:** All figures MUST use `{{variable}}` placeholders so they auto-resolve from `master_data.json` and stay in sync with the rest of the AWP.

## Substantive Analytical Procedures Framework (ISA 520)

### Decision Framework: SAP vs Test of Details (TOD)

When generating working papers, **classify each line item** by the appropriate substantive test method BEFORE designing audit procedures.

**Use SAP (Substantive Analytical Procedure) when:**
- The auditor can independently compute an **expected amount** from known, reliable inputs
- The relationship between data is **predictable and stable** (e.g., fixed monthly amounts, statutory rates)
- The data used to develop the expectation is **reliable** (external source, independently verified, or mathematically derived)
- The resulting precision is **sufficient to detect material misstatement** at the assertion level

**Use TOD (Test of Details / Vouching) when:**
- The amount is **discretionary** (e.g., bonus, entertainment, donations)
- The amount is a **one-off transaction** (e.g., professional fee, penalty, disposal gain/loss)
- The amount **cannot be independently predicted** from available inputs
- The item is a **significant risk** requiring direct evidence (ISA 330.21)

**Use COMBINED (SAP + TOD) when:**
- The account involves **both predictable and unpredictable components** (e.g., revenue = calculated interest on known loan balances, but loan terms need verification)
- **ISA 240 fraud risk** is presumed (revenue recognition) — SAP alone is insufficient; corroborate with TOD
- The overall balance can be estimated via SAP but **individual transactions** require direct testing

### SAP Acceptance Threshold

For each SAP test, the acceptable difference is:

> **Threshold = MAX(Performance Materiality, 5% of line item amount)**

| Example | Line Item Amount | PM | 5% of Amount | Threshold |
|---------|-----------------|-----|-------------|-----------|
| Salaries RM 25,200 | 25,200 | 550 | 1,260 | **1,260** |
| Rental RM 7,600 | 7,600 | 550 | 380 | **550** |
| EPF RM 3,276 | 3,276 | 550 | 164 | **550** |
| Revenue RM 41,303 | 41,303 | 550 | 2,065 | **2,065** |

**If the difference between expected and GL amount exceeds the threshold → investigate and document the cause.**

### SAP Table Format — Two-Part Structure

Every SAP test MUST use this **two-part** format: (A) Detailed Calculation per item, then (B) Comparison Summary.

#### Part A: Detailed Auditor Calculation (one section per SAP item)

For **each** SAP-testable line item, show the full formula and step-by-step calculation:

```markdown
#### [#]. [Item Name] — [GL Account Code]

**Basis of expectation:** [Describe the independent source — e.g., "Monthly payroll report", "Tenancy agreement dated XX"]

| Step | Description | Formula / Workings | Amount (RM) |
|------|-------------|--------------------|-------------|
| 1 | [Input 1] | [e.g., Monthly gross salary per payroll] | X,XXX.XX |
| 2 | [Input 2] | [e.g., Number of months in FYE period] | 12 |
| 3 | [Calculation] | [e.g., Step 1 × Step 2] | XX,XXX.XX |
| 4 | [Adjustment if any] | [e.g., + overtime per GL breakdown] | X,XXX.XX |
| | **Per Auditor (A)** | **[Final calculated amount]** | **XX,XXX.XX** |
| | **Per Client (B)** | **[GL/TB amount]** | **{{variable|rm}}** |
| | **Difference (A − B)** | | **(X,XXX.XX)** |
| | **Threshold** | **max(PM, 5% of line item)** | **X,XXX.XX** |
| | **Within Threshold?** | | **Yes / No** |
```

**Example — Salaries:**

```markdown
#### 1. Salaries — GL 5100

**Basis of expectation:** Monthly payroll summary provided by client (12 months)

| Step | Description | Formula / Workings | Amount (RM) |
|------|-------------|--------------------|-------------|
| 1 | Director salary | RM 3,000/month × 12 months | 36,000.00 |
| 2 | Staff salary (Clerk) | RM 1,800/month × 12 months | 21,600.00 |
| 3 | Staff salary (Admin) | RM 2,100/month × 10 months (joined Mar) | 21,000.00 |
| 4 | Bonus (Dec) | Per board resolution | 3,000.00 |
| | **Per Auditor (A)** | **Sum of Steps 1–4** | **81,600.00** |
| | **Per Client (B)** | **GL balance** | **{{soci.salaries|rm}}** |
| | **Difference (A − B)** | | **TBD** |
| | **Threshold** | **max({{audit.materiality.performance_materiality|rm}}, 5% × 81,600)** | **4,080.00** |
| | **Within Threshold?** | | **Yes** |
```

**Example — EPF Employer:**

```markdown
#### 3. EPF — Employer Contribution — GL 5130

**Basis of expectation:** Statutory rate per Employees Provident Fund Act 1991

| Step | Description | Formula / Workings | Amount (RM) |
|------|-------------|--------------------|-------------|
| 1 | Qualifying remuneration | Total salaries (per Step 1 above) | 81,600.00 |
| 2 | Statutory rate | 13% (≤RM5,000) / 12% (>RM5,000) | Blended |
| 3 | Director EPF | RM 3,000 × 13% × 12 months | 4,680.00 |
| 4 | Clerk EPF | RM 1,800 × 13% × 12 months | 2,808.00 |
| 5 | Admin EPF | RM 2,100 × 13% × 10 months | 2,730.00 |
| | **Per Auditor (A)** | **Sum of Steps 3–5** | **10,218.00** |
| | **Per Client (B)** | **GL balance** | **{{soci.epf_employer|rm}}** |
| | **Difference (A − B)** | | **TBD** |
| | **Threshold** | **max(PM, 5% × 10,218)** | **550.00** |
| | **Within Threshold?** | | **Yes** |
```

#### Part B: Comparison Summary Table

After all individual calculations, include a **summary comparison table** that lists every SAP item side by side:

| # | Item | GL Code | Per Auditor (RM) | Per Client (RM) | Difference (RM) | Threshold (RM) | Within? | Conclusion |
|---|------|---------|-----------------|-----------------|-----------------|----------------|---------|------------|
| 1 | Salaries | 5100 | 81,600.00 | {{soci.salaries}} | [auto] | 4,080 | Yes | Satisfactory |
| 2 | Rental | 5200 | 18,000.00 | {{soci.rental}} | [auto] | 900 | Yes | Satisfactory |
| 3 | EPF — Employer | 5130 | 10,218.00 | {{soci.epf_employer}} | [auto] | 550 | Yes | Satisfactory |
| ... | | | | | | | | |

**Key rules:**
- **Per Auditor** = independently calculated amount (from Part A formula)
- **Per Client** = GL/TB amount (use `{{variable}}` placeholder)
- **Difference** = Per Auditor − Per Client (absolute value)
- **Threshold** = max(Performance Materiality, 5% of line item)
- **Within?** = Yes if |Difference| ≤ Threshold
- Items **not within threshold** → must have investigation narrative explaining the cause

### SAP Classification for Common Expense Items (Malaysian SME)

| Line Item | Test Method | Basis of Expectation |
|-----------|-----------|---------------------|
| **Salaries** | SAP | Monthly payroll × 12 months |
| **Office Rental** | SAP | Monthly rent per lease × months occupied |
| **EPF — Employer** | SAP | Statutory rate (12%/13%) × qualifying remuneration |
| **SOCSO — Employer** | SAP | Statutory rate per contribution table × 12 months |
| **EIS — Employer** | SAP | 0.2% × qualifying remuneration |
| **Depreciation** | SAP | Independent recalculation from FAR (cross-ref C1) |
| **Allowance (fixed monthly)** | SAP | Monthly amount × 12 months |
| **Utilities (water, electricity)** | SAP | Monthly average × 12 (verify consistency) |
| **Telephone/Internet** | SAP | Monthly plan rate × 12 months |
| **Bank Charges** | SAP | Verify to bank statements; monthly pattern check |
| **Interest expense (loans)** | SAP | Loan balance × rate × period |
| **Audit Fee** | TOD | Vouch to engagement letter |
| **Bonus** | TOD | Vouch to board resolution / payslip |
| **Professional Fee** | TOD | Vouch to invoice |
| **Tax Agent Fee** | TOD | Vouch to invoice |
| **Penalty** | TOD | Vouch to notice; investigate nature |
| **Entertainment** | TOD | Vouch to receipts |
| **Donations** | TOD | Vouch to receipts; verify approved institution |
| **Commission** | SAP or TOD | SAP if % of revenue; TOD if ad hoc |

### SAP Classification for Revenue (Combined Approach)

Revenue MUST use a **combined SAP + TOD** approach when ISA 240 fraud risk is presumed:

1. **SAP Component:** Independently calculate expected revenue from underlying data
   - Interest income: loan balances × contractual rates × time periods
   - Service revenue: contracts × rates × volume
   - Rental income: tenancy agreements × rates × months

2. **TOD Component:** Vouch a sample of transactions to source documents
   - Select items above PM for 100% testing
   - Sample remaining population per ISA 530
   - Vouch to contracts, invoices, delivery orders, bank receipts

3. **Reconciliation:** SAP total vs GL total vs TOD sample results → combined conclusion

### SAP for Balance Sheet Items

SAP can also be applied to predictable balance sheet items:

| Item | SAP Basis |
|------|----------|
| **Depreciation / Accumulated depreciation** | Recalculate from FAR — rates × cost × time |
| **EPF/SOCSO/EIS accruals** | Last month's statutory contribution accrued |
| **Salary accrual** | Last month's payroll accrued (if paid in arrears) |
| **Interest accrual** | Loan balance × rate × days accrued |
| **Rental accrual/prepayment** | Monthly rent × months accrued/prepaid |
| **Director balance movement** | Opening + advances − repayments = closing (reconcile from GL) |

### Reasonableness of Accruals (D8 / F5)

The **Reasonableness of Accruals** test (typically in D8 Other Payables or F5 Analytical Review) MUST use the same **Per Auditor / Per Client** detailed calculation format. Do NOT use vague one-line ratios.

**WRONG (current format — too vague):**

| Test | Calculation | Result |
|------|-------------|--------|
| Salary accrual as % of total gross payroll | RM 19,035 / RM 265,053 | ~7.2% (approximately one month — reasonable) |

**CORRECT (detailed formula with Per Auditor / Per Client):**

```markdown
#### 1. Salary Accrual — GL 3200

**Basis of expectation:** Last month's gross payroll accrued (salaries paid in arrears)

| Step | Description | Formula / Workings | Amount (RM) |
|------|-------------|--------------------|-------------|
| 1 | Director salary (May 2025) | Per payroll: RM 3,000/month | 3,000.00 |
| 2 | Clerk salary (May 2025) | Per payroll: RM 1,800/month | 1,800.00 |
| 3 | Admin salary (May 2025) | Per payroll: RM 2,100/month | 2,100.00 |
| 4 | EPF employer (May 2025) | 13% × (3,000 + 1,800 + 2,100) | 897.00 |
| 5 | SOCSO employer (May 2025) | Per contribution table | 69.40 |
| 6 | EIS employer (May 2025) | 0.2% × qualifying remuneration | 13.80 |
| | **Per Auditor (A)** | **Sum of Steps 1–6** | **7,880.20** |
| | **Per Client (B)** | **GL balance — salary accrual** | **{{sofp.salary_accrual|rm}}** |
| | **Difference (A − B)** | | **TBD** |
| | **Threshold** | **max(PM, 5% × 7,880)** | **550.00** |
| | **Within Threshold?** | | **Yes / No** |
| | **Conclusion** | | **Satisfactory / Investigate** |
```

**Apply the same format to ALL accrual items:**
- Salary accrual → expected = last month's payroll
- EPF/SOCSO/EIS accrual → expected = last month's statutory contribution
- Audit fee accrual → expected = per engagement letter amount
- Rental accrual → expected = monthly rent × months unpaid
- Interest accrual → expected = loan balance × rate × days accrued / 365
- Utility accrual → expected = average monthly bill × months unbilled

### GL-Driven Auto-Population for SAP

**If the General Ledger (GL) PDF or data is available** in the engagement's source documents, SAP tables should be **auto-populated** rather than left with placeholder amounts:

1. **Extract GL balances** — read the GL/TB to obtain the actual amount per account code for each line item
2. **Populate the "GL Amount" column** directly from the extracted data
3. **Calculate differences** — compute (Auditor Expected − GL Amount) automatically
4. **Apply threshold test** — compare each difference to MAX(Performance Materiality, 5% of line item) and populate "Within Threshold?" column
5. **Flag exceptions automatically** — any item where difference exceeds threshold gets "Investigate" in the Conclusion column with a note to document the cause
6. **Pre-fill the conclusion** — "Satisfactory" for items within threshold; "Exception — investigate [description]" for items outside threshold
7. **Cross-reference to GL account codes** — include the GL account number in the SAP table for traceability back to the source data

**Same principle applies to all SAP-testable items across working papers:**
- **E4 (Admin Expenses):** Extract each expense line from GL. For **fixed monthly rentals** (hostel/office/motor vehicle rental, equipment lease, etc.) — SAR is the **sole** procedure: monthly rate × contracted months in period = expected → compare to GL (with full ISA 520.5 documentation per QS-3; period completeness check per QS-7). Do NOT include rental items in the TOD population. For all other admin expense items above the trivial threshold (extended from PM for additional assurance given the small population), perform 100% examination (ISA 500, not ISA 530 — per QS-4). Address catch-all "Various/Other" items per QS-5. Include business purpose assessment (Step 6A) per QS-6 if A4 flags director personal expenditure risk.
- **E1 (Revenue):** Extract revenue total from GL, compare to SAP calculation from loan data
- **C1 (PPE — Depreciation):** Extract depreciation charge from GL, compare to FAR recalculation
- **D8 (Accruals):** Extract accrual balances from GL, compare to expected statutory accruals
- **Balance sheet items:** Extract closing balances, perform movement analysis (opening + additions − disposals = closing)

**If GL is NOT available**, use `{{variable}}` placeholders from master_data.json and note "GL amount sourced from TB / master_data — to be verified against GL when received."

### Integration with Working Papers

When generating working papers via `/awp`:

1. **Section E (Income Statement):** Classify every line item as SAP, TOD, or COMBINED in the "Test Method Classification" table at the start of the working paper
2. **SAP items:** Build the auditor expectation calculation table as the PRIMARY substantive test
3. **TOD items:** Build the vouching/sampling framework as the PRIMARY substantive test
4. **COMBINED items:** Build both SAP calculation AND TOD sampling, with a reconciliation section
5. **Exceptions from SAP:** Any difference exceeding the threshold must be investigated — document cause, assess whether it represents a misstatement, and record in F6 if applicable
6. **SAP reduces but does not eliminate TOD — except fixed monthly rentals:** For most items, even when SAP is satisfactory, vouch selected high-value or unusual items for corroboration. **Exception: fixed monthly rental expenses** (hostel rental, office rental, motor vehicle rental, equipment rental, etc.) are tested by SAR alone — do NOT mix with test of details sampling. SAR is the sole and sufficient procedure: monthly rate (agreed to tenancy/rental agreement) × contracted months in period = auditor expectation → compare to GL balance. If variance is within threshold → satisfactory, no further vouching needed.
7. **GL-driven population:** When GL data is available, auto-populate all SAP tables and B2 journal entry testing with actual figures — do not leave tables empty or pending when the data exists in the source documents

### B2 — Journal Entry Testing (ISA 240) — SINGLE COMBINED WORKING PAPER

B2 is a **single combined working paper** — do NOT create a separate B2-S companion file. B2 contains everything: JE process understanding, population definition, MUS calculation, full sample results, management inquiries, and conclusion.

When GL data is available in `source/`, B2 **must** be fully populated with actual sample results, not left as empty templates. Follow this approach:

1. **Extract all GL entries** from the ledger file using Python/openpyxl
2. **Group by unique journal reference** (e.g., JV-2505001, PV-2412001) — this gives the true population count
3. **Compare population to MUS sample size** — if population < sample, test **100%** of all journals
4. **Populate the full sample table** with all journal entries including: Date, JE Ref, Type, Accounts, Description, Amount, D/C
5. **Auto-flag** each entry against risk criteria: Round >10K, Manual JV, RPT account, Director, Year-end, Above PM
6. **Pre-assess** each entry with a concise auditor assessment (e.g., "Holding co funding — confirm with holding co", "Year-end depreciation — recalculate in C1")
7. **Add "Result" column** with pre-assessed values: **Normal** (routine, no concerns) or **Abnormal** (unusual pattern, requires investigation). The viewer auto-shades Normal = green, Abnormal = red.
8. **Flag Summary** section counting entries per flag category
9. **Key Observations** pre-populated highlighting anomalies (pass-through patterns, director advances, unusual balances)

**Result column values:**
- **Normal** — entry is routine, supported, consistent with entity activities (viewer shades green)
- **Abnormal** — entry has unusual characteristics requiring investigation: pass-through patterns, debit balances in creditors, split transactions, manual JVs to RPT accounts, overpayments (viewer shades red)

**B2 section structure (all in one file):**
1. Objective
2. Understanding the JE Process (ISA 315 — who posts, approval process, IT controls)
3. Population Definition (GL lines, unique journals, MUS vs actual)
4. Sample Size Calculation (MUS formula)
5. Selection Criteria — Risk-Based Flagging (flag criteria + entity-specific focus areas)
6. Sample Selection Results — Full Population (the actual 91-row table + flag summary)
7. Testing Procedures
8. Assertion Testing Summary
9. Inquiries of Management (ISA 240.33 — mandatory fraud inquiries)
10. Evaluation of Results (exceptions, materiality evaluation, key observations)
11. Conclusion

## MANDATORY: Variable Usage Rules

**EVERY monetary figure in .md files MUST use `{{variable}}` placeholders — no exceptions.**

**All monetary values are rounded to the nearest dollar (no decimal places).** Store whole numbers in `master_data.json`. The viewer displays numbers with zero decimal places.

When generating or editing working papers, NEVER hardcode financial figures. All numbers must come from `master_data.json` via the variable substitution system.

### CORRECT vs INCORRECT Examples

```markdown
<!-- INCORRECT — hardcoded figures -->
| Total Assets | 500,000 |
| Revenue | 1,200,000 |
| Trade Receivables | 85,000 |

<!-- CORRECT — using variables -->
| Total Assets | {{total_assets}} |
| Revenue | {{revenue}} |
| Trade Receivables | {{total_trade_receivables}} |

<!-- CORRECT — with format modifiers -->
| Share Capital | {{share_capital|rm}} |              <!-- renders as RM 500,000 -->
| Tax Recoverable | {{total_tax_recoverable|nil}} |    <!-- renders as NIL when 0 -->
| Net Loss | {{profit_after_tax|bracket}} |             <!-- renders as (xxx) for negatives -->
```

### Quality Checklist

Before delivering any working paper set, verify:
- [ ] **No hardcoded financial figures in .md files** — search for `\d{1,3}(,\d{3})+` patterns
- [ ] Every figure traces back to a `{{variable}}` in `master_data.json`
- [ ] Format modifiers used appropriately (`|rm`, `|bracket`, `|nil`)
- [ ] All cross-references between working papers are consistent
- [ ] Working paper headers complete (client, year end, subject, preparer, date)
- [ ] Clear conclusion on each audit area
- [ ] **No trailing "Status: Draft/Reviewed/Approved" lines** — the viewer's sign-off system (yellow/green dots) handles this
- [ ] **No trailing "Cross-references" sections** — use clickable `[REF](#awp:REF)` links inline within tables and text instead

---

## Output Folder Structure

```
Clients/AWP_[Client]_FYE[Year]/
├── A_Planning/
│   ├── A1_Engagement_Letter.md
│   ├── A2_Planning_Memorandum.md
│   ├── A3_Understanding_Entity.md
│   ├── A4_Risk_Assessment_Materiality.md
│   ├── A5_Audit_Strategy_Programme.md
│   ├── A6_Time_Budget.md
│   └── A7_Permanent_File.md
├── B_Internal_Control/
│   ├── B1_ICQ.md
│   ├── B2_Journal_Entry_Testing.md
│   ├── B3_Walkthrough_Tests.md
│   └── B4_Control_Deficiencies.md
├── C_Assets/                                       ← Main WP + Sub-WP pattern
│   ├── C1_PPE.md                                    ← Main: lead schedule, risk mapping
│   ├── C1.1_PPE_Additions_Vouching.md               ← Sub: vouch additions to SPA/invoice
│   ├── C1.2_Depreciation_Recalculation.md           ← Sub: recalculate depreciation
│   ├── C1-S_PPE_Sampling.md                         ← Sampling (if applicable)
│   ├── C5_Inventories.md
│   ├── C6_Trade_Receivables.md
│   ├── C6.1_Debtor_Confirmation.md                  ← Sub: confirmation + embedded .docx
│   ├── C6.2_Subsequent_Receipts.md                  ← Sub: alternative procedure
│   ├── C9_Cash_Bank.md
│   ├── C9.1_Bank_Confirmation.md                    ← Sub: confirmation + embedded .docx
│   ├── C9.2_Bank_Reconciliation.md                  ← Sub: reconciliation testing
│   └── ... (other asset areas follow same pattern)
├── D_Liabilities_Equity/
│   ├── D1_Share_Capital.md                           ← Simple — procedure inline (exception)
│   ├── D3_Retained_Earnings.md                       ← Simple — procedure inline (exception)
│   ├── D5_Borrowings.md
│   ├── D5.1_RPT_Confirmation.md                     ← Sub: confirmation + balance verification
│   ├── D7_Trade_Payables.md
│   ├── D7.1_Creditor_Confirmation.md                ← Sub: confirmation + embedded .docx
│   ├── D7.2_Statement_Reconciliation.md             ← Sub: alternative procedure
│   ├── D8_Other_Payables.md
│   ├── D8.1_Accruals_Completeness.md               ← Sub: search for unrecorded liabilities
│   └── ... (other liability areas follow same pattern)
├── E_Income_Statement/
│   ├── E1_Revenue.md
│   ├── E1.1_Revenue_TOD.md                          ← Sub: test of details
│   ├── E1.2_Revenue_Cutoff.md                       ← Sub: cut-off testing
│   ├── E4_Administrative_Expenses.md
│   ├── E4.1_SARP_Fixed_Rentals.md                   ← Sub: SARP recalculation
│   ├── E4.2_100_Percent_Examination.md              ← Sub: vouching / examination
│   ├── E8_Tax_Expense.md
│   └── ... (other P&L areas follow same pattern)
├── F_Completion/
│   ├── F1_Going_Concern.md
│   ├── F2_Subsequent_Events.md
│   ├── F3_Related_Party.md
│   ├── F5_Analytical_Review.md                     ← Final Analytical Review with GL-sourced remarks
│   ├── F6_Summary_of_Differences.md               ← with embedded download links for .xlsx
│   ├── F6_4.1_Proposed_Adjustments.xlsx            ← AJE schedule (send to client)
│   ├── F6_TB_After_Adjustment.xlsx                 ← Original TB + Audit Adj = Adjusted TB (4-column Dr/Cr)
│   ├── F6_4.2_Unadjusted_Differences.xlsx          ← unadjusted misstatements
│   ├── F6_4.3_Classification_Differences.xlsx       ← reclassification items
│   ├── F7_Management_Representation.docx          ← .docx letter (python-docx)
│   ├── F7_Management_Representation_Letter.md      ← wrapper WP with embedded .docx preview
│   ├── F8_Completion_Checklist.md
│   └── F9_Audit_Report.md
├── G_Financial_Statements/
│   ├── G1_Directors_Report.md
│   ├── G2_SOFP.md
│   ├── G3_SOCI.md
│   ├── G4_SOCE.md
│   ├── G5_SCF.md
│   ├── G6_Notes.md
│   └── G7_Supplementary_Info.md
├── H_Engagement_Tracker/
│   ├── H1_PBC_Checklist.md
│   ├── H2_Query_Log.md
│   └── H3_Engagement_Dashboard.md
├── 00_Index.md
├── master_data.json
├── generate_templates.py          # Copied from skill asset on /templates run
├── server.py
└── START_VIEWER.bat
```

## Working Paper .md Template

```markdown
---
ref: [C1]
title: [Property, Plant & Equipment]
section: [C_Assets]
---

# {{company_name}}
## Year End: {{year_end_date}}
## Working Paper: [C1] - Property, Plant & Equipment

| | |
|---|---|
| **Prepared by** | {{prepared_by}} |
| **Date** | [Date] |
| **Reviewed by** | {{reviewed_by}} |
| **Date** | [Date] |

---

### Objective
- To verify existence, completeness, accuracy, valuation, rights, and presentation of PPE

---

### Lead Schedule

| Description | Current Year (RM) | Prior Year (RM) | Movement (RM) |
|---|---|---|---|
| Land & Buildings | {{ppe_land_buildings}} | {{py_ppe_land_buildings}} | {{mv_ppe_land_buildings}} |
| Motor Vehicles | {{ppe_motor_vehicles}} | {{py_ppe_motor_vehicles}} | {{mv_ppe_motor_vehicles}} |
| **Total PPE** | **{{total_ppe}}** | **{{py_total_ppe}}** | **{{mv_total_ppe}}** |

---

### Audit Procedures
- [ ] Procedure 1
- [ ] Procedure 2

---

### Conclusion
Based on procedures performed, [balance] is fairly stated / requires adjustment.

### Issues Noted
1. [Issue] - Impact: [Amount] - Recommendation: [Action]

### Cross-References
- Trial Balance: [Ref]
- Financial Statements: G2, G6 Note [X]
- Sampling Paper: [Ref]-S (if applicable)
```

## ISA Compliance Requirements for All Working Papers

### Assertion-Level Conclusion Table (ISA 315.25)

Every substantive working paper (C/D/E sections) MUST include an assertion-level conclusion table after the audit procedures section.

**Balance Sheet items (C/D sections)** — use: E (Existence), C (Completeness), A (Accuracy/Valuation), R (Rights & Obligations), P (Presentation & Disclosure)

| Assertion | Tested? | Procedure Ref | Evidence Obtained | Conclusion |
|-----------|---------|---------------|-------------------|------------|
| Existence | [x] | Proc 1, 3 | [Bank confirmation, physical count, etc.] | Satisfied / Exception noted |
| Completeness | [x] | Proc 2, 4 | [Cutoff testing, search for unrecorded items] | Satisfied / Exception noted |
| Accuracy/Valuation | [x] | Proc 5 | [Recalculation, independent estimate] | Satisfied / Exception noted |
| Rights & Obligations | [x] | Proc 6 | [Title documents, agreements] | Satisfied / Exception noted |
| Presentation & Disclosure | [x] | Proc 7 | [Review against MPERS/MFRS requirements] | Satisfied / Exception noted |

**Income Statement items (E sections)** — use: O (Occurrence), CO (Completeness), AC (Accuracy), CU (Cut-off), CL (Classification)

| Assertion | Tested? | Procedure Ref | Evidence Obtained | Conclusion |
|-----------|---------|---------------|-------------------|------------|
| Occurrence | [x] | Proc 1 | [Vouch to supporting documents] | Satisfied / Exception noted |
| Completeness | [x] | Proc 2 | [Search for unrecorded items, cutoff] | Satisfied / Exception noted |
| Accuracy | [x] | Proc 3 | [Recalculation, analytical review] | Satisfied / Exception noted |
| Cut-off | [x] | Proc 4 | [Review transactions around year-end] | Satisfied / Exception noted |
| Classification | [x] | Proc 5 | [Review nature and MPERS classification] | Satisfied / Exception noted |

### Evidence Evaluation (ISA 500)

Every working paper MUST document the evidence obtained and its quality:

| Evidence Type | Source | Reliability | Sufficiency | Reference |
|--------------|--------|-------------|-------------|-----------|
| [e.g., External confirmation] | [e.g., Bank] | High (external, direct) | [Adequate/Insufficient] | [Doc ref] |
| [e.g., Management representation] | [e.g., Director] | Low (internal, oral) | [Corroborated by...] | [Doc ref] |

### Risk Linkage (ISA 330)

Every working paper MUST include a risk linkage section connecting to the A4 risk assessment.

**Cross-reference format:** All WP Ref values MUST use `[REF](#awp:REF)` format for clickable navigation in the viewer (e.g., `[A4](#awp:A4)`, `[C6](#awp:C6)`, `[F1](#awp:F1)`).

**Risks Addressed:** [Reference to A4 assertion-level risk assessment — e.g., "[A4](#awp:A4) Ref: C6-EX HIGH, C6-VAL HIGH, C6-COMP MEDIUM"]
**Inherent Risk Justification (per A4):** [Summarize why inherent risk is at the assessed level — e.g., "HIGH — 93% decline in loan book; borrower creditworthiness uncertain"]
**Control Risk:** HIGH — fully substantive approach; no tests of controls performed (ISA 330.8)
**RMM Level:** [HIGH/MODERATE/LOW per A4] *(viewer auto-shades: High=red, Moderate=yellow, Low=green)*
**Planned Response per A4:** [Single most convincing procedure — see Efficient Audit Methodology below]
**Actual Response:** [What was actually performed]

### Efficient Audit Methodology (Private Entities)

Our engagements are predominantly **private entities (MPERS)** using a fully substantive approach. Apply the **single most convincing procedure** per assertion — do NOT stack redundant procedures (ISA 330.A4).

| RMM | Audit Response | Rationale |
|-----|---------------|-----------|
| **Low** | Analytical review | Proportionate to low risk (ISA 330.A11) |
| **Moderate** | Single best procedure: confirmation, recalculation, or document inspection | One high-quality procedure is sufficient |
| **High** | Focused procedure targeting the specific risk | Confirmation for balances, recalculation for estimates, document for rights |

**Key rules:**
- If **confirmation** addresses the assertion (existence, completeness, accuracy) — do NOT also add bank statement reviews, GL completeness checks, or reconciliations
- If **recalculation** addresses accuracy — do NOT also add analytical review
- Keep audit responses **concise** (2-5 words) — detailed procedures are in the individual working papers, not in A4

### A4-AR — Planning Analytical Review (ISA 315.6(b)) — MANDATORY

ISA 315.6(b) requires analytical procedures as part of risk assessment. Generate **A4-AR_Planning_Analytical_Review.md** for every engagement.

**Source data:** Use `master_data.json` for balances and the general ledger file in `source/` folder for transaction-level scrutiny.

#### Sections (all engagement types):

1. **Balance Sheet Composition** — % of total assets/liabilities for each line item, flag concentrations >30%
2. **Key Financial Ratios** — Current ratio, debt-to-equity, cash-to-assets, RPT concentration, loss/profit ratio
3. **Income Statement Reasonableness** — Comment on each revenue/expense item's nature and reasonableness
4. **GL Transaction Scrutiny** — Review GL for anomalies (see technique tables below)
5. **Risk Assessment Conclusions** — Link findings to A4 with `[REF](#awp:REF)` cross-references

#### Technique by Engagement Type

**Maiden Year (1st year / first audit):**

| Technique | What to Do |
|-----------|-----------|
| Balance sheet composition | % breakdown per line item. Flag concentrations >30% |
| Ratio reasonableness | Assess whether ratios are reasonable for entity's nature and stage |
| Income statement reasonableness | Is each item consistent with stated nature of business? |
| GL transaction scrutiny | Large/unusual entries, round amounts, same-day turnarounds, year-end entries, split transactions |
| Transaction pattern analysis | Map related party money flows (pass-through, circular) |
| Anomaly identification | Debit balances in creditors, credit balances in debtors, penalties, data discrepancies |

**Recurring Year (subsequent audits):**

| Technique | What to Do |
|-----------|-----------|
| Variance analysis | Compare each SOFP/SOCI line to prior year. Calculate RM movement and % change. Investigate >10% or >PM |
| Trend analysis | 3-year trends for revenue, margins, assets, key ratios |
| Ratio comparison | Compare ratios to prior year and industry benchmarks |
| Expectation-based analysis | Calculate expected amount for predictable items (rent, depreciation, interest). Investigate differences >PM or >5% of the line item |
| GL transaction scrutiny | Same as maiden year — unusual, large, year-end, round-amount, RPT transactions |
| New account analysis | Identify new GL accounts opened during year — assess appropriateness |

**Common to both:** All findings link to A4 risk assessment. All figures use `{{variable}}` placeholders.

### A4 ↔ A5 Consistency Rule

**A5 (Audit Strategy) must mirror A4 (Risk Assessment) procedures.** A5's "Key Procedures" column should be a summary of A4's efficient audit responses grouped by audit area — NOT a separate laundry list of procedures. When A4 is streamlined, A5 must be updated to match.

| A4 Section | A5 Section | Must Agree On |
|-----------|-----------|---------------|
| Section 3 (Assertion-level) | Section 3 (Strategy by Section) | Key procedures per area |
| Section 4 (Significant Risks) | Section 3 (Strategy column: "significant risk" label) | Which areas are significant risks |
| Section 5 (Risk Response Matrix) | Section 4 (External Confirmations) | Which confirmations are required |
| Section 7 (Overall Summary) | Section 3 (all subsections) | RMM level and approach per area |

## Mandatory WP Quality Standards (Senior Review Requirements)

These standards apply to ALL working papers. They reflect recurring senior review findings.

### QS-1: Risk Response Section (ISA 330.6–7) — MANDATORY on every WP
Every working paper MUST include a **"Risk Response — A4 to Procedures Mapping"** section immediately after the Objective. This maps each assertion's assessed RMM (from A4) to the specific procedure chosen, including:
- Assertion name
- RMM level from A4 (Low / Moderate / High)
- Risk driver (the specific reason from A4)
- Planned response (procedure name)
- Nature / Timing / Extent
- Procedure reference (section number in the WP)

Without this, a reviewer cannot trace risk → response per ISA 330.6–7.

### QS-2: GL Code Accuracy — Verify against TB
All GL codes in lead schedules MUST be verified against the actual trial balance data in `master_data.json`. Never guess or infer GL codes — extract them directly from the source. Cross-reference: `trial_balance.[GL_CODE].description` in master_data.

### QS-3: ISA 520.5 SARP Documentation — All 4 requirements
When using SARP (Substantive Analytical Review Procedures), document ALL four ISA 520.5 requirements:
- **(a) Suitability** — why SARP is appropriate for this assertion
- **(b) Reliability** — source and authenticity of data (original agreement inspected? signed? identity verified?)
- **(c) Precision** — how precise is the expectation (exact/100% for fixed amounts, or range)
- **(d) Acceptable difference** — the investigation threshold amount

### QS-4: 100% Examination vs ISA 530 Sampling — Correct terminology
Audit procedures are designed based on PM (Performance Materiality) per ISA 320.11. When the population of items above PM is small enough for full examination, this is **100% examination per ISA 500**, NOT sampling per ISA 530. For small populations, the auditor may extend examination to items above the trivial threshold for additional assurance. ISA 530 only applies when examining less than 100% of the selected population. Use correct terminology:
- Small populations where full examination is practicable → "100% examination (ISA 500)"
- Large populations requiring selection → "Sampling (ISA 530)" with MUS/judgemental methodology

### QS-5: "Various / Other" Catch-all Items — Must be addressed
Aggregated catch-all GL items (e.g., "Other secretarial charges", "Other general expenses") that appear in the vouching population MUST be explicitly addressed:
- If the catch-all amount **exceeds trivial threshold** → break down into individual testable transactions (raise client query if needed)
- If the catch-all amount is **below trivial** → document as "immaterial aggregated remainder — no further testing required"
- Never present a catch-all item as if it can be vouched to a single invoice

### QS-6: Director Personal Expenditure — Fraud-adjacent risk (ISA 240)
When A4 flags director personal expenditure risk (common in private entities), the TOD vouching procedures MUST include a **business purpose assessment step** (Step 6A) that:
- Assesses whether each expense has a bona fide business purpose
- Flags items that may benefit directors personally (accommodation, vehicle, subscriptions, travel)
- Documents the business nexus for each item tested

### QS-7: SARP Completeness Check — Period coverage
For SARP items with recurring monthly charges, verify that the number of GL postings matches the expected number of months within the FYE period. If a month is missing:
- Identify the gap and assess whether an accrual is needed
- Raise a client query to confirm whether the service continued
- Cross-reference to D8 (accruals) if accrual is proposed

---

## Sampling & Testing Integration (ISA 530)

When an audit area requires sample testing (e.g., C6, D7, E1, E4), do NOT create a separate `-S` companion paper. Instead, **combine everything into the single main working paper**.

### Combined WP Structure:
1.  **Objective** (standard)
2.  **Risk Response — A4 to Procedures Mapping (ISA 330.6–7)** ← MANDATORY (QS-1)
3.  **Lead Schedule** (standard — GL codes verified per QS-2)
4.  **Population Analysis & Testing Strategy** (allocate 100% of population)
5.  **SARP** (if applicable — with ISA 520.5 documentation per QS-3)
6.  **Test of Details / 100% Examination** (correct terminology per QS-4; address catch-alls per QS-5)
7.  **Items Below Trivial** (analytical scan)
8.  **Assertion-Level Testing Summary** (with RMM from A4)
9.  **Conclusion** (with outstanding matters listed)

**Note:** The above sections describe what MUST be covered. In practice, the main WP holds the control sections (1–4, 7–9) while procedure detail (5–6) is split into sub-working papers per the pattern below.

### DEFAULT: Main WP + Sub-Working Paper Structure (C/D/E sections)

**All substantive working papers in sections C, D, and E** MUST follow the main WP + sub-WP hierarchy pattern. This is the **default standard**, not optional.

#### Structure

```
[Ref]_[Area].md                    ← Main WP (control document)
[Ref].1_[Test_Name].md             ← Sub-WP: first substantive test
[Ref].2_[Test_Name].md             ← Sub-WP: second substantive test
[Ref]-S_[Area]_Sampling.md         ← Sampling WP (if MUS/statistical sampling used)
```

#### Examples across C/D/E sections:

```
C1_PPE.md                          ← Main: lead schedule, risk mapping, conclusion
C1.1_PPE_Additions_Vouching.md     ← Sub: vouch additions to SPA/invoice
C1.2_Depreciation_Recalculation.md ← Sub: recalculate depreciation

C9_Cash_and_Bank.md                ← Main: lead schedule, risk mapping, conclusion
C9.1_Bank_Confirmation.md          ← Sub: confirmation procedure + embedded .docx
C9.2_Bank_Reconciliation.md        ← Sub: reconciliation testing

D5_Amount_Due_To_Holding.md        ← Main: lead schedule, risk mapping, conclusion
D5.1_RPT_Confirmation.md           ← Sub: confirmation + balance verification

E4_Administrative_Expenses.md      ← Main: population breakdown, testing allocation
E4.1_SARP_Fixed_Rentals.md         ← Sub: SARP recalculation (ISA 520)
E4.2_100_Percent_Examination.md    ← Sub: vouching / 100% examination
```

#### Main WP contains:
- Objective, scope, standards
- Risk response mapping (A4 → procedures)
- Lead schedule with all line items
- Population breakdown & testing allocation (which items go to which sub-WP)
- Below-trivial scan (items < AMPT)
- Assertion-level conclusion table
- Overall conclusion
- Cross-references to sub-WPs: `→ [C1.1](#awp:C1.1)`, `→ [C1.2](#awp:C1.2)`

#### Each sub-WP contains:
- Frontmatter with `ref: C1.1` and `parent: C1`
- Self-contained objective for that specific test
- Full procedural documentation (the actual audit work)
- Evidence evaluation
- Own conclusion and sign-off block

#### Rules:

1. **Main WP is the control document** — retains lead schedule, risk mapping, assertion summary, conclusion. Procedure sections are replaced with cross-references to sub-WPs
2. **Each sub-WP is self-contained** — has its own frontmatter (`ref: C1.1`, `parent: C1`), header, objective, procedures, conclusion, and sign-off
3. **Naming convention:** `[Ref].[N]_[Descriptive_Name].md` — e.g., `C1.1_PPE_Additions_Vouching.md`
4. **Cross-references use `[C1.1](#awp:C1.1)` links** — the viewer resolves these as clickable navigation
5. **SAMPLING_TABLE and SAMPLES comments** go in the relevant sub-WP (typically the vouching/examination paper), not the main WP
6. **Confirmation .docx files** are embedded in the relevant sub-WP using `/embed-attachment`
7. **Minimum: 1 sub-WP per main WP** — even if only one test, separate the procedure detail from the lead schedule for clean organisation

**Exception — simple WPs:** For very simple areas with a single short procedure (e.g., D1 Share Capital — just verify SSM search), the main WP can include the procedure inline without a sub-WP. Use judgement — if the procedure section is < 30 lines, keep it in the main WP.

---

## MANDATORY: Sub-Working Papers (Vouching Detail Papers)

When the sampling paper (e.g., E4-S) lists individual procedures with refs like E4/1, E4/2, E4/3, etc., you **MUST generate a sub-working paper for each TOD (Test of Details) procedure**. These are the actual vouching documentation papers that record what was inspected and the result.

### When to Generate Sub-Working Papers

Generate sub-WPs for **every TOD procedure** referenced in the sampling/lead schedule paper, specifically:
- Each individual expense item being vouched (E4/1, E4/2, ... E4/N)
- Each receivable confirmation or vouching test (C6/1, C6/2, ... C6/N)
- Each payable confirmation or statement reconciliation (D7/1, D7/2, ... D7/N)
- Each revenue transaction vouched (E1/1, E1/2, ... E1/N)
- Each PPE item inspected/vouched (C1/1, C1/2, ... C1/N)
- Bank confirmation results (C9/1 per bank account)

**Rule:** If a procedure ref like `E4/5` appears in the sampling paper, a corresponding file `E4-5_[Description].md` MUST exist.

### Naming Convention

Files: `[Section]/[Ref]-[SubNum]_[Short_Description].md`

Examples:
- `E_Income_Statement/E4-1_Secretarial_Fee_Vouching.md`
- `E_Income_Statement/E4-5_Agent_Fee_Agreement.md`
- `E_Income_Statement/E4-6_Agent_Fee_Capitalisation.md`
- `C_Assets/C6-1_Debtor_Confirmation_ABC_Trading.md`
- `C_Assets/C9-1_Bank_Confirmation_RHB.md`

### Sub-Working Paper Template

````markdown
---
ref: [REF]/[NUM]
title: [Procedure Description]
section: [SECTION_FOLDER]
parent: [REF]-S
---

# {{company.name}}
## Year End: {{company.year_end_date}}
## Working Paper: [REF]/[NUM] — [Procedure Description]

| | |
|---|---|
| **Prepared by** | {{audit.prepared_by}} |
| **Date** | {{current_date}} |
| **Reviewed by** | {{audit.reviewed_by}} |
| **Date** | |
| **Parent WP** | [REF]-S |

---

### Objective

[State specific objective — e.g., "To inspect the agent fee agreement and verify the fee relates to property purchase facilitation"]

---

### Document(s) Inspected

| # | Document | Source | Date | Amount (RM) |
|---|----------|--------|------|-------------|
| 1 | [e.g., Invoice No. INV-2025-001] | [Client / Third party] | [Date] | {{variable|rm}} |
| 2 | [e.g., Agreement dated...] | [Third party] | [Date] | — |

---

### Procedures Performed & Findings

| # | Procedure | Result | Remark |
|---|-----------|--------|--------|
| 1 | [e.g., Agreed invoice amount to GL entry] | [Agreed / Discrepancy] | [Detail] |
| 2 | [e.g., Verified payee name matches agreement] | [Agreed / Discrepancy] | [Detail] |
| 3 | [e.g., Traced payment to bank statement] | [Agreed / Discrepancy] | [See C9-S] |

---

### Issues Noted

- [ ] None / [Describe issue, impact, and recommendation]

---

### Conclusion

[e.g., "The agent fee of {{soci.agent_fee|rm}} is supported by a valid agreement, relates to property purchase facilitation, and has been correctly recorded as an expense. No exceptions noted."]

---

### Cross-References

- Sampling Paper: [REF]-S
- Lead Schedule: [REF]
- Bank Statement: C9-S
- Risk Assessment: A4
````

### How Sub-WPs Relate to Sampling Papers

The sampling paper (e.g., E4-S) acts as the **index and summary**. Each row in the sampling procedure table references a sub-WP:

```
| Procedure | Ref |
|-----------|-----|
| Inspect agent fee agreement | E4/5 → see E4-5_Agent_Fee_Agreement.md |
| Assess capitalisation | E4/6 → see E4-6_Agent_Fee_Capitalisation.md |
```

The sub-WPs contain the **actual evidence documentation** — what was inspected, what was found, and the conclusion.

### Generation Rules

1. **Group by expense/item** — Multiple procedures for the same expense item can share one sub-WP if they're closely related (e.g., E4/5 inspect agreement + E4/6 capitalisation assessment for the same agent fee → can be one file `E4-5_6_Agent_Fee.md`)
2. **Bank traces go to C9-S** — Don't create separate sub-WPs for "verify payment to bank statement" procedures. Instead, cross-reference to C9-S where all bank traces are documented together
3. **Pre-populate from GL/source docs** — If GL data is available, pre-fill the document inspection details (invoice numbers, amounts, dates) from the general ledger entries
4. **Use {{variables}}** — All monetary amounts must use master_data.json variables, not hardcoded numbers
5. **Include in 00_Index.md** — List all sub-WPs under their parent section in the index

---

## F6 — TB After Adjustment (MANDATORY)

When generating the F6 completion working papers, **always generate `F6_TB_After_Adjustment.xlsx`** alongside the proposed adjustments. This schedule shows the full trial balance with audit adjustments applied.

### Structure (4-column with Dr/Cr)

The Excel file has these column groups:

| Acc No | Description | Original TB Dr | Original TB Cr | Audit Adj Dr | Audit Adj Cr | Adjusted TB Dr | Adjusted TB Cr | AJE Ref |

### Generation Process

1. **Read the original TB** from `source/` using openpyxl — extract all account lines (account code, description, debit, credit)
2. **Read the proposed adjustments** from `F6_4.1_Proposed_Adjustments.xlsx` or from the AJE data used to generate it — map each AJE entry to the affected account codes (Dr and Cr sides)
3. **For existing TB accounts** with adjustments — show the original balance plus the adjustment amount in the Adj columns, resulting adjusted balance, and AJE reference
4. **For new accounts** created by adjustments (e.g., Accruals, new expense accounts not in original TB) — show blank/dash in Original columns, the adjustment amount, and the adjusted balance. Highlight in blue font
5. **Totals row** — Original TB Dr/Cr should balance, Audit Adj Dr/Cr should balance, Adjusted TB Dr/Cr should balance

### Formatting

- Title: `[Company Name]` / `TRIAL BALANCE AFTER AUDIT ADJUSTMENTS` / `AS AT [FYE Date]`
- Header row: light blue fill (`#D9E1F2`), bold, centered
- Group headers row: merged cells for "Original TB (RM)", "Audit Adjustments (RM)", "Adjusted TB (RM)"
- Number format: `#,##0` (no decimals)
- New accounts from adjustments: blue font (`#0000CC`)
- Totals: bold, double-underline border
- Note row: "Blue entries are proposed audit adjustments"
- Column widths: Acc No (14), Description (48), amount columns (16 each), AJE Ref (12)

### Embedding in F6 Working Paper

Add section **4.1A Trial Balance After Audit Adjustments** in `F6_Summary_of_Differences.md`, between section 4.1 (Proposed Adjustments) and section 4.2 (Unadjusted Differences):

```markdown
### 4.1A Trial Balance After Audit Adjustments

<p style="margin: 10px 0;">
<a href="F_Completion/F6_TB_After_Adjustment.xlsx" download style="display: inline-block; padding: 8px 16px; background: #1a73e8; color: #fff; text-decoration: none; border-radius: 6px; font-weight: bold; font-size: 12px;">&#11015; Download F6_TB_After_Adjustment.xlsx</a>
</p>

Summary of the trial balance showing original TB balances, proposed audit adjustments, and the resulting adjusted TB.

| Section | Debit (RM) | Credit (RM) |
|---------|-----------|------------|
| Original TB | [total] | [total] |
| Audit Adjustments | [total] | [total] |
| **Adjusted TB** | **[total]** | **[total]** |
```

---

## Additional References

For detailed WP templates (A1, B1, B2, F2, F7, F8, F9), ISA procedure guides (ISA 505, 540, 550, 570), and the master_data.json variable schema, see the companion reference file: `AWP_REFERENCE.md` in this skill folder.
