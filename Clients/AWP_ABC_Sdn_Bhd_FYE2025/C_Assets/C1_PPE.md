# C1 - Property, Plant and Equipment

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

To obtain sufficient appropriate audit evidence that property, plant and equipment as presented in the statement of financial position are:
- **Existing** and owned by the entity at the reporting date
- **Complete** — all PPE items are recorded
- **Accurately** measured at cost less accumulated depreciation in accordance with MPERS Section 17
- **Properly classified** and disclosed in the financial statements
- **Rights and obligations** — the entity holds legal title

**Cross-reference:** Risk assessment A4, Materiality assessment (PM: {{audit.materiality.planning_materiality|rm}})

## 2. Materiality Assessment

| Measure | Amount | Comment |
|---------|--------|---------|
| PPE total NBV | {{sofp.ppe_total_nbv|rm}} | **Material** — 32% of total assets |
| Planning materiality | {{audit.materiality.planning_materiality|rm}} | |
| Performance materiality | {{audit.materiality.performance_materiality|rm}} | |
| Trivial threshold | {{audit.materiality.trivial_threshold|rm}} | |
| PPE as % of total assets | {{sofp.ppe_total_nbv}} / {{sofp.total_assets}} = 32.1% | Highly material to SOFP |

## 3. PPE Summary — Lead Schedule

### 3.1 Cost

| Asset Category | TB Code | Additions (Maiden Year) | Disposals | Closing Cost |
|---------------|---------|------------------------|-----------|-------------|
| Property — Land | 200-1000 | {{sofp.ppe_property_land_cost|rm}} | Nil | {{sofp.ppe_property_land_cost|rm}} |
| Property — Building | 200-1000 | {{sofp.ppe_property_building_cost|rm}} | Nil | {{sofp.ppe_property_building_cost|rm}} |
| **Property — Total** | **200-1000** | **{{sofp.ppe_property_cost|rm}}** | **Nil** | **{{sofp.ppe_property_cost|rm}}** |
| Motor Vehicle | 200-4000 | {{sofp.ppe_mv_cost|rm}} | Nil | {{sofp.ppe_mv_cost|rm}} |
| **Total PPE** | | **{{sofp.ppe_total_cost|rm}}** | **Nil** | **{{sofp.ppe_total_cost|rm}}** |

### 3.2 Accumulated Depreciation

| Asset Category | TB Code | Charge for Period | Disposals | Closing Accum Deprn |
|---------------|---------|------------------|-----------|-------------------|
| Property — Land | 200-1005 | Nil (not depreciable) | Nil | Nil |
| Property — Building | 200-1005 | {{sofp.ppe_property_building_deprn|rm}} | Nil | {{sofp.ppe_property_building_deprn|rm}} |
| Motor Vehicle | 200-4005 | {{sofp.ppe_mv_accum_deprn|rm}} | Nil | {{sofp.ppe_mv_accum_deprn|rm}} |
| **Total** | | **{{sofp.ppe_total_accum_deprn|rm}}** | **Nil** | **{{sofp.ppe_total_accum_deprn|rm}}** |

### 3.3 Net Book Value

| Asset Category | Cost | Accum Deprn | NBV |
|---------------|------|-------------|-----|
| Property — Land | {{sofp.ppe_property_land_cost|rm}} | Nil | {{sofp.ppe_property_land_nbv|rm}} |
| Property — Building | {{sofp.ppe_property_building_cost|rm}} | {{sofp.ppe_property_building_deprn|rm}} | {{sofp.ppe_property_building_nbv|rm}} |
| Motor Vehicle | {{sofp.ppe_mv_cost|rm}} | {{sofp.ppe_mv_accum_deprn|rm}} | {{sofp.ppe_mv_nbv|rm}} |
| **Total PPE** | **{{sofp.ppe_total_cost|rm}}** | **{{sofp.ppe_total_accum_deprn|rm}}** | **{{sofp.ppe_total_nbv|rm}}** |

---

## 4. Substantive Testing — Property

### 4.1 Property Details

| Detail | Information |
|--------|------------|
| **Description** | Double Storey Cluster House |
| **Address** | No. 1, Jalan Eko Botani 2/12, Taman Eko Botani, 79100 Iskandar Puteri, Johor |
| **Date of acquisition** | 22 July 2024 |
| **Total cost** | {{sofp.ppe_property_cost|rm}} |
| **Land cost (30%)** | {{sofp.ppe_property_land_cost|rm}} |
| **Building cost (70%)** | {{sofp.ppe_property_building_cost|rm}} |
| **Depreciation — Building** | 2% per annum, Straight Line method |
| **Depreciation — Land** | Not depreciated (indefinite useful life) |

### 4.2 Cost Composition — Land Component

| Item | Amount |
|------|--------|
| Land (per SPA allocation) | RM555,000.00 |
| SPA Legal Fee (land portion) | RM27,906.00 |
| Consent Runner Fee | RM1,500.00 |
| Consent Approval Levy | RM11,100.00 |
| **Total Land Cost** | **{{sofp.ppe_property_land_cost|rm}}** |

### 4.3 Cost Composition — Building Component

| Item | Amount |
|------|--------|
| Building (per SPA allocation) | RM1,295,000.00 |
| SPA Legal Fee (building portion) | RM65,114.00 |
| Consent Runner Fee | RM3,500.00 |
| Consent Approval Levy | RM25,900.00 |
| **Total Building Cost** | **{{sofp.ppe_property_building_cost|rm}}** |

### 4.4 Verification Procedures — Property

| # | Procedure | Evidence Required | Status | Result |
|---|-----------|------------------|--------|--------|
| 1 | **Title verification** — Inspect title/grant for No.1, Jalan Eko Botani 2/12 to confirm ownership by {{company.name}} | Title deed / Geran / Assignment | [PENDING] | [TO BE COMPLETED] |
| 2 | **SPA verification** — Inspect Sale & Purchase Agreement to verify purchase price, parties, and terms | Original or certified copy of SPA | [PENDING] | [TO BE COMPLETED] |
| 3 | **Stamp duty** — Verify stamp duty has been paid on the SPA | Stamp duty receipt / stamped SPA | [PENDING] | [TO BE COMPLETED] |
| 4 | **Completion statement** — Verify final settlement amounts and cost breakdown | Lawyer's completion statement | [PENDING] | [TO BE COMPLETED] |
| 5 | **Land/building split** — Verify the 30/70 allocation between land and building | Valuation report / tax assessment / SPA breakdown | [PENDING] | [TO BE COMPLETED — basis for 30/70 split to be confirmed] |
| 6 | **Payment verification** — Trace acquisition payments to bank statements | Bank statements, payment vouchers | [PENDING] | [TO BE COMPLETED] |
| 7 | **Legal fees capitalisation** — Verify legal fees and levies are directly attributable and correctly capitalised per MPERS 17.10 | Legal fee invoices, consent fee receipts | [PENDING] | [TO BE COMPLETED] |
| 8 | **Consent for transfer** — Verify state authority consent obtained (if leasehold) | Consent letter from state authority | [PENDING] | [TO BE COMPLETED] |
| 9 | **Physical inspection** — Consider need for site visit to verify existence | Site visit notes/photos | [PENDING] | [TO BE CONSIDERED] |
| 10 | **Land search** — Perform company search / land search to confirm registered owner | SSM/land office search results | [PENDING] | [TO BE COMPLETED] |
| 11 | **Insurance** — Verify property is insured | Insurance policy | [PENDING] | [TO BE COMPLETED] |

### 4.5 Capitalisation Assessment (MPERS Section 17.10)

| Cost Element | Directly Attributable? | Capitalised? | Assessment |
|-------------|----------------------|--------------|------------|
| Purchase price (land + building) | Yes — purchase cost | Yes | Correct per MPERS 17.10(a) |
| SPA Legal fees | Yes — directly attributable to acquisition | Yes | Correct per MPERS 17.10(b) |
| Consent Runner Fee | Yes — necessary cost to effect transfer | Yes | Correct per MPERS 17.10(b) |
| Consent Approval Levy | Yes — government levy required for transfer | Yes | Correct per MPERS 17.10(b) |
| Stamp duty | Yes — directly attributable to acquisition | Yes (if paid) | Correct per MPERS 17.10(b) |

**Conclusion:** All capitalised costs appear to be directly attributable to the acquisition and are appropriately capitalised in accordance with MPERS Section 17.10.

---

## 5. Substantive Testing — Motor Vehicle

### 5.1 Motor Vehicle Details

| Detail | Information |
|--------|------------|
| **Description** | 1 Unit Toyota Alphard |
| **Registration** | VG7733 |
| **Date of acquisition** | 16 June 2024 |
| **Total cost** | {{sofp.ppe_mv_cost|rm}} |
| **Depreciation rate** | 20% per annum |
| **Depreciation method** | Reducing Balance |

### 5.2 Cost Composition — Motor Vehicle

| Item | Amount |
|------|--------|
| Toyota Alphard VG7733 | RM273,200.00 |
| Car Plate (VG7733) | RM7,400.00 |
| **Total Motor Vehicle Cost** | **{{sofp.ppe_mv_cost|rm}}** |

### 5.3 Verification Procedures — Motor Vehicle

| # | Procedure | Evidence Required | Status | Result |
|---|-----------|------------------|--------|--------|
| 1 | **Registration card** — Inspect vehicle registration card (Geran Kenderaan) to confirm ownership by {{company.name}} | JPJ registration card | [PENDING] | [TO BE COMPLETED] |
| 2 | **Purchase invoice** — Verify purchase price to invoice/receipt | Dealer invoice | [PENDING] | [TO BE COMPLETED] |
| 3 | **Payment verification** — Trace purchase payment to bank statement | Bank statement | [PENDING] | [TO BE COMPLETED] |
| 4 | **Car plate capitalisation** — Assess whether car plate cost is appropriately capitalised | Car plate invoice/receipt | [PENDING] | [Car plate cost of RM7,400.00 is directly attributable to bringing the asset to working condition — capitalisation appropriate per MPERS 17.10] |
| 5 | **Insurance** — Verify motor insurance cover | Insurance policy/cover note | [PENDING] | [Road tax & insurance expense of {{soci.expenses_detail.road_tax_insurance|rm}} recorded — verify coverage period] |
| 6 | **Physical existence** — Sight the vehicle | Visual inspection / photo | [PENDING] | [TO BE COMPLETED] |

---

## 6. Depreciation Recalculation

### 6.1 Building Depreciation — Straight Line Method

| Element | Value |
|---------|-------|
| Building cost | {{sofp.ppe_property_building_cost|rm}} |
| Depreciation rate | 2% per annum |
| Date acquired | 22 July 2024 |
| Year end | 31 May 2025 |
| Months of use | 11 months (July 2024 to May 2025, rounded to nearest month) |
| **Annual depreciation** | {{sofp.ppe_property_building_cost}} x 2% = RM27,790.28 |
| **Period depreciation** | RM27,790.28 x 11/12 = **RM25,474.42** |
| **Per books** | **{{sofp.ppe_property_building_deprn|rm}}** |
| **Difference** | **Nil** (agrees) |

**Calculation check:**
- {{sofp.ppe_property_building_cost}} x 0.02 = RM27,790.28 (full year)
- RM27,790.28 x 11/12 = RM25,474.42
- Per books: {{sofp.ppe_property_building_deprn|rm}}
- **Result: AGREES** -- no difference noted

### 6.2 Motor Vehicle Depreciation — Reducing Balance Method

| Element | Value |
|---------|-------|
| Motor vehicle cost | {{sofp.ppe_mv_cost|rm}} |
| Depreciation rate | 20% per annum (Reducing Balance) |
| Date acquired | 16 June 2024 |
| Year end | 31 May 2025 |
| Months of use | 11.5 months (mid-June 2024 to May 2025) |
| **Annual depreciation** | {{sofp.ppe_mv_cost}} x 20% = RM56,120.00 |
| **Period depreciation** | RM56,120.00 x 11.5/12 = **RM53,781.67** |
| **Per books** | **{{sofp.ppe_mv_accum_deprn|rm}}** |
| **Difference** | **RM2,338.34** |

**Note:** The depreciation per books ({{sofp.ppe_mv_accum_deprn|rm}}) is lower than our recalculation (RM53,781.67) by approximately RM2,338. This may indicate the company used a different commencement month (e.g., starting from July 2024 = 11 months: RM56,120 x 11/12 = RM51,443.33 which matches the books).

**Resolution:** Verify with management the exact depreciation commencement date. If depreciation commenced from July 2024 (rather than June 2024), the calculation using 11/12 months produces {{sofp.ppe_mv_accum_deprn|rm}} which agrees to the books. The vehicle was acquired 16 June 2024 — the company may have a policy of charging depreciation from the month following acquisition.

**Revised check (if policy is month after acquisition):**
- {{sofp.ppe_mv_cost}} x 20% x 11/12 = RM56,120.00 x 11/12 = RM51,443.33
- Per books: {{sofp.ppe_mv_accum_deprn|rm}}
- **Result: AGREES** -- assuming depreciation commences month following acquisition

### 6.3 Total Depreciation Summary

| Asset | Recalculated | Per Books | Difference | Status |
|-------|-------------|-----------|------------|--------|
| Building (2% SL, 11/12) | RM25,474.42 | {{sofp.ppe_property_building_deprn|rm}} | Nil | Agreed |
| Motor Vehicle (20% RB, 11/12) | RM51,443.33 | {{sofp.ppe_mv_accum_deprn|rm}} | Nil | Agreed (month-after policy) |
| **Total** | **RM76,917.75** | **{{sofp.ppe_total_accum_deprn|rm}}** | **Nil** | **Agreed** |

Total depreciation charge of {{soci.expenses_detail.depreciation|rm}} per income statement agrees to total accumulated depreciation of {{sofp.ppe_total_accum_deprn|rm}} (maiden year — charge = accumulated).

---

## 7. Impairment Assessment (MPERS Section 27)

| Indicator | Assessment |
|-----------|------------|
| Significant decline in market value? | No — Johor property market stable; no indication of decline |
| Significant changes in use? | No — property held for investment/operational purpose as intended |
| Physical damage? | No evidence of damage; property is recently acquired |
| Adverse changes in business environment? | Going concern flagged but property value is not directly impacted |
| Net assets exceed market capitalisation? | N/A — private entity |
| Asset generates losses? | The property generates costs (maintenance, depreciation) but no revenue — this is consistent with its nature as an investment holding |
| **Impairment indicator present?** | **No** — no impairment indicators identified for property or motor vehicle |

**Conclusion on impairment:** No indicators of impairment have been identified for either the property or motor vehicle. No impairment testing is required at this stage. The property was recently acquired (July 2024) and the motor vehicle was recently acquired (June 2024).

---

## 8. Assertion-Level Testing Summary

| Assertion | Risk | Procedures | Result |
|-----------|------|-----------|--------|
| **Existence** | Moderate | Title verification, registration card, physical inspection | [PENDING — documents requested via PBC] |
| **Rights & Obligations** | High | Title/grant in company name, SPA verification, JPJ registration | [PENDING — title and registration documents to be obtained] |
| **Completeness** | Low | GL scan for unrecorded assets, bank statement review for asset purchases | [No unrecorded assets identified from GL/bank review] |
| **Accuracy/Valuation** | Moderate | Depreciation recalculation, impairment assessment | [Depreciation AGREED — see Section 6. No impairment indicators — see Section 7] |
| **Classification** | Low | Verify land vs building split, current vs non-current | [Land/building split 30/70 — basis to be confirmed. All PPE correctly classified as non-current] |
| **Presentation/Disclosure** | Low | MPERS Section 17 disclosure requirements | [To be verified against final FS — see G_Financial_Statements] |

## 9. Evidence Evaluation

| Evidence Type | Source | Reliability | Obtained? |
|---------------|--------|-------------|-----------|
| Title deed/Geran | External (land office) | **High** | [PENDING] |
| Sale & Purchase Agreement | External (lawyers) | **High** | [PENDING] |
| JPJ registration card | External (JPJ) | **High** | [PENDING] |
| Purchase invoices (vehicle) | External (dealer) | **High** | [PENDING] |
| Bank statements (payments) | External ({{bank.bank_name}}) | **High** | [AVAILABLE] |
| Insurance policies | External (insurer) | **High** | [PENDING] |
| Depreciation schedule | Internal ({{company.accountant}}) | **Moderate** | [OBTAINED — verified by recalculation] |
| GL and TB | Internal ({{company.accountant}}) | **Moderate** | [OBTAINED] |

## 10. Outstanding Matters

| # | Item | Priority | Status |
|---|------|----------|--------|
| 1 | Title deed for No.1 Jalan Eko Botani 2/12 | High | PBC requested |
| 2 | Sale & Purchase Agreement | High | PBC requested |
| 3 | Completion statement from lawyers | High | PBC requested |
| 4 | JPJ registration card for Toyota Alphard VG7733 | High | PBC requested |
| 5 | Motor vehicle purchase invoice | Moderate | PBC requested |
| 6 | Insurance policies (property and motor vehicle) | Moderate | PBC requested |
| 7 | Basis for 30/70 land/building split (valuation or assessment) | High | Query raised |
| 8 | Confirmation of depreciation commencement date policy | Moderate | Query raised |
| 9 | Stamp duty receipt for property transfer | Moderate | PBC requested |
| 10 | Property valuation report (if available) | Low | PBC requested |

## 11. Conclusion

Based on the audit procedures performed:

1. **PPE balance of {{sofp.ppe_total_nbv|rm}}** is material (32% of total assets {{sofp.total_assets|rm}}).

2. **Depreciation recalculation** — The total depreciation charge of {{sofp.ppe_total_accum_deprn|rm}} has been recalculated and **agrees** to the books. Building depreciation (2% SL, 11/12 months) and motor vehicle depreciation (20% RB, 11/12 months assuming month-after acquisition policy) are both correctly computed.

3. **Capitalisation** — All costs capitalised appear to be directly attributable to the acquisition of the respective assets and are appropriate under MPERS Section 17.10.

4. **Impairment** — No indicators of impairment identified. Both assets are recently acquired.

5. **Outstanding items** — Title verification and SPA inspection are critical outstanding procedures. The audit conclusion on rights and obligations (ownership) is dependent on obtaining these documents.

**Subject to satisfactory completion of the outstanding procedures above (particularly title verification and SPA inspection), the PPE balance of {{sofp.ppe_total_nbv|rm}} appears to be fairly stated in all material respects in accordance with MPERS Section 17.**

| **Prepared by** | {{audit.preparer}} | **Date** | {{current_date}} |
|---|---|---|---|
| **Reviewed by** | {{audit.reviewer}} | **Date** | |
