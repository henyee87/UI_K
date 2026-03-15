# E4-S — Administrative Expenses: Audit Sampling

| Field | Detail |
|-------|--------|
| **Client** | {{company.name}} |
| **Financial Year End** | {{company.financial_year_end}} |
| **Subject** | ISA 530 — Sampling: Administrative Expenses |
| **W/P Ref** | E4-S |
| **Prepared By** | [Preparer] |
| **Date** | [Date] |
| **Reviewed By** | [Reviewer] |

---

## 1. Objective

To design and execute an audit sampling plan for administrative expenses during the period ended {{company.financial_year_end}}, in accordance with **ISA 530 (Audit Sampling)**, to obtain sufficient appropriate audit evidence that:

- Recorded expenses **occurred** and relate to the entity's business (Occurrence)
- Expenses are recorded at **correct amounts** (Accuracy)
- All expenses that should be recorded **have been recorded** (Completeness)
- Expenses are recorded in the **correct period** (Cut-off)
- Expenses are properly **classified** in the financial statements (Classification)

**Cross-reference:** E4 (Administrative Expenses Main Working Paper), A4 (Risk Assessment)

---

## 2. Population Definition

### 2.1 Population Description

| Parameter | Detail |
|-----------|--------|
| **Population** | All administrative expense transactions recorded during the period 20 December 2023 to {{company.financial_year_end}} |
| **Source** | General Ledger — Administrative expense accounts, Trial Balance |
| **Total Population Value** | RM {{soci.administrative_expenses.total_administrative_expenses|rm}} |
| **Completeness of Population** | Agreed to Trial Balance total administrative expenses |

### 2.2 Population Stratification by Expense Type

| # | Expense Category | Amount (RM) | % of Total | Stratum | Approach |
|---|------------------|-------------|------------|---------|----------|
| 1 | Depreciation | {{soci.administrative_expenses.depreciation|rm}} | [Calc] | Non-sampling | Recalculation — tested in C1 |
| 2 | Secretarial fee | {{soci.administrative_expenses.secretarial_fee|rm}} | [Calc] | 1 — Individually significant | 100% testing |
| 3 | Agent fee | {{soci.administrative_expenses.agent_fee|rm}} | [Calc] | 2 — Below PM, above trivial | MUS sampling |
| 4 | Hostel rental | {{soci.administrative_expenses.hostel_rental|rm}} | [Calc] | 2 — Below PM, above trivial | MUS sampling |
| 5 | Road tax and insurance | {{soci.administrative_expenses.road_tax_and_insurance|rm}} | [Calc] | 2 — Below PM, above trivial | MUS sampling |
| 6 | Design fee | {{soci.administrative_expenses.design_fee|rm}} | [Calc] | 2 — Below PM, above trivial | MUS sampling |
| 7 | Rental of motor vehicle | {{soci.administrative_expenses.rental_of_motor_vehicle|rm}} | [Calc] | 2 — Below PM, above trivial | MUS sampling |
| 8 | General expenses | {{soci.administrative_expenses.general_expenses|rm}} | [Calc] | 2 — Below PM, above trivial | MUS sampling |
| 9 | Subscription fee | {{soci.administrative_expenses.subscription_fee|rm}} | [Calc] | 2 — Below PM, above trivial | MUS sampling |
| 10 | Upkeep of motor vehicle | {{soci.administrative_expenses.upkeep_of_motor_vehicle|rm}} | [Calc] | 3 — Below trivial | Analytical |
| 11 | Maintenance and sinking fund | {{soci.administrative_expenses.maintenance_and_sinking_fund|rm}} | [Calc] | 3 — Below trivial | Analytical |
| 12 | Quit rent and assessment | {{soci.administrative_expenses.quit_rent_and_assessment|rm}} | [Calc] | 3 — Below trivial | Analytical |
| 13 | Tax fee | {{soci.administrative_expenses.tax_fee|rm}} | [Calc] | 3 — Below trivial | Analytical |
| 14 | Telephone and internet | {{soci.administrative_expenses.telephone_and_internet|rm}} | [Calc] | 3 — Below trivial | Analytical |
| 15 | Legal and professional fees | {{soci.administrative_expenses.legal_and_professional_fees|rm}} | [Calc] | 3 — Below trivial | Analytical |
| 16 | Bank charges | {{soci.administrative_expenses.bank_charges|rm}} | [Calc] | 3 — Below trivial | Analytical |
| 17 | Water and electricity | {{soci.administrative_expenses.water_and_electricity|rm}} | [Calc] | 3 — Below trivial | Analytical |
| 18 | Penalty charges | {{soci.administrative_expenses.penalty_charges|rm}} | [Calc] | 3 — Below trivial | Analytical |
| | **Total** | **{{soci.administrative_expenses.total_administrative_expenses|rm}}** | **100%** | | |

### 2.3 Stratification Summary

| Stratum | Description | Value (RM) | Approach |
|---------|-------------|------------|----------|
| **Non-sampling** | Depreciation (tested via recalculation in C1) | {{soci.administrative_expenses.depreciation|rm}} | Recalculation — separate WP |
| **Stratum 1** | Items individually > PM (RM {{audit.materiality.performance_materiality|rm}}) | [None — no single expense category exceeds PM] | N/A |
| **Stratum 2** | Items between trivial and PM (RM {{audit.materiality.trivial_threshold|rm}} to RM {{audit.materiality.performance_materiality|rm}}) | [Subtotal of categories 2–9 above] | MUS sampling |
| **Stratum 3** | Items < trivial threshold (RM {{audit.materiality.trivial_threshold|rm}}) | [Subtotal of categories 10–18 above] | Analytical review |

**Note:** Depreciation of RM {{soci.administrative_expenses.depreciation|rm}} is excluded from the sampling population as it is an accounting estimate tested through recalculation in C1 (PPE working paper). The **effective sampling population** is the total administrative expenses less depreciation.

---

## 3. Sampling Methodology — Monetary Unit Sampling (MUS)

### 3.1 Sampling Parameters (Stratum 2)

| Parameter | Value | Basis |
|-----------|-------|-------|
| **Sampling Method** | Monetary Unit Sampling (MUS) per ISA 530 | Statistical sampling approach |
| **Tolerable Misstatement (TM)** | RM {{audit.materiality.performance_materiality|rm}} | Performance materiality per A3 |
| **Expected Misstatement (EM)** | RM {{audit.materiality.trivial_threshold|rm}} | Conservative — first year audit |
| **Confidence Level** | 95% | Higher risk area — first year, no prior audit reliance |
| **Risk of Incorrect Acceptance** | 5% (R-factor = 3.0) | |

### 3.2 Sample Size Calculation

**Formula (MUS):**

```
Sample Size = (Stratum 2 Population Value × R-factor) / (TM − EM)
            = (Stratum 2 Value × 3.0) / ({{audit.materiality.performance_materiality|rm}} − {{audit.materiality.trivial_threshold|rm}})
```

**Note:** Given the relatively small population of expense transactions (limited operations over a 17-month period), and the low total value of Stratum 2 relative to materiality, the calculated sample size is expected to be small. Where the calculated sample size covers a high proportion of the population, consider testing all items in that category.

### 3.3 Sampling Interval

```
Sampling Interval = TM / R-factor
                  = RM {{audit.materiality.performance_materiality|rm}} / 3.0
```

### 3.4 Selection Method

| Step | Action |
|------|--------|
| 1 | List all Stratum 2 expense transactions from GL |
| 2 | Arrange in cumulative monetary amount order |
| 3 | Apply systematic MUS selection using sampling interval |
| 4 | Random start point generated |
| 5 | Select items where cumulative total crosses each interval boundary |

---

## 4. Targeted Testing — Key Expense Categories

Given the small entity with limited transactions, targeted testing of specific expense categories supplements MUS:

### 4.1 Secretarial Fee — RM {{soci.administrative_expenses.secretarial_fee|rm}}

| Procedure | Expected Evidence | Result | Ref |
|-----------|-------------------|--------|-----|
| Inspect engagement letter with company secretary | {{company.company_secretary}} — fee terms documented | [Result] | E4/1 |
| Agree fee to invoice(s) | Invoice total = RM {{soci.administrative_expenses.secretarial_fee|rm}} | [Result] | E4/2 |
| Verify payment to bank statement | Payment trace to RHB Bank | [Result] | C9-S |
| Verify reasonableness of fee for services rendered | Proportionate to incorporation + annual compliance work over 17 months | [Result] | E4/3 |
| Verify correct period allocation | Services relate to period Dec 2023 — May 2025 | [Result] | E4/4 |

### 4.2 Agent Fee — RM {{soci.administrative_expenses.agent_fee|rm}}

| Procedure | Expected Evidence | Result | Ref |
|-----------|-------------------|--------|-----|
| Inspect agent fee agreement/invoice | Fee relates to property purchase facilitation | [Result] | E4/5 |
| Assess whether fee should be capitalised as part of property cost | Review MPERS S17 — directly attributable costs | [Result] | E4/6 |
| Verify payment to bank statement | Payment trace | [Result] | C9-S |

### 4.3 Road Tax and Insurance — RM {{soci.administrative_expenses.road_tax_and_insurance|rm}}

| Procedure | Expected Evidence | Result | Ref |
|-----------|-------------------|--------|-----|
| Inspect insurance policy | Policy in {{company.name}}'s name, vehicle = Toyota Alphard VG7733 | [Result] | E4/7 |
| Verify coverage period | Aligns with financial period | [Result] | E4/8 |
| Verify correct period allocation (prepayment) | Any unexpired portion at {{company.financial_year_end}} recognised as prepayment | [Result] | E4/9 |
| Agree payment to bank statement | Payment trace | [Result] | C9-S |

### 4.4 Hostel Rental — RM {{soci.administrative_expenses.hostel_rental|rm}}

| Procedure | Expected Evidence | Result | Ref |
|-----------|-------------------|--------|-----|
| Inspect rental agreement | Tenancy agreement in company's name | [Result] | E4/10 |
| Verify business purpose | Staff accommodation — 13 employees | [Result] | E4/11 |
| Verify reasonableness of rental amount | RM {{soci.administrative_expenses.hostel_rental|rm}} over 17-month period | [Result] | E4/12 |
| Verify correct period allocation | Monthly rental × months occupied | [Result] | E4/13 |

---

## 5. MUS Sample — Stratum 2

### 5.1 Sample Selection

| Parameter | Value |
|-----------|-------|
| **Stratum 2 population value** | [To be calculated — total admin expenses less depreciation less Stratum 3] |
| **Calculated sample size (n)** | [To be calculated] |
| **Sampling interval** | [To be calculated] |
| **Random start** | [To be generated] |

### 5.2 Selected Items and Testing

| Sample # | GL Date | Expense Category | Description | Amount (RM) | Invoice Agreed? | Payment Agreed? | Correct Period? | Business Purpose? | Exception? |
|----------|---------|------------------|-------------|-------------|-----------------|-----------------|-----------------|-------------------|------------|
| 1 | | | | | [ ] | [ ] | [ ] | [ ] | [ ] |
| 2 | | | | | [ ] | [ ] | [ ] | [ ] | [ ] |
| 3 | | | | | [ ] | [ ] | [ ] | [ ] | [ ] |
| 4 | | | | | [ ] | [ ] | [ ] | [ ] | [ ] |
| 5 | | | | | [ ] | [ ] | [ ] | [ ] | [ ] |
| 6 | | | | | [ ] | [ ] | [ ] | [ ] | [ ] |
| 7 | | | | | [ ] | [ ] | [ ] | [ ] | [ ] |
| 8 | | | | | [ ] | [ ] | [ ] | [ ] | [ ] |

*Additional rows to be added based on calculated sample size.*

### 5.3 Testing Procedures for Each Sampled Item

| # | Procedure | Evidence Expected | ISA Reference |
|---|-----------|-------------------|---------------|
| 1 | Inspect supporting invoice / receipt | Valid tax invoice, correct amount, addressed to {{company.name}} | ISA 500 |
| 2 | Verify payment to bank statement or cash records | Payment matches invoice amount | ISA 500 |
| 3 | Confirm business purpose | Expense relates to entity's operations | ISA 500 |
| 4 | Verify recording date vs invoice/service date | Correct period; no cut-off errors | ISA 500 |
| 5 | Check GL account classification | Expense coded to appropriate category | ISA 500 |
| 6 | Assess if expense should be capitalised | Items meeting capitalisation criteria per MPERS S17 not expensed | ISA 500 / ISA 540 |

---

## 6. Stratum 3 — Analytical Review (Below Trivial Threshold)

Expense categories individually below the trivial threshold of RM {{audit.materiality.trivial_threshold|rm}}:

| Category | Amount (RM) | Analytical Procedure | Result |
|----------|-------------|----------------------|--------|
| Upkeep of motor vehicle | {{soci.administrative_expenses.upkeep_of_motor_vehicle|rm}} | Reasonable for Toyota Alphard over 17 months | [Result] |
| Maintenance and sinking fund | {{soci.administrative_expenses.maintenance_and_sinking_fund|rm}} | Consistent with property ownership obligations | [Result] |
| Quit rent and assessment | {{soci.administrative_expenses.quit_rent_and_assessment|rm}} | Consistent with property at Taman Eko Botani | [Result] |
| Tax fee | {{soci.administrative_expenses.tax_fee|rm}} | Reasonable for {{company.tax_agent}} services | [Result] |
| Telephone and internet | {{soci.administrative_expenses.telephone_and_internet|rm}} | Reasonable for small office operation | [Result] |
| Legal and professional fees | {{soci.administrative_expenses.legal_and_professional_fees|rm}} | Minor legal costs — reasonable | [Result] |
| Bank charges | {{soci.administrative_expenses.bank_charges|rm}} | Consistent with RHB Bank account maintenance | [Result] |
| Water and electricity | {{soci.administrative_expenses.water_and_electricity|rm}} | Minimal — consistent with property not yet fully occupied | [Result] |
| Penalty charges | {{soci.administrative_expenses.penalty_charges|rm}} | Immaterial — investigate nature (late payment penalty?) | [Result] |
| **Total Stratum 3** | **[Subtotal]** | **Aggregate below trivial threshold** | |

---

## 7. Evaluation of Results

### 7.1 Misstatement Summary

| Stratum | Items Tested | Misstatements Found | Total Misstatement (RM) | Nature |
|---------|--------------|---------------------|-------------------------|--------|
| Non-sampling (Depreciation) | Recalculation | [#] | [Amount] | [Factual] |
| Stratum 2 — MUS sample | [#] | [#] | [Amount] | [Factual/Judgmental] |
| Stratum 3 — Analytical | N/A | [#] | [Amount] | [Projected] |
| **Total** | | | **[Amount]** | |

### 7.2 Projected Misstatement (Stratum 2)

Per ISA 530.14:

```
Projected Misstatement = (Misstatement in sample item / Book value of sample item) × Sampling Interval
```

| Sample Item | Book Value (RM) | Misstatement (RM) | Tainting % | Projected Misstatement (RM) |
|-------------|-----------------|--------------------|-----------|-----------------------------|
| | | | | |
| **Total Projected** | | | | **[Amount]** |

### 7.3 Comparison to Materiality

| Metric | Amount (RM) | Conclusion |
|--------|-------------|------------|
| Total known misstatements | [Amount] | |
| Total projected misstatements | [Amount] | |
| **Total estimated misstatement** | **[Amount]** | |
| Performance materiality | {{audit.materiality.performance_materiality|rm}} | |
| Planning materiality | {{audit.materiality.planning_materiality|rm}} | |
| Trivial threshold | {{audit.materiality.trivial_threshold|rm}} | |
| **Assessment** | | [Acceptable / Further procedures required] |

---

## 8. Matters Arising

| # | Matter | Risk Level | Status | Resolution |
|---|--------|------------|--------|------------|
| 1 | Agent fee of RM {{soci.administrative_expenses.agent_fee|rm}} — assess whether this should be capitalised as part of property acquisition cost per MPERS S17 | Medium | Open | Review nature of agent services vs capitalisation criteria |
| 2 | Penalty charges of RM {{soci.administrative_expenses.penalty_charges|rm}} — confirm nature and whether tax-deductible | Low | Open | Query with management |
| 3 | Hostel rental — verify tenancy agreement and business necessity | Low | Open | Request tenancy agreement |
| 4 | General expenses of RM {{soci.administrative_expenses.general_expenses|rm}} — review GL breakdown for unusual items | Low | Open | Inspect GL detail |
| 5 | Subscription fee of RM {{soci.administrative_expenses.subscription_fee|rm}} — verify nature and business purpose | Low | Open | Inspect invoice |

---

## 9. Conclusion

Based on the stratified sampling procedures performed over administrative expenses totalling RM {{soci.administrative_expenses.total_administrative_expenses|rm}} for the period ended {{company.financial_year_end}}:

**[To be concluded upon completion of testing]**

Preliminary assessment:
- Depreciation of RM {{soci.administrative_expenses.depreciation|rm}} tested via recalculation (C1)
- Stratum 2 items tested via targeted procedures and MUS sampling
- Stratum 3 items addressed through analytical review — individually and in aggregate below trivial threshold
- Subject to satisfactory completion of all procedures and resolution of matters arising, administrative expenses [are/are not] materially misstated.

---

**Cross-references:**
- E4 — Administrative Expenses Main Working Paper
- C1 — PPE (Depreciation recalculation)
- C9-S — Bank Transactions Sampling (payment verification)
- A4 — Risk Assessment
- A3 — Materiality Calculation
- F6 — Summary of Audit Differences
- H2 — Query Log
