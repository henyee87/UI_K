# F1 — Going Concern Assessment (ISA 570)

| Field | Details |
|---|---|
| **Client** | {{company.name}} |
| **Financial Year End** | {{company.financial_year_end}} |
| **Subject** | Going Concern Assessment — ISA 570 (Revised) |
| **W/P Ref** | F1 |
| **Prepared By** | [Preparer] |
| **Date** | [Date] |
| **Reviewed By** | [Reviewer] |
| **Date** | [Date] |

---

## 1. Objective

To evaluate whether the use of the going concern basis of accounting is appropriate in the preparation of the financial statements of {{company.name}} for the period ended {{company.financial_year_end}}, and to determine whether a material uncertainty exists related to events or conditions that may cast significant doubt on the entity's ability to continue as a going concern (ISA 570.6).

---

## 2. Executive Summary — GOING CONCERN MATERIAL UNCERTAINTY IDENTIFIED

**Assessment: Material uncertainty exists regarding the entity's ability to continue as a going concern.**

The Company has:
- **Negative equity** of {{sofp.equity.total_equity|rm}} (shareholders' funds are in deficit)
- **No operating revenue** — total revenue is {{soci.revenue|rm}}; only other income of {{soci.other_income.total_other_income|rm}} (interest income)
- **Net loss** for the period of {{soci.loss_for_the_period|rm}}
- **Total dependence** on financial support from the holding company, {{related_parties.holding_company.name}}, with an outstanding balance of {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}}
- This is the entity's **first financial period** since incorporation on {{company.date_of_incorporation}}

**Conclusion:** The going concern basis remains appropriate subject to the continued financial support from the holding company. A **Material Uncertainty Related to Going Concern** paragraph is required in the auditor's report. Refer to **F9** for the draft audit report.

---

## 3. Indicators of Going Concern Uncertainty

### 3.1 Financial Indicators (ISA 570.A3)

| # | Indicator | Assessment | Reference |
|---|-----------|------------|-----------|
| 1 | **Net liability position / negative equity** | The Company's total equity is {{sofp.equity.total_equity|rm}}, comprising share capital of {{sofp.equity.share_capital|rm}} and accumulated losses of {{sofp.equity.retained_earnings|rm}}. Total liabilities of {{sofp.total_liabilities|rm}} exceed total assets of {{sofp.total_assets|rm}}. | D3 — Retained Earnings |
| 2 | **No operating revenue** | Revenue for the period is {{soci.revenue|rm}}. The Company's sole income is interest income of {{soci.other_income.interest_income|rm}}. The Company is not yet generating rental or other operating income from its property investment. | E1 — Revenue |
| 3 | **Net loss for the period** | The Company incurred a loss for the period of {{soci.loss_for_the_period|rm}}. Administrative expenses of {{soci.administrative_expenses.total_administrative_expenses|rm}} significantly exceed income. | E4 — Admin Expenses |
| 4 | **Dependence on holding company funding** | The entire funding of the Company's operations and asset acquisitions (totalling {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}}) has been provided by {{related_parties.holding_company.name}}. Without this support, the Company cannot meet its obligations. | D5/D10 — Amount Due to Holding Co |
| 5 | **Inability to repay debts** | The amount due to holding company of {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} far exceeds the Company's total assets of {{sofp.total_assets|rm}} (excluding the intercompany receivable of {{sofp.current_assets.amount_due_from_related_company|rm}} from a related company). | C8 — RPT Receivables |
| 6 | **First year of operations** | The Company was incorporated on {{company.date_of_incorporation}} and is in its first financial period. There is no historical track record to demonstrate sustainable operations. | A3 — Entity Understanding |

### 3.2 Operating Indicators (ISA 570.A3)

| # | Indicator | Assessment |
|---|-----------|------------|
| 1 | **No established revenue stream** | The Company's principal activity is property investment and holding. As at {{company.financial_year_end}}, no rental income has been generated from the property held. |
| 2 | **Key management dependency** | The Company is managed by a single director, {{directors.director_1.name}}. Loss of this individual could impact operations. |
| 3 | **Small workforce** | {{payroll.number_of_employees}} employees on payroll — limited operational capacity. |

### 3.3 Other Indicators

| # | Indicator | Assessment |
|---|-----------|------------|
| 1 | **Foreign holding company** | The sole shareholder, {{related_parties.holding_company.name}}, is a foreign entity. Assessment of the holding company's own financial position and ability to continue providing support is critical. |
| 2 | **Significant related party concentration** | Related party balances dominate the SOFP — amount due from related company {{sofp.current_assets.amount_due_from_related_company|rm}} and amount due to holding company {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}}. Recoverability of the intercompany receivable is a concern. |

---

## 4. Management's Assessment and Plans

### 4.1 Management Representations Obtained

Per inquiry of management ({{directors.director_1.name}} — Director):

| # | Representation | Details |
|---|----------------|---------|
| 1 | Going concern basis | Management confirms the financial statements have been prepared on a going concern basis. |
| 2 | Holding company support | Management represents that {{related_parties.holding_company.name}} will continue to provide financial support to the Company to enable it to meet its obligations as and when they fall due for at least 12 months from the date of the financial statements. |
| 3 | Business plan | The Company intends to generate rental income from its property investment at No.1, Jalan Eko Botani 2/12, Taman Eko Botani, Johor. Management expects income generation to commence within the next 12–24 months. |
| 4 | No intention to liquidate | Management confirms there is no intention to liquidate the Company or to cease operations. |

### 4.2 Letter of Financial Support — CRITICAL AUDIT EVIDENCE

**Status: [ ] Obtained / [ ] Outstanding — REQUIRED BEFORE SIGNING**

A **Letter of Financial Support** from {{related_parties.holding_company.name}} is required, confirming:

- The holding company will continue to provide financial support to {{company.name}}
- Such support will enable the Company to meet its obligations as and when they fall due
- The support will continue for at least **12 months from the date of approval of the financial statements**
- The holding company has the ability and intent to provide such support

**Action required:** Obtain the original signed letter of financial support on {{related_parties.holding_company.name}} letterhead, addressed to the directors of {{company.name}} and the auditors. This letter must be dated no earlier than the date of the auditor's report. → **Cross-ref: H2 — Query Log, F7 — MRL**

### 4.3 Assessment of Holding Company's Ability to Provide Support

| Factor | Assessment | Evidence |
|--------|------------|----------|
| Financial capacity of {{related_parties.holding_company.name}} | To be confirmed — request holding company's financial statements or other evidence of financial capacity | [ ] Obtained / [ ] Outstanding |
| History of support | The holding company has provided {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} to date, demonstrating a pattern of support | Bank statements reviewed |
| Legal enforceability | Letter of support is a statement of intent, not a legally binding guarantee. Consider whether a formal guarantee is necessary. | Professional judgment |

---

## 5. Audit Procedures Performed

| # | Procedure | Done | Findings |
|---|-----------|------|----------|
| 1 | Inquired of management regarding going concern assessment and future plans | [ ] | See Section 4.1 above |
| 2 | Reviewed financial statements for indicators of going concern doubt | [ ] | Negative equity, no revenue, net loss — see Section 3 |
| 3 | Reviewed cash flow forecast/budget (if available) | [ ] | [To be obtained — request management's cash flow projection for 12 months from FYE] |
| 4 | Obtained letter of financial support from holding company | [ ] | **OUTSTANDING — MUST BE OBTAINED BEFORE SIGNING** |
| 5 | Reviewed holding company's financial statements (if available) | [ ] | [To be obtained to assess capacity to provide support] |
| 6 | Confirmed no intention to liquidate per management inquiry | [ ] | Confirmed per management representation |
| 7 | Reviewed board minutes for any going concern discussions | [ ] | [Cross-ref: F2 — Subsequent Events] |
| 8 | Reviewed post year-end bank statements for continued funding | [ ] | [Cross-ref: F2 — Subsequent Events] |
| 9 | Assessed adequacy of going concern disclosures in financial statements | [ ] | Disclosure must state: negative equity, dependence on holding company support, nature/amount of support, material uncertainty |
| 10 | Reviewed amount due from related company recoverability | [ ] | Balance of {{sofp.current_assets.amount_due_from_related_company|rm}} due from {{related_parties.related_company.name}} — recoverability assessment needed |

---

## 6. Period of Assessment

- **Assessment period:** At least 12 months from {{company.financial_year_end}}, i.e., to at least **31 May 2026**
- **Extended assessment:** Consider whether events or conditions beyond 12 months may be relevant (ISA 570.A14)
- **Date of auditor's report:** [To be confirmed] — the letter of financial support must cover the period from this date

---

## 7. Impact on Financial Statement Disclosures

### Required Disclosures under MPERS Section 3 (per Section 3.9)

The financial statements must disclose:

1. The existence of a **material uncertainty** related to events or conditions that cast significant doubt on the entity's ability to continue as a going concern
2. The Company's **negative equity** position of {{sofp.equity.total_equity|rm}}
3. The Company's **dependence** on continued financial support from {{related_parties.holding_company.name}}
4. The **nature and amount** of the holding company balance of {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}}
5. The fact that the Company incurred a **net loss** of {{soci.loss_for_the_period|rm}} for the period and has **no operating revenue**
6. Management's assessment that the going concern basis is appropriate based on the holding company's commitment to continued support

**Assessment of disclosures:** [ ] Adequate / [ ] Inadequate — requires amendment

---

## 8. Impact on Auditor's Report

### Decision Matrix

| Scenario | Going Concern Basis Appropriate? | Adequate Disclosure? | Audit Opinion Impact |
|----------|----------------------------------|---------------------|---------------------|
| **Scenario A: Letter of support obtained, adequate disclosures** | Yes | Yes | **Unmodified opinion with Material Uncertainty Related to Going Concern paragraph** (ISA 570.22) |
| Scenario B: Letter of support obtained, inadequate disclosures | Yes | No | Qualified or Adverse opinion (ISA 570.23) |
| Scenario C: Letter of support NOT obtained | Unable to conclude | N/A | Qualified or Disclaimer (ISA 570.20) — inability to obtain sufficient appropriate audit evidence |
| Scenario D: Going concern basis not appropriate | No | N/A | Adverse opinion (ISA 570.21) |

### Current Assessment

**Expected outcome: Scenario A** — subject to obtaining the letter of financial support and adequate disclosures in the financial statements.

The auditor's report will include a **"Material Uncertainty Related to Going Concern"** section in accordance with ISA 570.22, drawing attention to the note in the financial statements. This does NOT constitute a modification to the audit opinion itself; rather, it is a separate section required by ISA 570.

→ **Cross-ref: F9 — Audit Report (draft)**

---

## 9. Going Concern Impact Matrix

| Financial Statement Area | Impact | Working Paper |
|--------------------------|--------|---------------|
| SOFP — Equity | Negative equity of {{sofp.equity.total_equity|rm}} | D3 |
| SOFP — Amount due to holding company | Classification as non-current (subject to support letter) — {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} | D10 |
| SOFP — Amount due from related company | Recoverability assessment of {{sofp.current_assets.amount_due_from_related_company|rm}} | C8 |
| SOCI — Loss for the period | {{soci.loss_for_the_period|rm}} with no revenue | E4 |
| Notes to FS — Going concern | Material uncertainty disclosure required | G6 |
| Auditor's report | Material Uncertainty Related to Going Concern paragraph | F9 |
| Management representation letter | Specific going concern representations | F7 |
| Letter of financial support | MUST be obtained from {{related_parties.holding_company.name}} | H2 |

---

## 10. Conclusion

### Going Concern Assessment

Based on our audit procedures, we conclude that:

1. **Material uncertainty exists** — Events and conditions have been identified that may cast significant doubt on {{company.name}}'s ability to continue as a going concern. Specifically: the Company has negative equity of {{sofp.equity.total_equity|rm}}, no operating revenue, a net loss of {{soci.loss_for_the_period|rm}}, and is entirely dependent on financial support from {{related_parties.holding_company.name}}.

2. **Going concern basis is appropriate** — Subject to the continued financial support from the holding company as evidenced by the letter of financial support, the use of the going concern basis of accounting in the preparation of the financial statements is appropriate.

3. **Adequate disclosure is required** — The financial statements must include adequate disclosure of the material uncertainty. We have assessed / will assess the adequacy of such disclosures.

4. **Auditor's report impact** — A Material Uncertainty Related to Going Concern paragraph will be included in the auditor's report in accordance with ISA 570.22.

### Outstanding Matters

- [ ] **Letter of Financial Support** from {{related_parties.holding_company.name}} — **MUST BE OBTAINED BEFORE SIGNING THE AUDIT REPORT**
- [ ] Evidence of holding company's financial capacity to provide support
- [ ] Management's cash flow projection for 12 months from FYE
- [ ] Final review of going concern disclosures in financial statements

---

| Prepared By | Date | Reviewed By | Date |
|---|---|---|---|
| [Preparer] | [Date] | [Reviewer] | [Date] |

**Cross-references:** A4 — Risk Assessment | D3 — Retained Earnings | D10 — Amount Due to Holding Co | F2 — Subsequent Events | F7 — MRL | F9 — Audit Report | G6 — Notes to FS | H2 — Query Log
