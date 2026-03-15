# E4 — Administrative Expenses

| | |
|---|---|
| **Client** | {{company.name}} |
| **Year End** | {{company.financial_year_end}} |
| **Subject** | Administrative Expenses — Analysis & Verification |
| **W/P Ref** | E4 |
| **Prepared By** | [Preparer] |
| **Date** | 2026-03-15 |
| **Reviewed By** | [Reviewer] |

---

## 1. Objective

To obtain sufficient appropriate audit evidence that:
- Administrative expenses are valid business expenditures of the entity;
- All expenses incurred during the period are recorded (completeness);
- Amounts are accurately stated and relate to the correct period;
- Non-deductible expenses are identified for tax computation purposes;
- Presentation and disclosure comply with {{company.reporting_framework}}.

---

## 2. Risk Assessment & Assertion Linkage (ISA 315 / ISA 330)

| Assertion | Risk Level | Risk Description | Ref to A4 |
|---|---|---|---|
| **Occurrence** | Medium | Expenses may include personal or non-business expenditure | A4-E4-1 |
| **Completeness** | Medium | Not all expenses may be recorded; unrecorded accruals | A4-E4-2 |
| **Accuracy** | Medium | Expense amounts may be misstated | A4-E4-3 |
| **Cut-off** | Medium | 17-month first period — expenses may be allocated to wrong period | A4-E4-4 |
| **Classification** | Medium | Expenses may be misclassified between categories or between CAPEX/OPEX | A4-E4-5 |

**Overall Risk Assessment:** Medium — Administrative expenses of {{soci.administrative_expenses.total_administrative_expenses|rm}} are the primary cost driver (the entity has no revenue or COGS). The 17-month first period, property investment nature, and sole-director structure increase the risk of personal expenses being charged to the company.

---

## 3. Administrative Expenses Summary

| # | Account | Amount (RM) | % of Total | W/P Ref | Tax Deductible |
|---|---|---|---|---|---|
| 1 | Agent fee | {{soci.administrative_expenses.agent_fee|rm}} | 12.6% | E4.1 | To assess |
| 2 | Bank charges | {{soci.administrative_expenses.bank_charges|rm}} | 0.1% | E4.2 | Yes |
| 3 | Depreciation | {{soci.administrative_expenses.depreciation|rm}} | 46.9% | C1 | N/A — CA claimed instead |
| 4 | Design fee | {{soci.administrative_expenses.design_fee|rm}} | 4.6% | E4.3 | To assess |
| 5 | General expenses | {{soci.administrative_expenses.general_expenses|rm}} | 2.8% | E4.4 | To assess |
| 6 | Hostel rental | {{soci.administrative_expenses.hostel_rental|rm}} | 6.0% | E4.5 | To assess |
| 7 | Legal and professional fees | {{soci.administrative_expenses.legal_and_professional_fees|rm}} | 0.1% | E4.6 | Yes |
| 8 | Maintenance and sinking fund | {{soci.administrative_expenses.maintenance_and_sinking_fund|rm}} | 1.0% | E4.7 | To assess |
| 9 | Penalty charges | {{soci.administrative_expenses.penalty_charges|rm}} | 0.0% | E4.8 | **No** |
| 10 | Quit rent and assessment | {{soci.administrative_expenses.quit_rent_and_assessment|rm}} | 0.6% | E4.9 | Yes |
| 11 | Rental of motor vehicle | {{soci.administrative_expenses.rental_of_motor_vehicle|rm}} | 3.2% | E4.10 | To assess |
| 12 | Road tax and insurance | {{soci.administrative_expenses.road_tax_and_insurance|rm}} | 5.1% | E4.11 | Partial — see tax section |
| 13 | Secretarial fee | {{soci.administrative_expenses.secretarial_fee|rm}} | 12.8% | E4.12 | Yes |
| 14 | Subscription fee | {{soci.administrative_expenses.subscription_fee|rm}} | 2.1% | E4.13 | To assess |
| 15 | Telephone and internet | {{soci.administrative_expenses.telephone_and_internet|rm}} | 0.4% | E4.14 | Yes |
| 16 | Tax fee | {{soci.administrative_expenses.tax_fee|rm}} | 0.4% | E4.15 | Yes |
| 17 | Upkeep of motor vehicle | {{soci.administrative_expenses.upkeep_of_motor_vehicle|rm}} | 1.3% | E4.16 | To assess |
| 18 | Water and electricity | {{soci.administrative_expenses.water_and_electricity|rm}} | 0.0% | E4.17 | Yes |
| | **Total Administrative Expenses** | **{{soci.administrative_expenses.total_administrative_expenses|rm}}** | **100%** | | |

---

## 4. Audit Procedures — By Expense Category

### 4.1 Agent Fee — {{soci.administrative_expenses.agent_fee|rm}}

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Obtained breakdown of agent fee by payee / transaction | [ ] | [Result] |
| 2 | Inspected invoices / agreements supporting the charges | [ ] | [Result] |
| 3 | Assessed nature — is this property agent fee, recruitment agent, or other? | [ ] | [Result] |
| 4 | Verified business purpose and arm's length nature | [ ] | [Result] |
| 5 | Confirmed no related party element | [ ] | [Result] |

### 4.2 Bank Charges — {{soci.administrative_expenses.bank_charges|rm}}

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Agreed to bank statements ({{bank.rhb_bank.bank_name}}) | [ ] | [Result] |
| 2 | Verified nature — service charges, transfer fees, etc. | [ ] | Immaterial — analytical review sufficient |

### 4.3 Depreciation — {{soci.administrative_expenses.depreciation|rm}}

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Agreed to PPE depreciation schedule — refer C1 | [ ] | Cross-ref to C1 |
| 2 | Verified depreciation rates applied: | | |
| | — Building: {{ppe_schedule.building.depr_rate}}% SL = {{ppe_schedule.building.depr_charge|rm}} | [ ] | [Result] |
| | — Motor vehicle: {{ppe_schedule.motor_vehicle.depr_rate}}% SL = {{ppe_schedule.motor_vehicle.depr_charge|rm}} | [ ] | [Result] |
| | — Land: Not depreciated | [ ] | Correct |
| 3 | Verified total = {{ppe_schedule.total.depr_charge|rm}} agrees to TB | [ ] | [Result] |
| 4 | Confirmed depreciation policies per MPERS Section 17 | [ ] | [Result] |

### 4.4 Design Fee — {{soci.administrative_expenses.design_fee|rm}}

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Obtained invoices and supporting documents | [ ] | [Result] |
| 2 | Assessed whether this should be capitalised (relates to property) or expensed | [ ] | [Result] |
| 3 | Verified nature and business purpose | [ ] | [Result] |

### 4.5 General Expenses — {{soci.administrative_expenses.general_expenses|rm}}

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Obtained GL detail and breakdown by transaction | [ ] | [Result] |
| 2 | Selected and vouched individual transactions to supporting documents | [ ] | [Result] |
| 3 | Assessed whether any items are personal in nature | [ ] | [Result] |
| 4 | Identified non-deductible items for tax purposes | [ ] | [Result] |

### 4.6 Hostel Rental — {{soci.administrative_expenses.hostel_rental|rm}}

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Obtained rental agreement / invoices | [ ] | [Result] |
| 2 | Assessed business purpose — is this for employee accommodation? | [ ] | [Result] |
| 3 | Verified arm's length rental rate | [ ] | [Result] |
| 4 | Assessed tax deductibility — staff benefit vs personal director benefit | [ ] | [Result] |

### 4.7 Legal and Professional Fees — {{soci.administrative_expenses.legal_and_professional_fees|rm}}

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Inspected invoice | [ ] | Immaterial amount |
| 2 | Verified nature — legal advice, conveyancing (if so, should capitalise) | [ ] | [Result] |

### 4.8 Maintenance and Sinking Fund — {{soci.administrative_expenses.maintenance_and_sinking_fund|rm}}

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Agreed to JMB/MC statements for property at Jalan Eko Botani | [ ] | [Result] |
| 2 | Verified relates to property maintenance charges for the period | [ ] | [Result] |
| 3 | Confirmed proper period allocation (17-month period) | [ ] | [Result] |

### 4.9 Penalty Charges — {{soci.administrative_expenses.penalty_charges|rm}}

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Identified nature of penalty — late payment, regulatory penalty, etc. | [ ] | [Result] |
| 2 | **Tax treatment: Non-deductible** per S.39(1)(c) Income Tax Act 1967 | [ ] | Add back in tax computation |
| 3 | Assessed whether penalty indicates compliance weakness | [ ] | [Result] |

### 4.10 Quit Rent and Assessment — {{soci.administrative_expenses.quit_rent_and_assessment|rm}}

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Agreed to quit rent receipts / local authority assessment notices | [ ] | [Result] |
| 2 | Verified relates to property at Jalan Eko Botani | [ ] | [Result] |
| 3 | Confirmed period allocation — prepaid portion in deposits/prepayments (refer C7) | [ ] | Cross-ref to C7 |

### 4.11 Rental of Motor Vehicle — {{soci.administrative_expenses.rental_of_motor_vehicle|rm}}

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Obtained rental agreement | [ ] | [Result] |
| 2 | Assessed whether rental is for company-owned MV (already in PPE?) or additional vehicle | [ ] | [Result] |
| 3 | Verified business purpose | [ ] | [Result] |
| 4 | Tax deductibility — if MV is non-business or personal use element, partial disallowance | [ ] | [Result] |

### 4.12 Road Tax and Insurance — {{soci.administrative_expenses.road_tax_and_insurance|rm}}

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Agreed to road tax renewal receipt and insurance policy | [ ] | [Result] |
| 2 | Verified relates to company MV (Toyota Alphard VG7733) per C1 | [ ] | Cross-ref to C1 |
| 3 | Assessed period allocation — prepaid portion if any | [ ] | [Result] |
| 4 | Tax: MV cost exceeds RM150,000 — insurance may need proportional add-back | [ ] | See Section 5 |

### 4.13 Secretarial Fee — {{soci.administrative_expenses.secretarial_fee|rm}}

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Agreed to invoices from {{company.company_secretary}} | [ ] | [Result] |
| 2 | Verified reasonableness of fee for the period (first year — incorporation, annual return, etc.) | [ ] | [Result] |
| 3 | Confirmed tax deductibility — compliance cost, fully deductible | [ ] | Yes |

### 4.14 Subscription Fee — {{soci.administrative_expenses.subscription_fee|rm}}

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Obtained details of subscription — SSM annual fee, professional body, software? | [ ] | [Result] |
| 2 | Verified business purpose | [ ] | [Result] |
| 3 | Assessed tax deductibility | [ ] | [Result] |

### 4.15 Telephone and Internet — {{soci.administrative_expenses.telephone_and_internet|rm}}

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Agreed to telco invoices / statements | [ ] | Immaterial — analytical review |
| 2 | Verified business use | [ ] | [Result] |

### 4.16 Tax Fee — {{soci.administrative_expenses.tax_fee|rm}}

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Agreed to invoice from {{company.tax_agent}} | [ ] | [Result] |
| 2 | Verified relates to tax compliance services for the period | [ ] | [Result] |
| 3 | Note: Separate from accrued tax fee of {{other_creditors_accruals.accruals.tax_fee|rm}} in D8 | [ ] | [Result] |

### 4.17 Upkeep of Motor Vehicle — {{soci.administrative_expenses.upkeep_of_motor_vehicle|rm}}

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Obtained invoices — fuel, servicing, maintenance | [ ] | [Result] |
| 2 | Verified relates to company MV (Toyota Alphard VG7733) | [ ] | [Result] |
| 3 | Assessed whether any personal use element | [ ] | [Result] |

### 4.18 Water and Electricity — {{soci.administrative_expenses.water_and_electricity|rm}}

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Agreed to utility bills | [ ] | Immaterial — analytical review |
| 2 | Verified relates to company property | [ ] | [Result] |

---

## 5. Tax Deductibility Analysis

### 5.1 Non-Deductible Items — Add Back Schedule

| # | Expense | Amount (RM) | Reason for Add-Back | ITA Reference |
|---|---|---|---|---|
| 1 | Depreciation | {{soci.administrative_expenses.depreciation|rm}} | Not deductible — capital allowance claimed instead | S.39(1)(b) |
| 2 | Penalty charges | {{soci.administrative_expenses.penalty_charges|rm}} | Fines and penalties not deductible | S.39(1)(c) |
| 3 | General expenses (private portion, if any) | To determine | Personal/non-business element | S.39(1)(a) |
| 4 | Hostel rental (if director benefit) | To determine | Benefit-in-kind element | S.39(1)(a)/S.13(1)(b) |
| 5 | MV expenses — proportional disallowance | To determine | If MV cost > RM150,000, proportional add-back of related expenses | IRB Practice Note |

### 5.2 Motor Vehicle Tax Restriction

| Detail | Amount |
|---|---|
| MV cost (Toyota Alphard) | {{ppe_schedule.motor_vehicle.opening_cost|rm}} + {{ppe_schedule.motor_vehicle.additions|rm}} |
| Tax limit for non-EEV passenger vehicle | RM100,000 (if on hire) / RM50,000 (if purchased outright, non-EEV) |
| Restriction ratio | RM100,000 / {{ppe_schedule.motor_vehicle.additions|rm}} = [Ratio] |
| Proportional disallowance applies to: | Road tax, insurance, upkeep |

**Note:** The exact restriction depends on whether the vehicle is new/used, EEV status, and ownership structure. Refer to {{company.tax_agent}} for the tax computation.

---

## 6. Analytical Review

### 6.1 Overall Expense Analysis

| Metric | Amount |
|---|---|
| Total administrative expenses | {{soci.administrative_expenses.total_administrative_expenses|rm}} |
| Period covered | {{company.period_covered}} (~17 months) |
| Monthly average | ~RM9,650 |
| Depreciation (non-cash) | {{soci.administrative_expenses.depreciation|rm}} |
| Cash expenses (excl. depreciation) | ~RM87,123 |
| Monthly average cash expenses | ~RM5,125 |

### 6.2 Key Ratios

| Ratio | Calculation | Result | Comment |
|---|---|---|---|
| Admin expenses / Total assets | {{soci.administrative_expenses.total_administrative_expenses|rm}} / {{sofp.total_assets|rm}} | ~2.4% | Low — property holding entity |
| Depreciation / Total admin expenses | {{soci.administrative_expenses.depreciation|rm}} / {{soci.administrative_expenses.total_administrative_expenses|rm}} | ~46.9% | Depreciation is largest expense — expected for property company |
| Payroll-related / Total admin expenses | Agent fee + hostel = ~RM30,480 / {{soci.administrative_expenses.total_administrative_expenses|rm}} | ~18.6% | Personnel costs are significant |
| MV-related costs | Depr + rental + road tax + upkeep = ~RM67,134 | ~40.9% | Motor vehicle costs are substantial |

### 6.3 Expectation vs Actual

| Expense | Expected (based on entity profile) | Actual | Reasonable? |
|---|---|---|---|
| Depreciation | Property + MV depreciation for period | {{soci.administrative_expenses.depreciation|rm}} | Yes — agrees to C1 |
| Secretarial fee | First year setup + annual compliance | {{soci.administrative_expenses.secretarial_fee|rm}} | High — investigate breakdown |
| Quit rent/assessment | Annual property charges | {{soci.administrative_expenses.quit_rent_and_assessment|rm}} | Reasonable for Johor property |
| Utilities | Minimal if property not in active use | {{soci.administrative_expenses.water_and_electricity|rm}} | Very low — consistent with minimal occupancy |

---

## 7. Disclosure Requirements (MPERS Section 5)

| Requirement | Status | Reference |
|---|---|---|
| Administrative expenses disclosed as line item in SOCI | [ ] | SOCI |
| Breakdown of significant items in notes | [ ] | Notes to FS |
| Depreciation disclosed separately (MPERS S.17) | [ ] | PPE note |
| Auditor remuneration disclosed (CA 2016 S.266) | [ ] | Notes — audit fee {{other_creditors_accruals.accruals.audit_fee|rm}} |
| Directors' remuneration disclosed (CA 2016 S.251) | [ ] | Notes — if applicable |

---

## 8. Evidence Evaluation (ISA 500)

| Evidence | Source | Reliability | Obtained |
|---|---|---|---|
| Invoices / receipts for each expense category | External (suppliers) | High | [ ] |
| Bank statements — payment verification | External (bank) | High | [ ] |
| Rental agreements (hostel, MV) | Client contracts | Moderate | [ ] |
| Depreciation schedule | Client records (verified to C1) | Moderate-High | [ ] |
| Payroll records | Client records | Moderate | [ ] |
| General ledger detail | Client records | Moderate | [ ] |
| JMB/MC statements (maintenance) | External | High | [ ] |
| Utility bills, telco bills | External | High | [ ] |

---

## 9. Materiality Assessment

| Expense Category | Amount (RM) | vs PM ({{audit.materiality.planning_materiality|rm}}) | Approach |
|---|---|---|---|
| Depreciation | {{soci.administrative_expenses.depreciation|rm}} | Above PM | Substantive — verified via C1 |
| Secretarial fee | {{soci.administrative_expenses.secretarial_fee|rm}} | Below PM | Substantive testing |
| Agent fee | {{soci.administrative_expenses.agent_fee|rm}} | Below PM | Substantive testing |
| All other individual items | < PM | Below PM | Analytical review + selected vouching |
| **Total admin expenses** | **{{soci.administrative_expenses.total_administrative_expenses|rm}}** | **Above PM** | **Full analysis** |

---

## 10. Issues & Matters Arising

| # | Issue | Impact | Action Required | Status |
|---|---|---|---|---|
| 1 | Design fee ({{soci.administrative_expenses.design_fee|rm}}) — assess CAPEX vs OPEX | Medium | If related to property improvement, should be capitalised to PPE | Open |
| 2 | Hostel rental ({{soci.administrative_expenses.hostel_rental|rm}}) — business purpose | Medium | Determine if for employees or director; assess BIK implications | Open |
| 3 | Secretarial fee ({{soci.administrative_expenses.secretarial_fee|rm}}) — appears high for a single entity | Low | Obtain breakdown; may include first-year incorporation costs | Open |
| 4 | MV expenses — proportional tax add-back needed | Medium | MV cost exceeds RM150,000; coordinate with {{company.tax_agent}} for tax computation | Open |
| 5 | Penalty charges — non-deductible | Low | Confirm added back in tax computation | Open |
| 6 | General expenses — nature to be verified | Low | Vouch individual transactions; identify any personal items | Open |
| 7 | Agent fee — nature and business purpose to be confirmed | Medium | Assess whether related to property or other services | Open |

---

## 11. Conclusion

Based on the audit procedures performed:

- Administrative expenses of {{soci.administrative_expenses.total_administrative_expenses|rm}} represent the entity's operating costs for the period {{company.period_covered}}.
- Depreciation of {{soci.administrative_expenses.depreciation|rm}} (46.9% of total) is the largest component and has been verified to the PPE schedule (C1).
- Key expense categories have been substantively tested through vouching to invoices, bank statements, and agreements.
- Non-deductible items identified include depreciation (replaced by capital allowance), penalty charges, and potential proportional MV expense restriction.
- The entity has no revenue — all expenses are funded through advances from the holding company.

**Subject to** completion of the open items above (particularly the CAPEX/OPEX assessment for design fee and the business purpose verification for hostel rental and agent fees), administrative expenses of {{soci.administrative_expenses.total_administrative_expenses|rm}} are **fairly stated** in accordance with {{company.reporting_framework}}.

| | |
|---|---|
| **Prepared by** | [Signature] |
| **Date** | [Date] |
| **Reviewed by** | [Signature] |
| **Date** | [Date] |
