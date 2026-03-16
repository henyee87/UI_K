# A5 - Audit Strategy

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

To document the overall audit strategy for the audit of {{company.name}} for the financial period ended {{company.financial_year_end}} in accordance with **ISA 300 — Planning an Audit of Financial Statements** and **ISA 330 — The Auditor's Responses to Assessed Risks**.

## 2. Overall Audit Strategy

### 2.1 Approach

| Element | Decision | Rationale |
|---------|----------|-----------|
| **Testing approach** | Predominantly **substantive** | Small entity, limited controls, no reliance on controls planned |
| **Controls testing** | **Not performed** (except journal entry testing per ISA 240) | Controls environment is basic; sole director, outsourced accounting |
| **Substantive analytical procedures** | Limited use — maiden year | No prior period for comparison; useful only for reasonableness checks |
| **Tests of details** | Primary approach | Vouch to source documents, confirmations, recalculations |
| **Sampling** | ISA 530 where applicable | GL-based sampling for journal entry testing and expense vouching |

### 2.2 Key Strategic Decisions

| Decision | Details |
|----------|---------|
| **Financial support letter** | MUST be obtained from ABC Holding Co., Ltd before issuing audit opinion — critical for going concern conclusion |
| **External confirmations** | Required: bank, related company, holding company, director |
| **Expert** | No valuation expert engaged — property at cost model; reassess if impairment indicators arise |
| **Cut-off** | Year-end procedures around {{company.financial_year_end}} — review transactions before and after |
| **Subsequent events** | Review period from {{company.financial_year_end}} to audit report date |

## 3. Audit Strategy by Section

### 3.1 Section A — Planning

| WP | Area | Strategy |
|----|------|----------|
| A1 | Engagement Letter | Obtain signed engagement letter before substantive fieldwork |
| A2 | Planning Memorandum | Document overall plan (this section) |
| A3 | Entity Understanding | Comprehensive ISA 315 understanding — completed |
| A3-MAT | Materiality | PM {{audit.materiality.planning_materiality|rm}}, Performance {{audit.materiality.performance_materiality|rm}} |
| A4 | Risk Assessment | Assertion-level risk assessment — completed |
| A5 | Audit Strategy | This working paper |
| A6 | Time Budget | Allocate hours by section |
| A7 | Permanent File | Compile statutory documents, constitutional info |

### 3.2 Section B — Internal Control

| WP | Area | Strategy |
|----|------|----------|
| B1 | Internal Control Questionnaire | Document understanding of controls; no reliance planned |
| B2 | Journal Entry Testing | **Mandatory ISA 240** — test all journal entries for management override; select entries meeting risk criteria (round amounts, entries near year-end, entries by unusual personnel, entries to unusual accounts) |
| B3 | Walkthrough | Document key transaction flows: property acquisition, intercompany transfers, payroll |
| B4 | Control Deficiencies | Document identified deficiencies for management letter |

### 3.3 Section C — Assets

| WP | Area | Balance | Strategy | Key Procedures |
|----|------|---------|----------|----------------|
| C1 | PPE — Property | {{sofp.ppe_property_nbv|rm}} | Full substantive | SPA verification, title search, site inspection/confirmation, depreciation recalc (building 2% SL, land nil), assess impairment indicators |
| C1 | PPE — Motor Vehicle | {{sofp.ppe_mv_nbv|rm}} | Full substantive | JPJ registration, invoice vouching, depreciation recalc (20% RB), insurance verification |
| C4 | Deposits & Prepayments | {{sofp.deposits_and_prepayments|rm}} | Vouch to source | Verify deposit agreements, prepayment calculations, recoverability |
| C5 | Related Party Receivables | {{sofp.amount_due_from_related_company|rm}} | Enhanced substantive — **significant risk** | Direct confirmation, review GL transactions, assess recoverability, review agreement terms |
| C5 | Director's Account | {{sofp.amount_due_from_director|rm}} | Enhanced substantive | S228 compliance, director confirmation, disclosure |
| C6 | Other Receivables | {{sofp.other_receivables|rm}} | Substantive | Investigate debit creditor balance, confirm with supplier, assess recovery |
| C9 | Cash and Bank | {{sofp.cash_and_bank_balances|rm}} | Standard substantive | Bank confirmation ({{company.banker}}), reconciliation review, cutoff testing, cash count if material |
| C10 | Tax Recoverable | Nil | Skip | No tax recoverable balance |

**Not applicable:** C2 (Investment Property), C3 (Intangibles), C7 (Inventory), C8 (Trade Receivables) — nil balances.

### 3.4 Section D — Liabilities & Equity

| WP | Area | Balance | Strategy | Key Procedures |
|----|------|---------|----------|----------------|
| D1 | Share Capital | {{sofp.share_capital|rm}} | SSM verification | SSM search, verify share register, Forms 24/49 |
| D3 | Retained Earnings | {{sofp.retained_earnings|rm}} | Computational | Verify = current year loss after tax; maiden year |
| D5 | Amount Due to Holding Co | {{sofp.amount_due_to_holding_company|rm}} | Enhanced substantive — **significant risk** | Direct confirmation with {{related_parties.holding_company.name}}, completeness review (bank statements), review terms, going concern linkage |
| D8 | Other Payables & Accruals | {{accruals_proposed.total|rm}} | Substantive — completeness focus | Review proposed accruals, search for unrecorded liabilities (post year-end payments), verify accrual calculations |

**Not applicable:** D2 (Reserves), D4 (NCI), D6 (Borrowings), D7 (HP/Lease), D9 (Directors' emoluments — part of E4), D10 (Trade Payables), D11 (Tax Payable), D12 (Deferred Tax) — nil balances or not applicable.

### 3.5 Section E — Income Statement

| WP | Area | Balance | Strategy | Key Procedures |
|----|------|---------|----------|----------------|
| E3 | Other Income | {{soci.other_income|rm}} | Substantive | Trace interest income to bank statements/certificates; recalculate expected interest |
| E4 | Administrative Expenses | {{soci.administrative_expenses|rm}} | Analytical + vouching | Analyse composition; vouch items > performance materiality ({{audit.materiality.performance_materiality|rm}}); verify business purpose |
| E8 | Tax Expense | Nil | Limited | Confirm nil tax provision is appropriate given losses; review tax computation |

**Not applicable:** E1 (Revenue), E2 (COGS), E5 (Selling & Distribution), E6 (Other Expenses), E7 (Finance Costs) — nil balances.

### 3.6 Section F — Completion

| WP | Area | Strategy | Key Procedures |
|----|------|----------|----------------|
| F1 | Going Concern | **Enhanced — significant risk** | Financial support letter from holding company, 12-month cash flow assessment, going concern indicators review, disclosure adequacy |
| F2 | Subsequent Events | Standard ISA 560 | Review events from {{company.financial_year_end}} to audit report date; inquire of management |
| F3 | Related Party Transactions | Enhanced ISA 550 | Comprehensive RPT listing, arm's length assessment, disclosure completeness per MPERS Section 33 |
| F4 | Commitments & Contingencies | Standard | Inquire of management, review legal confirmations |
| F5 | Analytical Review | Limited — maiden year | Overall reasonableness review; financial ratios; trend analysis not possible |
| F6 | Summary of Differences | Standard | Accumulate misstatements; evaluate against PM {{audit.materiality.planning_materiality|rm}} |
| F7 | Management Representation Letter | Standard ISA 580 | Obtain before audit opinion; include specific representations on going concern, RPTs, completeness |
| F8 | Completion Checklist | Standard | Clear all items before issuing opinion |
| F9 | Audit Report | Partner to draft | Placeholder — to be drafted by {{audit.engagement_partner}} |

### 3.7 Section G — Financial Statements

| WP | Area | Strategy |
|----|------|----------|
| G1-G7 | Directors' Report, SOFP, SOCI, SOCE, SCF, Notes, Supplementary Info | Generated as .docx via `/fs-docx` skill; MPERS compliant |

### 3.8 Section H — Engagement Tracker

| WP | Area | Strategy |
|----|------|----------|
| H1 | PBC Checklist | Issue to client/accountant before fieldwork; track receipt status |
| H2 | Query Log | Maintain throughout engagement; resolve before completion |
| H3 | Dashboard | Monitor overall progress |

## 4. External Confirmations Required (ISA 505)

| # | Type | Recipient | Information Requested | WP Ref |
|---|------|-----------|----------------------|--------|
| 1 | Bank confirmation | {{company.banker}} | Balance, accounts, facilities, charges | C9 |
| 2 | Related company confirmation | {{related_parties.related_company.name}} | Balance of {{sofp.amount_due_from_related_company|rm}}, terms | C5 |
| 3 | Holding company confirmation | {{related_parties.holding_company.name}} | Balance of {{sofp.amount_due_to_holding_company|rm}}, terms, financial support | D5, F1 |
| 4 | Director confirmation | {{related_parties.director.name}} | Balance of {{sofp.amount_due_from_director|rm}}, terms | C5 |
| 5 | Legal confirmation | [Company's solicitor] | Pending litigation, claims, contingencies | F4 |
| 6 | SSM search | SSM | Company information, directors, shareholders, charges | A7, D1 |

## 5. Accounting Estimates (ISA 540)

| Estimate | Method | Key Assumptions | WP Ref |
|----------|--------|-----------------|--------|
| Depreciation — building | Straight line, 2%, 50-year useful life | Useful life reasonable for double-storey cluster house | C1 |
| Depreciation — motor vehicle | Reducing balance, 20% | Rate consistent with typical vehicle usage | C1 |
| Impairment of receivables | Individual assessment | Counterparty ability to repay; financial position | C5, C6 |
| Accruals | Management estimate | Completeness of liabilities at year end | D8 |

## 6. Independence and Ethical Considerations

| Requirement | Status |
|-------------|--------|
| Firm independence confirmed | [ ] To be confirmed |
| Engagement team independence | [ ] To be confirmed |
| No conflicts of interest | [ ] To be confirmed |
| Fee arrangements appropriate | [ ] To be confirmed |
| MIA By-Laws compliance | [ ] To be confirmed |

## 7. Direction, Supervision and Review (ISA 220)

| Activity | Responsible | Timing |
|----------|-------------|--------|
| Direction of audit approach | {{audit.engagement_partner}} | Planning phase |
| Supervision of fieldwork | {{audit.engagement_manager}} | Throughout fieldwork |
| Review of working papers | {{audit.engagement_manager}} | On completion of each section |
| Partner review of key judgements | {{audit.engagement_partner}} | Before issuing opinion |
| EQCR (if applicable) | [TO BE DETERMINED] | Not required for non-PIE |
| File assembly | {{audit.preparer}} | Within 60 days of report date |

---

**Cross-references:**
- A2 — Planning Memorandum
- A3 — Entity Understanding
- A3-MAT — Materiality Assessment
- A4 — Risk Assessment
- A6 — Time Budget

**Status:** [ ] Draft | [ ] Reviewed | [ ] Approved
