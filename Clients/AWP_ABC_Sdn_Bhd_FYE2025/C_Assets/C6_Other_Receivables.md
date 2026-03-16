# C6 - Other Receivables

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

To obtain sufficient appropriate audit evidence that other receivables as presented in the statement of financial position:
- **Exist** as valid receivable balances at the reporting date
- Are **complete** — all other receivables are recorded
- Are **accurately** measured and **recoverable**
- Are **properly classified** (particularly the reclassification from accounts payable to receivables)
- The entity has **rights** to collect these amounts

**Cross-reference:** Risk assessment A4, Materiality assessment (PM: {{audit.materiality.planning_materiality|rm}})

## 2. Materiality Assessment

| Measure | Amount | Comment |
|---------|--------|---------|
| Other receivables | {{sofp.other_receivables|rm}} | **Material** — exceeds PM ({{audit.materiality.planning_materiality|rm}}) |
| Planning materiality | {{audit.materiality.planning_materiality|rm}} | Balance is 3.96x PM |
| Performance materiality | {{audit.materiality.performance_materiality|rm}} | Balance is 5.27x PerM |
| Total assets | {{sofp.total_assets|rm}} | Other receivables = 3.96% of total assets |

## 3. Nature of Balance

| Detail | Value |
|--------|-------|
| **GL Code** | 405-0000 — Other Creditors |
| **TB Description** | Other Creditors (Dr balance) |
| **Nature** | Debit balance in creditor account — represents advance/overpayment to supplier |
| **Supplier** | DE Creative Art Design |
| **Reclassification** | Reclassified from accounts payable (creditor) to other receivables on SOFP |
| **Amount** | {{sofp.other_receivables|rm}} |

**Important note:** This balance sits in GL code 405-0000 (creditors) but has a debit balance, indicating the company has overpaid or advanced more than the value of goods/services received. For financial statement presentation, this is correctly **reclassified as an asset (other receivable)** rather than shown as a negative liability.

## 4. Creditor Aging Analysis — DE Creative Art Design

| Supplier Code | Total Balance | 1 Month | 5 Months | 9 Months |
|--------------|--------------|---------|----------|----------|
| 405-D001 — DE Creative Art Design | (RM275,699.00) Dr | (RM68,824.00) | (RM169,875.00) | (RM37,000.00) |

**Note:** Brackets indicate debit balance (overpayment/advance to supplier). The balance is aged, with the oldest portion dating back approximately 9 months from year end.

### Net Creditor Position

| Supplier | Balance | Nature |
|----------|---------|--------|
| DE Creative Art Design (405-D001) | (RM275,699.00) Dr | Advance/overpayment |
| Elegant Management (405-E002) | RM6,000.00 Cr | Amount owing to supplier |
| **Net balance** | **(RM269,699.00) Dr** | **Net debit = other receivable** |

**Reconciliation:** Net creditor balance of (RM269,699.00) debit = {{sofp.other_receivables|rm}} presented as other receivables. [VERIFY — the detail shows RM275,699 Dr from DE Creative less RM6,000 Cr to Elegant = RM269,699 Dr net. Elegant's RM6,000 may already be offset against the deposit in C4. Clarify treatment.]

---

## 5. Substantive Testing Procedures

### 5.1 Understanding the Transaction

| # | Procedure | Status | Result |
|---|-----------|--------|--------|
| 1 | **Inquire management** — Obtain explanation for the nature and purpose of payments to DE Creative Art Design totalling RM275,699 | [PENDING] | [Determine: What services/goods were contracted? Was there a formal agreement? Why is the balance a debit (advance/overpayment)?] |
| 2 | **Review GL detail** — Examine all entries in the DE Creative Art Design account (405-D001) from incorporation to year end | [PENDING] | [Identify each payment and any offsetting invoices/credit notes] |
| 3 | **Contract/Agreement** — Obtain and inspect any contract or agreement with DE Creative Art Design | [PENDING] | [Verify scope of work, payment terms, deliverables] |
| 4 | **Nature of services** — Determine whether DE Creative Art Design provided design services (note: design fee of {{soci.expenses_detail.design_fee|rm}} recorded in P&L) | [PENDING] | [The design fee expense suggests some work was received — but the advance/overpayment of RM275,699 far exceeds the expensed amount] |

### 5.2 Verification of Balance

| # | Procedure | Status | Result |
|---|-----------|--------|--------|
| 5 | **Supplier confirmation** — Send confirmation to DE Creative Art Design requesting confirmation of balance owing TO {{company.name}} | [PENDING] | [ISA 505 — important given material balance and unusual nature] |
| 6 | **Trace payments to bank** — Verify all payments to DE Creative Art Design against {{bank.bank_name}} bank statements | [PENDING] | [Trace each debit entry to bank records] |
| 7 | **Invoices received** — Inspect any invoices received from DE Creative Art Design | [PENDING] | [Compare invoices received against payments made to quantify the overpayment] |
| 8 | **Aging verification** — Verify the aging of the debit balance (1 month, 5 months, 9 months) | [PENDING] | [Cross-reference to GL posting dates] |

### 5.3 Recoverability Assessment

| # | Procedure | Status | Result |
|---|-----------|--------|--------|
| 9 | **Recoverability** — Assess whether the advance/overpayment is recoverable from DE Creative Art Design | [PENDING] | [Consider: Will future services be delivered against the advance? Or is a cash refund expected?] |
| 10 | **Subsequent receipts/offset** — Check for any services received or cash refunds post-year end | [PENDING] | [Review post-YE bank statements and invoices] |
| 11 | **Impairment assessment** — Consider whether impairment is required per MPERS Section 27 | [PENDING] | [The 9-month aging on the oldest portion raises concerns about recoverability] |
| 12 | **Legal action** — Inquire whether any legal action is contemplated or has been taken | [PENDING] | [If supplier disputes the balance, legal confirmation may be needed] |

### 5.4 Classification and Presentation

| # | Procedure | Status | Result |
|---|-----------|--------|--------|
| 13 | **Reclassification** — Verify that the debit balance in creditor account is correctly reclassified as a receivable on SOFP | [DONE] | [Correctly presented as other receivable ({{sofp.other_receivables|rm}}) on SOFP rather than negative creditor] |
| 14 | **Current vs non-current** — Assess whether classification as current asset is appropriate | [PENDING] | [If future services expected within 12 months or refund expected within 12 months — current classification appropriate] |
| 15 | **Disclosure** — Ensure nature of balance is adequately disclosed in notes | [PENDING] | [Unusual nature — advance to supplier — should be disclosed] |

---

## 6. Relationship Between DE Creative and Design Fee Expense

| Item | Amount | GL Code |
|------|--------|---------|
| Design fee expense (P&L) | {{soci.expenses_detail.design_fee|rm}} | 9D2-0000 |
| Payments to DE Creative (total advances) | RM275,699.00 | 405-D001 |
| Net advance/overpayment | RM275,699.00 - {{soci.expenses_detail.design_fee}} = RM268,139.00 | |

**Analysis:** The company has paid RM275,699 to DE Creative Art Design but only recognised {{soci.expenses_detail.design_fee|rm}} as design fee expense. The difference of RM268,139 represents the advance/overpayment. This suggests:
- Either significant design work is contracted but not yet delivered (advance for future services)
- Or the company has overpaid and is owed a refund
- Management inquiry is critical to determine the correct treatment

**Query:** What is the nature of the RM275,699 paid to DE Creative Art Design? Is this an advance for design/renovation work on the property at No.1 Jalan Eko Botani 2/12? If so, should any portion be capitalised as part of the property cost (MPERS 17.10)?

---

## 7. Assertion-Level Testing Summary

| Assertion | Risk | Procedures | Result |
|-----------|------|-----------|--------|
| **Existence** | High | Supplier confirmation, trace to bank statements | [PENDING — confirmation to be sent] |
| **Rights & Obligations** | Moderate | Inspect contract/agreement, verify company's right to recover | [PENDING] |
| **Completeness** | Low | GL review for unrecorded receivables from suppliers | [No additional items identified] |
| **Accuracy/Valuation** | High | Verify amounts, recoverability assessment, impairment consideration | [PENDING — aging concerns noted] |
| **Classification** | Moderate | Reclassification from AP to receivable correctly applied; current/non-current | [Reclassification correct; current/non-current to be confirmed] |
| **Cut-off** | Moderate | Verify transactions near year end | [PENDING] |

## 8. Evidence Evaluation

| Evidence Type | Source | Reliability | Obtained? |
|---------------|--------|-------------|-----------|
| Supplier confirmation (DE Creative) | External | **High** | [PENDING] |
| Contract/agreement with DE Creative | External | **High** | [PENDING] |
| Bank statements (payment verification) | External ({{bank.bank_name}}) | **High** | [AVAILABLE] |
| Invoices from DE Creative | External | **High** | [PENDING] |
| Creditor aging report | Internal ({{company.accountant}}) | **Moderate** | [OBTAINED] |
| GL detail — account 405-D001 | Internal ({{company.accountant}}) | **Moderate** | [OBTAINED] |
| Post-YE bank statements | External | **High** | [PENDING] |

## 9. Outstanding Matters

| # | Item | Priority | Status |
|---|------|----------|--------|
| 1 | Management explanation for nature of DE Creative balance | **Critical** | Query raised |
| 2 | Contract/agreement with DE Creative Art Design | **Critical** | PBC requested |
| 3 | Supplier confirmation from DE Creative | **Critical** | To be sent |
| 4 | Invoices from DE Creative Art Design (all to date) | **High** | PBC requested |
| 5 | Recoverability assessment — future deliverables or refund expected? | **High** | Query raised |
| 6 | Post-YE transactions with DE Creative | **High** | PBC requested |
| 7 | Consider capitalisation of advance if relates to property improvement | **Moderate** | Query raised |
| 8 | Clarify Elegant RM6,000 — is this the same as deposit in C4? | **Moderate** | Query raised |

## 10. Conclusion

Based on the audit procedures performed:

1. **Other receivables of {{sofp.other_receivables|rm}}** is material (3.96x planning materiality) and arises from an **unusual circumstance** — a debit balance in the creditor account with DE Creative Art Design.

2. **Reclassification** from accounts payable to other receivables is **appropriate** for SOFP presentation, as the net debit balance represents an amount owing to the company.

3. **Key concerns:**
   - The balance represents a significant advance/overpayment to a single supplier
   - The oldest portion (RM37,000) is approximately 9 months old, raising recoverability concerns
   - The nature and purpose of payments totalling RM275,699 to DE Creative Art Design requires management explanation
   - If the advance relates to property improvement works, consideration should be given to capitalisation under MPERS 17.10
   - An impairment assessment may be required if recoverability cannot be demonstrated

4. **Critical outstanding item:** Management must provide an explanation for the nature of this balance and evidence supporting its recoverability.

**The conclusion on this balance is deferred pending receipt of management's explanation, the supplier confirmation, and completion of the recoverability assessment.**

| **Prepared by** | {{audit.preparer}} | **Date** | {{current_date}} |
|---|---|---|---|
| **Reviewed by** | {{audit.reviewer}} | **Date** | |
