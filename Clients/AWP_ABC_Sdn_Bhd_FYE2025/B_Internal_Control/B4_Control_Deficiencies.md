# B4 — Control Deficiencies and Recommendations

| Field | Detail |
|-------|--------|
| **Client** | {{company.name}} |
| **Year End** | {{company.financial_year_end}} |
| **Subject** | Summary of Internal Control Deficiencies — ISA 265 |
| **W/P Ref** | B4 |
| **Prepared By** | [Preparer] |
| **Date** | [Date] |
| **Reviewed By** | [Reviewer] |

---

## 1. Objective

To summarise internal control deficiencies identified during the audit of {{company.name}} and to evaluate whether they constitute **significant deficiencies** that should be communicated to those charged with governance in accordance with **ISA 265 — Communicating Deficiencies in Internal Control to Those Charged with Governance and Management**.

**ISA 265.8** — The auditor shall communicate in writing significant deficiencies in internal control identified during the audit to those charged with governance on a timely basis.

**ISA 265.9** — The auditor shall also communicate to management deficiencies in internal control that are of sufficient importance to merit management's attention.

**Cross-reference:** ICQ assessment per **B1**; Walkthroughs per **B3**; Risk assessment per **A4**.

---

## 2. Entity Context

| Factor | Detail |
|--------|--------|
| Entity | {{company.name}} — {{company.nature_of_business}} |
| Framework | {{company.reporting_framework}} |
| Period | {{company.period_covered}} |
| Size | Total assets: {{sofp.total_assets\|rm}}; {{payroll.number_of_employees}} employees |
| Management | Sole director: {{directors.director_1.name}} |
| Accounting | Outsourced to {{company.accounting_firm}} |
| First year audit | Yes |

**Note:** The deficiencies identified below are assessed in the context of a small, owner-managed entity. While many are expected for an entity of this size, they nonetheless represent risks that should be communicated per ISA 265.

---

## 3. Classification Framework

| Classification | ISA 265 Definition | Communication Required |
|----------------|--------------------|-----------------------|
| **Significant Deficiency** | A deficiency or combination of deficiencies in internal control that, in the auditor's professional judgement, is of sufficient importance to merit the attention of those charged with governance (ISA 265.6(b)) | Written communication to those charged with governance (ISA 265.8) |
| **Other Deficiency** | A deficiency that does not rise to the level of a significant deficiency but merits management's attention | Communication to management (ISA 265.9) |

---

## 4. Schedule of Control Deficiencies

### Deficiency 1: Lack of Segregation of Duties

| Attribute | Detail |
|-----------|--------|
| **Reference** | B4-01 |
| **Classification** | **Significant Deficiency** |
| **Source** | B1 (ICQ), B3 (Walkthroughs) |
| **Description** | {{directors.director_1.name}}, as sole director, has unrestricted access to all company assets, authorises all transactions, and has the ability to direct the recording of transactions by the external accountant. There is no segregation between custody, authorisation, and recording functions. |
| **Risk** | Misappropriation of assets, unauthorised transactions, or errors may occur and not be detected on a timely basis. Management override of controls (ISA 240 presumed risk). |
| **Affected areas** | All financial statement line items. Specifically: bank balances ({{sofp.current_assets.cash_and_bank_balances\|rm}}), intercompany balances (due from related co: {{sofp.current_assets.amount_due_from_related_company\|rm}}; due to holding co: {{sofp.non_current_liabilities.amount_due_to_holding_company\|rm}}), PPE ({{sofp.non_current_assets.total_ppe_nbv\|rm}}). |
| **Recommendation** | (1) Implement dual bank signatories or require holding company co-approval for transactions above a defined threshold. (2) Engage an independent party (e.g., holding company representative) to review and approve significant transactions. (3) Consider appointing an additional director. |
| **Management Response** | [To be obtained] |
| **Audit Response** | Fully substantive audit approach adopted. Extended testing on all material balances. Journal entry testing performed (B2). |

---

### Deficiency 2: Director-Dominated Management Without Independent Oversight

| Attribute | Detail |
|-----------|--------|
| **Reference** | B4-02 |
| **Classification** | **Significant Deficiency** |
| **Source** | B1 (ICQ), B3 (Walkthroughs) |
| **Description** | {{directors.director_1.name}} is the sole director and effectively sole management of {{company.name}}. There is no board of directors to provide oversight, no audit committee, and no independent review of management decisions. The sole shareholder ({{related_parties.holding_company.name}}) is a foreign entity with limited direct oversight of Malaysian operations. |
| **Risk** | Decisions may not be in the best interest of the company. Fraud risk elevated due to lack of governance oversight. Related party transactions may not be conducted at arm's length. |
| **Affected areas** | All areas — particularly related party transactions, director's remuneration and advances, strategic decisions (property acquisition). |
| **Recommendation** | (1) Consider appointing at least one additional director to provide oversight. (2) Establish periodic reporting to {{related_parties.holding_company.name}} on financial performance and significant transactions. (3) Implement a formal approval matrix requiring holding company sign-off for transactions above a specified threshold. |
| **Management Response** | [To be obtained] |
| **Audit Response** | Enhanced professional scepticism applied. Extended related party procedures. Direct confirmation with holding company on significant balances and transactions. |

---

### Deficiency 3: No Formal Approval Process for Expenditure and Transactions

| Attribute | Detail |
|-----------|--------|
| **Reference** | B4-03 |
| **Classification** | **Significant Deficiency** |
| **Source** | B3 (Walkthrough — all cycles) |
| **Description** | There is no formal approval framework for expenditure or transactions. No purchase order system, no delegated authority limits, no written approval for significant purchases. The property acquisition ({{sofp.non_current_assets.ppe_property_cost\|rm}}), motor vehicle purchase ({{sofp.non_current_assets.ppe_motor_vehicle_cost\|rm}}), and intercompany advances ({{sofp.current_assets.amount_due_from_related_company\|rm}}) were all approved solely by the director without documented authorisation or board resolution. |
| **Risk** | Unauthorised or uncommercial transactions may be entered into. Difficulty demonstrating propriety of transactions. |
| **Affected areas** | PPE additions ({{ppe_schedule.total.additions\|rm}}), operating expenses ({{soci.administrative_expenses.total_administrative_expenses\|rm}}), intercompany transfers. |
| **Recommendation** | (1) Prepare board resolutions / written resolutions for all significant transactions (e.g., above {{audit.materiality.performance_materiality\|rm}}). (2) Implement a formal delegation of authority matrix. (3) Maintain a purchase order / approval system for recurring expenditure. |
| **Management Response** | [To be obtained] |
| **Audit Response** | Substantive vouching of significant transactions to underlying documentation (S&P agreements, invoices, contracts). |

---

### Deficiency 4: Non-Reconciliation of Intercompany Balances

| Attribute | Detail |
|-----------|--------|
| **Reference** | B4-04 |
| **Classification** | **Significant Deficiency** |
| **Source** | B3 (Walkthrough — intercompany cycle) |
| **Description** | No regular reconciliation is performed between {{company.name}} and its related parties ({{related_parties.holding_company.name}} and {{related_parties.related_company.name}}). The intercompany balances are the most significant items on the balance sheet (due to holding company: {{sofp.non_current_liabilities.amount_due_to_holding_company\|rm}}; due from related company: {{sofp.current_assets.amount_due_from_related_company\|rm}}). A difference has already been identified in the related company balance: {{related_company_account.abc_related_co.note}}. |
| **Risk** | Material misstatement due to unreconciled differences. Transactions may be recorded by one party but not the other. Completeness and accuracy of intercompany balances cannot be assured. |
| **Affected areas** | Amount due to {{related_parties.holding_company.name}} ({{sofp.non_current_liabilities.amount_due_to_holding_company\|rm}}), Amount due from {{related_parties.related_company.name}} ({{sofp.current_assets.amount_due_from_related_company\|rm}}). |
| **Recommendation** | (1) Perform monthly intercompany reconciliations with both {{related_parties.holding_company.name}} and {{related_parties.related_company.name}}. (2) Investigate and resolve the current difference promptly. (3) Establish a confirmation process at each reporting date. |
| **Management Response** | [To be obtained] |
| **Audit Response** | Direct confirmation with counterparties. Independent reconciliation of intercompany balances. Difference of RM 8,100 raised as audit query (H2). |

---

### Deficiency 5: Director Advance — Potential S228 Companies Act 2016 Non-Compliance

| Attribute | Detail |
|-----------|--------|
| **Reference** | B4-05 |
| **Classification** | **Significant Deficiency** |
| **Source** | B2 (Journal entry testing), B3 (Walkthrough — intercompany cycle) |
| **Description** | An advance of {{sofp.current_assets.amount_due_from_director\|rm}} was made to {{directors.director_1.name}} (Director). Under **S228 of the Companies Act 2016**, a company shall not make a loan to its director or enter into any guarantee or provide any security in connection with a loan made by any person to a director, subject to certain exceptions. No documentation was identified to support that this advance falls within any permitted exception. |
| **Risk** | Non-compliance with the Companies Act 2016. Potential penalties and personal liability for the director. This may constitute a **reportable irregularity**. |
| **Affected areas** | Amount due from director ({{sofp.current_assets.amount_due_from_director\|rm}}), director's account. |
| **Recommendation** | (1) Obtain legal opinion on whether the advance complies with S228 exceptions. (2) If non-compliant, arrange for immediate repayment by the director. (3) Document the nature and terms of the advance. (4) Consider disclosure requirements under MPERS Section 33 — Related Party Disclosures. |
| **Management Response** | [To be obtained] |
| **Audit Response** | Query raised (H2). Legal confirmation to be obtained. Disclosure assessment for financial statements. Consider implications for auditor's report if non-compliance confirmed. |

---

### Deficiency 6: No Formal Review of Financial Reporting

| Attribute | Detail |
|-----------|--------|
| **Reference** | B4-06 |
| **Classification** | **Other Deficiency** |
| **Source** | B1 (ICQ) |
| **Description** | There is no process for management review of financial reports, trial balance, or management accounts. The external accountant ({{company.accounting_firm}}) prepares financial records, but there is no evidence that the director reviews the output for accuracy and completeness. |
| **Risk** | Errors in financial recording may not be detected on a timely basis. Management may not have adequate understanding of the entity's financial position. |
| **Affected areas** | All financial statement line items. |
| **Recommendation** | (1) Implement quarterly review of management accounts by the director. (2) Director to sign off on reviewed financial reports. (3) External accountant to present financial summary to director at each reporting period. |
| **Management Response** | [To be obtained] |
| **Audit Response** | Substantive analytical review performed. All material balances verified to supporting documentation. |

---

### Deficiency 7: Payroll Controls — Employee Existence and Statutory Compliance

| Attribute | Detail |
|-----------|--------|
| **Reference** | B4-07 |
| **Classification** | **Other Deficiency** |
| **Source** | B3 (Walkthrough — operating expense cycle) |
| **Description** | The entity has {{payroll.number_of_employees}} employees on payroll (total gross: {{payroll.total_gross\|rm}}) despite being a property investment/holding company. This is unusual and raises questions about the business rationale. Additionally, {{payroll.note}} |
| **Risk** | Ghost employees, misallocation of costs from related entities, non-compliance with EPF Act 1991 and SOCSO Act 1969. |
| **Affected areas** | Payroll expenses ({{payroll.total_gross\|rm}}), EPF ({{payroll.total_epf_employer\|rm}}), SOCSO ({{payroll.total_socso_employer\|rm}}), accrued salary ({{other_creditors_accruals.accruals.salary\|rm}}). |
| **Recommendation** | (1) Verify existence and business purpose of all {{payroll.number_of_employees}} employees. (2) Ensure all employees are registered with EPF and SOCSO. (3) Review employment contracts for terms and conditions. (4) If employees relate to another business, ensure proper cost allocation or recharge arrangement. |
| **Management Response** | [To be obtained] |
| **Audit Response** | Payroll verification procedures. Cross-check EPF/SOCSO records against employee listing. Query raised (H2). |

---

### Deficiency 8: Absence of Formal Agreements for Related Party Transactions

| Attribute | Detail |
|-----------|--------|
| **Reference** | B4-08 |
| **Classification** | **Other Deficiency** |
| **Source** | B3 (Walkthrough — intercompany cycle) |
| **Description** | No formal loan agreements or intercompany agreements were identified for the significant related party balances: amount due to {{related_parties.holding_company.name}} ({{sofp.non_current_liabilities.amount_due_to_holding_company\|rm}}) and amount due from {{related_parties.related_company.name}} ({{sofp.current_assets.amount_due_from_related_company\|rm}}). Terms such as interest rate, repayment schedule, and subordination are undocumented. |
| **Risk** | Uncertainty over classification (current vs non-current), measurement (fair value adjustment if interest-free), and going concern assessment. Potential tax implications (transfer pricing). |
| **Affected areas** | All related party balances and related disclosures under MPERS Section 33. |
| **Recommendation** | (1) Execute formal loan agreements documenting terms for all intercompany balances. (2) Include terms on interest, repayment, subordination, and security. (3) Obtain holding company letter of support for going concern purposes. (4) Consider transfer pricing implications (Income Tax Act 1967, S140A). |
| **Management Response** | [To be obtained] |
| **Audit Response** | Request formal documentation of terms. Obtain holding company letter of support. Assess fair value implications under MPERS. Refer C8, D10, F1. |

---

## 5. Summary of Deficiencies

| Ref | Deficiency | Classification | ISA 265 Communication |
|-----|-----------|---------------|----------------------|
| B4-01 | Lack of segregation of duties | **Significant** | Written — to those charged with governance |
| B4-02 | Director-dominated management | **Significant** | Written — to those charged with governance |
| B4-03 | No formal approval process | **Significant** | Written — to those charged with governance |
| B4-04 | Non-reconciliation of intercompany balances | **Significant** | Written — to those charged with governance |
| B4-05 | Director advance — S228 potential breach | **Significant** | Written — to those charged with governance |
| B4-06 | No review of financial reporting | Other | Written — to management |
| B4-07 | Payroll controls and compliance | Other | Written — to management |
| B4-08 | No formal related party agreements | Other | Written — to management |

**Total: 5 significant deficiencies + 3 other deficiencies**

---

## 6. Communication Plan

| Action | Recipient | Timing | Template |
|--------|-----------|--------|----------|
| Management representation letter (F7) | {{directors.director_1.name}} | Before audit opinion | T7 |
| Management letter / internal control report | {{directors.director_1.name}} and {{related_parties.holding_company.name}} | Within 60 days of audit completion | T11 |
| Verbal communication of significant deficiencies | {{directors.director_1.name}} | During audit fieldwork | N/A |

Per ISA 265.11, the communication includes:
- A description of the deficiencies and an explanation of their potential effects
- Sufficient information to enable those charged with governance to understand the context
- A statement that the purpose is not to identify all deficiencies or express an opinion on the effectiveness of internal control

---

## 7. Impact on Audit Report

| Deficiency | Potential Audit Report Impact |
|------------|-------------------------------|
| B4-05 (S228 director advance) | If confirmed as non-compliance: consider ISA 250 reporting obligations. May result in emphasis of matter or qualification if material and not resolved. Amount ({{sofp.current_assets.amount_due_from_director\|rm}}) is below PM — unlikely to affect opinion unless systemic. |
| B4-04 (Intercompany differences) | If unresolved: potential misstatement. Amount of difference to be quantified and assessed against trivial threshold ({{audit.materiality.trivial_threshold\|rm}}) and PM ({{audit.materiality.performance_materiality\|rm}}). |
| All deficiencies collectively | Support the going concern material uncertainty disclosure. The combination of weak controls, sole director dependency, and negative equity ({{sofp.equity.total_equity\|rm}}) contributes to the overall risk profile. |

---

## 8. Conclusion

The internal control deficiencies identified are consistent with expectations for a small, owner-managed entity. However, **five significant deficiencies** have been identified that require written communication to those charged with governance per ISA 265.

The most critical concerns are:
1. The **director advance** (B4-05) which raises potential Companies Act 2016 compliance issues
2. The **non-reconciliation of intercompany balances** (B4-04) with a known difference to be investigated
3. The overall **lack of segregation of duties** (B4-01) combined with director-dominated management (B4-02)

These deficiencies have been factored into the audit approach:
- Fully substantive testing on all material balances
- Extended related party procedures
- Enhanced professional scepticism throughout the engagement
- Management letter to be issued recommending improvements

**W/P Cross-References:**
- A4 — Risk Assessment
- B1 — Internal Control Questionnaire
- B2 — Journal Entry Testing
- B3 — Walkthrough Notes
- C1 — PPE
- C7 — Other Receivables
- C8 — Related Party Transactions
- C9 — Cash and Bank
- D10 — Related Party Payables
- E4 — Administrative Expenses
- F1 — Going Concern
- F7 — Management Representation Letter
- H2 — Query Log
