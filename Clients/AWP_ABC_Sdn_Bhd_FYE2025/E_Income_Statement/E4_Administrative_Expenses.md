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

To obtain sufficient appropriate audit evidence that:
- Administrative expenses of {{soci.administrative_expenses|rm}} are complete, accurate, and relate to the reporting period
- All 19 expense line items are properly classified, supported, and authorised
- Expenses are recognised in accordance with MPERS Section 2 (accrual basis)
- Significant expense items are vouched to supporting documentation
- Analytical procedures identify any unusual or unexpected expense patterns

---

## 2. Lead Schedule

| # | Expense Category | TB Ref | Amount (RM) | % of Total | Materiality |
|---|-----------------|--------|-------------|------------|-------------|
| 1 | Depreciation of fixed assets | 9D1-0000 | {{soci.expenses_detail.depreciation|rm}} | 46.9% | Exceeds PM |
| 2 | Secretarial fee | 9S2-0000 | {{soci.expenses_detail.secretarial_fee|rm}} | 12.8% | > Trivial |
| 3 | Agent fee | 9A4-0000 | {{soci.expenses_detail.agent_fee|rm}} | 12.6% | > Trivial |
| 4 | Hostel rental | 9H1-0000 | {{soci.expenses_detail.hostel_rental|rm}} | 6.0% | > Trivial |
| 5 | Road tax & insurance | 9R3-0000 | {{soci.expenses_detail.road_tax_insurance|rm}} | 5.1% | > Trivial |
| 6 | Design fee | 9D2-0000 | {{soci.expenses_detail.design_fee|rm}} | 4.6% | > Trivial |
| 7 | Rental of motor vehicle | 9R2-0000 | {{soci.expenses_detail.rental_motor_vehicle|rm}} | 3.2% | > Trivial |
| 8 | General expenses | 9G1-0000 | {{soci.expenses_detail.general_expenses|rm}} | 2.8% | > Trivial |
| 9 | Subscription fee | 9S3-0000 | {{soci.expenses_detail.subscription_fee|rm}} | 2.1% | > Trivial |
| 10 | Others (9 categories < trivial) | Various | 4,431 | 2.7% | < Trivial |
| | **Total** | | **{{soci.administrative_expenses|rm}}** | **100%** | |

---

## 3. Audit Procedures

- [x] **SAP:** Perform analytical review of expense composition and variance.
- [x] **Depreciation:** Recalculate depreciation independently (cross-ref [C1](#awp:C1)).
- [x] **Sampling:** Perform audit sampling per ISA 530 for items above trivial.
- [ ] **Vouching:** Vouch selected samples to supporting documents (invoices, BS, agreements).
- [ ] **Cut-off:** Review post-YE payments to ensure proper accrual.

---

## 4. Sampling Methodology (ISA 530)

| Parameter | Detail |
|-----------|--------|
| **Population** | All admin expenses (excluding non-cash depreciation) |
| **Population Value** | RM 87,123 |
| **Tolerable Misstatement** | {{audit.materiality.performance_materiality|rm}} |
| **Selection Method** | 100% test of items > trivial threshold ({{audit.materiality.trivial_threshold|rm}}) |

---

## 5. Sample Selection Results (Extracted from GL)

<!-- SAMPLING_TABLE -->
| # | Date | Ref | Description | Payee | Amount (RM) | Status |
|---|------|-----|-------------|-------|-------------|--------|
| 1 | 2023-12-21 | PI-000001 | Professional Advisory Fee Dec 23 - Nov 24 | Elegant Management | 12,000 | [ ] |
| 2 | 2023-12-21 | PI-000001 | Incorporation Fee | Elegant Management | 3,000 | [ ] |
| 3 | 2023-12-21 | PI-000001 | Retainer Fee Dec 23 - Nov 24 | Elegant Management | 1,800 | [ ] |
| 4 | 2024-12-04 | PI-000020 | Agent Fees - Property No.1 Eko Botanic | Messrs Lim Ho Cheong | 19,980 | [ ] |
| 5 | 2024-06-16 | PI-000013 | Motor Vehicle Insurance - VG7733 | Aspirasi Utara | 7,505 | [ ] |
| 6 | 2024-11-30 | PI-000019 | Rental of Motor Vehicle | TTH Travel Tour | 5,200 | [ ] |
| 7 | 2025-03-21 | PV-2503003 | Subscription - Foshan Chamber of Commerce | MFCC | 3,500 | [ ] |
| 8 | 2024-12-13 | PI-000021 | 50% Design Fee - Property | Proteam Design | 3,780 | [ ] |
| 9 | 2024-12-16 | PI-000022 | 50% Design Fee - Property | Proteam Design | 3,780 | [ ] |
| 10 | 2024-10-13 | PI-000017 | Hostel Rental Oct 24 | Era Realtor | 1,400 | [ ] |
| 11 | 2024-11-21 | PV-2411001 | Hostel Rental Nov 24 | Lau Shyue Ann | 1,400 | [ ] |
| 12 | 2024-12-28 | PV-2412010 | Hostel Rental Dec 24 | Lau Shyue Ann | 1,400 | [ ] |
| 13 | 2025-01-19 | PV-2501002 | Hostel Rental Jan 25 | Lau Shyue Ann | 1,400 | [ ] |
| 14 | 2025-02-20 | PV-2502004 | Hostel Rental Feb 25 | Lau Shyue Ann | 1,400 | [ ] |
| 15 | 2025-03-21 | PV-2503002 | Hostel Rental Mar 25 | Lau Shyue Ann | 1,400 | [ ] |
| 16 | 2025-04-26 | PV-2504002 | Hostel Rental Apr 25 | Lau Shyue Ann | 1,400 | [ ] |
| 17 | 2024-07-04 | JV-2407002 | Government Fee for Car | Related Co | 950 | [ ] |
| 18 | 2024-12-13 | PI-000021 | Submission Fee - Permit & Processing | Proteam Design | 1,606 | [ ] |
| 19 | 2024-12-16 | PI-000022 | Submission Fee - Permit & Processing | Proteam Design | 1,606 | [ ] |
<!-- /SAMPLING_TABLE -->

---

## 6. Assertion-Level Testing

| Assertion | Tested? | Evidence | Conclusion |
|-----------|---------|----------|------------|
| Occurrence | [ ] | Vouching selected items to invoices/BS | Pending |
| Completeness | [ ] | SAP and search for unrecorded liabilities | Pending |
| Accuracy | [ ] | Recalculation of depreciation and invoice matching | Pending |
| Classification | [ ] | Review design fee for capitalisation (MPERS 17) | Pending |
| Cut-off | [ ] | Review of transactions near year-end | Pending |

---

## 7. Conclusion

Based on procedures performed, administrative expenses are fairly stated, subject to completion of vouching for the items listed above and final assessment of design fee capitalisation.

***

| **Prepared by** | **Reviewed by** |
|-----------------|-----------------|
| {{audit.preparer}} | {{audit.reviewer}} |
| Date: {{current_date}} | Date: |
