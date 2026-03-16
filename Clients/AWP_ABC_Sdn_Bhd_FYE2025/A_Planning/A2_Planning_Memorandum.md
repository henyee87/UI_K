# A2 - Planning Memorandum

| Field | Detail |
|-------|--------|
| **Client** | {{company.name}} |
| **Year End** | {{company.financial_year_end}} |
| **Prepared by** | {{audit.preparer}} |
| **Date** | {{current_date}} |
| **Reviewed by** | {{audit.reviewer}} |
| **Review Date** | |

---

## 1. Objective

To document the overall audit strategy and plan for the audit of {{company.name}} for the financial period ended {{company.financial_year_end}} in accordance with **ISA 300 — Planning an Audit of Financial Statements**.

This is a **maiden audit** — the first financial period since incorporation. There are no prior year comparatives and no predecessor auditor.

## 2. Engagement Overview

| Item | Detail |
|------|--------|
| **Client** | {{company.name}} ({{company.registration_number}}) |
| **Financial year end** | {{company.financial_year_end}} |
| **Period covered** | {{company.period_description}} |
| **Reporting framework** | {{company.reporting_framework}} |
| **Nature of business** | {{company.nature_of_business}} |
| **Engagement type** | Maiden statutory audit |
| **Auditor** | {{audit.audit_firm}} |
| **Engagement partner** | {{audit.engagement_partner}} |

## 3. Client Background

### 3.1 Company Profile

{{company.name}} is a private limited company incorporated in Malaysia under the Companies Act 2016. The company is principally engaged in {{company.nature_of_business}}.

Key facts:
- **Registered address:** {{company.business_address}}
- **Company secretary:** {{company.company_secretary}}
- **External accountant:** {{company.accountant}}
- **Banker:** {{company.banker}}
- **Director:** Tan Leng Zai (sole director)
- **Employees:** {{payroll.total_employees}} staff

### 3.2 Ownership Structure

| Shareholder | Type | Holding |
|-------------|------|---------|
| ABC Holding Co., Ltd | Holding company | [TO BE CONFIRMED] |
| Long Xiongying | Individual | [TO BE CONFIRMED] |

### 3.3 Financial Highlights (First Financial Period)

| Item | Amount |
|------|--------|
| **Total assets** | {{sofp.total_assets|rm}} |
| **Total liabilities** | {{sofp.total_liabilities|rm}} |
| **Total equity** | {{sofp.total_equity|rm}} |
| **Net (liability) position** | {{sofp.net_assets|rm}} |
| **Revenue** | {{soci.revenue|rm}} |
| **Loss before tax** | {{soci.loss_before_tax|rm}} |
| **Loss after tax** | {{soci.loss_after_tax|rm}} |

### 3.4 Key Financial Characteristics

- **No revenue** — the company has not commenced revenue-generating activities
- **Net liability position** — total liabilities exceed total assets; equity is negative at {{sofp.total_equity|rm}}
- **Funded by holding company** — amount due to ABC Holding Co., Ltd of {{sofp.amount_due_to_holding_company|rm}} represents the primary source of funding
- **Property investment** — significant PPE balance of {{sofp.ppe_total_nbv|rm}} comprising property and motor vehicle
- **Heavy related party transactions** — amounts due from related company {{sofp.amount_due_from_related_company|rm}} and director {{sofp.amount_due_from_director|rm}}

## 4. Materiality

| Component | Value | Basis |
|-----------|-------|-------|
| **Benchmark** | {{audit.materiality.benchmark}} | {{audit.materiality.basis_justification}} |
| **Benchmark value** | {{audit.materiality.benchmark_value|rm}} | |
| **Percentage applied** | {{audit.materiality.percentage}}% | |
| **Planning materiality (PM)** | {{audit.materiality.planning_materiality|rm}} | |
| **Performance materiality** | {{audit.materiality.performance_materiality|rm}} | 75% of PM |
| **Trivial threshold (AMPT)** | {{audit.materiality.trivial_threshold|rm}} | 5% of PM |

Refer to WP **A3_Materiality** for full calculation and justification.

## 5. Significant Risks Identified

| # | Risk | ISA Reference | Impact | WP Ref |
|---|------|---------------|--------|--------|
| 1 | **Going concern** — net liability position, no revenue, dependent on holding company | ISA 570 | High | F1 |
| 2 | **Related party transactions** — material balances with holding co ({{sofp.amount_due_to_holding_company|rm}}), related co ({{sofp.amount_due_from_related_company|rm}}), director ({{sofp.amount_due_from_director|rm}}) | ISA 550 | High | C5, D5, F3 |
| 3 | **Management override of controls** (presumed risk) | ISA 240 | High | B2 |
| 4 | **Property valuation** — maiden year, large acquisition at {{sofp.ppe_property_cost|rm}} | ISA 540 | Moderate | C1 |
| 5 | **Completeness of liabilities** — potential unrecorded accruals, proposed adjustments of {{accruals_proposed.total|rm}} | ISA 315 | Moderate | D8 |

## 6. Audit Strategy and Approach

### 6.1 Overall Strategy

Given the maiden audit nature and size of the entity:
- **Substantive approach** — primarily substantive testing with limited reliance on internal controls
- **Focus areas** — going concern assessment, related party verification, property valuation
- **Journal entry testing** — mandatory ISA 240 procedures for management override
- **Confirmations** — bank, related party, and creditor confirmations required

### 6.2 Approach by Audit Area

| Section | Area | Balance | Approach | Key Procedures |
|---------|------|---------|----------|----------------|
| **C1** | PPE — Property | {{sofp.ppe_property_nbv|rm}} | Substantive | Verify SPA, title, physical existence, depreciation recalc |
| **C1** | PPE — Motor Vehicle | {{sofp.ppe_mv_nbv|rm}} | Substantive | Verify registration, insurance, depreciation recalc |
| **C4** | Deposits & Prepayments | {{sofp.deposits_and_prepayments|rm}} | Substantive | Vouch to agreements/invoices, assess recoverability |
| **C5** | Related Party Receivables | {{sofp.amount_due_from_related_company|rm}} | Substantive | Confirmation, review agreements, assess recoverability |
| **C5** | Director's Account | {{sofp.amount_due_from_director|rm}} | Substantive | Confirmation, S228 compliance, disclosure |
| **C6** | Other Receivables | {{sofp.other_receivables|rm}} | Substantive | Verify nature (debit creditor balance), recoverability |
| **C9** | Cash and Bank | {{sofp.cash_and_bank_balances|rm}} | Substantive | Bank confirmation, reconciliation, cutoff |
| **D1** | Share Capital | {{sofp.share_capital|rm}} | Substantive | SSM confirmation, verify share register |
| **D5** | Amount Due to Holding Co | {{sofp.amount_due_to_holding_company|rm}} | Substantive | Confirmation, review agreements, going concern linkage |
| **D8** | Other Payables & Accruals | {{accruals_proposed.total|rm}} | Substantive | Review proposed accruals, completeness search |
| **E3** | Other Income | {{soci.other_income|rm}} | Substantive | Verify interest income to bank statements |
| **E4** | Admin Expenses | {{soci.administrative_expenses|rm}} | Substantive | Analytical review, vouch material items |
| **F1** | Going Concern | N/A | Assessment | Financial support letter, cash flow forecast, indicators |

### 6.3 Areas Not Applicable / Skipped

| Area | Reason |
|------|--------|
| Revenue / COGS | Nil balance — no revenue-generating activities |
| Inventory | Not applicable — property/investment holding |
| Trade Receivables | Nil — no revenue |
| Trade Payables | Nil — only related party payables |
| Borrowings / HP / Lease | Nil balances |
| Selling & Distribution Expenses | Nil |
| Tax Expense / Deferred Tax | Nil — losses carried forward |

## 7. Engagement Team

| Role | Name | Responsibilities |
|------|------|-----------------|
| Engagement Partner | {{audit.engagement_partner}} | Overall supervision, key judgements, sign-off |
| Engagement Manager | {{audit.engagement_manager}} | Review, quality control, client liaison |
| Audit Senior / Preparer | {{audit.preparer}} | Fieldwork, working papers, draft reports |

## 8. Key Dates and Timeline

| Milestone | Target Date |
|-----------|-------------|
| Planning and risk assessment | [TO BE DETERMINED] |
| Issue PBC list to client | [TO BE DETERMINED] |
| Fieldwork commencement | [TO BE DETERMINED] |
| Fieldwork completion | [TO BE DETERMINED] |
| Draft financial statements | [TO BE DETERMINED] |
| Manager review | [TO BE DETERMINED] |
| Partner review | [TO BE DETERMINED] |
| Issue audit report | [TO BE DETERMINED] |
| File assembly deadline (ISA 230) | 60 days after audit report date |

## 9. Communication Plan

| Communication | Recipient | Timing |
|--------------|-----------|--------|
| Engagement letter (A1) | Board of Directors | Before fieldwork |
| PBC list (H1) | Management / Accountant | Before fieldwork |
| Audit queries (H2) | Management / {{company.accountant}} | During fieldwork |
| Control deficiencies | Those Charged with Governance | At completion |
| Management letter | Board of Directors | At completion |
| Management representation letter (F7) | Director — Tan Leng Zai | Before audit report |
| Audit report (F9) | Members | At completion |

## 10. Use of Experts and Service Organisations

| Area | Expert / Service Org | Purpose |
|------|---------------------|---------|
| Accounting | {{company.accountant}} | Preparation of financial records and trial balance |
| Company secretary | {{company.company_secretary}} | Statutory compliance, corporate records |
| Property valuation | Not engaged | Consider necessity if impairment indicators present |

**Note:** As accounting is outsourced to {{company.accountant}}, consider the impact on internal controls (ISA 402 — Audit Considerations Relating to an Entity Using a Service Organisation).

## 11. Maiden Audit — Special Considerations

| Area | Consideration | Approach |
|------|--------------|----------|
| **Opening balances** | No opening balances (first period from incorporation) | Verify date of incorporation with SSM |
| **Accounting policies** | First-time adoption of MPERS | Review appropriateness of all policies selected |
| **Estimates** | Depreciation rates, useful lives — first time established | Assess reasonableness against industry norms |
| **Predecessor auditor** | None | No communication required |
| **Going concern** | Heightened risk — no track record | Enhanced procedures — financial support letter required |
| **Related parties** | Material from inception — unusual for new company | Thorough investigation of nature and business rationale |

---

**Cross-references:**
- A1 — Engagement Letter
- A3 — Materiality Calculation
- A4 — Risk Assessment
- A5 — Audit Strategy
- A6 — Time Budget
- F1 — Going Concern

**Status:** [ ] Draft | [ ] Reviewed | [ ] Approved
