# E4-S — Expense Vouching Sampling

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

To design and execute audit sampling procedures over administrative expenses for the financial period ending {{company.financial_year_end}}, to obtain sufficient appropriate audit evidence that expenses are **properly incurred, accurately recorded, and appropriately classified** per **ISA 530 (Audit Sampling)**.

**Cross-reference:** Administrative Expenses substantive testing — E4, Risk Assessment — A4

---

## 2. Population Definition

| Parameter | Detail |
|-----------|--------|
| **Population** | All administrative expenses for the financial period |
| **Total population value** | {{soci.administrative_expenses|rm}} |
| **Period covered** | Incorporation to {{company.financial_year_end}} (maiden financial period) |
| **Number of expense categories** | 19 categories per trial balance |
| **Source** | General ledger (9-series accounts), trial balance |

### 2.1 Expense Category Analysis

| # | Account Code | Description | Amount (RM) | Above Trivial (RM 3,408)? | Sampling Stratum |
|---|-------------|-------------|-------------|---------------------------|------------------|
| 1 | 9D1-0000 | Depreciation of Fixed Assets | {{soci.expenses_detail.depreciation|rm}} | Yes | Non-cash — recalculation only |
| 2 | 9S2-0000 | Secretarial Fee | {{soci.expenses_detail.secretarial_fee|rm}} | Yes | Stratum 1 — Above PM |
| 3 | 9A4-0000 | Agent Fee | {{soci.expenses_detail.agent_fee|rm}} | Yes | Stratum 1 — Above PM |
| 4 | 9H1-0000 | Hostel Rental | {{soci.expenses_detail.hostel_rental|rm}} | Yes | Stratum 2 — Above trivial |
| 5 | 9R3-0000 | Road Tax & Insurance | {{soci.expenses_detail.road_tax_insurance|rm}} | Yes | Stratum 2 — Above trivial |
| 6 | 9D2-0000 | Design Fee | {{soci.expenses_detail.design_fee|rm}} | Yes | Stratum 2 — Above trivial |
| 7 | 9R2-0000 | Rental of Motor Vehicle | {{soci.expenses_detail.rental_motor_vehicle|rm}} | Yes | Stratum 2 — Above trivial |
| 8 | 9G1-0000 | General Expenses | {{soci.expenses_detail.general_expenses|rm}} | Yes | Stratum 2 — Above trivial |
| 9 | 9S3-0000 | Subscription Fee | {{soci.expenses_detail.subscription_fee|rm}} | Yes (borderline) | Stratum 2 — Above trivial |
| 10 | 9U1-0000 | Upkeep of Motor Vehicle | {{soci.expenses_detail.upkeep_motor_vehicle|rm}} | Below | Stratum 3 — Below trivial |
| 11 | 9M1-0000 | Maintenance & Sinking Fund | {{soci.expenses_detail.maintenance_sinking_fund|rm}} | Below | Stratum 3 — Below trivial |
| 12 | 9Q1-0000 | Quit Rent & Assessment | {{soci.expenses_detail.quit_rent_assessment|rm}} | Below | Stratum 3 — Below trivial |
| 13 | 9T3-0000 | Tax Fee | {{soci.expenses_detail.tax_fee|rm}} | Below | Stratum 3 — Below trivial |
| 14 | 9T2-0000 | Telephone & Internet | {{soci.expenses_detail.telephone_internet|rm}} | Below | Stratum 3 — Below trivial |
| 15 | 9L2-0000 | Legal & Professional Fees | {{soci.expenses_detail.legal_professional_fees|rm}} | Below | Stratum 3 — Below trivial |
| 16 | 9B1-0000 | Bank Charges | {{soci.expenses_detail.bank_charges|rm}} | Below | Stratum 3 — Below trivial |
| 17 | 9W1-0000 | Water & Electricity | {{soci.expenses_detail.water_electricity|rm}} | Below | Stratum 3 — Below trivial |
| 18 | 9P3-0000 | Penalty Charges | {{soci.expenses_detail.penalty_charges|rm}} | Below | Stratum 3 — Below trivial |
| | | **Total Administrative Expenses** | **{{soci.administrative_expenses|rm}}** | | |

> **Note:** Depreciation ({{soci.expenses_detail.depreciation|rm}}) is a non-cash item verified through recalculation in C1/C1-S — not subject to vouching sampling.

---

## 3. Sample Size Calculation — Monetary Unit Sampling (MUS)

### 3.1 Vouching Population (Excluding Depreciation)

Total administrative expenses: {{soci.administrative_expenses|rm}}
Less: Depreciation (non-cash, tested via recalculation): {{soci.expenses_detail.depreciation|rm}}
**Vouching population: RM 87,123.00**

$$n = \frac{CF \times PV}{TM}$$

| Variable | Description | Value |
|----------|-------------|-------|
| **CF** | Confidence Factor (moderate risk — expenses are routine in nature) | 1.90 |
| **PV** | Population Value (admin expenses less depreciation) | RM 87,123.00 |
| **TM** | Tolerable Misstatement (performance materiality) | {{audit.materiality.performance_materiality|rm}} |

**Calculation:**

$$n = \frac{1.90 \times 87,123.00}{51,125.00}$$

$$n = \frac{165,533.70}{51,125.00}$$

$$n = 3.24 \approx 4 \text{ (rounded up)}$$

| Result | Value |
|--------|-------|
| **Calculated sample size** | 4 items (MUS minimum) |
| **Sampling interval** | RM 87,123 / 4 = RM 21,781 |

> **Practical consideration:** The calculated MUS sample size is very small (4 items) because the total vouching population (RM 87,123) is only 1.7x performance materiality. Given this, a **stratified approach with targeted selection** is more effective and provides better coverage than pure MUS.

---

## 4. Selection Strategy — Stratified Approach

### 4.1 Stratum 1: Categories Individually Exceeding Trivial Threshold (Targeted Selection)

For the 9 expense categories above the trivial threshold of {{audit.materiality.trivial_threshold|rm}}, select **key items** for vouching from each category:

| # | Category | Amount (RM) | Items to Select | Selection Basis |
|---|----------|-------------|----------------|-----------------|
| 1 | Secretarial Fee | {{soci.expenses_detail.secretarial_fee|rm}} | All invoices (est. 2-4) | 100% — exceeds trivial, single supplier |
| 2 | Agent Fee | {{soci.expenses_detail.agent_fee|rm}} | All invoices (est. 1-3) | 100% — exceeds trivial, verify nature |
| 3 | Hostel Rental | {{soci.expenses_detail.hostel_rental|rm}} | Largest + 1 other (est. 2) | Key item — recurring monthly |
| 4 | Road Tax & Insurance | {{soci.expenses_detail.road_tax_insurance|rm}} | All items (est. 2-3) | 100% — verify asset linkage |
| 5 | Design Fee | {{soci.expenses_detail.design_fee|rm}} | All invoices (est. 1-2) | 100% — verify not capital |
| 6 | Rental of Motor Vehicle | {{soci.expenses_detail.rental_motor_vehicle|rm}} | Largest + 1 other (est. 2) | Key item — recurring monthly |
| 7 | General Expenses | {{soci.expenses_detail.general_expenses|rm}} | 2-3 largest items | Key item — verify nature/classification |
| 8 | Subscription Fee | {{soci.expenses_detail.subscription_fee|rm}} | All invoices (est. 1-2) | 100% — borderline, verify nature |

**Estimated total items to vouch from Stratum 1: 15-20 items**

### 4.2 Stratum 2: Categories Below Trivial Threshold (Limited Testing)

For the 9 expense categories below {{audit.materiality.trivial_threshold|rm}}:

| # | Category | Amount (RM) | Testing Approach |
|---|----------|-------------|-----------------|
| 10 | Upkeep of Motor Vehicle | {{soci.expenses_detail.upkeep_motor_vehicle|rm}} | Select 1 item — verify nature |
| 11 | Maintenance & Sinking Fund | {{soci.expenses_detail.maintenance_sinking_fund|rm}} | Analytical — agree to known charges |
| 12 | Quit Rent & Assessment | {{soci.expenses_detail.quit_rent_assessment|rm}} | Analytical — agree to assessment notice |
| 13 | Tax Fee | {{soci.expenses_detail.tax_fee|rm}} | Inspect invoice — verify provider |
| 14 | Telephone & Internet | {{soci.expenses_detail.telephone_internet|rm}} | Analytical — reasonableness |
| 15 | Legal & Professional Fees | {{soci.expenses_detail.legal_professional_fees|rm}} | Inspect invoice — verify nature |
| 16 | Bank Charges | {{soci.expenses_detail.bank_charges|rm}} | Analytical — agree to bank statements |
| 17 | Water & Electricity | {{soci.expenses_detail.water_electricity|rm}} | Analytical — reasonableness |
| 18 | Penalty Charges | {{soci.expenses_detail.penalty_charges|rm}} | Inquiry — nature and reason for penalty |

**Estimated items to review from Stratum 2: 5-9 items** (analytical + limited vouching)

### 4.3 Depreciation (Non-Cash — Separate Testing)

| Item | Amount (RM) | Testing Approach | Cross-ref |
|------|-------------|-----------------|-----------|
| Depreciation | {{soci.expenses_detail.depreciation|rm}} | Independent recalculation of rates, useful lives, and amounts | C1 — PPE |

---

## 5. Testing Procedures — Expense Vouching

For each selected expense item, perform the following:

| # | Procedure | Assertion | ISA Ref |
|---|-----------|-----------|---------|
| 1 | **Inspect invoice/receipt** — verify supplier, description, amount, date | Occurrence, Accuracy | ISA 500 |
| 2 | **Agree to bank statement** — verify payment was made | Occurrence | ISA 500 |
| 3 | **Verify business purpose** — expense relates to company's operations | Occurrence, Classification | ISA 500 |
| 4 | **Verify correct period** — expense relates to the current financial period | Cut-off | ISA 500 |
| 5 | **Verify GL coding** — posted to correct expense account | Classification | ISA 500 |
| 6 | **Assess capitalisation** — should the expense be capitalised? (esp. design fee, renovation) | Classification | MPERS 17 |
| 7 | **Verify authorization** — approved by appropriate person | Authorization | ISA 500 |
| 8 | **Check for related party** — is the supplier a related party? | RPT | ISA 550 |
| 9 | **Verify tax deductibility** — note items that may be non-deductible (penalty, entertainment) | Tax | ITA 1967 |

---

## 6. Sample Selection Results

### 6.1 Stratum 1 — Vouching of Categories Above Trivial Threshold

| # | Category | Invoice Date | Supplier | Description | Amount (RM) | Invoice Inspected | Bank Stmt Agreed | Auth | Capitalize? | Result |
|---|----------|-------------|----------|-------------|-------------|-------------------|-----------------|------|-------------|--------|
| 1 | Secretarial Fee | | | | | [ ] | [ ] | [ ] | [ ] N/A | |
| 2 | Secretarial Fee | | | | | [ ] | [ ] | [ ] | [ ] N/A | |
| 3 | Agent Fee | | | | | [ ] | [ ] | [ ] | [ ] | |
| 4 | Agent Fee | | | | | [ ] | [ ] | [ ] | [ ] | |
| 5 | Hostel Rental | | | | | [ ] | [ ] | [ ] | [ ] N/A | |
| 6 | Road Tax & Insurance | | | | | [ ] | [ ] | [ ] | [ ] N/A | |
| 7 | Design Fee | | | | | [ ] | [ ] | [ ] | [ ] Check | |
| 8 | Rental of MV | | | | | [ ] | [ ] | [ ] | [ ] N/A | |
| 9 | General Expenses | | | | | [ ] | [ ] | [ ] | [ ] | |
| 10 | Subscription Fee | | | | | [ ] | [ ] | [ ] | [ ] N/A | |
| ... | | | | | | | | | | |

### 6.2 Stratum 2 — Limited Testing of Categories Below Trivial Threshold

| # | Category | Amount (RM) | Testing Method | Evidence Reviewed | Result |
|---|----------|-------------|---------------|-------------------|--------|
| 1 | Upkeep of MV | {{soci.expenses_detail.upkeep_motor_vehicle|rm}} | Vouch 1 item | [ ] | |
| 2 | Maintenance & Sinking Fund | {{soci.expenses_detail.maintenance_sinking_fund|rm}} | Analytical | [ ] | |
| 3 | Quit Rent & Assessment | {{soci.expenses_detail.quit_rent_assessment|rm}} | Agree to notice | [ ] | |
| 4 | Tax Fee | {{soci.expenses_detail.tax_fee|rm}} | Inspect invoice | [ ] | |
| 5 | Telephone & Internet | {{soci.expenses_detail.telephone_internet|rm}} | Analytical | [ ] | |
| 6 | Legal & Professional | {{soci.expenses_detail.legal_professional_fees|rm}} | Inspect invoice | [ ] | |
| 7 | Bank Charges | {{soci.expenses_detail.bank_charges|rm}} | Agree to bank stmt | [ ] | |
| 8 | Water & Electricity | {{soci.expenses_detail.water_electricity|rm}} | Analytical | [ ] | |
| 9 | Penalty Charges | {{soci.expenses_detail.penalty_charges|rm}} | Inquiry | [ ] | |

### 6.3 Non-Cash Items — Recalculation

| Item | Per Books (RM) | Recalculated (RM) | Difference (RM) | Result |
|------|---------------|-------------------|-----------------|--------|
| Depreciation — Building | {{sofp.ppe_property_building_deprn|rm}} | | | [ ] |
| Depreciation — Motor Vehicle | {{sofp.ppe_mv_accum_deprn|rm}} | | | [ ] |
| **Total Depreciation** | **{{soci.expenses_detail.depreciation|rm}}** | | | |

---

## 7. Assertion Testing Summary

| Assertion | Relevance | Procedure | Risk Level |
|-----------|-----------|-----------|------------|
| **Occurrence** | Expenses relate to real transactions | Vouch to invoice and bank statement | Moderate |
| **Completeness** | All expenses recorded | Analytical review, cut-off testing | Low |
| **Accuracy** | Amounts correctly recorded | Agree to source documents | Moderate |
| **Cut-off** | Expenses in correct period | Review dates near period end | Moderate |
| **Classification** | Correct expense category | Review GL coding, capital vs. revenue | Moderate |
| **Presentation** | Proper disclosure in FS | Review FS classification | Low |

---

## 8. Special Considerations

### 8.1 Capital vs. Revenue Assessment

The following expense categories require specific assessment of whether amounts should have been **capitalised** rather than expensed:

| Category | Amount (RM) | Assessment |
|----------|-------------|-----------|
| Design Fee | {{soci.expenses_detail.design_fee|rm}} | Does this relate to property improvement? If so, capitalise under MPERS 17 |
| General Expenses | {{soci.expenses_detail.general_expenses|rm}} | Review nature — any items relating to PPE acquisition? |
| Maintenance & Sinking Fund | {{soci.expenses_detail.maintenance_sinking_fund|rm}} | Repairs vs. improvement — expense unless extends useful life |

### 8.2 Tax Non-Deductible Items

Flag the following items for the tax computation:

| Item | Amount (RM) | Tax Treatment | ITA Reference |
|------|-------------|--------------|---------------|
| Penalty Charges | {{soci.expenses_detail.penalty_charges|rm}} | Non-deductible | S.39(1)(b) |
| Depreciation | {{soci.expenses_detail.depreciation|rm}} | Add back — claim capital allowance instead | S.34 |
| General Expenses | {{soci.expenses_detail.general_expenses|rm}} | Review — may include non-deductible items | S.39(1)(l) |

---

## 9. Evaluation of Results

### 9.1 Summary of Exceptions

| Exception # | Category | Invoice Date | Amount (RM) | Nature of Exception | Impact | Projected Misstatement (RM) |
|-------------|----------|-------------|-------------|--------------------|---------|-----------------------------|
| | | | | | | |

### 9.2 Evaluation Against Materiality

| Measure | Amount |
|---------|--------|
| Total projected misstatement | RM _______ |
| Performance materiality | {{audit.materiality.performance_materiality|rm}} |
| Planning materiality | {{audit.materiality.planning_materiality|rm}} |
| Trivial threshold | {{audit.materiality.trivial_threshold|rm}} |
| **Conclusion** | [ ] Below trivial — no further action / [ ] Above trivial but below PM — accumulate / [ ] Above PM — extend procedures |

---

## 10. Conclusion

Based on the expense vouching sampling performed:

- [ ] No exceptions were noted. Administrative expenses are appropriately incurred, accurately recorded, properly classified, and relate to the correct financial period.
- [ ] Exceptions were noted as documented above. [Describe impact and further procedures required.]

---

## 11. Cross-References

| Reference | Working Paper |
|-----------|--------------|
| Administrative expenses substantive testing | E4 — Administrative Expenses |
| Depreciation recalculation | C1 — Property, Plant and Equipment |
| PPE additions testing | C1-S — PPE Sampling |
| Tax computation | E8 — Tax Expense |
| Risk assessment | A4 — Risk Assessment |
| Materiality | A5 — Audit Strategy (Materiality) |
| Related party transactions | F3 — Related Party Transactions |
