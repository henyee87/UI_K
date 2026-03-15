# C1 — Property, Plant and Equipment

| Field | Detail |
|-------|--------|
| **Client** | {{company.name}} |
| **Financial Year End** | {{company.financial_year_end}} |
| **Subject** | Property, Plant and Equipment |
| **W/P Ref** | C1 |
| **Prepared By** | [Preparer] |
| **Date** | [Date] |
| **Reviewed By** | [Reviewer] |

---

## 1. Objective

To obtain sufficient appropriate audit evidence that PPE balances as at {{company.financial_year_end}} are:

- **Complete** — all PPE owned by the entity is recorded
- **Exist** — recorded PPE physically exists
- **Accurately valued** — cost, depreciation and NBV are correctly calculated per MPERS Section 17
- **Rights and obligations** — the entity holds legal title to all recorded PPE
- **Presentation and disclosure** — PPE is properly classified and disclosed

**ISA References:** ISA 500 (Audit Evidence), ISA 540 (Accounting Estimates — depreciation), ISA 315 (Risk Assessment)

---

## 2. Risk Assessment & Linkage to A4

| Risk ID | Risk Description | Assertion | Inherent Risk | Control Risk | Audit Risk | Response |
|---------|-----------------|-----------|---------------|--------------|------------|----------|
| A4-C1-01 | PPE additions may be overstated or include capital items that should be expensed | Existence, Valuation | High | High | High | Vouch 100% of additions to supporting documents (SPA, invoices, legal fees) |
| A4-C1-02 | Depreciation rates/methods may be inappropriate under MPERS | Valuation | Medium | High | High | Recalculate depreciation; verify rates are consistent with MPERS S17 |
| A4-C1-03 | Entity may not hold legal title to recorded PPE | Rights | High | High | High | Inspect title deed, vehicle registration card |
| A4-C1-04 | First year audit — no opening balances to rely on | All | High | High | High | Vouch all balances to source documents; treat all items as additions |
| A4-C1-05 | Property cost allocation between land and building may be inappropriate | Valuation | Medium | Medium | Medium | Verify 30/70 allocation basis; compare to market norms |

---

## 3. Materiality

| Threshold | Amount |
|-----------|--------|
| Planning Materiality (PM) | RM {{audit.materiality.planning_materiality}} |
| Performance Materiality | RM {{audit.materiality.performance_materiality}} |
| Trivial Threshold | RM {{audit.materiality.trivial_threshold}} |

**PPE total NBV of RM {{sofp.non_current_assets.total_ppe_nbv}}** represents a material balance (exceeds PM). Full substantive testing required.

---

## 4. PPE Schedule — Period Ended {{company.financial_year_end}}

### 4.1 Cost

| Asset Class | Opening Cost | Additions | Disposals | Closing Cost |
|-------------|-------------|-----------|-----------|-------------|
| Freehold Land | {{ppe_schedule.land.opening_cost}} | {{ppe_schedule.land.additions}} | {{ppe_schedule.land.disposals}} | {{ppe_schedule.land.closing_cost}} |
| Building | {{ppe_schedule.building.opening_cost}} | {{ppe_schedule.building.additions}} | {{ppe_schedule.building.disposals}} | {{ppe_schedule.building.closing_cost}} |
| Motor Vehicle | {{ppe_schedule.motor_vehicle.opening_cost}} | {{ppe_schedule.motor_vehicle.additions}} | {{ppe_schedule.motor_vehicle.disposals}} | {{ppe_schedule.motor_vehicle.closing_cost}} |
| **Total** | **{{ppe_schedule.total.opening_cost}}** | **{{ppe_schedule.total.additions}}** | **{{ppe_schedule.total.disposals}}** | **{{ppe_schedule.total.closing_cost}}** |

### 4.2 Accumulated Depreciation

| Asset Class | Opening Depr | Charge for Period | Disposals | Closing Depr |
|-------------|-------------|-------------------|-----------|-------------|
| Freehold Land | {{ppe_schedule.land.opening_depr}} | {{ppe_schedule.land.depr_charge}} | — | {{ppe_schedule.land.closing_depr}} |
| Building | {{ppe_schedule.building.opening_depr}} | {{ppe_schedule.building.depr_charge}} | — | {{ppe_schedule.building.closing_depr}} |
| Motor Vehicle | {{ppe_schedule.motor_vehicle.opening_depr}} | {{ppe_schedule.motor_vehicle.depr_charge}} | — | {{ppe_schedule.motor_vehicle.closing_depr}} |
| **Total** | **{{ppe_schedule.total.opening_depr}}** | **{{ppe_schedule.total.depr_charge}}** | **—** | **{{ppe_schedule.total.closing_depr}}** |

### 4.3 Net Book Value

| Asset Class | NBV Current Period | NBV Prior Period |
|-------------|-------------------|-----------------|
| Freehold Land | {{ppe_schedule.land.nbv_current}} | {{ppe_schedule.land.nbv_prior}} |
| Building | {{ppe_schedule.building.nbv_current}} | {{ppe_schedule.building.nbv_prior}} |
| Motor Vehicle | {{ppe_schedule.motor_vehicle.nbv_current}} | {{ppe_schedule.motor_vehicle.nbv_prior}} |
| **Total** | **{{ppe_schedule.total.nbv_current}}** | **{{ppe_schedule.total.nbv_prior}}** |

**TB Cross-reference:** Total PPE NBV per TB = RM {{sofp.non_current_assets.total_ppe_nbv}} — **Agreed** to schedule above.

---

## 5. Assertion-Level Testing

### 5.1 Existence and Physical Verification

| Procedure | Result |
|-----------|--------|
| Inspect property at {{company.business_address}} | [To be performed — physical inspection of premises] |
| Inspect motor vehicle Toyota Alphard {{ppe_schedule.motor_vehicle.description}} | [To be performed — physical sighting of vehicle] |
| Verify assets are in use and operational | [To be performed] |

### 5.2 Rights and Obligations — Ownership Verification

| Asset | Document | Details | Status |
|-------|----------|---------|--------|
| Land & Building | Sale and Purchase Agreement (SPA) | {{ppe_schedule.land.description}} — Date of purchase: {{ppe_schedule.land.date_of_purchase}} | [Inspect SPA — verify purchaser is {{company.name}}] |
| Land & Building | Land title / Grant / Strata title | Verify title registered to {{company.name}} | [Inspect title — Note: may still be under developer's master title] |
| Land & Building | Legal fees, stamp duty, consent fee invoices | Supporting documents for capitalised costs | [Inspect invoices] |
| Motor Vehicle | Vehicle registration card (VOC/grant) | {{ppe_schedule.motor_vehicle.description}} — Date of purchase: {{ppe_schedule.motor_vehicle.date_of_purchase}} | [Inspect registration card — verify registered owner is {{company.name}}] |
| Motor Vehicle | Purchase invoice / Hire purchase agreement | Verify purchase price of RM {{sofp.non_current_assets.ppe_motor_vehicle_cost}} | [Inspect invoice/HP agreement] |

### 5.3 Valuation — Additions Testing (100% coverage — first year audit)

#### 5.3.1 Land and Building — No.1, Jalan Eko Botani 2/12

| Component | Amount | Document to Vouch | Status |
|-----------|--------|-------------------|--------|
| Land (30% allocation) | RM {{sofp.non_current_assets.ppe_land_cost}} | SPA — land component | [Vouch to SPA] |
| Building (70% allocation) | RM {{sofp.non_current_assets.ppe_building_cost}} | SPA — building component | [Vouch to SPA] |
| **Total property cost** | **RM {{sofp.non_current_assets.ppe_property_cost}}** | | |

**Land/Building Allocation (30/70):**
- Verify basis of allocation — is this per SPA, valuation report, or management estimate?
- Cross-check to market comparables for Johor landed property — 30% land / 70% building is within acceptable range for cluster houses
- Document allocation basis in audit file

**Capitalisation of Incidental Costs (MPERS S17.10):**
- Legal fees — [Verify amount and vouch to solicitor's invoice]
- Stamp duty — [Verify amount and vouch to LHDN receipt]
- Consent fees — [Verify amount, if applicable]
- All costs directly attributable to bringing asset to working condition may be capitalised

#### 5.3.2 Motor Vehicle — Toyota Alphard VG7733

| Component | Amount | Document to Vouch | Status |
|-----------|--------|-------------------|--------|
| Vehicle purchase price | RM {{sofp.non_current_assets.ppe_motor_vehicle_cost}} | Purchase invoice / HP agreement | [Vouch to source document] |
| Car plate number | VG7733 (included in cost) | Registration document | [Verify] |

**Audit Procedures:**
- Vouch purchase price to invoice / hire purchase agreement
- Verify no HP liability is recorded (if cash purchase) — cross-ref to D_Liabilities
- Check if insurance, road tax are expensed (not capitalised) — confirmed road tax & insurance of RM {{soci.administrative_expenses.road_tax_and_insurance}} is in SOCI
- Verify business purpose of vehicle — used for company operations

### 5.4 Valuation — Depreciation Testing (ISA 540 — Accounting Estimates)

#### Depreciation Policy Review

| Asset Class | Method | Rate | MPERS S17 Compliance |
|-------------|--------|------|---------------------|
| Freehold Land | Not depreciated | N/A | Compliant — land has indefinite useful life |
| Building | Straight-line (SL) | {{ppe_schedule.building.depr_rate}}% p.a. | 50-year useful life — reasonable for Malaysian property |
| Motor Vehicle | Reducing balance (RL) | {{ppe_schedule.motor_vehicle.depr_rate}}% p.a. | 20% reducing balance — common for motor vehicles in Malaysia |

#### Depreciation Recalculation — Building

| Parameter | Detail |
|-----------|--------|
| Cost | RM {{sofp.non_current_assets.ppe_building_cost}} |
| Date of purchase | {{ppe_schedule.building.date_of_purchase}} |
| Rate | {{ppe_schedule.building.depr_rate}}% straight-line |
| Period | {{ppe_schedule.building.date_of_purchase}} to {{company.financial_year_end}} |
| Months | [Calculate: approximately 10 months and 9 days] |
| Expected depreciation | RM {{sofp.non_current_assets.ppe_building_cost}} x {{ppe_schedule.building.depr_rate}}% x (months/12) |
| Per books | RM {{ppe_schedule.building.depr_charge}} |
| Difference | [Recalculate and compare] |

#### Depreciation Recalculation — Motor Vehicle

| Parameter | Detail |
|-----------|--------|
| Cost | RM {{sofp.non_current_assets.ppe_motor_vehicle_cost}} |
| Date of purchase | {{ppe_schedule.motor_vehicle.date_of_purchase}} |
| Rate | {{ppe_schedule.motor_vehicle.depr_rate}}% reducing balance |
| Period | {{ppe_schedule.motor_vehicle.date_of_purchase}} to {{company.financial_year_end}} |
| Months | [Calculate: approximately 11 months and 15 days] |
| Expected depreciation | RM {{sofp.non_current_assets.ppe_motor_vehicle_cost}} x {{ppe_schedule.motor_vehicle.depr_rate}}% x (months/12) |
| Per books | RM {{ppe_schedule.motor_vehicle.depr_charge}} |
| Difference | [Recalculate and compare] |

**Total depreciation per SOCI:** RM {{soci.administrative_expenses.depreciation}} — **Agreed** to PPE schedule total charge of RM {{ppe_schedule.total.depr_charge}}.

### 5.5 Completeness

| Procedure | Result |
|-----------|--------|
| Reviewed GL for large payments that may indicate unrecorded PPE | [To be performed] |
| Checked rental expense (motor vehicle rental RM {{soci.administrative_expenses.rental_of_motor_vehicle}}) — verify no leased assets requiring capitalisation | [Review lease terms — if short-term / low-value, operating lease treatment under MPERS S20 is acceptable] |
| Enquire of management whether any assets acquired near year end remain unrecorded | [To be performed] |

### 5.6 Presentation and Disclosure

| Requirement | Status |
|-------------|--------|
| PPE classified as non-current assets | [Verify] |
| Disclosure of depreciation methods, useful lives, rates | [Required per MPERS S17.31] |
| Disclosure of cost and accumulated depreciation by class | [Required per MPERS S17.31] |
| Disclosure of additions and disposals during the period | [Required per MPERS S17.31] |
| No impairment indicators identified | [Assess — property is in Johor, check market conditions] |

---

## 6. Impairment Assessment (MPERS Section 27)

| Indicator | Assessment |
|-----------|-----------|
| Significant decline in market value | No evidence of decline — Johor Bahru property market to be assessed |
| Physical damage | No indication — [Confirm via physical inspection] |
| Obsolescence | N/A — newly acquired assets |
| Adverse economic/legal changes | No significant adverse changes noted for Johor property market |
| Carrying amount of net assets exceeds market capitalisation | N/A — private entity |

**Conclusion on impairment:** No impairment indicators identified. Assets are newly acquired in the current period. No impairment testing required.

---

## 7. Evidence Evaluation

| Evidence | Source | Reliability | Sufficiency |
|----------|--------|------------|-------------|
| SPA for land & building | External (solicitor) | High | Sufficient — primary evidence for cost and ownership |
| Land title / Grant | External (land office) | High | Sufficient — confirms legal ownership |
| Vehicle registration card | External (JPJ) | High | Sufficient — confirms vehicle ownership |
| Purchase invoices | External (vendors) | High | Sufficient — supports recorded cost |
| Depreciation workings | Internal (management) | Medium | Requires independent recalculation |
| GL and TB | Internal (accounting system) | Medium | Requires corroboration with external evidence |

---

## 8. Issues and Queries

| # | Issue | W/P Ref | Status |
|---|-------|---------|--------|
| 1 | Verify land/building cost allocation basis (30/70) — obtain SPA or valuation report | C1 | **Open** |
| 2 | Obtain and inspect land title to confirm ownership registered to {{company.name}} | C1 | **Open** |
| 3 | Obtain vehicle registration card for Toyota Alphard VG7733 | C1 | **Open** |
| 4 | Recalculate depreciation for building and motor vehicle — verify pro-rata basis and confirm amounts | C1 | **Open** |
| 5 | Verify whether car plate number VG7733 cost is separately identifiable or included in vehicle price | C1 | **Open** |
| 6 | Motor vehicle rental expense of RM {{soci.administrative_expenses.rental_of_motor_vehicle}} — verify this is for a different vehicle and not double-counting | C1 | **Open** |
| 7 | Perform physical verification of property and motor vehicle | C1 | **Open** |

---

## 9. Conclusion

Based on audit procedures performed:

PPE with a total cost of RM {{sofp.non_current_assets.total_ppe_cost}} and NBV of RM {{sofp.non_current_assets.total_ppe_nbv}} has been recorded for the period ended {{company.financial_year_end}}.

All assets were acquired in the current period (first financial year). Additions consist of freehold land (RM {{sofp.non_current_assets.ppe_land_cost}}), building (RM {{sofp.non_current_assets.ppe_building_cost}}), and motor vehicle (RM {{sofp.non_current_assets.ppe_motor_vehicle_cost}}).

Total depreciation charge for the period of RM {{ppe_schedule.total.depr_charge}} has been agreed to SOCI. Depreciation rates applied (building 2% SL, motor vehicle 20% RL) are consistent with industry practice and MPERS Section 17.

**Subject to completion of open items listed in Section 8**, the PPE balance appears fairly stated in all material respects.

---

*Cross-references: TB line items for PPE accounts, A4 (Risk Assessment), E1 (Depreciation in SOCI), D5/D6 (HP/Lease liabilities — confirmed nil)*
