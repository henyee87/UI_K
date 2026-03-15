# F6 — Summary of Audit Differences

| Field | Details |
|---|---|
| **Client** | {{company.name}} |
| **Financial Year End** | {{company.financial_year_end}} |
| **Subject** | Summary of Audit Differences — ISA 450 |
| **W/P Ref** | F6 |
| **Prepared By** | [Preparer] |
| **Date** | [Date] |
| **Reviewed By** | [Reviewer] |
| **Date** | [Date] |

---

## 1. Objective

To accumulate and evaluate the effect of identified misstatements during the audit, and to determine whether uncorrected misstatements are material, individually or in aggregate, in accordance with ISA 450 (Evaluation of Misstatements Identified During the Audit).

---

## 2. Materiality Thresholds

| Threshold | Amount |
|-----------|--------|
| Planning Materiality (PM) | {{audit.materiality.planning_materiality|rm}} |
| Performance Materiality | {{audit.materiality.performance_materiality|rm}} |
| Trivial Threshold (below which misstatements are clearly trivial) | {{audit.materiality.trivial_threshold|rm}} |
| Benchmark | {{audit.materiality.benchmark}} — {{audit.materiality.benchmark_amount|rm}} |

---

## 3. Adjusted Differences (Corrected by Management)

Misstatements identified during the audit that have been corrected by management in the final financial statements.

| Adj # | W/P Ref | Description | Debit (RM) | Credit (RM) | Impact on P&L | Impact on SOFP |
|-------|---------|-------------|-----------|------------|---------------|---------------|
| A1 | [Ref] | [Description of adjustment] | [Amount] | [Amount] | [Increase/Decrease loss] | [Assets/Liabilities/Equity] |
| A2 | [Ref] | [Description of adjustment] | [Amount] | [Amount] | [Impact] | [Impact] |
| | | **Total adjusted differences** | **[Total]** | **[Total]** | **[Net impact]** | |

**Status:** [No adjusted differences identified to date / Adjustments processed as above]

---

## 4. Unadjusted Differences (Not Corrected by Management)

Misstatements identified during the audit that management has elected not to correct. These must be evaluated for materiality individually and in aggregate.

### 4.1 Factual Misstatements

| Unadj # | W/P Ref | Description | Debit (RM) | Credit (RM) | Impact on P&L | Impact on SOFP |
|---------|---------|-------------|-----------|------------|---------------|---------------|
| U1 | D8 | Accruals not recorded — salary, EPF, SOCSO, PCB, professional fees ({{other_creditors_accruals.total|rm}} total) | Expenses [Amount] | Other payables {{other_creditors_accruals.total|rm}} | Increase loss | Increase current liabilities |
| U2 | [Ref] | [Description] | [Amount] | [Amount] | [Impact] | [Impact] |

### 4.2 Judgmental Misstatements

| Unadj # | W/P Ref | Description | Estimated Amount | Impact |
|---------|---------|-------------|-----------------|--------|
| J1 | [Ref] | [Description — e.g., depreciation rate difference, impairment not recorded] | [Amount] | [Impact] |

### 4.3 Projected Misstatements (from Sampling)

| Unadj # | W/P Ref | Sample Area | Misstatement in Sample | Projected to Population | Impact |
|---------|---------|-------------|----------------------|------------------------|--------|
| P1 | [Ref] | [Area] | [Amount] | [Amount] | [Impact] |

---

## 5. Aggregate Effect of Unadjusted Differences

### 5.1 Impact on Statement of Comprehensive Income

| Description | Amount (RM) |
|-------------|-------------|
| Reported loss for the period | {{soci.loss_for_the_period|rm}} |
| Add: Unadjusted differences increasing loss | [Amount] |
| Less: Unadjusted differences decreasing loss | [Amount] |
| **Adjusted loss for the period** | **[Calculated amount]** |

### 5.2 Impact on Statement of Financial Position

| Line Item | Reported Amount | Unadjusted Difference | Adjusted Amount |
|-----------|----------------|----------------------|----------------|
| Total assets | {{sofp.total_assets|rm}} | [Amount] | [Calculated] |
| Total liabilities | {{sofp.total_liabilities|rm}} | [Amount] | [Calculated] |
| Total equity | {{sofp.equity.total_equity|rm}} | [Amount] | [Calculated] |

### 5.3 Materiality Assessment

| Assessment | Result |
|------------|--------|
| Total unadjusted differences (absolute) | [Amount] |
| Planning Materiality | {{audit.materiality.planning_materiality|rm}} |
| Unadjusted differences as % of PM | [Calculate] |
| **Material?** | **[ ] Yes / [ ] No** |

---

## 6. Known Potential Differences Under Investigation

The following matters have been identified during the audit and may result in additional adjustments:

| # | W/P Ref | Description | Potential Amount | Status |
|---|---------|-------------|-----------------|--------|
| 1 | F3/C8 | Reconciliation difference between L3 schedule and TB for amount due from {{related_parties.related_company.name}} | [To be quantified] | Under investigation |
| 2 | F5/E4 | Payroll costs ({{payroll.total_gross|rm}}) not visible in SOCI — potential misclassification | {{payroll.total_gross|rm}} (if unrecorded) | Under investigation |
| 3 | D8 | Accruals identified ({{other_creditors_accruals.total|rm}}) but not recorded in TB current liabilities | {{other_creditors_accruals.total|rm}} | Pending management response |
| 4 | C8 | Other receivable classification (TB shows DR balance in creditor code) | {{sofp.current_assets.other_receivables|rm}} | Reclassification review |

---

## 7. Management Communication

### 7.1 Communication of Adjusted Differences

Per ISA 450.8, all adjusted misstatements have been communicated to management:
- [ ] Communicated on [Date]
- [ ] Management agreed to adjust

### 7.2 Communication of Unadjusted Differences

Per ISA 450.12, all unadjusted misstatements have been communicated to those charged with governance:
- [ ] Summary of unadjusted differences provided to management/director
- [ ] Management's reasons for not correcting documented
- [ ] Management representation obtained confirming unadjusted misstatements are immaterial (Cross-ref: F7)

### 7.3 Management Representation

The following representation is required in the management representation letter (F7):

> "We confirm that the effects of the uncorrected misstatements aggregated by you during the audit, as set out in the attached schedule, are immaterial, both individually and in the aggregate, to the financial statements as a whole."

---

## 8. Impact on Audit Opinion

| Assessment | Conclusion |
|------------|------------|
| Are unadjusted differences, individually or in aggregate, material? | [ ] Yes — modify opinion / [ ] No — no impact |
| Do unadjusted differences change the going concern assessment? | [ ] Yes — reassess F1 / [ ] No |
| Do unadjusted differences affect any specific audit area conclusion? | [Document any areas affected] |

---

## 9. Conclusion

Based on the evaluation of identified misstatements:

1. **Adjusted differences:** [None identified to date / All identified misstatements have been corrected by management]

2. **Unadjusted differences:** [None identified to date / Unadjusted differences are listed in Section 4 above and are assessed as [immaterial/material] individually and in aggregate relative to planning materiality of {{audit.materiality.planning_materiality|rm}}]

3. **Matters under investigation** (Section 6) must be resolved before finalizing this assessment.

4. **Impact on opinion:** [No impact on audit opinion / Modified opinion required — see F9]

5. Management has been / will be requested to provide written representation confirming that the effects of uncorrected misstatements are immaterial (F7).

---

| Prepared By | Date | Reviewed By | Date |
|---|---|---|---|
| [Preparer] | [Date] | [Reviewer] | [Date] |

**Cross-references:** A4 — Risk Assessment | C8 — RPT Receivables | D8 — Other Payables | E4 — Admin Expenses | F1 — Going Concern | F3 — RPT | F5 — Analytical Review | F7 — MRL | F9 — Audit Report
