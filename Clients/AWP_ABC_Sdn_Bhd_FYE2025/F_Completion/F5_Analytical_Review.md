# F5 - Overall Analytical Review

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

To perform an overall analytical review of the financial statements as a final completion procedure (ISA 520), to:
- Assess whether the financial statements are consistent with the auditor's understanding of the entity
- Identify any previously unrecognised risks of material misstatement
- Form an overall conclusion on the financial statements as a whole

## 2. Scope & Standards

| Standard | Requirement |
|----------|-------------|
| ISA 520 | Analytical procedures — final overall review |
| ISA 315 | Risk assessment — expectation formation |
| ISA 330 | Responses to assessed risks |

**Maiden audit limitation:** No prior year comparatives are available. The analytical review focuses on internal consistency, ratio analysis, and reasonableness rather than year-on-year trends.

## 3. Financial Position Summary

### 3.1 Statement of Financial Position — Key Figures

| Item | Amount (RM) | % of Total Assets |
|------|-------------|-------------------|
| **Non-Current Assets** | | |
| PPE — Property (land + building) | {{sofp.ppe_property_nbv|rm}} | ~28.7% |
| PPE — Motor vehicle | {{sofp.ppe_mv_nbv|rm}} | ~3.4% |
| **Total non-current assets** | {{sofp.total_non_current_assets|rm}} | **~32.1%** |
| **Current Assets** | | |
| Amount due from related company | {{sofp.amount_due_from_related_company|rm}} | ~57.4% |
| Cash and bank balances | {{sofp.cash_and_bank_balances|rm}} | ~5.9% |
| Other receivables | {{sofp.other_receivables|rm}} | ~4.0% |
| Amount due from director | {{sofp.amount_due_from_director|rm}} | ~0.4% |
| Deposits and prepayments | {{sofp.deposits_and_prepayments|rm}} | ~0.2% |
| **Total current assets** | {{sofp.total_current_assets|rm}} | **~67.9%** |
| **Total assets** | **{{sofp.total_assets|rm}}** | **100%** |
| | | |
| **Equity** | | |
| Share capital | {{sofp.share_capital|rm}} | |
| Retained earnings (accumulated losses) | {{sofp.retained_earnings|rm}} | |
| **Total equity** | **{{sofp.total_equity|rm}}** | **Deficit** |
| **Current Liabilities** | | |
| Amount due to holding company | {{sofp.amount_due_to_holding_company|rm}} | |
| **Total liabilities** | **{{sofp.total_liabilities|rm}}** | |
| **Total equity and liabilities** | **{{sofp.total_equity_and_liabilities|rm}}** | |

### 3.2 Statement of Comprehensive Income — Key Figures

| Item | Amount (RM) |
|------|-------------|
| Revenue | {{soci.revenue|rm}} |
| Other income (interest income) | {{soci.other_income|rm}} |
| Administrative expenses | {{soci.administrative_expenses|rm}} |
| **Loss before tax** | **{{soci.loss_before_tax|rm}}** |
| Tax expense | {{soci.tax_expense|rm}} |
| **Loss after tax / Total comprehensive loss** | **{{soci.loss_after_tax|rm}}** |

## 4. Key Financial Ratios

### 4.1 Liquidity Ratios

| Ratio | Formula | Value | Assessment |
|-------|---------|-------|------------|
| **Current ratio** | Current assets / Current liabilities | {{sofp.total_current_assets|rm}} / {{sofp.total_current_liabilities|rm}} = **~0.66x** | **Below 1.0** — current liabilities exceed current assets. However, the sole current liability is the amount due to holding company which is unlikely to be demanded. |
| **Quick ratio** | (Current assets - inventory) / Current liabilities | Same as current ratio (no inventory) = **~0.66x** | Same as above — no inventory |
| **Cash ratio** | Cash / Current liabilities | {{sofp.cash_and_bank_balances|rm}} / {{sofp.total_current_liabilities|rm}} = **~0.06x** | Very low — but misleading as the holding company balance is not a typical trade creditor |

### 4.2 Solvency Ratios

| Ratio | Formula | Value | Assessment |
|-------|---------|-------|------------|
| **Debt-to-equity** | Total liabilities / Total equity | {{sofp.total_liabilities|rm}} / {{sofp.total_equity|rm}} = **Negative** | **Not meaningful** — equity is negative. Company is technically insolvent on a balance sheet basis. |
| **Debt-to-assets** | Total liabilities / Total assets | {{sofp.total_liabilities|rm}} / {{sofp.total_assets|rm}} = **~1.02x** | **Liabilities exceed assets** — net liability position |
| **Interest coverage** | Profit before interest and tax / Interest expense | N/A — no interest expense (interest-free funding) | N/A |

### 4.3 Activity/Efficiency Ratios

| Ratio | Formula | Value | Assessment |
|-------|---------|-------|------------|
| **Asset turnover** | Revenue / Total assets | {{soci.revenue|rm}} / {{sofp.total_assets|rm}} = **0.00** | No revenue — investment holding company |
| **Return on assets** | Profit after tax / Total assets | {{soci.loss_after_tax|rm}} / {{sofp.total_assets|rm}} = **~-2.3%** | Negative — loss-making |
| **Return on equity** | Profit after tax / Total equity | N/A — negative equity | Not meaningful |

### 4.4 Expense Analysis Ratios

| Ratio | Value | Assessment |
|-------|-------|------------|
| Admin expenses / Total assets | {{soci.administrative_expenses|rm}} / {{sofp.total_assets|rm}} = **~2.4%** | Reasonable for investment holding entity |
| Depreciation / PPE gross cost | {{soci.expenses_detail.depreciation|rm}} / {{sofp.ppe_total_cost|rm}} = **~3.4%** | Blended rate — consistent with 2% building + 20% SL on vehicle |
| Interest income / Cash balance | {{soci.interest_income|rm}} / {{sofp.cash_and_bank_balances|rm}} = **~1.1%** | Reasonable for bank deposit rates |

## 5. Analytical Observations

### 5.1 Asset Composition Analysis

| Observation | Assessment | Follow-up |
|-------------|-----------|-----------|
| **57.4% of assets are amounts due from related company** | Concentration risk — single counterparty. Recoverability dependent on related company's financial position. | Assess recoverability — see C5 |
| **32.1% in PPE (property + motor vehicle)** | Appropriate for investment holding company | Verify valuation — see C1 |
| **5.9% in cash** | Adequate for near-term operations | Reasonable |
| **4.0% in other receivables** | Debit balance in creditor — unusual | Verify nature — see C6 |

### 5.2 Funding Structure Analysis

| Observation | Assessment | Follow-up |
|-------------|-----------|-----------|
| **100% funded by holding company** | No external bank borrowings; entirely dependent on single source of funding | Going concern risk — see F1 |
| **Interest-free funding** | Below market terms — TP implications | See D5 and F3 |
| **No formal loan agreements** | Terms unclear; classified as on-demand | See D5 |

### 5.3 Income Statement Analysis

| Observation | Assessment | Follow-up |
|-------------|-----------|-----------|
| **Zero revenue** | Consistent with investment holding entity in maiden year | Expected |
| **Only income is bank interest** | {{soci.interest_income|rm}} — consistent with cash balance | Reasonable |
| **Depreciation is 46.9% of total expenses** | Non-cash item; largest single expense | Recalculate — see C1 |
| **No salary expense in TB** | Despite having 10 employees — payroll may be paid by related party or accrued | Critical — see D8 |
| **No professional fee accruals** | Accounting, audit, tax fees not recorded | See D8 — proposed accruals |

### 5.4 Unusual Items / Anomalies

| # | Item | Amount (RM) | Observation | Action |
|---|------|-------------|-------------|--------|
| 1 | Other receivables — debit balance in creditor | {{sofp.other_receivables|rm}} | DE Creative Art Design — overpayment or advance. Unusual for a single creditor. | Verify — see C6 |
| 2 | No accruals recorded despite having employees | See D8 | Significant completeness risk | See D8 |
| 3 | Agent fee | {{soci.expenses_detail.agent_fee|rm}} | Nature and recipient unclear | Vouch — see E4 |
| 4 | Penalty charges | {{soci.expenses_detail.penalty_charges|rm}} | What penalty? Late payment? | Investigate — see E4 |
| 5 | Motor vehicle rental despite owning vehicle | {{soci.expenses_detail.rental_motor_vehicle|rm}} | Business rationale unclear | Enquire — see E4 |

## 6. Consistency Assessment

| Test | Result | Consistent? |
|------|--------|-------------|
| Total assets = Total equity + Total liabilities | {{sofp.total_assets|rm}} = {{sofp.total_equity_and_liabilities|rm}} | [ ] Yes / [ ] No |
| Loss for period = Opening RE - Closing RE | {{soci.loss_after_tax|rm}} = 0 - {{sofp.retained_earnings|rm}} | [ ] Yes / [ ] No |
| TB debits = TB credits | [Verify] | [ ] Yes / [ ] No |
| Depreciation per SOCI = Accum. deprn. per SOFP (maiden year) | {{soci.expenses_detail.depreciation|rm}} vs {{sofp.ppe_total_accum_deprn|rm}} | [ ] Yes / [ ] No |
| Interest income reasonable given cash balance | {{soci.interest_income|rm}} on {{sofp.cash_and_bank_balances|rm}} avg balance | [ ] Yes / [ ] No |

## 7. Overall Assessment

| Question | Answer |
|----------|--------|
| Are the financial statements consistent with the auditor's understanding of the entity? | **Yes** — investment holding company in maiden year, funded by holding company, no revenue, incurring setup/holding costs |
| Any previously unrecognised risks of material misstatement identified? | **Completeness of accruals** (identified in D8); **recoverability of amount due from related company** (C5) |
| Any matters requiring further investigation? | Agent fee nature; design fee capitalisation; motor vehicle rental rationale |
| Overall, are the financial statements internally consistent? | **Yes** — subject to posting of proposed accruals |

## 8. Conclusion

Based on the overall analytical review performed, the financial statements of {{company.name}} for the period ended {{company.financial_year_end}} are **internally consistent** and **consistent with the auditor's understanding of the entity**.

**Key observations:**
1. The company is in a **net liability position** of {{sofp.net_assets|rm}} — going concern material uncertainty (see F1)
2. **57.4% of assets** are concentrated in the amount due from related company — recoverability risk
3. **100% funded** by the holding company — dependency risk
4. **Proposed accruals** of {{accruals_proposed.total|rm}} should be booked — see D8 and F6
5. No unexpected relationships or trends identified that would indicate previously unrecognised material misstatement risks

The analytical review supports the conclusions reached in the individual working papers, subject to resolution of the outstanding items identified therein.

---

| **Prepared by** | **Reviewed by** |
|-----------------|-----------------|
| {{audit.preparer}} | {{audit.reviewer}} |
| Date: {{current_date}} | Date: |
