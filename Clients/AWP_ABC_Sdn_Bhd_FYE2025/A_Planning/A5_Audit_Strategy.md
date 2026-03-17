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
| [A1](#awp:A1) | Engagement Letter | Obtain signed engagement letter before substantive fieldwork |
| [A2](#awp:A2) | Planning Memorandum | Document overall plan (this section) |
| [A3](#awp:A3) | Entity Understanding | Comprehensive ISA 315 understanding — completed |
| [A3-MAT](#awp:A3_Materiality) | Materiality | Planning Materiality {{audit.materiality.planning_materiality|rm}}, PM {{audit.materiality.performance_materiality|rm}} |
| [A4](#awp:A4) | Risk Assessment | Assertion-level risk assessment — completed |
| [A4-AR](#awp:A4-AR) | Planning Analytical Review | ISA 315.6(b) — composition analysis, ratio review, GL anomalies |
| [A5](#awp:A5) | Audit Strategy | This working paper |
| [A6](#awp:A6) | Time Budget | Allocate hours by section |
| [A7](#awp:A7) | Permanent File | Compile statutory documents, constitutional info |

### 3.2 Section B — Internal Control

| WP | Area | Strategy |
|----|------|----------|
| [B1](#awp:B1) | Internal Control Questionnaire | Document understanding of controls; no reliance planned |
| [B2](#awp:B2) | Journal Entry Testing | **Mandatory ISA 240** — test all journal entries for management override; select entries meeting risk criteria (round amounts, entries near year-end, entries by unusual personnel, entries to unusual accounts) |
| [B3](#awp:B3) | Walkthrough | Document key transaction flows: property acquisition, intercompany transfers, payroll |
| [B4](#awp:B4) | Control Deficiencies | Document identified deficiencies for management letter |

### 3.3 Section C — Assets

| WP | Area | Balance | Strategy | Key Procedures |
|----|------|---------|----------|----------------|
| [C1](#awp:C1) | PPE — Property | {{sofp.ppe_property_nbv|rm}} | Full substantive | Obtain title search; recalculate depreciation |
| [C1](#awp:C1) | PPE — Motor Vehicle | {{sofp.ppe_mv_nbv|rm}} | Full substantive | Verify JPJ registration; recalculate depreciation |
| [C4](#awp:C4) | Deposits & Prepayments | {{sofp.deposits_and_prepayments|rm}} | Analytical review | Analytical review — all assertions Low |
| [C5](#awp:C5) | Related Party Receivables | {{sofp.amount_due_from_related_company|rm}} | Enhanced substantive — **significant risk** | Direct confirmation; impairment assessment; obtain loan agreement |
| [C5](#awp:C5) | Director's Account | {{sofp.amount_due_from_director|rm}} | Enhanced substantive | Direct confirmation; verify S228 compliance |
| [C6](#awp:C6) | Other Receivables | {{sofp.other_receivables|rm}} | Substantive | Confirm with supplier |
| [C9](#awp:C9) | Cash and Bank | {{sofp.cash_and_bank_balances|rm}} | Standard substantive | Bank confirmation |
| C10 | Tax Recoverable | Nil | Skip | No tax recoverable balance |

**Not applicable:** C2 (Investment Property), C3 (Intangibles), C7 (Inventory), C8 (Trade Receivables) — nil balances.

### 3.4 Section D — Liabilities & Equity

| WP | Area | Balance | Strategy | Key Procedures |
|----|------|---------|----------|----------------|
| [D1](#awp:D1) | Share Capital | {{sofp.share_capital|rm}} | Analytical review | Analytical review — all assertions Low |
| [D3](#awp:D3) | Retained Earnings | {{sofp.retained_earnings|rm}} | Analytical review | Analytical review — computational cross-check to SOCI |
| [D5](#awp:D5) | Amount Due to Holding Co | {{sofp.amount_due_to_holding_company|rm}} | Enhanced substantive — **significant risk** | Direct confirmation; obtain agreement |
| [D8](#awp:D8) | Other Payables & Accruals | {{accruals_proposed.total|rm}} | Substantive — completeness focus | Search for unrecorded liabilities; recalculate estimates |

**Not applicable:** D2 (Reserves), D4 (NCI), D6 (Borrowings), D7 (HP/Lease), D9 (Directors' emoluments — part of E4), D10 (Trade Payables), D11 (Tax Payable), D12 (Deferred Tax) — nil balances or not applicable.

### 3.5 Section E — Income Statement

| WP | Area | Balance | Strategy | Key Procedures |
|----|------|---------|----------|----------------|
| [E3](#awp:E3) | Other Income | {{soci.other_income|rm}} | Substantive | Recalculate expected interest |
| [E4](#awp:E4) | Administrative Expenses | {{soci.administrative_expenses|rm}} | Analytical + vouching | Vouch to supporting documents; recalculate accruals |
| E8 | Tax Expense | Nil | Limited | Analytical review — confirm nil provision appropriate |

**Not applicable:** E1 (Revenue), E2 (COGS), E5 (Selling & Distribution), E6 (Other Expenses), E7 (Finance Costs) — nil balances.

### 3.6 Section F — Completion

| WP | Area | Strategy | Key Procedures |
|----|------|----------|----------------|
| [F1](#awp:F1) | Going Concern | **Enhanced — significant risk** | Obtain financial support letter; cash flow assessment |
| [F2](#awp:F2) | Subsequent Events | Standard ISA 560 | Review events from {{company.financial_year_end}} to audit report date |
| [F3](#awp:F3) | Related Party Transactions | Enhanced ISA 550 | Review RPT disclosure per MPERS Section 33 |
| [F4](#awp:F4) | Commitments & Contingencies | Standard | Inquiry of management |
| [F5](#awp:F5) | Analytical Review | Limited — maiden year | Overall reasonableness review |
| [F6](#awp:F6) | Summary of Differences | Standard | Evaluate misstatements against Planning Materiality {{audit.materiality.planning_materiality|rm}} |
| [F7](#awp:F7) | Management Representation Letter | Standard ISA 580 | Obtain before audit opinion |
| [F8](#awp:F8) | Completion Checklist | Standard | Clear all items before issuing opinion |
| F9 | Audit Report | Partner to draft | Placeholder — to be drafted by {{audit.engagement_partner}} |

### 3.7 Section G — Financial Statements

| WP | Area | Strategy |
|----|------|----------|
| G1-G7 | Directors' Report, SOFP, SOCI, SOCE, SCF, Notes, Supplementary Info | Generated as .docx via `/fs-docx` skill; MPERS compliant |

### 3.8 Section H — Engagement Tracker

| WP | Area | Strategy |
|----|------|----------|
| [H1](#awp:H1) | PBC Checklist | Issue to client/accountant before fieldwork; track receipt status |
| [H2](#awp:H2) | Query Log | Maintain throughout engagement; resolve before completion |
| [H3](#awp:H3) | Dashboard | Monitor overall progress |

## 4. External Confirmations Required (ISA 505)

| # | Type | Recipient | Information Requested | WP Ref |
|---|------|-----------|----------------------|--------|
| 1 | Bank confirmation | {{company.banker}} | Balance, accounts, facilities, charges | [C9](#awp:C9) |
| 2 | Related company confirmation | {{related_parties.related_company.name}} | Balance of {{sofp.amount_due_from_related_company|rm}}, terms | [C5](#awp:C5) |
| 3 | Holding company confirmation | {{related_parties.holding_company.name}} | Balance of {{sofp.amount_due_to_holding_company|rm}}, terms, financial support | [D5](#awp:D5), [F1](#awp:F1) |
| 4 | Director confirmation | {{related_parties.director.name}} | Balance of {{sofp.amount_due_from_director|rm}}, terms | [C5](#awp:C5) |
| 5 | Legal confirmation | [Company's solicitor] | Pending litigation, claims, contingencies | [F4](#awp:F4) |
| 6 | SSM search | SSM | Company information, directors, shareholders, charges | [A7](#awp:A7), [D1](#awp:D1) |

## 5. Accounting Estimates (ISA 540)

| Estimate | Method | Key Assumptions | WP Ref |
|----------|--------|-----------------|--------|
| Depreciation — building | Straight line, 2%, 50-year useful life | Useful life reasonable for double-storey cluster house | [C1](#awp:C1) |
| Depreciation — motor vehicle | Straight line, 20% | Rate consistent with typical vehicle usage | [C1](#awp:C1) |
| Impairment of receivables | Individual assessment | Counterparty ability to repay; financial position | [C5](#awp:C5), [C6](#awp:C6) |
| Accruals | Management estimate | Completeness of liabilities at year end | [D8](#awp:D8) |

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

<!-- SIGNOFF:{"preparer":{"name":"CWK","date":"2026-03-17"},"reviews":[]} -->