# B1 — Internal Control Questionnaire (ICQ)

| Field | Detail |
|-------|--------|
| **Client** | {{company.name}} |
| **Year End** | {{company.financial_year_end}} |
| **Subject** | Internal Control Questionnaire |
| **W/P Ref** | B1 |
| **Prepared By** | [Preparer] |
| **Date** | [Date] |
| **Reviewed By** | [Reviewer] |

---

## 1. Objective

To obtain an understanding of the entity's internal control environment relevant to the audit, in accordance with **ISA 315 (Revised) — Identifying and Assessing the Risks of Material Misstatement** and to evaluate the design and implementation of controls.

**Cross-reference:** Risk assessment per **A4 — Risk Assessment Working Paper**.

---

## 2. Entity Overview for Internal Control Assessment

| Factor | Assessment |
|--------|------------|
| Entity type | {{company.nature_of_business}} — private limited company |
| Reporting framework | {{company.reporting_framework}} |
| Period covered | {{company.period_covered}} |
| First year audit | Yes — no prior year audit history |
| Director | {{directors.director_1.name}} (sole director) |
| Total assets | {{sofp.total_assets\|rm}} |
| Number of employees | {{payroll.number_of_employees}} |
| Planning materiality | {{audit.materiality.planning_materiality\|rm}} |
| Performance materiality | {{audit.materiality.performance_materiality\|rm}} |

**Small Entity Considerations (ISA 315.A5):** Given the entity's size, many controls are informal and owner/director-managed. Formal documentation of controls may not exist. The assessment below considers what is appropriate for an entity of this nature and scale.

---

## 3. Control Environment

| # | Question | Yes / No / N/A | Comments |
|---|----------|-----------------|----------|
| 3.1 | Is there a formal organisational structure with defined reporting lines? | No | Small entity — sole director ({{directors.director_1.name}}) oversees all operations. No formal organisational chart. |
| 3.2 | Are there written policies and procedures for financial reporting? | No | Financial records maintained by external accountant ({{company.accounting_firm}}). No internal accounting policies documented. |
| 3.3 | Does management demonstrate commitment to integrity and ethical values? | Unable to assess fully | First year audit. No evidence of ethical code. Director is sole management personnel. |
| 3.4 | Is there appropriate segregation of duties? | No | **Significant deficiency** — sole director has custody, authorisation, and recording access. Compensation: external accountant prepares financial records. Refer **B4**. |
| 3.5 | Are there qualified personnel responsible for financial reporting? | Partially | External accounting firm ({{company.accounting_firm}}) handles bookkeeping and tax. No internal finance staff observed. |
| 3.6 | Is the company secretary independent of management? | Yes | {{company.company_secretary}} — external firm. |
| 3.7 | Is there an audit committee or board oversight? | No | Single director entity — no audit committee. Not required under Companies Act 2016 for private companies. |
| 3.8 | Is the entity subject to regulatory oversight beyond SSM? | No | No special licensing requirements identified for property investment/holding activities. |

**Control Environment Assessment: WEAK** — Director-dominated with no formal control framework. Expected for an entity of this size. Substantive audit approach adopted per A4.

---

## 4. Entity's Risk Assessment Process

| # | Question | Yes / No / N/A | Comments |
|---|----------|-----------------|----------|
| 4.1 | Does management have a formal process for identifying business risks? | No | No formal risk assessment process. Director manages risks informally. |
| 4.2 | Has management identified risks related to financial reporting? | No | No documented risk assessment. External accountant mitigates some financial reporting risk through preparation of accounts. |
| 4.3 | Has management assessed the risk of fraud? | No | No formal fraud risk assessment. Single director has override capability. Refer ISA 240 considerations in **B2**. |
| 4.4 | Are there procedures to respond to identified risks? | N/A | No formal risk identification process in place. |
| 4.5 | Has management considered going concern risks? | Not formally | Entity has negative equity of {{sofp.equity.total_equity\|rm}} and is dependent on funding from {{related_parties.holding_company.name}}. No formal going concern assessment prepared by management. Refer **F1**. |

**Risk Assessment Process: NOT ESTABLISHED** — No formal risk assessment framework. Reliance on director judgement.

---

## 5. Information Systems Relevant to Financial Reporting

| # | Question | Yes / No / N/A | Comments |
|---|----------|-----------------|----------|
| 5.1 | What accounting software is used? | N/A | External accountant maintains records. Software used by {{company.accounting_firm}} — to be confirmed. |
| 5.2 | Are there controls over access to accounting records? | Partially | Records maintained externally by {{company.accounting_firm}}. Director has access to bank accounts. |
| 5.3 | Is there a formal chart of accounts? | Yes | Standard chart of accounts maintained by external accountant. |
| 5.4 | Are journal entries subject to review and approval? | No | Journal entries posted by external accountant without formal director approval. Entries are posted based on source documents provided by director. |
| 5.5 | Are bank reconciliations prepared regularly? | Yes | Prepared by {{company.accounting_firm}} as part of bookkeeping service. Bank balance at period end: {{sofp.current_assets.cash_at_bank\|rm}} (RHB Bank). |
| 5.6 | Is there a backup process for financial data? | Unable to assess | Data held by external accountant. Backup procedures of {{company.accounting_firm}} not assessed. |
| 5.7 | Are source documents (invoices, receipts, contracts) retained? | Partially | Director provides documents to external accountant. Completeness of documentation to be verified during substantive testing. |

**Information Systems Assessment: BASIC** — External accountant serves as primary accounting information system. Limited internal record-keeping.

---

## 6. Control Activities

| # | Question | Yes / No / N/A | Comments |
|---|----------|-----------------|----------|
| 6.1 | Are payments subject to dual authorisation? | No | Sole director authorises all payments. No dual signatory requirement observed. |
| 6.2 | Are purchase orders / contracts approved before commitment? | No formal process | Director makes all purchasing decisions. Property purchase ({{sofp.non_current_assets.ppe_property_cost\|rm}}) and motor vehicle ({{sofp.non_current_assets.ppe_motor_vehicle_cost\|rm}}) approved by director. S&P agreement reviewed. |
| 6.3 | Are payroll records reviewed and approved? | Not formally | {{payroll.number_of_employees}} employees on payroll. Payroll processed — approval process not documented. |
| 6.4 | Are related party transactions monitored and approved? | No | Significant related party balances exist: Amount due from {{related_parties.related_company.name}} of {{sofp.current_assets.amount_due_from_related_company\|rm}}; Amount due to {{related_parties.holding_company.name}} of {{sofp.non_current_liabilities.amount_due_to_holding_company\|rm}}. No formal approval process. Refer **C8**. |
| 6.5 | Are fixed asset additions properly authorised? | No formal process | Total PPE additions of {{ppe_schedule.total.additions\|rm}} during the period. Director approval only — no independent verification. |
| 6.6 | Is there physical security over assets? | Partially | Property at {{company.business_address}}. Motor vehicle registered and insured (insurance cost: {{soci.administrative_expenses.road_tax_and_insurance\|rm}}). |
| 6.7 | Are intercompany balances reconciled regularly? | Not confirmed | Balance due from related company: {{sofp.current_assets.amount_due_from_related_company\|rm}}. Reconciliation status unknown — potential difference noted. Refer **C8**. |
| 6.8 | Are bank accounts subject to regular reconciliation? | Yes | Performed by external accountant. Period-end bank balance: {{sofp.current_assets.cash_at_bank\|rm}} per bank statement, reconciled. Refer **C9**. |

**Control Activities Assessment: MINIMAL** — Sole director-managed. No independent verification or approval layers.

---

## 7. Monitoring of Controls

| # | Question | Yes / No / N/A | Comments |
|---|----------|-----------------|----------|
| 7.1 | Does management review financial reports regularly? | Not formally | External accountant may provide periodic reports. No evidence of regular management review of financial data. |
| 7.2 | Are there periodic reviews of internal controls? | No | No internal audit function. No management review of control effectiveness. |
| 7.3 | Are exceptions and variances investigated? | Not formally | Director may review significant items informally. No documented exception reporting process. |
| 7.4 | Are external audit findings acted upon? | N/A | First year audit — no prior findings. |

**Monitoring Assessment: NOT ESTABLISHED** — No formal monitoring activities. Sole reliance on external accountant's work.

---

## 8. Overall Internal Control Assessment

| Component | Rating | Key Concern |
|-----------|--------|-------------|
| Control Environment | **Weak** | Director-dominated, no formal structure |
| Risk Assessment Process | **Not Established** | No formal process |
| Information Systems | **Basic** | External accountant-dependent |
| Control Activities | **Minimal** | No segregation of duties, no dual authorisation |
| Monitoring | **Not Established** | No ongoing or separate evaluations |

### Overall Assessment: **WEAK — Substantive Approach Required**

Given the weak internal control environment, we will adopt a **fully substantive audit approach** for all material account balances. No reliance will be placed on internal controls (controls testing approach not adopted).

This assessment is consistent with:
- The risk assessment documented in **A4**
- The entity's profile as a small, director-managed property investment company
- ISA 315 requirements for understanding the control environment

---

## 9. Impact on Audit Strategy

| Area | Approach | Rationale |
|------|----------|-----------|
| PPE ({{sofp.non_current_assets.total_ppe_nbv\|rm}}) | Substantive — vouch to S&P, inspect title, recalculate depreciation | No controls over asset additions/disposals |
| Bank ({{sofp.current_assets.cash_and_bank_balances\|rm}}) | Substantive — bank confirmation, reconciliation review | External reconciliation only |
| Related party balances | Extended procedures — confirm with counterparties, review terms | No monitoring of intercompany balances |
| Director advance ({{sofp.current_assets.amount_due_from_director\|rm}}) | Substantive — confirm, review S228 compliance | Director self-dealing risk |
| Expenses ({{soci.administrative_expenses.total_administrative_expenses\|rm}}) | Substantive — vouch sample to supporting documents | No approval controls |
| Payroll ({{payroll.total_gross\|rm}} gross) | Substantive — vouch to EPF/SOCSO submissions, verify employee existence | No formal approval process |

---

## 10. Conclusion

Based on our assessment of the internal control environment of {{company.name}}, the entity has a **weak control environment** consistent with a small, director-managed entity. This is not unusual for a private company of this size in Malaysia.

**Key implications for the audit:**
1. **Fully substantive approach** adopted — no reliance on controls
2. **Significant deficiencies** identified and reported in **B4** (to be communicated to management per ISA 265)
3. **Fraud risk considerations** elevated due to management override — refer **B2** (ISA 240)
4. **Risk assessment** updated in **A4** to reflect weak control environment

**W/P Cross-References:**
- A4 — Risk Assessment
- B2 — Journal Entry Testing (ISA 240)
- B3 — Walkthrough Notes
- B4 — Control Deficiencies Report
