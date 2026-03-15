# C4 — Deposits and Prepayments

| Field | Detail |
|-------|--------|
| **Client** | {{company.name}} |
| **Financial Year End** | {{company.financial_year_end}} |
| **Subject** | Deposits and Prepayments |
| **W/P Ref** | C4 |
| **Prepared By** | [Preparer] |
| **Date** | [Date] |
| **Reviewed By** | [Reviewer] |

---

## 1. Objective

To obtain sufficient appropriate audit evidence that deposits and prepayments as at {{company.financial_year_end}} are:

- **Exist** — recorded deposits and prepayments represent valid amounts paid in advance or held by third parties
- **Complete** — all deposits and prepayments are recorded
- **Accurately valued** — amounts are correctly stated and recoverable
- **Classification** — items are properly classified between current and non-current
- **Rights** — the entity has the right to recover deposits or benefit from prepayments

**ISA References:** ISA 500 (Audit Evidence), ISA 315 (Risk Assessment)

---

## 2. Risk Assessment & Linkage to A4

| Risk ID | Risk Description | Assertion | Inherent Risk | Control Risk | Audit Risk | Response |
|---------|-----------------|-----------|---------------|--------------|------------|----------|
| A4-C4-01 | Deposits may not be recoverable or refundable | Valuation | Low | Medium | Medium | Verify nature and terms of each deposit; assess recoverability |
| A4-C4-02 | Prepayments may be incorrectly calculated or relate to expired periods | Valuation | Low | Medium | Medium | Recalculate prepayment balances based on underlying contracts |
| A4-C4-03 | Items may be misclassified between current and non-current | Classification | Low | Medium | Low | Review nature of each deposit — refundable deposits are non-current |

---

## 3. Materiality Assessment

| Threshold | Amount |
|-----------|--------|
| Planning Materiality (PM) | RM {{audit.materiality.planning_materiality}} |
| Performance Materiality | RM {{audit.materiality.performance_materiality}} |
| Trivial Threshold | RM {{audit.materiality.trivial_threshold}} |

**Total deposits and prepayments of RM {{sofp.current_assets.deposits_and_prepayments}}** is below PM. However, individual items tested for proper classification and recoverability.

---

## 4. Schedule of Deposits and Prepayments

### 4.1 Deposits

| # | Description | Amount (RM) | Classification | Recoverability |
|---|-------------|-------------|----------------|----------------|
| 1 | Elegant professional fee deposit | {{deposits_prepayments.deposits.elegant_professional_fee}} | Non-current | [Assess — nature of deposit, refundable?] |
| 2 | Security deposit — renovation | {{deposits_prepayments.deposits.security_deposit_renovation}} | Non-current | [Assess — refundable on completion of tenancy/project] |
| 3 | Deposit — water meter | {{deposits_prepayments.deposits.deposit_water_meter}} | Non-current | [Refundable — utility deposit] |
| 4 | Security deposit — Block C hostel | {{deposits_prepayments.deposits.security_deposit_block_c}} | Non-current | [Assess — hostel rental deposit, refundable] |
| 5 | Utility deposit — Block C hostel | {{deposits_prepayments.deposits.utility_deposit_block_c}} | Non-current | [Assess — utility deposit, refundable] |
| | **Total Deposits** | **{{deposits_prepayments.deposits.total_deposits}}** | | |

### 4.2 Prepayments

| # | Description | Amount (RM) | Period Covered | Recalculated |
|---|-------------|-------------|----------------|-------------|
| 1 | Elegant retainer fee (prepaid portion) | {{deposits_prepayments.prepayments.elegant_retainer_fee}} | [Verify period — portion relating to post-31 May 2025] | [Recalculate] |
| 2 | Quit rent (Jun–Dec 2025 prepaid) | {{deposits_prepayments.prepayments.quit_rent_jun_dec}} | Jun–Dec 2025 (post year-end portion) | [Recalculate pro-rata] |
| 3 | Assessment tax (Jun 2025 prepaid) | {{deposits_prepayments.prepayments.assessment_tax_jun}} | Jun 2025 (post year-end portion) | [Recalculate pro-rata] |
| 4 | Eco maintenance & sinking fund (Jun 2025 prepaid) | {{deposits_prepayments.prepayments.eco_maintenance_jun}} | Jun 2025 (post year-end portion) | [Recalculate pro-rata] |
| | **Total Prepayments** | **{{deposits_prepayments.prepayments.total_prepayments}}** | | |

### 4.3 Summary

| Category | Amount (RM) |
|----------|-------------|
| Deposits | {{deposits_prepayments.deposits.total_deposits}} |
| Prepayments | {{deposits_prepayments.prepayments.total_prepayments}} |
| **Total** | **{{deposits_prepayments.total}}** |

**TB Cross-reference:** Total deposits & prepayments per TB = RM {{sofp.current_assets.deposits_and_prepayments}} — **Agreed** to schedule above.

---

## 5. Assertion-Level Testing

### 5.1 Existence

| Procedure | Result |
|-----------|--------|
| Vouch deposits to payment vouchers / bank statements | [To be performed] |
| Vouch prepayments to underlying invoices / agreements | [To be performed] |
| Obtain confirmation from deposit holders (if material) | Balance is below trivial — confirmation not required |

### 5.2 Valuation and Recoverability

| Item | Procedure | Result |
|------|-----------|--------|
| Elegant professional fee deposit (RM {{deposits_prepayments.deposits.elegant_professional_fee}}) | Verify agreement terms; assess if services are ongoing and deposit refundable | [To be performed] |
| Security deposit — renovation (RM {{deposits_prepayments.deposits.security_deposit_renovation}}) | Verify renovation contract; check if deposit refundable on completion | [To be performed] |
| Hostel deposits (RM {{deposits_prepayments.deposits.security_deposit_block_c}} + RM {{deposits_prepayments.deposits.utility_deposit_block_c}}) | Verify hostel rental agreement; relate to hostel rental expense of RM {{soci.administrative_expenses.hostel_rental}} | [To be performed] |
| Quit rent prepayment (RM {{deposits_prepayments.prepayments.quit_rent_jun_dec}}) | Recalculate based on annual quit rent assessment; verify relates to post-year-end period | [To be performed] |

### 5.3 Classification

| Assessment | Finding |
|-----------|---------|
| Deposits — refundable deposits expected to be held > 12 months | Should be classified as **non-current assets** |
| Prepayments — relate to June 2025 onwards (next 1–7 months) | Correctly classified as **current assets** |
| Current presentation in TB | All items shown under current assets — **deposits may require reclassification to non-current** |

**Classification Issue:** Refundable deposits (RM {{deposits_prepayments.deposits.total_deposits}}) may need reclassification to non-current assets if expected to be held beyond 12 months from year end. Assess each deposit's expected recovery/refund timeline.

### 5.4 Completeness

| Procedure | Result |
|-----------|--------|
| Review GL for advance payments near year end that may not be recorded as prepayments | [To be performed] |
| Review post-year-end invoices for services relating to pre-year-end period | [To be performed] |
| Enquire of management for any deposits paid not yet recorded | [To be performed] |

### 5.5 Presentation and Disclosure

| Requirement | Status |
|-------------|--------|
| Deposits and prepayments disclosed as separate line item under current assets | [Verify in draft FS] |
| Breakdown of deposits vs prepayments in notes | [Recommended for transparency] |
| Non-current deposits disclosed separately if reclassified | [Assess if reclassification needed] |

---

## 6. Evidence Evaluation

| Evidence | Source | Reliability | Sufficiency |
|----------|--------|------------|-------------|
| Payment vouchers / bank statements | Internal + External | Medium-High | Sufficient for existence |
| Rental agreements (hostel) | External | High | Supports deposit existence and terms |
| Quit rent / assessment notices | External (local authority) | High | Supports prepayment calculation |
| Professional fee agreements | External | High | Supports deposit nature and terms |
| GL detail listing | Internal | Medium | Requires corroboration |

---

## 7. Issues and Queries

| # | Issue | W/P Ref | Status |
|---|-------|---------|--------|
| 1 | Verify nature and refund terms for Elegant professional fee deposit (RM {{deposits_prepayments.deposits.elegant_professional_fee}}) — is this recoverable? | C4 | **Open** |
| 2 | Consider reclassification of refundable deposits (RM {{deposits_prepayments.deposits.total_deposits}}) to non-current assets | C4 | **Open** |
| 3 | Verify hostel rental deposits relate to Block C hostel — cross-reference to hostel rental expense | C4 | **Open** |
| 4 | Recalculate all prepayment balances based on underlying payment dates and coverage periods | C4 | **Open** |

---

## 8. Conclusion

Deposits and prepayments totalling RM {{deposits_prepayments.total}} have been recorded as at {{company.financial_year_end}}, comprising deposits of RM {{deposits_prepayments.deposits.total_deposits}} and prepayments of RM {{deposits_prepayments.prepayments.total_prepayments}}.

The total balance is below planning materiality (RM {{audit.materiality.planning_materiality}}) and is not considered material to the financial statements. However, classification between current and non-current should be assessed for refundable deposits.

**Subject to completion of open items listed in Section 7**, the deposits and prepayments balance appears fairly stated in all material respects.

---

*Cross-references: TB line items for deposits/prepayments, A4 (Risk Assessment), E4 (Administrative expenses — quit rent, maintenance, professional fees)*
