# A3 — Understanding of Entity and Its Environment

| | |
|---|---|
| **Client** | {{company.name}} |
| **Year End** | {{company.financial_year_end}} |
| **Subject** | Understanding of Entity & Environment (ISA 315) |
| **W/P Ref** | A3 |
| **Prepared By** | [Preparer] |
| **Date** | 2026-03-15 |
| **Reviewed By** | [Reviewer] |

---

## 1. Nature of the Entity

### 1.1 General Information

| Attribute | Detail |
|---|---|
| **Legal Name** | {{company.name}} |
| **Registration No.** | {{company.registration_no}} |
| **Date of Incorporation** | {{company.date_of_incorporation}} |
| **Legal Form** | Private company limited by shares (Sdn. Bhd.) |
| **Registered Address** | {{company.registered_address}} |
| **Business Address** | {{company.business_address}} |
| **Principal Activities** | {{company.nature_of_business}} |
| **Reporting Framework** | {{company.reporting_framework}} |
| **First Year of Operation** | Yes — period from {{company.date_of_incorporation}} to {{company.financial_year_end}} |

### 1.2 Ownership Structure

```
ABC Holding Co, Ltd (Foreign)
        |
        | 100% ({{shareholders.shareholder_1.shares}} ordinary shares of RM1 each)
        |
    {{company.name}}
```

| Shareholder | Type | Shares | % | Amount (RM) |
|---|---|---|---|---|
| {{shareholders.shareholder_1.name}} | {{shareholders.shareholder_1.type}} | {{shareholders.shareholder_1.shares}} | {{shareholders.shareholder_1.percentage}}% | {{shareholders.shareholder_1.amount}} |

**Key observations:**
- The company is wholly owned by a foreign holding company
- Single director: {{directors.director_1.name}}
- Small paid-up capital of {{sofp.equity.share_capital|rm}} relative to total assets of {{sofp.total_assets|rm}}
- The entity is funded almost entirely by the holding company (amount due: {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}})

### 1.3 Related Companies

| Entity | Relationship | Key Balance |
|---|---|---|
| {{related_parties.holding_company.name}} | {{related_parties.holding_company.relationship}} | Amount due to: {{related_parties.holding_company.balance_due_to|rm}} |
| {{related_parties.related_company.name}} | {{related_parties.related_company.relationship}} | Amount due from: {{related_parties.related_company.balance_due_from|rm}} |
| {{related_parties.director.name}} | {{related_parties.director.relationship}} | Amount due from: {{related_parties.director.balance_due_from|rm}} |

---

## 2. Business Model

### 2.1 Principal Activities

{{company.name}} operates as a **property investment and holding company**. During the period under review, the company:

1. **Acquired property** — A double-storey cluster house at {{company.business_address}} for a total cost of {{sofp.non_current_assets.ppe_property_cost|rm}} (land: {{sofp.non_current_assets.ppe_land_cost|rm}}, building: {{sofp.non_current_assets.ppe_building_cost|rm}})
2. **Acquired motor vehicle** — Toyota Alphard at a cost of {{sofp.non_current_assets.ppe_motor_vehicle_cost|rm}}
3. **Advanced funds** to related company {{sofp.current_assets.amount_due_from_related_company_name}} totalling {{sofp.current_assets.amount_due_from_related_company|rm}}
4. **Generated no trading revenue** — only interest income of {{soci.other_income.interest_income|rm}}
5. **Received funding** from holding company of {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}}

### 2.2 Revenue Streams

| Revenue Type | Current Period | Remarks |
|---|---|---|
| Rental income | Nil | No rental revenue generated from property |
| Interest income | {{soci.other_income.interest_income|rm}} | Bank interest |
| Other revenue | Nil | — |
| **Total** | {{soci.other_income.total_other_income|rm}} | |

**Audit implication:** The company generates no operating revenue and is entirely dependent on holding company funding. This raises going concern considerations (refer F1).

### 2.3 Cost Structure

Total administrative expenses for the period: {{soci.administrative_expenses.total_administrative_expenses|rm}}

Key expense categories:
- Depreciation: {{soci.administrative_expenses.depreciation|rm}}
- Secretarial fee: {{soci.administrative_expenses.secretarial_fee|rm}}
- Agent fee: {{soci.administrative_expenses.agent_fee|rm}}
- Road tax and insurance: {{soci.administrative_expenses.road_tax_and_insurance|rm}}
- Hostel rental: {{soci.administrative_expenses.hostel_rental|rm}}

---

## 3. Industry and Economic Environment

### 3.1 Industry — Property Investment (Malaysia)

| Factor | Assessment |
|---|---|
| **Market conditions** | Malaysian property market has experienced moderated growth; Johor region has mixed demand for residential properties |
| **Regulatory environment** | Subject to Real Property Gains Tax (RPGT), stamp duty, local council regulations |
| **Property type** | Residential — double-storey cluster house in Taman Eko Botani, Johor |
| **Rental market** | To assess whether the property is intended for rental or capital appreciation |
| **Impairment risk** | Need to assess whether property carrying value of {{sofp.non_current_assets.ppe_property_nbv|rm}} is supported by market value |

### 3.2 Macroeconomic Factors

| Factor | Relevance |
|---|---|
| Interest rates | Impact on property values and borrowing costs |
| Currency risk | Holding company is foreign — potential forex exposure on intercompany balances |
| Property price trends | Johor residential market — assess impact on property valuation |

---

## 4. Regulatory Environment

### 4.1 Applicable Laws and Regulations

| Regulation | Relevance | Compliance Status |
|---|---|---|
| **Companies Act 2016** | Statutory audit, filing, director duties, S228 (loans to directors) | S228 concern — director advance of {{sofp.current_assets.amount_due_from_director|rm}} |
| **{{company.reporting_framework}}** | Financial reporting framework | Adopted from inception |
| **Income Tax Act 1967** | Corporate tax obligations | Loss-making — no tax payable |
| **EPF Act 1991** | Employee provident fund contributions | {{payroll.number_of_employees}} employees — compliance to verify |
| **SOCSO Act 1969** | Social security contributions | Compliance to verify |
| **EIS Act 2017** | Employment insurance | Compliance to verify |
| **SSM Filing** | Annual return, financial statements filing | To confirm filing status |
| **Stamp Act 1949** | Stamp duty on property acquisition and agreements | To verify adequate stamping |
| **Real Property Gains Tax Act 1976** | Applicable on property disposal | No disposal during the period |

### 4.2 S228 Companies Act 2016 — Loans to Directors

**Issue identified:** The company has an amount due from director ({{related_parties.director.name}}) of {{sofp.current_assets.amount_due_from_director|rm}}.

Under S228 of the Companies Act 2016, a company shall not make a loan to a director or enter into a guarantee or provide security in connection with a loan made to a director unless:
- It is approved by a resolution of members; or
- It falls within permitted exceptions.

**Required:** Obtain board resolution and/or members' resolution approving the advance. If no resolution exists, this is a **compliance breach** to be reported. Refer C7.

---

## 5. Accounting Policies

### 5.1 Significant Accounting Policies (MPERS)

| Area | Policy | Assessment |
|---|---|---|
| **Basis of preparation** | Historical cost, MPERS | Appropriate for private entity |
| **Revenue recognition** | MPERS Section 23 — recognised when earned | Only interest income; no revenue recognition complexity |
| **PPE** | Cost model, depreciation per rates below | Appropriate |
| **Depreciation — Building** | {{ppe_schedule.building.depr_rate}}% straight-line | Consistent with MPERS; useful life ~50 years |
| **Depreciation — Motor Vehicle** | {{ppe_schedule.motor_vehicle.depr_rate}}% straight-line | Consistent with MPERS; useful life 5 years |
| **Land** | Not depreciated (freehold assumed) | Appropriate if freehold; verify land title |
| **Related party balances** | Classified as current/non-current based on expected settlement | Amount due to holding co classified as non-current — assess appropriateness |
| **Financial instruments** | MPERS Section 11/12 — basic instruments at amortised cost | Intercompany balances — assess whether interest-free loans require fair value adjustment |
| **Foreign currency** | MPERS Section 30 | Holding company is foreign — assess any forex transactions |

### 5.2 Critical Accounting Judgements and Estimates

| Area | Judgement/Estimate | Risk Level | W/P Ref |
|---|---|---|---|
| Going concern | Assessment of ability to continue as going concern despite negative equity | High | F1 |
| PPE useful life | Estimated useful life and depreciation rates | Medium | C1 |
| Impairment of PPE | Assessment of impairment indicators | Medium | C1 |
| Recoverability of related party receivable | Assessment of ability to recover {{sofp.current_assets.amount_due_from_related_company|rm}} from {{sofp.current_assets.amount_due_from_related_company_name}} | High | C8 |
| Classification of holding company balance | Current vs non-current classification of {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} | Medium | D10 |

---

## 6. Governance and Internal Control

### 6.1 Those Charged with Governance

| Role | Person | Remarks |
|---|---|---|
| Director | {{directors.director_1.name}} | Sole director |
| Company Secretary | {{company.company_secretary}} | External firm |
| Accounting | {{company.accounting_firm}} | External firm |
| Tax Agent | {{company.tax_agent}} | External firm |

### 6.2 Internal Control Environment

| Component | Assessment |
|---|---|
| Control environment | **Limited** — single director, no formal board, small entity |
| Risk assessment process | **Minimal** — no formal risk management |
| Information system | Outsourced to {{company.accounting_firm}} |
| Control activities | **Limited** — no segregation of duties, no formal approval processes beyond director |
| Monitoring | **Minimal** — no internal audit function |

**Audit approach implication:** Due to limited internal controls, a **fully substantive audit approach** will be adopted. No reliance will be placed on internal controls. Refer A5.

---

## 7. Summary of Significant Matters

| # | Matter | Impact | Action Required | W/P Ref |
|---|---|---|---|---|
| 1 | Negative equity — going concern risk | High | Obtain letter of financial support; assess going concern | F1 |
| 2 | Foreign holding company as sole shareholder | Medium | Understand group structure; identify ultimate beneficial owner | A3, C8 |
| 3 | Large intercompany balances relative to equity | High | Obtain confirmations; assess recoverability; review terms | C8, D10 |
| 4 | Director advance — S228 concern | Medium | Obtain resolutions; assess compliance | C7 |
| 5 | No operating revenue | High | Assess business purpose and plans; going concern impact | F1 |
| 6 | First year audit — no prior audit comfort | Medium | Extended procedures on opening balances (all nil) | All sections |
| 7 | Payroll compliance — some employees without statutory contributions | Medium | Verify EPF/SOCSO/EIS compliance | E4 |
| 8 | Difference in related company account reconciliation | Medium | Investigate difference of RM 8,100 between schedules | C8 |

---

## 8. Conclusion

The understanding of {{company.name}} and its environment has been obtained in accordance with ISA 315. The entity is a newly incorporated property investment and holding company with limited operations, no revenue, and significant reliance on its foreign holding company for funding.

The key risks identified are going concern (negative equity), significant related party transactions and balances, PPE valuation, and director advance compliance. These risks have been assessed and are addressed in the risk assessment (A4) and audit strategy (A5).

| | |
|---|---|
| **Prepared by** | [Signature / Date] |
| **Reviewed by** | [Signature / Date] |
