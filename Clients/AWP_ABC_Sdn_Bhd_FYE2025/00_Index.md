# Audit Working Papers Index

| Field | Detail |
|-------|--------|
| **Client** | {{company.name}} |
| **Registration No** | {{company.registration_number}} |
| **Year End** | {{company.financial_year_end}} |
| **Framework** | {{company.reporting_framework}} |
| **Engagement Type** | Statutory Audit (Maiden Audit) |
| **Prepared by** | {{audit.preparer}} |
| **Date** | {{current_date}} |

---

## A — Planning

| Ref | Working Paper | File |
|-----|--------------|------|
| A1 | Engagement Letter | A1_Engagement_Letter.md |
| A2 | Planning Memorandum | A2_Planning_Memorandum.md |
| A3 | Entity Understanding | A3_Entity_Understanding.md |
| A3-M | Materiality Assessment | A3_Materiality.md |
| A4 | Risk Assessment (ISA 315) | A4_Risk_Assessment.md |
| A4-AR | Planning Analytical Review (ISA 315.6(b)) | A4-AR_Planning_Analytical_Review.md |
| A5 | Audit Strategy | A5_Audit_Strategy.md |
| A6 | Time Budget | A6_Time_Budget.md |
| A7 | Permanent File | A7_Permanent_File.md |

## B — Internal Control

| Ref | Working Paper | File |
|-----|--------------|------|
| B1 | Internal Control Questionnaire | B1_Internal_Control_Questionnaire.md |
| B2 | Journal Entry Testing (ISA 240) | B2_Journal_Entry_Testing.md |
| B3 | Walkthrough | B3_Walkthrough.md |
| B4 | Control Deficiencies | B4_Control_Deficiencies.md |

## C — Assets

| Ref | Working Paper | File |
|-----|--------------|------|
| C1 | Property, Plant & Equipment | C1_PPE.md |
| C1-S | PPE Sampling | C1-S_PPE_Sampling.md |
| C4 | Deposits & Prepayments | C4_Deposits_Prepayments.md |
| C5 | Related Party Receivables | C5_Related_Party_Receivables.md |
| C6 | Other Receivables | C6_Other_Receivables.md |
| C9 | Cash & Bank Balances | C9_Cash_and_Bank.md |
| C9-S | Bank Sampling | C9-S_Bank_Sampling.md |

## D — Liabilities & Equity

| Ref | Working Paper | File |
|-----|--------------|------|
| D1 | Share Capital | D1_Share_Capital.md |
| D3 | Retained Earnings | D3_Retained_Earnings.md |
| D5 | Amount Due to Holding Company | D5_Amount_Due_To_Holding_Company.md |
| D8 | Other Payables & Accruals | D8_Other_Payables_Accruals.md |

## E — Income Statement

| Ref | Working Paper | File |
|-----|--------------|------|
| E3 | Other Income | E3_Other_Income.md |
| E4 | Administrative Expenses | E4_Administrative_Expenses.md |
| E4.1 | SARP — Fixed Rentals (ISA 520) | E4.1_SARP_Fixed_Rentals.md |
| E4.2 | 100% Examination (ISA 500) | E4.2_100_Percent_Examination.md |
| E4-S | Expenses Sampling | E4-S_Expenses_Sampling.md |
| E8 | Tax Expense | E8_Tax_Expense.md |

## F — Completion

| Ref | Working Paper | File |
|-----|--------------|------|
| F1 | Going Concern (ISA 570) | F1_Going_Concern.md |
| F2 | Subsequent Events (ISA 560) | F2_Subsequent_Events.md |
| F3 | Related Party Transactions (ISA 550) | F3_Related_Party_Transactions.md |
| F4 | Commitments & Contingencies | F4_Commitments_Contingencies.md |
| F5 | Analytical Review (ISA 520) | F5_Analytical_Review.md |
| F6 | Summary of Differences | F6_Summary_of_Differences.md |
| F7 | Management Representation Letter (ISA 580) | F7_Management_Representation_Letter.md |
| F8 | Completion Checklist | F8_Completion_Checklist.md |
| F9 | Audit Report | F9_Audit_Report.md |

## G — Financial Statements

| Ref | Document | File |
|-----|----------|------|
| G1 | Financial Statements & TB-to-FS Mapping | G1_Financial_Statements.md |
| G1 (attach) | MPERS Audited Financial Statements | ABC Sdn. Bhd. - FS FYE 2025.docx |
| G1 (attach) | TB-to-FS Mapping | ABC Sdn. Bhd. - TB to FS Mapping FYE 2025.xlsx |

## H — Engagement Tracker

| Ref | Working Paper | File |
|-----|--------------|------|
| H1 | PBC Checklist | H1_PBC_Checklist.md + .xlsx |
| H2 | Query Log | H2_Query_Log.md + .xlsx |
| H3 | Engagement Dashboard | H3_Dashboard.md |

## Templates (.docx)

| Ref | Template | Location |
|-----|----------|----------|
| T1 | Engagement Letter | A_Planning/A1_Engagement_Letter.docx |
| T2 | PBC Request Letter | H_Engagement_Tracker/H1_PBC_Request_Letter.docx |
| T3 | Management Letter | F_Completion/F_Management_Letter.docx |
| T4 | Bank Confirmation (RHB) | C_Assets/C9_Bank_Confirmation_RHB_Bank.docx |
| T5 | Bank Authorization Letter (RHB) | C_Assets/C9_Bank_Authorization_RHB_Bank.docx |
| T6 | Debtor/Borrower Confirmation | C_Assets/C6_Debtor_Confirmation_Template.docx |
| T7 | Creditor Confirmation | D_Liabilities_Equity/D8_Creditor_Confirmation_Template.docx |
| T9 | Legal Confirmation | F_Completion/F_Legal_Confirmation.docx |
| T10 | Stock Confirmation | C_Assets/C5_Stock_Confirmation.docx |
| T11 | Management Representation Letter | F_Completion/F7_Management_Representation.docx |
| T12 | Director Support Letter | F_Completion/F1_Director_Support_Letter.docx |
| T13 | Summary of Audit Adjustments | F_Completion/F6_Audit_Adjustments.docx |
| T14 | Uncorrected Differences | F_Completion/F6_Uncorrected_Differences.docx |

---

## Summary

| Category | Count |
|----------|-------|
| Working Papers (.md) | 40 |
| Templates (.docx) | 13 |
| Excel Files (.xlsx) | 3 |
| Financial Statements (.docx) | 1 |
| TB-to-FS Mapping (.xlsx) | 1 |
| **Total Deliverables** | **58** |

---

## Key Audit Issues

1. **Going Concern** — Net liability position {{sofp.net_assets|rm}}, no revenue, dependent on holding company funding
2. **Related Party Transactions** — Material balances: holding company {{sofp.amount_due_to_holding_company|rm}}, related company {{sofp.amount_due_from_related_company|rm}}, director {{sofp.amount_due_from_director|rm}}
3. **Maiden Audit** — First financial year, no prior year comparatives (ISA 510)
4. **Proposed Accruals** — YYC proposed RM38,284 in accruals not yet booked in TB
5. **Creditor Debit Balance** — DE Creative Art Design {{sofp.other_receivables|rm}} requires reclassification
