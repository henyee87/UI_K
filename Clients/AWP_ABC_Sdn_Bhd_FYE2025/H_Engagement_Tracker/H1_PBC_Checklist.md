# H1 - Provided By Client (PBC) Checklist

| Field | Detail |
|-------|--------|
| **Client** | {{company.name}} |
| **Year End** | {{company.financial_year_end}} |
| **Prepared by** | {{audit.preparer}} |
| **Date** | {{current_date}} |
| **Reviewed by** | {{audit.reviewer}} |
| **Review Date** | |

## Objective

To track all documents requested from the client and monitor receipt status to ensure sufficient audit evidence is obtained.

---

## PBC Summary

| Category | Total Items | Received | Outstanding | N/A |
|----------|------------|----------|-------------|-----|
| Statutory Documents | 7 | 0 | 7 | 0 |
| Financial Records | 7 | 3 | 4 | 0 |
| Supporting Documents | 7 | 0 | 7 | 0 |
| Tax & Compliance | 4 | 0 | 4 | 0 |
| Confirmations | 4 | 0 | 4 | 0 |
| **Total** | **29** | **3** | **26** | **0** |

---

## Statutory Documents

| # | Document | Required | WP Ref | Status | Date Received | Notes |
|---|----------|----------|--------|--------|---------------|-------|
| 1 | Certificate of Incorporation | Yes | A3, A7 | Not Received | | |
| 2 | Constitution / M&A | Yes | A3, A7 | Not Received | | |
| 3 | Form 24/49 (Current) | Yes | A3, D1, F3 | Not Received | | |
| 4 | Board Resolutions | Yes | A3, F3 | Not Received | | |
| 5 | Minutes of AGM/EGM | Yes | A3, D1, F2 | Not Received | | |
| 6 | SSM Company Profile | Yes | A3, F3 | Not Received | | |
| 7 | Business Licenses | If applicable | A3, A7 | Not Received | | |

## Financial Records

| # | Document | Required | WP Ref | Status | Date Received | Notes |
|---|----------|----------|--------|--------|---------------|-------|
| 8 | Trial Balance 31.05.2025 | Yes | ALL WPs | Received | | From PBC package |
| 9 | General Ledger 31.05.2025 | Yes | ALL WPs | Received | | From PBC package |
| 10 | Bank Statements - RHB (Full Year + Jun post-YE) | Yes | C9, F2 | Not Received | | |
| 11 | Bank Reconciliation 31.05.2025 | Yes | C9 | Not Received | | Per FYE2025 workbook |
| 12 | Fixed Asset Register | Yes | C1 | Not Received | | PPE schedule in FYE2025 workbook |
| 13 | Creditor Aging Report 31.05.2025 | Yes | C6, D8 | Received | | From PBC package |
| 14 | Payroll Records | Yes | E4, D8 | Not Received | | Payroll summary in FYE2025 workbook |

## Supporting Documents

| # | Document | Required | WP Ref | Status | Date Received | Notes |
|---|----------|----------|--------|--------|---------------|-------|
| 15 | SPA for Property No.1, Jalan Eko Botani 2/12 | Yes | C1 | Not Received | | To verify cost & ownership |
| 16 | Title/Grant for Property | Yes | C1 | Not Received | | To verify ownership |
| 17 | Motor Vehicle Registration Card (Toyota Alphard VG7733) | Yes | C1 | Not Received | | |
| 18 | Motor Vehicle Insurance Policy | Yes | C1, E4 | Not Received | | Road tax & insurance {{soci.expenses_detail.road_tax_insurance|rm}} |
| 19 | Rental Agreement - Block C 08-01 Nusa Height Apartment | Yes | C4, E4 | Not Received | | Hostel rental {{soci.expenses_detail.hostel_rental|rm}} |
| 20 | Professional Advisory Agreement - Elegant Management | Yes | C4 | Not Received | | Deposit {{sofp.deposits|rm}} |
| 21 | Payment Vouchers (sample) | Yes | E4 | Not Received | | For expense vouching |

## Tax & Compliance

| # | Document | Required | WP Ref | Status | Date Received | Notes |
|---|----------|----------|--------|--------|---------------|-------|
| 22 | Tax Computation (CY) | Yes | E8 | Not Received | | |
| 23 | CP204 Estimates & Receipts | Yes | E8 | Not Received | | |
| 24 | EPF Statements (Form A) | Yes | E4, D8 | Not Received | | |
| 25 | SOCSO/EIS Statements | Yes | E4, D8 | Not Received | | |

## Confirmations

| # | Document | Required | WP Ref | Status | Date Received | Notes |
|---|----------|----------|--------|--------|---------------|-------|
| 26 | Bank Confirmation - RHB Bank | Auditor to send | C9 | Not Sent | | ISA 505 |
| 27 | Related Party Confirmation - ABC Holding Co., Ltd | Yes | C5, D5, F3 | Not Sent | | Balance: {{sofp.amount_due_to_holding_company|rm}} |
| 28 | Related Party Confirmation - ABC Related Co Sdn. Bhd. | Yes | C5, F3 | Not Sent | | Balance: {{sofp.amount_due_from_related_company|rm}} |
| 29 | Director Confirmation - Tan Leng Zai | Yes | C5, F3 | Not Sent | | Balance: {{sofp.amount_due_from_director|rm}} |

---

## Going Concern PBC Items (MANDATORY — Net Liability Position)

| # | Document | Priority | WP Ref | Status | Date Received | Notes |
|---|----------|----------|--------|--------|---------------|-------|
| 30 | Director's Written Financial Support Letter | CRITICAL | F1, F7 | Not Received | | From ABC Holding Co., Ltd |
| 31 | Cash Flow Projections (12 months from Jun 2025) | HIGH | F1 | Not Received | | |
| 32 | Post-YE Bank Statements (Jun 2025) | HIGH | F1, F2, C9 | Not Received | | |
| 33 | Post-YE Management Accounts | HIGH | F1, F2 | Not Received | | |

---

## Notes

1. Items 8, 9, 13 received as part of initial PBC package (zip file)
2. FYE2025 workbook contains PPE schedules, bank recon, deposit schedule, accrual schedule, director/related company accounts — but original supporting documents still required
3. Going concern PBC items are **mandatory** given net liability position of {{sofp.net_assets|rm}}
4. All confirmations to be sent by the audit team (ISA 505)
