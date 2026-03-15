# G3 — Statement of Comprehensive Income

| Field | Detail |
|-------|--------|
| **Client** | {{company.name}} |
| **FYE** | {{company.financial_year_end}} |
| **Subject** | Statement of Comprehensive Income for the financial period from {{company.date_of_incorporation}} to {{company.financial_year_end}} |
| **Prepared by** | [Preparer] |
| **Date** | [Date] |
| **Reviewed by** | [Reviewer] |
| **Date** | [Date] |
| **WP Ref** | G3 |

---

## {{company.name}}
### (Incorporated in Malaysia)

## STATEMENT OF COMPREHENSIVE INCOME
### FOR THE FINANCIAL PERIOD FROM 20 DECEMBER 2023 TO 31 MAY 2025

*(The accompanying notes form an integral part of the financial statements)*

| | Note | Period from 20.12.2023 to 31.05.2025 |
|---|:---:|---:|
| | | **RM** |
| **Revenue** | | {{soci.revenue|nil}} |
| | | |
| **Other income** | | |
| Interest income | | {{soci.other_income.interest_income|rm}} |
| | | |
| **Total other income** | | **{{soci.other_income.total_other_income|rm}}** |
| | | |
| **Administrative expenses** | | |
| Agent fee | | {{soci.administrative_expenses.agent_fee|bracket}} |
| Bank charges | | {{soci.administrative_expenses.bank_charges|bracket}} |
| Depreciation of property, plant and equipment | 4 | {{soci.administrative_expenses.depreciation|bracket}} |
| Design fee | | {{soci.administrative_expenses.design_fee|bracket}} |
| General expenses | | {{soci.administrative_expenses.general_expenses|bracket}} |
| Hostel rental | | {{soci.administrative_expenses.hostel_rental|bracket}} |
| Legal and professional fees | | {{soci.administrative_expenses.legal_and_professional_fees|bracket}} |
| Maintenance and sinking fund | | {{soci.administrative_expenses.maintenance_and_sinking_fund|bracket}} |
| Penalty charges | | {{soci.administrative_expenses.penalty_charges|bracket}} |
| Quit rent and assessment | | {{soci.administrative_expenses.quit_rent_and_assessment|bracket}} |
| Rental of motor vehicle | | {{soci.administrative_expenses.rental_of_motor_vehicle|bracket}} |
| Road tax and insurance | | {{soci.administrative_expenses.road_tax_and_insurance|bracket}} |
| Secretarial fee | | {{soci.administrative_expenses.secretarial_fee|bracket}} |
| Subscription fee | | {{soci.administrative_expenses.subscription_fee|bracket}} |
| Telephone and internet | | {{soci.administrative_expenses.telephone_and_internet|bracket}} |
| Tax fee | | {{soci.administrative_expenses.tax_fee|bracket}} |
| Upkeep of motor vehicle | | {{soci.administrative_expenses.upkeep_of_motor_vehicle|bracket}} |
| Water and electricity | | {{soci.administrative_expenses.water_and_electricity|bracket}} |
| | | |
| **Total administrative expenses** | | **{{soci.administrative_expenses.total_administrative_expenses|bracket}}** |
| | | |
| **Loss before tax** | 14 | **{{soci.loss_before_tax|rm}}** |
| | | |
| Tax expense | 14 | {{soci.tax_expense|nil}} |
| | | |
| **Loss for the financial period / Total comprehensive loss for the financial period** | | **{{soci.loss_for_the_period|rm}}** |

---

## AUDIT NOTES

| Item | Comment |
|------|---------|
| Period length | Financial period covers approximately 17 months ({{company.date_of_incorporation}} to {{company.financial_year_end}}). This is the first financial period since incorporation — no 12-month comparative available. Users of financial statements should note amounts are NOT directly comparable to a standard 12-month period. |
| Revenue | The Company has not generated any operating revenue during this period. Principal activity is property investment and holding. |
| By nature classification | Expenses presented by nature per MPERS Section 5.5(a) — appropriate for investment holding company with limited operating activities. |
| Depreciation | Total depreciation of {{soci.administrative_expenses.depreciation|rm}} comprises building ({{ppe_schedule.building.depr_charge|rm}}) and motor vehicle ({{ppe_schedule.motor_vehicle.depr_charge|rm}}). No depreciation on land. |
| Interest income | {{soci.other_income.interest_income|rm}} — verify source (bank interest on RHB account). |
| Penalty charges | {{soci.administrative_expenses.penalty_charges|rm}} incurred — enquire nature and circumstances. Consider disclosure appropriateness. |
| MPERS compliance | Presentation follows MPERS Section 5 — Income and Expenses / Statement of Comprehensive Income. Single statement approach adopted (no separate income statement). |
| Tax | No tax expense for the period as the Company incurred a loss. Verify deferred tax implications (Note 14). |
