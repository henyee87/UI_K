# C5 — Amount Due from Related Company and Director

| Field | Detail |
|-------|--------|
| **Client** | {{company.name}} |
| **Financial Year End** | {{company.financial_year_end}} |
| **Subject** | Related Party Receivables — Amount Due from Related Company and Director |
| **W/P Ref** | C5 |
| **Prepared By** | [Preparer] |
| **Date** | [Date] |
| **Reviewed By** | [Reviewer] |

---

## 1. Objective

To obtain sufficient appropriate audit evidence that amounts due from related parties as at {{company.financial_year_end}} are:

- **Exist** — recorded receivables represent genuine amounts owed to the entity
- **Complete** — all related party transactions and balances are identified and recorded
- **Accurately valued** — balances are correctly stated and recoverable
- **Rights** — the entity has legally enforceable right to collect these amounts
- **Disclosure** — all related party relationships and transactions are properly disclosed per MPERS Section 33

**ISA References:** ISA 550 (Related Parties), ISA 500 (Audit Evidence), ISA 505 (External Confirmations), ISA 315 (Risk Assessment)

---

## 2. Risk Assessment & Linkage to A4

| Risk ID | Risk Description | Assertion | Inherent Risk | Control Risk | Audit Risk | Response |
|---------|-----------------|-----------|---------------|--------------|------------|----------|
| A4-C5-01 | Related party balances are significant and may not be at arm's length | Valuation, Disclosure | High | High | High | Verify terms, assess recoverability, ensure full RPT disclosure |
| A4-C5-02 | Amount due from related company (RM {{sofp.current_assets.amount_due_from_related_company}}) represents 57% of total assets — concentration risk | Existence, Valuation | High | High | High | Send intercompany confirmation; verify counterparty's ability to repay |
| A4-C5-03 | Director advance (RM {{sofp.current_assets.amount_due_from_director}}) may breach S228 Companies Act 2016 | Rights, Compliance | High | High | High | Assess S228 compliance; verify board approval |
| A4-C5-04 | Intercompany balances may not agree between entities (L3 variance noted) | Accuracy | High | High | High | Reconcile intercompany balances; investigate differences |
| A4-C5-05 | Related party transactions may be used for fraud or earnings manipulation (ISA 240) | All | High | High | High | Evaluate business rationale; verify with external evidence |

---

## 3. Materiality Assessment

| Threshold | Amount |
|-----------|--------|
| Planning Materiality (PM) | RM {{audit.materiality.planning_materiality}} |
| Performance Materiality | RM {{audit.materiality.performance_materiality}} |
| Trivial Threshold | RM {{audit.materiality.trivial_threshold}} |

**Amount due from related company of RM {{sofp.current_assets.amount_due_from_related_company}}** is highly material — exceeds PM by a factor of 57x. Full substantive testing and ISA 550 procedures mandatory.

**Amount due from director of RM {{sofp.current_assets.amount_due_from_director}}** is below PM but has regulatory significance (S228 Companies Act 2016). Substantive testing required.

---

## 4. Related Party Identification (ISA 550)

### 4.1 Identified Related Parties

| # | Name | Relationship | Nature of Transactions | Balance (RM) |
|---|------|-------------|----------------------|-------------|
| 1 | {{related_parties.holding_company.name}} | {{related_parties.holding_company.relationship}} | Capital injection / advances to fund operations | Due **to** holding co: {{related_parties.holding_company.balance_due_to}} |
| 2 | {{related_parties.related_company.name}} | {{related_parties.related_company.relationship}} | Intercompany loan and advances | Due **from** related co: {{related_parties.related_company.balance_due_from}} |
| 3 | {{related_parties.director.name}} | {{related_parties.director.relationship}} | Advance to director | Due **from** director: {{related_parties.director.balance_due_from}} |

### 4.2 ISA 550 Procedures Performed

| Procedure | Status |
|-----------|--------|
| Enquire of management regarding related party relationships and transactions | [To be performed] |
| Review SSM company search for directorship and shareholding links | [To be performed] |
| Review minutes of directors' meetings for related party approvals | [To be performed] |
| Inspect register of directors and shareholders | [To be performed] |
| Assess whether any previously unidentified related parties exist | [To be performed] |
| Review significant transactions outside normal business operations | [To be performed] |

---

## 5. Amount Due from Related Company — {{related_parties.related_company.name}}

### 5.1 Movement Schedule

| Description | Amount (RM) |
|-------------|-------------|
| Opening balance | {{related_company_account.abc_related_co.opening_balance}} |
| Cash injected | {{related_company_account.abc_related_co.cash_injected}} |
| Payment received | {{related_company_account.abc_related_co.payment}} |
| Payment on behalf — tax | {{related_company_account.abc_related_co.payment_on_behalf_tax}} |
| Loan advanced to related co | {{related_company_account.abc_related_co.loan}} |
| **Closing balance per L3 schedule** | **{{related_company_account.abc_related_co.closing_balance}}** |
| **Balance per TB** | **{{related_company_account.abc_related_co.tb_balance}}** |

> **VARIANCE NOTED:** {{related_company_account.abc_related_co.note}}
> This difference must be investigated and resolved.

### 5.2 Assertion-Level Testing

#### 5.2.1 Existence — Confirmation (ISA 505)

| Procedure | Detail |
|-----------|--------|
| Send intercompany balance confirmation to {{related_parties.related_company.name}} | Request confirmation of balance of RM {{sofp.current_assets.amount_due_from_related_company}} as at {{company.financial_year_end}} |
| Confirmation method | Direct written confirmation to management of related company |
| Expected response date | [Insert — allow 2–3 weeks] |
| If no response received | Perform alternative procedures: inspect GL of counterparty, review post-year-end receipts |

#### 5.2.2 Accuracy — Reconciliation

| Procedure | Result |
|-----------|--------|
| Agree opening balance (nil — first year) | Agreed — RM {{related_company_account.abc_related_co.opening_balance}} |
| Vouch major transactions to supporting documents: | |
| — Loan of RM {{related_company_account.abc_related_co.loan}} | [Vouch to loan agreement, board resolution, bank transfer evidence] |
| — Tax payment of RM {{related_company_account.abc_related_co.payment_on_behalf_tax}} | [Vouch to tax payment receipt, confirm payment on behalf arrangement] |
| Reconcile L3 schedule to TB balance | **Variance of RM 8,100 exists** — [Investigate cause] |
| Agree closing balance to TB | Per TB: RM {{related_company_account.abc_related_co.tb_balance}} |

#### 5.2.3 Valuation — Recoverability Assessment

| Factor | Assessment |
|--------|-----------|
| Financial position of {{related_parties.related_company.name}} | [Obtain latest financial statements — assess net asset position] |
| Ability to repay | [Assess — does related company have sufficient assets/cash flow?] |
| Historical repayment pattern | N/A — first year, loan only recently advanced |
| Any impairment indicators | [Assess — if related company is in financial difficulty, provision may be needed] |
| Management's assessment of recoverability | [Obtain written representation] |

**Note:** Given the balance of RM {{sofp.current_assets.amount_due_from_related_company}} is 57% of total assets (RM {{sofp.total_assets}}), recoverability is a **critical audit area**. If {{related_parties.related_company.name}} is unable to repay, the impact would be material and could affect going concern assessment.

#### 5.2.4 Rights — Legal Enforceability

| Procedure | Result |
|-----------|--------|
| Inspect loan agreement between {{company.name}} and {{related_parties.related_company.name}} | [Obtain and review — verify terms, interest rate, repayment schedule] |
| Verify board approval for the intercompany loan | [Inspect board resolution] |
| Assess arm's length terms | [Compare to market lending rates — interest-free loans require disclosure and possible present value adjustment under MPERS] |
| Verify no set-off against amounts due to holding company | [Assess legal right of set-off] |

### 5.3 Terms of Intercompany Balance

| Term | Detail |
|------|--------|
| Interest rate | [To be confirmed — if nil, assess if present value adjustment required under MPERS S11] |
| Repayment terms | [To be confirmed — demand or fixed repayment?] |
| Security / collateral | [To be confirmed] |
| Board approval | [To be confirmed] |
| Written agreement | [To be confirmed — must obtain formal loan agreement] |

---

## 6. Amount Due from Director — {{related_parties.director.name}}

### 6.1 Movement Schedule

| Description | Amount (RM) |
|-------------|-------------|
| Opening balance | {{director_account.tan_leng_zai.opening_balance}} |
| Advances to director | {{director_account.tan_leng_zai.advances_to_director}} |
| Repayments received | — |
| **Closing balance** | **{{sofp.current_assets.amount_due_from_director}}** |

### 6.2 Section 228 Companies Act 2016 — Compliance Assessment

**S228 prohibits a company from making a loan to its directors** or directors of its holding company, except under prescribed exceptions.

| Assessment Factor | Detail |
|-------------------|--------|
| Amount of advance | RM {{sofp.current_assets.amount_due_from_director}} |
| Director involved | {{related_parties.director.name}} |
| Nature of advance | {{related_parties.director.nature}} |
| Board approval obtained? | [To be confirmed] |
| Does advance fall within S228 exceptions? | [Assess — possible exceptions: (a) for company expenses; (b) housing loan scheme; (c) amount < RM 20,000 for personal use with board approval] |
| Advance exceeds RM 20,000 threshold | **Yes** — RM {{sofp.current_assets.amount_due_from_director}} exceeds RM 20,000 threshold |

> **POTENTIAL COMPLIANCE ISSUE:** The advance of RM {{sofp.current_assets.amount_due_from_director}} to director {{related_parties.director.name}} may contravene S228 of the Companies Act 2016 if it does not fall within a prescribed exception. This must be discussed with management and potentially reported in the Management Representation Letter.

### 6.3 Assertion-Level Testing

| Assertion | Procedure | Result |
|-----------|-----------|--------|
| Existence | Obtain direct confirmation from {{related_parties.director.name}} | [To be performed] |
| Accuracy | Vouch advance to bank statement / payment voucher | [To be performed] |
| Valuation | Assess recoverability — director's ability to repay | [To be performed] |
| Rights | Verify terms — interest rate, repayment schedule, security | [To be confirmed] |
| Compliance | Assess S228 compliance — obtain legal opinion if necessary | [To be performed] |

### 6.4 Terms of Director Advance

| Term | Detail |
|------|--------|
| Interest rate | [To be confirmed] |
| Repayment terms | [To be confirmed] |
| Security | [To be confirmed] |
| Board resolution approving advance | [To be obtained] |
| Purpose of advance | [To be confirmed with management] |

---

## 7. Related Party Disclosure Requirements (MPERS Section 33)

| Disclosure Requirement | Included? |
|----------------------|-----------|
| Nature of related party relationship | [To verify in FS notes] |
| Description of transactions during the period | [To verify] |
| Outstanding balances at year end | [To verify] |
| Terms and conditions (interest, security, repayment) | [To verify] |
| Allowances for doubtful debts on related party balances | [Assess if required] |
| Key management personnel compensation | [To verify] |

---

## 8. Evidence Evaluation

| Evidence | Source | Reliability | Sufficiency |
|----------|--------|------------|-------------|
| Intercompany confirmation | External (related company management) | Medium — related party, not fully independent | Necessary but not sufficient alone |
| Director confirmation | External (director) | Low — director is management | Requires corroborating evidence |
| Loan agreements | Internal/External | Medium-High | Essential for terms verification |
| Board resolutions | Internal | Medium | Essential for authorisation evidence |
| Bank statements showing transfers | External (bank) | High | Corroborates existence of transactions |
| SSM company search | External (SSM) | High | Confirms relationships |
| Related company financial statements | External (if audited) | Medium-High | Essential for recoverability assessment |

---

## 9. Issues and Queries

| # | Issue | W/P Ref | Priority | Status |
|---|-------|---------|----------|--------|
| 1 | **L3 schedule variance** — difference between L3 closing balance and TB balance of RM 8,100. Investigate cause and resolve. | C5 | High | **Open** |
| 2 | **S228 compliance** — director advance of RM {{sofp.current_assets.amount_due_from_director}} may breach S228 Companies Act 2016. Obtain board resolution and legal advice. | C5 | High | **Open** |
| 3 | Obtain intercompany confirmation from {{related_parties.related_company.name}} for balance of RM {{sofp.current_assets.amount_due_from_related_company}} | C5 | High | **Open** |
| 4 | Obtain director confirmation from {{related_parties.director.name}} for balance of RM {{sofp.current_assets.amount_due_from_director}} | C5 | High | **Open** |
| 5 | Obtain formal loan agreement for intercompany loan — verify terms (interest, repayment, security) | C5 | High | **Open** |
| 6 | Obtain latest financial statements of {{related_parties.related_company.name}} — assess recoverability of RM {{sofp.current_assets.amount_due_from_related_company}} | C5 | High | **Open** |
| 7 | Assess if interest-free intercompany loan requires present value adjustment under MPERS S11 | C5 | Medium | **Open** |
| 8 | Verify all related party relationships via SSM search — confirm no undisclosed related parties | C5 | Medium | **Open** |

---

## 10. Conclusion

Related party receivables totalling RM {{sofp.current_assets.amount_due_from_related_company}} (related company) and RM {{sofp.current_assets.amount_due_from_director}} (director) have been recorded as at {{company.financial_year_end}}.

**Key findings:**

1. **Amount due from {{related_parties.related_company.name}}** (RM {{sofp.current_assets.amount_due_from_related_company}}) is highly material at 57% of total assets. A variance of RM 8,100 exists between the L3 schedule and TB which must be resolved. Intercompany confirmation and recoverability assessment are critical outstanding procedures.

2. **Amount due from director {{related_parties.director.name}}** (RM {{sofp.current_assets.amount_due_from_director}}) raises a potential S228 Companies Act 2016 compliance concern. Board approval must be obtained and the advance must be assessed against the prescribed exceptions.

3. Related party balances dominate the balance sheet of {{company.name}}, underscoring the entity's dependence on the group structure. This is consistent with the going concern risk assessment.

**Subject to resolution of all open items in Section 9**, related party receivables require further audit evidence before a conclusion can be reached on fair presentation.

---

*Cross-references: A4 (Risk Assessment — RPT risks), D_Liabilities (Amount due to holding company — {{related_parties.holding_company.name}}), F1 (Going Concern), F3 (Related Party Transactions summary)*
