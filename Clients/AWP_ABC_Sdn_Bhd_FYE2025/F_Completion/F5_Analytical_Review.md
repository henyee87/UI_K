# F5 — Final Analytical Review

| Field | Details |
|---|---|
| **Client** | {{company.name}} |
| **Financial Year End** | {{company.financial_year_end}} |
| **Subject** | Final Analytical Review — ISA 520 |
| **W/P Ref** | F5 |
| **Prepared By** | [Preparer] |
| **Date** | [Date] |
| **Reviewed By** | [Reviewer] |
| **Date** | [Date] |

---

## 1. Objective

To perform analytical procedures as an overall review of the financial statements at the completion stage of the audit, to assess whether the financial statements are consistent with the auditor's understanding of the entity (ISA 520.6). This review assists in forming an overall conclusion as to whether the financial statements as a whole are consistent with the auditor's understanding of {{company.name}}.

---

## 2. Context

- **First financial period:** {{company.period_covered}}
- **No prior year comparatives** — this is the Company's first financial year. Analytical comparison to prior year is not applicable.
- **Nature of business:** {{company.nature_of_business}}
- **Framework:** {{company.reporting_framework}}

---

## 3. Statement of Financial Position — Composition Analysis

### 3.1 Asset Composition

| Component | Amount (RM) | % of Total Assets |
|-----------|-------------|-------------------|
| **Non-Current Assets** | | |
| Property — Land | {{sofp.non_current_assets.ppe_land_nbv|rm}} | [Calculate] |
| Property — Building | {{sofp.non_current_assets.ppe_building_nbv|rm}} | [Calculate] |
| Motor Vehicle | {{sofp.non_current_assets.ppe_motor_vehicle_nbv|rm}} | [Calculate] |
| **Total Non-Current Assets** | **{{sofp.non_current_assets.total_non_current_assets|rm}}** | **[Calculate]** |
| **Current Assets** | | |
| Other receivables | {{sofp.current_assets.other_receivables|rm}} | [Calculate] |
| Deposits and prepayments | {{sofp.current_assets.deposits_and_prepayments|rm}} | [Calculate] |
| Amount due from related company | {{sofp.current_assets.amount_due_from_related_company|rm}} | [Calculate] |
| Amount due from director | {{sofp.current_assets.amount_due_from_director|rm}} | [Calculate] |
| Cash and bank balances | {{sofp.current_assets.cash_and_bank_balances|rm}} | [Calculate] |
| **Total Current Assets** | **{{sofp.current_assets.total_current_assets|rm}}** | **[Calculate]** |
| **TOTAL ASSETS** | **{{sofp.total_assets|rm}}** | **100%** |

**Observations:**
- The largest asset component is the **amount due from related company** ({{sofp.current_assets.amount_due_from_related_company|rm}}), representing a significant proportion of total assets. This is an intercompany loan to {{related_parties.related_company.name}} — Cross-ref: F3.
- **PPE** (primarily the property at No.1 Jalan Eko Botani) represents the second largest component at {{sofp.non_current_assets.total_non_current_assets|rm}}.
- **Cash and bank** of {{sofp.current_assets.cash_and_bank_balances|rm}} is reasonable given the property holding nature of the business.

### 3.2 Liability and Equity Composition

| Component | Amount (RM) | % of Total Assets |
|-----------|-------------|-------------------|
| **Equity** | | |
| Share capital | {{sofp.equity.share_capital|rm}} | [Calculate] |
| Retained earnings (accumulated losses) | {{sofp.equity.retained_earnings|rm}} | [Calculate] |
| **Total Equity** | **{{sofp.equity.total_equity|rm}}** | **[Calculate]** |
| **Non-Current Liabilities** | | |
| Amount due to holding company | {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} | [Calculate] |
| **Total Non-Current Liabilities** | **{{sofp.non_current_liabilities.total_non_current_liabilities|rm}}** | **[Calculate]** |
| **Current Liabilities** | | |
| Total current liabilities | {{sofp.current_liabilities.total_current_liabilities|rm}} | [Calculate] |
| **TOTAL EQUITY & LIABILITIES** | **{{sofp.total_equity_and_liabilities|rm}}** | **100%** |

**Observations:**
- **Negative equity** of {{sofp.equity.total_equity|rm}} — the Company's liabilities exceed its assets. This is a **going concern indicator** — Cross-ref: F1.
- The amount due to {{related_parties.holding_company.name}} of {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} represents virtually all of the Company's financing. The Company has minimal equity and no external borrowings.
- **No current liabilities** recorded in the TB — however, accruals of {{other_creditors_accruals.total|rm}} have been identified in the working papers. Verify whether these have been adjusted. Cross-ref: D8.

### 3.3 SOFP Reasonableness Check

| Check | Assessment |
|-------|------------|
| Total assets = Total equity + liabilities | {{sofp.total_assets|rm}} = {{sofp.total_equity_and_liabilities|rm}} — **Balanced** |
| Net assets = Total equity | {{sofp.net_assets|rm}} = {{sofp.equity.total_equity|rm}} — **Consistent** |
| Accumulated losses = Loss for period (first year) | {{sofp.equity.retained_earnings|rm}} = {{soci.loss_for_the_period|rm}} — **Consistent** (first year, no prior balance) |

---

## 4. Statement of Comprehensive Income — Analysis

### 4.1 Income Analysis

| Component | Amount (RM) |
|-----------|-------------|
| Revenue | {{soci.revenue|rm}} |
| Interest income | {{soci.other_income.interest_income|rm}} |
| **Total Income** | **{{soci.other_income.total_other_income|rm}}** |

**Observations:**
- **No operating revenue.** The Company has not generated any rental or other operating income from its property investment activities during the period.
- The only income is **interest income** of {{soci.other_income.interest_income|rm}}, likely from bank deposits. This is reasonable given the cash balance of {{sofp.current_assets.cash_and_bank_balances|rm}} held at RHB Bank.
- **Interest income reasonableness test:** Estimated return on average cash balance — [calculate approximate interest rate and compare with prevailing bank deposit rates].

### 4.2 Expense Analysis

| Expense Category | Amount (RM) | % of Total Expenses | Reasonableness |
|------------------|-------------|--------------------|----|
| Agent fee | {{soci.administrative_expenses.agent_fee|rm}} | [Calculate] | Property agent fee — reasonable for property investment |
| Bank charges | {{soci.administrative_expenses.bank_charges|rm}} | [Calculate] | Immaterial |
| Depreciation | {{soci.administrative_expenses.depreciation|rm}} | [Calculate] | Largest single expense — verify calc per C1 |
| Design fee | {{soci.administrative_expenses.design_fee|rm}} | [Calculate] | One-off — property related design work |
| General expenses | {{soci.administrative_expenses.general_expenses|rm}} | [Calculate] | Reasonable |
| Hostel rental | {{soci.administrative_expenses.hostel_rental|rm}} | [Calculate] | Staff accommodation — [verify with lease agreement] |
| Legal and professional fees | {{soci.administrative_expenses.legal_and_professional_fees|rm}} | [Calculate] | Low — expected higher for new company setup |
| Maintenance and sinking fund | {{soci.administrative_expenses.maintenance_and_sinking_fund|rm}} | [Calculate] | Property maintenance — reasonable |
| Penalty charges | {{soci.administrative_expenses.penalty_charges|rm}} | [Calculate] | Immaterial — investigate nature |
| Quit rent and assessment | {{soci.administrative_expenses.quit_rent_and_assessment|rm}} | [Calculate] | Property-related statutory charges — reasonable |
| Rental of motor vehicle | {{soci.administrative_expenses.rental_of_motor_vehicle|rm}} | [Calculate] | [Verify — Company also owns a motor vehicle; why rental?] |
| Road tax and insurance | {{soci.administrative_expenses.road_tax_and_insurance|rm}} | [Calculate] | Motor vehicle related — reasonable for Toyota Alphard |
| Secretarial fee | {{soci.administrative_expenses.secretarial_fee|rm}} | [Calculate] | {{company.company_secretary}} — reasonable for first year (multiple filings) |
| Subscription fee | {{soci.administrative_expenses.subscription_fee|rm}} | [Calculate] | [Verify nature — SSM annual return? Professional subscription?] |
| Telephone and internet | {{soci.administrative_expenses.telephone_and_internet|rm}} | [Calculate] | Reasonable |
| Tax fee | {{soci.administrative_expenses.tax_fee|rm}} | [Calculate] | Tax agent fee — {{company.tax_agent}} |
| Upkeep of motor vehicle | {{soci.administrative_expenses.upkeep_of_motor_vehicle|rm}} | [Calculate] | Vehicle maintenance — reasonable |
| Water and electricity | {{soci.administrative_expenses.water_and_electricity|rm}} | [Calculate] | Very low — property may not be in active use |
| **Total Administrative Expenses** | **{{soci.administrative_expenses.total_administrative_expenses|rm}}** | **100%** | |

**Observations:**
- **Depreciation** ({{soci.administrative_expenses.depreciation|rm}}) is the largest expense, reflecting the property and motor vehicle acquired during the period. Verify calculation per C1 — PPE.
- **No staff costs** in the SOCI despite {{payroll.number_of_employees}} employees on payroll (gross payroll: {{payroll.total_gross|rm}}). **INVESTIGATE** — where are payroll costs classified? Possibly capitalized, charged to related company, or misclassified. Cross-ref: E4.
- **Motor vehicle expenses** — the Company owns a Toyota Alphard ({{ppe_schedule.motor_vehicle.description}}) but also incurs rental of motor vehicle expense. Verify whether both vehicles are used for business purposes.
- **Low utility costs** (water and electricity: {{soci.administrative_expenses.water_and_electricity|rm}}) suggest the property may not be occupied or generating rental income, consistent with the nil revenue position.

---

## 5. Key Financial Ratios

### 5.1 Liquidity Ratios

| Ratio | Formula | Value | Assessment |
|-------|---------|-------|------------|
| **Current Ratio** | Current Assets / Current Liabilities | {{sofp.current_assets.total_current_assets|rm}} / {{sofp.current_liabilities.total_current_liabilities|rm}} | **Undefined** (no current liabilities per TB). If accruals of {{other_creditors_accruals.total|rm}} are included, ratio is extremely high. However, this is misleading as majority of current assets is intercompany receivable. |
| **Quick Ratio** | (Current Assets - Inventory) / Current Liabilities | Same as current ratio (no inventory) | Same as above |
| **Cash Ratio** | Cash / Current Liabilities | {{sofp.current_assets.cash_and_bank_balances|rm}} / {{sofp.current_liabilities.total_current_liabilities|rm}} | As above |

### 5.2 Solvency Ratios

| Ratio | Formula | Value | Assessment |
|-------|---------|-------|------------|
| **Debt to Equity** | Total Liabilities / Total Equity | {{sofp.total_liabilities|rm}} / {{sofp.equity.total_equity|rm}} | **Negative** — equity is negative. The Company is technically insolvent. |
| **Debt to Assets** | Total Liabilities / Total Assets | {{sofp.total_liabilities|rm}} / {{sofp.total_assets|rm}} | **Greater than 1** — liabilities exceed assets. |
| **Equity Ratio** | Total Equity / Total Assets | {{sofp.equity.total_equity|rm}} / {{sofp.total_assets|rm}} | **Negative** — confirms deficit position |

### 5.3 Profitability Ratios

| Ratio | Formula | Value | Assessment |
|-------|---------|-------|------------|
| **Return on Assets** | Net Loss / Total Assets | {{soci.loss_for_the_period|rm}} / {{sofp.total_assets|rm}} | **Negative** — loss-making entity |
| **Net Profit Margin** | Net Loss / Total Income | {{soci.loss_for_the_period|rm}} / {{soci.other_income.total_other_income|rm}} | **Not meaningful** — expenses vastly exceed income |
| **Operating Expense Ratio** | Admin Expenses / Total Income | {{soci.administrative_expenses.total_administrative_expenses|rm}} / {{soci.other_income.total_other_income|rm}} | **Significantly above 100%** — total expenses dwarf income |

### 5.4 Asset Utilization

| Ratio | Formula | Value | Assessment |
|-------|---------|-------|------------|
| **Asset Turnover** | Revenue / Total Assets | {{soci.revenue|rm}} / {{sofp.total_assets|rm}} | **Zero** — no revenue generated |
| **PPE Utilization** | Revenue / PPE NBV | {{soci.revenue|rm}} / {{sofp.non_current_assets.total_ppe_nbv|rm}} | **Zero** — property not yet income-producing |

---

## 6. Consistency and Reasonableness Checks

| # | Check | Result | Comment |
|---|-------|--------|---------|
| 1 | SOFP balances — does it balance? | Yes | {{sofp.total_assets|rm}} = {{sofp.total_equity_and_liabilities|rm}} |
| 2 | Retained earnings = loss for period (first year) | Yes | {{sofp.equity.retained_earnings|rm}} = {{soci.loss_for_the_period|rm}} |
| 3 | Depreciation per SOCI consistent with PPE WP | [Verify] | SOCI: {{soci.administrative_expenses.depreciation|rm}} vs PPE schedule total: {{ppe_schedule.total.depr_charge|rm}} — **should match** |
| 4 | Cash per SOFP agrees to bank reconciliation | [Verify] | SOFP: {{sofp.current_assets.cash_and_bank_balances|rm}} vs Bank recon: {{bank.rhb_bank.balance_per_books|rm}} + cash in hand {{sofp.current_assets.cash_in_hand|rm}} |
| 5 | Interest income reasonable given cash balances | [Verify] | {{soci.other_income.interest_income|rm}} on average balance — [calculate implied rate] |
| 6 | No revenue but company is property investment/holding | Reasonable | Property appears to be recently acquired and not yet rented out |
| 7 | Payroll costs vs SOCI | **INVESTIGATE** | Payroll total of {{payroll.total_gross|rm}} not visible in SOCI. Where classified? |
| 8 | Accruals identified but no current liabilities per TB | **INVESTIGATE** | Accruals of {{other_creditors_accruals.total|rm}} identified — ensure properly recorded |

---

## 7. Matters Requiring Further Investigation

| # | Matter | Materiality | Action Required | W/P Ref |
|---|--------|-------------|----------------|---------|
| 1 | **Payroll costs not visible in SOCI** — {{payroll.total_gross|rm}} gross payroll for {{payroll.number_of_employees}} employees but no salary line in admin expenses | Above PM ({{audit.materiality.planning_materiality|rm}}) | Investigate classification — possibly charged to related company or capitalized | E4 |
| 2 | **Motor vehicle rental while owning vehicle** — Company owns Toyota Alphard but also incurs rental expense | Below PM | Verify business purpose for both vehicles | E4 |
| 3 | **Low utility costs** — {{soci.administrative_expenses.water_and_electricity|rm}} suggests property not in use | N/A | Consistent with nil revenue — no action needed | |
| 4 | **Accruals not in current liabilities** — {{other_creditors_accruals.total|rm}} identified but TB shows nil current liabilities | Above trivial ({{audit.materiality.trivial_threshold|rm}}) | Confirm whether accruals are properly recorded as year-end adjustments | D8 |
| 5 | **Intercompany receivable difference** — L3 schedule vs TB difference on {{related_parties.related_company.name}} balance | To be quantified | Resolve reconciliation difference | F3/C8 |

---

## 8. Conclusion

Based on the final analytical review procedures performed:

1. The financial statements of {{company.name}} for the period ended {{company.financial_year_end}} are **generally consistent** with the auditor's understanding of the entity as a newly incorporated property investment and holding company.

2. The **absence of revenue** is consistent with the entity being in its startup phase with the property recently acquired and not yet generating rental income.

3. The **negative equity** position, **dependence on holding company funding**, and **net loss** are all consistent with the going concern assessment documented in F1.

4. **Matters requiring investigation** have been identified (Section 7) and must be resolved before the audit is finalized, particularly the payroll cost classification and accruals recording.

5. As this is the **first financial period**, no prior year comparison is available. Future audits will benefit from this baseline for trend analysis.

---

| Prepared By | Date | Reviewed By | Date |
|---|---|---|---|
| [Preparer] | [Date] | [Reviewer] | [Date] |

**Cross-references:** A4 — Risk Assessment | C1 — PPE | C9 — Cash & Bank | D8 — Other Payables | E4 — Admin Expenses | F1 — Going Concern | F3 — RPT | F6 — Differences
