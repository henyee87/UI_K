# B1 - Internal Control Questionnaire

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

To obtain an understanding of the entity's internal control environment relevant to the audit, in accordance with ISA 315 (Revised), and to assess the design and implementation of key controls across all significant transaction cycles.

## 2. Entity Overview — Control Environment

| Factor | Assessment |
|--------|------------|
| **Entity size** | Small — {{company.name}} is a single-director, newly incorporated investment/property holding company |
| **Number of employees** | 10 staff (mainly operational — hosts, packaging, order assistants) |
| **Management structure** | Sole director ({{directors.0.name}}) — limited segregation of duties |
| **Accounting function** | Outsourced to {{company.accountant}} |
| **Corporate secretarial** | Outsourced to {{company.company_secretary}} |
| **IT environment** | Minimal — no ERP system; accounting maintained by outsourced accountant |
| **Maiden year** | Yes — first financial period from incorporation to {{company.financial_year_end}} |
| **Revenue** | Nil — no revenue-generating activities during the period |
| **Going concern** | Flagged — net liability position, dependent on holding company support |

### Overall Control Environment Assessment

The entity is a **small owner-managed company** with a single director who exercises pervasive control over all transactions. Given the limited number of transactions, small workforce, and outsourced accounting function, formal internal controls are **minimal and informal**. This is consistent with the entity's size and nature.

**Key risk:** Management override of controls is the primary internal control risk given the owner-managed nature. This is addressed through ISA 240 mandatory procedures (see B2 — Journal Entry Testing).

---

## 3. Revenue Cycle

| # | Control Question | Y/N/N.A. | Comments |
|---|-----------------|-----------|----------|
| R1 | Is revenue recognised in accordance with MPERS Section 23? | **N/A** | No revenue during the period. {{soci.revenue}} revenue recorded. |
| R2 | Are sales invoices pre-numbered and sequentially controlled? | **N/A** | No sales transactions |
| R3 | Is there segregation between order taking, despatch, and billing? | **N/A** | Not applicable |
| R4 | Are customer master files maintained and periodically reviewed? | **N/A** | No customers |
| R5 | Are credit terms approved by appropriate authority? | **N/A** | No credit sales |

**Conclusion on Revenue Cycle:** Not applicable — the company had no revenue during the financial period. The only income recorded was interest income of {{soci.interest_income|rm}} from bank deposits.

---

## 4. Expenditure / Purchases Cycle

| # | Control Question | Y/N/N.A. | Comments |
|---|-----------------|-----------|----------|
| P1 | Are purchase orders raised and authorised before commitments are made? | **N** | No formal PO system. Director approves all expenditure verbally or via WhatsApp. |
| P2 | Are supplier invoices matched to delivery orders/goods received? | **N** | No formal 3-way matching. Director reviews invoices directly. |
| P3 | Is there a segregation of duties between ordering, receiving, and payment? | **N** | Single director controls all functions. Limited segregation. |
| P4 | Are supplier master files maintained with approved supplier lists? | **N** | No formal supplier list. Suppliers engaged on ad hoc basis. |
| P5 | Are payments authorised by appropriate authority? | **Y** | Director sole signatory for bank payments. |
| P6 | Is there a cut-off procedure for purchases at year end? | **N** | Reliance on outsourced accountant to handle cut-off. |
| P7 | Are large/unusual payments subject to additional approval? | **N** | All payments approved by sole director regardless of amount. |
| P8 | Are advances/deposits to suppliers tracked and reconciled? | **Partial** | DE Creative Art Design balance of {{sofp.other_receivables|rm}} indicates advance/overpayment to supplier — tracking appears informal. |

**Weaknesses identified:**
- No formal purchase order system
- No segregation of duties in procurement cycle
- No 3-way matching of PO, DO, and invoice
- Supplier advance tracking is informal (see C6 for DE Creative Art Design)

---

## 5. Payroll Cycle

| # | Control Question | Y/N/N.A. | Comments |
|---|-----------------|-----------|----------|
| PY1 | Are employee records maintained with proper documentation? | **Partial** | Employee records maintained but completeness not verified. |
| PY2 | Are salary changes authorised by appropriate authority? | **Y** | Director approves all salary matters. |
| PY3 | Is there segregation between HR, payroll preparation, and payment? | **N** | Director handles all — no segregation. |
| PY4 | Are payroll computations independently verified? | **Partial** | Outsourced accountant assists with payroll computation. |
| PY5 | Are EPF/SOCSO/EIS/PCB contributions computed correctly and paid on time? | **[TO BE CONFIRMED]** | To verify statutory compliance — EPF, SOCSO, EIS, PCB submissions. |
| PY6 | Are overtime and allowances properly authorised? | **N/A** | Staff appear to be on fixed salary basis. |
| PY7 | Is there a formal leave tracking system? | **[TO BE CONFIRMED]** | To be confirmed with management. |
| PY8 | Are new hires and terminations documented and approved? | **Partial** | Director manages directly. Formal documentation to be verified. |

**Weaknesses identified:**
- No segregation of duties in payroll function
- Reliance on director for all approvals without independent check

---

## 6. Cash and Banking Cycle

| # | Control Question | Y/N/N.A. | Comments |
|---|-----------------|-----------|----------|
| CB1 | Are bank accounts properly authorised with board resolution? | **Y** | {{bank.bank_name}} account opened with proper authorisation. |
| CB2 | Are bank signatories current and properly authorised? | **[TO BE CONFIRMED]** | To verify authorised signatories. Director is primary signatory. |
| CB3 | Is there dual authorisation for large payments? | **N** | Single signatory — sole director. |
| CB4 | Are bank reconciliations prepared monthly? | **Y** | Prepared by outsourced accountant ({{company.accountant}}). |
| CB5 | Are bank reconciliations independently reviewed? | **N** | Director reviews informally but no formal sign-off. |
| CB6 | Are cash receipts deposited intact and promptly? | **N/A** | Minimal cash transactions. Cash in hand of {{sofp.cash_in_hand|rm}} maintained. |
| CB7 | Is petty cash maintained with imprest system? | **N** | Cash in hand of {{sofp.cash_in_hand|rm}} — no formal imprest system. |
| CB8 | Are internet banking controls in place (passwords, access)? | **[TO BE CONFIRMED]** | To verify online banking controls and access restrictions. |
| CB9 | Are blank cheques secured? | **N/A** | Appears to be primarily online banking. |
| CB10 | Are voided/cancelled cheques defaced and retained? | **[TO BE CONFIRMED]** | To be verified. |

**Weaknesses identified:**
- Single bank signatory — no dual authorisation
- No formal review/sign-off of bank reconciliations
- No imprest system for petty cash

---

## 7. Related Party Transactions

| # | Control Question | Y/N/N.A. | Comments |
|---|-----------------|-----------|----------|
| RP1 | Does the company maintain a register of related party transactions? | **N** | No formal register. Related party transactions identified through TB and GL analysis. |
| RP2 | Are related party transactions conducted at arm's length? | **[TO BE CONFIRMED]** | Amount due from related company {{sofp.amount_due_from_related_company|rm}} and amount due to holding company {{sofp.amount_due_to_holding_company|rm}} — terms to be confirmed. |
| RP3 | Are related party balances confirmed periodically? | **N** | No formal confirmation process. |
| RP4 | Are director advances properly authorised per Section 228 Companies Act 2016? | **[TO BE CONFIRMED]** | Amount due from director {{sofp.amount_due_from_director|rm}} — board resolution and compliance to be verified. |
| RP5 | Are intercompany transactions properly documented? | **Partial** | GL records exist but formal documentation (agreements, contracts) to be verified. |

**Weaknesses identified:**
- No formal related party transaction register
- No periodic confirmation of intercompany balances
- Director advance compliance with Section 228 to be verified (see C5)

---

## 8. Overall Assessment of Internal Controls

### Summary of Control Environment

| Area | Design | Implementation | Reliance? |
|------|--------|---------------|-----------|
| Revenue | N/A | N/A | N/A — no revenue |
| Expenditure | Weak | Informal | **No** — substantive approach |
| Payroll | Weak | Informal | **No** — substantive approach |
| Cash & Banking | Moderate | Partially implemented | **No** — substantive approach |
| Related Parties | Weak | Informal | **No** — substantive approach |
| Financial Reporting | Moderate | Outsourced to {{company.accountant}} | **No** — substantive approach |

### Audit Approach

Given the assessment above, a **fully substantive audit approach** will be adopted for all areas. No reliance will be placed on internal controls. This is appropriate given:

1. Small, owner-managed entity with limited segregation of duties
2. Maiden financial year — controls not yet established/matured
3. Single director with pervasive control over all transactions
4. Limited number of transactions during the period
5. Accounting function outsourced to {{company.accountant}}

### Control Deficiencies for Management Letter

The following matters will be communicated to management and those charged with governance (see B4):

1. Lack of segregation of duties across all cycles
2. No formal purchase order system
3. Single bank signatory without dual authorisation
4. No imprest system for petty cash
5. No formal related party transaction register
6. Informal record-keeping for supplier advances

---

## 9. Conclusion

Based on our assessment, the internal control environment of {{company.name}} is assessed as **weak overall**, consistent with a small, owner-managed entity in its maiden financial year. A **fully substantive audit approach** will be adopted for all significant account balances and transaction classes.

The key internal control risk is **management override of controls** (ISA 240), which is addressed through mandatory journal entry testing (B2), inquiry of management, and analytical procedures.

All significant control deficiencies identified will be communicated to those charged with governance via the management letter (B4).

| **Prepared by** | {{audit.preparer}} | **Date** | {{current_date}} |
|---|---|---|---|
| **Reviewed by** | {{audit.reviewer}} | **Date** | |

<!-- SIGNOFF:{"preparer":{"name":"CWK","date":"2026-03-17"},"reviews":[]} -->