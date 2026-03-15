# B3 — Walkthrough Notes

| Field | Detail |
|-------|--------|
| **Client** | {{company.name}} |
| **Year End** | {{company.financial_year_end}} |
| **Subject** | Walkthrough of Key Transaction Cycles |
| **W/P Ref** | B3 |
| **Prepared By** | [Preparer] |
| **Date** | [Date] |
| **Reviewed By** | [Reviewer] |

---

## 1. Objective

To obtain an understanding of the entity's transaction processing and key business processes through walkthroughs of significant transaction cycles, in accordance with **ISA 315 (Revised) — Identifying and Assessing the Risks of Material Misstatement**.

Walkthroughs involve tracing a transaction from its origin through the entity's information system to the point where it is reflected in the financial records, including the generation of significant financial report items.

**Cross-reference:** Internal control assessment per **B1**; Risk assessment per **A4**.

---

## 2. Scope of Walkthroughs

Given the entity's nature as a {{company.nature_of_business}} company with limited transaction volumes, walkthroughs were performed on the following key transaction cycles:

| # | Transaction Cycle | Significance | Related WP |
|---|-------------------|-------------|------------|
| 1 | Property Purchase Cycle | Largest asset — total PPE cost of {{sofp.non_current_assets.total_ppe_cost\|rm}} | C1 |
| 2 | Intercompany Fund Transfers | Most significant transaction flow — {{sofp.non_current_liabilities.amount_due_to_holding_company\|rm}} received from holding company | C8, D10 |
| 3 | Operating Expense Payment Cycle | Recurring transaction cycle — total admin expenses of {{soci.administrative_expenses.total_administrative_expenses\|rm}} | E4 |

**Note:** Revenue cycle walkthrough is not performed as the entity has no trading revenue. The only income is interest income of {{soci.other_income.interest_income\|rm}} earned on the RHB Bank account, which is system-generated and requires no manual processing.

---

## 3. Walkthrough 1 — Property Purchase Cycle

### 3.1 Overview

| Attribute | Detail |
|-----------|--------|
| Transaction | Purchase of Double Storey Cluster House at {{company.business_address}} |
| Total cost | {{sofp.non_current_assets.ppe_property_cost\|rm}} (Land: {{sofp.non_current_assets.ppe_land_cost\|rm}}; Building: {{sofp.non_current_assets.ppe_building_cost\|rm}}) |
| Date of purchase | {{ppe_schedule.land.date_of_purchase}} |
| Funding source | Advances from {{related_parties.holding_company.name}} |
| Key documents | Sale & Purchase Agreement, title deed, valuation report (if any), payment vouchers, bank statements |

### 3.2 Process Walkthrough

| Step | Process | Person Responsible | Document / Evidence | Control Point | Observation |
|------|---------|-------------------|--------------------|--------------:|-------------|
| 1 | **Identification of property** | {{directors.director_1.name}} (Director) | Property listing / marketing materials | None — sole director decision | No formal investment appraisal or board resolution. Director identifies and selects property unilaterally. |
| 2 | **Negotiation and agreement** | {{directors.director_1.name}} | Correspondence with vendor / agent | None | Agent fee of {{soci.administrative_expenses.agent_fee\|rm}} paid — indicates use of property agent. |
| 3 | **Execution of S&P Agreement** | {{directors.director_1.name}} + Company secretary | Sale & Purchase Agreement (S&P) | **Legal review** — S&P prepared by lawyers | S&P should detail purchase price breakdown (land vs building), terms, and conditions. Legal fees incurred: {{soci.administrative_expenses.legal_and_professional_fees\|rm}}. |
| 4 | **Payment of deposit** | {{directors.director_1.name}} | Bank transfer / cheque, payment voucher | None — single signatory on bank account | Funds sourced from {{related_parties.holding_company.name}} advances. |
| 5 | **Progressive payments** | {{directors.director_1.name}} | Bank statements, S&P payment schedule | None | All payments directed by director. External accountant records based on bank statements. |
| 6 | **Completion and handover** | Developer / Vendor → Director | Completion notice, keys handover, title transfer | Developer's process | Verify transfer of title / beneficial ownership. |
| 7 | **Recording in books** | External accountant ({{company.accounting_firm}}) | Journal entry, S&P, payment vouchers | None — no review of accounting entries | Accountant records based on documents received. Allocation between land and building per S&P or accountant's assessment. |
| 8 | **Depreciation calculation** | External accountant | Depreciation schedule | None | Building depreciated at 2% SL (charge: {{ppe_schedule.building.depr_charge\|rm}}). Land not depreciated. Rate applied from purchase date. |

### 3.3 Key Observations — Property Purchase

| # | Observation | Risk Implication | Reference |
|---|-------------|-----------------|-----------|
| 1 | No board resolution or formal approval for property purchase of {{sofp.non_current_assets.ppe_property_cost\|rm}} | Director override — transaction not independently authorised | B4, A4 |
| 2 | No independent valuation obtained to support purchase price | Fair value / impairment risk | C1 |
| 3 | Allocation between land and building based on accountant's judgement | Depreciation calculation depends on allocation accuracy | C1 |
| 4 | Entire purchase funded by holding company advances | Going concern dependency, related party terms | D10, F1 |
| 5 | Agent fee of {{soci.administrative_expenses.agent_fee\|rm}} — capitalised or expensed? | Potential measurement issue under MPERS Section 17 | C1, E4 |

---

## 4. Walkthrough 2 — Intercompany Fund Transfers

### 4.1 Overview

| Attribute | Detail |
|-----------|--------|
| Transaction types | (a) Receipts from {{related_parties.holding_company.name}}; (b) Advances to {{related_parties.related_company.name}}; (c) Advance to director |
| Total due to holding company | {{sofp.non_current_liabilities.amount_due_to_holding_company\|rm}} |
| Total due from related company | {{sofp.current_assets.amount_due_from_related_company\|rm}} |
| Total due from director | {{sofp.current_assets.amount_due_from_director\|rm}} |
| Key documents | Bank statements, transfer instructions, loan agreements (if any), board resolutions (if any) |

### 4.2 Process Walkthrough — Receipts from Holding Company

| Step | Process | Person Responsible | Document / Evidence | Control Point | Observation |
|------|---------|-------------------|--------------------|--------------:|-------------|
| 1 | **Funding request** | {{directors.director_1.name}} | Informal — verbal or email request to holding company | None | No formal process for requesting funds. Director communicates directly with holding company. |
| 2 | **Transfer of funds** | {{related_parties.holding_company.name}} | Bank transfer (foreign remittance) | Banking controls only | Funds received into RHB Bank account. |
| 3 | **Bank receipt** | RHB Bank | Bank statement, credit advice | Bank confirmation | Verify amounts and dates against bank statements. |
| 4 | **Recording in books** | External accountant | Journal entry: Dr Bank, Cr Amount due to holding company | None | Accountant records based on bank statement entries. |
| 5 | **Reconciliation** | Not performed | N/A | **None — deficiency** | No regular reconciliation of intercompany balance with {{related_parties.holding_company.name}}. |

### 4.3 Process Walkthrough — Advances to Related Company

| Step | Process | Person Responsible | Document / Evidence | Control Point | Observation |
|------|---------|-------------------|--------------------|--------------:|-------------|
| 1 | **Decision to advance** | {{directors.director_1.name}} | No formal documentation | None | Director directs transfer without documented approval. |
| 2 | **Transfer of funds** | {{directors.director_1.name}} | Online banking transfer | Single signatory | Large transfers (totalling {{sofp.current_assets.amount_due_from_related_company\|rm}}) with no dual authorisation. |
| 3 | **Recording in books** | External accountant | Journal entry: Dr Amount due from related co, Cr Bank | None | Recorded based on bank statements. |
| 4 | **Reconciliation** | Not performed | N/A | **None — deficiency** | No reconciliation with {{related_parties.related_company.name}}. Difference noted per {{related_company_account.abc_related_co.note}}. |

### 4.4 Process Walkthrough — Advance to Director

| Step | Process | Person Responsible | Document / Evidence | Control Point | Observation |
|------|---------|-------------------|--------------------|--------------:|-------------|
| 1 | **Decision to advance** | {{directors.director_1.name}} (self) | No documentation | **None — self-dealing** | Director advances funds to himself. No board approval (sole director). |
| 2 | **Transfer of funds** | {{directors.director_1.name}} | Bank transfer | Single signatory | {{sofp.current_assets.amount_due_from_director\|rm}} transferred. |
| 3 | **Recording in books** | External accountant | Journal entry: Dr Amount due from director, Cr Bank | None | Recorded based on bank statements. |

### 4.5 Key Observations — Intercompany Fund Transfers

| # | Observation | Risk Implication | Reference |
|---|-------------|-----------------|-----------|
| 1 | No formal loan agreements for intercompany balances | Uncertainty on terms (interest, repayment), classification risk | C8, D10 |
| 2 | No intercompany reconciliation performed | Balance differences may exist — confirmed by {{related_company_account.abc_related_co.note}} | C8, H2 |
| 3 | Director advance of {{sofp.current_assets.amount_due_from_director\|rm}} without approval | S228 Companies Act 2016 potential breach — loans to directors | C7, B4 |
| 4 | No dual authorisation for large fund transfers | Risk of unauthorised transfers | B4 |
| 5 | Entire entity funded by {{related_parties.holding_company.name}} ({{sofp.non_current_liabilities.amount_due_to_holding_company\|rm}}) | Going concern dependency | F1 |

---

## 5. Walkthrough 3 — Operating Expense Payment Cycle

### 5.1 Overview

| Attribute | Detail |
|-----------|--------|
| Total administrative expenses | {{soci.administrative_expenses.total_administrative_expenses\|rm}} |
| Key expense categories | Depreciation ({{soci.administrative_expenses.depreciation\|rm}}), secretarial fee ({{soci.administrative_expenses.secretarial_fee\|rm}}), agent fee ({{soci.administrative_expenses.agent_fee\|rm}}), road tax & insurance ({{soci.administrative_expenses.road_tax_and_insurance\|rm}}) |
| Payment method | Bank transfer / online banking |
| Payroll | {{payroll.number_of_employees}} employees; gross payroll of {{payroll.total_gross\|rm}} |
| Key documents | Invoices, receipts, bank statements, payroll records, EPF/SOCSO submissions |

### 5.2 Process Walkthrough — General Expenses

| Step | Process | Person Responsible | Document / Evidence | Control Point | Observation |
|------|---------|-------------------|--------------------|--------------:|-------------|
| 1 | **Incurrence of expense** | {{directors.director_1.name}} / Supplier | Invoice / receipt from supplier | None | Director approves all expenditure informally. |
| 2 | **Approval of payment** | {{directors.director_1.name}} | Verbal approval | **None — no formal approval** | No purchase order system. No formal approval limits or delegated authority. |
| 3 | **Payment** | {{directors.director_1.name}} | Online banking transfer / cheque | Single signatory | All payments authorised by sole director via RHB Bank online banking. |
| 4 | **Document submission to accountant** | {{directors.director_1.name}} | Invoices, receipts, bank statements | None | Director provides source documents to {{company.accounting_firm}} periodically. Completeness risk — documents may be incomplete. |
| 5 | **Recording in books** | External accountant | Journal entry based on source documents | None | Accountant categorises expenses based on invoice descriptions. |
| 6 | **Month-end / year-end review** | Not performed | N/A | **None** | No management review of expense reports or variance analysis. |

### 5.3 Process Walkthrough — Payroll

| Step | Process | Person Responsible | Document / Evidence | Control Point | Observation |
|------|---------|-------------------|--------------------|--------------:|-------------|
| 1 | **Payroll data preparation** | {{directors.director_1.name}} / HR function | Attendance records, salary details | None observed | {{payroll.number_of_employees}} employees — payroll preparation process unclear for a holding company. |
| 2 | **Payroll calculation** | [To be confirmed — internal or outsourced] | Payroll register | [To be confirmed] | Gross payroll: {{payroll.total_gross\|rm}}. EPF employer: {{payroll.total_epf_employer\|rm}}. |
| 3 | **Approval of payroll** | {{directors.director_1.name}} | No formal sign-off | None | Director-approved informally. |
| 4 | **Payment of salaries** | RHB Bank | Bank transfers, payslips | Banking controls | Net payroll: {{payroll.total_net\|rm}}. |
| 5 | **Statutory submissions** | [To be confirmed] | EPF Form A, SOCSO Form 8A, EIS, PCB (Form CP39) | Statutory deadlines | EPF: {{payroll.total_epf_employer\|rm}} employer + {{payroll.total_epf_employee\|rm}} employee. Note: {{payroll.note}} |
| 6 | **Recording in books** | External accountant | Journal entries based on payroll data | None | Payroll expense recorded based on payroll register and bank statements. |

### 5.4 Key Observations — Operating Expenses

| # | Observation | Risk Implication | Reference |
|---|-------------|-----------------|-----------|
| 1 | No formal expense approval process | Unauthorised expenditure risk | B4 |
| 2 | Single signatory for all payments | No compensating control for payment authorisation | B4 |
| 3 | {{payroll.number_of_employees}} employees for a property holding company | Unusual — holding companies typically have minimal staff. May relate to another business activity. Verify employee existence and business rationale. | E4, H2 |
| 4 | Completeness of source documents not verifiable | Expense understatement / cutoff risk | E4 |
| 5 | Payroll compliance issue noted | {{payroll.note}} | E4, H2 |
| 6 | No management review of financial information | Error detection risk | B4 |

---

## 6. Summary of Walkthrough Findings

### 6.1 Common Control Weaknesses Across All Cycles

| Weakness | Cycles Affected | ISA Implication |
|----------|----------------|-----------------|
| No segregation of duties | All three | ISA 315 — compensating controls from external accountant only |
| No formal approval process | All three | ISA 315 — increased RMM at assertion level |
| No independent review or reconciliation | All three | ISA 240 — management override risk elevated |
| Sole director makes and approves all transactions | All three | ISA 315 — director-dominated control environment |
| External accountant dependency | All three | ISA 315 — reliance on service organisation |

### 6.2 Impact on Audit Approach

| Cycle | Impact | Audit Response |
|-------|--------|----------------|
| Property Purchase | No controls to rely on | Extended substantive: vouch to S&P, verify title, independent valuation consideration, confirm funding source |
| Intercompany Transfers | No controls, no reconciliation | Extended substantive: direct confirmation with counterparties, reconciliation, review terms, assess recoverability |
| Operating Expenses | No controls over authorisation or completeness | Substantive testing of expense sample, payroll verification against EPF/SOCSO, analytical review |

---

## 7. Conclusion

Walkthroughs of the three key transaction cycles confirm that {{company.name}} operates with **minimal formal controls**, consistent with the ICQ assessment in **B1**. The entity is heavily reliant on:

1. The sole director ({{directors.director_1.name}}) for all transaction authorisation
2. The external accountant ({{company.accounting_firm}}) for financial recording and reporting
3. The holding company ({{related_parties.holding_company.name}}) for all funding

**Audit implications:**
- **Fully substantive approach** confirmed — no reliance on internal controls
- **Extended related party procedures** required given the volume and significance of intercompany transactions
- **Management override risk** elevated — addressed through journal entry testing in **B2**
- **Control deficiencies** to be communicated to management — documented in **B4** (ISA 265)

**W/P Cross-References:**
- A4 — Risk Assessment
- B1 — Internal Control Questionnaire
- B2 — Journal Entry Testing
- B4 — Control Deficiencies Report
- C1 — PPE
- C7 — Other Receivables
- C8 — Related Party Transactions
- C9 — Cash and Bank
- D10 — Related Party Payables
- E4 — Administrative Expenses
- F1 — Going Concern
- H2 — Query Log
