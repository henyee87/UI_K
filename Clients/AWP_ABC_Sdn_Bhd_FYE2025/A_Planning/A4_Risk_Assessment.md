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
| FS-1 | **Going concern** | Net liability position of {{sofp.net_assets|rm}}, no revenue, dependent on holding company funding of {{sofp.amount_due_to_holding_company|rm}} | High | High | **Significant** | ISA 570 | Financial support letter, cash flow review, disclosure assessment (F1) |
| FS-2 | **Management override** | Sole director, concentrated authority, no segregation of duties — presumed significant risk | High | High | **Significant** | ISA 240.31 | Journal entry testing (B2), estimates review, unusual transactions |
| FS-3 | **Related party pervasiveness** | Related party balances dominate the balance sheet — holding co {{sofp.amount_due_to_holding_company|rm}}, related co {{sofp.amount_due_from_related_company|rm}}, director {{sofp.amount_due_from_director|rm}} | High | Moderate | **Significant** | ISA 550 | Confirmations, agreement review, arm's length assessment (F3) |
| FS-4 | **Maiden audit** | No prior period audit history, first-time adoption of MPERS, no opening balance verification needed | Moderate | Moderate | **Moderate** | ISA 510 | Verify incorporation, assess all accounting policies |
| FS-5 | **Outsourced accounting** | Financial records maintained by {{company.accountant}} — reliance on service organisation | Low | Low | **Low** | ISA 402 | Assess competence, reconcile to source documents |

## 3. Assertion-Level Risk Assessment — Balance Sheet Items

### Legend
- **IR** = Inherent Risk (High / Moderate / Low)
- **CR** = Control Risk (High / Moderate / Low)
- **RMM** = Risk of Material Misstatement (Significant / High / Moderate / Low)
- Assertions: **E** = Existence, **C** = Completeness, **A** = Accuracy/Valuation, **R** = Rights & Obligations, **P** = Presentation & Disclosure

---

### 3.1 NON-CURRENT ASSETS

#### C1 — Property, Plant and Equipment: Property ({{sofp.ppe_property_nbv|rm}})

| Assertion | IR | CR | RMM | Key Risk | Audit Response |
|-----------|----|----|-----|----------|----------------|
| **Existence** | Moderate | Moderate | Moderate | Property may not physically exist or may not be as described | Physical inspection or site visit confirmation; verify via SPA and title |
| **Completeness** | Low | Moderate | Low | All property costs may not be capitalised; acquisition costs components | Vouch all SPA components (land, building, legal fees, levies) to invoices |
| **Accuracy/Valuation** | Moderate | Moderate | Moderate | Depreciation calculation — first year, rate appropriateness; potential impairment | Recalculate depreciation (building 2% SL, land nil); assess impairment indicators |
| **Rights & Obligations** | **High** | Moderate | **High** | Title may not be in company name; maiden acquisition | Obtain title search / SPA; confirm registered owner; verify stamp duty |
| **Presentation** | Low | Low | Low | Classification between land and building; cost model disclosure | Review MPERS Section 17 disclosure requirements |

**Significant risk?** No, but Rights & Obligations is HIGH due to maiden acquisition — enhanced procedures on title verification.

#### C1 — Property, Plant and Equipment: Motor Vehicle ({{sofp.ppe_mv_nbv|rm}})

| Assertion | IR | CR | RMM | Key Risk | Audit Response |
|-----------|----|----|-----|----------|----------------|
| **Existence** | Low | Moderate | Low | Vehicle may not exist | Inspect registration card (JPJ), verify VG7733 plate |
| **Completeness** | Low | Low | Low | All costs capitalised | Vouch purchase price + plate cost to invoice |
| **Accuracy/Valuation** | Moderate | Moderate | Moderate | Reducing balance 20% — appropriateness of rate and method | Recalculate depreciation; assess reasonableness vs industry norm |
| **Rights & Obligations** | Moderate | Moderate | Moderate | Registered owner may differ | Verify JPJ registration in company name; check for encumbrances |
| **Presentation** | Low | Low | Low | Correct classification | Review MPERS disclosure |

---

### 3.2 CURRENT ASSETS

#### C5 — Amount Due from Related Company ({{sofp.amount_due_from_related_company|rm}})

| Assertion | IR | CR | RMM | Key Risk | Audit Response |
|-----------|----|----|-----|----------|----------------|
| **Existence** | **High** | **High** | **Significant** | Balance may not be genuine; intercompany manipulation risk | Direct confirmation with {{related_parties.related_company.name}}; review GL detail |
| **Completeness** | Moderate | Moderate | Moderate | Additional advances may be unrecorded | Review bank statements for unrecorded transfers |
| **Accuracy/Valuation** | **High** | **High** | **Significant** | Recoverability of {{sofp.amount_due_from_related_company|rm}} — counterparty financial health unknown | Obtain financial statements of related co; impairment assessment |
| **Rights & Obligations** | **High** | Moderate | **High** | No formal agreement may exist; terms not at arm's length | Obtain loan agreement; assess interest-free terms |
| **Presentation** | Moderate | Low | Moderate | Related party disclosure per MPERS Section 33; current vs non-current | Assess classification; full disclosure of terms and conditions |

**Significant risk?** YES — existence and valuation are SIGNIFICANT. Material balance with related party, no formal agreement terms confirmed.

#### C5 — Amount Due from Director ({{sofp.amount_due_from_director|rm}})

| Assertion | IR | CR | RMM | Key Risk | Audit Response |
|-----------|----|----|-----|----------|----------------|
| **Existence** | Moderate | Moderate | Moderate | Advance may not be genuine | Direct confirmation with director; review GL |
| **Completeness** | Low | Moderate | Low | Additional amounts may exist | Review bank statements |
| **Accuracy/Valuation** | Moderate | Moderate | Moderate | Recoverability; interest-free loan | Assess director's ability to repay |
| **Rights & Obligations** | **High** | Moderate | **High** | S228 Companies Act 2016 compliance — loans to directors | Verify S228 compliance; board resolution |
| **Presentation** | **High** | Moderate | **High** | MPERS Section 33 mandatory disclosure; S228 disclosure | Full disclosure of amount, terms, and S228 compliance |

**Significant risk?** No, but qualitatively significant due to S228 and related party nature.

#### C6 — Other Receivables ({{sofp.other_receivables|rm}})

| Assertion | IR | CR | RMM | Key Risk | Audit Response |
|-----------|----|----|-----|----------|----------------|
| **Existence** | Moderate | Moderate | Moderate | Debit balance in creditor account may not represent genuine receivable | Verify nature — overpayment to DE Creative Art Design |
| **Completeness** | Low | Low | Low | Standard | Review creditor aging report |
| **Accuracy/Valuation** | **High** | Moderate | **High** | Recoverability of {{sofp.other_receivables|rm}} — unusual debit balance in creditor | Investigate nature of debit balance; confirm with supplier; assess recovery |
| **Rights & Obligations** | Moderate | Low | Moderate | Right to recover overpayment | Review contracts/agreements |
| **Presentation** | Moderate | Low | Moderate | Classification as receivable vs offset | Assess appropriateness of presentation |

#### C4 — Deposits and Prepayments ({{sofp.deposits_and_prepayments|rm}})

| Assertion | IR | CR | RMM | Key Risk | Audit Response |
|-----------|----|----|-----|----------|----------------|
| **Existence** | Low | Low | Low | Deposits and prepayments may not be valid | Vouch to agreements and invoices |
| **Completeness** | Low | Low | Low | Standard | Review for unrecorded items |
| **Accuracy/Valuation** | Low | Low | Low | Below PM — limited risk | Verify amounts to source documents |
| **Rights & Obligations** | Low | Low | Low | Recoverability of deposits | Assess refundability |
| **Presentation** | Low | Low | Low | Current vs non-current classification | Review nature and timing |

#### C9 — Cash and Bank Balances ({{sofp.cash_and_bank_balances|rm}})

| Assertion | IR | CR | RMM | Key Risk | Audit Response |
|-----------|----|----|-----|----------|----------------|
| **Existence** | Low | Low | Low | Bank balance verified via confirmation | Bank confirmation letter to {{company.banker}} |
| **Completeness** | Moderate | Moderate | Moderate | Undisclosed bank accounts | Confirmation to cover all accounts; SSM search |
| **Accuracy/Valuation** | Low | Low | Low | Bank reconciliation reviewed | Verify reconciliation; test reconciling items |
| **Rights & Obligations** | Low | Low | Low | Verify no liens or restrictions | Bank confirmation to include restrictions/charges |
| **Presentation** | Low | Low | Low | Standard | Verify cash equivalents definition |
| **Cutoff** | Moderate | Moderate | Moderate | Year-end cutoff — transactions around {{company.financial_year_end}} | Review last bank statement entries before/after year end |

---

### 3.3 EQUITY

#### D1 — Share Capital ({{sofp.share_capital|rm}})

| Assertion | IR | CR | RMM | Key Risk | Audit Response |
|-----------|----|----|-----|----------|----------------|
| **Existence** | Low | Low | Low | Shares may not be validly issued | SSM search; verify share register |
| **Completeness** | Low | Low | Low | All share issues recorded | SSM annual return |
| **Accuracy** | Low | Low | Low | Correct number and par value | Verify to Form 24/SSM records |
| **Rights & Obligations** | Low | Low | Low | Shareholders correctly recorded | Verify share register |
| **Presentation** | Moderate | Low | Moderate | Disclosure of authorised vs issued | MPERS Section 22 compliance |

#### D3 — Retained Earnings / Accumulated Losses ({{sofp.retained_earnings|rm}})

| Assertion | IR | CR | RMM | Key Risk | Audit Response |
|-----------|----|----|-----|----------|----------------|
| **Existence/Accuracy** | Low | Low | Low | Maiden year — equals current year P&L | Verify computation = loss after tax |
| **Completeness** | Low | Low | Low | All items passed through P&L | Cross-check to SOCI |
| **Presentation** | Moderate | Low | Moderate | Negative equity disclosure; going concern impact | Adequate disclosure of net liability position |

---

### 3.4 LIABILITIES

#### D5 — Amount Due to Holding Company ({{sofp.amount_due_to_holding_company|rm}})

| Assertion | IR | CR | RMM | Key Risk | Audit Response |
|-----------|----|----|-----|----------|----------------|
| **Existence** | Moderate | Moderate | Moderate | Balance may be overstated | Direct confirmation with {{related_parties.holding_company.name}} |
| **Completeness** | **High** | **High** | **Significant** | Additional amounts may exist; unrecorded funding | Review bank statements for all receipts from holding co; GL completeness |
| **Accuracy/Valuation** | Moderate | Moderate | Moderate | Correct recording of all funding injections | Reconcile to bank statements and holding company records |
| **Rights & Obligations** | **High** | Moderate | **High** | Terms of funding not formalised; interest-free — fair value implications | Obtain agreement/terms; assess MPERS Section 11 requirements |
| **Presentation** | **High** | Moderate | **High** | Current vs non-current; demand feature; going concern nexus; MPERS Section 33 | Assess classification; ensure full related party disclosure |

**Significant risk?** YES — completeness is SIGNIFICANT. This is the primary funding source; any understatement directly impacts going concern assessment.

#### D8 — Other Payables and Accruals ({{accruals_proposed.total|rm}})

| Assertion | IR | CR | RMM | Key Risk | Audit Response |
|-----------|----|----|-----|----------|----------------|
| **Existence** | Low | Low | Low | Accruals may be overstated | Vouch to subsequent payments/invoices |
| **Completeness** | **High** | **High** | **High** | Proposed accruals of {{accruals_proposed.total|rm}} may not be posted; other unrecorded liabilities | Search for unrecorded liabilities; review post year-end payments |
| **Accuracy** | Moderate | Moderate | Moderate | Accrual estimates — salary, audit fee, tax fee | Verify reasonableness of estimates |
| **Presentation** | Low | Low | Low | Standard | Review classification |

---

### 3.5 INCOME STATEMENT

#### E3 — Other Income ({{soci.other_income|rm}})

| Assertion | IR | CR | RMM | Key Risk | Audit Response |
|-----------|----|----|-----|----------|----------------|
| **Occurrence** | Low | Low | Low | Interest income may be fictitious | Trace to bank statements |
| **Completeness** | Moderate | Moderate | Moderate | All interest income recorded | Recalculate expected interest; compare to bank |
| **Accuracy** | Low | Low | Low | Below PM | Verify to bank interest certificates |
| **Cutoff** | Low | Low | Low | Standard | Review period of interest |
| **Presentation** | Low | Low | Low | Classification as other income | Verify MPERS presentation |

#### E4 — Administrative Expenses ({{soci.administrative_expenses|rm}})

| Assertion | IR | CR | RMM | Key Risk | Audit Response |
|-----------|----|----|-----|----------|----------------|
| **Occurrence** | Moderate | Moderate | Moderate | Expenses may include personal expenditure of director | Review nature of expenses; professional scepticism |
| **Completeness** | Moderate | Moderate | Moderate | Expenses may be incomplete (proposed accruals) | Review post year-end invoices; accruals completeness |
| **Accuracy** | Low | Moderate | Low | Standard | Analytical review; vouch items above performance materiality |
| **Cutoff** | Moderate | Moderate | Moderate | Maiden year — period allocation | Review for pre-incorporation expenses |
| **Classification** | Moderate | Low | Moderate | Expenses correctly classified as administrative | Review nature; ensure no capital items expensed |
| **Presentation** | Low | Low | Low | Adequate breakdown in notes | MPERS disclosure requirements |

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
| 1 | **Going concern** | N/A — pervasive | Financial statements as a whole | **Significant** | F1 |
| 2 | **Management override of controls** | All | All journal entries, estimates | **Significant** | B2 |
| 3 | **Related party — existence of related co receivable** | Existence | C5 — {{sofp.amount_due_from_related_company|rm}} | **Significant** | C5 |
| 4 | **Related party — valuation of related co receivable** | Valuation | C5 — {{sofp.amount_due_from_related_company|rm}} | **Significant** | C5 |
| 5 | **Completeness of holding company liability** | Completeness | D5 — {{sofp.amount_due_to_holding_company|rm}} | **Significant** | D5 |
| 6 | **Related party transactions — arm's length** | All | All RPT balances | **Significant** | F3 |

## 5. Risk Response Matrix (ISA 330 Linkage)

| Risk # | Significant Risk | Planned Response | Nature | Timing | Extent |
|--------|-----------------|-----------------|--------|--------|--------|
| 1 | Going concern | Financial support letter; cash flow review; disclosure assessment | Substantive | Year-end | Full |
| 2 | Management override | Journal entry testing; estimates review; unusual transactions | Substantive | Full period | Full — all entries |
| 3 | RPT existence — related co | Direct confirmation; GL review; bank statement tracing | Substantive | Year-end | 100% |
| 4 | RPT valuation — related co | Financial position of counterparty; impairment assessment | Substantive | Year-end | Full |
| 5 | Holding co liability completeness | Direct confirmation; bank statement review; GL completeness | Substantive | Year-end | 100% |
| 6 | RPT arm's length | Review terms; compare to market; transfer pricing assessment | Substantive | Year-end | All transactions |

## 6. Fraud Risk Assessment (ISA 240)

| Risk Factor | Assessment | Fraud Risk | Response |
|-------------|------------|------------|----------|
| Revenue fraud presumption | **Not applicable** — no revenue | N/A | Reassess when revenue commences |
| Management override | Sole director, concentrated authority | **Significant** | JE testing (B2), estimates review |
| Related party manipulation | Material intercompany balances | **Elevated** | Confirmations, scrutiny of terms |
| Asset misappropriation | Property and motor vehicle | **Low** | Title verification, physical existence |
| Payroll fraud | {{payroll.total_employees}} employees | **Low-Moderate** | Payroll verification to EPF records |

## 7. Overall Risk Assessment Summary

| Area | WP Ref | Balance | RMM | Approach |
|------|--------|---------|-----|----------|
| PPE — Property | C1 | {{sofp.ppe_property_nbv|rm}} | Moderate-High | Substantive — title, SPA, depreciation |
| PPE — Motor Vehicle | C1 | {{sofp.ppe_mv_nbv|rm}} | Moderate | Substantive — registration, depreciation |
| Deposits & Prepayments | C4 | {{sofp.deposits_and_prepayments|rm}} | Low | Substantive — vouch to source |
| Related Co Receivable | C5 | {{sofp.amount_due_from_related_company|rm}} | **Significant** | Enhanced substantive — confirmation, recoverability |
| Director's Account | C5 | {{sofp.amount_due_from_director|rm}} | High | Substantive — S228, confirmation |
| Other Receivables | C6 | {{sofp.other_receivables|rm}} | High | Substantive — verify nature, recoverability |
| Cash and Bank | C9 | {{sofp.cash_and_bank_balances|rm}} | Low | Substantive — bank confirmation |
| Share Capital | D1 | {{sofp.share_capital|rm}} | Low | Substantive — SSM search |
| Retained Earnings | D3 | {{sofp.retained_earnings|rm}} | Low | Computational — cross to SOCI |
| Holding Co Payable | D5 | {{sofp.amount_due_to_holding_company|rm}} | **Significant** | Enhanced substantive — confirmation, completeness |
| Other Payables | D8 | {{accruals_proposed.total|rm}} | High | Substantive — completeness search |
| Other Income | E3 | {{soci.other_income|rm}} | Low | Substantive — trace to bank |
| Admin Expenses | E4 | {{soci.administrative_expenses|rm}} | Moderate | Analytical + vouch material items |
| Going Concern | F1 | N/A | **Significant** | Enhanced — financial support, cash flow |

---

**Cross-references:**
- A2 — Planning Memorandum
- A3 — Entity Understanding
- A3-MAT — Materiality Assessment
- A5 — Audit Strategy
- B2 — Journal Entry Testing (management override)
- C1–C9 — Asset working papers
- D1–D8 — Liability/equity working papers
- E3–E4 — Income statement working papers
- F1 — Going Concern
- F3 — Related Party Transactions

**Status:** [ ] Draft | [ ] Reviewed | [ ] Approved
