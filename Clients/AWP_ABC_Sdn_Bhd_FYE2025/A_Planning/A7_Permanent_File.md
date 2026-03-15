# A7 — Permanent File

| | |
|---|---|
| **Client** | {{company.name}} |
| **Year End** | {{company.financial_year_end}} |
| **Subject** | Permanent File Information |
| **W/P Ref** | A7 |
| **Prepared By** | [Preparer] |
| **Date** | 2026-03-15 |
| **Reviewed By** | [Reviewer] |

---

## 1. Company Incorporation Details

| Item | Detail |
|---|---|
| **Company Name** | {{company.name}} |
| **Company Registration No.** | {{company.registration_no}} |
| **Date of Incorporation** | {{company.date_of_incorporation}} |
| **Place of Incorporation** | Malaysia |
| **Type of Company** | Private company limited by shares (Sdn. Bhd.) |
| **Registered Address** | {{company.registered_address}} |
| **Business Address** | {{company.business_address}} |
| **Principal Activities** | {{company.nature_of_business}} |
| **Financial Year End** | {{company.financial_year_end}} |
| **Reporting Framework** | {{company.reporting_framework}} |

---

## 2. Constitution / Memorandum & Articles

| Item | Status | Remarks |
|---|---|---|
| Constitution adopted | [ ] Yes / [ ] No | Obtain copy for permanent file |
| Special provisions noted | [ ] To review | Review for any restrictions on borrowing, director powers, share transfer |
| Objects clause | {{company.nature_of_business}} | Verify principal activities are within objects |

---

## 3. Directors

| # | Name | Designation | NRIC / Passport | Date Appointed | Date Resigned | Remarks |
|---|---|---|---|---|---|---|
| 1 | {{directors.director_1.name}} | {{directors.director_1.designation}} | {{directors.director_1.nric}} | {{company.date_of_incorporation}} | — | Sole director |

### 3.1 Director's Interests

| Director | Shares Held | % | Other Interests |
|---|---|---|---|
| {{directors.director_1.name}} | Nil directly | 0% | Assess whether nominee of holding company |

### 3.2 Director Remuneration

| Director | Fees | Salary | Benefits | Total |
|---|---|---|---|---|
| {{directors.director_1.name}} | To be confirmed | To be confirmed | To be confirmed | To be confirmed |

---

## 4. Shareholders

| # | Shareholder | Type | No. of Shares | Par Value | Total (RM) | % |
|---|---|---|---|---|---|---|
| 1 | {{shareholders.shareholder_1.name}} | {{shareholders.shareholder_1.type}} | {{shareholders.shareholder_1.shares}} | RM 1.00 | {{shareholders.shareholder_1.amount}} | {{shareholders.shareholder_1.percentage}}% |
| | **Total** | | **{{shareholders.shareholder_1.shares}}** | | **{{sofp.equity.share_capital\|rm}}** | **100%** |

### 4.1 Share Capital Structure

| Item | Detail |
|---|---|
| Authorised share capital | N/A — Companies Act 2016 abolished authorised share capital |
| Issued and paid-up capital | {{sofp.equity.share_capital|rm}} ({{shareholders.shareholder_1.shares}} ordinary shares of RM 1.00 each) |
| Share class | Ordinary shares |
| Voting rights | One vote per share |

### 4.2 Ownership Structure

```
ABC Holding Co, Ltd
(Foreign Holding Company)
         |
         | 100% ownership
         | {{shareholders.shareholder_1.shares}} ordinary shares
         |
   {{company.name}}
   (Malaysian Sdn. Bhd.)
         |
         | Related company (common ownership)
         |
   {{related_parties.related_company.name}}
   (Malaysian Sdn. Bhd.)
```

### 4.3 Ultimate Holding Company

| Item | Detail |
|---|---|
| Immediate holding company | {{shareholders.shareholder_1.name}} |
| Country of incorporation | Foreign — to be confirmed |
| Ultimate beneficial owner | To be confirmed — inquire of {{directors.director_1.name}} |

---

## 5. Registered Charges

| # | Chargee | Type | Amount | Date Created | Property Charged | Status |
|---|---|---|---|---|---|---|
| — | — | — | — | — | — | Nil per SSM search — to be confirmed |

**Note:** Perform SSM charge search to confirm no registered charges exist. The property at {{company.business_address}} was acquired for {{sofp.non_current_assets.ppe_property_cost|rm}} — verify whether any mortgage or charge is registered.

---

## 6. Principal Activities

### 6.1 Business Description

{{company.name}} is engaged in {{company.nature_of_business}}. During the financial period from {{company.date_of_incorporation}} to {{company.financial_year_end}}, the company's activities consisted of:

1. **Property acquisition** — Acquired a double-storey cluster house at {{company.business_address}} for {{sofp.non_current_assets.ppe_property_cost|rm}} (land: {{sofp.non_current_assets.ppe_land_cost|rm}}, building: {{sofp.non_current_assets.ppe_building_cost|rm}})
2. **Motor vehicle acquisition** — Acquired Toyota Alphard for {{sofp.non_current_assets.ppe_motor_vehicle_cost|rm}}
3. **Intercompany funding** — Received funding of {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} from holding company; advanced {{sofp.current_assets.amount_due_from_related_company|rm}} to related company
4. **No trading revenue** — The company did not generate any operating revenue during the period

### 6.2 No Change in Principal Activities

There has been no change in the principal activities of the company during the financial period. This is the first financial period since incorporation.

---

## 7. Key Service Providers

| Service | Provider | Contact | Remarks |
|---|---|---|---|
| Company Secretary | {{company.company_secretary}} | To be confirmed | Statutory compliance, AGM, filings |
| Tax Agent | {{company.tax_agent}} | To be confirmed | Tax computation, filing |
| Accounting | {{company.accounting_firm}} | To be confirmed | Outsourced bookkeeping |
| Banker | {{company.bankers}} | To be confirmed | Operating bank account |
| Auditor | {{company.auditor}} | — | First year appointment |
| Legal Counsel | To be confirmed | — | Property matters |
| Valuer | Not appointed | — | May be required for PPE impairment |

---

## 8. Related Parties

| # | Related Party | Relationship | Nature of Transactions | Balance at FYE |
|---|---|---|---|---|
| 1 | {{related_parties.holding_company.name}} | {{related_parties.holding_company.relationship}} | {{related_parties.holding_company.nature}} | Due to: {{related_parties.holding_company.balance_due_to\|rm}} |
| 2 | {{related_parties.related_company.name}} | {{related_parties.related_company.relationship}} | {{related_parties.related_company.nature}} | Due from: {{related_parties.related_company.balance_due_from\|rm}} |
| 3 | {{related_parties.director.name}} | {{related_parties.director.relationship}} | {{related_parties.director.nature}} | Due from: {{related_parties.director.balance_due_from\|rm}} |

---

## 9. Key Agreements and Contracts

| # | Document | Parties | Date | Key Terms | Status |
|---|---|---|---|---|---|
| 1 | Sale and Purchase Agreement (Property) | {{company.name}} / [Vendor] | [Date of SPA] | Purchase of property at {{sofp.non_current_assets.ppe_property_cost\|rm}} | To obtain copy |
| 2 | Motor vehicle purchase agreement | {{company.name}} / [Dealer] | [Date] | Toyota Alphard at {{sofp.non_current_assets.ppe_motor_vehicle_cost\|rm}} | To obtain copy |
| 3 | Intercompany loan agreement | {{company.name}} / {{related_parties.related_company.name}} | [Date] | Advance of {{sofp.current_assets.amount_due_from_related_company\|rm}} | To obtain — may not exist |
| 4 | Funding agreement | {{company.name}} / {{related_parties.holding_company.name}} | [Date] | Funding of {{sofp.non_current_liabilities.amount_due_to_holding_company\|rm}} | To obtain — may not exist |

---

## 10. Regulatory Filings

| Filing | Due Date | Status | Remarks |
|---|---|---|---|
| Annual return (SSM) | Within 30 days of AGM | [ ] Filed / [ ] Pending | Verify with {{company.company_secretary}} |
| Financial statements filing (SSM) | Within 6 months of FYE | [ ] Filed / [ ] Pending | Deadline: November 2025 |
| Tax return (Form C) | Within 7 months of FYE | [ ] Filed / [ ] Pending | Deadline: December 2025 |
| Tax estimate (CP204) | 30 days before start of basis period | [ ] Filed / [ ] Pending | Verify with {{company.tax_agent}} |
| EPF monthly contributions | 15th of following month | [ ] Current / [ ] Arrears | Verify compliance |
| SOCSO/EIS monthly contributions | 15th of following month | [ ] Current / [ ] Arrears | Verify compliance |

---

## 11. Documents Retained in Permanent File

| # | Document | Obtained | Date |
|---|---|---|---|
| 1 | SSM Company Profile / Form 9 | [ ] | |
| 2 | Constitution / M&A | [ ] | |
| 3 | Business Registration Certificate | [ ] | |
| 4 | Sale and Purchase Agreement (Property) | [ ] | |
| 5 | Land Title / Strata Title | [ ] | |
| 6 | Motor Vehicle Registration (JPJ) | [ ] | |
| 7 | SSM Charge Search | [ ] | |
| 8 | Intercompany Agreements | [ ] | |
| 9 | Board Resolutions (director advance, etc.) | [ ] | |
| 10 | Tax Correspondence | [ ] | |
| 11 | Bank Mandate | [ ] | |
| 12 | Insurance Policies | [ ] | |

---

## 12. Conclusion

The permanent file has been established for {{company.name}} in connection with the first statutory audit for the period ended {{company.financial_year_end}}. Key information regarding the entity's incorporation, ownership structure, directors, principal activities, related parties, and key agreements has been documented.

Outstanding items for the permanent file are tracked in the PBC Checklist (H1).

| | |
|---|---|
| **Prepared by** | [Signature / Date] |
| **Reviewed by** | [Signature / Date] |
