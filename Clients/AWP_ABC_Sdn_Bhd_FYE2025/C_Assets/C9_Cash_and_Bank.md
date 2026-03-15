# C9 — Cash and Bank Balances

| Field | Detail |
|-------|--------|
| **Client** | {{company.name}} |
| **Financial Year End** | {{company.financial_year_end}} |
| **Subject** | Cash and Bank Balances |
| **W/P Ref** | C9 |
| **Prepared By** | [Preparer] |
| **Date** | [Date] |
| **Reviewed By** | [Reviewer] |

---

## 1. Objective

To obtain sufficient appropriate audit evidence that cash and bank balances as at {{company.financial_year_end}} are:

- **Exist** — recorded cash and bank balances physically exist and are held by the entity
- **Complete** — all bank accounts and cash funds are identified and recorded
- **Accurately valued** — balances are correctly stated and agree to bank statements/confirmations
- **Rights** — the entity has unrestricted access to all recorded cash and bank balances
- **Presentation** — cash and bank balances are properly classified and disclosed

**ISA References:** ISA 500 (Audit Evidence), ISA 505 (External Confirmations), ISA 315 (Risk Assessment)

---

## 2. Risk Assessment & Linkage to A4

| Risk ID | Risk Description | Assertion | Inherent Risk | Control Risk | Audit Risk | Response |
|---------|-----------------|-----------|---------------|--------------|------------|----------|
| A4-C9-01 | Cash at bank may be subject to undisclosed restrictions, liens, or pledges | Rights | Low | Medium | Medium | Obtain bank confirmation — verify no restrictions |
| A4-C9-02 | Bank reconciliation may contain fictitious reconciling items | Existence, Accuracy | Medium | Medium | Medium | Inspect bank reconciliation; verify all reconciling items clear post-year-end |
| A4-C9-03 | Cash in hand may not physically exist or be overstated | Existence | Low | Medium | Low | Perform cash count or verify cash count certificate |
| A4-C9-04 | Undisclosed bank accounts may exist | Completeness | Medium | Medium | Medium | Obtain bank confirmation listing all accounts; review SSM records |

---

## 3. Materiality Assessment

| Threshold | Amount |
|-----------|--------|
| Planning Materiality (PM) | RM {{audit.materiality.planning_materiality}} |
| Performance Materiality | RM {{audit.materiality.performance_materiality}} |
| Trivial Threshold | RM {{audit.materiality.trivial_threshold}} |

**Total cash and bank balances of RM {{sofp.current_assets.cash_and_bank_balances}}** exceeds PM. This is a **material balance** requiring full substantive testing. Cash at bank (RM {{sofp.current_assets.cash_at_bank}}) is the material component. Cash in hand (RM {{sofp.current_assets.cash_in_hand}}) is below trivial threshold.

---

## 4. Summary of Cash and Bank Balances

| Account | Balance (RM) |
|---------|-------------|
| Cash at bank — {{bank.rhb_bank.bank_name}} | {{sofp.current_assets.cash_at_bank}} |
| Cash in hand | {{sofp.current_assets.cash_in_hand}} |
| **Total cash and bank balances** | **{{sofp.current_assets.cash_and_bank_balances}}** |

**TB Cross-reference:** Total cash and bank per TB = RM {{sofp.current_assets.cash_and_bank_balances}} — **Agreed**.

---

## 5. Bank Reconciliation — {{bank.rhb_bank.bank_name}}

### 5.1 Bank Reconciliation Statement as at {{company.financial_year_end}}

| Description | Amount (RM) |
|-------------|-------------|
| Balance per bank statement | {{bank.rhb_bank.balance_per_bank_statement}} |
| Add: Outstanding deposits in transit | {{bank.rhb_bank.outstanding_deposits}} |
| Less: Outstanding cheques | {{bank.rhb_bank.outstanding_cheques}} |
| **Adjusted balance per bank** | **{{bank.rhb_bank.balance_per_bank_statement}}** |
| | |
| Balance per cash book / GL | {{bank.rhb_bank.balance_per_books}} |
| **Difference** | **Nil** |

**Reconciliation status:** {{bank.rhb_bank.reconciled}} — **Fully reconciled, no outstanding items.**

### 5.2 Bank Reconciliation Testing

| Procedure | Result |
|-----------|--------|
| Obtain bank reconciliation from management | [Obtained — reconciliation shows nil outstanding items] |
| Agree balance per bank statement to original bank statement (last page of statement for May 2025) | [To be performed — inspect original bank statement] |
| Agree balance per books to GL/TB | Agreed — RM {{bank.rhb_bank.balance_per_books}} per TB |
| Test outstanding cheques (if any) — trace to post-year-end clearance | N/A — no outstanding cheques |
| Test deposits in transit (if any) — trace to post-year-end bank statement | N/A — no outstanding deposits |
| Review for stale/unusual reconciling items | N/A — fully reconciled |
| Review for window dressing (large deposits near year-end, reversed post-year-end) | [To be performed — scan last 5 days of May 2025 and first 5 days of June 2025 bank transactions] |

---

## 6. Bank Confirmation (ISA 505)

### 6.1 Standard Bank Confirmation Request

| Detail | Information |
|--------|------------|
| Bank name | {{bank.rhb_bank.bank_name}} |
| Account number | {{bank.rhb_bank.account_number}} |
| Balance confirmed as at | {{company.financial_year_end}} |
| Expected confirmation amount | RM {{bank.rhb_bank.balance_per_bank_statement}} |

### 6.2 Confirmation Procedures

| Procedure | Status |
|-----------|--------|
| Prepare standard bank confirmation letter (AICB format / ISA 505) | [To be prepared] |
| Address confirmation directly to bank (not via client) | [To be sent — maintain auditor control per ISA 505.7] |
| Request confirmation of: | |
| — Account balance(s) as at {{company.financial_year_end}} | [Included] |
| — All accounts held (current, savings, fixed deposit, loan, OD) | [Included — to verify completeness] |
| — Outstanding facilities, guarantees, securities | [Included — to verify no undisclosed liabilities] |
| — Authorised signatories / bank mandate | [Included] |
| — Any liens, charges, encumbrances | [Included — to verify rights] |
| Follow up if no response within 2 weeks | [Monitor] |

### 6.3 Alternative Procedures (if confirmation not received)

| Procedure | Status |
|-----------|--------|
| Inspect original bank statements for May 2025 | [To be performed as corroborating evidence] |
| Review post-year-end bank statements (June/July 2025) | [To be performed] |
| Verify online banking access and transaction history | [To be assessed] |

---

## 7. Cash in Hand

| Procedure | Result |
|-----------|--------|
| Balance per TB | RM {{sofp.current_assets.cash_in_hand}} |
| Cash count performed at/near year end | [To be performed — or obtain management cash count certificate] |
| Verify cash is held in company safe/premises | [To be verified] |
| Cash in hand is below trivial threshold (RM {{audit.materiality.trivial_threshold}}) | Yes — limited procedures sufficient |
| Enquire of management on nature and purpose of petty cash | [To be performed] |

---

## 8. Bank Mandate and Signatories

| Detail | Information |
|--------|------------|
| Bank | {{bank.rhb_bank.bank_name}} |
| Account type | [To be confirmed — current account / savings account] |
| Authorised signatories | [To be confirmed via bank confirmation / mandate review] |
| Single or joint signatory | [To be confirmed] |
| Signatory changes during the period | [To be confirmed] |

**Procedure:** Review bank mandate to ensure authorised signatories are current directors/officers of {{company.name}}. Verify mandate is consistent with board resolution on banking authority.

---

## 9. Completeness of Bank Accounts

| Procedure | Result |
|-----------|--------|
| Enquire of management whether any other bank accounts exist | [To be performed] |
| Bank confirmation to request listing of ALL accounts held | [Included in confirmation request] |
| Review SSM annual return for disclosed bank information | [To be performed] |
| Review GL for transactions with other banks | [To be performed — scan for payments/receipts from non-RHB sources] |
| Only one bank account identified: {{bank.rhb_bank.bank_name}} | [To be confirmed via above procedures] |

---

## 10. Assertion-Level Testing Summary

| Assertion | Procedure | Result |
|-----------|-----------|--------|
| **Existence** | Bank confirmation (ISA 505); inspect bank statement | [Pending bank confirmation] |
| **Completeness** | Bank confirmation for all accounts; enquiry of management | [Pending] |
| **Accuracy** | Bank reconciliation — fully reconciled | **Satisfactory** — nil outstanding items |
| **Rights** | Bank confirmation for restrictions/liens; review mandate | [Pending bank confirmation] |
| **Classification** | Cash and bank classified as current assets | **Satisfactory** |
| **Presentation** | Separate disclosure of cash at bank and cash in hand | [To verify in FS] |

---

## 11. Evidence Evaluation

| Evidence | Source | Reliability | Sufficiency |
|----------|--------|------------|-------------|
| Bank confirmation (ISA 505) | External (bank) | High | Primary evidence — essential |
| Bank statement (May 2025) | External (bank) | High | Corroborating evidence |
| Bank reconciliation | Internal (management) | Medium | Requires verification against bank statement |
| Cash count certificate | Internal | Low-Medium | Acceptable for immaterial balance |
| GL/TB detail | Internal | Medium | Must agree to bank statement |
| Post-year-end bank statements | External (bank) | High | Supports completeness and cut-off |

---

## 12. Issues and Queries

| # | Issue | W/P Ref | Priority | Status |
|---|-------|---------|----------|--------|
| 1 | Send bank confirmation to {{bank.rhb_bank.bank_name}} — confirm balance, all accounts, facilities, mandate, restrictions | C9 | High | **Open** |
| 2 | Obtain and inspect original bank statement for May 2025 — agree closing balance to reconciliation | C9 | High | **Open** |
| 3 | Confirm bank account number (currently noted as "{{bank.rhb_bank.account_number}}") | C9 | Medium | **Open** |
| 4 | Perform cash count or obtain cash count certificate for RM {{sofp.current_assets.cash_in_hand}} | C9 | Low | **Open** |
| 5 | Review bank mandate — verify authorised signatories are current | C9 | Medium | **Open** |
| 6 | Review last 5 days of May and first 5 days of June bank transactions for window dressing | C9 | Medium | **Open** |

---

## 13. Conclusion

Cash and bank balances of RM {{sofp.current_assets.cash_and_bank_balances}} have been recorded as at {{company.financial_year_end}}, comprising cash at bank ({{bank.rhb_bank.bank_name}}) of RM {{sofp.current_assets.cash_at_bank}} and cash in hand of RM {{sofp.current_assets.cash_in_hand}}.

The bank reconciliation is **fully reconciled** with no outstanding items, which is a positive indicator of the accuracy of the recorded balance. However, the bank confirmation (ISA 505) is essential to conclude on existence, completeness of accounts, and absence of restrictions — this remains the **primary outstanding procedure**.

**Subject to receipt of the bank confirmation and completion of open items in Section 12**, the cash and bank balance appears fairly stated in all material respects.

---

*Cross-references: A4 (Risk Assessment), TB (Bank and cash accounts), D (Liabilities — verify no undisclosed bank borrowings via bank confirmation)*
