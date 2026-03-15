# A4 — Risk Assessment

| | |
|---|---|
| **Client** | {{company.name}} |
| **Year End** | {{company.financial_year_end}} |
| **Subject** | ISA 315 Assertion-Level Risk Assessment |
| **W/P Ref** | A4 |
| **Prepared By** | [Preparer] |
| **Date** | 2026-03-15 |
| **Reviewed By** | [Reviewer] |

---

## 1. Overall Risk Assessment

### 1.1 Entity-Level Risk Factors

| # | Risk Factor | Assessment | Remarks |
|---|---|---|---|
| 1 | First year audit — no prior audit history | Higher risk | No predecessor auditor, no opening balance comfort |
| 2 | Negative equity of {{sofp.equity.total_equity\|rm}} | Higher risk | Going concern material uncertainty |
| 3 | Significant related party transactions and balances | Higher risk | Intercompany balances dominate the balance sheet |
| 4 | Foreign holding company as sole shareholder | Higher risk | Limited visibility of group structure and intentions |
| 5 | No operating revenue — dependent on holding company funding | Higher risk | Entity viability depends on continued shareholder support |
| 6 | Director advance — S228 compliance | Higher risk | Potential regulatory breach |
| 7 | Limited internal controls — single director, outsourced accounting | Higher risk | No segregation of duties |
| 8 | Extended first period — approximately 17 months | Medium risk | Longer period increases transaction volume |

**Overall engagement risk level:** {{audit.risk_level}}

### 1.2 Fraud Risk Assessment (ISA 240)

| Fraud Risk | Assessment | Rationale | Response |
|---|---|---|---|
| **Revenue recognition** | **Rebutted** | Entity has no trading revenue. Only interest income of {{soci.other_income.interest_income\|rm}} from bank deposits. The presumption of fraud risk in revenue recognition is rebutted as there is no complexity or management judgement in revenue. | Document rebuttal. Verify interest income to bank statements. |
| **Management override of controls** | **Significant risk (presumed)** | Cannot be rebutted per ISA 240. Single director with full authority over transactions. | Journal entry testing (B2); review of estimates; evaluate unusual transactions. |
| **Misappropriation of assets** | **Medium** | Director advance of {{sofp.current_assets.amount_due_from_director\|rm}}; large intercompany transfers. | Verify authorisation of intercompany transfers; review bank statements for unusual payments. |

---

## 2. Assertion-Level Risk Assessment by Account Balance

### 2.1 Risk Rating Legend

| Level | Inherent Risk | Control Risk | Combined RoMM |
|---|---|---|---|
| **High (H)** | High likelihood and/or magnitude of misstatement | Controls absent or ineffective | Significant risk — extended procedures |
| **Medium (M)** | Moderate likelihood or magnitude | Controls exist but limited effectiveness | Normal substantive procedures |
| **Low (L)** | Low likelihood and magnitude | Controls operating effectively or immaterial balance | Reduced procedures or analytical |

**Note:** Control risk is assessed as **High** across all areas due to the entity's limited internal control environment (single director, outsourced accounting, no segregation of duties). Accordingly, a fully substantive approach is adopted.

---

### 2.2 Property, Plant and Equipment — {{sofp.non_current_assets.total_ppe_nbv|rm}}

**Components:** Land ({{sofp.non_current_assets.ppe_land_nbv|rm}}), Building ({{sofp.non_current_assets.ppe_building_nbv|rm}}), Motor Vehicle ({{sofp.non_current_assets.ppe_motor_vehicle_nbv|rm}})

| Assertion | Inherent Risk | Control Risk | Combined RoMM | Key Risk / Rationale | Planned Response | W/P Ref |
|---|---|---|---|---|---|---|
| **Existence** | M | H | **H** | First year — all assets newly acquired. Need to verify physical existence. | Inspect title deeds, SPA, vehicle registration. Physical verification if possible. | C1 |
| **Completeness** | L | H | **M** | Risk of unrecorded assets is low given simple operations. | Review GL for capital expenditure; review bank statements for unrecorded purchases. | C1 |
| **Accuracy** | M | H | **H** | Verify cost allocation between land and building. Recalculate depreciation. | Agree costs to SPA/invoices; recalculate depreciation per policy. | C1 |
| **Valuation** | M | H | **H** | Property acquired at {{sofp.non_current_assets.ppe_property_cost\|rm}}. Assess impairment indicators. Johor property market conditions. | Review for impairment indicators; compare carrying value to estimated market value. | C1 |
| **Rights & Obligations** | H | H | **H** | Verify property is registered in company name. Land title transfer — check for any encumbrances or charges. | Inspect land title/strata title; perform SSM charge search. | C1 |
| **Presentation & Disclosure** | L | H | **M** | Standard MPERS disclosure requirements. | Review disclosure against MPERS Section 17. | C1 |

---

### 2.3 Amount Due from Related Company — {{sofp.current_assets.amount_due_from_related_company|rm}}

**Related company:** {{sofp.current_assets.amount_due_from_related_company_name}}

| Assertion | Inherent Risk | Control Risk | Combined RoMM | Key Risk / Rationale | Planned Response | W/P Ref |
|---|---|---|---|---|---|---|
| **Existence** | H | H | **H** | Large intercompany balance; no formal loan agreement sighted. Verify the receivable genuinely exists. | Obtain intercompany confirmation; review supporting documentation for advances made. | C8 |
| **Completeness** | M | H | **H** | Risk of unrecorded transactions between related parties. | Review bank statements for intercompany transfers; reconcile both sides. | C8 |
| **Accuracy** | H | H | **H** | Difference of RM 8,100 noted between L3 schedule and TB balance. | Investigate reconciliation difference; agree to supporting schedules. | C8 |
| **Valuation** | H | H | **H** | Recoverability risk — is the related company able to repay? No evidence of repayment terms or ability. | Assess financial position of related company; review repayment history; consider impairment. | C8 |
| **Rights & Obligations** | M | H | **H** | Verify terms of the advance — is it a loan, trade advance, or capital injection? | Obtain loan agreement or board resolution; review terms and conditions. | C8 |
| **Presentation & Disclosure** | M | H | **H** | MPERS Section 33 RPT disclosure requirements; current vs non-current classification. | Ensure complete RPT disclosure; verify classification. | C8, F3 |

---

### 2.4 Amount Due from Director — {{sofp.current_assets.amount_due_from_director|rm}}

**Director:** {{sofp.current_assets.amount_due_from_director_name}}

| Assertion | Inherent Risk | Control Risk | Combined RoMM | Key Risk / Rationale | Planned Response | W/P Ref |
|---|---|---|---|---|---|---|
| **Existence** | M | H | **H** | Verify the advance was genuinely made to the director. | Review bank statement for payment to director; obtain confirmation. | C7 |
| **Accuracy** | L | H | **M** | Small balance; verify accuracy. | Agree to GL and supporting documents. | C7 |
| **Valuation** | M | H | **H** | Recoverability — will director repay? | Assess director's intention and ability to repay. | C7 |
| **Compliance** | H | H | **H** | **S228 Companies Act 2016** — loan to director requires members' resolution. Potential breach. | Obtain board resolution / members' resolution. If no resolution, report as non-compliance. | C7 |
| **Presentation & Disclosure** | M | H | **H** | Must be separately disclosed as RPT. | Ensure disclosure per MPERS Section 33 and Companies Act 2016. | C7, F3 |

---

### 2.5 Cash and Bank Balances — {{sofp.current_assets.cash_and_bank_balances|rm}}

**Bank:** {{company.bankers}} ({{sofp.current_assets.cash_at_bank|rm}}); Cash in hand ({{sofp.current_assets.cash_in_hand|rm}})

| Assertion | Inherent Risk | Control Risk | Combined RoMM | Key Risk / Rationale | Planned Response | W/P Ref |
|---|---|---|---|---|---|---|
| **Existence** | L | H | **M** | Standard bank balance verification. | Obtain bank confirmation letter from RHB Bank; review bank reconciliation. | C9 |
| **Completeness** | L | H | **M** | Risk of unrecorded bank accounts. | Obtain bank confirmation covering all accounts; review SSM records for additional bankers. | C9 |
| **Accuracy** | L | H | **M** | Agree balance to bank statement and GL. | Reconcile bank statement to GL; verify reconciling items. | C9 |
| **Rights & Obligations** | L | H | **M** | Verify account is in company name; check for any liens. | Review bank confirmation for charges, liens, or pledges. | C9 |
| **Presentation & Disclosure** | L | H | **L** | Standard MPERS disclosure. | Review disclosure. | C9 |

---

### 2.6 Other Receivables & Deposits — {{sofp.current_assets.other_receivables|rm}} + {{deposits_prepayments.total|rm}}

| Assertion | Inherent Risk | Control Risk | Combined RoMM | Key Risk / Rationale | Planned Response | W/P Ref |
|---|---|---|---|---|---|---|
| **Existence** | M | H | **H** | Other receivables of {{sofp.current_assets.other_receivables\|rm}} — nature needs clarification (noted as potential reclassification from creditors). | Review supporting documents; verify nature and recoverability. | C7 |
| **Accuracy** | M | H | **H** | Deposits {{deposits_prepayments.deposits.total_deposits\|rm}} and prepayments {{deposits_prepayments.prepayments.total_prepayments\|rm}} — verify calculations. | Agree to invoices/agreements; verify prepayment amortisation. | C7 |
| **Valuation** | M | H | **H** | Assess recoverability of deposits. | Review whether deposits are refundable and any impairment indicators. | C7 |

---

### 2.7 Amount Due to Holding Company — {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}}

**Holding company:** {{sofp.non_current_liabilities.amount_due_to_holding_company_name}}

| Assertion | Inherent Risk | Control Risk | Combined RoMM | Key Risk / Rationale | Planned Response | W/P Ref |
|---|---|---|---|---|---|---|
| **Existence** | M | H | **H** | Large balance — verify funding was actually received. | Obtain intercompany confirmation; review bank statements for receipts. | D10 |
| **Completeness** | M | H | **H** | Risk of unrecorded advances from holding company. | Review bank statements for all receipts from holding company; reconcile to GL. | D10 |
| **Accuracy** | M | H | **H** | Verify amount agrees to supporting records. | Agree to intercompany reconciliation; review forex implications if funded in foreign currency. | D10 |
| **Valuation** | M | H | **H** | Interest-free — assess MPERS requirement for fair value adjustment of below-market loans. | Evaluate whether fair value adjustment is required under MPERS Section 11/12. | D10 |
| **Classification** | H | H | **H** | Classified as non-current — need evidence that holding company will not demand repayment within 12 months. | Obtain letter of financial support confirming no demand for repayment within 12 months. Critical for going concern. | D10, F1 |
| **Presentation & Disclosure** | M | H | **H** | RPT disclosure requirements under MPERS Section 33. | Ensure full RPT disclosure including terms, conditions, and nature of transactions. | D10, F3 |

---

### 2.8 Share Capital — {{sofp.equity.share_capital|rm}}

| Assertion | Inherent Risk | Control Risk | Combined RoMM | Key Risk / Rationale | Planned Response | W/P Ref |
|---|---|---|---|---|---|---|
| **Existence** | L | H | **L** | Minimal share capital. | Verify to SSM records and Form 9/Section 14 return. | D1 |
| **Accuracy** | L | H | **L** | Simple structure — {{shareholders.shareholder_1.shares}} shares at RM1 each. | Agree to memorandum/constitution and SSM records. | D1 |
| **Presentation** | L | H | **L** | Standard disclosure. | Review disclosure per MPERS and Companies Act 2016. | D1 |

---

### 2.9 Administrative Expenses — {{soci.administrative_expenses.total_administrative_expenses|rm}}

| Assertion | Inherent Risk | Control Risk | Combined RoMM | Key Risk / Rationale | Planned Response | W/P Ref |
|---|---|---|---|---|---|---|
| **Occurrence** | M | H | **H** | Verify expenses were genuinely incurred for business purposes. Director's personal expenses risk. | Vouch significant items (>{{audit.materiality.trivial_threshold\|rm}}) to invoices; review nature of expenses. | E4 |
| **Completeness** | M | H | **M** | Risk of unrecorded liabilities (accruals). | Review post year-end payments; assess accruals completeness. | E4, D8 |
| **Accuracy** | L | H | **M** | Verify expense amounts. | Agree to supporting documents; recalculate depreciation. | E4 |
| **Classification** | M | H | **M** | Ensure expenses are correctly classified (capital vs revenue). | Review large expense items for potential capitalisation. | E4 |
| **Cut-off** | M | H | **H** | Extended 17-month period — verify expenses relate to the correct period. | Review invoices around year end for cut-off. | E4 |

---

### 2.10 Interest Income — {{soci.other_income.interest_income|rm}}

| Assertion | Inherent Risk | Control Risk | Combined RoMM | Key Risk / Rationale | Planned Response | W/P Ref |
|---|---|---|---|---|---|---|
| **Occurrence** | L | H | **L** | Bank interest — readily verifiable. | Agree to bank statements / interest certificates. | E3 |
| **Completeness** | L | H | **L** | Verify all interest income recorded. | Review bank statements for interest credits. | E3 |
| **Accuracy** | L | H | **L** | Small amount. | Agree to bank records. | E3 |

---

## 3. Risk Matrix Summary

### 3.1 Heat Map — Combined Risk of Material Misstatement

| Account / Area | Existence | Complete-ness | Accuracy | Valuation | Rights | Present-ation | Overall |
|---|---|---|---|---|---|---|---|
| PPE ({{sofp.non_current_assets.total_ppe_nbv\|rm}}) | H | M | H | H | H | M | **HIGH** |
| Due from Related Co ({{sofp.current_assets.amount_due_from_related_company\|rm}}) | H | H | H | H | H | H | **HIGH** |
| Due from Director ({{sofp.current_assets.amount_due_from_director\|rm}}) | H | M | M | H | H | H | **HIGH** |
| Cash & Bank ({{sofp.current_assets.cash_and_bank_balances\|rm}}) | M | M | M | M | M | L | **MEDIUM** |
| Other Receivables & Deposits | H | M | H | H | M | M | **HIGH** |
| Due to Holding Co ({{sofp.non_current_liabilities.amount_due_to_holding_company\|rm}}) | H | H | H | H | H | H | **HIGH** |
| Share Capital ({{sofp.equity.share_capital\|rm}}) | L | L | L | L | L | L | **LOW** |
| Admin Expenses ({{soci.administrative_expenses.total_administrative_expenses\|rm}}) | H | M | M | — | — | M | **MEDIUM-HIGH** |
| Interest Income ({{soci.other_income.interest_income\|rm}}) | L | L | L | — | — | L | **LOW** |
| **Going Concern** | — | — | — | — | — | — | **HIGH** |

### 3.2 Significant Risks Summary

Per ISA 315, the following are identified as **significant risks** requiring special audit consideration:

| # | Significant Risk | Rationale | Planned Response | W/P Ref |
|---|---|---|---|---|
| 1 | **Going concern** | Negative equity {{sofp.equity.total_equity\|rm}}; no revenue; dependent on holding company | Obtain financial support letter; assess cash flows; evaluate adequacy of disclosure | F1 |
| 2 | **Related party transactions** | Intercompany balances dominate SOFP; lack of arm's length evidence | Obtain confirmations; review terms; assess business rationale | C8, D10, F3 |
| 3 | **Management override of controls** | Presumed per ISA 240; single director with full authority | Journal entry testing; review estimates; evaluate unusual transactions | B2 |
| 4 | **PPE — rights and valuation** | Largest non-current asset; first year acquisition; verify ownership | Inspect titles; verify cost to SPA; assess impairment | C1 |
| 5 | **Director advance — S228 compliance** | Potential breach of Companies Act 2016 | Obtain resolutions; assess compliance; report if breach | C7 |

---

## 4. Linkage to Audit Response (ISA 330)

| Significant Risk | Overall Response | Specific Procedures | W/P Ref |
|---|---|---|---|
| Going concern | Modified opinion may be required | Financial support letter; cash flow review; 12-month assessment; disclosure review | F1 |
| Related party transactions | Extended substantive procedures | Confirmations; reconciliations; terms review; arm's length assessment; disclosure completeness | C8, D10, F3 |
| Management override | Journal entry testing | Test journal entries throughout the period; review estimates; evaluate unusual significant transactions | B2 |
| PPE rights and valuation | Title verification, impairment assessment | Title deed inspection; SPA verification; depreciation recalculation; impairment indicator review | C1 |
| Director advance S228 | Compliance verification | Resolution review; legal compliance assessment; disclosure | C7 |

---

## 5. Conclusion

The assertion-level risk assessment has been performed in accordance with ISA 315 for all significant account balances and classes of transactions. Five significant risks have been identified requiring special audit consideration.

Given the entity's limited internal control environment, a fully substantive audit approach will be adopted across all areas. The planned audit procedures are designed to respond to the identified risks at the assertion level.

This risk assessment will be updated during the course of the audit if new information comes to light that changes the assessment of risks.

| | |
|---|---|
| **Prepared by** | [Signature / Date] |
| **Reviewed by** | [Signature / Date] |
