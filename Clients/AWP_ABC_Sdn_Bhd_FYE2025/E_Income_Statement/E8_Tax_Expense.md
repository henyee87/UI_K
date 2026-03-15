# E8 — Tax Expense

| | |
|---|---|
| **Client** | {{company.name}} |
| **Year End** | {{company.financial_year_end}} |
| **Subject** | Tax Expense — Current Tax, Deferred Tax & Tax Reconciliation |
| **W/P Ref** | E8 |
| **Prepared By** | [Preparer] |
| **Date** | 2026-03-15 |
| **Reviewed By** | [Reviewer] |

---

## 1. Objective

To obtain sufficient appropriate audit evidence that:
- The current tax charge (or absence thereof) is correctly computed;
- Deferred tax is appropriately assessed and recognised (or reasons for non-recognition documented);
- The tax reconciliation (effective tax rate) is properly disclosed;
- Capital allowance computations are reasonable;
- Presentation and disclosure comply with {{company.reporting_framework}} Section 29 and the Income Tax Act 1967.

---

## 2. Risk Assessment & Assertion Linkage (ISA 315 / ISA 330)

| Assertion | Risk Level | Risk Description | Ref to A4 |
|---|---|---|---|
| **Accuracy/Valuation** | Medium | Tax computation may be incorrect; capital allowances may be misstated | A4-E8-1 |
| **Completeness** | Medium | Deferred tax asset may not be recognised or may be recognised inappropriately | A4-E8-2 |
| **Existence** | Low | Tax expense is nil — minimal existence risk | A4-E8-3 |
| **Presentation & Disclosure** | Medium | Tax reconciliation and disclosure requirements under MPERS S.29 | A4-E8-4 |
| **Estimate uncertainty (ISA 540)** | Medium | Deferred tax involves estimation of future taxable profits and recoverability | A4-E8-5 |

**Overall Risk Assessment:** Medium — The company is in a tax loss position. Key risks relate to (a) the accuracy of the tax computation and capital allowances, (b) whether a deferred tax asset should be recognised on unused tax losses and unabsorbed capital allowances, and (c) transfer pricing exposure on the interest-free holding company loan.

---

## 3. Tax Expense Summary

| Component | Amount (RM) | Reference |
|---|---|---|
| Current tax — Malaysian income tax | {{tax.current_tax|nil}} | No taxable income |
| Deferred tax — movement for the period | {{tax.deferred_tax|nil}} | See Section 7 |
| **Total tax expense** | **{{soci.tax_expense|nil}}** | SOCI |

---

## 4. Estimated Tax Computation

### 4.1 Current Tax Computation (YA 2025)

| | RM | Reference |
|---|---|---|
| **Loss before tax per accounts** | **({{soci.loss_before_tax|rm}})** | SOCI |
| | | |
| **Add: Non-deductible expenses** | | |
| Depreciation (replaced by capital allowance) | {{soci.administrative_expenses.depreciation|rm}} | S.39(1)(b) |
| Penalty charges | {{soci.administrative_expenses.penalty_charges|rm}} | S.39(1)(c) |
| General expenses — private/non-business portion (est.) | To determine | S.39(1)(a) |
| MV expenses — proportional restriction (est.) | To determine | See Section 5 |
| | | |
| **Less: Non-taxable income** | | |
| Interest income (if exempt) | To determine | Verify with tax agent |
| | | |
| **Adjusted loss** | **(estimate to be confirmed)** | |
| | | |
| **Less: Capital allowances** | | |
| Building — annual allowance (2%) | ({{tax.estimated_capital_allowance.building_aa|rm}}) | Schedule 3, ITA |
| Motor vehicle — initial allowance (20%) | ({{tax.estimated_capital_allowance.motor_vehicle_ia|rm}}) | Schedule 3, ITA |
| Motor vehicle — annual allowance (20%) | ({{tax.estimated_capital_allowance.motor_vehicle_aa|rm}}) | Schedule 3, ITA |
| **Total estimated capital allowances** | **({{tax.estimated_capital_allowance.total_ca|rm}})** | |
| | | |
| **Estimated tax loss / unabsorbed CA** | **(to be computed)** | |
| **Tax payable** | **Nil** | Company in loss position |

**Note:** {{tax.estimated_capital_allowance.note}}

### 4.2 Tax Rate

| Detail | Rate |
|---|---|
| Standard corporate tax rate | 24% |
| SME rate (first RM150,000 of chargeable income) | 15% |
| SME rate (RM150,001–RM600,000) | 17% |
| **Applicable to {{company.name}}** | N/A — no chargeable income (tax loss position) |
| SME eligibility | To assess — 100% foreign-owned; may not qualify for SME rate per Finance Act |

---

## 5. Capital Allowance Schedule

### 5.1 Building (Schedule 3, Income Tax Act 1967)

| Detail | Amount (RM) |
|---|---|
| Cost of building | {{ppe_schedule.building.closing_cost|rm}} |
| Date acquired | {{ppe_schedule.building.date_of_purchase}} |
| Qualifying expenditure | {{ppe_schedule.building.closing_cost|rm}} |
| Industrial building allowance (IBA) rate | 2% p.a. (if qualifies as industrial building) |
| Annual allowance (estimated) | {{tax.estimated_capital_allowance.building_aa|rm}} |
| **Note** | Building used as property investment — IBA eligibility depends on usage. If not industrial building, no CA available on building. Verify with {{company.tax_agent}}. |

### 5.2 Motor Vehicle (Schedule 3, Income Tax Act 1967)

| Detail | Amount (RM) |
|---|---|
| Cost of motor vehicle | {{ppe_schedule.motor_vehicle.closing_cost|rm}} |
| Date acquired | {{ppe_schedule.motor_vehicle.date_of_purchase}} |
| Tax qualifying expenditure (QE) cap | RM100,000 (non-EEV, cost > RM150,000) |
| Initial allowance (20% x QE) | {{tax.estimated_capital_allowance.motor_vehicle_ia|rm}} |
| Annual allowance (20% x QE) | {{tax.estimated_capital_allowance.motor_vehicle_aa|rm}} |
| **Note** | Toyota Alphard cost of {{ppe_schedule.motor_vehicle.additions|rm}} exceeds RM150,000. QE capped at RM100,000 (assuming non-EEV). Verify with {{company.tax_agent}}. |

### 5.3 Land

| Detail | Amount (RM) |
|---|---|
| Cost of land | {{ppe_schedule.land.closing_cost|rm}} |
| Capital allowance | Nil — land is not a qualifying asset |

### 5.4 Summary of Estimated Capital Allowances

| Asset | QE (RM) | IA (RM) | AA (RM) | Total CA (RM) |
|---|---|---|---|---|
| Building (if qualifies) | {{ppe_schedule.building.closing_cost|rm}} | Nil | {{tax.estimated_capital_allowance.building_aa|rm}} | {{tax.estimated_capital_allowance.building_aa|rm}} |
| Motor vehicle | RM100,000 (capped) | {{tax.estimated_capital_allowance.motor_vehicle_ia|rm}} | {{tax.estimated_capital_allowance.motor_vehicle_aa|rm}} | RM112,240 |
| **Total** | | | | **{{tax.estimated_capital_allowance.total_ca|rm}}** |

---

## 6. Tax Reconciliation — Effective Tax Rate

| | RM | % |
|---|---|---|
| Loss before tax | ({{soci.loss_before_tax|rm}}) | |
| Tax at statutory rate (24%) | ({{soci.loss_before_tax|rm}} x 24%) | 24% |
| **Tax effects of:** | | |
| Non-deductible expenses (depreciation, penalties, etc.) | + [Amount] | |
| Capital allowances | - [Amount] | |
| Unrecognised deferred tax asset on tax losses | + [Amount] | |
| **Tax expense** | **Nil** | **0%** |

*Detailed reconciliation to be finalised with {{company.tax_agent}}*

---

## 7. Deferred Tax Assessment (MPERS Section 29 / ISA 540)

### 7.1 Temporary Differences

| Item | Carrying Amount (RM) | Tax Base (RM) | Temporary Difference (RM) | DTA / DTL |
|---|---|---|---|---|
| PPE — Building | {{ppe_schedule.building.nbv_current|rm}} | [Tax WDV — to compute] | [Difference] | DTL (if CA > depr) |
| PPE — Motor vehicle | {{ppe_schedule.motor_vehicle.nbv_current|rm}} | [Tax WDV — to compute] | [Difference] | DTL (if CA > depr) |
| Unused tax losses | N/A | [Tax loss amount] | [Loss amount] | DTA |
| Unabsorbed capital allowances | N/A | [UCA amount] | [UCA amount] | DTA |

### 7.2 Recognition Assessment — Deferred Tax Asset

Under MPERS Section 29.7, a deferred tax asset is recognised only to the extent that it is **probable** that future taxable profit will be available against which the deductible temporary difference can be utilised.

| Criterion | Assessment |
|---|---|
| Does the entity have a history of taxable profits? | **No** — first financial period, in loss |
| Are there future taxable profits expected? | **Uncertain** — no operating revenue, property investment entity, dependent on holding company |
| Is there a business plan showing future profitability? | **Not available** |
| Are there taxable temporary differences to absorb the DTA? | Partial — PPE timing differences create DTL |
| Going concern uncertainty | **Yes** — negative equity, dependent on holding company |

**Conclusion on DTA recognition:** Based on the assessment above, it is **not probable** that sufficient future taxable profits will be available. Therefore, the deferred tax asset on unused tax losses and unabsorbed capital allowances should **NOT be recognised**.

### 7.3 Deferred Tax Liability

| Detail | Assessment |
|---|---|
| PPE timing differences | CA may exceed accounting depreciation, creating a DTL |
| However | Entity is in a tax loss position — the DTL would be offset against the DTA (unused losses) |
| Net position | Expected net DTA (not recognised) — therefore nil DTL to recognise |

**Deferred tax position: Nil** — Neither DTA nor DTL recognised.

### 7.4 Tax Loss Carry Forward

| Detail | Amount |
|---|---|
| Estimated unused tax losses | To be computed by {{company.tax_agent}} |
| Estimated unabsorbed capital allowances | To be computed |
| Carry forward period | Tax losses: 10 consecutive YAs (post-Finance Act 2021 amendment) |
| Expiry | Estimated YA 2035 (subject to conditions) |

**Disclosure requirement:** Unrecognised DTA amount must be disclosed in the notes under MPERS Section 29.

---

## 8. Audit Procedures Performed

### 8.1 Current Tax

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Obtained draft tax computation from {{company.tax_agent}} | [ ] | [Result] |
| 2 | Reviewed tax computation for accuracy — agreed loss before tax to SOCI | [ ] | [Result] |
| 3 | Verified add-backs and deductions are appropriate | [ ] | [Result] |
| 4 | Reviewed capital allowance computation for accuracy | [ ] | [Result] |
| 5 | Confirmed MV QE cap applied correctly | [ ] | [Result] |
| 6 | Verified building CA eligibility (industrial building test) | [ ] | [Result] |
| 7 | Confirmed no tax payable (company in loss position) | [ ] | [Result] |
| 8 | Verified no CP204 (estimated tax) payments made or required | [ ] | [Result] |
| 9 | Confirmed tax return filing status — Form C due within 7 months of FYE | [ ] | Due by 31 Dec 2025 |

### 8.2 Deferred Tax (ISA 540 — Accounting Estimates)

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Identified all temporary differences (PPE, tax losses, UCA) | [ ] | See Section 7.1 |
| 2 | Assessed probability of future taxable profits | [ ] | Not probable — see Section 7.2 |
| 3 | Reviewed management's assessment of DTA recoverability | [ ] | [Result] |
| 4 | Challenged key assumptions — no revenue, negative equity, going concern risk | [ ] | Supports non-recognition |
| 5 | Concluded on DTA non-recognition | [ ] | Appropriate under MPERS S.29 |
| 6 | Verified DTL computation (if any) — PPE timing differences | [ ] | [Result] |
| 7 | Confirmed net deferred tax position is nil | [ ] | [Result] |

### 8.3 Transfer Pricing Exposure

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Assessed transfer pricing risk on interest-free loan from {{related_parties.holding_company.name}} | [ ] | Risk identified — refer D5 |
| 2 | Discussed with {{company.tax_agent}} on TP documentation requirements | [ ] | [Result] |
| 3 | Assessed whether IRB may impute deemed interest income/expense | [ ] | [Result] |
| 4 | Considered S.140A ITA 1967 implications | [ ] | [Result] |

### 8.4 Presentation & Disclosure

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Verified tax expense of nil is disclosed in SOCI | [ ] | [Result] |
| 2 | Verified tax reconciliation is disclosed in notes | [ ] | [Result] |
| 3 | Verified unrecognised DTA is disclosed with amount and nature | [ ] | [Result] |
| 4 | Verified tax loss carry forward period is disclosed | [ ] | [Result] |
| 5 | Verified compliance with MPERS Section 29 disclosure requirements | [ ] | [Result] |

---

## 9. SME Status Assessment

| Criterion | Assessment |
|---|---|
| Paid-up capital | {{sofp.equity.share_capital|rm}} — not exceeding RM2.5 million |
| Gross income | Nil — not exceeding RM50 million |
| Ownership | 100% by {{shareholders.shareholder_1.name}} — **foreign company** |
| SME eligibility | **May not qualify** — Section 2B(1A) Finance Act requires not more than 20% owned by foreign companies. Entity is 100% foreign-owned. |
| Impact | Standard 24% tax rate applies (not preferential SME rate of 15%/17%) |

---

## 10. Tax Compliance Review

| Item | Status | Deadline |
|---|---|---|
| Form CP204 (tax estimate) | To confirm if filed | Within 30 days before start of basis period |
| Form C (tax return) | Not yet due | 31 Dec 2025 (7 months after FYE) |
| Form E (employer return) | To confirm filing | 31 March 2026 |
| Transfer pricing documentation | Required — significant related party transactions | Contemporaneous |
| Withholding tax | Not applicable (no foreign payments identified) | N/A |
| SST registration | Review required — check if threshold exceeded | N/A |

---

## 11. Evidence Evaluation (ISA 500)

| Evidence | Source | Reliability | Obtained |
|---|---|---|---|
| Draft tax computation | {{company.tax_agent}} (external) | Moderate-High | [ ] |
| Capital allowance schedule | {{company.tax_agent}} (external) | Moderate-High | [ ] |
| Tax loss computation | {{company.tax_agent}} (external) | Moderate-High | [ ] |
| Form C filing confirmation | LHDN (external) | High | [ ] |
| CP204 status | LHDN (external) | High | [ ] |
| Management assessment of DTA recoverability | Client (management) | Low-Moderate | [ ] |
| Business plan / profit projections | Client (management) | Low | [ ] — may not exist |

---

## 12. Issues & Matters Arising

| # | Issue | Impact | Action Required | Status |
|---|---|---|---|---|
| 1 | Tax computation not yet received from {{company.tax_agent}} | Medium | Request draft tax computation | Open |
| 2 | Building CA eligibility — is the property an "industrial building"? | Medium | Verify with {{company.tax_agent}}; if property is for investment/residential, building CA may not be available | Open |
| 3 | MV QE cap — confirm Toyota Alphard is non-EEV, QE capped at RM100,000 | Low | Verify with {{company.tax_agent}} | Open |
| 4 | DTA non-recognition — must disclose unrecognised amount | Medium | Compute total unrecognised DTA for note disclosure | Open |
| 5 | Transfer pricing — interest-free loan from foreign holding company | Medium | Ensure TP documentation covers this arrangement; assess S.140A exposure | Open |
| 6 | SME status — 100% foreign-owned, likely not SME for tax purposes | Low | Confirm with {{company.tax_agent}}; ensure standard 24% rate applied in reconciliation | Open |
| 7 | Tax return filing deadline — Form C due 31 Dec 2025 | Low | Confirm filing status with {{company.tax_agent}} | Open |
| 8 | Tax loss carry forward — 10-year limit | Low | Ensure proper tracking and disclosure of loss expiry | Open |

---

## 13. Conclusion

Based on the audit procedures performed:

- Tax expense is **nil** for the period ending {{company.financial_year_end}} — the entity incurred a loss before tax of ({{soci.loss_before_tax|rm}}) and has no chargeable income.
- **Current tax:** Nil — company in tax loss position after accounting for estimated capital allowances of {{tax.estimated_capital_allowance.total_ca|rm}}.
- **Deferred tax:** Nil — DTA on unused tax losses and unabsorbed CA is not recognised as it is not probable that sufficient future taxable profits will be available (no revenue, negative equity, going concern uncertainty).
- Capital allowances are estimated pending confirmation from {{company.tax_agent}}.
- Transfer pricing risk exists on the interest-free loan from {{related_parties.holding_company.name}} — coordination with tax agent required.

**Subject to** receipt and review of the final tax computation from {{company.tax_agent}} and resolution of the building CA eligibility question, the tax expense of **nil** is **appropriately stated** in accordance with {{company.reporting_framework}} Section 29 and the Income Tax Act 1967.

| | |
|---|---|
| **Prepared by** | [Signature] |
| **Date** | [Date] |
| **Reviewed by** | [Signature] |
| **Date** | [Date] |
