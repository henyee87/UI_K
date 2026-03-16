# B3 - Walkthrough of Key Transaction Cycles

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

To perform walkthroughs of significant transaction cycles to confirm our understanding of the transaction flows and identify the points at which misstatements could occur, in accordance with ISA 315 (Revised) paragraphs 18-24.

## 2. Scope

Given the nature of {{company.name}} as a small owner-managed investment/property holding entity with no revenue, the following transaction cycles are relevant:

| Cycle | Relevance | Walkthrough Required |
|-------|-----------|---------------------|
| Revenue | N/A — no revenue during the period | No |
| Purchases/Expenditure | Moderate — admin expenses of {{soci.administrative_expenses|rm}} | Yes |
| Payroll | Moderate — 10 employees | Yes |
| Cash and Banking | High — all transactions flow through bank | Yes |
| Related Party Transactions | High — material RPT balances | Covered under Cash and Banking |
| Property Acquisition | High — material one-off transactions | Yes (one-off) |

---

## 3. Walkthrough 1 — Purchases / Expenditure Cycle

### 3.1 Transaction Selected

| Detail | Value |
|--------|-------|
| **Transaction** | [SELECT EXPENSE TRANSACTION — e.g., Secretarial Fee to {{company.company_secretary}}] |
| **Amount** | [AMOUNT] |
| **GL Code** | [CODE — e.g., 9S2-0000] |
| **Date** | [DATE] |

### 3.2 Process Flow

```
Director identifies need → Contact supplier → Supplier provides quotation/invoice
     ↓
Director approves (verbal/WhatsApp) → No formal PO raised
     ↓
Supplier delivers service/goods → No formal GRN process
     ↓
Invoice received → Director reviews → Approves payment
     ↓
Director initiates bank transfer (online banking) → Single signatory
     ↓
Invoice and bank transfer details sent to outsourced accountant ({{company.accountant}})
     ↓
Accountant posts to accounting system → JE recorded in GL
```

### 3.3 Controls Identified at Each Stage

| Stage | Control Point | Control in Place? | Assessment |
|-------|--------------|-------------------|------------|
| **Initiation** | Formal purchase request | No | Director decides unilaterally |
| **Authorisation** | Approved PO/quote comparison | No | No formal PO system |
| **Receipt** | 3-way match (PO-DO-Invoice) | No | Director verifies informally |
| **Payment** | Dual signatory / payment authorisation | No | Single signatory on bank account |
| **Recording** | Timely recording in correct period | Partial | Accountant posts based on documents received |
| **Reconciliation** | Monthly AP reconciliation | No | No formal AP subledger for this entity |

### 3.4 Points Where Misstatements Could Occur

| Point | Assertion at Risk | Nature of Potential Misstatement |
|-------|-------------------|--------------------------------|
| No PO system | Occurrence, Accuracy | Unauthorised or fictitious purchases could be recorded |
| No 3-way match | Occurrence, Accuracy | Payments may not match services/goods received |
| Single signatory | Occurrence | Unauthorised payments could be made |
| Delayed recording | Cut-off, Completeness | Transactions may be recorded in wrong period |
| Informal tracking of supplier advances | Classification, Valuation | Advances/overpayments may not be properly identified (see DE Creative Art Design — {{sofp.other_receivables|rm}}) |

### 3.5 Conclusion on Purchases Cycle

Controls over the purchases cycle are **weak and informal**. A fully substantive approach will be adopted. Testing will focus on:
- Vouching significant expenses to supporting documentation
- Verifying payments to bank statements
- Cut-off testing at period end
- Analytical review of expense categories

---

## 4. Walkthrough 2 — Payroll Cycle

### 4.1 Transaction Selected

| Detail | Value |
|--------|-------|
| **Transaction** | [SELECT PAYROLL ENTRY — e.g., May 2025 payroll for 10 employees] |
| **Amount** | [GROSS SALARY AMOUNT] |
| **GL Code** | [CODE — e.g., salary expense] |
| **Date** | [DATE] |

### 4.2 Process Flow

```
Director manages hiring and salary decisions
     ↓
Monthly payroll data compiled (attendance, salary rates)
     ↓
Outsourced accountant ({{company.accountant}}) computes payroll
     ↓
Director reviews and approves payroll summary
     ↓
Director initiates salary transfers via online banking → Single signatory
     ↓
Statutory deductions computed:
  - EPF (employer + employee)
  - SOCSO/EIS
  - PCB (income tax)
     ↓
Accountant posts payroll JE to GL
     ↓
Statutory contributions remitted to respective bodies
```

### 4.3 Controls Identified at Each Stage

| Stage | Control Point | Control in Place? | Assessment |
|-------|--------------|-------------------|------------|
| **Hiring** | Formal offer letter/employment contract | [TO BE CONFIRMED] | Director manages directly |
| **Salary changes** | Written authorisation for changes | No | Director decides verbally |
| **Computation** | Independent payroll computation | Partial | Outsourced accountant computes |
| **Approval** | Formal sign-off on payroll | No | Director reviews informally |
| **Payment** | Dual authorisation for payroll transfers | No | Single signatory |
| **Statutory** | Timely remittance of EPF/SOCSO/EIS/PCB | [TO BE CONFIRMED] | Verify compliance |
| **Reconciliation** | Payroll-to-GL reconciliation | No | No formal reconciliation |

### 4.4 Points Where Misstatements Could Occur

| Point | Assertion at Risk | Nature of Potential Misstatement |
|-------|-------------------|--------------------------------|
| No formal employment records | Occurrence | Ghost employees could exist |
| No written salary authorisation | Accuracy | Salaries may differ from agreed terms |
| Single signatory for payroll | Occurrence | Unauthorised payments to employees |
| No payroll-GL reconciliation | Completeness, Accuracy | Payroll charges may not reconcile to GL |
| Statutory compliance | Compliance | Late/incorrect statutory contributions |

### 4.5 Conclusion on Payroll Cycle

Controls over the payroll cycle are **weak**. Key risks relate to lack of segregation and informal approval processes. Testing will include:
- Verify employee existence (IC copies, employment contracts)
- Recalculate salary for selected months
- Verify statutory deduction computations
- Confirm bank transfers to employee accounts
- Note: Payroll amounts are not separately disclosed in TB — likely included within amounts funded by holding company

---

## 5. Walkthrough 3 — Cash and Banking Cycle

### 5.1 Transaction Selected

| Detail | Value |
|--------|-------|
| **Transaction** | [SELECT BANK TRANSACTION — e.g., property acquisition payment] |
| **Amount** | [AMOUNT] |
| **Bank** | {{bank.bank_name}} |
| **Date** | [DATE] |

### 5.2 Process Flow — Receipts

```
Holding company (ABC Holding Co., Ltd) transfers funds → {{bank.bank_name}} account
     ↓
Bank credits company account → Bank statement received
     ↓
Director/accountant identifies receipt
     ↓
Outsourced accountant records in GL:
  Dr: Cash at Bank (310-1000)
  Cr: Amount Due to Holding Company (450-0002)
     ↓
Monthly bank reconciliation prepared by outsourced accountant
```

### 5.3 Process Flow — Payments

```
Director identifies payment need (expense, acquisition, RPT)
     ↓
Director initiates transfer via online banking → Single signatory
     ↓
Bank debits company account
     ↓
Director sends payment details + supporting docs to accountant
     ↓
Outsourced accountant records in GL:
  Dr: [Relevant expense/asset/RPT account]
  Cr: Cash at Bank (310-1000)
     ↓
Monthly bank reconciliation prepared by outsourced accountant
```

### 5.4 Controls Identified at Each Stage

| Stage | Control Point | Control in Place? | Assessment |
|-------|--------------|-------------------|------------|
| **Receipt identification** | Matching of receipts to expected income | Partial | Director monitors bank account |
| **Payment authorisation** | Dual signatory / approval limit | No | Single signatory |
| **Recording** | Timely recording by accountant | Partial | Depends on director providing info |
| **Reconciliation** | Monthly bank reconciliation | Yes | Prepared by {{company.accountant}} |
| **Review** | Independent review of bank recon | No | Director reviews informally |
| **Safeguarding** | Online banking password controls | [TO BE CONFIRMED] | Director manages access |

### 5.5 Bank Reconciliation Status at Year End

| Detail | Amount |
|--------|--------|
| Balance per bank statement | {{bank.balance_per_bank_statement|rm}} |
| Unpresented cheques | {{bank.unpresented_cheques|rm}} |
| Uncredited deposits | {{bank.uncredited_deposits|rm}} |
| Balance per books | {{bank.balance_per_books|rm}} |
| **Reconciliation status** | Reconciled — no outstanding items |

### 5.6 Points Where Misstatements Could Occur

| Point | Assertion at Risk | Nature of Potential Misstatement |
|-------|-------------------|--------------------------------|
| Single signatory | Occurrence | Unauthorised payments |
| Delayed recording | Cut-off, Completeness | Transactions may not be recorded in correct period |
| No formal review of bank recon | Existence, Completeness | Errors in reconciliation may go undetected |
| Cash in hand — no imprest | Existence, Completeness | Cash in hand ({{sofp.cash_in_hand|rm}}) may not be accurate |

### 5.7 Conclusion on Cash and Banking Cycle

Controls over the banking cycle are **moderate** — the key strength is the monthly bank reconciliation prepared by the outsourced accountant. However, the lack of dual signatory and independent review weakens the control environment. A fully substantive approach will be adopted with emphasis on:
- Bank confirmation (ISA 505)
- Review of bank reconciliation at year end
- Cash count verification
- Tracing significant transactions to bank statements

---

## 6. Walkthrough 4 — Property Acquisition (One-off)

### 6.1 Transaction Overview

| Detail | Value |
|--------|-------|
| **Transaction** | Purchase of double storey cluster house — No.1, Jalan Eko Botani 2/12 |
| **Total cost** | {{sofp.ppe_property_cost|rm}} |
| **Date of acquisition** | 22/07/2024 |
| **Land component** | {{sofp.ppe_property_land_cost|rm}} (30%) |
| **Building component** | {{sofp.ppe_property_building_cost|rm}} (70%) |

### 6.2 Process Flow

```
Director identifies property for acquisition
     ↓
Sale & Purchase Agreement (SPA) executed with vendor
     ↓
Legal fees and stamp duty assessed
     ↓
Holding company provides funding (amount due to holding company)
     ↓
Progressive payments made per SPA terms
     ↓
Legal completion — title transfer (if completed) / assignment
     ↓
Outsourced accountant records:
  Dr: Property (200-1000) — Total {{sofp.ppe_property_cost|rm}}
  Cr: Amount Due to Holding Company (450-0002)
     ↓
Land/building split applied (30/70 per valuation/assessment)
     ↓
Building depreciation computed: {{sofp.ppe_property_building_cost|rm}} x 2% x 11/12
```

### 6.3 Key Documents Required

| Document | Purpose | Obtained? |
|----------|---------|-----------|
| Sale & Purchase Agreement (SPA) | Verify terms, parties, price | [TO BE CONFIRMED] |
| Title / Grant | Verify ownership | [TO BE CONFIRMED] |
| Completion statement | Verify final cost breakdown | [TO BE CONFIRMED] |
| Stamp duty receipt | Verify duty paid | [TO BE CONFIRMED] |
| Legal fee invoices | Verify capitalised costs | [TO BE CONFIRMED] |
| Property valuation (if any) | Support land/building split | [TO BE CONFIRMED] |
| Consent for transfer (if leasehold) | Verify state authority consent | [TO BE CONFIRMED] |
| Bank payment records | Trace payments | [TO BE CONFIRMED] |

### 6.4 Conclusion on Property Acquisition

This is a **material one-off transaction** ({{sofp.ppe_property_cost|rm}} representing a significant portion of total assets {{sofp.total_assets|rm}}). Detailed substantive testing is documented in C1 — PPE working paper. Key areas: title verification, cost capitalisation, land/building split, and depreciation calculation.

---

## 7. Overall Walkthrough Conclusion

| Cycle | Controls Assessment | Audit Approach |
|-------|-------------------|----------------|
| Purchases/Expenditure | Weak | Fully substantive |
| Payroll | Weak | Fully substantive |
| Cash and Banking | Moderate (monthly recon exists) | Fully substantive |
| Property Acquisition | N/A (one-off) | Detailed substantive (C1) |

The walkthroughs confirm that the internal control environment is consistent with the assessment in B1 (Internal Control Questionnaire). Given the weak controls across all cycles, a **fully substantive audit approach** will be adopted for all significant account balances and transaction classes.

No reliance will be placed on internal controls for reducing the nature, timing, or extent of substantive procedures.

| **Prepared by** | {{audit.preparer}} | **Date** | {{current_date}} |
|---|---|---|---|
| **Reviewed by** | {{audit.reviewer}} | **Date** | |
