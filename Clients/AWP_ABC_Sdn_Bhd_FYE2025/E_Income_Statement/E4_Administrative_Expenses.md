---
ref: E4
title: Administrative Expenses
section: E_Income_Statement
---

# {{company.name}}
## Year End: {{company.financial_year_end}}
## Working Paper: E4 - Administrative Expenses

| Field | Detail |
|-------|--------|
| **Prepared by** | {{audit.preparer}} |
| **Date** | {{current_date}} |
| **Reviewed by** | {{audit.reviewer}} |
| **Review Date** | |

---

## 1. Objective

To obtain sufficient appropriate audit evidence that administrative expenses of {{soci.administrative_expenses|rm}} are:
- Complete, accurate, and relate to the reporting period (MPERS Section 2 — accrual basis)
- Properly classified, supported, and authorised
- Tested using the most appropriate substantive procedure for each expense category

---

## 2. Risk Response — A4 to Procedures Mapping (ISA 330.6–7)

**Purpose:** Document how each substantive procedure responds to the assessed risk at the assertion level per A4 Risk Assessment.

| Assertion | RMM per A4 | Risk Driver | Planned Response | Nature / Timing / Extent | Procedure Ref |
|-----------|-----------|-------------|------------------|--------------------------|---------------|
| **Occurrence** | Moderate | "May include personal expenditure of director" — fraud-adjacent (ISA 240) | Test of details: vouch to invoice + assess business purpose; SARP for fixed rentals | Nature: vouching to external source docs + business purpose assessment. Timing: year-end. Extent: 100% of items above trivial | [E4.2](#awp:E4.2) Steps 1–2, 6A; [E4.1](#awp:E4.1) SARP |
| **Completeness** | Moderate | "Proposed accruals" — maiden year, cut-off risk at period end | Search for unrecorded liabilities: review post-YE payments + bank statements for unrecorded accruals; SARP completeness check on contracted rentals | Nature: post-YE payment review + rental period completeness. Timing: post year-end. Extent: all post-YE payments > trivial | [E4.1](#awp:E4.1) SARP — period completeness; Section 7 (completeness procedures) |
| **Accuracy** | Low | N/A | SARP recalculation (rentals); depreciation recalculation (→ C1); invoice matching (vouched items) | Nature: recalculation + agreement. Timing: year-end. Extent: analytical | [E4.1](#awp:E4.1) SARP; C1; [E4.2](#awp:E4.2) Step 3 |
| **Cut-off** | Moderate | "Maiden year period allocation" — first FYE, risk of expenses in wrong period | Review transactions near year-end for proper period allocation; verify SARP rental months against FYE period; check multi-month invoices | Nature: cut-off testing. Timing: around year-end. Extent: items near YE boundary | [E4.1](#awp:E4.1) SARP period; [E4.2](#awp:E4.2) Step 4 |
| **Classification** | Moderate | Expense vs capital distinction (design fee, agent fee — MPERS Section 17) | Assess each material expense for correct classification; evaluate design/agent fees for potential capitalisation | Nature: classification assessment. Timing: year-end. Extent: all items > trivial | [E4.2](#awp:E4.2) Step 5 |
| **Presentation** | Low | N/A | Verify RPT disclosure; check penalty charges for governance disclosure | Nature: disclosure review. Timing: year-end. Extent: analytical | [E4.2](#awp:E4.2) Step 6 |

---

## 3. Lead Schedule

| # | Expense Category | GL Code | Amount (RM) | % of Total | vs Trivial ({{audit.materiality.trivial_threshold|rm}}) | Testing Approach |
|---|-----------------|---------|-------------|------------|------------|------------------|
| 1 | Depreciation of fixed assets | 9D1-0000 | {{soci.expenses_detail.depreciation|rm}} | 46.9% | Exceeds PM | Recalculation (→ C1) |
| 2 | Secretarial fee | 9S2-0000 | {{soci.expenses_detail.secretarial_fee|rm}} | 12.8% | > Trivial | 100% Examination (→ [E4.2](#awp:E4.2)) |
| 3 | Agent fee | 9A4-0000 | {{soci.expenses_detail.agent_fee|rm}} | 12.6% | > Trivial | 100% Examination (→ [E4.2](#awp:E4.2)) |
| 4 | Hostel rental | 9H1-0000 | {{soci.expenses_detail.hostel_rental|rm}} | 6.0% | > Trivial | SARP (→ [E4.1](#awp:E4.1)) |
| 5 | Road tax & insurance | 9R3-0000 | {{soci.expenses_detail.road_tax_insurance|rm}} | 5.1% | > Trivial | 100% Examination (→ [E4.2](#awp:E4.2)) |
| 6 | Design fee | 9D2-0000 | {{soci.expenses_detail.design_fee|rm}} | 4.6% | > Trivial | 100% Examination (→ [E4.2](#awp:E4.2)) |
| 7 | Rental of motor vehicle | 9R2-0000 | {{soci.expenses_detail.rental_motor_vehicle|rm}} | 3.2% | > Trivial | SARP (→ [E4.1](#awp:E4.1)) |
| 8 | General expenses | 9G1-0000 | {{soci.expenses_detail.general_expenses|rm}} | 2.8% | > Trivial | 100% Examination (→ [E4.2](#awp:E4.2)) |
| 9 | Subscription fee | 9S3-0000 | {{soci.expenses_detail.subscription_fee|rm}} | 2.1% | > Trivial | 100% Examination (→ [E4.2](#awp:E4.2)) |
| 10 | Upkeep of motor vehicle | 9U1-0000 | {{soci.expenses_detail.upkeep_motor_vehicle|rm}} | 1.3% | < Trivial | Analytical scan |
| 11 | Maintenance & sinking fund | 9M1-0000 | {{soci.expenses_detail.maintenance_sinking_fund|rm}} | 1.0% | < Trivial | Analytical scan |
| 12 | Quit rent & assessment | 9Q1-0000 | {{soci.expenses_detail.quit_rent_assessment|rm}} | 0.6% | < Trivial | Analytical scan |
| 13 | Tax fee | 9T3-0000 | {{soci.expenses_detail.tax_fee|rm}} | 0.4% | < Trivial | Analytical scan |
| 14 | Telephone & internet | 9T2-0000 | {{soci.expenses_detail.telephone_internet|rm}} | 0.4% | < Trivial | Analytical scan |
| 15 | Legal & professional fees | 9L2-0000 | {{soci.expenses_detail.legal_professional_fees|rm}} | 0.1% | < Trivial | Analytical scan |
| 16 | Bank charges | 9B1-0000 | {{soci.expenses_detail.bank_charges|rm}} | 0.1% | < Trivial | Analytical scan |
| 17 | Water & electricity | 9W1-0000 | {{soci.expenses_detail.water_electricity|rm}} | 0.0% | < Trivial | Analytical scan |
| 18 | Penalty charges | 9P3-0000 | {{soci.expenses_detail.penalty_charges|rm}} | 0.0% | < Trivial | Analytical scan |
| | **Total Administrative Expenses** | | **{{soci.administrative_expenses|rm}}** | **100%** | | |

---

## 4. Population Analysis & Testing Strategy

**Purpose:** Allocate the entire population of administrative expenses to the most appropriate substantive testing approach, ensuring 100% coverage with no gaps or overlaps (ISA 330.18).

| | Testing Approach | Amount (RM) | % of Population | ISA Ref | Working Paper |
|---|-----------------|-------------|-----------------|---------|---------------|
| A | **Recalculation** — Depreciation (cross-ref → [C1](#awp:C1)) | {{soci.expenses_detail.depreciation|rm}} | 46.9% | ISA 330.A4 | C1 |
| B | **SARP** — Fixed rental expenses | {{soci.expenses_detail.sarp_total|rm}} | 9.1% | ISA 520 | [E4.1](#awp:E4.1) |
| C | **100% Examination** — Items above trivial | {{soci.expenses_detail.vouching_population|rm}} | 40.1% | ISA 500 | [E4.2](#awp:E4.2) |
| D | **Below Trivial** — Analytical scan only (Section 5) | {{soci.expenses_detail.below_trivial_total|rm}} | 3.9% | ISA 320.A13 | Section 5 below |
| | **Total** | **{{soci.administrative_expenses|rm}}** | **100%** | | |

**Rationale for approach allocation:**
- **(A) Depreciation** — Recalculation is the most convincing evidence for computational items (ISA 500.A2). Tested independently at C1 PPE working paper; result cross-referenced here.
- **(B) SARP** — Fixed monthly rentals have predictable, contractually-determined amounts. Independent auditor expectation from agreement terms provides highly precise analytical evidence (ISA 520.A5). Full procedures documented at [E4.1](#awp:E4.1).
- **(C) 100% Examination** — Non-recurring, varied-amount expenses above trivial threshold. Population consists of a small number of discrete, identifiable transactions. As the entire population above trivial is examined, this is 100% examination per ISA 500, not sampling per ISA 530. Full procedures documented at [E4.2](#awp:E4.2).
- **(D) Below Trivial** — Individually and in aggregate ({{soci.expenses_detail.below_trivial_total|rm}}) these items are below performance materiality. High-level analytical scan for reasonableness is sufficient (ISA 320.A13).

---

## 5. Items Below Trivial Threshold (< {{audit.materiality.trivial_threshold|rm}})

**Approach:** Items individually below the trivial threshold of {{audit.materiality.trivial_threshold|rm}} are not subject to detailed testing. A high-level analytical scan is performed to identify any unusual items or unexpected patterns (ISA 320.A13).

| # | Expense Category | GL Code | Amount (RM) | Analytical Observation | Unusual? |
|---|-----------------|---------|-------------|----------------------|----------|
| 1 | Upkeep of motor vehicle | 9U1-0000 | {{soci.expenses_detail.upkeep_motor_vehicle|rm}} | Consistent with vehicle maintenance for property viewing | No |
| 2 | Maintenance & sinking fund | 9M1-0000 | {{soci.expenses_detail.maintenance_sinking_fund|rm}} | Relates to Eko Botanic property; consistent with strata charges | No |
| 3 | Quit rent & assessment | 9Q1-0000 | {{soci.expenses_detail.quit_rent_assessment|rm}} | Property-related; consistent with land office charges | No |
| 4 | Tax fee | 9T3-0000 | {{soci.expenses_detail.tax_fee|rm}} | Tax compliance fee; reasonable for maiden year filing | No |
| 5 | Telephone & internet | 9T2-0000 | {{soci.expenses_detail.telephone_internet|rm}} | Minimal usage; consistent with investment holding entity | No |
| 6 | Legal & professional fees | 9L2-0000 | {{soci.expenses_detail.legal_professional_fees|rm}} | Minor legal costs | No |
| 7 | Bank charges | 9B1-0000 | {{soci.expenses_detail.bank_charges|rm}} | Standard bank service charges | No |
| 8 | Water & electricity | 9W1-0000 | {{soci.expenses_detail.water_electricity|rm}} | Minimal; consistent with property holding | No |
| 9 | Penalty charges | 9P3-0000 | {{soci.expenses_detail.penalty_charges|rm}} | Immaterial late payment charge; no systemic issue | No |
| | **Total below trivial** | | **{{soci.expenses_detail.below_trivial_total|rm}}** | | |

**Conclusion:** No unusual items identified. Aggregate of {{soci.expenses_detail.below_trivial_total|rm}} is below performance materiality of {{audit.materiality.performance_materiality|rm}}. No further testing required.

---

## 6. Assertion-Level Testing Summary

| Assertion | RMM (A4) | Risk Driver | How Addressed | Procedure Ref | Evidence | Conclusion |
|-----------|----------|-------------|--------------|---------------|----------|------------|
| **Occurrence** | Moderate | Director personal expenditure risk (ISA 240) | Vouching GL → invoice ([E4.2](#awp:E4.2)); SARP rental → tenancy ([E4.1](#awp:E4.1)); **Business purpose assessment** for each item (Step 6A) | [E4.2](#awp:E4.2) Steps 1–2, 6A; [E4.1](#awp:E4.1) 3.1–3.2 | Invoices, agreements, bank statements, business purpose documentation | Pending |
| **Completeness** | Moderate | Proposed accruals; maiden year | Search for unrecorded liabilities; **May 2025 hostel rental accrual** identified (RM 1,400 — see [E4.1](#awp:E4.1) 3.1); SARP period completeness check | [E4.1](#awp:E4.1) 3.1; post-YE review | Post-YE payments, tenancy agreements, accrual schedule | Pending |
| **Accuracy** | Low | N/A | SARP recalculation for rentals ([E4.1](#awp:E4.1)); depreciation recalculation (→ C1); invoice amount matching ([E4.2](#awp:E4.2)) | [E4.2](#awp:E4.2) Step 3; [E4.1](#awp:E4.1); C1 | Recalculations, invoice matching | Pending |
| **Cut-off** | Moderate | Maiden year period allocation | Review transactions near year-end; verify SARP rental months against FYE period; check multi-month invoices | [E4.2](#awp:E4.2) Step 4; [E4.1](#awp:E4.1) period | Post-YE bank statements, invoices | Pending |
| **Classification** | Moderate | Expense vs capital distinction | Review each material expense for correct classification; assess design fee and agent fee for capitalisation (MPERS Section 17) | [E4.2](#awp:E4.2) Step 5 | Nature of expense analysis | Pending |
| **Presentation** | Low | N/A | Verify RPT disclosure (MPERS Section 33); check penalty charges for governance disclosure | [E4.2](#awp:E4.2) Step 6; RPT cross-ref D8/C8 | FS notes, RPT schedule | Pending |

---

## 7. Conclusion

Based on procedures performed:

| Testing Approach | Coverage (RM) | % | Status | Working Paper |
|-----------------|--------------|---|--------|---------------|
| Recalculation — Depreciation (→ C1) | {{soci.expenses_detail.depreciation|rm}} | 46.9% | Cross-ref C1 | [C1](#awp:C1) |
| SARP — Fixed rentals | {{soci.expenses_detail.sarp_total|rm}} | 9.1% | Satisfactory | [E4.1](#awp:E4.1) |
| 100% Examination — Items above trivial | {{soci.expenses_detail.vouching_population|rm}} | 40.1% | Pending | [E4.2](#awp:E4.2) |
| Below Trivial — Analytical scan (Section 5) | {{soci.expenses_detail.below_trivial_total|rm}} | 3.9% | No issues | Section 5 above |
| **Total** | **{{soci.administrative_expenses|rm}}** | **100%** | | |

**Outstanding matters:**
1. Vouching of 11 individually identifiable items in [E4.2](#awp:E4.2) — pending
2. Item #4 (secretarial charges RM 4,185) — client query for itemised breakdown pending (→ H2)
3. May 2025 hostel rental accrual of RM 1,400 — client confirmation pending (→ H2); if confirmed, propose accrual (→ D8)

Administrative expenses are fairly stated, subject to resolution of the above outstanding matters.

***

| **Prepared by** | **Reviewed by** |
|-----------------|-----------------|
| {{audit.preparer}} | {{audit.reviewer}} |
| Date: {{current_date}} | Date: |

<!-- SIGNOFF:{"preparer":{"name":"CWK","date":"2026-03-17"},"reviews":[]} -->
