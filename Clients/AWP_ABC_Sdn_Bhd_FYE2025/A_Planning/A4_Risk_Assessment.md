# A4 - Risk Assessment (ISA 315)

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

To identify and assess the risks of material misstatement (RMM) at the financial statement level and the assertion level for all significant classes of transactions, account balances, and disclosures in accordance with **ISA 315 (Revised 2019) — Identifying and Assessing the Risks of Material Misstatement**.

## 2. Financial Statement Level Risks

| # | Risk | Description | IR | CR | RMM | ISA Ref | Response |
|---|------|-------------|----|----|-----|---------|----------|
| FS-1 | **Going concern** | Net liability position of {{sofp.net_assets|rm}}, no revenue, dependent on holding company funding of {{sofp.amount_due_to_holding_company|rm}} | High | High | **High** | ISA 570 | Financial support letter, cash flow review, disclosure assessment ([F1](#awp:F1)) |
| FS-2 | **Management override** | Sole director, concentrated authority, no segregation of duties — presumed significant risk | High | High | **High** | ISA 240.31 | Journal entry testing ([B2](#awp:B2)), estimates review, unusual transactions |
| FS-3 | **Related party pervasiveness** | Related party balances dominate the balance sheet — holding co {{sofp.amount_due_to_holding_company|rm}}, related co {{sofp.amount_due_from_related_company|rm}}, director {{sofp.amount_due_from_director|rm}} | High | Moderate | **High** | ISA 550 | Confirmations, agreement review, arm's length assessment ([F3](#awp:F3)) |
| FS-4 | **Maiden audit** | No prior period audit history, first-time adoption of MPERS, no opening balance verification needed | Moderate | Moderate | **Moderate** | ISA 510 | Verify incorporation, assess all accounting policies |
| FS-5 | **Outsourced accounting** | Financial records maintained by {{company.accountant}} — reliance on service organisation | Low | Low | **Low** | ISA 402 | Assess competence, reconcile to source documents |

## 3. Assertion-Level Risk Assessment

### Legend
- **IR** = Inherent Risk (High / Moderate / Low)
- **CR** = Control Risk (High / Moderate / Low)
- **RMM** = Risk of Material Misstatement (High / Moderate / Low)

**Balance Sheet Assertions:**
**E** = Existence, **C** = Completeness, **A** = Accuracy/Valuation, **R** = Rights & Obligations, **P** = Presentation & Disclosure

**Income Statement Assertions:**
**O** = Occurrence, **CO** = Completeness, **AC** = Accuracy, **CU** = Cut-off, **CL** = Classification

---

### 3.1 NON-CURRENT ASSETS

#### C1 — Property, Plant and Equipment: Property ({{sofp.ppe_property_nbv|rm}})

| Assertion | IR | CR | RMM | Key Risk | Audit Response |
|-----------|----|----|-----|----------|----------------|
| **Existence** | Moderate | Moderate | Moderate | Property may not physically exist or may not be as described | Verify via SPA and title deed |
| **Completeness** | Low | Moderate | Low | All property costs may not be capitalised; acquisition costs components | Analytical review |
| **Accuracy/Valuation** | Moderate | Moderate | Moderate | Depreciation calculation — first year, rate appropriateness; potential impairment | Recalculate depreciation |
| **Rights & Obligations** | **High** | Moderate | **High** | Title may not be in company name; maiden acquisition | Obtain title search |
| **Presentation** | Low | Low | Low | Classification between land and building; cost model disclosure | Analytical review |

**Significant risk?** No, but Rights & Obligations is HIGH due to maiden acquisition — enhanced procedures on title verification.

#### C1 — Property, Plant and Equipment: Motor Vehicle ({{sofp.ppe_mv_nbv|rm}})

| Assertion | IR | CR | RMM | Key Risk | Audit Response |
|-----------|----|----|-----|----------|----------------|
| **Existence** | Low | Moderate | Low | Vehicle may not exist | Analytical review |
| **Completeness** | Low | Low | Low | All costs capitalised | Analytical review |
| **Accuracy/Valuation** | Moderate | Moderate | Moderate | Straight line 20% — appropriateness of rate and method | Recalculate depreciation |
| **Rights & Obligations** | Moderate | Moderate | Moderate | Registered owner may differ | Verify JPJ registration |
| **Presentation** | Low | Low | Low | Correct classification | Analytical review |

---

### 3.2 CURRENT ASSETS

#### C5 — Amount Due from Related Company ({{sofp.amount_due_from_related_company|rm}})

| Assertion | IR | CR | RMM | Key Risk | Audit Response |
|-----------|----|----|-----|----------|----------------|
| **Existence** | **High** | **High** | **High** | Balance may not be genuine; intercompany manipulation risk | Direct confirmation |
| **Completeness** | Moderate | Moderate | Moderate | Additional advances may be unrecorded | Direct confirmation |
| **Accuracy/Valuation** | **High** | **High** | **High** | Recoverability of {{sofp.amount_due_from_related_company|rm}} — counterparty financial health unknown | Impairment assessment |
| **Rights & Obligations** | **High** | Moderate | **High** | No formal agreement may exist; terms not at arm's length | Obtain loan agreement |
| **Presentation** | Moderate | Low | Moderate | Related party disclosure per MPERS Section 33; current vs non-current | Review MPERS Section 33 disclosure |

**Significant risk?** YES — existence and valuation are HIGH. Material balance with related party, no formal agreement terms confirmed.

#### C5 — Amount Due from Director ({{sofp.amount_due_from_director|rm}})

| Assertion | IR | CR | RMM | Key Risk | Audit Response |
|-----------|----|----|-----|----------|----------------|
| **Existence** | Moderate | Moderate | Moderate | Advance may not be genuine | Direct confirmation |
| **Completeness** | Low | Moderate | Low | Additional amounts may exist | Analytical review |
| **Accuracy/Valuation** | Moderate | Moderate | Moderate | Recoverability; interest-free loan | Direct confirmation |
| **Rights & Obligations** | **High** | Moderate | **High** | S228 Companies Act 2016 compliance — loans to directors | Verify S228 compliance |
| **Presentation** | **High** | Moderate | **High** | MPERS Section 33 mandatory disclosure; S228 disclosure | Review MPERS Section 33 disclosure |

**Significant risk?** No, but qualitatively significant due to S228 and related party nature.

#### C6 — Other Receivables ({{sofp.other_receivables|rm}})

| Assertion | IR | CR | RMM | Key Risk | Audit Response |
|-----------|----|----|-----|----------|----------------|
| **Existence** | Moderate | Moderate | Moderate | Debit balance in creditor account may not represent genuine receivable | Confirm with supplier |
| **Completeness** | Low | Low | Low | Standard | Analytical review |
| **Accuracy/Valuation** | **High** | Moderate | **High** | Recoverability of {{sofp.other_receivables|rm}} — unusual debit balance in creditor | Confirm with supplier |
| **Rights & Obligations** | Moderate | Low | Moderate | Right to recover overpayment | Review agreement |
| **Presentation** | Moderate | Low | Moderate | Classification as receivable vs offset | Review MPERS classification |

#### C4 — Deposits and Prepayments ({{sofp.deposits_and_prepayments|rm}})

| Assertion | IR | CR | RMM | Key Risk | Audit Response |
|-----------|----|----|-----|----------|----------------|
| **Existence** | Low | Low | Low | Deposits and prepayments may not be valid | Analytical review |
| **Completeness** | Low | Low | Low | Standard | Analytical review |
| **Accuracy/Valuation** | Low | Low | Low | Below PM — limited risk | Analytical review |
| **Rights & Obligations** | Low | Low | Low | Recoverability of deposits | Analytical review |
| **Presentation** | Low | Low | Low | Current vs non-current classification | Analytical review |

#### C9 — Cash and Bank Balances ({{sofp.cash_and_bank_balances|rm}})

| Assertion | IR | CR | RMM | Key Risk | Audit Response |
|-----------|----|----|-----|----------|----------------|
| **Existence** | Low | Low | Low | Bank balance verified via confirmation | Analytical review |
| **Completeness** | Moderate | Moderate | Moderate | Undisclosed bank accounts | Bank confirmation |
| **Accuracy/Valuation** | Low | Low | Low | Bank reconciliation reviewed | Analytical review |
| **Rights & Obligations** | Low | Low | Low | Verify no liens or restrictions | Analytical review |
| **Presentation** | Low | Low | Low | Standard | Analytical review |
| **Cutoff** | Moderate | Moderate | Moderate | Year-end cutoff — transactions around {{company.financial_year_end}} | Review bank statement cutoff |

---

### 3.3 EQUITY

#### D1 — Share Capital ({{sofp.share_capital|rm}})

| Assertion | IR | CR | RMM | Key Risk | Audit Response |
|-----------|----|----|-----|----------|----------------|
| **Existence** | Low | Low | Low | Shares may not be validly issued | Analytical review |
| **Completeness** | Low | Low | Low | All share issues recorded | Analytical review |
| **Accuracy** | Low | Low | Low | Correct number and par value | Analytical review |
| **Rights & Obligations** | Low | Low | Low | Shareholders correctly recorded | Analytical review |
| **Presentation** | Moderate | Low | Moderate | Disclosure of authorised vs issued | Review MPERS Section 22 disclosure |

#### D3 — Retained Earnings / Accumulated Losses ({{sofp.retained_earnings|rm}})

| Assertion | IR | CR | RMM | Key Risk | Audit Response |
|-----------|----|----|-----|----------|----------------|
| **Existence/Accuracy** | Low | Low | Low | Maiden year — equals current year P&L | Analytical review |
| **Completeness** | Low | Low | Low | All items passed through P&L | Analytical review |
| **Presentation** | Moderate | Low | Moderate | Negative equity disclosure; going concern impact | Review MPERS disclosure |

---

### 3.4 LIABILITIES

#### D5 — Amount Due to Holding Company ({{sofp.amount_due_to_holding_company|rm}})

| Assertion | IR | CR | RMM | Key Risk | Audit Response |
|-----------|----|----|-----|----------|----------------|
| **Existence** | Moderate | Moderate | Moderate | Balance may be overstated | Direct confirmation |
| **Completeness** | **High** | **High** | **High** | Additional amounts may exist; unrecorded funding | Direct confirmation |
| **Accuracy/Valuation** | Moderate | Moderate | Moderate | Correct recording of all funding injections | Direct confirmation |
| **Rights & Obligations** | **High** | Moderate | **High** | Terms of funding not formalised; interest-free — fair value implications | Obtain agreement |
| **Presentation** | **High** | Moderate | **High** | Current vs non-current; demand feature; going concern nexus; MPERS Section 33 | Review MPERS Section 33 disclosure |

**Significant risk?** YES — completeness is HIGH. This is the primary funding source; any understatement directly impacts going concern assessment.

#### D8 — Other Payables and Accruals ({{accruals_proposed.total|rm}})

| Assertion | IR | CR | RMM | Key Risk | Audit Response |
|-----------|----|----|-----|----------|----------------|
| **Existence** | Low | Low | Low | Accruals may be overstated | Analytical review |
| **Completeness** | **High** | **High** | **High** | Proposed accruals of {{accruals_proposed.total|rm}} may not be posted; other unrecorded liabilities | Search for unrecorded liabilities |
| **Accuracy** | Moderate | Moderate | Moderate | Accrual estimates — salary, audit fee, tax fee | Recalculate estimates |
| **Presentation** | Low | Low | Low | Standard | Analytical review |

---

### 3.5 INCOME STATEMENT

#### E3 — Other Income ({{soci.other_income|rm}})

| Assertion | IR | CR | RMM | Key Risk | Audit Response |
|-----------|----|----|-----|----------|----------------|
| **Occurrence** | Low | Low | Low | Interest income may be fictitious | Analytical review |
| **Completeness** | Moderate | Moderate | Moderate | All interest income recorded | Recalculate expected interest |
| **Accuracy** | Low | Low | Low | Below PM | Analytical review |
| **Cutoff** | Low | Low | Low | Standard | Analytical review |
| **Presentation** | Low | Low | Low | Classification as other income | Analytical review |

#### E4 — Administrative Expenses ({{soci.administrative_expenses|rm}})

| Assertion | IR | CR | RMM | Key Risk | Audit Response |
|-----------|----|----|-----|----------|----------------|
| **Occurrence** | Moderate | Moderate | Moderate | Expenses may include personal expenditure of director | Vouch to supporting documents |
| **Completeness** | Moderate | Moderate | Moderate | Expenses may be incomplete (proposed accruals) | Recalculate accruals |
| **Accuracy** | Low | Moderate | Low | Standard | Analytical review |
| **Cutoff** | Moderate | Moderate | Moderate | Maiden year — period allocation | Review cutoff |
| **Classification** | Moderate | Low | Moderate | Expenses correctly classified as administrative | Review classification |
| **Presentation** | Low | Low | Low | Adequate breakdown in notes | Analytical review |

##### Expense Detail — Items Above Trivial Threshold ({{audit.materiality.trivial_threshold|rm}})

| Expense | Amount | Risk | Procedure |
|---------|--------|------|-----------|
| Depreciation | {{soci.expenses_detail.depreciation|rm}} | Moderate | Recalculate; verify rates and method |
| Secretarial fee | {{soci.expenses_detail.secretarial_fee|rm}} | Low | Vouch to {{company.company_secretary}} invoices |
| Agent fee | {{soci.expenses_detail.agent_fee|rm}} | Low | Vouch to invoices; verify nature |
| Hostel rental | {{soci.expenses_detail.hostel_rental|rm}} | Low | Review purpose; verify arm's length |
| Road tax & insurance | {{soci.expenses_detail.road_tax_insurance|rm}} | Low | Vouch to JPJ/insurance documents |
| Design fee | {{soci.expenses_detail.design_fee|rm}} | Low | Vouch to invoices; assess if should be capitalised |
| Rental of MV | {{soci.expenses_detail.rental_motor_vehicle|rm}} | Moderate | Verify nature vs owned vehicle; arm's length |
| General expenses | {{soci.expenses_detail.general_expenses|rm}} | Moderate | Review composition; verify business purpose |
| Subscription fee | {{soci.expenses_detail.subscription_fee|rm}} | Low | Vouch to invoices |
| Maintenance & sinking fund | {{soci.expenses_detail.maintenance_sinking_fund|rm}} | Low | Vouch to management corp invoices |

## 4. Significant Risks Summary

| # | Significant Risk | Assertion | Balance/Area | RMM | WP Ref |
|---|-----------------|-----------|--------------|-----|--------|
| 1 | **Going concern** | N/A — pervasive | Financial statements as a whole | **High** | [F1](#awp:F1) |
| 2 | **Management override of controls** | All | All journal entries, estimates | **High** | [B2](#awp:B2) |
| 3 | **Related party — existence of related co receivable** | Existence | C5 — {{sofp.amount_due_from_related_company|rm}} | **High** | [C5](#awp:C5) |
| 4 | **Related party — valuation of related co receivable** | Valuation | C5 — {{sofp.amount_due_from_related_company|rm}} | **High** | [C5](#awp:C5) |
| 5 | **Completeness of holding company liability** | Completeness | D5 — {{sofp.amount_due_to_holding_company|rm}} | **High** | [D5](#awp:D5) |
| 6 | **Related party transactions — arm's length** | All | All RPT balances | **High** | [F3](#awp:F3) |

## 5. Risk Response Matrix (ISA 330 Linkage)

| Risk # | Significant Risk | Planned Response | Nature | Timing | Extent |
|--------|-----------------|-----------------|--------|--------|--------|
| 1 | Going concern | Obtain financial support letter | Substantive | Year-end | Full |
| 2 | Management override | Journal entry testing | Substantive | Full period | Full — all entries |
| 3 | RPT existence — related co | Direct confirmation | Substantive | Year-end | 100% |
| 4 | RPT valuation — related co | Impairment assessment | Substantive | Year-end | Full |
| 5 | Holding co liability completeness | Direct confirmation | Substantive | Year-end | 100% |
| 6 | RPT arm's length | Review agreement terms | Substantive | Year-end | All transactions |

## 6. Fraud Risk Assessment (ISA 240)

| Risk Factor | Assessment | Fraud Risk | Response |
|-------------|------------|------------|----------|
| Revenue fraud presumption | **Not applicable** — no revenue | N/A | Reassess when revenue commences |
| Management override | Sole director, concentrated authority | **High** | JE testing ([B2](#awp:B2)), estimates review |
| Related party manipulation | Material intercompany balances | **Elevated** | Confirmations, scrutiny of terms |
| Asset misappropriation | Property and motor vehicle | **Low** | Title verification, physical existence |
| Payroll fraud | {{payroll.total_employees}} employees | **Low-Moderate** | Payroll verification to EPF records |

## 7. Overall Risk Assessment Summary

| Area | WP Ref | Balance | RMM | Approach |
|------|--------|---------|-----|----------|
| PPE — Property | [C1](#awp:C1) | {{sofp.ppe_property_nbv|rm}} | Moderate-High | Title search; recalculate depreciation |
| PPE — Motor Vehicle | [C1](#awp:C1) | {{sofp.ppe_mv_nbv|rm}} | Moderate | JPJ registration; recalculate depreciation |
| Deposits & Prepayments | [C4](#awp:C4) | {{sofp.deposits_and_prepayments|rm}} | Low | Analytical review |
| Related Co Receivable | [C5](#awp:C5) | {{sofp.amount_due_from_related_company|rm}} | **High** | Direct confirmation; impairment assessment |
| Director's Account | [C5](#awp:C5) | {{sofp.amount_due_from_director|rm}} | High | Direct confirmation; verify S228 |
| Other Receivables | [C6](#awp:C6) | {{sofp.other_receivables|rm}} | High | Confirm with supplier |
| Cash and Bank | [C9](#awp:C9) | {{sofp.cash_and_bank_balances|rm}} | Low | Bank confirmation |
| Share Capital | [D1](#awp:D1) | {{sofp.share_capital|rm}} | Low | Analytical review |
| Retained Earnings | [D3](#awp:D3) | {{sofp.retained_earnings|rm}} | Low | Analytical review |
| Holding Co Payable | [D5](#awp:D5) | {{sofp.amount_due_to_holding_company|rm}} | **High** | Direct confirmation |
| Other Payables | [D8](#awp:D8) | {{accruals_proposed.total|rm}} | High | Search for unrecorded liabilities |
| Other Income | [E3](#awp:E3) | {{soci.other_income|rm}} | Low | Recalculate expected interest |
| Admin Expenses | [E4](#awp:E4) | {{soci.administrative_expenses|rm}} | Moderate | Vouch to supporting documents |
| Going Concern | [F1](#awp:F1) | N/A | **High** | Obtain financial support letter |

<!-- SIGNOFF:{"preparer":{"name":"CWK","date":"2026-03-17"},"reviews":[]} -->