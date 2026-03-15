# G5 — Statement of Cash Flows

| Field | Detail |
|-------|--------|
| **Client** | {{company.name}} |
| **FYE** | {{company.financial_year_end}} |
| **Subject** | Statement of Cash Flows for the financial period from {{company.date_of_incorporation}} to {{company.financial_year_end}} |
| **Prepared by** | [Preparer] |
| **Date** | [Date] |
| **Reviewed by** | [Reviewer] |
| **Date** | [Date] |
| **WP Ref** | G5 |

---

## {{company.name}}
### (Incorporated in Malaysia)

## STATEMENT OF CASH FLOWS
### FOR THE FINANCIAL PERIOD FROM 20 DECEMBER 2023 TO 31 MAY 2025

*(The accompanying notes form an integral part of the financial statements)*

| | Note | Period from 20.12.2023 to 31.05.2025 |
|---|:---:|---:|
| | | **RM** |
| **CASH FLOWS FROM OPERATING ACTIVITIES** | | |
| Loss before tax | | {{soci.loss_before_tax|rm}} |
| | | |
| **Adjustments for:** | | |
| Depreciation of property, plant and equipment | 4 | {{soci.administrative_expenses.depreciation|rm}} |
| Interest income | | {{soci.other_income.interest_income|bracket}} |
| | | |
| **Operating loss before working capital changes** | | {{scf.operating_loss_before_wcc|rm}} |
| | | |
| **Changes in working capital:** | | |
| Increase in deposits and prepayments | | {{sofp.current_assets.deposits_and_prepayments|bracket}} |
| Increase in amount due from a related company | | {{sofp.current_assets.amount_due_from_related_company|bracket}} |
| Increase in amount due from a director | | {{sofp.current_assets.amount_due_from_director|bracket}} |
| Increase in other receivables | | {{sofp.current_assets.other_receivables|bracket}} |
| | | |
| **Cash used in operations** | | {{scf.cash_used_in_operations|rm}} |
| | | |
| Interest received | | {{soci.other_income.interest_income|rm}} |
| Tax paid | | {{soci.tax_expense|nil}} |
| | | |
| **Net cash used in operating activities** | | **{{scf.net_cash_used_in_operating|rm}}** |
| | | |
| **CASH FLOWS FROM INVESTING ACTIVITIES** | | |
| Purchase of property, plant and equipment | 4 | {{ppe_schedule.total.additions|bracket}} |
| | | |
| **Net cash used in investing activities** | | **{{scf.net_cash_used_in_investing|rm}}** |
| | | |
| **CASH FLOWS FROM FINANCING ACTIVITIES** | | |
| Proceeds from issuance of ordinary shares | 10 | {{sofp.equity.share_capital|rm}} |
| Advances from holding company | 11 | {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} |
| | | |
| **Net cash generated from financing activities** | | **{{scf.net_cash_from_financing|rm}}** |
| | | |
| **NET INCREASE IN CASH AND CASH EQUIVALENTS** | | **{{scf.net_increase_in_cash|rm}}** |
| | | |
| Cash and cash equivalents at beginning of period | | - |
| | | |
| **CASH AND CASH EQUIVALENTS AT END OF PERIOD** | 9 | **{{sofp.current_assets.cash_and_bank_balances|rm}}** |

---

## CASH AND CASH EQUIVALENTS

| | RM |
|---|---:|
| Cash in hand | {{sofp.current_assets.cash_in_hand|rm}} |
| Cash at bank — RHB Bank | {{sofp.current_assets.cash_at_bank|rm}} |
| **Total** | **{{sofp.current_assets.cash_and_bank_balances|rm}}** |

---

## SIGNIFICANT NON-CASH TRANSACTIONS

There were no significant non-cash investing or financing transactions during the financial period.

*Note: All advances from the holding company ({{sofp.non_current_liabilities.amount_due_to_holding_company|rm}}) were received in cash and are reflected in financing activities above. A portion was used to fund the acquisition of property, plant and equipment and working capital requirements.*

---

## AUDIT NOTES

| Item | Comment |
|------|---------|
| Indirect method | Cash flow statement prepared using indirect method per MPERS Section 7. |
| First financial period | Opening cash balance is nil — Company incorporated on {{company.date_of_incorporation}}. Period covers ~17 months. |
| Intercompany classification | Amount due from related company ({{sofp.current_assets.amount_due_from_related_company|rm}}) classified under operating working capital changes. Review if this should be investing/financing depending on nature. |
| Director advance | Amount due from director ({{sofp.current_assets.amount_due_from_director|rm}}) classified under operating working capital changes. |
| PPE additions | All PPE additions ({{ppe_schedule.total.additions|rm}}) are cash purchases — verify no amounts remain unpaid. |
| Holding company advances | Full amount of {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} classified as financing activity. Confirm cash nature of all advances. |
| Cash proof | Ending cash of {{sofp.current_assets.cash_and_bank_balances|rm}} must agree to bank reconciliation and SOFP. |
| Computed variables | The `scf.*` variables need to be added to master_data.json. Computed values: operating_loss_before_wcc, cash_used_in_operations, net_cash_used_in_operating, net_cash_used_in_investing, net_cash_from_financing, net_increase_in_cash. |
