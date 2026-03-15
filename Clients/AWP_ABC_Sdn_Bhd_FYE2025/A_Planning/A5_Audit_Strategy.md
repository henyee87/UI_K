# A5 — Audit Strategy & Detailed Audit Plan

| | |
|---|---|
| **Client** | {{company.name}} |
| **Year End** | {{company.financial_year_end}} |
| **Subject** | Overall Audit Strategy & Detailed Audit Plan (ISA 300) |
| **W/P Ref** | A5 |
| **Prepared By** | [Preparer] |
| **Date** | 2026-03-15 |
| **Reviewed By** | [Reviewer] |

---

## 1. Overall Audit Strategy

### 1.1 Scope

| Parameter | Detail |
|---|---|
| **Entity** | {{company.name}} |
| **Period** | {{company.period_covered}} |
| **Type** | Statutory audit — Section 266, Companies Act 2016 |
| **Framework** | {{company.reporting_framework}} |
| **Standards** | ISA as adopted in Malaysia |
| **First year audit** | Yes — no predecessor auditor |

### 1.2 Audit Approach — Fully Substantive

A **fully substantive approach** is adopted for this engagement. No reliance is placed on internal controls.

**Rationale:**
- Single director — no segregation of duties
- Accounting outsourced to {{company.accounting_firm}}
- No formal internal control framework
- Small entity with limited transaction volume
- Cost-effective given entity size

### 1.3 Materiality

| Level | Amount | Basis |
|---|---|---|
| Planning Materiality | {{audit.materiality.planning_materiality|rm}} | {{audit.materiality.planning_materiality_percentage}}% of total assets ({{sofp.total_assets|rm}}) |
| Performance Materiality | {{audit.materiality.performance_materiality|rm}} | {{audit.materiality.performance_materiality_percentage}}% of PM |
| Trivial Threshold | {{audit.materiality.trivial_threshold|rm}} | {{audit.materiality.trivial_threshold_percentage}}% of PM |

### 1.4 Key Areas of Focus

Ranked by risk level (refer A4 for full risk assessment):

| Priority | Area | Risk Level | Key Concern |
|---|---|---|---|
| 1 | Going concern | HIGH | Negative equity {{sofp.equity.total_equity\|rm}}; no revenue |
| 2 | Related party transactions & balances | HIGH | Intercompany balances dominate SOFP |
| 3 | PPE — rights and valuation | HIGH | Property {{sofp.non_current_assets.ppe_property_nbv\|rm}} + vehicle {{sofp.non_current_assets.ppe_motor_vehicle_nbv\|rm}} |
| 4 | Director advance — S228 | HIGH | Compliance risk on {{sofp.current_assets.amount_due_from_director\|rm}} |
| 5 | Management override of controls | HIGH | Presumed per ISA 240 |
| 6 | Administrative expenses | MEDIUM-HIGH | Verify nature and authorisation |
| 7 | Cash and bank | MEDIUM | Standard verification |

---

## 2. Detailed Audit Plan — Procedures by Section

### 2.1 Section A — Planning

| W/P Ref | Procedure | Status |
|---|---|---|
| A1 | Engagement acceptance and terms | [ ] |
| A2 | Planning memorandum | [ ] |
| A3 | Understanding of entity and environment | [ ] |
| A4 | Assertion-level risk assessment | [ ] |
| A5 | Audit strategy and plan (this document) | [ ] |
| A6 | Time budget | [ ] |
| A7 | Permanent file | [ ] |

---

### 2.2 Section B — Internal Control

| W/P Ref | Procedure | Objective | Status |
|---|---|---|---|
| B1 | Internal control questionnaire | Document understanding of controls (limited) | [ ] |
| B2 | Journal entry testing (ISA 240) | Test for management override — select and test journal entries throughout the period | [ ] |
| B3 | Walkthrough | Walkthrough key transaction cycles (property acquisition, intercompany transfers, payments) | [ ] |
| B4 | Control deficiencies | Document and communicate deficiencies to management | [ ] |

---

### 2.3 Section C — Assets

#### C1 — Property, Plant and Equipment ({{sofp.non_current_assets.total_ppe_nbv|rm}})

| # | Procedure | Assertion | Risk Ref |
|---|---|---|---|
| 1 | Obtain PPE schedule; agree to TB and GL | Accuracy | A4-2.2 |
| 2 | Verify property cost to Sale and Purchase Agreement (SPA) | Existence, Accuracy | A4-2.2 |
| 3 | Inspect land title / strata title — confirm registered in {{company.name}} | Rights & Obligations | A4-2.2 |
| 4 | Perform SSM charge search — check for encumbrances | Rights & Obligations | A4-2.2 |
| 5 | Verify motor vehicle cost to purchase invoice and JPJ registration | Existence, Rights | A4-2.2 |
| 6 | Recalculate depreciation: building at {{ppe_schedule.building.depr_rate}}%, vehicle at {{ppe_schedule.motor_vehicle.depr_rate}}% | Accuracy | A4-2.2 |
| 7 | Confirm land is not depreciated (freehold) | Accuracy | A4-2.2 |
| 8 | Assess impairment indicators — compare NBV to estimated market value | Valuation | A4-2.2 |
| 9 | Review MPERS Section 17 disclosure requirements | Presentation | A4-2.2 |

#### C7 — Other Receivables, Deposits & Prepayments

| # | Procedure | Assertion | Risk Ref |
|---|---|---|---|
| 1 | Obtain schedule of other receivables ({{sofp.current_assets.other_receivables|rm}}); agree to TB | Accuracy | A4-2.6 |
| 2 | Verify nature of other receivables — reclassification review (noted as potential reclassification from creditors code) | Classification | A4-2.6 |
| 3 | Vouch deposits ({{deposits_prepayments.deposits.total_deposits|rm}}) to agreements/receipts | Existence | A4-2.6 |
| 4 | Verify prepayments ({{deposits_prepayments.prepayments.total_prepayments|rm}}) — recalculate amortisation | Accuracy | A4-2.6 |
| 5 | Verify director advance ({{sofp.current_assets.amount_due_from_director|rm}}) to bank statement | Existence | A4-2.4 |
| 6 | **S228 compliance check** — obtain board/members' resolution for director advance | Compliance | A4-2.4 |
| 7 | Assess recoverability of all receivable balances | Valuation | A4-2.6 |

#### C8 — Related Party Transactions (Asset Side)

| # | Procedure | Assertion | Risk Ref |
|---|---|---|---|
| 1 | Obtain schedule of amount due from {{sofp.current_assets.amount_due_from_related_company_name}} ({{sofp.current_assets.amount_due_from_related_company|rm}}) | Accuracy | A4-2.3 |
| 2 | Send intercompany confirmation to {{sofp.current_assets.amount_due_from_related_company_name}} | Existence | A4-2.3 |
| 3 | Investigate reconciliation difference (RM 8,100 between L3 schedule and TB) | Accuracy | A4-2.3 |
| 4 | Review bank statements for intercompany transfers — verify occurrence | Occurrence | A4-2.3 |
| 5 | Obtain loan agreement / board resolution — review terms and conditions | Rights | A4-2.3 |
| 6 | Assess recoverability — review financial position of related company | Valuation | A4-2.3 |
| 7 | Evaluate whether interest should be imputed on interest-free loans (MPERS Section 11/12) | Valuation | A4-2.3 |
| 8 | Ensure complete RPT disclosure per MPERS Section 33 | Disclosure | A4-2.3 |

#### C9 — Cash and Bank Balances ({{sofp.current_assets.cash_and_bank_balances|rm}})

| # | Procedure | Assertion | Risk Ref |
|---|---|---|---|
| 1 | Obtain bank confirmation from {{company.bankers}} | Existence, Completeness | A4-2.5 |
| 2 | Obtain and review bank reconciliation at year end | Accuracy | A4-2.5 |
| 3 | Test reconciling items — verify outstanding cheques and deposits | Accuracy | A4-2.5 |
| 4 | Verify cash in hand ({{sofp.current_assets.cash_in_hand|rm}}) — cash count or representation | Existence | A4-2.5 |
| 5 | Review for any additional bank accounts not disclosed | Completeness | A4-2.5 |
| 6 | Review bank confirmation for charges, liens, pledges | Rights | A4-2.5 |

---

### 2.4 Section D — Liabilities & Equity

#### D1 — Share Capital ({{sofp.equity.share_capital|rm}})

| # | Procedure | Assertion |
|---|---|---|
| 1 | Agree share capital to SSM records, Constitution, and Form 9 | Existence, Accuracy |
| 2 | Verify {{shareholders.shareholder_1.shares}} shares issued to {{shareholders.shareholder_1.name}} | Completeness |
| 3 | Review MPERS disclosure requirements | Presentation |

#### D3 — Retained Earnings ({{sofp.equity.retained_earnings|rm}})

| # | Procedure | Assertion |
|---|---|---|
| 1 | First period — opening RE is nil; agree closing RE to loss for the period | Accuracy |
| 2 | Verify no dividends declared (company has accumulated losses) | Completeness |

#### D8 — Other Payables and Accruals

| # | Procedure | Assertion |
|---|---|---|
| 1 | Obtain schedule of other payables and accruals | Accuracy |
| 2 | Vouch significant accruals to supporting documents | Existence |
| 3 | Assess completeness — review post year-end payments, unrecorded liabilities | Completeness |
| 4 | Verify payroll accruals (salary, EPF, SOCSO, EIS, PCB) | Accuracy |

#### D10 — Amount Due to Holding Company ({{sofp.non_current_liabilities.amount_due_to_holding_company|rm}})

| # | Procedure | Assertion | Risk Ref |
|---|---|---|---|
| 1 | Send intercompany confirmation to {{sofp.non_current_liabilities.amount_due_to_holding_company_name}} | Existence | A4-2.7 |
| 2 | Review bank statements for receipts from holding company | Occurrence | A4-2.7 |
| 3 | Obtain loan agreement / terms — verify repayment terms | Classification | A4-2.7 |
| 4 | **Obtain letter of financial support** — critical for going concern | Classification, Going Concern | A4-2.7 |
| 5 | Assess whether fair value adjustment is required (interest-free loan, MPERS S11/12) | Valuation | A4-2.7 |
| 6 | Verify non-current classification — evidence of no demand within 12 months | Classification | A4-2.7 |
| 7 | Ensure complete RPT disclosure | Disclosure | A4-2.7 |

---

### 2.5 Section E — Income Statement

#### E3 — Other Income ({{soci.other_income.total_other_income|rm}})

| # | Procedure | Assertion |
|---|---|---|
| 1 | Agree interest income ({{soci.other_income.interest_income|rm}}) to bank statements / interest certificates | Occurrence, Accuracy |
| 2 | Review for completeness — any other income not recorded | Completeness |

#### E4 — Administrative Expenses ({{soci.administrative_expenses.total_administrative_expenses|rm}})

| # | Procedure | Assertion |
|---|---|---|
| 1 | Obtain expense analysis; agree to TB | Accuracy |
| 2 | Analytical review — review each expense line for reasonableness over the 17-month period | Occurrence |
| 3 | Vouch items exceeding performance materiality ({{audit.materiality.performance_materiality|rm}}) to supporting invoices | Occurrence, Accuracy |
| 4 | Recalculate depreciation ({{soci.administrative_expenses.depreciation|rm}}) — cross-reference to C1 | Accuracy |
| 5 | Review nature of expenses — identify any capital items incorrectly expensed | Classification |
| 6 | Verify payroll costs and statutory contributions compliance | Compliance |
| 7 | Review expenses for personal expenditure of director | Occurrence |

---

### 2.6 Section F — Completion

| W/P Ref | Procedure | Key Focus |
|---|---|---|
| F1 | Going concern assessment | Obtain financial support letter from {{shareholders.shareholder_1.name}}; assess cash flow projections; evaluate 12-month assessment from year end; consider adequacy of disclosure |
| F2 | Subsequent events review | Review events after {{company.financial_year_end}} to audit report date; inquire of management |
| F3 | Related party disclosure | Ensure complete MPERS Section 33 disclosure of all RPT — holding company, related company, director |
| F4 | Commitments and contingencies | Inquire of management; review minutes and agreements |
| F5 | Overall analytical review | Final analytical review of financial statements — assess overall consistency and reasonableness |
| F6 | Summary of audit differences | Accumulate misstatements; evaluate effect on financial statements relative to materiality |
| F7 | Management representation letter | Obtain signed MRL covering all key representations |
| F8 | Completion checklist | Ensure all procedures completed; all queries resolved |
| F9 | Audit report | Draft audit opinion — consider going concern modification |

---

## 3. Audit Procedures Summary — By Assertion

| Assertion | Key Accounts | Procedures |
|---|---|---|
| **Existence** | PPE, bank, related party balances, director advance | Title inspection, bank confirmation, intercompany confirmation, physical verification |
| **Completeness** | Liabilities, expenses, RPT disclosure | Post year-end review, search for unrecorded liabilities, disclosure checklist |
| **Accuracy** | All balances | Agree to supporting documents, recalculate, reconcile |
| **Valuation** | PPE, related party receivables | Impairment assessment, recoverability review, market value comparison |
| **Rights & Obligations** | PPE, bank | Title verification, SSM charge search, bank confirmation for liens |
| **Cut-off** | Expenses, income | Review transactions around year end |
| **Classification** | Holding company balance, expenses | Verify current/non-current classification; capital vs revenue |
| **Presentation & Disclosure** | All areas | MPERS checklist, RPT disclosure, going concern disclosure |

---

## 4. Use of Experts

| Expert | Purpose | Required? |
|---|---|---|
| Property valuer | PPE impairment assessment | To assess — only if impairment indicators exist |
| Tax specialist | Tax computation review, deferred tax assessment | May be required — review capital allowance computation |
| Legal counsel | S228 compliance, property title review | May be required if compliance issues arise |

---

## 5. Conclusion

The overall audit strategy and detailed audit plan have been established in accordance with ISA 300. The audit will adopt a fully substantive approach, with focus on the significant risks identified in A4: going concern, related party transactions, PPE valuation, director advance compliance, and management override of controls.

This plan will be updated as the audit progresses if new information comes to light.

| | |
|---|---|
| **Prepared by** | [Signature / Date] |
| **Reviewed by** | [Signature / Date] |
