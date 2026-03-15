# G2 — Statement of Financial Position

| Field | Detail |
|-------|--------|
| **Client** | {{company.name}} |
| **FYE** | {{company.financial_year_end}} |
| **Subject** | Statement of Financial Position as at {{company.financial_year_end}} |
| **Prepared by** | [Preparer] |
| **Date** | [Date] |
| **Reviewed by** | [Reviewer] |
| **Date** | [Date] |
| **WP Ref** | G2 |

---

## {{company.name}}
### (Incorporated in Malaysia)

## STATEMENT OF FINANCIAL POSITION AS AT {{company.financial_year_end}}

*(The accompanying notes form an integral part of the financial statements)*

| | Note | {{company.financial_year_end}} |
|---|:---:|---:|
| | | **RM** |
| **NON-CURRENT ASSETS** | | |
| Property, plant and equipment | 4 | {{sofp.non_current_assets.total_ppe_nbv|rm}} |
| | | |
| **Total non-current assets** | | **{{sofp.non_current_assets.total_non_current_assets|rm}}** |
| | | |
| **CURRENT ASSETS** | | |
| Deposits and prepayments | 5 | {{sofp.current_assets.deposits_and_prepayments|rm}} |
| Amount due from a related company | 6 | {{sofp.current_assets.amount_due_from_related_company|rm}} |
| Amount due from a director | 7 | {{sofp.current_assets.amount_due_from_director|rm}} |
| Other receivables | 8 | {{sofp.current_assets.other_receivables|rm}} |
| Cash and bank balances | 9 | {{sofp.current_assets.cash_and_bank_balances|rm}} |
| | | |
| **Total current assets** | | **{{sofp.current_assets.total_current_assets|rm}}** |
| | | |
| **TOTAL ASSETS** | | **{{sofp.total_assets|rm}}** |
| | | |
| **EQUITY** | | |
| Share capital | 10 | {{sofp.equity.share_capital|rm}} |
| Retained earnings/(Accumulated losses) | | {{sofp.equity.retained_earnings|rm}} |
| | | |
| **Total equity** | | **{{sofp.equity.total_equity|rm}}** |
| | | |
| **NON-CURRENT LIABILITIES** | | |
| Amount due to holding company | 11 | {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} |
| | | |
| **Total non-current liabilities** | | **{{sofp.non_current_liabilities.total_non_current_liabilities|rm}}** |
| | | |
| **Total liabilities** | | **{{sofp.total_liabilities|rm}}** |
| | | |
| **TOTAL EQUITY AND LIABILITIES** | | **{{sofp.total_equity_and_liabilities|rm}}** |

---

## AUDIT NOTES

| Item | Comment |
|------|---------|
| First financial period | No comparative figures — first financial period from {{company.date_of_incorporation}} to {{company.financial_year_end}} |
| Net liability position | Total equity is negative at {{sofp.equity.total_equity|rm}} — going concern note required (Note 15) |
| Holding company balance | Amount due to holding company of {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} classified as non-current on basis of letter of support |
| Balance sheet equation | Total assets {{sofp.total_assets|rm}} = Total equity {{sofp.equity.total_equity|rm}} + Total liabilities {{sofp.total_liabilities|rm}} |
| MPERS compliance | Presentation follows Section 4 of MPERS — Statement of Financial Position |
| Director advance | S228 Companies Act 2016 — confirm compliance for amount due from director |
| Classification review | Amount due to holding company classified as non-current — ensure supporting letter confirms no demand for repayment within 12 months |
