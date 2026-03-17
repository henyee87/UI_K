# F6 - Summary of Audit Differences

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

To summarise all identified misstatements (adjusted and unadjusted) and assess their aggregate impact on the financial statements, in accordance with ISA 450 (Evaluation of Misstatements Identified During the Audit).

## 2. Scope & Standards

| Standard | Requirement |
|----------|-------------|
| ISA 450 | Evaluation of misstatements identified during the audit |
| ISA 260 | Communication with those charged with governance |
| ISA 700 | Forming an opinion — effect of uncorrected misstatements |

## 3. Materiality Thresholds

| Threshold | Amount (RM) |
|-----------|-------------|
| Planning materiality | {{audit.materiality.planning_materiality|rm}} |
| Performance materiality | {{audit.materiality.performance_materiality|rm}} |
| Trivial threshold (below which = clearly trivial) | {{audit.materiality.trivial_threshold|rm}} |

## 4. Summary of Audit Differences

### 4.1 Proposed Adjustments (Adjusting Journal Entries — AJE)

<p style="margin: 10px 0;">
<a href="F_Completion/F6_4.1_Proposed_Adjustments.xlsx" download style="display: inline-block; padding: 8px 16px; background: #1a73e8; color: #fff; text-decoration: none; border-radius: 6px; font-weight: bold; font-size: 12px;">&#11015; Download F6_4.1_Proposed_Adjustments.xlsx</a>
</p>

| AJE # | Description | WP Ref | Dr (RM) | Cr (RM) | Impact on P&L | Impact on BS |
|--------|-------------|--------|---------|---------|---------------|-------------|
| **AJE-1** | **Proposed accruals — salary and statutory contributions** | D8 | | | | |
| | Dr Salary expense | | {{accruals_proposed.salary|rm}} | | Increase loss | |
| | Dr EPF expense | | {{accruals_proposed.epf|rm}} | | Increase loss | |
| | Dr SOCSO/EIS expense | | {{accruals_proposed.socso_eis|rm}} | | Increase loss | |
| | Dr PCB expense | | {{accruals_proposed.pcb|rm}} | | Increase loss | |
| | Dr Other expenses | | {{accruals_proposed.others|rm}} | | Increase loss | |
| | Cr Accruals | | | [Sum of above] | | Increase liabilities |
| **AJE-2** | **Proposed accruals — professional fees** | D8 | | | | |
| | Dr Accounting fee expense | | {{accruals_proposed.accounting_fee|rm}} | | Increase loss | |
| | Dr Audit fee expense | | {{accruals_proposed.audit_fee|rm}} | | Increase loss | |
| | Dr Tax fee expense | | {{accruals_proposed.tax_fee|rm}} | | Increase loss | |
| | Cr Accruals | | | [Sum of above] | | Increase liabilities |

**Total proposed adjustments: {{accruals_proposed.total|rm}}**

### 4.2 Unadjusted Differences (if management declines to post)

<p style="margin: 10px 0;">
<a href="F_Completion/F6_4.2_Unadjusted_Differences.xlsx" download style="display: inline-block; padding: 8px 16px; background: #1a73e8; color: #fff; text-decoration: none; border-radius: 6px; font-weight: bold; font-size: 12px;">&#11015; Download F6_4.2_Unadjusted_Differences.xlsx</a>
</p>

| # | Description | WP Ref | Impact on P&L (RM) | Impact on Assets (RM) | Impact on Liabilities (RM) |
|---|-------------|--------|--------------------|-----------------------|---------------------------|
| 1 | Proposed accruals — if not posted by management | D8 | Loss understated by {{accruals_proposed.total|rm}} | No impact | Liabilities understated by {{accruals_proposed.total|rm}} |

### 4.3 Classification / Presentation Differences

<p style="margin: 10px 0;">
<a href="F_Completion/F6_4.3_Classification_Differences.xlsx" download style="display: inline-block; padding: 8px 16px; background: #1a73e8; color: #fff; text-decoration: none; border-radius: 6px; font-weight: bold; font-size: 12px;">&#11015; Download F6_4.3_Classification_Differences.xlsx</a>
</p>

| # | Description | WP Ref | Current Classification | Proposed Classification | Amount (RM) |
|---|-------------|--------|----------------------|------------------------|-------------|
| 1 | Design fee — assess if should be capitalised to PPE | E4 | Administrative expense | PPE (if capital in nature) | {{soci.expenses_detail.design_fee|rm}} |
| 2 | Other receivables — debit balance in creditor account | C6 | Other receivables / creditor | Verify correct presentation | {{sofp.other_receivables|rm}} |

## 5. Aggregate Impact Assessment

### 5.1 If Proposed Adjustments Are Posted

| Item | Per TB (RM) | Adjustment (RM) | Adjusted (RM) |
|------|-------------|-----------------|---------------|
| Administrative expenses | {{soci.administrative_expenses|rm}} | + {{accruals_proposed.total|rm}} | [Adjusted total] |
| Loss before tax | {{soci.loss_before_tax|rm}} | - {{accruals_proposed.total|rm}} | [Adjusted loss] |
| Retained earnings | {{sofp.retained_earnings|rm}} | - {{accruals_proposed.total|rm}} | [Adjusted RE] |
| Total equity | {{sofp.total_equity|rm}} | - {{accruals_proposed.total|rm}} | [Adjusted equity] |
| Other payables and accruals | Nil | + {{accruals_proposed.total|rm}} | {{accruals_proposed.total|rm}} |
| Total current liabilities | {{sofp.total_current_liabilities|rm}} | + {{accruals_proposed.total|rm}} | [Adjusted CL] |

### 5.2 If Proposed Adjustments Are NOT Posted (Unadjusted)

| Assessment | Amount (RM) | Result |
|------------|-------------|--------|
| Total unadjusted differences | {{accruals_proposed.total|rm}} | |
| Exceeds trivial threshold ({{audit.materiality.trivial_threshold|rm}})? | **Yes** | Must be communicated to TCWG |
| Exceeds performance materiality ({{audit.materiality.performance_materiality|rm}})? | **No** | Below performance materiality |
| Exceeds planning materiality ({{audit.materiality.planning_materiality|rm}})? | **No** | Below Planning Materiality |
| Impact on audit opinion | **Not expected to modify opinion** — below Planning Materiality | But must be evaluated in aggregate |
| Percentage of Planning Materiality | ~56% | Significant but below threshold |
| Qualitative assessment | Accruals relate to normal business obligations; not indicative of management bias or fraud | |

### 5.3 Cumulative Effect — All Differences

| Source | Amount (RM) | Direction |
|--------|-------------|-----------|
| Proposed accruals (AJE-1 + AJE-2) | {{accruals_proposed.total|rm}} | Understates loss / understates liabilities |
| Design fee reclassification (if applicable) | {{soci.expenses_detail.design_fee|rm}} | Reclassification only — no P&L impact |
| **Total aggregate unadjusted (if not posted)** | **{{accruals_proposed.total|rm}}** | |

## 6. Management's Response

| Item | Management Decision |
|------|---------------------|
| AJE-1: Salary and statutory accruals | [ ] Agree to post / [ ] Decline to post |
| AJE-2: Professional fee accruals | [ ] Agree to post / [ ] Decline to post |
| Management's reason for declining (if applicable) | [Document reason] |
| Auditor's assessment of management's reason | [Assess whether reason is valid] |

## 7. Communication with Those Charged with Governance (ISA 260)

| Requirement | Status |
|-------------|--------|
| Communicate all uncorrected misstatements to TCWG | [ ] Communicated / [ ] Pending |
| Request written representation that TCWG believes uncorrected misstatements are immaterial | [ ] Obtained / [ ] Pending — include in F7 MRL |
| Provide schedule of uncorrected misstatements to TCWG | [ ] Provided / [ ] Pending |

## 8. Conclusion

### If adjustments are posted:
The financial statements would reflect all identified audit differences, and no uncorrected misstatements would remain. The audit opinion would not be modified on this basis.

### If adjustments are NOT posted:
The aggregate uncorrected misstatement of {{accruals_proposed.total|rm}} is:
- **Above the trivial threshold** of {{audit.materiality.trivial_threshold|rm}} — therefore not clearly trivial
- **Below planning materiality** of {{audit.materiality.planning_materiality|rm}} — therefore not individually material
- **Below performance materiality** of {{audit.materiality.performance_materiality|rm}}

**Assessment:** The uncorrected misstatement, both individually and in aggregate, is **unlikely to have a material effect** on the financial statements. However, it must be:
1. Communicated to those charged with governance (ISA 260)
2. Included in the management representation letter (F7)
3. Considered in the overall evaluation when forming the audit opinion

**Recommendation:** Management should post the proposed adjustments as they represent genuine obligations at year end under the accrual basis of accounting.

---

| **Prepared by** | **Reviewed by** |
|-----------------|-----------------|
| {{audit.preparer}} | {{audit.reviewer}} |
| Date: {{current_date}} | Date: |

<!-- SIGNOFF:{"preparer":{"name":"CWK","date":"2026-03-17"},"reviews":[]} -->