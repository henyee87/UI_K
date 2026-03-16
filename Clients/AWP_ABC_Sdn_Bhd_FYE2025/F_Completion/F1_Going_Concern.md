# F1 - Going Concern Assessment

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

To assess whether the use of the going concern basis of accounting is appropriate and whether a material uncertainty exists related to events or conditions that may cast significant doubt on the entity's ability to continue as a going concern, in accordance with ISA 570 (Revised).

## 2. Scope & Standards

| Standard | Requirement |
|----------|-------------|
| ISA 570 (Revised) | Going concern |
| ISA 315 | Identifying and assessing risks |
| ISA 560 | Subsequent events |
| MPERS Section 2.12 | Going concern basis of accounting |
| MPERS Section 3 | Financial statement presentation — going concern assessment |

## 3. Assessment Period

| Item | Date |
|------|------|
| Financial year end | {{company.financial_year_end}} |
| Assessment period (minimum 12 months from YE) | 31 May 2025 to 31 May 2026 |
| Expected date of audit report | [TO BE CONFIRMED] |
| Assessment extended to report date? | Yes — events up to audit report date are considered |

## 4. Going Concern Indicators

### 4.1 Financial Indicators

| # | Indicator | Status | Severity | Evidence |
|---|-----------|--------|----------|----------|
| 1 | **Net liability position** | {{sofp.net_assets|rm}} (deficiency) | **Critical** | Total equity is negative — liabilities exceed assets by {{sofp.net_assets|rm}} |
| 2 | **No revenue** | {{soci.revenue|rm}} | **Critical** | Company has zero revenue-generating activities |
| 3 | **Accumulated losses** | {{sofp.retained_earnings|rm}} | **High** | Losses exceed share capital of {{sofp.share_capital|rm}} |
| 4 | **Dependence on holding company funding** | {{sofp.amount_due_to_holding_company|rm}} | **Critical** | Entire operations funded by holding company |
| 5 | **Current ratio < 1** | {{sofp.total_current_assets|rm}} / {{sofp.total_current_liabilities|rm}} = ~0.66x | **High** | Current liabilities exceed current assets |
| 6 | **Loss for the period** | {{soci.loss_before_tax|rm}} | **Moderate** | Maiden year — expected during setup |
| 7 | **Cash generated from operations** | Negative (if demand loan recalled) | **Critical** | Operating cash flows are negative |

### 4.2 Operating Indicators

| # | Indicator | Status | Severity |
|---|-----------|--------|----------|
| 1 | No active business operations generating income | Present | High |
| 2 | Maiden financial year — company still in setup/investment phase | Present | Moderate |
| 3 | Small workforce (10 employees) | Present | Low |
| 4 | Single property investment — limited diversification | Present | Moderate |

### 4.3 Other Indicators

| # | Indicator | Status | Severity |
|---|-----------|--------|----------|
| 1 | Foreign holding company (may be affected by changes in foreign regulations) | Noted | Low |
| 2 | No formal loan agreement with holding company | Present | Moderate |
| 3 | Amount due to holding company is repayable on demand | Present | High |

## 5. Impact Matrix

| Scenario | Likelihood | Impact | Combined Risk |
|----------|-----------|--------|---------------|
| **Holding company withdraws support** | Low (but possible) | **Catastrophic** — company cannot meet obligations | **HIGH** |
| **Holding company demands repayment** | Low-Medium | **Catastrophic** — assets insufficient to repay {{sofp.amount_due_to_holding_company|rm}} | **HIGH** |
| **No revenue generated in next 12 months** | High | **Severe** — continued losses, further eroding equity | **HIGH** |
| **Continued financial support from holding company** | High (assumed) | **Positive** — company can continue operations | **MITIGATING** |
| **Property market downturn** | Medium | **Moderate** — asset impairment risk | **MODERATE** |
| **Regulatory action (SSM) for net liability** | Low | **Moderate** — potential winding-up risk if losses continue | **LOW-MODERATE** |

## 6. Mitigating Factors

| # | Mitigating Factor | Evidence | Strength |
|---|-------------------|----------|----------|
| 1 | **Holding company continues to provide financial support** | {{sofp.amount_due_to_holding_company|rm}} injected to date | Strong — but requires formal confirmation |
| 2 | **Property held as investment asset** | Property NBV: {{sofp.ppe_property_nbv|rm}} | Moderate — potential capital appreciation |
| 3 | **Company is newly incorporated** | {{company.period_description}} | Moderate — losses expected during initial setup |
| 4 | **Sufficient cash at bank** | {{sofp.cash_and_bank_balances|rm}} | Moderate — for near-term obligations |
| 5 | **No external borrowings** | Nil bank borrowings | Positive — no debt service obligations |
| 6 | **Holding company has demonstrated ongoing support** | Cash injections throughout the period | Strong — pattern of continued support |

## 7. Management's Assessment

| Item | Management's Response |
|------|----------------------|
| Has management performed a going concern assessment? | [ ] Yes / [ ] No — [If no, request assessment] |
| Period covered by management's assessment | [At least 12 months from YE] |
| Management's conclusion | [Going concern basis appropriate — holding company support] |
| Key assumptions | [Continued holding company funding; property investment strategy] |
| Plans for future revenue | [TO BE DISCUSSED WITH MANAGEMENT] |

## 8. Financial Support Letter

### 8.1 Requirement

A **financial support letter** from {{related_parties.holding_company.name}} is **CRITICAL** and must be obtained before the audit report is issued. The letter should confirm:

1. Continued financial support for at least **12 months from the date of approval of financial statements**
2. No intention to demand repayment of the amount due of {{sofp.amount_due_to_holding_company|rm}} during that period
3. Willingness to provide additional funding if required for the company to meet its obligations as they fall due
4. Subordination of the amount due to other creditors (desirable but not always obtainable)

### 8.2 Status of Financial Support Letter

| Item | Status |
|------|--------|
| Drafted? | [ ] Yes — see T10 template / [ ] No |
| Sent to holding company? | [ ] Yes — date: [______] / [ ] No |
| Signed and returned? | [ ] Yes — date: [______] / [ ] No |
| Terms satisfactory? | [ ] Yes / [ ] No — [Issues: ___________] |

**Without a signed financial support letter, the auditor cannot conclude that the going concern basis is appropriate, and a qualified or disclaimer opinion may be required.**

## 9. Cash Flow Forecast (12-Month Assessment)

| Month | Expected Inflows (RM) | Expected Outflows (RM) | Net Cash Flow (RM) | Cumulative (RM) |
|-------|----------------------|----------------------|-------------------|-----------------|
| Jun 2025 | [Holding co. injection if needed] | [Operating expenses ~RM10-15K/month] | [Amount] | [Amount] |
| Jul 2025 | | | | |
| Aug 2025 | | | | |
| Sep 2025 | | | | |
| Oct 2025 | | | | |
| Nov 2025 | | | | |
| Dec 2025 | | | | |
| Jan 2026 | | | | |
| Feb 2026 | | | | |
| Mar 2026 | | | | |
| Apr 2026 | | | | |
| May 2026 | | | | |

**Key assumptions for cash flow forecast:**
- Monthly operating expenses approximately RM10,000-15,000 (based on current expense run rate, excluding depreciation)
- No revenue expected in the next 12 months
- Holding company will inject funds as needed
- No major capital expenditure planned (property already acquired)

**Opening cash balance at 1 June 2025:** {{sofp.cash_and_bank_balances|rm}}

**Note:** The cash balance of {{sofp.cash_and_bank_balances|rm}} can sustain approximately 27-40 months of operating expenses (excluding property-related costs funded by holding company). However, this assumes no demand for repayment of the {{sofp.amount_due_to_holding_company|rm}} balance.

## 10. Auditor's Assessment

### 10.1 Is the going concern basis of accounting appropriate?

| Assessment | Conclusion |
|------------|------------|
| **Events or conditions identified?** | **Yes** — multiple conditions that individually and collectively cast significant doubt |
| **Material uncertainty exists?** | **Yes** — the company's ability to continue as a going concern is dependent on continued financial support from {{related_parties.holding_company.name}} |
| **Going concern basis still appropriate?** | **Yes** — provided a satisfactory financial support letter is obtained |
| **If financial support letter obtained:** | Going concern basis appropriate; **emphasis of matter paragraph** required in audit report regarding material uncertainty |
| **If financial support letter NOT obtained:** | Going concern basis may be inappropriate; consider **qualified opinion or disclaimer of opinion** |

### 10.2 Audit Report Implications

| Scenario | Financial Support Letter | Audit Report Impact |
|----------|------------------------|---------------------|
| **Best case** | Obtained — unconditional | Unmodified opinion with **Emphasis of Matter — Material Uncertainty Related to Going Concern** paragraph per ISA 570.22 |
| **Moderate case** | Obtained — with conditions | Assess whether conditions introduce additional uncertainty; may still require EOM paragraph |
| **Worst case** | Not obtained | **Qualified opinion** (if going concern basis still used but material uncertainty not adequately disclosed) or **Adverse opinion** (if going concern basis inappropriate) |

### 10.3 Disclosure Requirements (MPERS Section 3)

| Disclosure | Required? | Status |
|------------|-----------|--------|
| Material uncertainties related to going concern | **Yes** | [ ] Included in FS notes |
| Events/conditions casting significant doubt | **Yes** | [ ] Included in FS notes |
| Plans to mitigate the adverse effects | **Yes** | [ ] Included in FS notes |
| Financial support from holding company | **Yes** | [ ] Included in FS notes |
| Net liability position | **Yes** | [ ] Disclosed on face of SOFP |

## 11. Assertion-Level Testing

| Assertion | Procedure | Result | Conclusion |
|-----------|-----------|--------|------------|
| **Going concern basis** | Evaluated management's assessment; reviewed financial indicators; assessed holding company support | Material uncertainty exists | EOM paragraph required |
| **Completeness of disclosures** | Verified all going concern disclosures per MPERS s.3 and ISA 570 | [Result] | [Satisfactory / Exception] |
| **Subsequent events** | Reviewed events after YE — see F2 | [Result] | [Satisfactory / Exception] |

## 12. Evidence Evaluation

| Evidence | Source | Reliability | Sufficiency |
|----------|--------|-------------|-------------|
| Financial statements / TB | Internal | Moderate | Sufficient |
| Financial support letter (if obtained) | External (holding company) | High | Critical |
| Management representations | Internal | Low | Supplementary — insufficient alone |
| Cash flow forecast | Internal | Low-Moderate | Corroborative |
| Bank statements (subsequent period) | External | High | Corroborative |
| Minutes of board meetings | Internal | Moderate | Corroborative |

## 13. Issues & Findings

| # | Issue | Impact | Status | Resolution |
|---|-------|--------|--------|------------|
| 1 | **Financial support letter not yet obtained** | **Critical** — cannot conclude on going concern without it | **OPEN** | Draft T10 template; send to holding company immediately |
| 2 | **No formal loan agreement** for {{sofp.amount_due_to_holding_company|rm}} | High — terms unclear; on-demand classification | Open | Recommend management formalise arrangement |
| 3 | **No revenue — business model sustainability** | High | Noted | Discuss with management future business plans |
| 4 | **Net liability position** | High — exceeds share capital | Noted | Disclose in FS; EOM paragraph in audit report |
| 5 | **Management's going concern assessment** to be obtained | Moderate | Open | Request written assessment from management/directors |

## 14. Conclusion

Based on the audit procedures performed, a **material uncertainty exists** related to events and conditions that may cast significant doubt on the ability of {{company.name}} to continue as a going concern.

**Key findings:**
- The company has a net liability position of {{sofp.net_assets|rm}}
- No revenue-generating activities — sole income is interest of {{soci.interest_income|rm}}
- Entirely dependent on financial support from {{related_parties.holding_company.name}} ({{sofp.amount_due_to_holding_company|rm}} advanced)
- Current liabilities (amount due to holding company) exceed current assets

**Conclusion on going concern basis:**
- Subject to obtaining a satisfactory **financial support letter** from {{related_parties.holding_company.name}}, the going concern basis of accounting remains appropriate
- The financial statements must include adequate disclosures regarding the material uncertainty
- The audit report must include an **Emphasis of Matter — Material Uncertainty Related to Going Concern** paragraph per ISA 570.22

**CRITICAL ACTION REQUIRED:** Obtain financial support letter from {{related_parties.holding_company.name}} before issuing the audit report.

---

| **Prepared by** | **Reviewed by** |
|-----------------|-----------------|
| {{audit.preparer}} | {{audit.reviewer}} |
| Date: {{current_date}} | Date: |
