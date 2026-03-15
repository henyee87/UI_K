# F2 — Subsequent Events Review (ISA 560)

| Field | Details |
|---|---|
| **Client** | {{company.name}} |
| **Financial Year End** | {{company.financial_year_end}} |
| **Subject** | Subsequent Events Review — ISA 560 |
| **W/P Ref** | F2 |
| **Prepared By** | [Preparer] |
| **Date** | [Date] |
| **Reviewed By** | [Reviewer] |
| **Date** | [Date] |

---

## 1. Objective

To identify events occurring between the end of the reporting period ({{company.financial_year_end}}) and the date of the auditor's report that require adjustment of, or disclosure in, the financial statements, and to respond appropriately to facts that become known after the date of the auditor's report (ISA 560.4).

---

## 2. Definitions

| Type | Description | Treatment |
|------|-------------|-----------|
| **Adjusting events** (ISA 560.8) | Events that provide evidence of conditions that existed at the end of the reporting period | Adjust the financial statements |
| **Non-adjusting events** (ISA 560.10) | Events that are indicative of conditions that arose after the reporting period | Disclose if material; do not adjust |

---

## 3. Subsequent Events Period

| Milestone | Date |
|-----------|------|
| Financial year end | {{company.financial_year_end}} |
| Date financial statements approved by directors | [To be confirmed] |
| Date of auditor's report | [To be confirmed] |
| **Subsequent events review period** | **1 June 2025 to date of auditor's report** |

---

## 4. Audit Procedures Performed

### 4.1 Inquiries of Management (ISA 560.7)

| # | Inquiry | Response | Date of Inquiry |
|---|---------|----------|----------------|
| 1 | Whether any new commitments, borrowings, or guarantees have been entered into after {{company.financial_year_end}} | [To be documented] | [Date] |
| 2 | Whether any assets have been sold or destroyed after year end | [To be documented] | [Date] |
| 3 | Whether any new shares or debentures have been issued, or any agreements to merge or liquidate have been made | [To be documented] | [Date] |
| 4 | Whether any assets have been appropriated by the government or destroyed by fire or flood | [To be documented] | [Date] |
| 5 | Whether there have been any developments regarding contingencies or commitments | [To be documented] | [Date] |
| 6 | Whether any unusual accounting adjustments have been made or contemplated | [To be documented] | [Date] |
| 7 | Whether any events have occurred that are relevant to the measurement of estimates or provisions | [To be documented] | [Date] |
| 8 | Whether any events have occurred that are relevant to the recoverability of assets | [To be documented] | [Date] |
| 9 | Whether the holding company ({{related_parties.holding_company.name}}) has continued to provide financial support after year end | [To be documented — CRITICAL for F1 going concern] | [Date] |
| 10 | Whether there have been any changes to the Company's directors or shareholders after year end | [To be documented] | [Date] |

### 4.2 Document Reviews

| # | Procedure | Done | Findings |
|---|-----------|------|----------|
| 1 | **Board minutes** — Review all minutes of directors' meetings held after {{company.financial_year_end}} | [ ] | [Document findings] |
| 2 | **Bank statements** — Review bank statements from 1 June 2025 to the latest available date for unusual transactions, large payments, returned cheques, or going concern indicators | [ ] | [Cross-ref: C9 — Cash & Bank] |
| 3 | **Post year-end invoices/receipts** — Review for items relating to the current period that may require accrual | [ ] | [Document findings] |
| 4 | **Correspondence with solicitors** — Review for any new or pending litigation | [ ] | [Cross-ref: F4 — Commitments & Contingencies] |
| 5 | **SSM filings** — Check for any changes in directors, shareholders, or charges registered after year end | [ ] | [Document findings] |
| 6 | **Tax correspondence** — Review for any tax assessments, investigations, or changes | [ ] | [Cross-ref: C10/D12 — Tax] |
| 7 | **Insurance claims** — Review for any claims lodged or received after year end | [ ] | [Document findings] |
| 8 | **Related party transactions** — Review for any new related party transactions or changes in related party balances after year end | [ ] | [Cross-ref: F3 — RPT] |
| 9 | **Property valuation** — Any changes in fair value or indicators of impairment for the property at No.1, Jalan Eko Botani | [ ] | [Cross-ref: C1 — PPE] |
| 10 | **Holding company correspondence** — Review for any communications from {{related_parties.holding_company.name}} regarding continued support, change in plans, or demand for repayment | [ ] | [CRITICAL — Cross-ref: F1 — Going Concern] |

### 4.3 Other Procedures

| # | Procedure | Done | Findings |
|---|-----------|------|----------|
| 1 | Reviewed latest available management accounts after {{company.financial_year_end}} | [ ] | [Document findings] |
| 2 | Compared post year-end results with management's expectations and forecasts | [ ] | [Document findings] |
| 3 | Read publicly available information about the Company, its industry, and the holding company | [ ] | [Document findings] |
| 4 | Obtained written representation from management regarding subsequent events (ISA 560.9) | [ ] | [Cross-ref: F7 — MRL] |

---

## 5. Entity-Specific Subsequent Events Considerations

Given the nature of {{company.name}}'s operations and risk profile, the following areas require specific attention:

### 5.1 Going Concern — Holding Company Support

| Item | Assessment |
|------|------------|
| Has {{related_parties.holding_company.name}} continued to provide funding after {{company.financial_year_end}}? | [To be confirmed — review post year-end bank statements for receipts from holding company] |
| Has the holding company demanded repayment of any amounts? | [To be confirmed] |
| Has the letter of financial support been obtained? | [ ] Yes / [ ] No — **MUST be obtained (F1)** |
| Any adverse changes in the holding company's financial position? | [To be confirmed] |

### 5.2 Related Party Balances

| Related Party | Balance at FYE | Post Year-End Activity |
|---------------|---------------|----------------------|
| {{related_parties.holding_company.name}} (due to) | {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} | [To be confirmed — any additional advances or repayments?] |
| {{related_parties.related_company.name}} (due from) | {{sofp.current_assets.amount_due_from_related_company|rm}} | [To be confirmed — any repayments received? Recoverability?] |
| {{related_parties.director.name}} (due from) | {{sofp.current_assets.amount_due_from_director|rm}} | [To be confirmed — has the advance been repaid? S228 compliance?] |

### 5.3 Property and Investments

| Item | Assessment |
|------|------------|
| Any changes in property value or condition? | [To be confirmed] |
| Any new property acquisitions or disposals? | [To be confirmed] |
| Any rental agreements entered into after year end? | [To be confirmed — relevant to going concern and future revenue] |
| Any changes in zoning, planning approval, or development plans? | [To be confirmed] |

---

## 6. Summary of Subsequent Events Identified

### 6.1 Adjusting Events

| # | Event | Amount | Impact on Financial Statements | W/P Ref |
|---|-------|--------|-------------------------------|---------|
| 1 | [None identified / To be documented] | | | |

### 6.2 Non-Adjusting Events

| # | Event | Amount | Disclosure Required | W/P Ref |
|---|-------|--------|--------------------|---------|
| 1 | [None identified / To be documented] | | | |

---

## 7. Written Representations

The following written representations have been / will be obtained from management regarding subsequent events (ISA 560.9):

- All events occurring subsequent to the date of the financial statements that require adjustment or disclosure have been adjusted or disclosed
- No events or transactions have occurred since {{company.financial_year_end}} that would have a material effect on the financial statements or that would require disclosure in the notes

→ **Cross-ref: F7 — Management Representation Letter**

---

## 8. Conclusion

Based on the subsequent events procedures performed for the period from {{company.financial_year_end}} to [date of auditor's report]:

- [ ] No adjusting or non-adjusting events have been identified that require adjustment of, or disclosure in, the financial statements (other than the going concern material uncertainty already disclosed — see F1)
- [ ] Adjusting events have been identified and the financial statements have been appropriately adjusted
- [ ] Non-adjusting events have been identified and appropriately disclosed in the financial statements
- [ ] Further procedures are required — see outstanding items below

### Outstanding Items

- [ ] Complete management inquiry (Section 4.1)
- [ ] Review post year-end board minutes
- [ ] Review post year-end bank statements (June 2025 onwards)
- [ ] Obtain letter of financial support from {{related_parties.holding_company.name}}
- [ ] Obtain management representation on subsequent events (F7)
- [ ] Update this working paper to the date of the auditor's report

**Note:** This working paper must be updated up to the **date of the auditor's report**. All procedures must be completed and documented before signing.

---

| Prepared By | Date | Reviewed By | Date |
|---|---|---|---|
| [Preparer] | [Date] | [Reviewer] | [Date] |

**Cross-references:** F1 — Going Concern | F3 — Related Party Transactions | F4 — Commitments & Contingencies | F7 — MRL | F9 — Audit Report | C9 — Cash & Bank | H2 — Query Log
