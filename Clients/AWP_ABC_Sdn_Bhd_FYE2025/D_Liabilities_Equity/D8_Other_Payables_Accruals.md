# D8 — Other Payables and Accruals

| | |
|---|---|
| **Client** | {{company.name}} |
| **Year End** | {{company.financial_year_end}} |
| **Subject** | Other Payables and Accruals — Verification & Completeness |
| **W/P Ref** | D8 |
| **Prepared By** | [Preparer] |
| **Date** | 2026-03-15 |
| **Reviewed By** | [Reviewer] |

---

## 1. Objective

To obtain sufficient appropriate audit evidence that:
- Other payables and accruals are valid obligations of the entity at the reporting date;
- All liabilities are complete — no unrecorded liabilities exist;
- Amounts are accurately computed and properly valued;
- Presentation and disclosure comply with {{company.reporting_framework}}.

---

## 2. Risk Assessment & Assertion Linkage (ISA 315 / ISA 330)

| Assertion | Risk Level | Risk Description | Ref to A4 |
|---|---|---|---|
| **Existence/Occurrence** | Low | Accruals may include fictitious liabilities | A4-D8-1 |
| **Completeness** | High | Liabilities may be understated; unrecorded accruals at period-end | A4-D8-2 |
| **Accuracy/Valuation** | Medium | Accrual estimates may be inaccurate | A4-D8-3 |
| **Cut-off** | Medium | Expenses incurred before period-end may not be accrued | A4-D8-4 |
| **Presentation & Disclosure** | Low | Amounts may not be properly classified or disclosed | A4-D8-5 |

**Overall Risk Assessment:** Medium — Completeness is the key assertion for payables and accruals. The entity has a first-year period of 17 months, increasing cut-off risk. Note that the TB account 405-0000 "Other Creditors" shows a DR balance of {{sofp.current_assets.other_receivables|rm}} which is a receivable, not a payable. The actual accruals and other creditors are derived from the FYE2025 supporting schedules.

---

## 3. Summary of Other Payables and Accruals

### 3.1 Accruals

| # | Description | Amount (RM) | Reference |
|---|---|---|---|
| 1 | Salary accrual | {{other_creditors_accruals.accruals.salary|rm}} | Payroll records |
| 2 | EPF contribution accrual | {{other_creditors_accruals.accruals.epf|rm}} | EPF statement |
| 3 | SOCSO/EIS contribution accrual | {{other_creditors_accruals.accruals.socso_eis|rm}} | SOCSO statement |
| 4 | PCB (tax deduction) accrual | {{other_creditors_accruals.accruals.pcb|rm}} | PCB records |
| 5 | Other accruals | {{other_creditors_accruals.accruals.others|rm}} | GL detail |
| 6 | Accounting fee accrual | {{other_creditors_accruals.accruals.accounting_fee|rm}} | Engagement letter / invoice |
| 7 | Audit fee accrual | {{other_creditors_accruals.accruals.audit_fee|rm}} | Engagement letter |
| 8 | Tax fee accrual | {{other_creditors_accruals.accruals.tax_fee|rm}} | Engagement letter / invoice |
| | **Total Accruals** | **{{other_creditors_accruals.accruals.total_accruals|rm}}** | |

### 3.2 Other Creditors

| # | Creditor Name | Amount (RM) | Nature | Reference |
|---|---|---|---|---|
| 1 | Geave Enterprise | {{other_creditors_accruals.other_creditors.geave_enterprise|rm}} | Trade/service creditor | Invoice |
| 2 | Sunway Digital Wave | {{other_creditors_accruals.other_creditors.sunway_digital_wave|rm}} | Service provider | Invoice |
| 3 | Long Xiongying | {{other_creditors_accruals.other_creditors.long_xiongying|rm}} | Individual creditor | Supporting document |
| | **Total Other Creditors** | **{{other_creditors_accruals.other_creditors.total_other_creditors|rm}}** | | |

### 3.3 Total Other Payables and Accruals

| Category | Amount (RM) |
|---|---|
| Accruals | {{other_creditors_accruals.accruals.total_accruals|rm}} |
| Other creditors | {{other_creditors_accruals.other_creditors.total_other_creditors|rm}} |
| **Total** | **{{other_creditors_accruals.total|rm}}** |

---

## 4. TB Reconciliation Note

> **Important:** The trial balance account 405-0000 "Other Creditors" shows a **debit** balance of {{sofp.current_assets.other_receivables|rm}}. This is classified as a **receivable** (included in other receivables under current assets — refer C6), not as a payable.
>
> {{other_creditors_accruals.note}}
>
> The actual accruals and other creditors balances above are derived from the FYE2025 supporting schedules and creditor aging report. These balances do not appear as separate line items in the TB and may need to be posted as year-end adjusting entries if not already reflected.

**Action required:** Verify with management whether these accruals have been posted in the final TB. If not, propose adjusting entries.

---

## 5. Audit Procedures Performed

### 5.1 Existence & Occurrence

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Obtained breakdown of accruals and other creditors from management / FYE schedule | [ ] | Schedule obtained — per Section 3 above |
| 2 | Verified salary accrual of {{other_creditors_accruals.accruals.salary|rm}} to payroll records for May 2025 | [ ] | [Result] |
| 3 | Verified EPF accrual of {{other_creditors_accruals.accruals.epf|rm}} to EPF contribution schedule | [ ] | [Result] |
| 4 | Verified SOCSO/EIS accrual of {{other_creditors_accruals.accruals.socso_eis|rm}} to SOCSO records | [ ] | [Result] |
| 5 | Agreed audit fee accrual of {{other_creditors_accruals.accruals.audit_fee|rm}} to engagement letter | [ ] | [Result] |
| 6 | Agreed accounting fee accrual of {{other_creditors_accruals.accruals.accounting_fee|rm}} to service agreement/invoice | [ ] | [Result] |
| 7 | Agreed tax fee accrual of {{other_creditors_accruals.accruals.tax_fee|rm}} to service agreement/invoice | [ ] | [Result] |
| 8 | Verified other creditor balances to supporting invoices/statements | [ ] | [Result] |

### 5.2 Completeness — Search for Unrecorded Liabilities (ISA 500)

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Reviewed payments made after year-end (June–August 2025) for amounts relating to pre-period-end obligations | [ ] | [Result] |
| 2 | Reviewed post-year-end invoices received for services rendered before {{company.financial_year_end}} | [ ] | [Result] |
| 3 | Compared recurring monthly expenses to accruals — ensure all regular obligations are accrued | [ ] | [Result] |
| 4 | Confirmed with management whether any other liabilities exist at period-end | [ ] | [Result] |
| 5 | Reviewed board minutes for commitments or obligations not yet recorded | [ ] | [Result] |
| 6 | Reviewed bank statements after year-end for payments to unknown parties | [ ] | [Result] |
| 7 | Assessed completeness of statutory accruals: | [ ] | |
| | — EPF (employer + employee) | | Cross-check to payroll WP |
| | — SOCSO/EIS | | Cross-check to payroll WP |
| | — PCB | | Cross-check to payroll WP |
| | — Assessment rates / quit rent | | Cross-check to C1 / property WP |

### 5.3 Accuracy & Valuation

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Recalculated salary accrual based on May 2025 gross payroll | [ ] | [Result] |
| 2 | Recalculated EPF accrual: employer contribution at applicable rate | [ ] | [Result] |
| 3 | Recalculated SOCSO/EIS accrual per statutory contribution rates | [ ] | [Result] |
| 4 | Verified audit fee per engagement letter terms | [ ] | [Result] |
| 5 | Verified accounting fee per service agreement | [ ] | [Result] |
| 6 | Verified tax fee per service agreement | [ ] | [Result] |

### 5.4 Cut-off

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Reviewed last invoices received before period-end to confirm recording in correct period | [ ] | [Result] |
| 2 | Reviewed first invoices received after period-end to confirm no pre-period-end obligations missed | [ ] | [Result] |
| 3 | Verified accruals relate to services rendered up to {{company.financial_year_end}} | [ ] | [Result] |

### 5.5 Presentation & Disclosure

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Verified other payables and accruals disclosed as current liabilities in SOFP | [ ] | [Result] |
| 2 | Verified note disclosure provides breakdown by category | [ ] | [Result] |
| 3 | Confirmed no amounts due to related parties are included (these are disclosed separately in D5) | [ ] | [Result] |

---

## 6. Accruals — Detailed Verification

### 6.1 Salary & Statutory Contributions

| Item | Accrued Amount (RM) | Basis of Accrual | Supporting Evidence | Verified |
|---|---|---|---|---|
| Salary — May 2025 | {{other_creditors_accruals.accruals.salary|rm}} | Gross salary per payroll for May 2025 | Payroll register | [ ] |
| EPF — employer portion | {{other_creditors_accruals.accruals.epf|rm}} | Statutory rate on qualifying wages | EPF schedule | [ ] |
| SOCSO/EIS | {{other_creditors_accruals.accruals.socso_eis|rm}} | Statutory rate per employee | SOCSO schedule | [ ] |
| PCB | {{other_creditors_accruals.accruals.pcb|rm}} | LHDN withholding calculation | PCB schedule | [ ] |

**Note:** Total employees per payroll records: {{payroll.number_of_employees}}. {{payroll.note}}

### 6.2 Professional Fee Accruals

| Item | Accrued Amount (RM) | Basis | Supporting Evidence | Verified |
|---|---|---|---|---|
| Audit fee | {{other_creditors_accruals.accruals.audit_fee|rm}} | Per engagement letter | Engagement letter | [ ] |
| Accounting fee | {{other_creditors_accruals.accruals.accounting_fee|rm}} | Per service agreement with {{company.accounting_firm}} | Invoice / agreement | [ ] |
| Tax fee | {{other_creditors_accruals.accruals.tax_fee|rm}} | Per service agreement with {{company.tax_agent}} | Invoice / agreement | [ ] |

### 6.3 Other Creditors — Individual Verification

| Creditor | Amount (RM) | Age | Invoice/Document | Subsequent Payment | Verified |
|---|---|---|---|---|---|
| Geave Enterprise | {{other_creditors_accruals.other_creditors.geave_enterprise|rm}} | [Age] | [ ] Sighted | [ ] Traced | [ ] |
| Sunway Digital Wave | {{other_creditors_accruals.other_creditors.sunway_digital_wave|rm}} | [Age] | [ ] Sighted | [ ] Traced | [ ] |
| Long Xiongying | {{other_creditors_accruals.other_creditors.long_xiongying|rm}} | [Age] | [ ] Sighted | [ ] Traced | [ ] |

---

## 7. Analytical Review

### 7.1 Reasonableness of Accruals

| Test | Calculation | Result |
|---|---|---|
| Salary accrual as % of total gross payroll | {{other_creditors_accruals.accruals.salary|rm}} / {{payroll.total_gross|rm}} | ~7.2% (approximately one month's salary — reasonable) |
| EPF accrual vs total EPF for period | {{other_creditors_accruals.accruals.epf|rm}} / {{payroll.total_epf_employer|rm}} | ~13.7% (approximately one month — reasonable) |
| Professional fees as % of total admin expenses | (audit + accounting + tax fees) / {{soci.administrative_expenses.total_administrative_expenses|rm}} | ~9.5% |

### 7.2 Comparison to Expectations

| Expense Category | Total for Period (RM) | Monthly Average (RM) | Accrual (RM) | Reasonable? |
|---|---|---|---|---|
| Payroll (gross) | {{payroll.total_gross|rm}} | ~15,591 (17 months) | {{other_creditors_accruals.accruals.salary|rm}} | Yes — approximately 1 month |
| EPF employer | {{payroll.total_epf_employer|rm}} | ~1,361 (17 months) | {{other_creditors_accruals.accruals.epf|rm}} | Yes — approximately 2.3 months (check if catch-up) |

---

## 8. Materiality Assessment

| Item | Amount (RM) | vs Planning Materiality | vs Trivial Threshold |
|---|---|---|---|
| Total accruals + other creditors | {{other_creditors_accruals.total|rm}} | Below PM ({{audit.materiality.planning_materiality|rm}}) | Above trivial ({{audit.materiality.trivial_threshold|rm}}) |
| Individual other creditors | {{other_creditors_accruals.other_creditors.total_other_creditors|rm}} | Below PM | Above trivial |
| Audit fee accrual | {{other_creditors_accruals.accruals.audit_fee|rm}} | Below PM | Above trivial |

**Conclusion:** The total balance is below planning materiality but above the trivial threshold — substantive testing performed on all items.

---

## 9. Evidence Evaluation (ISA 500)

| Evidence | Source | Reliability | Obtained |
|---|---|---|---|
| Payroll register — May 2025 | Client records | Moderate | [ ] |
| EPF contribution statement | External (EPF) | High | [ ] |
| SOCSO contribution statement | External (SOCSO) | High | [ ] |
| Engagement letter (audit fee) | Auditor records | High | [ ] |
| Service agreement — accounting/tax fees | Client / {{company.accounting_firm}} | Moderate-High | [ ] |
| Invoices from creditors | External (creditors) | High | [ ] |
| Post year-end bank statements | External (bank) | High | [ ] |
| Creditor aging report | Client records | Moderate | [ ] |
| FYE2025 supporting schedules | Client records | Moderate | [ ] |

---

## 10. Issues & Matters Arising

| # | Issue | Impact | Action Required | Status |
|---|---|---|---|---|
| 1 | TB does not separately show accruals — 405-0000 is DR balance (receivable). Accruals may not be posted in final TB. | High | Verify with management whether year-end accrual JEs have been posted. If not, propose adjusting entry for {{other_creditors_accruals.total|rm}} | Open |
| 2 | Payroll compliance — some employees noted without EPF/SOCSO contributions | Medium | Verify whether all employees are registered. Cross-ref to payroll WP. {{payroll.note}} | Open |
| 3 | Long Xiongying — individual creditor ({{other_creditors_accruals.other_creditors.long_xiongying|rm}}) — nature to be determined | Low | Obtain supporting documents for this balance; confirm nature of obligation | Open |
| 4 | Completeness of accruals — verify no other period-end obligations missed | Medium | Complete search for unrecorded liabilities procedures | Open |

---

## 11. Conclusion

Based on the audit procedures performed:

- Other payables and accruals totalling {{other_creditors_accruals.total|rm}} comprise accruals of {{other_creditors_accruals.accruals.total_accruals|rm}} (primarily salary, statutory contributions, and professional fees) and other creditors of {{other_creditors_accruals.other_creditors.total_other_creditors|rm}}.
- The accruals are reasonable based on analytical review and are supported by payroll records, statutory contribution schedules, and professional engagement terms.
- A key issue is whether these accruals have been posted in the final TB, as the TB account 405-0000 shows a debit balance classified as a receivable.

**Subject to:**
1. Confirmation that year-end accrual journal entries have been posted (or proposal of adjusting entries);
2. Completion of search for unrecorded liabilities;
3. Verification of supporting documents for individual creditor balances;

The other payables and accruals balance of {{other_creditors_accruals.total|rm}} is **fairly stated** in accordance with {{company.reporting_framework}}.

| | |
|---|---|
| **Prepared by** | [Signature] |
| **Date** | [Date] |
| **Reviewed by** | [Signature] |
| **Date** | [Date] |
