# F8 - Completion Checklist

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

To ensure all required audit procedures have been completed and all ISA requirements have been addressed before the audit opinion is issued.

## 2. Standards

| Standard | Requirement |
|----------|-------------|
| ISA 220 | Quality control for an audit |
| ISA 230 | Audit documentation |
| ISA 700 | Forming an opinion on financial statements |
| ISA 260 | Communication with those charged with governance |

---

## 3. Pre-Engagement & Planning

| # | Item | ISA | Status | WP Ref | Notes |
|---|------|-----|--------|--------|-------|
| 1 | Engagement letter signed by client | ISA 210 | [ ] Done / [ ] Pending | A1 | Must be signed before substantive work |
| 2 | Independence confirmed | ISA 220 | [ ] Done / [ ] Pending | — | No threats identified |
| 3 | Planning memorandum completed | ISA 300 | [ ] Done / [ ] Pending | A2 | |
| 4 | Understanding of entity and environment | ISA 315 | [ ] Done / [ ] Pending | A3 | |
| 5 | Risk assessment completed (assertion-level) | ISA 315 | [ ] Done / [ ] Pending | A4 | |
| 6 | Audit strategy documented | ISA 300 | [ ] Done / [ ] Pending | A5 | |
| 7 | Materiality determined | ISA 320 | [ ] Done / [ ] Pending | A5 | Planning Materiality: {{audit.materiality.planning_materiality|rm}}, PM: {{audit.materiality.performance_materiality|rm}} |
| 8 | Time budget prepared | ISA 300 | [ ] Done / [ ] Pending | A6 | |
| 9 | Predecessor auditor (ISA 510) | ISA 510 | [ ] N/A | — | Maiden audit — no predecessor |
| 10 | Fraud risk assessment | ISA 240 | [ ] Done / [ ] Pending | A4/B2 | Revenue fraud rebutted (no revenue); management override always present |

## 4. Internal Controls & Journal Entry Testing

| # | Item | ISA | Status | WP Ref | Notes |
|---|------|-----|--------|--------|-------|
| 11 | Internal control questionnaire | ISA 315 | [ ] Done / [ ] Pending | B1 | |
| 12 | Journal entry testing (management override) | ISA 240 | [ ] Done / [ ] Pending | B2 | Mandatory on every engagement |
| 13 | Walkthrough of significant processes | ISA 315 | [ ] Done / [ ] Pending | B3 | |
| 14 | Control deficiencies identified and communicated | ISA 265 | [ ] Done / [ ] Pending | B4 | |

## 5. Substantive Testing — Assets

| # | Item | ISA | Status | WP Ref | Notes |
|---|------|-----|--------|--------|-------|
| 15 | PPE — existence, valuation, depreciation | ISA 500/540 | [ ] Done / [ ] Pending | C1 | Property + motor vehicle |
| 16 | Deposits and prepayments | ISA 500 | [ ] Done / [ ] Pending | C4 | |
| 17 | Related party receivables (director, related co) | ISA 550 | [ ] Done / [ ] Pending | C5 | |
| 18 | Other receivables | ISA 500 | [ ] Done / [ ] Pending | C6 | Debit balance in creditor |
| 19 | Cash and bank — confirmation, reconciliation | ISA 505 | [ ] Done / [ ] Pending | C9 | RHB Bank |
| 20 | Tax recoverable | ISA 500 | [ ] Done / [ ] Pending | C10 | N/A — nil balance |

## 6. Substantive Testing — Liabilities & Equity

| # | Item | ISA | Status | WP Ref | Notes |
|---|------|-----|--------|--------|-------|
| 21 | Share capital — SSM verification | ISA 500/505 | [ ] Done / [ ] Pending | D1 | |
| 22 | Retained earnings — roll forward | ISA 500 | [ ] Done / [ ] Pending | D3 | |
| 23 | Amount due to holding company — confirmation | ISA 550/505 | [ ] Done / [ ] Pending | D5 | {{sofp.amount_due_to_holding_company|rm}} |
| 24 | Other payables and accruals — completeness | ISA 500 | [ ] Done / [ ] Pending | D8 | Proposed accruals {{accruals_proposed.total|rm}} |

## 7. Substantive Testing — Income Statement

| # | Item | ISA | Status | WP Ref | Notes |
|---|------|-----|--------|--------|-------|
| 25 | Revenue (nil — rebuttal of ISA 240 presumption) | ISA 240 | [ ] Done / [ ] Pending | — | No revenue — fraud risk rebutted |
| 26 | Other income — interest income | ISA 500 | [ ] Done / [ ] Pending | E3 | {{soci.interest_income|rm}} |
| 27 | Administrative expenses — analytical review & vouching | ISA 520/500 | [ ] Done / [ ] Pending | E4 | 19 expense line items |
| 28 | Tax expense (nil) | ISA 500/540 | [ ] Done / [ ] Pending | E8 | Loss position — nil tax |

## 8. Completion Procedures

| # | Item | ISA | Status | WP Ref | Notes |
|---|------|-----|--------|--------|-------|
| 29 | **Going concern assessment** | ISA 570 | [ ] Done / [ ] Pending | **F1** | **CRITICAL** — net liability; financial support letter required |
| 30 | **Financial support letter obtained** | ISA 570 | [ ] Done / [ ] **PENDING** | F1 | From {{related_parties.holding_company.name}} |
| 31 | Subsequent events review | ISA 560 | [ ] Done / [ ] Pending | F2 | Up to date of audit report |
| 32 | Related party transactions — completeness | ISA 550 | [ ] Done / [ ] Pending | F3 | 3 related parties identified |
| 33 | Commitments and contingencies | ISA 501 | [ ] Done / [ ] Pending | F4 | |
| 34 | Overall analytical review | ISA 520 | [ ] Done / [ ] Pending | F5 | |
| 35 | Summary of audit differences | ISA 450 | [ ] Done / [ ] Pending | F6 | {{accruals_proposed.total|rm}} proposed |
| 36 | **Management representation letter signed** | ISA 580 | [ ] Done / [ ] **PENDING** | **F7** | Must be dated same as audit report |
| 37 | **Audit report drafted** | ISA 700 | [ ] Done / [ ] **PENDING** | **F9** | EOM paragraph for going concern |

## 9. Confirmations

| # | Confirmation | ISA | Sent? | Response? | Alternative Procedures? |
|---|-------------|-----|-------|-----------|------------------------|
| 38 | Bank confirmation (RHB) | ISA 505 | [ ] | [ ] | [ ] |
| 39 | Holding company confirmation | ISA 505/550 | [ ] | [ ] | [ ] |
| 40 | Related company confirmation | ISA 505/550 | [ ] | [ ] | [ ] |
| 41 | Director confirmation | ISA 550 | [ ] | [ ] | [ ] |
| 42 | Legal confirmation (if lawyer engaged) | ISA 501 | [ ] | [ ] | [ ] |
| 43 | SSM company search obtained | ISA 500 | [ ] | [ ] | N/A |

## 10. Financial Statements & Disclosures

| # | Item | Status | Notes |
|---|------|--------|-------|
| 44 | Financial statements reviewed for compliance with MPERS | [ ] Done / [ ] Pending | |
| 45 | All notes to FS reviewed for accuracy | [ ] Done / [ ] Pending | |
| 46 | Going concern disclosure adequate | [ ] Done / [ ] Pending | Material uncertainty — see F1 |
| 47 | RPT disclosures per MPERS s.33 complete | [ ] Done / [ ] Pending | See F3 |
| 48 | Tax disclosures per MPERS s.29 complete | [ ] Done / [ ] Pending | See E8 |
| 49 | PPE disclosures per MPERS s.17 complete | [ ] Done / [ ] Pending | See C1 |
| 50 | Directors' report reviewed | [ ] Done / [ ] Pending | G1 |
| 51 | Statement by directors reviewed | [ ] Done / [ ] Pending | T8 template |
| 52 | Financial statements agree to TB | [ ] Done / [ ] Pending | Verified |

## 11. Communications

| # | Item | ISA | Status | Notes |
|---|------|-----|--------|-------|
| 53 | Communicate significant findings to TCWG | ISA 260 | [ ] Done / [ ] Pending | |
| 54 | Communicate uncorrected misstatements to TCWG | ISA 450 | [ ] Done / [ ] Pending | {{accruals_proposed.total|rm}} |
| 55 | Communicate control deficiencies | ISA 265 | [ ] Done / [ ] Pending | |
| 56 | Management letter issued (if applicable) | — | [ ] Done / [ ] N/A | T15 template |

## 12. Quality Control

| # | Item | ISA | Status | Notes |
|---|------|-----|--------|-------|
| 57 | Engagement partner review of all critical WPs | ISA 220 | [ ] Done / [ ] Pending | F1 (going concern), D5, F3 |
| 58 | Hot review / EQCR (if applicable) | ISA 220 | [ ] Done / [ ] N/A | Assess whether engagement meets EQCR criteria |
| 59 | All open queries resolved | — | [ ] Done / [ ] Pending | See H2 Query Log |
| 60 | All PBC items received | — | [ ] Done / [ ] Pending | See H1 PBC Checklist |
| 61 | Audit file documentation complete | ISA 230 | [ ] Done / [ ] Pending | 60-day assembly deadline |

## 13. Final Sign-Off

### Critical Items Before Signing Audit Report

| # | Item | Status | Responsible |
|---|------|--------|-------------|
| A | **Financial support letter from holding company** | [ ] **OBTAINED** / [ ] PENDING | Engagement Partner |
| B | **Management representation letter signed** | [ ] **OBTAINED** / [ ] PENDING | Director |
| C | **Subsequent events review completed to report date** | [ ] **COMPLETED** / [ ] PENDING | Engagement Team |
| D | **All uncorrected misstatements communicated** | [ ] **DONE** / [ ] PENDING | Engagement Partner |
| E | **Going concern disclosure adequate** | [ ] **CONFIRMED** / [ ] PENDING | Engagement Partner |
| F | **Engagement partner satisfied with overall conclusion** | [ ] **YES** / [ ] PENDING | [SIGNING PARTNER] |

### Audit Opinion Assessment

| Factor | Assessment |
|--------|-----------|
| Type of opinion expected | **Unmodified with Emphasis of Matter** (going concern material uncertainty) |
| Basis for EOM | Material uncertainty re: going concern — net liability position, no revenue, dependent on holding company |
| ISA 570.22 | EOM paragraph titled "Material Uncertainty Related to Going Concern" |
| Any scope limitations? | [ ] No / [ ] Yes — [detail] |
| Any disagreements with management? | [ ] No / [ ] Yes — [detail] |

## 14. Conclusion

The completion checklist identifies the following **critical outstanding items** that must be resolved before the audit report can be issued:

1. **Financial support letter from {{related_parties.holding_company.name}}** — CRITICAL for going concern
2. **Management representation letter** — must be signed and dated same as audit report
3. **All confirmations** — bank, holding company, related company, director
4. **Subsequent events review** — must be updated to date of audit report
5. **Engagement partner review** — final review of all working papers

Subject to satisfactory completion of the above items, the audit opinion is expected to be **unmodified with an Emphasis of Matter paragraph** regarding the material uncertainty related to going concern.

---

| **Prepared by** | **Reviewed by** |
|-----------------|-----------------|
| {{audit.preparer}} | {{audit.reviewer}} |
| Date: {{current_date}} | Date: |
