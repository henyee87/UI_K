# E8 - Tax Expense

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

To obtain sufficient appropriate audit evidence that:
- The tax expense of {{soci.tax_expense|rm}} (nil) is correctly stated
- The company's tax position is properly assessed given the loss-making period
- CP204 (tax instalment) obligations are met
- Deferred tax implications are considered
- Tax disclosures comply with MPERS Section 29

## 2. Scope & Standards

| Standard | Requirement |
|----------|-------------|
| ISA 500 | Sufficient appropriate audit evidence |
| ISA 540 | Accounting estimates — tax provisions |
| MPERS Section 29 | Income tax |
| Income Tax Act 1967 | Current tax computation |
| Finance Act / Budget | Applicable tax rates |

## 3. Risk Assessment

| Risk | Level | Assertion | Response |
|------|-------|-----------|----------|
| Tax provision understated | Low | Accuracy | Company has losses — no tax payable expected |
| Deferred tax not recognised | Moderate | Completeness | Assess temporary differences (PPE depreciation vs capital allowances) |
| Non-compliance with CP204 filing | Moderate | — | Verify CP204 filing status |
| Transfer pricing adjustments | Moderate | Accuracy | Interest-free loan from holding company — see D5 |

**Cross-reference:** Risk assessment per A4_Risk_Assessment.md

## 4. Procedures Performed

### 4.1 Current Tax Assessment

| Item | Assessment |
|------|-----------|
| Loss before tax per SOCI | {{soci.loss_before_tax|rm}} |
| Tax rate (SME rate — first RM150K @ 15%, next RM450K @ 17%, remainder @ 24%) | N/A — loss position |
| Tax payable | **Nil** — the company incurred losses; no chargeable income |
| Tax expense recorded in books | {{soci.tax_expense|rm}} |
| Conclusion | **Correctly nil** — no tax payable on losses |

### 4.2 Estimated Tax Computation

| Description | Amount (RM) |
|-------------|-------------|
| Loss before tax per accounts | {{soci.loss_before_tax|rm}} |
| **Add back: Non-deductible expenses** | |
| Depreciation (per accounts — replaced by capital allowances) | {{soci.expenses_detail.depreciation|rm}} |
| Penalty charges (s.39(1)(c) — non-deductible) | {{soci.expenses_detail.penalty_charges|rm}} |
| Entertainment (if any — 50% disallowed) | Nil |
| **Less: Non-taxable income** | |
| Interest income (taxable under s.4(c)) | — |
| **Less: Capital allowances** | |
| Building — industrial building allowance (if applicable) | [TO BE COMPUTED BY TAX AGENT] |
| Motor vehicle — capital allowance (restricted to RM100K for vehicle >RM150K) | [TO BE COMPUTED BY TAX AGENT] |
| **Adjusted income / (loss)** | **[TO BE CONFIRMED — expected loss position]** |
| Unabsorbed losses c/f | [Amount] |
| Unabsorbed capital allowances c/f | [Amount] |
| **Tax payable** | **Nil** |

**Note:** Detailed tax computation to be prepared by the client's tax agent. The above is an indicative assessment only.

### 4.3 Motor Vehicle Capital Allowance — Restriction

| Item | Detail |
|------|--------|
| Cost of Toyota Alphard | {{sofp.ppe_mv_cost|rm}} |
| CA restriction for vehicles >RM150,000 | Cost restricted to RM100,000 for CA purposes |
| Applicable? | **Yes** — vehicle cost exceeds RM150,000 threshold |
| Qualifying expenditure for CA | RM100,000 (restricted) |
| Annual allowance (20% of QE) | RM20,000 |
| Initial allowance (20% of QE) | RM20,000 (Year 1 only) |
| Total CA Year 1 | RM40,000 |

### 4.4 CP204 Compliance

| Requirement | Status |
|-------------|--------|
| CP204 filed for FYE2025? | [ ] Yes / [ ] No / [ ] N/A (maiden year — first YA) |
| Instalment payments made? | [ ] Yes — [Amount per instalment] / [ ] No / [ ] N/A |
| CP204 revision (CP204A) filed? | [ ] Yes / [ ] N/A |
| Penalty for underestimation? | N/A — loss position |

**Maiden year consideration:** For the first year of assessment, CP204 must be submitted within 3 months from the date of commencement of operations or before the beginning of the basis period, whichever is later. Verify compliance.

### 4.5 Deferred Tax Assessment (MPERS Section 29)

| Temporary Difference | Carrying Amount (RM) | Tax Base (RM) | Difference (RM) | DT Asset/Liability |
|---------------------|---------------------|---------------|-----------------|---------------------|
| **PPE — Building** | {{sofp.ppe_property_building_nbv|rm}} | [Tax base after CA] | [Difference] | [DTL if CA > depreciation] |
| **PPE — Motor vehicle** | {{sofp.ppe_mv_nbv|rm}} | [Tax base — restricted QE less CA] | [Difference] | [DTA/DTL] |
| **Unabsorbed losses** | N/A | [Tax losses c/f] | [Amount] | DTA (if recovery probable) |
| **Unabsorbed capital allowances** | N/A | [CA c/f] | [Amount] | DTA (if recovery probable) |

#### Deferred Tax Asset — Recognition Assessment

| Criterion | Assessment |
|-----------|-----------|
| Probable future taxable profits? | **Unlikely in near term** — company has no revenue; dependent on holding company |
| Sufficient taxable temporary differences? | [Assess whether DTL on PPE offsets losses DTA] |
| Tax planning opportunities? | Limited — investment holding company |
| Going concern risk? | Yes — net liability position (see F1) |
| **Conclusion on DTA recognition** | **Do NOT recognise deferred tax asset** — insufficient evidence of future taxable profits to utilise tax losses. The company has no revenue-generating activities and is dependent on holding company support. |

### 4.6 LHDN Compliance Status

| Filing/Payment | Status | Due Date |
|----------------|--------|----------|
| Form C (tax return) for FYE2025 | Not yet due | Within 7 months from YE |
| CP204 (instalment estimate) | [Check] | [Due date] |
| EPF contributions (employer) | [Check] | 15th of following month |
| SOCSO contributions | [Check] | 15th of following month |
| PCB (monthly tax deduction) | [Check] | 15th of following month |
| SST registration | N/A — below threshold | N/A |

## 5. Assertion-Level Testing

| Assertion | Procedure | Result | Conclusion |
|-----------|-----------|--------|------------|
| **Existence** | Tax payable is nil — confirmed by loss-making position | N/A — nil balance | Satisfactory |
| **Completeness** | Assessed whether any tax provision is required; considered deferred tax | No provision needed | Satisfactory |
| **Accuracy & Valuation** | Reviewed estimated tax computation; company has no chargeable income | Nil tax confirmed | Satisfactory |
| **Classification** | Tax expense correctly shown as nil in SOCI | Correctly classified | Satisfactory |
| **Presentation & Disclosure** | MPERS s.29 requires disclosure of tax reconciliation and deferred tax | [Verify disclosures] | [Result] |

## 6. Evidence Evaluation

| Evidence | Source | Reliability | Sufficiency |
|----------|--------|-------------|-------------|
| Trial balance (no tax account) | Internal | Moderate | Sufficient |
| Tax computation (estimated) | Internal/External (tax agent) | Moderate | Sufficient |
| CP204 filing records | External (LHDN) | High | To be obtained |
| PPE schedule (for CA computation) | Internal | Moderate | Sufficient |

## 7. Issues & Findings

| # | Issue | Impact | Status | Resolution |
|---|-------|--------|--------|------------|
| 1 | Detailed tax computation not yet received from tax agent | Low | Open | Request from tax agent |
| 2 | CP204 filing status to be confirmed | Low | Open | Verify with management |
| 3 | Motor vehicle CA restricted to RM100K (vehicle costs {{sofp.ppe_mv_cost|rm}}) | Tax note | Noted | Ensure tax computation reflects restriction |
| 4 | Deferred tax asset NOT recognised — insufficient future taxable profits | Disclosure | Noted | Disclose unrecognised DTA in notes to FS |
| 5 | Transfer pricing risk on interest-free loan from holding company | Moderate | Open | See D5 — discuss with tax agent |
| 6 | Unabsorbed losses — time limit for carry forward (10 years per current rules) | Tax note | Noted | Track and disclose |

## 8. Required Disclosures (MPERS Section 29)

| Disclosure | Required? | Included? |
|------------|-----------|-----------|
| Tax expense components (current + deferred) | Yes — nil | [ ] |
| Reconciliation of accounting profit to tax expense | Yes | [ ] |
| Deferred tax assets/liabilities by type | Yes | [ ] |
| Unrecognised deferred tax assets | Yes — disclose amount and reason | [ ] |
| Tax losses available for carry forward | Yes | [ ] |
| Expiry date of tax losses | Yes (if applicable) | [ ] |

## 9. Conclusion

Based on the audit procedures performed, the tax expense of nil for the period ended {{company.financial_year_end}} is correctly stated.

The company incurred a loss before tax of {{soci.loss_before_tax|rm}} and has no chargeable income for this financial period. No current tax provision or deferred tax asset is required.

Key tax matters for disclosure:
- Unabsorbed tax losses available for carry forward (amount to be confirmed by tax agent)
- Unabsorbed capital allowances available for carry forward
- Deferred tax asset not recognised due to uncertainty of future taxable profits
- Motor vehicle capital allowance restricted to qualifying expenditure of RM100,000

---

| **Prepared by** | **Reviewed by** |
|-----------------|-----------------|
| {{audit.preparer}} | {{audit.reviewer}} |
| Date: {{current_date}} | Date: |
