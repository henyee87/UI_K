# C6 — Other Receivables

| Field | Detail |
|-------|--------|
| **Client** | {{company.name}} |
| **Financial Year End** | {{company.financial_year_end}} |
| **Subject** | Other Receivables (TB Account 405-0000) |
| **W/P Ref** | C6 |
| **Prepared By** | [Preparer] |
| **Date** | [Date] |
| **Reviewed By** | [Reviewer] |

---

## 1. Objective

To obtain sufficient appropriate audit evidence that other receivables as at {{company.financial_year_end}} are:

- **Exist** — the recorded balance represents a genuine amount owed to the entity
- **Complete** — all other receivables are identified and recorded
- **Accurately valued** — the balance is correctly stated and recoverable
- **Rights** — the entity has a legal right to collect this amount
- **Classification** — the balance is properly classified and disclosed

**ISA References:** ISA 500 (Audit Evidence), ISA 315 (Risk Assessment), ISA 240 (Fraud Considerations)

---

## 2. Risk Assessment & Linkage to A4

| Risk ID | Risk Description | Assertion | Inherent Risk | Control Risk | Audit Risk | Response |
|---------|-----------------|-----------|---------------|--------------|------------|----------|
| A4-C6-01 | Nature of other receivables balance is unconfirmed — may be misclassified | Classification, Existence | High | High | High | Investigate nature; obtain full GL breakdown; enquire of management |
| A4-C6-02 | Large DR balance in "Other Creditors" account (405-0000) is unusual and may indicate misposting or reclassification error | Accuracy | High | High | High | Review GL detail; identify individual transactions; verify posting accuracy |
| A4-C6-03 | Balance may not be recoverable if nature is unclear | Valuation | Medium | High | High | Assess recoverability once nature is confirmed |
| A4-C6-04 | Potential for fictitious receivables (ISA 240) — large balance with unclear nature | Existence (fraud risk) | High | High | High | Vouch to external supporting documents; send confirmations if possible |

---

## 3. Materiality Assessment

| Threshold | Amount |
|-----------|--------|
| Planning Materiality (PM) | RM {{audit.materiality.planning_materiality}} |
| Performance Materiality | RM {{audit.materiality.performance_materiality}} |
| Trivial Threshold | RM {{audit.materiality.trivial_threshold}} |

**Other receivables of RM {{sofp.current_assets.other_receivables}}** exceeds PM (RM {{audit.materiality.planning_materiality}}). This is a **material balance** requiring full substantive testing.

---

## 4. Balance per Trial Balance

| Account Code | Description | DR/(CR) (RM) |
|-------------|-------------|--------------|
| 405-0000 | Other Creditors / Other Receivables | {{sofp.current_assets.other_receivables}} (DR) |

> **NOTE:** {{other_creditors_accruals.note}}
>
> The account code 405-0000 is labelled "Other Creditors" in the Chart of Accounts but carries a **debit balance** of RM {{sofp.current_assets.other_receivables}}, indicating this is actually a receivable, not a payable. This requires investigation into the nature of the balance and potential reclassification.

---

## 5. Assertion-Level Testing

### 5.1 Nature Investigation

| Procedure | Status |
|-----------|--------|
| Obtain detailed GL listing for account 405-0000 | [To be performed — extract individual transactions comprising the RM {{sofp.current_assets.other_receivables}} balance] |
| Enquire of management on the nature of this balance | [To be performed — what does this amount represent?] |
| Review individual transactions for patterns | [To be performed — are these advance payments, deposits, intercompany items, refunds due?] |
| Assess if balance is a single large item or multiple smaller items | [To be performed] |

**Possible explanations to investigate:**
1. Advance payments to suppliers awaiting delivery/services
2. Amounts paid on behalf of third parties (pending reimbursement)
3. Misposted transactions that should be in another account
4. Deposits or prepayments incorrectly coded
5. Reclassification of creditor balance that has been overpaid

### 5.2 Existence

| Procedure | Result |
|-----------|--------|
| Vouch balance to supporting documents (invoices, contracts, correspondence) | [To be performed — once nature is confirmed] |
| Send confirmation to counterparty if balance relates to a specific debtor | [To be performed — if applicable] |
| Review post-year-end receipts/settlements | [To be performed — check if any amounts collected after {{company.financial_year_end}}] |
| Inspect bank statements for evidence of the underlying transactions | [To be performed] |

### 5.3 Valuation and Recoverability

| Factor | Assessment |
|--------|-----------|
| Age of the receivable | [To be determined — when did the balance arise?] |
| Counterparty creditworthiness | [To be assessed once nature confirmed] |
| Historical collection experience | N/A — first year |
| Post-year-end collection | [Check bank statements after {{company.financial_year_end}}] |
| Need for impairment/provision | [Assess once nature and recoverability are confirmed] |

### 5.4 Classification

| Issue | Assessment |
|-------|-----------|
| Current vs non-current | [Classify based on expected recovery timeline] |
| Reclassification from creditors to debtors | If confirmed as receivable, reclassify from "Other Creditors" to "Other Receivables" in FS presentation |
| Separate disclosure if related party | [Verify counterparty is not a related party — if related party, disclose separately per MPERS S33] |

### 5.5 Completeness

| Procedure | Result |
|-----------|--------|
| Review other liability accounts for similar DR balances | [To be performed] |
| Review adjustments posted near year end | [To be performed] |
| Enquire if any receivables exist outside the books | [To be performed] |

---

## 6. Evidence Evaluation

| Evidence | Source | Reliability | Sufficiency |
|----------|--------|------------|-------------|
| GL detail listing for 405-0000 | Internal | Medium | Starting point — identifies individual transactions |
| Supporting invoices / contracts | External | High | Essential once nature determined |
| Counterparty confirmation | External | High | Important for material receivable |
| Bank statements | External | High | Corroborates payment/receipt evidence |
| Management explanation | Internal | Low | Must be corroborated with external evidence |
| Post-year-end bank statements | External | High | Evidence of recoverability |

---

## 7. Issues and Queries

| # | Issue | W/P Ref | Priority | Status |
|---|-------|---------|----------|--------|
| 1 | **Nature of balance unconfirmed** — RM {{sofp.current_assets.other_receivables}} DR balance in account 405-0000 "Other Creditors" requires management explanation and supporting documentation | C6 | **High** | **Open** |
| 2 | **Reclassification required** — if confirmed as receivable, must be reclassified from creditors section in TB to receivables for FS presentation | C6 | **High** | **Open** |
| 3 | Obtain full GL detail listing for account 405-0000 — identify all transactions comprising the balance | C6 | **High** | **Open** |
| 4 | Determine counterparty and send confirmation if balance relates to a specific party | C6 | **High** | **Open** |
| 5 | Assess recoverability and need for provision once nature is confirmed | C6 | **Medium** | **Open** |
| 6 | Verify whether balance relates to a related party (potential undisclosed RPT) | C6 | **Medium** | **Open** |

---

## 8. Conclusion

A debit balance of RM {{sofp.current_assets.other_receivables}} is recorded in account 405-0000 ("Other Creditors") as at {{company.financial_year_end}}. This balance is **material** (exceeds planning materiality of RM {{audit.materiality.planning_materiality}}) and its **nature has not yet been confirmed**.

The debit balance in a creditor account is unusual and requires investigation. Until the nature of this balance is established, existence, valuation, and classification assertions **cannot be concluded upon**.

**This working paper cannot be finalised until all open queries in Section 7 are resolved.** The nature of this balance should be treated as a **priority query** in the engagement.

---

*Cross-references: A4 (Risk Assessment), H2 (Query Log — query raised for nature of 405-0000 balance), D8 (Other Payables — net-off of account 405-0000)*
