# A1 — Engagement Acceptance & Letter

| | |
|---|---|
| **Client** | {{company.name}} |
| **Year End** | {{company.financial_year_end}} |
| **Subject** | Engagement Acceptance & Terms of Engagement |
| **W/P Ref** | A1 |
| **Prepared By** | [Preparer] |
| **Date** | 2026-03-15 |
| **Reviewed By** | [Reviewer] |

---

## 1. Engagement Acceptance Checklist (ISA 210 / ISA 220)

This is a **first year audit engagement**. No predecessor auditor exists.

### 1.1 Pre-Conditions for Acceptance

| # | Pre-Condition | Yes/No | Remarks |
|---|---|---|---|
| 1 | Is the financial reporting framework acceptable? | Yes | {{company.reporting_framework}} — Malaysian Private Entities Reporting Standard |
| 2 | Does management acknowledge its responsibility for preparation of financial statements? | Yes | Director: {{directors.director_1.name}} |
| 3 | Does management acknowledge its responsibility for internal controls? | Yes | Acknowledged in engagement letter |
| 4 | Will management provide unrestricted access to records and personnel? | Yes | Confirmed |
| 5 | Is the entity a going concern or is there material uncertainty? | See below | Negative equity of {{sofp.equity.total_equity\|rm}} — material uncertainty exists. Refer F1. |
| 6 | Are there any scope limitations anticipated? | No | Full scope statutory audit |
| 7 | Is there any indication of management integrity issues? | No | No adverse findings at acceptance stage |
| 8 | Does the firm have competence and capability? | Yes | Firm has experience in property investment audits |
| 9 | Can the firm comply with ethical requirements? | Yes | Independence confirmed — see Section 2 |
| 10 | Are terms of engagement agreed? | Yes | Engagement letter signed |

### 1.2 First Year Audit — Additional Considerations

| # | Consideration | Status | Remarks |
|---|---|---|---|
| 1 | Opening balances — ISA 510 | Required | First financial period from incorporation ({{company.date_of_incorporation}}) to {{company.financial_year_end}}. No opening balances as this is the first period of operation. |
| 2 | Predecessor auditor communication | N/A | No predecessor auditor — first year audit |
| 3 | Reason for appointing new auditor | N/A | Newly incorporated company requiring first statutory audit |
| 4 | Review of prior period financial statements | N/A | No prior period financial statements exist |
| 5 | Accounting policies consistency | N/A | First year — policies adopted from inception |
| 6 | Period covered | Noted | {{company.period_covered}} |

---

## 2. Independence Assessment (By-Laws / ISQM 1 / ISA 220)

| # | Independence Threat | Assessment | Conclusion |
|---|---|---|---|
| 1 | Self-interest threat | None identified | No financial interest in client |
| 2 | Self-review threat | None identified | Firm did not prepare the financial statements |
| 3 | Advocacy threat | None identified | No advocacy role undertaken |
| 4 | Familiarity threat | None identified | First year engagement — no long association |
| 5 | Intimidation threat | None identified | No intimidation noted |
| 6 | Fee dependency | To assess | Ensure audit fee does not exceed 15% of firm's total revenue |
| 7 | Non-audit services | Noted | Accounting performed by {{company.accounting_firm}} (separate firm) |

**Independence Declaration:** The engagement team has assessed threats to independence and confirms that, as at the date of this assessment, there are no threats that cannot be reduced to an acceptable level. The firm is independent of {{company.name}} in accordance with the By-Laws (On Professional Ethics, Conduct and Practice) of the Malaysian Institute of Accountants.

---

## 3. Terms of Engagement (ISA 210)

### 3.1 Scope of Engagement

- **Type:** Statutory audit under Section 266 of the Companies Act 2016
- **Framework:** {{company.reporting_framework}} (Malaysian Private Entities Reporting Standard)
- **Period:** {{company.period_covered}}
- **Standards:** International Standards on Auditing as adopted in Malaysia

### 3.2 Key Terms

| Term | Detail |
|---|---|
| **Objective** | To express an opinion on whether the financial statements are prepared, in all material respects, in accordance with {{company.reporting_framework}} and the Companies Act 2016 |
| **Management Responsibilities** | Preparation of financial statements; internal controls; access to information; written representations |
| **Auditor Responsibilities** | Conduct audit per ISA; obtain reasonable assurance; report on financial statements |
| **Materiality** | Planning materiality: {{audit.materiality.planning_materiality\|rm}} ({{audit.materiality.planning_materiality_percentage}}% of {{audit.materiality.benchmark}}) |
| **Expected Form of Report** | Independent auditors' report — qualified/modified opinion may be required if going concern uncertainty is not adequately disclosed |
| **Fee** | To be agreed |
| **Engagement Partner** | [Name] |

### 3.3 Engagement Letter Status

| Document | Status | Date |
|---|---|---|
| Engagement letter issued | [ ] Pending / [ ] Issued | [Date] |
| Engagement letter signed by client | [ ] Pending / [ ] Received | [Date] |
| Independence declaration signed | [ ] Pending / [ ] Signed | [Date] |
| Audit team briefing conducted | [ ] Pending / [ ] Completed | [Date] |

---

## 4. Key Engagement Risks Identified at Acceptance

| # | Risk | Impact | Reference |
|---|---|---|---|
| 1 | **Going concern** — negative equity of {{sofp.equity.total_equity\|rm}} | High | Refer A4, F1 |
| 2 | **Related party transactions** — significant intercompany balances (amount due from related co: {{sofp.current_assets.amount_due_from_related_company\|rm}}; amount due to holding co: {{sofp.non_current_liabilities.amount_due_to_holding_company\|rm}}) | High | Refer A4, C8 |
| 3 | **First year audit** — no prior audit history, no opening balance comfort | Medium | Refer A4 |
| 4 | **Director advance** — {{sofp.current_assets.amount_due_from_director\|rm}} — potential S228 Companies Act 2016 issue | Medium | Refer C7, D9 |
| 5 | **Foreign holding company** — 100% owned by {{shareholders.shareholder_1.name}} | Medium | Refer A3, C8 |
| 6 | **No operating revenue** — entity dependent on holding company funding | High | Refer A4, F1 |

---

## 5. Conclusion

Based on the acceptance procedures performed, the engagement team is satisfied that:

1. The pre-conditions for an audit are present;
2. There is a common understanding between the auditor and management of the terms of the engagement;
3. Independence requirements are met;
4. The firm has the competence, capability, and resources to perform the engagement.

**Recommendation:** Accept the engagement, subject to:
- Signing of the engagement letter
- Obtaining letter of financial support from {{shareholders.shareholder_1.name}} for going concern assessment
- Confirming compliance with S228 regarding director advance

**Engagement accepted:** [ ] Yes / [ ] No

| | |
|---|---|
| **Prepared by** | [Signature] |
| **Date** | [Date] |
| **Approved by (Engagement Partner)** | [Signature] |
| **Date** | [Date] |
