# G7 — Supplementary Information

| Field | Detail |
|-------|--------|
| **Client** | {{company.name}} |
| **FYE** | {{company.financial_year_end}} |
| **Subject** | Supplementary Information — Detailed Statement of Comprehensive Income and Tax Computation Reconciliation |
| **Prepared by** | [Preparer] |
| **Date** | [Date] |
| **Reviewed by** | [Reviewer] |
| **Date** | [Date] |
| **WP Ref** | G7 |

---

## {{company.name}}
### (Incorporated in Malaysia)

## SUPPLEMENTARY INFORMATION — DETAILED STATEMENT OF COMPREHENSIVE INCOME
### FOR THE FINANCIAL PERIOD FROM 20 DECEMBER 2023 TO 31 MAY 2025

*(This supplementary information has been prepared for management purposes and does not form part of the audited financial statements.)*

---

### DETAILED STATEMENT OF COMPREHENSIVE INCOME

| | Note | Period from 20.12.2023 to 31.05.2025 |
|---|:---:|---:|
| | | **RM** |
| **REVENUE** | | {{soci.revenue|nil}} |
| | | |
| **OTHER INCOME** | | |
| Interest income | | {{soci.other_income.interest_income|rm}} |
| **Total other income** | | **{{soci.other_income.total_other_income|rm}}** |
| | | |
| **LESS: ADMINISTRATIVE EXPENSES** | | |
| | | |
| *Staff costs:* | | |
| Salaries and wages | | {{payroll.total_gross|rm}} |
| EPF — employer's contribution | | {{payroll.total_epf_employer|rm}} |
| SOCSO — employer's contribution | | {{payroll.total_socso_employer|rm}} |
| EIS — employer's contribution | | {{payroll.total_eis_employer|rm}} |
| **Total staff costs** | | **{{total_staff_costs|rm}}** |
| | | |
| *Property-related expenses:* | | |
| Quit rent and assessment | | {{soci.administrative_expenses.quit_rent_and_assessment|rm}} |
| Maintenance and sinking fund | | {{soci.administrative_expenses.maintenance_and_sinking_fund|rm}} |
| Water and electricity | | {{soci.administrative_expenses.water_and_electricity|rm}} |
| **Total property-related expenses** | | **{{total_property_expenses|rm}}** |
| | | |
| *Motor vehicle expenses:* | | |
| Rental of motor vehicle | | {{soci.administrative_expenses.rental_of_motor_vehicle|rm}} |
| Road tax and insurance | | {{soci.administrative_expenses.road_tax_and_insurance|rm}} |
| Upkeep of motor vehicle | | {{soci.administrative_expenses.upkeep_of_motor_vehicle|rm}} |
| **Total motor vehicle expenses** | | **{{total_mv_expenses|rm}}** |
| | | |
| *Professional fees:* | | |
| Agent fee | | {{soci.administrative_expenses.agent_fee|rm}} |
| Legal and professional fees | | {{soci.administrative_expenses.legal_and_professional_fees|rm}} |
| Secretarial fee | | {{soci.administrative_expenses.secretarial_fee|rm}} |
| Tax fee | | {{soci.administrative_expenses.tax_fee|rm}} |
| Design fee | | {{soci.administrative_expenses.design_fee|rm}} |
| Audit fee | | {{audit_fee|rm}} |
| Accounting fee | | {{accounting_fee|rm}} |
| **Total professional fees** | | **{{total_professional_fees|rm}}** |
| | | |
| *Other expenses:* | | |
| Bank charges | | {{soci.administrative_expenses.bank_charges|rm}} |
| Depreciation of property, plant and equipment | | {{soci.administrative_expenses.depreciation|rm}} |
| General expenses | | {{soci.administrative_expenses.general_expenses|rm}} |
| Hostel rental | | {{soci.administrative_expenses.hostel_rental|rm}} |
| Penalty charges | | {{soci.administrative_expenses.penalty_charges|rm}} |
| Subscription fee | | {{soci.administrative_expenses.subscription_fee|rm}} |
| Telephone and internet | | {{soci.administrative_expenses.telephone_and_internet|rm}} |
| **Total other expenses** | | **{{total_other_expenses|rm}}** |
| | | |
| **TOTAL ADMINISTRATIVE EXPENSES** | | **{{soci.administrative_expenses.total_administrative_expenses|bracket}}** |
| | | |
| **LOSS BEFORE TAX** | | **{{soci.loss_before_tax|rm}}** |
| | | |
| Tax expense | | {{soci.tax_expense|nil}} |
| | | |
| **LOSS FOR THE FINANCIAL PERIOD** | | **{{soci.loss_for_the_period|rm}}** |

---

### TAX COMPUTATION RECONCILIATION

#### Computation of Tax Payable

| | RM |
|---|---:|
| Loss before tax per financial statements | {{soci.loss_before_tax|rm}} |
| | |
| **Add: Non-deductible expenses** | |
| Depreciation of property, plant and equipment | {{soci.administrative_expenses.depreciation|rm}} |
| Penalty charges | {{soci.administrative_expenses.penalty_charges|rm}} |
| Entertainment (non-allowable portion) | {{entertainment_non_allowable|rm}} |
| Other non-deductible expenses | {{other_non_deductible|rm}} |
| **Total non-deductible** | **{{total_non_deductible|rm}}** |
| | |
| **Less: Non-taxable income** | |
| *Nil* | - |
| | |
| **Adjusted loss** | **{{adjusted_loss|rm}}** |
| | |
| **Less: Capital allowances** | |
| Building — annual allowance (2%) | {{tax.estimated_capital_allowance.building_aa|rm}} |
| Motor vehicle — initial allowance (20%) | {{tax.estimated_capital_allowance.motor_vehicle_ia|rm}} |
| Motor vehicle — annual allowance (20%) | {{tax.estimated_capital_allowance.motor_vehicle_aa|rm}} |
| **Total capital allowances** | **{{tax.estimated_capital_allowance.total_ca|rm}}** |
| | |
| *Capital allowances restricted to nil (no business income)* | |
| | |
| **Tax loss for the period** | **{{tax_loss_for_period|rm}}** |
| | |
| Tax payable at 24% | {{soci.tax_expense|nil}} |

#### Deferred Tax Analysis

| | RM |
|---|---:|
| **Deferred tax assets (unrecognised):** | |
| Unused tax losses x 24% | {{dta_unused_losses|rm}} |
| Unabsorbed capital allowances x 24% | {{dta_unabsorbed_ca|rm}} |
| **Total potential deferred tax asset** | **{{total_potential_dta|rm}}** |
| | |
| **Deferred tax liabilities:** | |
| Excess of capital allowance over depreciation | {{dtl_excess_ca|rm}} |
| | |
| **Net deferred tax asset (unrecognised)** | **{{net_dta_unrecognised|rm}}** |

*Note: Deferred tax asset has not been recognised as it is not probable that sufficient future taxable profits will be available to utilise the tax losses and unabsorbed capital allowances. This assessment should be revisited if the Company commences generating rental income or other taxable revenue.*

---

### ANALYSIS OF ADMINISTRATIVE EXPENSES BY CATEGORY

| Category | RM | % of Total |
|---|---:|---:|
| Staff costs | {{total_staff_costs|rm}} | {{staff_costs_pct}}% |
| Depreciation | {{soci.administrative_expenses.depreciation|rm}} | {{depreciation_pct}}% |
| Professional fees | {{total_professional_fees|rm}} | {{professional_fees_pct}}% |
| Property-related expenses | {{total_property_expenses|rm}} | {{property_expenses_pct}}% |
| Motor vehicle expenses | {{total_mv_expenses|rm}} | {{mv_expenses_pct}}% |
| Other expenses | {{total_other_expenses|rm}} | {{other_expenses_pct}}% |
| **Total** | **{{soci.administrative_expenses.total_administrative_expenses|rm}}** | **100%** |

---

### EMPLOYEE INFORMATION

| | Period from 20.12.2023 to 31.05.2025 |
|---|---:|
| Number of employees at end of period | {{payroll.number_of_employees}} |
| Total staff costs (RM) | {{total_staff_costs|rm}} |

---

## AUDIT NOTES

| Item | Comment |
|------|---------|
| Supplementary information | This schedule is for management purposes and does not form part of the statutory audited financial statements. May be included as supplementary information in the audit report per Practice Note 11 (Revised) of the MIA By-Laws. |
| Staff costs reconciliation | Total staff costs variable ({{total_staff_costs}}) needs to be computed: gross pay + employer EPF + employer SOCSO + employer EIS. Add to master_data.json. |
| Tax computation | Estimated only — final tax computation subject to review by {{company.tax_agent}}. Capital allowances to be verified against tax schedules. |
| Non-deductible items | Penalty charges ({{soci.administrative_expenses.penalty_charges|rm}}) are non-deductible. Review other items for deductibility. |
| Audit/accounting fee accruals | Per accruals schedule: audit fee {{other_creditors_accruals.accruals.audit_fee|rm}}, accounting fee {{other_creditors_accruals.accruals.accounting_fee|rm}}. Variables {{audit_fee}} and {{accounting_fee}} to be added to master_data.json. |
| Additional variables needed | Several computed variables need to be added to master_data.json: total_staff_costs, total_property_expenses, total_mv_expenses, total_professional_fees, total_other_expenses, expense category percentages, tax computation fields, DTA/DTL fields. |
| Payroll compliance | {{payroll.number_of_employees}} employees noted — some without EPF/SOCSO contributions. Potential compliance issue to investigate. |
