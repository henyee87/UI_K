# C10 — Tax Recoverable and Deferred Tax Asset

| Field | Detail |
|-------|--------|
| **Client** | {{company.name}} |
| **Financial Year End** | {{company.financial_year_end}} |
| **Subject** | Tax Recoverable, Deferred Tax Asset, and Capital Allowance Computation |
| **W/P Ref** | C10 |
| **Prepared By** | [Preparer] |
| **Date** | [Date] |
| **Reviewed By** | [Reviewer] |

---

## 1. Objective

To obtain sufficient appropriate audit evidence that:

- The tax position of {{company.name}} is correctly determined and presented
- Any tax recoverable or deferred tax asset is appropriately recognised (or not recognised) per MPERS Section 29
- Capital allowance computations are reasonable
- The entity's loss position is correctly reflected in the financial statements

**ISA References:** ISA 500 (Audit Evidence), ISA 540 (Accounting Estimates — deferred tax), ISA 315 (Risk Assessment)

---

## 2. Risk Assessment & Linkage to A4

| Risk ID | Risk Description | Assertion | Inherent Risk | Control Risk | Audit Risk | Response |
|---------|-----------------|-----------|---------------|--------------|------------|----------|
| A4-C10-01 | Deferred tax asset may be recognised when future taxable profits are uncertain | Valuation | High | Medium | High | Assess probability of future taxable profits; review management forecasts |
| A4-C10-02 | Capital allowance computation may be incorrect — first year claim rates | Accuracy | Medium | Medium | Medium | Recalculate capital allowances; verify qualifying expenditure |
| A4-C10-03 | Company is in a loss position — going concern implications for DTA recoverability | Valuation | High | High | High | Link to going concern assessment (F1); assess forecast profitability |
| A4-C10-04 | Tax payment on behalf of related company may affect company's tax position | Completeness | Medium | Medium | Medium | Clarify nature of tax payment of RM {{related_company_account.abc_related_co.payment_on_behalf_tax}} |

---

## 3. Materiality Assessment

| Threshold | Amount |
|-----------|--------|
| Planning Materiality (PM) | RM {{audit.materiality.planning_materiality}} |
| Performance Materiality | RM {{audit.materiality.performance_materiality}} |
| Trivial Threshold | RM {{audit.materiality.trivial_threshold}} |

**Tax expense per SOCI:** RM {{soci.tax_expense}} (nil). **Deferred tax per SOFP:** RM {{tax.deferred_tax}} (nil). While current balances are nil, the potential deferred tax asset on unused losses and capital allowances could be material and must be assessed.

---

## 4. Current Tax Position

### 4.1 Tax Computation Summary

| Description | Amount (RM) |
|-------------|-------------|
| Loss before tax per SOCI | {{soci.loss_before_tax}} |
| Add back: Non-deductible expenses | [To be computed by tax agent] |
| Less: Non-taxable income | [To be computed by tax agent] |
| **Adjusted loss** | **[To be confirmed]** |
| Less: Capital allowances | [See Section 5 below] |
| **Tax loss for the period** | **[To be confirmed]** |
| | |
| Tax payable | {{tax.current_tax}} |
| Tax recoverable | Nil |

### 4.2 Current Tax Assessment

| Factor | Detail |
|--------|--------|
| Tax status | Loss-making entity — no tax payable |
| Current tax per SOCI | RM {{tax.current_tax}} (nil) |
| CP204 (estimate of tax payable) | [To be confirmed — as first year entity, verify if CP204 filed] |
| Tax instalments paid | [To be confirmed — if CP204 filed, any instalments paid would create tax recoverable] |
| S108 penalty exposure | [Assess — if no CP204 filed, verify compliance] |

> **Note:** {{tax.tax_note}}

### 4.3 Tax Agent Review

| Detail | Information |
|--------|------------|
| Tax agent | {{company.tax_agent}} |
| Tax computation prepared? | [To be confirmed — obtain from tax agent] |
| Tax return (Form C) filed? | [To be confirmed — filing deadline is within 7 months of FYE] |
| CP204 estimate filed? | [To be confirmed] |

---

## 5. Capital Allowance Computation (Estimated)

### 5.1 Building — No.1, Jalan Eko Botani 2/12

| Description | Amount (RM) |
|-------------|-------------|
| Qualifying building expenditure (QBE) | {{sofp.non_current_assets.ppe_building_cost}} |
| Initial allowance (IA) — industrial building 10% | {{tax.estimated_capital_allowance.building_ia}} |
| Annual allowance (AA) — {{ppe_schedule.building.depr_rate}}% (pro-rata) | {{tax.estimated_capital_allowance.building_aa}} |

> **Assessment:** The property at {{company.business_address}} is described as a cluster house. Under the Income Tax Act 1967, **capital allowance is only available for industrial buildings** (S2, Schedule 3). A residential property used for investment/holding purposes is **unlikely to qualify** for industrial building allowance.
>
> **Action required:** Clarify with tax agent whether this property qualifies as an industrial building. If used as a hostel (evidenced by hostel rental expense of RM {{soci.administrative_expenses.hostel_rental}}), it may partially qualify. Otherwise, no capital allowance is available on the building.

### 5.2 Motor Vehicle — Toyota Alphard VG7733

| Description | Amount (RM) |
|-------------|-------------|
| Qualifying plant expenditure (QPE) | {{sofp.non_current_assets.ppe_motor_vehicle_cost}} |
| Cap on motor vehicle QP (non-commercial, cost > RM 150,000) | RM 100,000 (capped per Schedule 3, Para 19A) |
| Initial allowance (IA) — 20% on RM 100,000 | [RM 20,000 — estimated] |
| Annual allowance (AA) — 20% on RM 100,000 (pro-rata) | [RM 20,000 x months/12 — estimated] |

> **Note:** For motor vehicles costing more than RM 150,000, the qualifying expenditure for capital allowance purposes is capped at **RM 100,000** (non-commercial vehicle). Since the Toyota Alphard cost RM {{sofp.non_current_assets.ppe_motor_vehicle_cost}} (exceeds RM 150,000), the cap applies. This creates a permanent difference between accounting depreciation and tax capital allowance.

### 5.3 Capital Allowance Summary (Estimated)

| Asset | IA (RM) | AA (RM) | Total CA (RM) |
|-------|---------|---------|---------------|
| Building | {{tax.estimated_capital_allowance.building_ia}} | {{tax.estimated_capital_allowance.building_aa}} | [IA + AA] |
| Motor Vehicle | {{tax.estimated_capital_allowance.motor_vehicle_ia}} | {{tax.estimated_capital_allowance.motor_vehicle_aa}} | [IA + AA] |
| **Total** | | | **{{tax.estimated_capital_allowance.total_ca}}** |

> **{{tax.estimated_capital_allowance.note}}**

---

## 6. Deferred Tax Assessment (MPERS Section 29)

### 6.1 Potential Deferred Tax Asset (DTA)

| Source | Estimated Amount (RM) | Potential DTA at 24% |
|--------|----------------------|---------------------|
| Unused tax losses | [Tax loss for the period — to be confirmed] | [Tax loss x 24%] |
| Unabsorbed capital allowances | {{tax.estimated_capital_allowance.total_ca}} | [CA x 24%] |
| **Total potential DTA** | | **[To be computed]** |

### 6.2 Recognition Criteria — MPERS S29.21

A deferred tax asset shall be recognised **only to the extent that it is probable that future taxable profit will be available** against which the unused tax losses and capital allowances can be utilised.

| Assessment Factor | Analysis |
|-------------------|---------|
| Entity currently loss-making | Loss of RM {{soci.loss_before_tax}} for the period |
| Revenue | RM {{soci.revenue}} (nil — no operating revenue) |
| Nature of business | Property investment and holding — dependent on rental income or capital gains |
| Going concern risk | Net liability position of RM {{sofp.net_assets}} — dependent on holding company support |
| Forecast profitability | [Obtain management forecast — can entity demonstrate probable future profits?] |
| Tax loss carry-forward limit | Under current Malaysian tax law, unused business losses can be carried forward for **10 consecutive years** (effective from YA 2019) |

### 6.3 Conclusion on DTA Recognition

| Factor | Conclusion |
|--------|-----------|
| Probable future taxable profits? | **Uncertain** — entity has no revenue, is loss-making, and is dependent on holding company funding |
| Management forecast available? | [To be obtained] |
| Recommendation | **Do NOT recognise DTA** unless management can provide convincing evidence of future taxable profits. Disclose unrecognised DTA in notes to financial statements. |

> **Audit position:** Given the entity's loss position, absence of revenue, negative equity, and dependence on the holding company, it is **not appropriate to recognise a deferred tax asset** at this stage. The unused tax losses and unabsorbed capital allowances should be disclosed as an unrecognised DTA in the notes to the financial statements per MPERS S29.32.

---

## 7. Assertion-Level Testing Summary

| Assertion | Procedure | Result |
|-----------|-----------|--------|
| **Existence** | Verify no tax recoverable balance exists (no CP204 instalments paid) | [Pending confirmation from tax agent] |
| **Completeness** | Verify all tax obligations identified (income tax, withholding tax if applicable) | [Pending tax agent review] |
| **Valuation** | Assess DTA recognition; recalculate capital allowances | DTA not recognised — appropriate given loss position |
| **Accuracy** | Agree tax expense (nil) to SOCI | Agreed — RM {{soci.tax_expense}} |
| **Disclosure** | Verify tax note disclosures (loss carry-forward, unrecognised DTA, tax reconciliation) | [To be prepared in FS notes] |

---

## 8. Evidence Evaluation

| Evidence | Source | Reliability | Sufficiency |
|----------|--------|------------|-------------|
| Tax computation from {{company.tax_agent}} | External (tax agent) | High | Essential — primary evidence for tax position |
| Form C / tax return | External (LHDN) | High | Confirms filed tax position |
| CP204 estimate / acknowledgment | External (LHDN) | High | Confirms instalment obligation |
| Capital allowance schedule | Internal / Tax agent | Medium-High | Requires verification of qualifying expenditure |
| Management forecast (for DTA) | Internal | Low | Must be assessed critically |
| Income Tax Act 1967, Schedule 3 | External (legislation) | High | Reference for CA rates and rules |

---

## 9. Issues and Queries

| # | Issue | W/P Ref | Priority | Status |
|---|-------|---------|----------|--------|
| 1 | Obtain tax computation from {{company.tax_agent}} — confirm adjusted loss and capital allowance claims | C10 | High | **Open** |
| 2 | Confirm whether building at {{company.business_address}} qualifies for industrial building allowance | C10 | High | **Open** |
| 3 | Confirm motor vehicle CA cap applies (RM 100,000 for vehicle costing > RM 150,000) with tax agent | C10 | Medium | **Open** |
| 4 | Verify whether CP204 has been filed for YA 2025; confirm no tax instalments paid (i.e., no tax recoverable) | C10 | Medium | **Open** |
| 5 | Clarify nature of tax payment of RM {{related_company_account.abc_related_co.payment_on_behalf_tax}} — is this {{company.name}}'s own tax or payment on behalf of related company? | C10 | High | **Open** |
| 6 | Obtain management forecast to assess DTA recognition — if no convincing evidence, DTA should not be recognised | C10 | Medium | **Open** |
| 7 | Prepare unrecognised DTA disclosure note for financial statements | C10 | Medium | **Open** |

---

## 10. Conclusion

{{company.name}} is in a **tax loss position** for the period ended {{company.financial_year_end}}, having incurred a loss before tax of RM {{soci.loss_before_tax}}. No current tax is payable (RM {{tax.current_tax}}).

**Key findings:**

1. **No tax recoverable** is recorded — consistent with the entity's position as a loss-making entity with no tax instalments paid (to be confirmed with tax agent).

2. **Deferred tax asset not recognised** — given the absence of revenue, negative equity position, and dependence on holding company support, it is not probable that future taxable profits will be available. This is the **appropriate treatment** under MPERS Section 29. The unrecognised DTA should be disclosed in the notes.

3. **Capital allowance** — motor vehicle CA is subject to the RM 100,000 cap. Building CA qualification is uncertain and depends on whether the property is used for industrial purposes.

4. The tax payment on behalf of related company (RM {{related_company_account.abc_related_co.payment_on_behalf_tax}}) needs clarification to ensure it does not affect {{company.name}}'s own tax position.

**Subject to receipt of the tax computation from {{company.tax_agent}} and resolution of open items**, the tax position appears appropriately stated.

---

*Cross-references: A4 (Risk Assessment), E8 (Tax expense in SOCI), F1 (Going Concern — loss position), C1 (PPE — capital allowance on assets), C5 (Related Party — tax payment on behalf)*
