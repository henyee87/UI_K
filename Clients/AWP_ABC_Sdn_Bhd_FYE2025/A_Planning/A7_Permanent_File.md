# A7 - Permanent File

| Field | Detail |
|-------|--------|
| **Client** | {{company.name}} |
| **Year End** | {{company.financial_year_end}} |
| **Prepared by** | {{audit.preparer}} |
| **Date** | {{current_date}} |
| **Reviewed by** | {{audit.reviewer}} |
| **Review Date** | |

---

## 1. Objective

To maintain a permanent file of information of continuing significance to the audit of {{company.name}}, including constitutional documents, key agreements, and statutory information that will be referenced across multiple audit periods.

## 2. Company Information

### 2.1 Corporate Details

| Field | Detail |
|-------|--------|
| **Company name** | {{company.name}} |
| **Registration number** | {{company.registration_number}} |
| **Date of incorporation** | {{company.date_of_incorporation}} |
| **Registered address** | {{company.registered_address}} |
| **Business address** | {{company.business_address}} |
| **Nature of business** | {{company.nature_of_business}} |
| **Financial year end** | {{company.financial_year_end}} |
| **First financial period** | {{company.period_description}} |
| **Reporting framework** | {{company.reporting_framework}} |
| **Functional currency** | {{company.functional_currency}} |
| **Tax ID** | {{company.tax_id}} |

### 2.2 Statutory Service Providers

| Service | Provider |
|---------|----------|
| **External auditor** | {{company.external_auditor}} |
| **Company secretary** | {{company.company_secretary}} |
| **External accountant** | {{company.accountant}} |
| **Banker** | {{company.banker}} |
| **Bank account number** | {{company.bank_account_number}} |

## 3. Directors

| # | Name | IC Number | Designation | Date Appointed | Nationality |
|---|------|-----------|-------------|---------------|-------------|
| 1 | Tan Leng Zai | [IC NUMBER - TO BE CONFIRMED] | Director | [DATE - TO BE CONFIRMED] | Malaysian |

### Directors' Other Directorships (to be confirmed via SSM search)

| Director | Other Companies | Nature |
|----------|----------------|--------|
| Tan Leng Zai | [TO BE CONFIRMED VIA SSM SEARCH] | [TO BE CONFIRMED] |

## 4. Shareholders

| # | Name | Type | Number of Shares | Percentage |
|---|------|------|-----------------|------------|
| 1 | ABC Holding Co., Ltd | Holding company | [TO BE CONFIRMED] | [TO BE CONFIRMED] |
| 2 | Long Xiongying | Individual | [TO BE CONFIRMED] | [TO BE CONFIRMED] |

### Shareholding Structure

```
ABC Holding Co., Ltd ──[%]──► ABC Sdn. Bhd.
Long Xiongying ─────[%]──► ABC Sdn. Bhd.
```

**Ultimate beneficial owner:** [TO BE CONFIRMED]

## 5. Constitutional Documents

### 5.1 Documents to Obtain/Verify

| # | Document | Status | Date Obtained | Location |
|---|----------|--------|---------------|----------|
| 1 | Certificate of Incorporation (Section 14) | [ ] To obtain | | |
| 2 | Constitution (Memorandum & Articles) | [ ] To obtain | | |
| 3 | Form 24 (Return of Allotment of Shares) | [ ] To obtain | | |
| 4 | Form 49 (Notification of Director) | [ ] To obtain | | |
| 5 | Business registration certificate | [ ] To obtain | | |
| 6 | SSM Company Profile | [ ] To obtain | | |
| 7 | Board resolutions — appointment of auditor | [ ] To obtain | | |
| 8 | Board resolutions — opening of bank account | [ ] To obtain | | |
| 9 | Tax registration letter (LHDN) | [ ] To obtain | | |
| 10 | EPF registration | [ ] To obtain | | |
| 11 | SOCSO/EIS registration | [ ] To obtain | | |

### 5.2 Key Provisions from Constitution

| Provision | Detail |
|-----------|--------|
| Authorised share capital | [TO BE CONFIRMED] |
| Restrictions on share transfer | [TO BE CONFIRMED] |
| Directors' powers | [TO BE CONFIRMED] |
| Borrowing powers | [TO BE CONFIRMED] |
| Dividend provisions | [TO BE CONFIRMED] |
| Quorum for meetings | [TO BE CONFIRMED] |

## 6. Key Agreements and Contracts

### 6.1 Property — No. 1, Jalan Eko Botani 2/12

| Document | Detail | Status |
|----------|--------|--------|
| **Sale and Purchase Agreement (SPA)** | Double storey cluster house, Taman Eko Botani, 79100 Iskandar Puteri, Johor | [ ] To obtain copy |
| **Purchase date** | 22 July 2024 | Per GL |
| **Purchase price** | Land: {{sofp.ppe_property_land_cost|rm}}, Building: {{sofp.ppe_property_building_cost|rm}} | Per working papers |
| **Total cost (incl. fees)** | {{sofp.ppe_property_cost|rm}} | Per TB |
| **Title** | [INDIVIDUAL/STRATA/MASTER — TO BE CONFIRMED] | [ ] Title search required |
| **Encumbrances** | [TO BE CONFIRMED] | |
| **Land office** | [TO BE CONFIRMED — Johor land office] | |

### 6.2 Motor Vehicle

| Document | Detail | Status |
|----------|--------|--------|
| **Vehicle** | Toyota Alphard, Registration VG7733 | Per GL |
| **Purchase date** | 16 June 2024 | Per working papers |
| **Total cost** | {{sofp.ppe_mv_cost|rm}} | Per TB |
| **JPJ registration** | [ ] To verify — confirm registered to {{company.name}} | |
| **Insurance** | [ ] To obtain copy of policy | |
| **Road tax** | Included in expenses — {{soci.expenses_detail.road_tax_insurance|rm}} | |

### 6.3 Related Party Agreements

| Agreement | Parties | Status |
|-----------|---------|--------|
| **Intercompany funding agreement** | {{company.name}} and {{related_parties.holding_company.name}} | [ ] To obtain — if formalised |
| **Intercompany loan agreement** | {{company.name}} and {{related_parties.related_company.name}} | [ ] To obtain — if formalised |
| **Director's advance agreement** | {{company.name}} and {{related_parties.director.name}} | [ ] To obtain — if formalised |

**Note:** If no formal agreements exist, this must be flagged as a control deficiency (B4) and addressed in the management letter.

### 6.4 Service Agreements

| Agreement | Provider | Amount | Status |
|-----------|----------|--------|--------|
| Accounting services | {{company.accountant}} | [TO BE CONFIRMED] | [ ] To obtain |
| Secretarial services | {{company.company_secretary}} | {{soci.expenses_detail.secretarial_fee|rm}} (current period) | [ ] To obtain |
| Property management | Perbadanan Pengurusan Presint 1 Eko Botanic | {{soci.expenses_detail.maintenance_sinking_fund|rm}} (current period) | [ ] To obtain |
| Advisory services | Elegant Management | {{deposits_detail}} ref deposit | [ ] To obtain |

### 6.5 Tenancy / Rental Agreements

| Agreement | Detail | Status |
|-----------|--------|--------|
| Hostel rental | {{soci.expenses_detail.hostel_rental|rm}} incurred during period | [ ] To obtain — verify nature and arm's length |
| Motor vehicle rental | {{soci.expenses_detail.rental_motor_vehicle|rm}} incurred during period | [ ] To obtain — verify nature (company already owns MV) |
| Nusa Height Apartment (deposit) | Security deposit held | [ ] To obtain — verify purpose |

## 7. Tax Information

| Item | Detail |
|------|--------|
| **Tax reference number** | {{company.tax_id}} |
| **Tax filing status** | First financial period — first tax return due |
| **Tax computation** | Loss position — estimated tax loss of {{soci.loss_before_tax|rm}} |
| **Capital allowances** | Available on building (IBA) and motor vehicle (CA) |
| **Withholding tax** | Consider if applicable to cross-border payments to holding company |
| **Transfer pricing** | Related party transactions with foreign holding company — TP documentation may be required |
| **SST registration** | [ ] To confirm — unlikely given no revenue |

## 8. Banking Information

| Bank | Account Type | Account Number | Signatories |
|------|-------------|---------------|-------------|
| {{company.banker}} | Current account | {{company.bank_account_number}} | [TO BE CONFIRMED] |

**Facilities:** [TO BE CONFIRMED via bank confirmation]

## 9. Insurance Coverage

| Type | Provider | Policy Number | Coverage Period | Status |
|------|----------|---------------|----------------|--------|
| Motor insurance | [TO BE CONFIRMED] | [TO BE CONFIRMED] | [TO BE CONFIRMED] | [ ] To obtain |
| Property insurance | [TO BE CONFIRMED] | [TO BE CONFIRMED] | [TO BE CONFIRMED] | [ ] Assess if obtained |
| Professional indemnity | [TO BE CONFIRMED] | [TO BE CONFIRMED] | [TO BE CONFIRMED] | [ ] Assess if applicable |

**Note:** Verify whether property at {{sofp.ppe_property_nbv|rm}} is adequately insured. Absence of property insurance may be a going concern or control deficiency matter.

## 10. Employees and Payroll

| # | Name | Designation | Basic Salary |
|---|------|------------|-------------|
| 1 | Lai Lian Yee | Package | RM 3,000 |
| 2 | Tan Kai Xiang | Host | RM 3,216 |
| 3 | Mohd Azid Bin Sanif | Host | RM 2,475 |
| 4 | Eap Chen Yang | Package | RM 1,653 |
| 5 | Lim Suit Wan | Package | RM 1,699 |
| 6 | Au Suet Yin | Order Assistant | RM 1,697 |
| 7 | Etty Susanty | Package | RM 738 |
| 8 | Ng Choon Yeng | Package | RM 711 |
| 9 | Lim Siew Lan | Package | RM 1,289 |
| 10 | Lim May Chiau | [TO BE CONFIRMED] | [TO BE CONFIRMED] |

**Total employees:** {{payroll.total_employees}}

**Statutory compliance:**

| Requirement | Registration | Status |
|-------------|-------------|--------|
| EPF | [ ] To confirm | |
| SOCSO | [ ] To confirm | |
| EIS | [ ] To confirm | |
| PCB (monthly tax deduction) | [ ] To confirm | |

## 11. Significant Accounting Policies (First-Time Adoption)

| Policy | Basis | MPERS Section |
|--------|-------|---------------|
| **PPE — Land** | Cost model, no depreciation (freehold assumed) | Section 17 |
| **PPE — Building** | Cost model, straight line, 2% (50-year useful life) | Section 17 |
| **PPE — Motor vehicle** | Cost model, reducing balance, 20% | Section 17 |
| **Financial instruments** | Amortised cost for receivables and payables | Section 11 |
| **Employee benefits** | Short-term — recognised when obligation arises | Section 28 |
| **Revenue** | Not applicable currently | Section 23 |
| **Foreign currency** | Functional currency: MYR | Section 30 |
| **Income tax** | Current tax only (no deferred tax recognised) | Section 29 |

## 12. Permanent File Checklist

| # | Document | Obtained | Filed |
|---|----------|----------|-------|
| 1 | Certificate of Incorporation | [ ] | [ ] |
| 2 | Constitution / M&A | [ ] | [ ] |
| 3 | SSM Company Profile | [ ] | [ ] |
| 4 | Form 24 | [ ] | [ ] |
| 5 | Form 49 | [ ] | [ ] |
| 6 | SPA — Property | [ ] | [ ] |
| 7 | Title search — Property | [ ] | [ ] |
| 8 | Vehicle registration (JPJ) | [ ] | [ ] |
| 9 | Vehicle insurance policy | [ ] | [ ] |
| 10 | Bank mandate / account opening | [ ] | [ ] |
| 11 | Tax registration letter | [ ] | [ ] |
| 12 | EPF registration | [ ] | [ ] |
| 13 | SOCSO/EIS registration | [ ] | [ ] |
| 14 | Intercompany agreements (if any) | [ ] | [ ] |
| 15 | Service agreements | [ ] | [ ] |
| 16 | Board resolutions (key) | [ ] | [ ] |

---

**Cross-references:**
- A1 — Engagement Letter
- A3 — Entity Understanding
- C1 — PPE Working Paper
- C5 — Related Party Receivables
- D5 — Amount Due to Holding Company
- H1 — PBC Checklist

**Status:** [ ] Draft | [ ] Reviewed | [ ] Approved
