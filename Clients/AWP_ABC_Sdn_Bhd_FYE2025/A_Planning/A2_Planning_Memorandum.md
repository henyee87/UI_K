# A2 — Planning Memorandum

| | |
|---|---|
| **Client** | {{company.name}} |
| **Year End** | {{company.financial_year_end}} |
| **Subject** | Audit Planning Memorandum (ISA 300) |
| **W/P Ref** | A2 |
| **Prepared By** | [Preparer] |
| **Date** | 2026-03-15 |
| **Reviewed By** | [Reviewer] |

---

## 1. Executive Summary

{{company.name}} is a property investment and holding company incorporated on {{company.date_of_incorporation}} in Malaysia. This is the **first statutory audit** of the company, covering the period from incorporation to {{company.financial_year_end}} (approximately 17 months).

The company is wholly owned by {{shareholders.shareholder_1.name}}, a foreign holding company. It has no trading revenue and is dependent on funding from its holding company. The entity has **negative equity** of {{sofp.equity.total_equity|rm}}, which raises a material going concern uncertainty.

---

## 2. Understanding the Entity

### 2.1 Business Overview

| Attribute | Detail |
|---|---|
| **Company Name** | {{company.name}} |
| **Registration No.** | {{company.registration_no}} |
| **Date of Incorporation** | {{company.date_of_incorporation}} |
| **Principal Activities** | {{company.nature_of_business}} |
| **Reporting Framework** | {{company.reporting_framework}} |
| **Financial Year End** | {{company.financial_year_end}} |
| **Period Covered** | {{company.period_covered}} |
| **Director** | {{directors.director_1.name}} |
| **Shareholders** | {{shareholders.shareholder_1.name}} ({{shareholders.shareholder_1.percentage}}%) |
| **Bankers** | {{company.bankers}} |
| **Secretary** | {{company.company_secretary}} |
| **Tax Agent** | {{company.tax_agent}} |

### 2.2 Key Financial Highlights

| Item | Amount |
|---|---|
| Total Assets | {{sofp.total_assets|rm}} |
| Total Liabilities | {{sofp.total_liabilities|rm}} |
| Total Equity | {{sofp.equity.total_equity|rm}} |
| Revenue | {{soci.revenue|rm}} |
| Loss for the Period | {{soci.loss_for_the_period|rm}} |
| PPE (Net Book Value) | {{sofp.non_current_assets.total_ppe_nbv|rm}} |
| Amount Due from Related Co | {{sofp.current_assets.amount_due_from_related_company|rm}} |
| Amount Due to Holding Co | {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} |
| Cash and Bank Balances | {{sofp.current_assets.cash_and_bank_balances|rm}} |

### 2.3 Nature of Operations

The company's operations during the period consist of:
- Acquisition of a double-storey cluster house property at {{sofp.non_current_assets.ppe_property_cost|rm}} (land: {{sofp.non_current_assets.ppe_land_cost|rm}}, building: {{sofp.non_current_assets.ppe_building_cost|rm}})
- Acquisition of a motor vehicle (Toyota Alphard) at {{sofp.non_current_assets.ppe_motor_vehicle_cost|rm}}
- Advancing funds to related company {{sofp.current_assets.amount_due_from_related_company_name}} of {{sofp.current_assets.amount_due_from_related_company|rm}}
- Receiving funding from holding company {{sofp.non_current_liabilities.amount_due_to_holding_company_name}} of {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}}
- No trading revenue generated; only interest income of {{soci.other_income.interest_income|rm}}

---

## 3. Identification of Significant Risks

### 3.1 Significant Risks (ISA 315)

| # | Risk | Risk Level | Assertion(s) | W/P Ref |
|---|---|---|---|---|
| 1 | **Going Concern** — Negative equity of {{sofp.equity.total_equity|rm}}; no revenue; dependent on holding company | High | N/A — entity-level | F1 |
| 2 | **Related Party Transactions** — Intercompany balances dominate SOFP; amount due from related co {{sofp.current_assets.amount_due_from_related_company|rm}} and due to holding co {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} | High | Existence, Valuation, Disclosure | C8, D10 |
| 3 | **PPE Valuation** — Property investment {{sofp.non_current_assets.total_ppe_nbv|rm}} is the largest non-current asset | Medium | Valuation, Existence, Rights | C1 |
| 4 | **Director Advance S228** — {{sofp.current_assets.amount_due_from_director|rm}} due from director | Medium | Existence, Compliance | C7 |
| 5 | **Revenue/Fraud Risk (ISA 240)** — Revenue is nil; presumption of fraud risk in revenue recognition is rebutted given property holding nature | Low (rebutted) | N/A | A4 |
| 6 | **Management Override of Controls (ISA 240)** — Always a significant risk | High | All assertions | B2 |

### 3.2 Fraud Risks (ISA 240)

| Risk | Assessment | Response |
|---|---|---|
| Revenue recognition fraud | Rebutted — no trading revenue; entity is a property holding company with only interest income of {{soci.other_income.interest_income|rm}} | Document rebuttal in A4 |
| Management override of controls | Presumed significant risk | Journal entry testing (B2), review of accounting estimates, evaluation of unusual transactions |

---

## 4. Audit Approach

### 4.1 Overall Approach

**Substantive approach** — The company is a small private entity with limited formal internal controls. A fully substantive audit approach is adopted. No reliance will be placed on internal controls.

### 4.2 Materiality

| Level | Basis | Amount |
|---|---|---|
| Planning Materiality (PM) | {{audit.materiality.planning_materiality_percentage}}% of {{audit.materiality.benchmark}} | {{audit.materiality.planning_materiality|rm}} |
| Performance Materiality | {{audit.materiality.performance_materiality_percentage}}% of PM | {{audit.materiality.performance_materiality|rm}} |
| Trivial Threshold | {{audit.materiality.trivial_threshold_percentage}}% of PM | {{audit.materiality.trivial_threshold|rm}} |

**Benchmark rationale:** Total assets selected as the benchmark because the entity has no revenue and is in a net liability position. Total assets ({{sofp.total_assets|rm}}) best represents the scale of the entity's activities, being driven primarily by property investment and intercompany balances.

### 4.3 Key Audit Matters

| # | Matter | Planned Procedures | W/P Ref |
|---|---|---|---|
| 1 | Going concern assessment | Obtain letter of financial support from holding company; review cash flow projections; assess ability to continue operations for 12 months from reporting date | F1 |
| 2 | PPE — property & motor vehicle | Verify title deeds; agree to SPA; recalculate depreciation; assess impairment indicators | C1 |
| 3 | Related party balances & transactions | Obtain confirmations; review intercompany reconciliations; assess recoverability; review terms and conditions | C8, D10 |
| 4 | Director advance — S228 compliance | Verify board resolution; assess compliance with S228 Companies Act 2016; confirm terms | C7 |
| 5 | Bank and cash | Obtain bank confirmation from RHB Bank; perform bank reconciliation review | C9 |
| 6 | Administrative expenses | Vouch significant items to supporting documents; analytical review of expense categories | E4 |

---

## 5. Planned Procedures by Section

| Section | Key Procedures | W/P Ref |
|---|---|---|
| **A — Planning** | Engagement acceptance, risk assessment, materiality, strategy | A1–A7 |
| **B — Internal Control** | ICQ (limited), journal entry testing, walkthrough | B1–B4 |
| **C — Assets** | PPE verification (C1), other receivables (C7), RPT assets (C8), bank (C9) | C1–C10 |
| **D — Liabilities & Equity** | Share capital (D1), retained earnings (D3), amount due to holding co (D5/D10), other payables (D8) | D1–D12 |
| **E — Income Statement** | Interest income (E3), administrative expenses (E4) | E1–E8 |
| **F — Completion** | Going concern (F1), subsequent events (F2), RPT disclosure (F3), analytical review (F5) | F1–F9 |

---

## 6. Engagement Team & Timetable

### 6.1 Engagement Team

| Role | Name | Responsibilities |
|---|---|---|
| Engagement Partner | [Name] | Overall quality, opinion, review |
| Engagement Manager | [Name] | Planning, supervision, review |
| Audit Senior | [Name] | Fieldwork execution, working papers |
| Audit Associate | [Name] | Supporting procedures, vouching |

### 6.2 Key Dates

| Milestone | Planned Date | Actual Date |
|---|---|---|
| Engagement acceptance | [Date] | |
| Planning completed | [Date] | |
| Fieldwork start | [Date] | |
| Fieldwork completion | [Date] | |
| Draft report issued | [Date] | |
| Final report signed | [Date] | |
| Statutory deadline (SSM) | Within 6 months of FYE | |

---

## 7. Communication Plan

| Communication | Recipient | Timing |
|---|---|---|
| Engagement letter | {{directors.director_1.name}} | Before commencement |
| PBC request list | Client / {{company.accounting_firm}} | At planning |
| Audit queries | Client / {{company.accounting_firm}} | During fieldwork |
| Management representation letter | {{directors.director_1.name}} | At completion |
| Draft financial statements | {{directors.director_1.name}} | Before signing |
| Audit report | Members of {{company.name}} | At signing |

---

## 8. Conclusion

The planning memorandum documents the overall audit strategy and plan for the statutory audit of {{company.name}} for the financial period ended {{company.financial_year_end}}. Key areas of audit focus are going concern, related party transactions, PPE valuation, and director advance compliance.

A fully substantive approach will be adopted given the entity's size and nature. The audit will be conducted in accordance with ISA as adopted in Malaysia.

| | |
|---|---|
| **Prepared by** | [Signature / Date] |
| **Reviewed by** | [Signature / Date] |
