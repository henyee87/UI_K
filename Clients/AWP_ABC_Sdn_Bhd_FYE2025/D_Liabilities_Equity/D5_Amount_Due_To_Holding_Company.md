# D5 - Amount Due to Holding Company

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
- The amount due to holding company of {{sofp.amount_due_to_holding_company|rm}} is accurately recorded and exists
- The balance represents bona fide transactions and is properly authorised
- Related party transaction requirements under ISA 550 and MPERS Section 33 are satisfied
- The nature of the balance (loan vs equity injection) is correctly classified
- Adequate disclosure is made in the financial statements

## 2. Scope & Standards

| Standard | Requirement |
|----------|-------------|
| ISA 550 | Related parties — identification, assessment, disclosure |
| ISA 500 | Sufficient appropriate audit evidence |
| ISA 505 | External confirmations |
| ISA 240 | Fraud risk — related party transactions |
| MPERS Section 33 | Related party disclosures |
| Companies Act 2016 s.228 | Related party transactions |

## 3. Risk Assessment

| Risk | Level | Assertion | Response |
|------|-------|-----------|----------|
| Balance does not exist / overstated | Moderate | Existence | Obtain holding company confirmation; review supporting documents |
| Transactions not at arm's length | Moderate | Accuracy & Valuation | Assess terms and conditions; consider transfer pricing implications |
| Incorrect classification (liability vs equity) | High | Classification | Evaluate substance of arrangement — demand loan vs permanent capital injection |
| Incomplete disclosure of RPT terms | Moderate | Presentation & Disclosure | Verify MPERS s.33 disclosures |
| Unauthorised transactions | Moderate | Rights & Obligations | Review board minutes for authorisation |
| Going concern dependency | High | — | Cross-reference to F1 going concern assessment |

**Inherent Risk:** Elevated — the balance of {{sofp.amount_due_to_holding_company|rm}} is highly material (exceeds total assets) and represents the primary funding mechanism. Going concern is dependent on continued support from the holding company.

**Cross-reference:** Risk assessment per A4_Risk_Assessment.md; going concern per F1_Going_Concern.md

## 4. Procedures Performed

### 4.1 Balance Confirmation (ISA 505)

| Detail | Information |
|--------|-------------|
| Confirmation sent to | {{related_parties.holding_company.name}} |
| Date sent | [DATE] |
| Balance confirmed | {{sofp.amount_due_to_holding_company|rm}} |
| Response received? | [ ] Yes / [ ] No |
| Balance per holding company records | [AMOUNT] |
| Difference (if any) | [AMOUNT] |
| Reconciliation of difference | [DETAIL] |

**If no response received:** Perform alternative procedures — review subsequent receipts/payments, trace to underlying documentation, obtain management representation.

### 4.2 Movement Schedule

| Description | Amount (RM) |
|-------------|-------------|
| **Opening balance (at incorporation)** | Nil |
| Cash injected by holding company during the period | {{holding_company_account.abc_holding_co.cash_injected_by_holding|rm}} |
| Repayments to holding company | Nil |
| Interest charged (if any) | Nil |
| Other adjustments | Nil |
| **Closing balance at {{company.financial_year_end}}** | {{sofp.amount_due_to_holding_company|rm}} |

### 4.3 Nature and Terms Analysis

| Assessment Criteria | Finding |
|---------------------|---------|
| **Nature of balance** | {{related_parties.holding_company.nature}} |
| **Formal loan agreement?** | [ ] Yes / [ ] No — if no, consider implications |
| **Interest bearing?** | No — interest-free |
| **Repayment terms** | No fixed repayment schedule — repayable on demand |
| **Security/collateral** | None |
| **Board resolution authorising borrowing** | [ ] Yes — [Date] / [ ] No — [Query raised] |
| **Transfer pricing implications** | Interest-free loan may trigger TP adjustments under s.140A ITA 1967 |

### 4.4 Classification Assessment — Liability vs Equity

This is a critical assessment given the magnitude of the balance and going concern implications.

| Factor | Assessment | Conclusion |
|--------|------------|------------|
| **Contractual obligation to repay?** | Repayable on demand (no formal agreement = presumed payable on demand) | Liability characteristic |
| **Fixed repayment schedule?** | No — at discretion of holding company | Mixed characteristic |
| **Interest obligation?** | No — interest-free | Equity-like characteristic |
| **Conversion rights?** | No conversion to equity documented | Liability characteristic |
| **Subordination?** | Not formally subordinated | Liability characteristic |
| **Financial support letter obtained?** | [Pending] — required for going concern | Key factor |
| **Substance over form assessment** | While the advance is interest-free with no fixed repayment, the absence of a formal subordination or conversion mechanism means the balance has the substance of a liability | **Classify as current liability** |

**Conclusion on classification:** The balance should be classified as a **current liability** (amount due to holding company) as it is repayable on demand. However, the financial support letter (if obtained) may provide evidence that the holding company will not demand repayment within 12 months.

**Recommendation:** Obtain a financial support letter from {{related_parties.holding_company.name}} confirming:
1. Continued financial support for at least 12 months from report date
2. No intention to demand repayment during that period
3. Willingness to subordinate the balance to other creditors if necessary

### 4.5 Detailed Testing — Sample of Transactions

| Date | Description | Amount (RM) | Document Ref | Verified? |
|------|-------------|-------------|--------------|-----------|
| [Date] | Cash injection — property acquisition | [Amount] | Bank statement / TT advice | [ ] |
| [Date] | Cash injection — motor vehicle purchase | [Amount] | Bank statement / TT advice | [ ] |
| [Date] | Cash injection — working capital | [Amount] | Bank statement / TT advice | [ ] |
| [Date] | Cash injection — operating expenses | [Amount] | Bank statement / TT advice | [ ] |

**Vouching approach:** Trace a sample of significant transactions to:
- Bank statements (both company's and holding company's if available)
- Board minutes authorising borrowing
- Fund transfer advices / telegraphic transfer records

### 4.6 ISA 550 — Related Party Procedures

| ISA 550 Requirement | Procedure Performed | Result |
|---------------------|---------------------|--------|
| Identify related parties | Holding company identified: {{related_parties.holding_company.name}} | Confirmed |
| Understand nature of relationship | {{related_parties.holding_company.relationship}} | Documented |
| Assess arm's length nature | Interest-free — not at arm's length (market rate would apply) | Exception noted — TP risk |
| Evaluate business rationale | Funding for property acquisition and operations — rational for investment holding structure | Reasonable |
| Determine if previously unidentified RPT | Reviewed bank statements for any undisclosed flows with holding company | [Result] |
| Assess fraud risk indicators | No indicators of fraudulent RPT identified | [Result] |
| Review board minutes for RPT approvals | [Result] | [Result] |

### 4.7 Transfer Pricing Assessment

| Factor | Assessment |
|--------|------------|
| Interest-free loan from foreign holding company | Potential TP issue under s.140A ITA 1967 |
| Arm's length interest rate | Should be benchmarked — e.g., prevailing bank lending rate |
| TP documentation requirement | Consider whether TP documentation is needed |
| Impact on tax computation | Deemed interest income may be imputed by LHDN |
| **Action required** | Raise query — discuss with client's tax agent regarding TP exposure |

## 5. Assertion-Level Testing

| Assertion | Procedure | Result | Conclusion |
|-----------|-----------|--------|------------|
| **Existence** | Confirmation sent to holding company; traced cash inflows to bank statements | [Result] | [Satisfactory / Exception] |
| **Completeness** | Reviewed bank statements for all inflows from holding company; compared to GL | [Result] | [Satisfactory / Exception] |
| **Accuracy & Valuation** | Agreed balance to GL, sub-ledger, and confirmation | [Result] | [Satisfactory / Exception] |
| **Rights & Obligations** | Company has obligation to repay; no formal loan agreement noted | [Result] | [Satisfactory / Exception] |
| **Classification** | Classified as current liability — repayable on demand | [Result] | [Satisfactory / Exception] |
| **Cut-off** | Verified last transactions before and after year end correctly recorded | [Result] | [Satisfactory / Exception] |
| **Presentation & Disclosure** | RPT disclosures per MPERS s.33 — name of party, nature of relationship, amount, terms | [Result] | [Satisfactory / Exception] |

## 6. Evidence Evaluation

| Evidence | Source | Reliability | Sufficiency |
|----------|--------|-------------|-------------|
| Holding company confirmation | External | High | Sufficient (if received) |
| Bank statements | External | High | Sufficient |
| Board minutes | Internal | Moderate | Corroborative |
| Loan agreement (if exists) | Internal | Moderate | Corroborative |
| Management representations | Internal | Low | Supplementary only |
| Financial support letter | External (holding company) | High | Critical for going concern |

## 7. Issues & Findings

| # | Issue | Impact | Status | Resolution |
|---|-------|--------|--------|------------|
| 1 | **No formal loan agreement** between company and holding company | High — terms unclear; classification uncertain | Open | Request management to formalise arrangement; obtain legal opinion if needed |
| 2 | **Interest-free loan — transfer pricing risk** | Moderate — potential TP adjustment by LHDN | Open | Raise with client's tax agent; consider TP documentation |
| 3 | **Financial support letter not yet obtained** | Critical — required for going concern assessment | Open | Request from {{related_parties.holding_company.name}} — see F1 |
| 4 | **Balance exceeds total assets** — company entirely dependent on holding company funding | High — going concern indicator | Noted | Cross-reference to F1_Going_Concern.md |
| 5 | **Board authorisation for borrowing** to be verified | Moderate | Open | Review board minutes |

## 8. Disclosure Requirements (MPERS Section 33)

| Disclosure Item | Required? | Included in FS? |
|-----------------|-----------|-----------------|
| Name of related party | Yes | [ ] |
| Nature of relationship | Yes | [ ] |
| Description of transaction | Yes | [ ] |
| Amount of transaction | Yes | [ ] |
| Outstanding balance at year end | Yes — {{sofp.amount_due_to_holding_company|rm}} | [ ] |
| Terms and conditions (interest rate, repayment, security) | Yes | [ ] |
| Provisions for doubtful debts / write-offs | N/A (payable) | N/A |
| Guarantees given/received | Yes (if any) | [ ] |

## 9. Conclusion

Based on the audit procedures performed, the amount due to holding company of {{sofp.amount_due_to_holding_company|rm}} as at {{company.financial_year_end}} appears to be fairly stated, subject to:

1. **Receipt of holding company confirmation** to verify the balance
2. **Obtaining a financial support letter** from {{related_parties.holding_company.name}} — critical for going concern (see F1)
3. **Resolution of transfer pricing exposure** regarding the interest-free nature of the advance
4. **Review of board minutes** for proper authorisation of borrowing

The balance is classified as a current liability (repayable on demand) and requires full related party disclosure under MPERS Section 33.

The company's dependence on this funding source is a significant going concern indicator — see F1_Going_Concern.md.

---

| **Prepared by** | **Reviewed by** |
|-----------------|-----------------|
| {{audit.preparer}} | {{audit.reviewer}} |
| Date: {{current_date}} | Date: |
