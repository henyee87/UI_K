# C1-S — PPE Additions: Audit Sampling

| Field | Detail |
|-------|--------|
| **Client** | {{company.name}} |
| **Financial Year End** | {{company.financial_year_end}} |
| **Subject** | ISA 530 — Sampling: PPE Additions |
| **W/P Ref** | C1-S |
| **Prepared By** | [Preparer] |
| **Date** | [Date] |
| **Reviewed By** | [Reviewer] |

---

## 1. Objective

To design and execute an audit sampling plan for PPE additions during the period ended {{company.financial_year_end}}, in accordance with **ISA 530 (Audit Sampling)**, to obtain sufficient appropriate audit evidence that:

- All additions are **real transactions** (Existence / Occurrence)
- Additions are recorded at **correct amounts** (Accuracy / Valuation)
- The entity holds **legal title** to the assets (Rights and Obligations)
- Additions meet **capitalisation criteria** under MPERS Section 17 (Classification)
- All additions that should be recorded **have been recorded** (Completeness)

**Cross-reference:** C1 (PPE Main Working Paper), A4 (Risk Assessment)

---

## 2. Population Definition

### 2.1 Population Description

| Parameter | Detail |
|-----------|--------|
| **Population** | All PPE additions recorded during the period 20 December 2023 to {{company.financial_year_end}} |
| **Source** | General Ledger — PPE accounts, Trial Balance, Fixed Asset Register |
| **Population Size (items)** | 3 distinct asset additions |
| **Population Value** | RM {{ppe_schedule.total.additions|rm}} |
| **Completeness of Population** | Agreed to TB total PPE cost of RM {{sofp.non_current_assets.total_ppe_cost|rm}} — all additions as this is the first financial period (no opening balances) |

### 2.2 Population Breakdown

| # | Asset Description | Date Acquired | Cost (RM) | W/P Ref |
|---|-------------------|---------------|-----------|---------|
| 1 | {{ppe_schedule.land.description}} | {{ppe_schedule.land.date_of_purchase}} | {{ppe_schedule.land.additions|rm}} | C1 |
| 2 | {{ppe_schedule.building.description}} | {{ppe_schedule.building.date_of_purchase}} | {{ppe_schedule.building.additions|rm}} | C1 |
| 3 | {{ppe_schedule.motor_vehicle.description}} | {{ppe_schedule.motor_vehicle.date_of_purchase}} | {{ppe_schedule.motor_vehicle.additions|rm}} | C1 |
| | **Total Additions** | | **{{ppe_schedule.total.additions|rm}}** | |

---

## 3. Sampling Methodology

### 3.1 Sampling Approach — 100% Testing (Non-Sampling)

| Parameter | Detail |
|-----------|--------|
| **Method** | 100% examination (non-sampling approach per ISA 530.10) |
| **Rationale** | Population consists of only **3 items**, all of which are individually significant (each exceeds performance materiality of RM {{audit.materiality.performance_materiality|rm}}). Statistical or non-statistical sampling is unnecessary when the population is small and all items are individually material. |
| **ISA 530 Basis** | ISA 530.10 — "The auditor may decide to examine the entire population... when the population constitutes a small number of large value items." |

### 3.2 Justification for 100% Coverage

| Item | Cost (RM) | Exceeds PM? | Exceeds Overall Materiality? |
|------|-----------|-------------|-------------------------------|
| Land | {{ppe_schedule.land.additions|rm}} | Yes — exceeds RM {{audit.materiality.performance_materiality|rm}} | Yes — exceeds RM {{audit.materiality.planning_materiality|rm}} |
| Building | {{ppe_schedule.building.additions|rm}} | Yes — exceeds RM {{audit.materiality.performance_materiality|rm}} | Yes — exceeds RM {{audit.materiality.planning_materiality|rm}} |
| Motor Vehicle | {{ppe_schedule.motor_vehicle.additions|rm}} | Yes — exceeds RM {{audit.materiality.performance_materiality|rm}} | Yes — exceeds RM {{audit.materiality.planning_materiality|rm}} |

**Conclusion:** All 3 items individually exceed both planning materiality (RM {{audit.materiality.planning_materiality|rm}}) and performance materiality (RM {{audit.materiality.performance_materiality|rm}}). 100% testing is the only appropriate approach. No sampling risk exists.

---

## 4. Testing Procedures and Results

### 4.1 Land — {{ppe_schedule.land.description}}

| Procedure | Expected Evidence | Result | Ref |
|-----------|-------------------|--------|-----|
| Inspect Sale and Purchase Agreement (SPA) | SPA in company's name, purchase price = RM {{ppe_schedule.land.additions|rm}} | [Result] | C1/1 |
| Verify land title / grant | Title registered to {{company.name}} or transfer in progress | [Result] | C1/2 |
| Agree purchase price to GL posting | GL debit = RM {{ppe_schedule.land.additions|rm}} | [Result] | C1/3 |
| Verify allocation between land and building | Land component = RM {{ppe_schedule.land.additions|rm}}, Building = RM {{ppe_schedule.building.additions|rm}} per SPA | [Result] | C1/4 |
| Confirm no depreciation on freehold land | Depreciation = RM {{ppe_schedule.land.depr_charge|rm}} (nil) | [Result] | C1/5 |
| Inspect bank statement for payment | Payment trace to RHB Bank (or holding company funding) | [Result] | C9 |
| Verify capitalisation criteria per MPERS S17 | Asset held for use, future economic benefits probable, cost reliably measured | [Result] | C1/6 |

**Land — Testing Conclusion:** [To be completed]

### 4.2 Building — {{ppe_schedule.building.description}}

| Procedure | Expected Evidence | Result | Ref |
|-----------|-------------------|--------|-----|
| Inspect SPA (same property as land) | Building component = RM {{ppe_schedule.building.additions|rm}} | [Result] | C1/1 |
| Verify title / building ownership | Consistent with land title documentation | [Result] | C1/2 |
| Agree cost to GL | GL debit = RM {{ppe_schedule.building.additions|rm}} | [Result] | C1/3 |
| Verify depreciation rate | {{ppe_schedule.building.depr_rate}}% straight-line per MPERS S17 | [Result] | C1/7 |
| Recalculate depreciation charge | Expected: RM {{ppe_schedule.building.depr_charge|rm}} for period | [Result] | C1/8 |
| Verify accumulated depreciation | Closing accum depr = RM {{ppe_schedule.building.closing_depr|rm}} | [Result] | C1/8 |
| Physical existence — site visit or photos | Building at {{company.business_address}} exists and is in use | [Result] | C1/9 |

**Building — Testing Conclusion:** [To be completed]

### 4.3 Motor Vehicle — {{ppe_schedule.motor_vehicle.description}}

| Procedure | Expected Evidence | Result | Ref |
|-----------|-------------------|--------|-----|
| Inspect purchase invoice / agreement | Purchase price = RM {{ppe_schedule.motor_vehicle.additions|rm}} | [Result] | C1/10 |
| Verify vehicle registration (JPJ record) | Registered to {{company.name}} | [Result] | C1/11 |
| Inspect road tax and insurance documents | Insurance in company's name, vehicle details match | [Result] | C1/12 |
| Agree cost to GL | GL debit = RM {{ppe_schedule.motor_vehicle.additions|rm}} | [Result] | C1/3 |
| Verify depreciation rate | {{ppe_schedule.motor_vehicle.depr_rate}}% straight-line per MPERS S17 | [Result] | C1/7 |
| Recalculate depreciation charge | Expected: RM {{ppe_schedule.motor_vehicle.depr_charge|rm}} for period | [Result] | C1/13 |
| Verify accumulated depreciation | Closing accum depr = RM {{ppe_schedule.motor_vehicle.closing_depr|rm}} | [Result] | C1/13 |
| Inspect bank statement for payment | Payment trace to RHB Bank (or holding company funding) | [Result] | C9 |
| Verify capitalisation criteria (MPERS S17) | Not lease; owned outright; future economic benefits expected | [Result] | C1/14 |

**Motor Vehicle — Testing Conclusion:** [To be completed]

---

## 5. Summary of Results

### 5.1 Items Tested vs Population

| Metric | Value |
|--------|-------|
| **Population (total additions)** | RM {{ppe_schedule.total.additions|rm}} |
| **Items tested** | 3 of 3 (100%) |
| **Value tested** | RM {{ppe_schedule.total.additions|rm}} |
| **Coverage** | 100% |
| **Misstatements identified** | [Nil / Details] |
| **Projected misstatement** | N/A (100% testing — no projection required per ISA 530.14) |

### 5.2 Misstatement Evaluation

| # | Item | Nature of Misstatement | Amount (RM) | Factual / Judgmental / Projected | Impact on Opinion |
|---|------|------------------------|-------------|----------------------------------|-------------------|
| | | | | | |
| | **Total misstatements** | | **[Amount]** | | |

**Comparison to materiality:**
- Total misstatements vs planning materiality (RM {{audit.materiality.planning_materiality|rm}}): [Below / Above]
- Total misstatements vs trivial threshold (RM {{audit.materiality.trivial_threshold|rm}}): [Below / Above]

---

## 6. Matters Arising

| # | Matter | Risk Level | Status | Resolution |
|---|--------|------------|--------|------------|
| 1 | Verify land title transfer has been completed | Medium | Open | Request copy of title from client |
| 2 | Confirm property purchase funded by holding company (RM {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} total due) | Medium | Open | Cross-ref to D5/RPT working papers |
| 3 | Verify motor vehicle registration in company name | Low | Open | Request JPJ registration document |
| 4 | Confirm allocation of SPA price between land and building is reasonable | Medium | Open | Review SPA and obtain valuation support |

---

## 7. Conclusion

Based on the 100% testing of all PPE additions totalling RM {{ppe_schedule.total.additions|rm}}:

**[To be concluded upon completion of testing]**

Preliminary assessment: The population of PPE additions consists of 3 individually significant items, all exceeding planning materiality. 100% examination was performed in accordance with ISA 530.10. Subject to satisfactory completion of all procedures above and resolution of matters arising, the PPE additions balance as at {{company.financial_year_end}} [is/is not] materially misstated.

---

**Cross-references:**
- C1 — PPE Main Working Paper
- C9 — Cash and Bank (payment verification)
- A4 — Risk Assessment (PPE assertion-level risks)
- A5 — Audit Strategy
- F6 — Summary of Audit Differences
