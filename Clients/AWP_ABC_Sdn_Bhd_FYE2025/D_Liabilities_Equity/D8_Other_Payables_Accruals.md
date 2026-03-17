# D8 - Other Payables and Accruals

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
- Other payables and accruals are complete — all obligations existing at year end are recorded
- The proposed accruals of {{accruals_proposed.total|rm}} identified by YYC are evaluated for recognition
- Completeness assertion is adequately tested given the absence of any accruals in the trial balance
- Proper disclosure is made per MPERS Section 2 and Section 21

## 2. Scope & Standards

| Standard | Requirement |
|----------|-------------|
| ISA 500 | Sufficient appropriate audit evidence |
| ISA 540 | Accounting estimates — accruals are estimates |
| ISA 315 | Understanding the entity — completeness risk |
| MPERS Section 2 | Concepts and pervasive principles — accrual basis |
| MPERS Section 21 | Provisions and contingencies |

## 3. Risk Assessment

| Risk | Level | Assertion | Response |
|------|-------|-----------|----------|
| **Understatement of liabilities (completeness)** | **High** | Completeness | The TB shows NO accruals account — this is a significant red flag for a company with employees, professional services, and statutory obligations. Perform comprehensive search for unrecorded liabilities. |
| Accruals not recognised at correct amounts | Moderate | Accuracy & Valuation | Verify proposed accrual amounts to supporting documents |
| Improper cut-off | Moderate | Cut-off | Review post-YE payments and invoices |

**Inherent Risk:** High — the complete absence of accruals in the TB suggests potential understatement of liabilities. This is the most significant completeness risk in this engagement.

**Cross-reference:** Risk assessment per A4_Risk_Assessment.md

## 4. Current Position — Trial Balance Analysis

**CRITICAL FINDING:** The trial balance as at {{company.financial_year_end}} contains **NO accruals or other payables account** (other than the amount due to holding company and the creditor debit balance). This is unusual for a company with:
- 10 employees (salary, EPF, SOCSO, PCB obligations)
- Professional services engaged (accounting, audit, tax, secretarial, legal)
- Property ownership (utilities, maintenance, quit rent)

## 5. Procedures Performed

### 5.1 YYC Proposed Accruals Analysis

YYC (the accountant) has identified the following accruals that should be recorded but have **not yet been posted** to the accounting system:

| # | Description | Amount (RM) | Basis | Verified? |
|---|-------------|-------------|-------|-----------|
| 1 | Salary accrual (May 2025) | {{accruals_proposed.salary|rm}} | Payroll records — May salary payable | [ ] |
| 2 | EPF contribution | {{accruals_proposed.epf|rm}} | Employer's statutory contribution | [ ] |
| 3 | SOCSO/EIS contribution | {{accruals_proposed.socso_eis|rm}} | Employer's statutory contribution | [ ] |
| 4 | PCB (tax deduction) | {{accruals_proposed.pcb|rm}} | Employee tax deduction payable to LHDN | [ ] |
| 5 | Others | {{accruals_proposed.others|rm}} | [To be identified] | [ ] |
| 6 | Accounting fee accrual | {{accruals_proposed.accounting_fee|rm}} | YYC professional fee for FYE2025 | [ ] |
| 7 | Audit fee accrual | {{accruals_proposed.audit_fee|rm}} | {{audit.audit_firm}} audit fee for FYE2025 | [ ] |
| 8 | Tax fee accrual | {{accruals_proposed.tax_fee|rm}} | Tax compliance/computation fee | [ ] |
| | **Total proposed accruals** | **{{accruals_proposed.total|rm}}** | | |

### 5.2 Assessment of Each Proposed Accrual

#### Salary and Statutory Contributions

| Item | Assessment | Should be accrued? |
|------|------------|-------------------|
| **Salary ({{accruals_proposed.salary|rm}})** | May 2025 salary earned by employees but paid in June — obligation exists at YE | **Yes** — MPERS s.2 accrual basis |
| **EPF ({{accruals_proposed.epf|rm}})** | Statutory employer contribution — obligation arises when salary is earned | **Yes** — legal obligation |
| **SOCSO/EIS ({{accruals_proposed.socso_eis|rm}})** | Statutory employer contribution | **Yes** — legal obligation |
| **PCB ({{accruals_proposed.pcb|rm}})** | Tax deducted from employee salary, payable to LHDN | **Yes** — trust obligation |

#### Professional Fee Accruals

| Item | Assessment | Should be accrued? |
|------|------------|-------------------|
| **Accounting fee ({{accruals_proposed.accounting_fee|rm}})** | Services rendered for FYE2025; invoice may not yet be received | **Yes** — services received |
| **Audit fee ({{accruals_proposed.audit_fee|rm}})** | Audit of FYE2025 financial statements; services relate to this period | **Yes** — ISA 700 requires disclosure |
| **Tax fee ({{accruals_proposed.tax_fee|rm}})** | Tax computation and filing services for FYE2025 | **Yes** — services relate to this period |

### 5.3 Materiality Assessment of Proposed Accruals

| Assessment | Amount (RM) | Reference |
|------------|-------------|-----------|
| Total proposed accruals | {{accruals_proposed.total|rm}} | |
| Planning materiality | {{audit.materiality.planning_materiality|rm}} | |
| Performance materiality | {{audit.materiality.performance_materiality|rm}} | |
| Trivial threshold | {{audit.materiality.trivial_threshold|rm}} | |
| **Accruals as % of PM** | ~75% | Material |
| **Exceeds trivial threshold?** | **Yes** | Must be included in summary of differences |
| **Exceeds performance materiality?** | No | Below PM but above trivial |
| **Impact on loss for the period** | Would increase loss by ~24% | Significant |

**Conclusion on materiality:** The proposed accruals of {{accruals_proposed.total|rm}} **exceed the trivial threshold** of {{audit.materiality.trivial_threshold|rm}} and are therefore **not clearly trivial**. They must be:
1. Included in the summary of audit differences (F6)
2. Communicated to management for posting
3. Aggregated with other differences to assess impact on audit opinion

### 5.4 Search for Unrecorded Liabilities (Completeness Testing)

| Procedure | Period Reviewed | Findings |
|-----------|----------------|----------|
| Review post-YE bank payments (June-July 2025) | 1 Jun — 31 Jul 2025 | [List payments relating to pre-YE obligations] |
| Review post-YE invoices received | 1 Jun — 31 Jul 2025 | [List invoices for services rendered before YE] |
| Enquiry of management — outstanding obligations | At report date | [Results of enquiry] |
| Review contracts/agreements for accrual obligations | All active contracts | [Results] |
| Compare expenses to prior months for unusual absences | Monthly trend review | [Results] |
| Review statutory filing deadlines (EPF, SOCSO, PCB) | May 2025 contributions | [Verify if May contributions paid by YE] |

### 5.5 Cut-off Testing

| Transaction | Date | Amount | Period | Correctly Recorded? |
|-------------|------|--------|--------|---------------------|
| [Post-YE payment 1] | [Date] | [Amount] | [Pre/Post YE] | [ ] Yes / [ ] No |
| [Post-YE payment 2] | [Date] | [Amount] | [Pre/Post YE] | [ ] Yes / [ ] No |
| [Post-YE payment 3] | [Date] | [Amount] | [Pre/Post YE] | [ ] Yes / [ ] No |

## 6. Assertion-Level Testing

| Assertion | Procedure | Result | Conclusion |
|-----------|-----------|--------|------------|
| **Existence** | N/A — TB shows no accruals; testing is focused on completeness | — | — |
| **Completeness** | Search for unrecorded liabilities; review post-YE payments; assessed YYC proposed accruals | Proposed accruals of {{accruals_proposed.total|rm}} identified | **Exception — liabilities likely understated** |
| **Accuracy & Valuation** | Verified proposed accrual amounts to payroll records, engagement letters, statutory rates | [Result] | [Satisfactory / Exception] |
| **Rights & Obligations** | Confirmed obligations relate to {{company.name}} | [Result] | [Satisfactory / Exception] |
| **Classification** | Should be classified as current liabilities — other payables and accruals | [Result] | [Satisfactory / Exception] |
| **Cut-off** | Reviewed post-YE payments to identify pre-YE obligations | [Result] | [Satisfactory / Exception] |
| **Presentation & Disclosure** | If accruals are booked, verify adequate disclosure in notes | [Result] | [Satisfactory / Exception] |

## 7. Evidence Evaluation

| Evidence | Source | Reliability | Sufficiency |
|----------|--------|-------------|-------------|
| YYC working papers (proposed accruals) | External (accountant) | Moderate | Sufficient as corroborative |
| Payroll records | Internal | Moderate | Sufficient |
| EPF/SOCSO/PCB filing records | External (statutory) | High | Sufficient |
| Engagement letters (audit/tax/accounting) | External | High | Sufficient |
| Post-YE bank statements | External | High | Sufficient |
| Management representations | Internal | Low | Supplementary |

## 8. Issues & Findings

| # | Issue | Impact | Status | Resolution |
|---|-------|--------|--------|------------|
| 1 | **No accruals recorded in TB** despite having 10 employees and engaging professional services | High — completeness risk | Open | Management to be requested to post YYC proposed adjustments |
| 2 | **Proposed accruals of {{accruals_proposed.total|rm}} not yet posted** | Material (above trivial threshold) | Open | If not posted, include in F6 summary of differences |
| 3 | May 2025 salary and statutory contributions may not have been paid by year end | Moderate | To verify | Check post-YE payment dates |
| 4 | Audit fee and tax fee accruals to be agreed to engagement letters | Low | To verify | Obtain engagement letters |

## 9. Summary — Proposed Adjustment

If management agrees to post the proposed accruals:

**Journal Entry Required:**

| Account | Debit (RM) | Credit (RM) |
|---------|-----------|------------|
| Salary expense | {{accruals_proposed.salary|rm}} | |
| EPF expense | {{accruals_proposed.epf|rm}} | |
| SOCSO/EIS expense | {{accruals_proposed.socso_eis|rm}} | |
| PCB expense | {{accruals_proposed.pcb|rm}} | |
| Other expenses | {{accruals_proposed.others|rm}} | |
| Accounting fee expense | {{accruals_proposed.accounting_fee|rm}} | |
| Audit fee expense | {{accruals_proposed.audit_fee|rm}} | |
| Tax fee expense | {{accruals_proposed.tax_fee|rm}} | |
| Accruals (current liability) | | {{accruals_proposed.total|rm}} |

**Impact:** Loss for the period would increase by {{accruals_proposed.total|rm}}; total liabilities would increase by the same amount.

## 10. Conclusion

Based on the audit procedures performed:

1. The trial balance as at {{company.financial_year_end}} contains **no accruals or other payables**, which is a significant completeness concern given the company's operations.

2. YYC has identified proposed accruals of {{accruals_proposed.total|rm}} comprising salary, statutory contributions, and professional fee obligations. These accruals **should be recorded** as they represent genuine obligations at year end under MPERS accrual basis accounting.

3. The total proposed accruals exceed the trivial threshold of {{audit.materiality.trivial_threshold|rm}} and are included in the summary of audit differences (F6_Summary_of_Differences.md).

4. **Recommendation:** Management should post the proposed accruals. If not posted, the aggregate impact must be assessed against planning materiality of {{audit.materiality.planning_materiality|rm}} to determine the effect on the audit opinion.

---

| **Prepared by** | **Reviewed by** |
|-----------------|-----------------|
| {{audit.preparer}} | {{audit.reviewer}} |
| Date: {{current_date}} | Date: |
