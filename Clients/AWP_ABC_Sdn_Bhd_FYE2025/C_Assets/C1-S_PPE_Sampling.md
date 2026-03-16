# C1-S — PPE Additions Sampling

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

To determine whether sampling is applicable to the testing of property, plant and equipment (PPE) additions for the financial period ending {{company.financial_year_end}}, and to document the rationale for the testing approach adopted per **ISA 530 (Audit Sampling)**.

**Cross-reference:** PPE substantive testing — C1, Risk Assessment — A4

---

## 2. Population Definition

| Parameter | Detail |
|-----------|--------|
| **Population** | All PPE additions during the financial period |
| **Total population value** | {{sofp.ppe_total_cost|rm}} |
| **Period covered** | Incorporation to {{company.financial_year_end}} (maiden financial period) |
| **Source** | Fixed asset register, trial balance, general ledger |

### 2.1 PPE Additions — Complete Population

As this is a **maiden financial period**, all PPE balances represent additions (no opening balances exist).

| # | Asset Description | Account Code | Date Acquired | Cost (RM) |
|---|------------------|-------------|---------------|-----------|
| 1 | Double Storey Cluster House — No.1, Jalan Eko Botani 2/12 (Land component) | 200-1000 | 22/07/2024 | {{sofp.ppe_property_land_cost|rm}} |
| 2 | Double Storey Cluster House — No.1, Jalan Eko Botani 2/12 (Building component) | 200-1000 | 22/07/2024 | {{sofp.ppe_property_building_cost|rm}} |
| 3 | 1 Unit Toyota Alphard VG7733 | 200-4000 | 16/06/2024 | {{sofp.ppe_mv_cost|rm}} |
| | **Total PPE additions** | | | **{{sofp.ppe_total_cost|rm}}** |

**Total number of items in population: 3 items** (or 2 assets with the property split into land and building components)

---

## 3. Sampling Assessment — NOT APPLICABLE

### 3.1 Decision: 100% Testing

Per **ISA 530.5**, audit sampling is one means of obtaining audit evidence, but it is not the only means. When the population is small, **100% examination** (also known as complete testing) is more appropriate and efficient.

### 3.2 Rationale for 100% Testing

| Factor | Assessment |
|--------|-----------|
| **Population size** | 3 items (2 assets) — significantly below the threshold where sampling becomes necessary (typically > 25 items) |
| **Individual significance** | Each item individually exceeds planning materiality of {{audit.materiality.planning_materiality|rm}} |
| **Percentage of total assets** | PPE represents {{sofp.ppe_total_cost}} / {{sofp.total_assets}} = 33.2% of total assets — individually material |
| **Risk assessment** | Property acquisition identified as a **significant risk** in A4 — large acquisition in maiden year requires 100% verification |
| **Cost-benefit** | Testing 3 items is more efficient than designing and executing a sampling plan |
| **Maiden audit** | No prior year tested balances to rely on — heightened assurance required |

### 3.3 ISA 530 Reference

Per ISA 530.A3: *"The auditor's decision about whether to use audit sampling, or other means of testing, is made on the basis of the circumstances."*

Per ISA 530.A9: *"Audit sampling is not appropriate when the population is so small that it is more effective to examine the entire population."*

**Conclusion: Sampling is NOT applicable. 100% testing of all PPE additions will be performed.**

---

## 4. Testing Approach — 100% Examination

All 3 PPE items will be tested in full under substantive working paper **C1 — Property, Plant and Equipment**. The following procedures apply to each item:

### 4.1 Test of Details — All Items

| # | Procedure | Assertion | ISA Ref |
|---|-----------|-----------|---------|
| 1 | Inspect **Sale and Purchase Agreement (SPA)** / purchase invoice — agree cost to GL | Existence, Accuracy | ISA 500 |
| 2 | Verify **ownership** — inspect title deed / vehicle registration (JPJ) | Rights & Obligations | ISA 500 |
| 3 | Verify **capitalisation criteria** under MPERS Section 17 — cost includes purchase price and directly attributable costs | Accuracy, Classification | MPERS 17.10 |
| 4 | Verify **cost components** — legal fees, stamp duty, levies appropriately capitalised | Accuracy | MPERS 17.10 |
| 5 | Verify **land/building split** — allocation methodology is reasonable | Accuracy | MPERS 17 |
| 6 | **Physical verification** — inspect property (site visit) and motor vehicle | Existence | ISA 501 |
| 7 | Recalculate **depreciation** — verify rates, methods, useful life assumptions | Accuracy, Valuation | MPERS 17.22 |
| 8 | Verify **date of acquisition** — when asset was available for use (depreciation commencement) | Cut-off | MPERS 17.20 |
| 9 | Review for **impairment indicators** — compare NBV to recoverable amount | Valuation | MPERS 27 |
| 10 | Verify **disclosure** requirements under MPERS 17.31 | Presentation | MPERS 17.31 |

### 4.2 Depreciation Verification

| Asset | Cost (RM) | Method | Rate | Period | Expected Deprn (RM) | Per Books (RM) | Difference |
|-------|----------|--------|------|--------|---------------------|----------------|------------|
| Land | {{sofp.ppe_property_land_cost|rm}} | Not depreciated | N/A | N/A | Nil | Nil | — |
| Building | {{sofp.ppe_property_building_cost|rm}} | Straight line | 2% | ~11 months | {{sofp.ppe_property_building_deprn|rm}} | {{sofp.ppe_property_building_deprn|rm}} | To verify |
| Motor Vehicle | {{sofp.ppe_mv_cost|rm}} | Reducing balance | 20% | ~11.5 months | {{sofp.ppe_mv_accum_deprn|rm}} | {{sofp.ppe_mv_accum_deprn|rm}} | To verify |

---

## 5. Conclusion

Sampling is **not applicable** for PPE additions testing due to the small population size (3 items / 2 assets). All PPE additions will be subjected to **100% examination** as documented in substantive working paper C1.

This approach provides a **higher level of assurance** than sampling and is consistent with ISA 530 guidance on small populations.

---

## 6. Cross-References

| Reference | Working Paper |
|-----------|--------------|
| PPE substantive testing | C1 — Property, Plant and Equipment |
| Risk assessment — property valuation | A4 — Risk Assessment |
| Depreciation expense | E4 — Administrative Expenses |
| Materiality | A5 — Audit Strategy (Materiality) |
| Physical verification | C1 — PPE (site visit) |
