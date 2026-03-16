# D3 - Retained Earnings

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
- Retained earnings (accumulated losses) of {{sofp.retained_earnings|rm}} are accurately stated
- The movement in retained earnings is consistent with the audited profit or loss for the period
- Retained earnings are properly classified and disclosed per MPERS Section 22

## 2. Scope & Standards

| Standard | Requirement |
|----------|-------------|
| ISA 500 | Sufficient appropriate audit evidence |
| ISA 510 | Initial audit engagements — opening balances |
| MPERS Section 22 | Equity |

**Maiden Audit Consideration (ISA 510):** This is the first financial period of the company. Opening retained earnings are nil (at incorporation). No predecessor auditor exists.

## 3. Risk Assessment

| Risk | Level | Assertion | Response |
|------|-------|-----------|----------|
| Misstatement of loss for the period flowing into retained earnings | Moderate | Accuracy | Cross-reference to audited SOCI |
| Inappropriate adjustments to retained earnings | Low | Occurrence | Review journal entries to retained earnings |
| Non-disclosure of significant restrictions | Low | Presentation & Disclosure | Enquiry of management |

**Cross-reference:** Risk assessment per A4_Risk_Assessment.md

## 4. Procedures Performed

### 4.1 Roll-Forward of Retained Earnings

| Description | Amount (RM) |
|-------------|-------------|
| **Opening balance (at incorporation)** | Nil |
| Add: Profit for the period | — |
| Less: Loss for the period | {{soci.loss_after_tax|rm}} |
| Add: Other comprehensive income | {{soci.other_comprehensive_income|rm}} |
| Less: Dividends declared | Nil |
| Add/Less: Prior period adjustments | Nil |
| **Closing retained earnings at {{company.financial_year_end}}** | {{sofp.retained_earnings|rm}} |

### 4.2 Reconciliation Check

| Item | Amount | Source |
|------|--------|--------|
| Loss for the period per SOCI | {{soci.loss_after_tax|rm}} | E — Income Statement working papers |
| Retained earnings per SOFP | {{sofp.retained_earnings|rm}} | Trial Balance / SOFP |
| **Difference** | **Nil** | Agrees |

### 4.3 Verification of Components

| Component | Procedure | Result |
|-----------|-----------|--------|
| Revenue | Confirmed nil — no revenue-generating activities | See E1 (not applicable) |
| Other income (interest) | Verified to bank statements | See E3_Other_Income.md |
| Administrative expenses | Vouched and analytically reviewed | See E4_Administrative_Expenses.md |
| Tax expense | Confirmed nil — losses, no tax payable | See E8_Tax_Expense.md |
| Dividends | Confirmed nil — no dividends declared (accumulated losses) | N/A |
| Prior year adjustments | N/A — maiden year | N/A |

### 4.4 Journal Entry Review

| Procedure | Result |
|-----------|--------|
| Reviewed all journal entries posted directly to retained earnings account | [No entries / Entries noted — detail below] |
| Verified no inappropriate reclassifications | [Result] |
| Confirmed opening balance is nil (new incorporation) | Confirmed |

### 4.5 Impact of Proposed Adjustments

| Adjustment | Amount (RM) | Impact on Retained Earnings |
|------------|-------------|----------------------------|
| YYC proposed accruals (salary, EPF, SOCSO, PCB, professional fees) | {{accruals_proposed.total|rm}} | Would increase loss, further reduce retained earnings |
| **Adjusted retained earnings (if accruals booked)** | *See F6_Summary_of_Differences.md* | |

**Note:** If the proposed accruals of {{accruals_proposed.total|rm}} are booked, the accumulated loss would increase. See F6 for assessment of whether adjustments exceed the trivial threshold of {{audit.materiality.trivial_threshold|rm}}.

## 5. Assertion-Level Testing

| Assertion | Procedure | Result | Conclusion |
|-----------|-----------|--------|------------|
| **Existence** | N/A — retained earnings is a residual balance | — | — |
| **Completeness** | Verified all P&L items flow through to retained earnings; no off-book items | [Result] | [Satisfactory / Exception] |
| **Accuracy & Valuation** | Roll-forward agrees: Opening nil + loss for period = closing {{sofp.retained_earnings|rm}} | [Result] | [Satisfactory / Exception] |
| **Classification** | Classified as equity (accumulated losses) per MPERS Section 22 | [Result] | [Satisfactory / Exception] |
| **Cut-off** | All income and expense items recorded in correct period | [Result] | [Satisfactory / Exception] |
| **Presentation & Disclosure** | Disclosed as "Accumulated losses" on face of SOFP | [Result] | [Satisfactory / Exception] |

## 6. Evidence Evaluation

| Evidence | Source | Reliability | Sufficiency |
|----------|--------|-------------|-------------|
| Trial balance | Internal (client) | Moderate | Sufficient |
| Audited SOCI (cross-reference) | Internal (audit work) | High | Sufficient |
| Bank statements (interest income) | External (bank) | High | Sufficient |
| Supporting vouchers (expenses) | Internal/External | Moderate-High | Sufficient |

## 7. Maiden Audit — ISA 510 Considerations

| ISA 510 Requirement | Assessment |
|---------------------|------------|
| Opening balances — existence and accuracy | Confirmed: nil at incorporation (new company, no prior period) |
| Accounting policies consistently applied | N/A — first period; policies established in this period |
| Predecessor auditor | N/A — no predecessor (maiden audit) |
| Effect on current period opinion | No modification required — opening balances confirmed as nil |

## 8. Going Concern Impact

The accumulated losses of {{sofp.retained_earnings|rm}} contribute to a net liability position of {{sofp.net_assets|rm}}. This is a going concern indicator — see F1_Going_Concern.md for full assessment.

## 9. Issues & Findings

| # | Issue | Impact | Resolution |
|---|-------|--------|------------|
| 1 | Company has accumulated losses exceeding share capital, resulting in net liability position | High — going concern indicator | Financial support letter required from holding company — see F1 |
| 2 | Proposed accruals of {{accruals_proposed.total|rm}} not yet booked | Moderate — would increase accumulated losses | Assess impact — see F6 |

## 10. Conclusion

Based on the audit procedures performed, the retained earnings (accumulated losses) balance of {{sofp.retained_earnings|rm}} as at {{company.financial_year_end}} is fairly stated in all material respects.

The balance represents the net loss for the maiden financial period from incorporation to {{company.financial_year_end}}, with opening retained earnings of nil confirmed. The roll-forward reconciles without exception.

The net liability position arising from accumulated losses is a going concern indicator — refer to F1_Going_Concern.md for the going concern assessment.

---

| **Prepared by** | **Reviewed by** |
|-----------------|-----------------|
| {{audit.preparer}} | {{audit.reviewer}} |
| Date: {{current_date}} | Date: |
