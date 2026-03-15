# F3 — Related Party Transactions and Balances (ISA 550)

| Field | Details |
|---|---|
| **Client** | {{company.name}} |
| **Financial Year End** | {{company.financial_year_end}} |
| **Subject** | Related Party Transactions — ISA 550 / MPERS Section 33 |
| **W/P Ref** | F3 |
| **Prepared By** | [Preparer] |
| **Date** | [Date] |
| **Reviewed By** | [Reviewer] |
| **Date** | [Date] |

---

## 1. Objective

To obtain sufficient appropriate audit evidence about whether related party relationships and transactions have been properly identified, accounted for, and disclosed in the financial statements in accordance with MPERS Section 33, and to evaluate whether identified related party transactions were conducted on terms equivalent to those prevailing in arm's length transactions (ISA 550.6).

---

## 2. Identification of Related Parties

### 2.1 Related Parties Register

| # | Related Party | Relationship | Nature of Transactions | Outstanding Balance | Direction | W/P Ref |
|---|---------------|-------------|----------------------|--------------------|-----------|---------|
| 1 | {{related_parties.holding_company.name}} | Holding company — 100% shareholder | Advances/funding for operations and property purchase | {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} | Due TO (payable) | D10 |
| 2 | {{related_parties.related_company.name}} | Related company — common ownership/control | Intercompany loan and advances | {{sofp.current_assets.amount_due_from_related_company|rm}} | Due FROM (receivable) | C8 |
| 3 | {{related_parties.director.name}} | Director | Advance to director | {{sofp.current_assets.amount_due_from_director|rm}} | Due FROM (receivable) | C8 |

### 2.2 Sources of Related Party Information

| # | Source | Reviewed | Findings |
|---|--------|----------|----------|
| 1 | SSM Company Search — directors and shareholders | [ ] | {{related_parties.holding_company.name}} — 100% shareholder; {{directors.director_1.name}} — sole director |
| 2 | SSM search on directors' other directorships | [ ] | [To be confirmed — any other companies where {{directors.director_1.name}} is a director?] |
| 3 | Prior year audit files | N/A | First year audit — no prior year files |
| 4 | Management inquiry | [ ] | [To be documented] |
| 5 | Board minutes | [ ] | [To be documented] |
| 6 | Trial balance review for related party accounts | [ ] | Related party codes identified in TB — amount due from related company, amount due to holding company, amount due from director |
| 7 | Bank statements — review for related party cash flows | [ ] | [Cross-ref: C9 — Cash & Bank] |
| 8 | Written representation from management on completeness | [ ] | [Cross-ref: F7 — MRL] |

---

## 3. Detailed Analysis of Related Party Balances and Transactions

### 3.1 ABC Holding Co, Ltd — Amount Due to Holding Company

| Item | Details |
|------|---------|
| **Party** | {{related_parties.holding_company.name}} |
| **Relationship** | {{related_parties.holding_company.relationship}} |
| **Country** | {{related_parties.holding_company.country}} |
| **Nature** | {{related_parties.holding_company.nature}} |
| **Closing balance** | {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} (payable) |
| **Classification** | Non-current liability — repayment not expected within 12 months, subject to letter of financial support |
| **Interest terms** | [To be confirmed — is interest charged on the advance? If yes, at what rate?] |
| **Repayment terms** | [To be confirmed — no fixed repayment schedule; repayable on demand unless supported by letter of financial support] |
| **Security** | [To be confirmed — any charges or guarantees?] |

**Movement schedule:**

| Description | Amount |
|-------------|--------|
| Opening balance (incorporation) | Nil |
| Advances received during the period | {{related_company_account.abc_holding_co.cash_injected|rm}} |
| Repayments during the period | Nil |
| **Closing balance** | **{{sofp.non_current_liabilities.amount_due_to_holding_company|rm}}** |

**Audit procedures performed:**

| # | Procedure | Done | Result |
|---|-----------|------|--------|
| 1 | Agreed opening balance to nil (first year) | [ ] | Confirmed — new company |
| 2 | Traced advances to bank statements | [ ] | [Cross-ref: C9] |
| 3 | Confirmed balance with holding company | [ ] | [Intercompany confirmation — Cross-ref: H2 Query Log] |
| 4 | Reviewed terms of arrangement / loan agreement | [ ] | [To be obtained] |
| 5 | Assessed classification as non-current (requires letter of support confirming no demand for 12 months) | [ ] | [Cross-ref: F1 — Going Concern] |
| 6 | Reviewed for transfer pricing implications | [ ] | See Section 5 below |
| 7 | Assessed disclosure under MPERS Section 33 | [ ] | See Section 6 below |

**Key issues:**
- **Going concern dependency** — the Company is entirely dependent on this funding. Cross-ref F1.
- **Classification** — if the letter of financial support is not obtained, the balance should be classified as current liability, which would worsen the current ratio
- **Transfer pricing** — cross-border related party transaction; interest-free loan from foreign holding company may have transfer pricing implications

---

### 3.2 ABC Related Co Sdn. Bhd. — Amount Due from Related Company

| Item | Details |
|------|---------|
| **Party** | {{related_parties.related_company.name}} |
| **Relationship** | {{related_parties.related_company.relationship}} |
| **Nature** | {{related_parties.related_company.nature}} |
| **Closing balance (per TB)** | {{related_company_account.abc_related_co.tb_balance|rm}} (receivable) |
| **Interest terms** | [To be confirmed — is interest charged?] |
| **Repayment terms** | [To be confirmed — no fixed repayment schedule] |
| **Security** | [To be confirmed] |

**Movement schedule:**

| Description | Amount |
|-------------|--------|
| Opening balance (incorporation) | Nil |
| Cash injected | {{related_company_account.abc_related_co.cash_injected|rm}} |
| Payments received | {{related_company_account.abc_related_co.payment|rm}} |
| Tax payments on behalf | {{related_company_account.abc_related_co.payment_on_behalf_tax|rm}} |
| Loan advanced | {{related_company_account.abc_related_co.loan|rm}} |
| **Closing balance per L3 schedule** | **{{related_company_account.abc_related_co.closing_balance|rm}}** |
| **Closing balance per TB** | **{{related_company_account.abc_related_co.tb_balance|rm}}** |

**Reconciliation difference:** {{related_company_account.abc_related_co.note}}

**Audit procedures performed:**

| # | Procedure | Done | Result |
|---|-----------|------|--------|
| 1 | Agreed opening balance to nil (first year) | [ ] | Confirmed — new company |
| 2 | Traced major transactions to bank statements and supporting documents | [ ] | [Cross-ref: C9] |
| 3 | Confirmed balance with {{related_parties.related_company.name}} | [ ] | [Intercompany confirmation required — Cross-ref: H2] |
| 4 | Investigated reconciliation difference between L3 schedule and TB | [ ] | **OUTSTANDING — difference to be resolved** |
| 5 | Assessed recoverability of the receivable | [ ] | [Obtain financial statements of {{related_parties.related_company.name}} to assess ability to repay] |
| 6 | Reviewed terms of arrangement / loan agreement | [ ] | [To be obtained] |
| 7 | Assessed classification (current vs non-current) | [ ] | [Classified as current — confirm repayment expected within 12 months] |
| 8 | Reviewed for transfer pricing implications | [ ] | See Section 5 below |

**Key issues:**
- **Reconciliation difference** — the difference between the L3 schedule and TB must be investigated and resolved
- **Recoverability** — assess whether {{related_parties.related_company.name}} has the financial capacity to repay
- **Impairment** — consider whether an impairment allowance is required under MPERS Section 11
- **S228 Companies Act 2016** — if this is a loan to a connected person, assess compliance

---

### 3.3 Tan Leng Zai — Amount Due from Director

| Item | Details |
|------|---------|
| **Party** | {{related_parties.director.name}} |
| **Relationship** | {{related_parties.director.relationship}} |
| **Nature** | {{related_parties.director.nature}} |
| **Closing balance** | {{sofp.current_assets.amount_due_from_director|rm}} (receivable) |
| **Interest terms** | [To be confirmed] |
| **Repayment terms** | [To be confirmed] |

**Movement schedule:**

| Description | Amount |
|-------------|--------|
| Opening balance (incorporation) | Nil |
| Advances to director | {{director_account.tan_leng_zai.advances_to_director|rm}} |
| Repayments by director | Nil |
| **Closing balance** | **{{sofp.current_assets.amount_due_from_director|rm}}** |

**Audit procedures performed:**

| # | Procedure | Done | Result |
|---|-----------|------|--------|
| 1 | Agreed opening balance to nil | [ ] | Confirmed — new company |
| 2 | Traced advance to bank statements | [ ] | [Cross-ref: C9] |
| 3 | Confirmed balance with {{related_parties.director.name}} | [ ] | [Director confirmation / representation required] |
| 4 | Reviewed terms and conditions of the advance | [ ] | [To be obtained — is there a formal loan agreement?] |
| 5 | Assessed compliance with S228 Companies Act 2016 | [ ] | See Section 4 below |
| 6 | Verified recoverability | [ ] | [Assess director's ability to repay] |
| 7 | Reviewed for post year-end repayment | [ ] | [Cross-ref: F2 — Subsequent Events] |

---

## 4. Companies Act 2016 Compliance — Section 228

### S228 — Prohibition of Loans to Directors

| Requirement | Assessment |
|-------------|------------|
| S228(1) prohibits a company from making loans to its directors or directors of related companies | The advance of {{sofp.current_assets.amount_due_from_director|rm}} to {{related_parties.director.name}} may constitute a loan to a director |
| Exceptions under S228(2) | [Assess whether any exceptions apply — e.g., advance for company expenses, indemnity, approved scheme] |
| Nature of the advance | [To be confirmed — is this a personal loan or advance for company expenses?] |
| Resolution | [Check board minutes for director's resolution approving the advance] |

**Audit implications:**
- If the advance constitutes a prohibited loan under S228, this is a **contravention of the Companies Act 2016**
- The director and officers who authorized the loan may be liable to penalties
- Consider disclosure requirements and impact on the auditor's report
- Obtain management representation on the nature of the advance (F7)

---

## 5. Transfer Pricing Considerations

### 5.1 Overview

{{company.name}} has significant cross-border related party transactions with {{related_parties.holding_company.name}} (foreign holding company). Malaysian transfer pricing rules under the Income Tax Act 1967 (S140A) and Transfer Pricing Guidelines apply.

### 5.2 Assessment

| Transaction | TP Consideration | Risk Level |
|-------------|-----------------|------------|
| Amount due to {{related_parties.holding_company.name}} — {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} | If the advance is interest-free, the arm's length interest that should have been charged may be deemed income to the holding company and deductible to {{company.name}}. LHDN may impute interest. | **High** — significant cross-border balance |
| Amount due from {{related_parties.related_company.name}} — {{sofp.current_assets.amount_due_from_related_company|rm}} | If the loan is interest-free, consider whether arm's length interest should be imputed. Domestic TP rules also apply. | **Medium** — domestic related party |

### 5.3 Transfer Pricing Documentation

| Requirement | Status |
|-------------|--------|
| TP documentation required? | Likely yes — exceeds the threshold for related party transactions. [Confirm with tax team] |
| TP documentation prepared? | [To be confirmed — Cross-ref: H2 Query Log] |
| Benchmarking study conducted? | [To be confirmed] |

---

## 6. Disclosure Requirements — MPERS Section 33

### 6.1 Required Disclosures

Under MPERS Section 33 (Related Party Disclosures), the following must be disclosed:

| # | Disclosure Requirement | Status |
|---|----------------------|--------|
| 1 | Parent-subsidiary relationship (even if no transactions) — disclose {{related_parties.holding_company.name}} as 100% holding company | [ ] Included in draft FS |
| 2 | Key management personnel compensation — {{directors.director_1.name}} (director) | [ ] Included in draft FS |
| 3 | Related party transactions — nature, amounts, outstanding balances, terms | [ ] Included in draft FS |
| 4 | Amount due to {{related_parties.holding_company.name}} — {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} | [ ] Included in draft FS |
| 5 | Amount due from {{related_parties.related_company.name}} — {{sofp.current_assets.amount_due_from_related_company|rm}} | [ ] Included in draft FS |
| 6 | Amount due from {{related_parties.director.name}} — {{sofp.current_assets.amount_due_from_director|rm}} | [ ] Included in draft FS |
| 7 | Terms and conditions of related party balances (interest rate, repayment terms, secured/unsecured) | [ ] Included in draft FS |
| 8 | Provision for doubtful debts on related party balances | [ ] Included in draft FS |

### 6.2 Assessment of Arm's Length Terms

| Transaction | Arm's Length Assessment |
|-------------|----------------------|
| Amount due to holding company | Advance appears to be interest-free and unsecured. **Not at arm's length** — a third party would not provide funding of this magnitude without interest and security. However, this is consistent with intra-group funding arrangements. Disclosure of terms is required. |
| Amount due from related company | Loan/advance appears to be interest-free. **Not at arm's length** — a third party loan would carry interest. Disclosure of terms is required. |
| Amount due from director | Advance appears to be interest-free. **Not at arm's length**. Consider S228 implications. |

---

## 7. Assertion-Level Testing Summary

| Assertion | Risk | Procedure | Result |
|-----------|------|-----------|--------|
| **Completeness** | All related parties and transactions identified | Management inquiry, SSM search, TB review, bank statement review | [To be completed] |
| **Existence/Occurrence** | Related party transactions actually occurred | Trace to bank statements and supporting documents | [To be completed] |
| **Accuracy** | Balances are correctly recorded | Confirm with counterparties; reconcile to supporting schedules | [Reconciliation difference noted for ABC Related Co — Section 3.2] |
| **Valuation** | Receivables are recoverable; no impairment needed | Assess financial capacity of counterparties; review post year-end receipts | [To be completed] |
| **Classification** | Properly classified as current/non-current; proper segregation between trade and non-trade | Review repayment terms; assess letter of financial support for non-current classification | [To be completed] |
| **Disclosure** | MPERS Section 33 disclosure requirements met | Review draft financial statements for completeness of RPT disclosures | [To be completed] |
| **Rights & Obligations** | Entity has right to receivables; obligation for payables is valid | Review agreements and confirmations | [To be completed] |

---

## 8. Conclusion

### Summary of Findings

1. **Related parties identified:** Three related parties have been identified with significant balances relative to the Company's total assets of {{sofp.total_assets|rm}}.

2. **Holding company dependence:** The Company is entirely dependent on funding from {{related_parties.holding_company.name}} ({{sofp.non_current_liabilities.amount_due_to_holding_company|rm}}). This is a going concern matter (Cross-ref: F1).

3. **Intercompany receivable:** The amount due from {{related_parties.related_company.name}} of {{sofp.current_assets.amount_due_from_related_company|rm}} requires confirmation and recoverability assessment. A reconciliation difference exists that must be resolved.

4. **Director advance:** The advance to {{related_parties.director.name}} of {{sofp.current_assets.amount_due_from_director|rm}} requires assessment of S228 Companies Act 2016 compliance.

5. **Transfer pricing:** Significant cross-border related party balance with the foreign holding company requires TP documentation assessment.

6. **Arm's length:** None of the related party balances appear to be on arm's length terms (all interest-free). Adequate disclosure is required.

### Outstanding Items

- [ ] Intercompany confirmations from {{related_parties.holding_company.name}} and {{related_parties.related_company.name}}
- [ ] Resolve reconciliation difference on ABC Related Co balance
- [ ] Assess S228 compliance for director advance
- [ ] Confirm TP documentation status
- [ ] Review completeness of RPT disclosures in draft financial statements
- [ ] Obtain management representation on completeness of related party information (F7)

---

| Prepared By | Date | Reviewed By | Date |
|---|---|---|---|
| [Preparer] | [Date] | [Reviewer] | [Date] |

**Cross-references:** A4 — Risk Assessment | C8 — RPT Receivables | D10 — Amount Due to Holding Co | F1 — Going Concern | F2 — Subsequent Events | F7 — MRL | G6 — Notes to FS | H2 — Query Log
