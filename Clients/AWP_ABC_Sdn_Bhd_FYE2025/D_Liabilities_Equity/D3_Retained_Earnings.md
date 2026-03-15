# D3 — Retained Earnings / Accumulated Losses

| | |
|---|---|
| **Client** | {{company.name}} |
| **Year End** | {{company.financial_year_end}} |
| **Subject** | Retained Earnings (Accumulated Losses) |
| **W/P Ref** | D3 |
| **Prepared By** | [Preparer] |
| **Date** | 2026-03-15 |
| **Reviewed By** | [Reviewer] |

---

## 1. Objective

To obtain sufficient appropriate audit evidence that:
- Retained earnings (accumulated losses) are correctly computed and presented;
- The movement in retained earnings agrees to the Statement of Comprehensive Income (SOCI);
- Opening balance is correctly stated (nil — first financial period);
- Presentation and disclosure comply with {{company.reporting_framework}} and the Companies Act 2016.

---

## 2. Risk Assessment & Assertion Linkage (ISA 315 / ISA 330)

| Assertion | Risk Level | Risk Description | Ref to A4 |
|---|---|---|---|
| **Existence/Occurrence** | Low | Accumulated losses may not reflect actual operating results | A4-D3-1 |
| **Completeness** | Medium | Not all income/expense items may have been recognised | A4-D3-2 |
| **Accuracy/Valuation** | Medium | Loss for the period may be misstated due to errors in income/expenses | A4-D3-3 |
| **Cut-off** | Medium | Transactions may be recorded in the wrong period (17-month first period) | A4-D3-4 |
| **Presentation & Disclosure** | Medium | Negative equity implications may not be adequately disclosed | A4-D3-5 |

**Overall Risk Assessment:** Medium — While this is a straightforward first-year computation, the resulting negative equity position has going concern implications requiring careful disclosure.

---

## 3. Movement Schedule

| | RM | Reference |
|---|---|---|
| **Opening balance (at incorporation {{company.date_of_incorporation}})** | Nil | First financial period |
| Add: Revenue | {{soci.revenue|nil}} | E1 (NIL) |
| Add: Other income — interest income | {{soci.other_income.interest_income|rm}} | E3 |
| Less: Administrative expenses | ({{soci.administrative_expenses.total_administrative_expenses|rm}}) | E4 |
| Less: Finance costs | {{soci.revenue|nil}} | E7 (NIL) |
| Less: Tax expense | {{soci.tax_expense|nil}} | E8 (NIL) |
| **Loss for the period** | **({{soci.loss_for_the_period|rm}})** | SOCI |
| Other comprehensive income | Nil | |
| **Total comprehensive loss for the period** | **({{soci.total_comprehensive_loss|rm}})** | SOCI |
| **Closing balance — accumulated losses** | **({{sofp.equity.retained_earnings|rm}})** | SOFP / TB |

---

## 4. Reconciliation Checks

| Check | Expected | Actual | Agreed |
|---|---|---|---|
| Opening retained earnings | Nil | Nil | Yes — first period |
| Loss for the period per SOCI | ({{soci.loss_for_the_period|rm}}) | [Per draft FS] | [ ] |
| Closing retained earnings per SOFP | ({{sofp.equity.retained_earnings|rm}}) | [Per TB] | [ ] |
| Closing retained earnings = Opening + Loss for period | Nil + ({{soci.loss_for_the_period|rm}}) = ({{sofp.equity.retained_earnings|rm}}) | [Verify] | [ ] |
| No dividends declared (accumulated losses — cannot distribute) | Nil | Nil | Yes |
| No prior period adjustments | N/A | N/A | N/A — first period |

---

## 5. Audit Procedures Performed

### 5.1 Existence & Occurrence

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Confirmed opening balance is nil — first financial period from {{company.date_of_incorporation}} | [ ] | First period; no opening balance |
| 2 | Verified no predecessor auditor and no prior financial statements exist | [ ] | Confirmed — first year audit |
| 3 | Agreed loss for the period per SOCI to retained earnings movement | [ ] | [Result] |

### 5.2 Completeness & Accuracy

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Verified total other income of {{soci.other_income.total_other_income|rm}} per SOCI | [ ] | Cross-ref to E3 |
| 2 | Verified total administrative expenses of {{soci.administrative_expenses.total_administrative_expenses|rm}} per SOCI | [ ] | Cross-ref to E4 |
| 3 | Confirmed no revenue recognised (property investment/holding — NIL revenue) | [ ] | Cross-ref to E1 |
| 4 | Confirmed no other comprehensive income items | [ ] | No revaluation, no FX translation reserve |
| 5 | Confirmed no dividends declared or paid during the period | [ ] | Accumulated losses — no distribution possible |
| 6 | Reviewed board minutes for any appropriations or transfers | [ ] | [Result] |

### 5.3 Cut-off

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Verified period covered is {{company.period_covered}} | [ ] | Confirmed |
| 2 | Reviewed accruals at year-end (salary, EPF, audit fee, etc.) — refer D8 | [ ] | Cross-ref to D8 |
| 3 | Reviewed for any income/expenses relating to post-period events | [ ] | [Result] |

### 5.4 Presentation & Disclosure

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Verified accumulated losses shown as negative retained earnings in equity section of SOFP | [ ] | [Result] |
| 2 | Confirmed Statement of Changes in Equity (SOCE) shows movement from nil to ({{sofp.equity.retained_earnings|rm}}) | [ ] | [Result] |
| 3 | Verified total equity = share capital + retained earnings = {{sofp.equity.share_capital|rm}} + ({{sofp.equity.retained_earnings|rm}}) = {{sofp.equity.total_equity|rm}} | [ ] | [Result] |
| 4 | Confirmed going concern disclosure adequacy — negative equity of {{sofp.equity.total_equity|rm}} | [ ] | Cross-ref to F1 |

---

## 6. Negative Equity — Going Concern Implications

| Metric | Amount | Concern |
|---|---|---|
| Total equity | {{sofp.equity.total_equity|rm}} | **Negative** — liabilities exceed assets funded by equity |
| Share capital | {{sofp.equity.share_capital|rm}} | Minimal capitalisation |
| Accumulated losses | ({{sofp.equity.retained_earnings|rm}}) | Losses exceed share capital |
| Amount due to holding company | {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} | Entity dependent on holding company funding |
| Net current assets | {{sofp.net_current_assets|rm}} | Positive — short-term liquidity exists |

**Assessment:**
- The negative equity position is a result of the entity being funded primarily through amounts due to holding company ({{sofp.non_current_liabilities.amount_due_to_holding_company|rm}}) rather than equity injection.
- While net current assets are positive ({{sofp.net_current_assets|rm}}), this includes significant related party receivables.
- **Going concern assessment** depends on continued financial support from {{shareholders.shareholder_1.name}}. Refer to F1.
- **S.466 Companies Act 2016** — If total liabilities exceed total assets, directors must consider obligations under the Act.

---

## 7. Companies Act 2016 — Relevant Provisions

| Section | Requirement | Status |
|---|---|---|
| S.131 | Directors' duty to act in best interest of the company | Review required — entity in loss position |
| S.466 | Duty to report to members if company unable to pay debts | Assess — dependent on holding company support |
| S.249 | No dividends if company insolvent | Complied — no dividends declared |

---

## 8. Evidence Evaluation (ISA 500)

| Evidence | Source | Reliability | Obtained |
|---|---|---|---|
| Trial balance — retained earnings balance | Client accounting records | Moderate | [ ] |
| Draft SOCI — loss for the period | Client accounting records | Moderate | [ ] |
| Draft SOCE — movement schedule | Client accounting records | Moderate | [ ] |
| Board minutes — no dividends, no appropriations | Client document | Moderate | [ ] |
| Supporting working papers (E3, E4, E7, E8) | Audit evidence | High | [ ] |

---

## 9. Issues & Matters Arising

| # | Issue | Impact | Action Required | Status |
|---|---|---|---|---|
| 1 | Negative equity — going concern material uncertainty | High | Obtain letter of financial support from {{shareholders.shareholder_1.name}}. Ensure adequate disclosure in financial statements. | Open — refer F1 |
| 2 | First year — 17-month period may affect comparability | Low | Disclose in notes that this is the first financial period ({{company.period_covered}}) | Open |
| 3 | No operating revenue — entity sustained entirely by holding company | Medium | Consider whether business model is sustainable; discuss with management | Open |

---

## 10. Conclusion

Based on the audit procedures performed:

- Retained earnings (accumulated losses) of ({{sofp.equity.retained_earnings|rm}}) is correctly computed as the loss for the first financial period.
- Opening balance is nil — this is the first financial period from {{company.date_of_incorporation}}.
- The loss for the period of ({{soci.loss_for_the_period|rm}}) agrees to the SOCI and is supported by the underlying working papers (E3, E4, E7, E8).
- Total equity of {{sofp.equity.total_equity|rm}} is negative, creating a material going concern uncertainty that requires adequate disclosure and a letter of financial support from the holding company.

**Subject to** completion of going concern procedures (F1) and obtaining the letter of financial support, the accumulated losses balance of ({{sofp.equity.retained_earnings|rm}}) is **fairly stated** in accordance with {{company.reporting_framework}}.

| | |
|---|---|
| **Prepared by** | [Signature] |
| **Date** | [Date] |
| **Reviewed by** | [Signature] |
| **Date** | [Date] |
