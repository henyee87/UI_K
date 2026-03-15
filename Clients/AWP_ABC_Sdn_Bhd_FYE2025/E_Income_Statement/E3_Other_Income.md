# E3 — Other Income

| | |
|---|---|
| **Client** | {{company.name}} |
| **Year End** | {{company.financial_year_end}} |
| **Subject** | Other Income — Interest Income |
| **W/P Ref** | E3 |
| **Prepared By** | [Preparer] |
| **Date** | 2026-03-15 |
| **Reviewed By** | [Reviewer] |

---

## 1. Objective

To obtain sufficient appropriate audit evidence that:
- Other income is complete — all income earned during the period is recorded;
- Income recognised relates to the current period (occurrence and cut-off);
- Amounts are accurately stated;
- Presentation and disclosure comply with {{company.reporting_framework}}.

---

## 2. Risk Assessment & Assertion Linkage (ISA 315 / ISA 330)

| Assertion | Risk Level | Risk Description | Ref to A4 |
|---|---|---|---|
| **Occurrence** | Low | Income may not have been earned | A4-E3-1 |
| **Completeness** | Medium | Not all interest earned may be recorded | A4-E3-2 |
| **Accuracy** | Medium | Interest amount may be misstated | A4-E3-3 |
| **Cut-off** | Medium | Interest may be recorded in the wrong period (17-month first period) | A4-E3-4 |
| **Classification** | Low | Income may be misclassified | A4-E3-5 |

**Overall Risk Assessment:** Low-Medium — Interest income is a verifiable, external-evidence-based income stream. The amount of {{soci.other_income.interest_income|rm}} is below planning materiality ({{audit.materiality.planning_materiality|rm}}). However, completeness testing is important as this is the entity's only income source.

---

## 3. Other Income Summary

| # | Description | Amount (RM) | Reference |
|---|---|---|---|
| 1 | Interest income — bank deposits ({{bank.rhb_bank.bank_name}}) | {{soci.other_income.interest_income|rm}} | Bank statements / GL |
| | **Total Other Income** | **{{soci.other_income.total_other_income|rm}}** | |

**Note:** The entity has **no operating revenue** ({{soci.revenue|nil}}). Interest income from bank deposits is the sole income source during the period.

---

## 4. Audit Procedures Performed

### 4.1 Occurrence

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Agreed total interest income of {{soci.other_income.interest_income|rm}} to general ledger | [ ] | [Result] |
| 2 | Traced interest income to bank statements — verify interest credited by {{bank.rhb_bank.bank_name}} | [ ] | [Result] |
| 3 | Reviewed bank advices / interest certificates for the period | [ ] | [Result] |
| 4 | Confirmed interest earned on current account / fixed deposit balance of {{bank.rhb_bank.balance_per_bank_statement|rm}} | [ ] | [Result] |

### 4.2 Completeness

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Obtained bank statements for the full period ({{company.period_covered}}) and extracted all interest credits | [ ] | [Result] |
| 2 | Compared total interest per bank statements to total per GL | [ ] | [Result] |
| 3 | Verified no interest income from other sources (no FD certificates, no loan receivables bearing interest) | [ ] | [Result] |
| 4 | Considered whether intercompany balances should bear interest: | | |
| | — Amount due from related company ({{sofp.current_assets.amount_due_from_related_company|rm}}) — interest-free | [ ] | No interest income expected |
| | — Amount due from director ({{sofp.current_assets.amount_due_from_director|rm}}) — interest-free | [ ] | No interest income expected |
| 5 | Confirmed no other income sources exist (no rental income, no management fees, no dividend income) | [ ] | Entity is dormant for revenue purposes |

### 4.3 Accuracy

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Agreed monthly interest credits per bank statements to GL postings | [ ] | [Result] |
| 2 | Performed independent estimate of interest income: | | |
| | Average bank balance x estimated interest rate x period = expected interest | [ ] | [Result] |
| 3 | Investigated any significant variance between expected and actual interest income | [ ] | [Result] |

### 4.4 Cut-off

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Verified interest income relates to the period ending {{company.financial_year_end}} | [ ] | [Result] |
| 2 | Checked whether accrued interest at period-end has been recorded (if material) | [ ] | [Result] |
| 3 | Reviewed June 2025 bank statement for interest relating to May 2025 but credited in June | [ ] | [Result] |

### 4.5 Classification & Presentation

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Verified interest income classified as "Other Income" in SOCI (not revenue) | [ ] | [Result] |
| 2 | Confirmed separate disclosure of interest income in notes to financial statements | [ ] | [Result] |
| 3 | Verified interest income is not netted against finance costs | [ ] | No finance costs — refer E7 |

---

## 5. Independent Estimate of Interest Income

| Detail | Amount / Rate |
|---|---|
| Average bank balance (estimated) | {{sofp.current_assets.cash_at_bank|rm}} (period-end — actual average to be computed) |
| Period | {{company.period_covered}} (~17 months) |
| Estimated interest rate (RHB current account) | ~1.5%–2.5% p.a. (to be confirmed with bank) |
| **Expected interest range** | [Low estimate] to [High estimate] |
| **Actual interest income** | {{soci.other_income.interest_income|rm}} |
| **Within expected range?** | [ ] Yes / [ ] No — investigate |

**Note:** The cash balance varied throughout the period as funds were received from the holding company and deployed for property acquisition and operating expenses. A detailed month-by-month estimate would provide better precision.

---

## 6. Interest Income — Monthly Analysis

| Month | Interest Credited (RM) | Bank Balance (RM) | Consistent? |
|---|---|---|---|
| Dec 2023 | [Amount] | [Balance] | [ ] |
| Jan 2024 | [Amount] | [Balance] | [ ] |
| ... | ... | ... | ... |
| May 2025 | [Amount] | [Balance] | [ ] |
| **Total** | **{{soci.other_income.interest_income|rm}}** | | |

*To be completed from bank statements*

---

## 7. Tax Treatment

| Item | Treatment | Reference |
|---|---|---|
| Interest income | Taxable under S.4(c) Income Tax Act 1967 | E8 — Tax computation |
| Withholding tax | N/A — domestic bank interest not subject to WHT | |
| Exemption | Interest from current account / savings — may be exempt if within threshold | Verify with {{company.tax_agent}} |

---

## 8. Materiality Assessment

| Item | Amount | vs PM | vs Trivial |
|---|---|---|---|
| Interest income | {{soci.other_income.interest_income|rm}} | Below PM ({{audit.materiality.planning_materiality|rm}}) | Above trivial ({{audit.materiality.trivial_threshold|rm}}) |

---

## 9. Evidence Evaluation (ISA 500)

| Evidence | Source | Reliability | Obtained |
|---|---|---|---|
| Bank statements — interest credits | External ({{bank.rhb_bank.bank_name}}) | High | [ ] |
| Bank interest certificates / advices | External (bank) | High | [ ] |
| General ledger — interest income account | Client records | Moderate | [ ] |
| Bank confirmation (ISA 505) | External (bank) | High | [ ] — refer C9 |

---

## 10. Issues & Matters Arising

| # | Issue | Impact | Action Required | Status |
|---|---|---|---|---|
| 1 | Completeness — verify all interest credits in bank statements are recorded in GL | Low | Complete bank-to-GL reconciliation for interest | Open |
| 2 | Accrued interest at period-end — if any, confirm recorded | Low | Check May 2025 bank statement for timing of interest credit | Open |
| 3 | Tax treatment — confirm whether interest is taxable or exempt | Low | Discuss with {{company.tax_agent}} | Open |

---

## 11. Conclusion

Based on the audit procedures performed:

- Other income of {{soci.other_income.total_other_income|rm}} comprises solely interest income from bank deposits with {{bank.rhb_bank.bank_name}}.
- The entity has no operating revenue (property investment / holding company with no rental income in the period).
- Interest income is verifiable against external bank evidence and is below planning materiality.

**Subject to** completion of the bank statement reconciliation for interest and cut-off verification, other income of {{soci.other_income.total_other_income|rm}} is **fairly stated** in accordance with {{company.reporting_framework}}.

| | |
|---|---|
| **Prepared by** | [Signature] |
| **Date** | [Date] |
| **Reviewed by** | [Signature] |
| **Date** | [Date] |
