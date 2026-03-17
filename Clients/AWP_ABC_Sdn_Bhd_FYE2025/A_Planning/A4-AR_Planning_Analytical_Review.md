# A4-AR — Planning Analytical Review (ISA 315.6(b))

| Field | Detail |
|-------|--------|
| **Client** | {{company.name}} |
| **Year End** | {{company.financial_year_end}} |
| **Subject** | Planning Analytical Review — Risk Assessment Procedures |
| **W/P Ref** | A4-AR |
| **Prepared By** | {{audit.preparer}} |
| **Date** | {{current_date}} |
| **Reviewed By** | {{audit.reviewer}} |

---

## 1. Objective

To perform analytical procedures as part of risk assessment procedures in accordance with **ISA 315.6(b)** to assist in identifying risks of material misstatement. This includes reviewing the composition of the trial balance, assessing reasonableness of financial ratios, and identifying any anomalies or irregular transactions from the general ledger.

**Limitation:** This is a **maiden audit** — no prior year comparatives are available. The analytical review focuses on composition analysis, reasonableness checks, and GL transaction scrutiny.

---

## 2. Balance Sheet Composition Analysis

### 2.1 Asset Composition

| Component | Amount | % of Total Assets | Observation |
|-----------|--------|-------------------|-------------|
| PPE — Property | {{sofp.ppe_property_nbv|rm}} | 29% | Single property acquisition — reasonable for property holding entity |
| PPE — Motor Vehicle | {{sofp.ppe_mv_nbv|rm}} | 3% | Single vehicle — reasonable |
| Amount Due from Related Co | {{sofp.amount_due_from_related_company|rm}} | 57% | **Abnormal — dominates assets.** Large loan to related company, exceeds total equity. Investigate purpose and recoverability. |
| Amount Due from Director | {{sofp.amount_due_from_director|rm}} | <1% | Below PM — not material individually |
| Other Receivables | {{sofp.other_receivables|rm}} | 4% | Debit balance in creditor account — unusual, investigate nature |
| Deposits & Prepayments | {{sofp.deposits_and_prepayments|rm}} | <1% | Immaterial — reasonable |
| Cash and Bank | {{sofp.cash_and_bank_balances|rm}} | 6% | Reasonable cash position |
| **Total Assets** | **{{sofp.total_assets|rm}}** | **100%** | |

**Key observation:** Related party receivable (57% of total assets) is disproportionately large. This is a significant risk area — the entity is essentially a conduit for intercompany funding.

### 2.2 Liability & Equity Composition

| Component | Amount | % of Total L&E | Observation |
|-----------|--------|----------------|-------------|
| Share Capital | {{sofp.share_capital|rm}} | <1% | Minimal capitalisation — RM 2,000 only |
| Accumulated Losses | {{sofp.retained_earnings|rm}} | (2%) | Net loss position — expected for maiden year with no revenue |
| Amount Due to Holding Co | {{sofp.amount_due_to_holding_company|rm}} | 102% | **Abnormal — holding company funding exceeds total assets.** Entity entirely dependent on parent funding. Going concern indicator. |
| **Total L&E** | **{{sofp.total_equity_and_liabilities|rm}}** | **100%** | |

**Key observation:** Negative equity position. Entity is 100% debt-funded by holding company. Going concern assessment is critical.

---

## 3. Key Financial Ratios

| Ratio | Calculation | Result | Assessment |
|-------|------------|--------|------------|
| **Current Ratio** | Current Assets / Current Liabilities | {{sofp.total_current_assets}} / {{sofp.total_current_liabilities}} = **0.66** | **Below 1.0 — going concern indicator.** Current liabilities exceed current assets. |
| **Debt-to-Equity** | Total Liabilities / Total Equity | N/A | **Negative equity — ratio not meaningful.** Entity has net liability position. |
| **Cash to Total Assets** | Cash / Total Assets | {{sofp.cash_and_bank_balances}} / {{sofp.total_assets}} = **6%** | Low but acceptable — entity has limited operations |
| **Related Party Concentration** | RPT Balances / Total Assets | ({{sofp.amount_due_from_related_company}} + {{sofp.amount_due_to_holding_company}}) / {{sofp.total_assets}} = **160%** | **Extremely high.** Balance sheet dominated by intercompany positions. |
| **Loss Ratio** | Loss / Total Assets | {{soci.loss_before_tax}} / {{sofp.total_assets}} = **(2%)** | Modest loss relative to asset base — reasonable for setup year |
| **Admin Expenses to Total Assets** | Admin Expenses / Total Assets | {{soci.administrative_expenses}} / {{sofp.total_assets}} = **2%** | Low expense ratio — reasonable for investment holding entity |

---

## 4. Income Statement Reasonableness

| Item | Amount | Observation |
|------|--------|-------------|
| Revenue | Nil | Expected — entity is investment holding / property holding, no active business operations in maiden period |
| Interest Income | {{soci.interest_income|rm}} | Reasonable — bank interest on RHB account. Verified traceable to bank statements per GL |
| Depreciation | {{soci.expenses_detail.depreciation|rm}} | Largest expense item — reasonable for property and motor vehicle. To be recalculated in [C1](#awp:C1) |
| Secretarial Fee | {{soci.expenses_detail.secretarial_fee|rm}} | Payable to {{company.company_secretary}} — reasonable for company secretary services |
| Agent Fee | {{soci.expenses_detail.agent_fee|rm}} | Property-related agent fee — reasonable for property acquisition |
| Hostel Rental | {{soci.expenses_detail.hostel_rental|rm}} | Monthly rental payments per GL — investigate purpose (worker accommodation?) |
| Road Tax & Insurance | {{soci.expenses_detail.road_tax_insurance|rm}} | Motor vehicle related — reasonable for Toyota Alphard |
| Design Fee | {{soci.expenses_detail.design_fee|rm}} | Paid to Proteam Design — possibly renovation related, assess if should be capitalised |
| Rental of MV | {{soci.expenses_detail.rental_motor_vehicle|rm}} | Vehicle rental despite owning a vehicle — investigate whether for a different vehicle |
| Penalty Charges | {{soci.expenses_detail.penalty_charges|rm}} | **Anomaly — below trivial but note for management letter.** Nature of penalty to be investigated |

---

## 5. GL Transaction Scrutiny — Anomalies & Irregular Items

Reviewed the general ledger for unusual, irregular, or unexpected transactions. The following items were noted for further investigation:

### 5.1 Large or Unusual Transactions

| Date | Description | Amount | GL Ref | Observation |
|------|-------------|--------|--------|-------------|
| 07/03/2025 | Holding co funding injection | RM 4,329,000 | OR-2503002 | **Largest single transaction.** Immediately followed by RM 3,950,000 payment to related co next day. Appears to be pass-through funding. |
| 08/03/2025 | Payment to Related Co | RM 3,950,000 | PV-2503001 | Same-day turnaround of holding co funds — investigate purpose and commercial substance |
| 04/12/2024 | Holding co funding + property settlement | RM 1,788,177 in / RM 1,813,000 out | OR-2412001 / PV-2412002 | Funds received from holding co used immediately for property 90% settlement to solicitor |
| 16/12/2024 | Payment to DE Creative Art Design | RM 169,875 | PV-2412007 | Large payment to supplier — resulted in debit balance (overpayment). Investigate nature |
| 03/09/2024 | Director advance — 2 payments | RM 10,000 + RM 10,000 | PV-2409001 | Two separate payments to director on same day via same PV. Assess S228 compliance |

### 5.2 Related Party Transaction Patterns

| Observation | Detail | Risk Implication |
|-------------|--------|-----------------|
| **Pass-through funding** | Holding co → ABC → Related co pattern observed (Mar 2025: RM 4.3M in, RM 3.95M out next day) | Transfer pricing risk; commercial substance of transactions |
| **No formal agreements** | No loan agreements sighted in GL for intercompany balances | Rights & obligations risk — terms not documented |
| **Interest-free** | All intercompany balances appear interest-free | MPERS Section 11 fair value implications |
| **Director advance split** | RM 25,000 advanced in two tranches on same date | Assess if structured to avoid approval thresholds |

### 5.3 Other Observations

| Item | Detail | Follow-up |
|------|--------|-----------|
| **Bank — Hong Leong vs RHB** | GL references "Hong Leong Bank" for interest income, but master data shows RHB Bank. **Discrepancy to investigate.** | Confirm correct bank name — may be two accounts or data entry error |
| **DE Creative Art Design — debit balance** | Total payments RM 275,699 exceed any invoiced amount sighted. Net debit (overpayment) of RM 269,699 reclassified as receivable | Investigate nature — is this a genuine advance or payment error? |
| **Subscription fee — RM 3,500** | Single payment to Malaysia-Foshan Chamber of Commerce | Verify business purpose — is this a legitimate business expense? |
| **Depreciation — single JV** | All depreciation posted via JV-2505001 on 31/05/2025 — year-end adjustment | Normal for outsourced accounting — verify calculation |

---

## 6. Risk Assessment Conclusions from Planning Analytical Review

| Risk Identified | Impact | RMM | Reference |
|-----------------|--------|-----|-----------|
| Related party dominance (57% assets, 102% liabilities) | Pervasive | **High** | [A4](#awp:A4), [C5](#awp:C5), [D5](#awp:D5) |
| Pass-through funding pattern (holding co → related co) | Material | **High** | [F3](#awp:F3) |
| Negative equity / going concern | Pervasive | **High** | [F1](#awp:F1) |
| Bank name discrepancy (Hong Leong vs RHB) | Limited | Moderate | [C9](#awp:C9) |
| DE Creative Art Design debit balance | Material | **High** | [C6](#awp:C6) |
| Director advance — S228 compliance | Moderate | **High** | [C5](#awp:C5) |
| Design fee — possible capitalisation | Below PM | Low | [E4](#awp:E4) |
| Penalty charges — governance | Immaterial | Low | Management letter |

**Overall conclusion:** The planning analytical review confirms the risk assessment in [A4](#awp:A4). The entity's balance sheet is dominated by related party positions, and the pass-through funding pattern raises questions about commercial substance. These findings support the significant risk designations for going concern, related party existence/valuation, and holding company completeness.
