# G4 — Statement of Changes in Equity

| Field | Detail |
|-------|--------|
| **Client** | {{company.name}} |
| **FYE** | {{company.financial_year_end}} |
| **Subject** | Statement of Changes in Equity for the financial period from {{company.date_of_incorporation}} to {{company.financial_year_end}} |
| **Prepared by** | [Preparer] |
| **Date** | [Date] |
| **Reviewed by** | [Reviewer] |
| **Date** | [Date] |
| **WP Ref** | G4 |

---

## {{company.name}}
### (Incorporated in Malaysia)

## STATEMENT OF CHANGES IN EQUITY
### FOR THE FINANCIAL PERIOD FROM 20 DECEMBER 2023 TO 31 MAY 2025

*(The accompanying notes form an integral part of the financial statements)*

| | Note | Share Capital | Accumulated Losses | Total Equity |
|---|:---:|---:|---:|---:|
| | | **RM** | **RM** | **RM** |
| **At date of incorporation ({{company.date_of_incorporation}})** | | - | - | - |
| | | | | |
| Issuance of ordinary shares | 10 | {{sofp.equity.share_capital|rm}} | - | {{sofp.equity.share_capital|rm}} |
| | | | | |
| Total comprehensive loss for the financial period: | | | | |
| Loss for the financial period | | - | {{soci.loss_for_the_period|rm}} | {{soci.loss_for_the_period|rm}} |
| | | | | |
| **At 31 May 2025** | | **{{sofp.equity.share_capital|rm}}** | **{{sofp.equity.retained_earnings|rm}}** | **{{sofp.equity.total_equity|rm}}** |

---

## RECONCILIATION

| Component | RM |
|-----------|---:|
| Share capital issued on incorporation | {{sofp.equity.share_capital|rm}} |
| Loss for the financial period | {{soci.loss_for_the_period|rm}} |
| **Total equity at {{company.financial_year_end}}** | **{{sofp.equity.total_equity|rm}}** |

---

## AUDIT NOTES

| Item | Comment |
|------|---------|
| First financial period | No opening balances — Company incorporated on {{company.date_of_incorporation}}. Statement shows movement from date of incorporation to {{company.financial_year_end}}. |
| Negative equity | Total equity is negative at {{sofp.equity.total_equity|rm}} due to accumulated losses of {{sofp.equity.retained_earnings|rm}} exceeding share capital of {{sofp.equity.share_capital|rm}}. Going concern note required. |
| Share capital | {{sofp.equity.share_capital_ordinary_shares}} ordinary shares issued at par value of RM1 each = {{sofp.equity.share_capital|rm}}. Verify against SSM records and Form 24/49. |
| No dividends | No dividends declared or paid during the period (consistent with loss-making position). |
| No other comprehensive income | No items of other comprehensive income exist — total comprehensive loss equals loss for the period. |
| MPERS compliance | Presentation follows MPERS Section 6 — Statement of Changes in Equity. |
