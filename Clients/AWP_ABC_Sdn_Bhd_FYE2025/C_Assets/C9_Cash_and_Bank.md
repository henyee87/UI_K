# C9 - Cash and Bank Balances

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

To obtain sufficient appropriate audit evidence that cash and bank balances as presented in the statement of financial position:
- **Exist** at the reporting date
- Are **complete** — all bank accounts and cash balances are recorded
- Are **accurately** stated at the correct amounts
- The entity has **rights** to the balances (unrestricted access)
- Are **properly classified** and disclosed

**Cross-reference:** Risk assessment A4, Materiality assessment (PM: {{audit.materiality.performance_materiality|rm}})

## 2. Standards Reference

| Standard | Requirement |
|----------|------------|
| **ISA 505** | External confirmations — bank confirmation is a primary audit procedure |
| **ISA 500** | Sufficient appropriate audit evidence |
| **ISA 330** | Auditor's responses to assessed risks |
| **MPERS Section 7** | Statement of Cash Flows |
| **MPERS Section 11** | Basic Financial Instruments |

## 3. Materiality Assessment

| Measure | Amount | Comment |
|---------|--------|---------|
| Cash at bank | {{sofp.cash_at_bank|rm}} | **Material** — exceeds PM |
| Cash in hand | {{sofp.cash_in_hand|rm}} | Below trivial threshold |
| Total cash and bank | {{sofp.cash_and_bank_balances|rm}} | Material — 5.93% of total assets |
| Planning materiality | {{audit.materiality.planning_materiality|rm}} | |
| Performance materiality (PM) | {{audit.materiality.performance_materiality|rm}} | |
| Trivial threshold | {{audit.materiality.trivial_threshold|rm}} | |

## 4. Lead Schedule

| Account | GL Code | Balance (RM) | Evidence |
|---------|---------|-------------|----------|
| Cash at Bank — {{bank.bank_name}} | 310-1000 | {{sofp.cash_at_bank|rm}} | Bank confirmation + bank statement |
| Cash in Hand | 320-0000 | {{sofp.cash_in_hand|rm}} | Cash count |
| **Total Cash and Bank Balances** | | **{{sofp.cash_and_bank_balances|rm}}** | |

---

## 5. Cash at Bank — {{bank.bank_name}}

### 5.1 Bank Account Details

| Detail | Value |
|--------|-------|
| **Bank** | {{bank.bank_name}} |
| **Account number** | {{bank.account_number}} |
| **Account type** | [Current / Savings — TO BE CONFIRMED] |
| **Authorised signatories** | {{directors.0.name}} (sole signatory) [VERIFY] |
| **Balance per bank statement** | {{bank.balance_per_bank_statement|rm}} |
| **Balance per books** | {{bank.balance_per_books|rm}} |

### 5.2 Bank Confirmation (ISA 505)

| Requirement | Status |
|-------------|--------|
| **Confirmation letter prepared** | [PENDING — use T3 Bank Confirmation template] |
| **Sent directly to bank** | [PENDING] |
| **Response received** | [PENDING] |
| **Information requested:** | |
| — Account balances at {{company.financial_year_end}} | [PENDING] |
| — All accounts in the name of {{company.name}} | [PENDING] |
| — Loans, overdrafts, guarantees | [PENDING] |
| — Fixed deposits, security held | [PENDING] |
| — Authorised signatories | [PENDING] |
| — Charges, liens, encumbrances | [PENDING] |

**ISA 505 considerations:**
- Bank confirmation is a **direct external confirmation** with the highest reliability
- If the bank does not respond, consider alternative procedures (bank statement inspection, online banking printout)
- The confirmation must be sent by the auditor directly to the bank (not via the client)
- Request all accounts held by the company — to test **completeness** of bank accounts disclosed

### 5.3 Bank Reconciliation

| Item | Amount (RM) |
|------|------------|
| Balance per bank statement as at {{company.financial_year_end}} | {{bank.balance_per_bank_statement|rm}} |
| **Add:** Deposits in transit / Uncredited deposits | {{bank.uncredited_deposits|rm}} |
| **Less:** Unpresented cheques | {{bank.unpresented_cheques|rm}} |
| **Adjusted bank balance** | {{bank.balance_per_bank_statement|rm}} |
| Balance per books | {{bank.balance_per_books|rm}} |
| **Difference** | **Nil** |

**Reconciliation status:** The bank balance is fully reconciled with **no outstanding items** (no unpresented cheques, no deposits in transit). This is a clean reconciliation.

### 5.4 Testing of Bank Reconciliation

| # | Procedure | Status | Result |
|---|-----------|--------|--------|
| 1 | **Agree opening balance** — Verify balance per bank statement to actual bank statement | [PENDING] | [Obtain May 2025 bank statement from {{bank.bank_name}}] |
| 2 | **Agree closing balance** — Verify balance per books to general ledger (310-1000) | [DONE] | [GL shows {{sofp.cash_at_bank|rm}} — agrees to TB] |
| 3 | **Test reconciling items** — N/A as there are no reconciling items | N/A | No unpresented cheques or uncredited deposits at year end |
| 4 | **Subsequent clearance** — N/A as there are no outstanding items to clear | N/A | Clean reconciliation |
| 5 | **Review for unusual items** — Scan bank statement for unusual/large transactions near year end | [PENDING] | [Review May 2025 bank statement for unusual items] |
| 6 | **Cast check** — Verify arithmetic of bank reconciliation | [DONE] | Reconciliation casts correctly (no reconciling items) |

### 5.5 Review of Bank Statements

| # | Procedure | Status | Result |
|---|-----------|--------|--------|
| 1 | **Year-end statement** — Inspect bank statement as at {{company.financial_year_end}} | [PENDING] | [Request May 2025 statement] |
| 2 | **Large/unusual items** — Identify and investigate any large or unusual transactions | [PENDING] | [Focus on: material transfers to/from related parties, round amount transfers, transactions near year end] |
| 3 | **Interest income** — Verify interest income of {{soci.interest_income|rm}} to bank statements/certificates | [PENDING] | [Trace interest credits to bank statements] |
| 4 | **Related party transfers** — Identify all transfers to/from related party accounts | [PENDING] | [Cross-reference to C5 (related party receivables) and D5 (amount due to holding company)] |
| 5 | **Post-year-end review** — Inspect bank statements for June and July 2025 for subsequent events | [PENDING] | [ISA 560 — subsequent events review] |

### 5.6 Completeness of Bank Accounts

| Procedure | Status | Result |
|-----------|--------|--------|
| Inquire management whether all bank accounts are disclosed | [PENDING] | [To be confirmed] |
| Bank confirmation — request all accounts | [PENDING] | [T3 template requests all accounts in company name] |
| Review bank charges for evidence of additional accounts | [DONE] | [Bank charges of {{soci.expenses_detail.bank_charges|rm}} — consistent with single bank account. No evidence of multiple accounts.] |
| SSM records — check for any charges/encumbrances | [PENDING] | [Company search] |

**Assessment:** Based on the TB and GL review, only one bank account ({{bank.bank_name}} — GL 310-1000) is identified. Bank charges of {{soci.expenses_detail.bank_charges|rm}} are consistent with a single account. The bank confirmation will further verify completeness.

---

## 6. Cash in Hand

### 6.1 Balance Details

| Detail | Value |
|--------|-------|
| **GL Code** | 320-0000 |
| **Balance** | {{sofp.cash_in_hand|rm}} |
| **Custodian** | [TO BE CONFIRMED — likely director] |
| **Location** | [TO BE CONFIRMED] |
| **Imprest system** | No formal imprest system (see B4-CD4) |

### 6.2 Cash Count Procedures

| # | Procedure | Status | Result |
|---|-----------|--------|--------|
| 1 | **Cash count** — Perform or observe a cash count at/near year end | [PENDING] | [If not counted at year end, perform alternative procedures — rollback/rollforward] |
| 2 | **Denomination breakdown** — Document denominations of cash counted | [PENDING] | [Record count sheet] |
| 3 | **Custodian acknowledgement** — Obtain signed acknowledgement from cash custodian | [PENDING] | [Custodian to sign count sheet] |
| 4 | **IOUs/vouchers** — Inspect for any IOUs or unvouched disbursements within cash in hand | [PENDING] | [All items within cash box should be cash or properly authorised vouchers] |
| 5 | **Subsequent period** — If count performed after year end, reconcile back to year-end balance | [PENDING] | [Roll back to {{company.financial_year_end}}] |

### 6.3 Assessment of Cash in Hand

| Factor | Assessment |
|--------|------------|
| Materiality | {{sofp.cash_in_hand|rm}} is below the trivial threshold ({{audit.materiality.trivial_threshold|rm}}) |
| Risk | Low — immaterial amount |
| Audit response | Cash count is good practice but the balance is trivial. If physical count is impractical, alternative procedures (management representation, review of cash receipts/disbursements) may suffice given the immaterial amount. |

---

## 7. Restricted Cash Assessment

| Question | Response |
|----------|----------|
| Are any bank balances restricted or pledged? | [TO BE CONFIRMED via bank confirmation] |
| Are there any fixed deposits? | [TO BE CONFIRMED — bank confirmation will disclose] |
| Are there any bank guarantees? | [TO BE CONFIRMED] |
| Are there any liens or charges on bank accounts? | [TO BE CONFIRMED — SSM search] |
| Is there any compensating balance arrangement? | [TO BE CONFIRMED] |

**Assessment:** Based on available information, no restrictions on the bank balance have been identified. The bank confirmation will confirm whether any restrictions, charges, or guarantees exist.

---

## 8. Assertion-Level Testing Summary

| Assertion | Risk | Procedures | Result |
|-----------|------|-----------|--------|
| **Existence** | Moderate | Bank confirmation (ISA 505), bank statement inspection, cash count | [PENDING — confirmation to be sent] |
| **Rights & Obligations** | Low | Bank confirmation confirms account in company name; verify no restrictions | [PENDING] |
| **Completeness** | Moderate | Bank confirmation for all accounts; inquire management; review for evidence of undisclosed accounts | [Single account identified — to be confirmed by bank] |
| **Accuracy** | Low | Agree to bank statement and GL; reconciliation reviewed | [Bank recon clean — no reconciling items. GL agrees to TB.] |
| **Classification** | Low | Verify current asset classification; identify any restricted cash | [Classified as current — appropriate. No restrictions identified.] |
| **Cut-off** | Low | Review transactions around year end for proper period allocation | [PENDING — year-end bank statement review] |

## 9. Evidence Evaluation

| Evidence Type | Source | Reliability | Obtained? |
|---------------|--------|-------------|-----------|
| Bank confirmation | External ({{bank.bank_name}}) | **High** | [PENDING — to be sent] |
| Bank statement (May 2025) | External ({{bank.bank_name}}) | **High** | [PENDING — PBC requested] |
| Bank reconciliation | Internal ({{company.accountant}}) | **Moderate** | [OBTAINED — reviewed. Clean reconciliation.] |
| Cash count certificate | Internal | **Moderate** | [PENDING] |
| GL and TB | Internal ({{company.accountant}}) | **Moderate** | [OBTAINED] |
| Post-YE bank statements | External ({{bank.bank_name}}) | **High** | [PENDING] |

## 10. Outstanding Matters

| # | Item | Priority | Status |
|---|------|----------|--------|
| 1 | Bank confirmation — {{bank.bank_name}} (ISA 505) | **Critical** | To be sent (T3 template) |
| 2 | Bank statement as at {{company.financial_year_end}} | **High** | PBC requested |
| 3 | Post-year-end bank statements (Jun-Jul 2025) | **High** | PBC requested |
| 4 | Cash count or management representation on cash in hand | **Low** | To be arranged (immaterial amount) |
| 5 | Confirmation of authorised bank signatories | **Moderate** | PBC requested |
| 6 | Verify account type and any facilities/guarantees | **Moderate** | Via bank confirmation |

## 11. Conclusion

Based on the audit procedures performed:

1. **Cash at bank of {{sofp.cash_at_bank|rm}}** ({{bank.bank_name}}) is **material** and represents 5.9% of total assets. The bank reconciliation is clean with **no reconciling items**, which provides comfort over the accuracy of the recorded balance. The critical outstanding procedure is the **bank confirmation per ISA 505**, which will confirm the balance, account completeness, and any restrictions or encumbrances.

2. **Cash in hand of {{sofp.cash_in_hand|rm}}** is **below the trivial threshold** and poses minimal audit risk. A cash count will be performed where practical, or alternative procedures will be applied given the immaterial nature.

3. **Total cash and bank balances of {{sofp.cash_and_bank_balances|rm}}** appear to be properly classified as current assets. No restrictions or pledges have been identified based on available information.

4. **Interest income of {{soci.interest_income|rm}}** is consistent with the bank balance maintained during the period and will be verified to bank statements/interest certificates.

**Subject to receipt of a satisfactory bank confirmation and completion of the bank statement review, the cash and bank balance of {{sofp.cash_and_bank_balances|rm}} appears to be fairly stated in all material respects.**

| **Prepared by** | {{audit.preparer}} | **Date** | {{current_date}} |
|---|---|---|---|
| **Reviewed by** | {{audit.reviewer}} | **Date** | |
