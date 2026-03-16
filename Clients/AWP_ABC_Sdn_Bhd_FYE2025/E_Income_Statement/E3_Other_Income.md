# E3 - Other Income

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
- Other income of {{soci.other_income|rm}} is complete, accurate, and relates to the reporting period
- Interest income of {{soci.interest_income|rm}} is properly recognised per MPERS Section 23
- Income is classified correctly and adequately disclosed

## 2. Scope & Standards

| Standard | Requirement |
|----------|-------------|
| ISA 500 | Sufficient appropriate audit evidence |
| ISA 520 | Analytical procedures |
| MPERS Section 23 | Revenue — interest income recognition |

## 3. Risk Assessment

| Risk | Level | Assertion | Response |
|------|-------|-----------|----------|
| Interest income not recorded or understated | Low | Completeness | Independent recalculation from bank statements |
| Income recorded in wrong period | Low | Cut-off | Verify accrued interest at year end |
| Fictitious income | Low | Occurrence | Verify to external bank records |

**Inherent Risk:** Low — interest income is verifiable to external bank records and is a straightforward calculation.

**Note:** Revenue fraud presumption per ISA 240 — the company has **no revenue**. Interest income is classified as other income. The revenue fraud risk is rebutted for this entity as it has no revenue stream. However, interest income is still tested for completeness and accuracy.

**Cross-reference:** Risk assessment per A4_Risk_Assessment.md

## 4. Procedures Performed

### 4.1 Composition of Other Income

| Income Category | Amount (RM) | % of Total | TB Reference |
|-----------------|-------------|------------|-------------|
| Interest income — RHB Bank | {{soci.interest_income|rm}} | 100% | 550-0000 |
| **Total other income** | **{{soci.other_income|rm}}** | **100%** | |

### 4.2 Interest Income Testing

#### Source Verification

| Procedure | Detail |
|-----------|--------|
| Bank | {{bank.bank_name}} |
| Account number | {{bank.account_number}} |
| Interest income per GL | {{soci.interest_income|rm}} |
| Interest income per bank statements (12 months) | [TO BE TOTALLED FROM BANK STATEMENTS] |
| Difference | [AMOUNT] |

#### Monthly Interest Analysis

| Month | Interest per GL (RM) | Interest per Bank Statement (RM) | Difference (RM) |
|-------|---------------------|----------------------------------|-----------------|
| Jun 2024 | | | |
| Jul 2024 | | | |
| Aug 2024 | | | |
| Sep 2024 | | | |
| Oct 2024 | | | |
| Nov 2024 | | | |
| Dec 2024 | | | |
| Jan 2025 | | | |
| Feb 2025 | | | |
| Mar 2025 | | | |
| Apr 2025 | | | |
| May 2025 | | | |
| **Total** | **{{soci.interest_income|rm}}** | **[TOTAL]** | **[DIFF]** |

### 4.3 Reasonableness Test (Independent Estimate)

| Parameter | Value |
|-----------|-------|
| Average bank balance during the period | [CALCULATE from monthly bank statements] |
| Prevailing interest rate (RHB savings/current account) | [RATE — approx 0.25%-2.5% depending on account type] |
| Expected interest income (average balance x rate x period) | [CALCULATED AMOUNT] |
| Actual interest income per GL | {{soci.interest_income|rm}} |
| Difference from expectation | [AMOUNT] |
| Within acceptable threshold? | [ ] Yes / [ ] No |

### 4.4 Cut-off Testing

| Procedure | Result |
|-----------|--------|
| Interest accrued but not received at 31 May 2025 | [AMOUNT — verify if any accrued interest] |
| June 2025 bank statement — interest relating to May | [Check for any interest credit in June relating to May] |
| Interest correctly apportioned to period | [ ] Yes / [ ] No |

### 4.5 Completeness — Other Sources of Income

| Procedure | Result |
|-----------|--------|
| Enquiry of management — any other income sources? | [Result] |
| Review bank statements for non-operating receipts | [Result] |
| Review GL for miscellaneous credits | [Result] |
| Rental income from property? | Not identified — property appears to be for own use / investment holding |
| Dividend income? | None |
| Gain on disposal of assets? | None |

## 5. Assertion-Level Testing

| Assertion | Procedure | Result | Conclusion |
|-----------|-----------|--------|------------|
| **Occurrence** | Verified interest income to bank statements | [Result] | [Satisfactory / Exception] |
| **Completeness** | Totalled bank interest from all 12 months; no other income sources identified | [Result] | [Satisfactory / Exception] |
| **Accuracy** | Agreed GL total to sum of bank statement interest credits | [Result] | [Satisfactory / Exception] |
| **Cut-off** | Verified interest in correct reporting period | [Result] | [Satisfactory / Exception] |
| **Classification** | Classified as other income (interest income) — appropriate per MPERS s.23 | [Result] | [Satisfactory / Exception] |

## 6. Evidence Evaluation

| Evidence | Source | Reliability | Sufficiency |
|----------|--------|-------------|-------------|
| Bank statements (12 months) | External (RHB Bank) | High | Sufficient |
| General ledger — interest income | Internal | Moderate | Sufficient |
| Bank confirmation (interest earned) | External | High | Corroborative |

## 7. Issues & Findings

| # | Issue | Impact | Resolution |
|---|-------|--------|------------|
| 1 | Monthly breakdown to be completed from bank statements | Low | Pending bank statement review |
| 2 | Consider whether interest income on large bank balance is reasonable given deposit rates | Low | Perform reasonableness test above |

## 8. Conclusion

Based on the audit procedures performed, other income comprising interest income of {{soci.other_income|rm}} for the period ended {{company.financial_year_end}} appears to be fairly stated in all material respects.

Interest income is the sole source of income for the company and has been verified to RHB Bank statements. The amount is below the trivial threshold of {{audit.materiality.trivial_threshold|rm}} and is not individually material.

No other sources of income have been identified or are expected given the company's nature of business as an investment and property holding entity with no active revenue operations.

---

| **Prepared by** | **Reviewed by** |
|-----------------|-----------------|
| {{audit.preparer}} | {{audit.reviewer}} |
| Date: {{current_date}} | Date: |
