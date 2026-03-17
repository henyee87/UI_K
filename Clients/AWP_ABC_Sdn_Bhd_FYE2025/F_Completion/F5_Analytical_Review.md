# F5 - Final Analytical Review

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

| Item | Amount (RM) | % of Total Assets | Remark — Major Components & Transactions (per GL) |
|------|-------------|-------------------|----------------------------------------------------|
| **Non-Current Assets** | | | |
| PPE — Property (land + building) | {{sofp.ppe_property_nbv|rm}} | ~28.7% | No.1, Jalan Eko Botani 2/12 — purchased at RM 1,850,000 (10% deposit Jun 2024 + 90% balance). Additional costs: consent runner fees RM 5,000, legal fees RM 139,020. Depreciation RM 25,474 (2% SL). |
| PPE — Motor vehicle | {{sofp.ppe_mv_nbv|rm}} | ~3.4% | Toyota Alphard VG7733 — cost RM 273,200 + car plate RM 7,400. Depreciation RM 51,443 (20% SL). Purchased via Aspirasi Utara Sdn Bhd. |
| **Total non-current assets** | {{sofp.total_non_current_assets|rm}} | **~32.1%** | Two fixed assets only — property and vehicle. |
| **Current Assets** | | | |
| Amount due from related company | {{sofp.amount_due_from_related_company|rm}} | ~57.4% | Loan to ABC Related Co Sdn. Bhd. — RM 3,950,000 advanced, RM 35,267 repaid. Interest-free, no formal agreement. Largest single asset — concentration risk. |
| Cash and bank balances | {{sofp.cash_and_bank_balances|rm}} | ~5.9% | Single bank account (CIMB). Major inflows: advances from holding co (RM 6,974,388). Major outflows: loan to related co (RM 3,950,000), property purchase (RM 1,813,000). Interest earned RM 4,280. |
| Other receivables | {{sofp.other_receivables|rm}} | ~4.0% | DE Creative Art Design — debit balance of RM 275,699 in creditor ledger (overpayment/advance). Single counterparty — unusual, requires investigation. |
| Amount due from director | {{sofp.amount_due_from_director|rm}} | ~0.4% | 3 advances to Tan Leng Zai for business purposes (RM 10,000 + RM 10,000 + RM 5,000). Interest-free. |
| Deposits and prepayments | {{sofp.deposits_and_prepayments|rm}} | ~0.2% | Professional advisory fee deposit RM 6,000, renovation security deposit RM 3,000, hostel deposit RM 2,800, other deposits RM 3,621. |
| **Total current assets** | {{sofp.total_current_assets|rm}} | **~67.9%** | Dominated by related party receivable (85% of current assets). |
| **Total assets** | **{{sofp.total_assets|rm}}** | **100%** | |
| | | | |
| **Equity** | | | |
| Share capital | {{sofp.share_capital|rm}} | | RM 2,000 ordinary shares — minimal capitalisation. |
| Retained earnings (accumulated losses) | {{sofp.retained_earnings|rm}} | | Maiden year accumulated losses — no dividends, no prior year balance. |
| **Total equity** | **{{sofp.total_equity|rm}}** | **Deficit** | Net liability position — equity eroded by maiden year losses. Going concern material uncertainty. |
| **Current Liabilities** | | | |
| Amount due to holding company | {{sofp.amount_due_to_holding_company|rm}} | | ABC Holding Co., Ltd — 4 advances totalling RM 6,974,388 (RM 4,329,000 + RM 1,788,177 + RM 515,211 + RM 342,000). Interest-free, on demand. Sole source of funding. |
| **Total liabilities** | **{{sofp.total_liabilities|rm}}** | | 100% funded by holding company — no external borrowings. |
| **Total equity and liabilities** | **{{sofp.total_equity_and_liabilities|rm}}** | | |

### 3.2 Statement of Comprehensive Income — Key Figures

| Item | Amount (RM) | % of Total Expenses | Remark — Major Components & Transactions (per GL) |
|------|-------------|---------------------|----------------------------------------------------|
| Revenue | {{soci.revenue|rm}} | — | Nil — investment holding company in maiden year, no revenue-generating activities. |
| Other income (interest income) | {{soci.other_income|rm}} | — | Bank interest from CIMB: 8 monthly deposits (Mar–May 2025 highest at RM 1,251, RM 1,080, RM 961). Rate ~1.1% p.a. on average balance. |
| **Administrative expenses breakdown:** | | | |
| Depreciation | {{soci.expenses_detail.depreciation|rm}} | ~46.9% | Property RM 25,474 (2% SL) + motor vehicle RM 51,443 (20% SL). Largest single expense — non-cash. |
| Agent fee | {{soci.expenses_detail.agent_fee|rm}} | ~12.6% | Property agent fee RM 19,980 (No.1, Jalan Eko Botani 2/12) + hostel agent fee RM 700 (Nusa Heights). |
| Secretarial fee | {{soci.expenses_detail.secretarial_fee|rm}} | ~12.8% | 28 transactions to Elegant Management: advisory fee RM 12,000 (Dec 2023–Nov 2024), incorporation RM 3,000, retainer fees, resolutions, MBRS filings. |
| Hostel rental | {{soci.expenses_detail.hostel_rental|rm}} | ~6.0% | Block C 08-01 Nusa Heights — 7 months rental at RM 1,400/month (Oct 2024–Apr 2025). |
| Road tax & insurance | {{soci.expenses_detail.road_tax_insurance|rm}} | ~5.1% | Toyota Alphard VG7733 — insurance RM 7,505 + road tax RM 836. |
| Design fee | {{soci.expenses_detail.design_fee|rm}} | ~4.6% | Proteam Design — 2 x 50% design fee for No.1, Jalan Eko Botani 2/12 at RM 3,780 each. Assess if capital in nature. |
| Motor vehicle rental | {{soci.expenses_detail.rental_motor_vehicle|rm}} | ~3.2% | TTH Travel Tour — rental of motor vehicle for customer reception purposes. One-off. |
| General expenses | {{soci.expenses_detail.general_expenses|rm}} | ~2.8% | Submission fees, permit & processing fees for property renovation (7 transactions). |
| Subscription fee | {{soci.expenses_detail.subscription_fee|rm}} | ~2.1% | Malaysia Foshan Chamber of Commerce — single payment. |
| Upkeep of motor vehicle | {{soci.expenses_detail.upkeep_motor_vehicle|rm}} | ~1.3% | Car wrap RM 1,800 + power door RM 350 for Toyota Alphard. |
| Maintenance & sinking fund | {{soci.expenses_detail.maintenance_sinking_fund|rm}} | ~1.0% | Property management charges Jan–May 2025. |
| Quit rent & assessment | {{soci.expenses_detail.quit_rent_assessment|rm}} | ~0.6% | Assessment tax RM 504 + quit rent RM 412 for property (Jan–May 2025). |
| Tax fee | {{soci.expenses_detail.tax_fee|rm}} | ~0.4% | YYC Management — Form E YA 2023 (RM 300) + YA 2024 (RM 300) + Form CP204 (RM 48). |
| Telephone & internet | {{soci.expenses_detail.telephone_internet|rm}} | ~0.4% | Maxis — 3 billing cycles (Dec 2024–May 2025). |
| Legal & professional fees | {{soci.expenses_detail.legal_professional_fees|rm}} | ~0.1% | Contract fee & stamp duty for hostel tenancy agreement. |
| Bank charges | {{soci.expenses_detail.bank_charges|rm}} | ~0.1% | CIMB bank charges (2 transactions). |
| Penalty charges | {{soci.expenses_detail.penalty_charges|rm}} | ~0.0% | Late payment of maintenance & sinking fund — RM 12 only. |
| Water & electricity | {{soci.expenses_detail.water_electricity|rm}} | ~0.0% | Water charges for property — minimal usage (property not occupied). |
| **Total administrative expenses** | **{{soci.administrative_expenses|rm}}** | **100%** | |
| **Loss before tax** | **{{soci.loss_before_tax|rm}}** | | All expenses are administrative — no COGS, no selling & distribution. |
| Tax expense | {{soci.tax_expense|rm}} | | Nil — loss-making entity. |
| **Loss after tax / Total comprehensive loss** | **{{soci.loss_after_tax|rm}}** | | Maiden year loss driven primarily by depreciation (47%) and setup costs. |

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

<!-- SIGNOFF:{"preparer":{"name":"CWK","date":"2026-03-17"},"reviews":[]} -->