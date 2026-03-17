# E4 - Administrative Expenses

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
- Administrative expenses of {{soci.administrative_expenses|rm}} are complete, accurate, and relate to the reporting period
- All 19 expense line items are properly classified, supported, and authorised
- Expenses are recognised in accordance with MPERS Section 2 (accrual basis)
- Significant expense items are vouched to supporting documentation
- Analytical procedures identify any unusual or unexpected expense patterns

## 2. Scope & Standards

| Standard | Requirement |
|----------|-------------|
| ISA 500 | Sufficient appropriate audit evidence |
| ISA 520 | Analytical procedures — substantive analytical procedures (SAP) |
| ISA 330 | Response to assessed risks |
| ISA 540 | Accounting estimates (depreciation) |
| MPERS Section 2 | Accrual basis and expense recognition |
| MPERS Section 17 | Property, plant and equipment — depreciation |

## 3. Risk Assessment

| Risk | Level | Assertion | Response |
|------|-------|-----------|----------|
| Expenses overstated (existence/occurrence) | Low | Occurrence | Vouch significant items to supporting documents |
| Expenses understated (completeness) | High | Completeness | Search for unrecorded liabilities — see D8 |
| Expenses in wrong period (cut-off) | Moderate | Cut-off | Review post-YE invoices and payments |
| Depreciation calculation error | Moderate | Accuracy | Independent recalculation — see C1 |
| Personal expenses charged to company | Moderate | Classification | Review nature of expenses, especially general expenses, motor vehicle costs |
| Related party expenses not at arm's length | Moderate | Accuracy & Valuation | Assess terms of agent fee and other RPT-related expenses |

**Cross-reference:** Risk assessment per A4_Risk_Assessment.md

## 4. Composition of Administrative Expenses

### 4.1 Expense Breakdown — Substantive Analytical Procedures (SAP)

| # | Expense Category | TB Ref | Amount (RM) | % of Total | Materiality Assessment | Expectation | Variance from Expectation | Investigation Required? |
|---|-----------------|--------|-------------|------------|----------------------|-------------|--------------------------|------------------------|
| 1 | Depreciation of fixed assets | 9D1-0000 | {{soci.expenses_detail.depreciation|rm}} | 46.9% | Exceeds PM | Recalculate independently per C1 | [Variance] | Yes — independent recalculation |
| 2 | Secretarial fee | 9S2-0000 | {{soci.expenses_detail.secretarial_fee|rm}} | 12.8% | Below PM, above trivial | Maiden year — higher setup costs expected | [Variance] | Yes — vouch to invoices |
| 3 | Agent fee | 9A4-0000 | {{soci.expenses_detail.agent_fee|rm}} | 12.6% | Below PM, above trivial | Property-related — assess nature and recipient | [Variance] | Yes — vouch; verify RPT status |
| 4 | Hostel rental | 9H1-0000 | {{soci.expenses_detail.hostel_rental|rm}} | 6.0% | Above trivial | Employee accommodation — verify business purpose | [Variance] | Yes — vouch |
| 5 | Road tax & insurance | 9R3-0000 | {{soci.expenses_detail.road_tax_insurance|rm}} | 5.1% | Above trivial | Motor vehicle insurance — verify for 1 vehicle | [Variance] | Moderate |
| 6 | Design fee | 9D2-0000 | {{soci.expenses_detail.design_fee|rm}} | 4.6% | Above trivial | Property renovation/interior design? | [Variance] | Yes — verify capitalisation vs expense |
| 7 | Rental of motor vehicle | 9R2-0000 | {{soci.expenses_detail.rental_motor_vehicle|rm}} | 3.2% | Above trivial | Company already owns motor vehicle — why rental? | [Variance] | Yes — investigate |
| 8 | General expenses | 9G1-0000 | {{soci.expenses_detail.general_expenses|rm}} | 2.8% | Above trivial | Catch-all category — review composition | [Variance] | Yes — vouch all items |
| 9 | Subscription fee | 9S3-0000 | {{soci.expenses_detail.subscription_fee|rm}} | 2.1% | Above trivial | What subscription? Verify business purpose | [Variance] | Yes — vouch |
| 10 | Upkeep of motor vehicle | 9U1-0000 | {{soci.expenses_detail.upkeep_motor_vehicle|rm}} | 1.3% | Below trivial | Maintenance costs for Toyota Alphard | [Variance] | Low priority |
| 11 | Maintenance & sinking fund | 9M1-0000 | {{soci.expenses_detail.maintenance_sinking_fund|rm}} | 1.0% | Below trivial | Property strata maintenance | [Variance] | Low priority |
| 12 | Quit rent & assessment | 9Q1-0000 | {{soci.expenses_detail.quit_rent_assessment|rm}} | 0.6% | Below trivial | Property holding cost — verify to assessment bill | [Variance] | Low priority |
| 13 | Tax fee | 9T3-0000 | {{soci.expenses_detail.tax_fee|rm}} | 0.4% | Below trivial | Tax compliance fee | [Variance] | Low priority |
| 14 | Telephone & internet | 9T2-0000 | {{soci.expenses_detail.telephone_internet|rm}} | 0.4% | Below trivial | Utility cost | [Variance] | No |
| 15 | Bank charges | 9B1-0000 | {{soci.expenses_detail.bank_charges|rm}} | 0.1% | Below trivial | Bank service charges | [Variance] | No |
| 16 | Legal & professional fees | 9L2-0000 | {{soci.expenses_detail.legal_professional_fees|rm}} | 0.1% | Below trivial | Single transaction — verify nature | [Variance] | No |
| 17 | Water & electricity | 9W1-0000 | {{soci.expenses_detail.water_electricity|rm}} | <0.1% | Below trivial | Property utility | [Variance] | No |
| 18 | Penalty charges | 9P3-0000 | {{soci.expenses_detail.penalty_charges|rm}} | <0.1% | Below trivial | Nature? Late payment penalty — investigate | [Variance] | Yes — nature inquiry |
| 19 | (Salary expense — proposed accrual) | Not in TB | — | — | See D8 | YYC proposed — not yet booked | N/A | See D8 |
| | **Total** | | **{{soci.administrative_expenses|rm}}** | **100%** | | | | |

### 4.2 SAP Summary

| SAP Metric | Value |
|------------|-------|
| Total administrative expenses | {{soci.administrative_expenses|rm}} |
| Number of expense categories | 19 |
| Items above planning materiality ({{audit.materiality.planning_materiality|rm}}) | 1 (depreciation) |
| Items above trivial threshold ({{audit.materiality.trivial_threshold|rm}}) | 10 |
| Items below trivial threshold | 8 |
| Largest single expense | Depreciation — {{soci.expenses_detail.depreciation|rm}} (46.9%) |

## 5. Detailed Testing — Significant Expense Items

### 5.1 Depreciation — {{soci.expenses_detail.depreciation|rm}}

| Test | Detail |
|------|--------|
| Cross-reference | C1_PPE.md — independent depreciation recalculation |
| Building depreciation | 2% SL on {{sofp.ppe_property_building_cost|rm}} = [Recalculated amount] |
| Motor vehicle depreciation | 20% SL on {{sofp.ppe_mv_cost|rm}} = [Recalculated amount] |
| Land depreciation | Nil (freehold land not depreciated) |
| Total recalculated | [Amount] |
| Per GL | {{soci.expenses_detail.depreciation|rm}} |
| Difference | [Amount] |
| Conclusion | [Agrees / Difference noted] |

**Note:** Depreciation must be prorated for the partial year (date of acquisition to {{company.financial_year_end}}).

### 5.2 Secretarial Fee — {{soci.expenses_detail.secretarial_fee|rm}}

| Test | Detail |
|------|--------|
| Payee | {{company.company_secretary}} |
| Nature | Company secretarial services for maiden year (incorporation, statutory filings, AGM, etc.) |
| Invoice(s) obtained | [ ] Yes — Invoice # [______] / [ ] No |
| Invoice agrees to GL | [ ] Yes / [ ] No |
| Payment verified to bank statement | [ ] Yes / [ ] No |
| Business purpose confirmed | [ ] Yes — maiden year setup costs are higher than recurring years |
| Assessment | Amount is above trivial but below PM. Maiden year — elevated secretarial costs expected for incorporation, SSM filings, constitution drafting. |

### 5.3 Agent Fee — {{soci.expenses_detail.agent_fee|rm}}

| Test | Detail |
|------|--------|
| Payee | [TO BE IDENTIFIED FROM GL/INVOICE] |
| Nature | [Property agent? Management agent? Verify] |
| Invoice(s) obtained | [ ] Yes — Invoice # [______] / [ ] No |
| Related party? | [ ] Yes / [ ] No — verify against RPT register |
| Business purpose confirmed | [ ] Yes / [ ] No |
| Should be capitalised? | Assess whether this relates to property acquisition (capitalise) or ongoing management (expense) |
| Assessment | Above trivial — requires vouching and assessment of capitalisation vs expense treatment |

### 5.4 Hostel Rental — {{soci.expenses_detail.hostel_rental|rm}}

| Test | Detail |
|------|--------|
| Payee | [TO BE IDENTIFIED] |
| Nature | Accommodation for employees/workers |
| Rental agreement obtained | [ ] Yes / [ ] No |
| Monthly rental | [Amount x months] |
| Business purpose | Employee accommodation — assess reasonableness |
| PCB / BIK implications | May constitute benefit-in-kind — discuss with tax agent |

### 5.5 Design Fee — {{soci.expenses_detail.design_fee|rm}}

| Test | Detail |
|------|--------|
| Payee | DE Creative Art Design (per creditor aging) |
| Nature | Design/renovation work on property |
| Should be capitalised? | If relates to property improvement/renovation — should be capitalised to PPE, not expensed |
| Invoice(s) obtained | [ ] Yes / [ ] No |
| Assessment | **Key issue:** If this is renovation/improvement work, it should be capitalised per MPERS s.17, not expensed |

### 5.6 Rental of Motor Vehicle — {{soci.expenses_detail.rental_motor_vehicle|rm}}

| Test | Detail |
|------|--------|
| Payee | [TO BE IDENTIFIED] |
| Nature | Vehicle rental — company already owns Toyota Alphard |
| Why renting if vehicle owned? | [Enquire — additional vehicle needed? Personal use?] |
| Business purpose confirmed | [ ] Yes / [ ] No |
| Assessment | Unusual — company owns a motor vehicle but also rents one. Investigate business rationale. |

### 5.7 Penalty Charges — {{soci.expenses_detail.penalty_charges|rm}}

| Test | Detail |
|------|--------|
| Nature | [Late payment penalty? Statutory penalty?] |
| Tax deductibility | Penalties are generally non-deductible under ITA 1967 |
| Disclosure required? | If statutory penalties — may indicate compliance issues |
| Amount | {{soci.expenses_detail.penalty_charges|rm}} — immaterial |

## 6. Vouching Summary

| # | Expense | Amount (RM) | Invoice Obtained | Payment Verified | Properly Classified | Conclusion |
|---|---------|-------------|-----------------|-----------------|--------------------|----|
| 1 | Depreciation | {{soci.expenses_detail.depreciation|rm}} | N/A (calculated) | N/A | [ ] | Recalculate per C1 |
| 2 | Secretarial fee | {{soci.expenses_detail.secretarial_fee|rm}} | [ ] | [ ] | [ ] | |
| 3 | Agent fee | {{soci.expenses_detail.agent_fee|rm}} | [ ] | [ ] | [ ] | |
| 4 | Hostel rental | {{soci.expenses_detail.hostel_rental|rm}} | [ ] | [ ] | [ ] | |
| 5 | Road tax & insurance | {{soci.expenses_detail.road_tax_insurance|rm}} | [ ] | [ ] | [ ] | |
| 6 | Design fee | {{soci.expenses_detail.design_fee|rm}} | [ ] | [ ] | [ ] | Capitalise? |
| 7 | Motor vehicle rental | {{soci.expenses_detail.rental_motor_vehicle|rm}} | [ ] | [ ] | [ ] | |
| 8 | General expenses | {{soci.expenses_detail.general_expenses|rm}} | [ ] | [ ] | [ ] | |
| 9 | Subscription fee | {{soci.expenses_detail.subscription_fee|rm}} | [ ] | [ ] | [ ] | |

## 7. Assertion-Level Testing

| Assertion | Procedure | Result | Conclusion |
|-----------|-----------|--------|------------|
| **Occurrence** | Vouched significant items (>trivial) to invoices and bank statements | [Result] | [Satisfactory / Exception] |
| **Completeness** | Search for unrecorded liabilities (see D8); reviewed post-YE invoices | [Result] | [Satisfactory / Exception] |
| **Accuracy** | Agreed invoice amounts to GL; recalculated depreciation | [Result] | [Satisfactory / Exception] |
| **Cut-off** | Verified expenses relate to period from incorporation to {{company.financial_year_end}} | [Result] | [Satisfactory / Exception] |
| **Classification** | Assessed capitalisation vs expense treatment (design fee, agent fee) | [Result] | [Satisfactory / Exception] |
| **Presentation & Disclosure** | Expenses properly classified as administrative; key items disclosed in notes | [Result] | [Satisfactory / Exception] |

## 8. Evidence Evaluation

| Evidence | Source | Reliability | Sufficiency |
|----------|--------|-------------|-------------|
| Supplier invoices | External | High | Sufficient |
| Bank statements (payment verification) | External | High | Sufficient |
| Rental agreements | External | High | Corroborative |
| Depreciation schedules | Internal | Moderate | Verified by recalculation |
| General ledger detail | Internal | Moderate | Sufficient |

## 9. Issues & Findings

| # | Issue | Impact | Status | Resolution |
|---|-------|--------|--------|------------|
| 1 | **Design fee ({{soci.expenses_detail.design_fee|rm}})** — may need to be capitalised if renovation/improvement | Moderate | Open | Review invoices to determine nature; if capital, reclassify to PPE |
| 2 | **Motor vehicle rental** — business rationale unclear given vehicle ownership | Low | Open | Enquire with management |
| 3 | **Salary expense not in TB** — proposed accrual of {{accruals_proposed.salary|rm}} | High | See D8 | YYC proposed adjustment |
| 4 | **Agent fee** — verify recipient and whether RPT | Moderate | Open | Obtain invoice, verify payee |
| 5 | **Penalty charges** — investigate nature | Low | Open | Non-deductible for tax purposes |
| 6 | **No prior year comparatives** — maiden audit, limited SAP effectiveness | Low | Noted | Use other substantive procedures |

## 10. Tax Deductibility Assessment

| Expense | Tax Deductible? | Notes |
|---------|-----------------|-------|
| Agent fee | Yes (if business purpose) | s.33(1) ITA |
| Bank charges | Yes | s.33(1) ITA |
| Depreciation | No (capital allowance claimed instead) | s.39(1)(b) ITA |
| Design fee | If capitalised — capital allowance; if expense — deductible | Depends on classification |
| General expenses | Subject to review | Verify nature |
| Hostel rental | Yes (if for employees) | BIK implications |
| Legal & professional fees | Yes | s.33(1) ITA |
| Maintenance & sinking fund | Yes | Property holding cost |
| Penalty charges | **No** | s.39(1)(c) ITA — not deductible |
| Quit rent & assessment | Yes | Property holding cost |
| Motor vehicle rental | Subject to s.39 restriction | RM50K/year restriction if >RM100K vehicle |
| Road tax & insurance | Yes | Motor vehicle cost |
| Secretarial fee | Yes | Business expense |
| Subscription fee | Subject to review | Verify nature |
| Telephone & internet | Yes | Business expense |
| Tax fee | Yes | s.33(1) ITA |
| Upkeep of motor vehicle | Yes | s.33(1) ITA |
| Water & electricity | Yes | Property cost |

## 11. Conclusion

Based on the audit procedures performed, administrative expenses of {{soci.administrative_expenses|rm}} for the period ended {{company.financial_year_end}} appear to be fairly stated in all material respects, subject to:

1. **Completion of vouching** for items above the trivial threshold
2. **Assessment of design fee** for capitalisation vs expense treatment
3. **Resolution of proposed accruals** (salary, EPF, SOCSO, PCB, professional fees) — see D8
4. **Verification of agent fee** payee and RPT status

Depreciation of {{soci.expenses_detail.depreciation|rm}} represents the single largest expense (46.9%) and requires independent recalculation per C1_PPE.md.

---

| **Prepared by** | **Reviewed by** |
|-----------------|-----------------|
| {{audit.preparer}} | {{audit.reviewer}} |
| Date: {{current_date}} | Date: |
