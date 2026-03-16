# F3 - Related Party Transactions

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

To obtain sufficient appropriate audit evidence that:
- All related parties and related party transactions (RPTs) have been identified
- RPTs are properly authorised, recorded at appropriate amounts, and adequately disclosed
- ISA 550 requirements for related parties are fully addressed
- MPERS Section 33 disclosure requirements are met
- Companies Act 2016 s.228 requirements for RPTs are complied with

## 2. Scope & Standards

| Standard | Requirement |
|----------|-------------|
| ISA 550 | Related parties |
| ISA 240 | Fraud risk — RPTs as potential fraud indicators |
| ISA 315 | Risk assessment — understanding the entity's related party relationships |
| MPERS Section 33 | Related party disclosures |
| Companies Act 2016 s.228 | Related party transactions |

## 3. Risk Assessment

| Risk | Level | Assertion | Response |
|------|-------|-----------|----------|
| **Undisclosed related parties** | Moderate | Completeness | SSM search; management representations; review of unusual transactions |
| **Transactions not at arm's length** | High | Accuracy & Valuation | Assess terms; consider TP implications for cross-border RPT |
| **Dominant related party influence** | High | — | Holding company is sole funder — assess management override risk |
| **Incomplete RPT disclosures** | Moderate | Presentation & Disclosure | Verify all MPERS s.33 requirements met |
| **Previously unidentified RPTs** | Moderate | Completeness | Review bank statements and GL for unusual flows |

**Cross-reference:** Risk assessment per A4_Risk_Assessment.md

## 4. Identification of Related Parties

### 4.1 Related Party Register

| # | Related Party | Relationship | Nature of Relationship | How Identified |
|---|--------------|-------------|----------------------|----------------|
| 1 | {{related_parties.holding_company.name}} | {{related_parties.holding_company.relationship}} | Parent company — controls {{company.name}} | SSM search, management enquiry |
| 2 | {{related_parties.related_company.name}} | {{related_parties.related_company.relationship}} | Fellow subsidiary / related entity | Management enquiry, TB analysis |
| 3 | {{related_parties.director.name}} | {{related_parties.director.relationship}} | Director of {{company.name}} | SSM search, Form 49 |

### 4.2 Procedures to Identify Related Parties

| Procedure | Result |
|-----------|--------|
| Reviewed SSM company profile — directors, shareholders | Identified above parties |
| Enquired of management re: related parties | [Response to be documented] |
| Reviewed TB for intercompany accounts (450-xxxx series) | Identified holding company, related company, director accounts |
| Reviewed bank statements for recurring flows to/from same parties | [Result] |
| Searched for previously unidentified RPTs per ISA 550.21 | [Result] |
| Reviewed board minutes for RPT approvals | [Result] |
| Checked for common directors/shareholders with other entities | [Result] |

## 5. Related Party Transactions and Balances

### 5.1 Summary of RPT Balances

| Related Party | Nature | Balance (RM) | Direction | WP Ref |
|--------------|--------|-------------|-----------|--------|
| {{related_parties.holding_company.name}} | Advances from holding company | {{related_parties.holding_company.balance_due_to|rm}} | Due **TO** holding company | D5 |
| {{related_parties.related_company.name}} | Loan to related company / payments on behalf | {{related_parties.related_company.balance_due_from|rm}} | Due **FROM** related company | C5 |
| {{related_parties.director.name}} | Advance to director | {{related_parties.director.balance_due_from|rm}} | Due **FROM** director | C5 |

### 5.2 Detailed RPT Analysis

#### A. Amount Due to Holding Company — {{related_parties.holding_company.name}}

| Detail | Information |
|--------|-------------|
| Opening balance | Nil (maiden year) |
| Cash injected by holding company | {{holding_company_account.abc_holding_co.cash_injected_by_holding|rm}} |
| Repayments | Nil |
| Closing balance | {{sofp.amount_due_to_holding_company|rm}} |
| Nature | {{related_parties.holding_company.nature}} |
| Terms — Interest | Interest-free |
| Terms — Repayment | No fixed repayment schedule; repayable on demand |
| Terms — Security | Unsecured |
| Arm's length? | **No** — interest-free; market rate would apply |
| TP implications | Potential s.140A ITA adjustment — deemed interest |
| Formal agreement? | [ ] Yes / [ ] No |
| Board authorisation? | [ ] Yes / [ ] No |
| Confirmation obtained? | [ ] Yes / [ ] No |
| Cross-reference | D5_Amount_Due_To_Holding_Company.md |

#### B. Amount Due from Related Company — {{related_parties.related_company.name}}

| Detail | Information |
|--------|-------------|
| Opening balance | Nil (maiden year) |
| Movements: | |
| — Cash injected | {{related_company_account.abc_related_co.cash_injected|rm}} |
| — Payment received | {{related_company_account.abc_related_co.payment|rm}} |
| — Payment on behalf (tax) | {{related_company_account.abc_related_co.payment_on_behalf_tax|rm}} |
| — Loan to related company | {{related_company_account.abc_related_co.loan_to_related_co|rm}} |
| Closing balance | {{sofp.amount_due_from_related_company|rm}} |
| Nature | {{related_parties.related_company.nature}} |
| Terms — Interest | Interest-free |
| Terms — Repayment | No fixed repayment schedule |
| Terms — Security | Unsecured |
| Arm's length? | **No** — interest-free loan |
| Recoverability assessment | Assess ability of related company to repay |
| Impairment considered? | [ ] Yes — [Amount] / [ ] No — [Justification] |
| Formal agreement? | [ ] Yes / [ ] No |
| Board authorisation? | [ ] Yes / [ ] No |
| Confirmation obtained? | [ ] Yes / [ ] No |
| Cross-reference | C5_Related_Party_Receivables.md |

#### C. Amount Due from Director — {{related_parties.director.name}}

| Detail | Information |
|--------|-------------|
| Opening balance | Nil (maiden year) |
| Advance to director | {{related_parties.director.balance_due_from|rm}} |
| Repayments | Nil |
| Closing balance | {{sofp.amount_due_from_director|rm}} (Dr balance — owing by director) |
| Nature | {{related_parties.director.nature}} |
| Terms — Interest | Interest-free |
| Terms — Repayment | No fixed repayment schedule |
| Companies Act 2016 s.224 | Loan to directors — verify compliance |
| Board resolution? | [ ] Yes / [ ] No |
| BIK/deemed income implications? | Consider whether deemed interest applies |
| Cross-reference | C5_Related_Party_Receivables.md |

**Companies Act 2016 s.224 — Loans to Directors:** Section 224 generally prohibits a company from making loans to its directors unless exempted. Verify whether this advance complies with the exceptions under s.224(2) or whether it requires disclosure/approval.

## 6. RPT Transactions During the Period

### 6.1 Transaction Summary

| # | Related Party | Transaction Type | Amount (RM) | Business Rationale | Arm's Length? |
|---|--------------|-----------------|-------------|--------------------|----|
| 1 | {{related_parties.holding_company.name}} | Cash injections for property acquisition and working capital | {{holding_company_account.abc_holding_co.cash_injected_by_holding|rm}} | Funding investment holding activities | No (interest-free) |
| 2 | {{related_parties.related_company.name}} | Loan advanced / payments on behalf | {{sofp.amount_due_from_related_company|rm}} | Inter-group funding | No (interest-free) |
| 3 | {{related_parties.director.name}} | Advance to director | {{related_parties.director.balance_due_from|rm}} | [To be confirmed] | No (interest-free) |

### 6.2 Significant RPT — Assessment

| ISA 550 Requirement | Assessment |
|---------------------|------------|
| **Outside normal course of business?** | Holding company funding — within normal course for investment holding structure. Director advance — verify business purpose. |
| **Unusual terms or conditions?** | All RPTs are interest-free and unsecured — not at arm's length terms |
| **Business rationale** | Property holding funded by holding company — commercially rational for group structure |
| **Fraud risk indicators** | Dominant influence by holding company; director advance without clear business purpose — exercise professional skepticism |
| **Significant RPTs outside normal course** per ISA 550.23 | Director advance — assess whether this is outside normal business operations |

## 7. Transfer Pricing Summary

| RPT | TP Risk | Action Required |
|-----|---------|-----------------|
| Amount due to holding company (foreign entity — interest-free) | **High** — cross-border, interest-free, material amount | TP documentation; discuss with tax agent |
| Amount due from related company (local — interest-free) | **Moderate** — interest-free loan | Assess TP exposure |
| Amount due from director (interest-free) | **Low** — BIK/deemed income issue rather than TP | Verify compliance |

## 8. Assertion-Level Testing

| Assertion | Procedure | Result | Conclusion |
|-----------|-----------|--------|------------|
| **Existence** | Confirmed balances through GL analysis and tracing to bank statements | [Result] | [Satisfactory / Exception] |
| **Completeness** | Searched for unidentified related parties and undisclosed RPTs | [Result] | [Satisfactory / Exception] |
| **Accuracy & Valuation** | Agreed balances to sub-ledger, GL, and confirmations | [Result] | [Satisfactory / Exception] |
| **Rights & Obligations** | Assessed legal nature of each RPT; Companies Act compliance | [Result] | [Satisfactory / Exception] |
| **Classification** | Due to holding company as current liability; due from related company and director as current assets | [Result] | [Satisfactory / Exception] |
| **Presentation & Disclosure** | Verified MPERS s.33 disclosures — name, relationship, amount, terms | [Result] | [Satisfactory / Exception] |

## 9. Evidence Evaluation

| Evidence | Source | Reliability | Sufficiency |
|----------|--------|-------------|-------------|
| SSM company profile | External | High | Sufficient |
| Bank statements (transaction tracing) | External | High | Sufficient |
| Confirmations from related parties | External | High | Critical — pending |
| Board minutes (RPT authorisation) | Internal | Moderate | Corroborative |
| Management representations | Internal | Low | Supplementary |
| Loan agreements (if any) | Internal | Moderate | Corroborative |

## 10. MPERS Section 33 Disclosure Checklist

| Disclosure Requirement | Party 1: Holding Co | Party 2: Related Co | Party 3: Director |
|------------------------|---------------------|--------------------|--------------------|
| Name of related party | [ ] | [ ] | [ ] |
| Nature of relationship | [ ] | [ ] | [ ] |
| Description of transaction | [ ] | [ ] | [ ] |
| Amount of transaction during period | [ ] | [ ] | [ ] |
| Outstanding balance at YE | [ ] | [ ] | [ ] |
| Terms and conditions | [ ] | [ ] | [ ] |
| Provisions for doubtful debts | N/A | [ ] | [ ] |
| Expense for bad/doubtful debts | N/A | [ ] | [ ] |
| Key management compensation | N/A | N/A | [ ] |

**Key management personnel compensation:**
- Director's remuneration: [TO BE CONFIRMED — check if Tan Leng Zai receives remuneration]
- Fees: [TO BE CONFIRMED]
- Other benefits: [TO BE CONFIRMED]

## 11. Issues & Findings

| # | Issue | Impact | Status | Resolution |
|---|-------|--------|--------|------------|
| 1 | **All RPTs are interest-free** — not at arm's length | High — TP risk | Open | Discuss with tax agent; consider TP documentation |
| 2 | **No formal loan agreements** for any RPT balance | Moderate | Open | Recommend management formalise arrangements |
| 3 | **Director advance ({{related_parties.director.balance_due_from|rm}})** — CA 2016 s.224 compliance | Moderate | Open | Verify exemption or approval |
| 4 | **Confirmations pending** from all three related parties | High | Open | Issue confirmations |
| 5 | **Holding company is foreign entity** — additional TP scrutiny for cross-border RPT | Moderate | Open | See D5 |
| 6 | **Dominant influence** — holding company funds all operations | Noted | — | Exercise professional skepticism per ISA 550 |

## 12. Conclusion

Based on the audit procedures performed, three related parties have been identified:

1. **{{related_parties.holding_company.name}}** (holding company) — {{sofp.amount_due_to_holding_company|rm}} due to
2. **{{related_parties.related_company.name}}** (related company) — {{sofp.amount_due_from_related_company|rm}} due from
3. **{{related_parties.director.name}}** (director) — {{sofp.amount_due_from_director|rm}} due from

All RPTs are **interest-free and unsecured**, which is not at arm's length terms. Transfer pricing implications exist, particularly for the cross-border balance with the holding company.

Subject to obtaining confirmations and verifying compliance with CA 2016 s.224 (director advance), the RPT balances appear to be fairly stated.

**Adequate disclosure** must be made in the financial statements per MPERS Section 33, including the name and relationship of each party, the nature and amount of transactions, outstanding balances, and the terms and conditions.

---

| **Prepared by** | **Reviewed by** |
|-----------------|-----------------|
| {{audit.preparer}} | {{audit.reviewer}} |
| Date: {{current_date}} | Date: |
