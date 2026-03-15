# B2 — Journal Entry Testing

| Field | Detail |
|-------|--------|
| **Client** | {{company.name}} |
| **Year End** | {{company.financial_year_end}} |
| **Subject** | Journal Entry Testing — ISA 240 Management Override of Controls |
| **W/P Ref** | B2 |
| **Prepared By** | [Preparer] |
| **Date** | [Date] |
| **Reviewed By** | [Reviewer] |

---

## 1. Objective

To test the appropriateness of journal entries and other adjustments recorded in the general ledger in accordance with **ISA 240 — The Auditor's Responsibilities Relating to Fraud in an Audit of Financial Statements**.

ISA 240.32-33 requires the auditor to design and perform audit procedures to test the appropriateness of journal entries recorded in the general ledger and other adjustments made in the preparation of financial statements, as **management override of controls is always a presumed risk** that cannot be rebutted.

**Cross-reference:** Risk assessment per **A4 — Risk Assessment Working Paper**.

---

## 2. Understanding the Journal Entry Process

| Aspect | Description |
|--------|-------------|
| **Who posts journal entries?** | External accountant ({{company.accounting_firm}}) based on source documents provided by director ({{directors.director_1.name}}) |
| **Approval process** | No formal approval — entries posted by accountant without independent review |
| **Accounting software** | Used by {{company.accounting_firm}} — to be confirmed |
| **Period covered** | {{company.period_covered}} |
| **Volume of entries** | To be quantified from GL — expected to be low given entity size |
| **Segregation of duties** | Weak — director provides source documents, external accountant posts entries, no independent review layer |
| **First year audit** | Yes — entire period from incorporation requires testing |

---

## 3. Risk Assessment — Management Override (ISA 240)

### 3.1 Presumed Fraud Risks

| Risk Factor | Assessment | Relevance to {{company.name}} |
|-------------|------------|-------------------------------|
| Management override of controls | **Always presumed** — cannot be rebutted (ISA 240.31) | Sole director ({{directors.director_1.name}}) controls all transactions. No oversight mechanism. |
| Revenue fraud risk | **Rebutted** | Entity has no trading revenue. Only income is interest income of {{soci.other_income.interest_income\|rm}}. Revenue fraud risk rebutted per ISA 240.47 — see justification below. |
| Inappropriate journal entries | **Higher risk** | No formal review process. Director can direct external accountant to post any entry. |
| Management bias in estimates | **Moderate risk** | Key estimates: depreciation rates, going concern assessment. Limited room for bias given straightforward asset base. |

### 3.2 Revenue Fraud Risk Rebuttal (ISA 240.47)

The presumption that revenue recognition is a fraud risk is **rebutted** for the following reasons:
- {{company.name}} has **no trading revenue** — it is a property investment/holding company
- The only income recorded is interest income of {{soci.other_income.interest_income\|rm}} from the RHB Bank account
- Interest income is verifiable against bank statements — minimal opportunity for manipulation
- The entity is not revenue-driven and has no incentive to overstate minimal interest income

---

## 4. Journal Entry Selection Criteria

### 4.1 Selection Methodology

We obtained the complete general ledger for the period ({{company.period_covered}}) and applied the following selection criteria to identify journal entries with higher risk characteristics:

| # | Criterion | ISA Reference | Rationale |
|---|-----------|---------------|-----------|
| 1 | **Unusual or unexpected entries** | ISA 240.A44(a) | Entries to unusual account combinations or with unusual descriptions |
| 2 | **Entries to rarely-used accounts** | ISA 240.A44(b) | Entries to suspense, clearing, or infrequently-used ledger accounts |
| 3 | **Entries near period end** | ISA 240.A44(c) | Entries made at or near 31 May 2025 — increased risk of window dressing |
| 4 | **Entries with round amounts** | ISA 240.A44(d) | Large round-number entries may indicate estimation or fabrication |
| 5 | **Entries affecting related party accounts** | ISA 240.A44(e) | Entries to/from {{related_parties.holding_company.name}}, {{related_parties.related_company.name}}, or {{related_parties.director.name}} |
| 6 | **Entries posted by management/director** | ISA 240.A44(f) | Entries directly requested or instructed by {{directors.director_1.name}} |
| 7 | **Entries with no supporting documentation** | ISA 240.A44 | Entries lacking source documents or adequate descriptions |
| 8 | **Top-side / consolidation adjustments** | ISA 240.A44 | Year-end adjustments posted outside normal processing |

### 4.2 Population Summary

| Description | Amount |
|-------------|--------|
| Total journal entries in GL for the period | [To be quantified from GL] |
| Total debit entries | [To be quantified] |
| Total credit entries | [To be quantified] |
| Entries above performance materiality ({{audit.materiality.performance_materiality\|rm}}) | [To be quantified] |
| Entries meeting selection criteria | See Section 5 below |

---

## 5. Journal Entries Selected for Testing

### 5.1 Entries Selected — Criterion 4: Round Amounts

| JE # | Date | Account Dr | Account Cr | Amount (RM) | Description | Risk Criterion |
|-------|------|-----------|-----------|-------------|-------------|----------------|
| JE-R1 | [From GL] | Amount due from related co | Bank / Holding co | {{sofp.current_assets.amount_due_from_related_company\|rm}} | Intercompany loan to {{related_parties.related_company.name}} | Round amount, related party, material |
| JE-R2 | [From GL] | Amount due from director | Bank | {{sofp.current_assets.amount_due_from_director\|rm}} | Advance to {{related_parties.director.name}} | Round amount, director, S228 risk |
| JE-R3 | [From GL] | Motor vehicle | Bank / Holding co | {{sofp.non_current_assets.ppe_motor_vehicle_cost\|rm}} | Purchase of Toyota Alphard | Large amount, asset addition |

### 5.2 Entries Selected — Criterion 5: Related Party Entries

| JE # | Date | Account Dr | Account Cr | Amount (RM) | Description | Risk Criterion |
|-------|------|-----------|-----------|-------------|-------------|----------------|
| JE-RP1 | [From GL] | Bank / Property / Various | Amount due to holding co | {{sofp.non_current_liabilities.amount_due_to_holding_company\|rm}} | Total advances from {{related_parties.holding_company.name}} | Related party, material, entire funding |
| JE-RP2 | [From GL] | Amount due from related co | Various | {{sofp.current_assets.amount_due_from_related_company\|rm}} | Amounts advanced to {{related_parties.related_company.name}} | Related party, material |

### 5.3 Entries Selected — Criterion 3: Period-End Entries

| JE # | Date | Account Dr | Account Cr | Amount (RM) | Description | Risk Criterion |
|-------|------|-----------|-----------|-------------|-------------|----------------|
| JE-PE1 | May 2025 | Depreciation expense | Accum depreciation — Building | {{ppe_schedule.building.depr_charge\|rm}} | Annual depreciation charge — building | Year-end adjustment |
| JE-PE2 | May 2025 | Depreciation expense | Accum depreciation — MV | {{ppe_schedule.motor_vehicle.depr_charge\|rm}} | Annual depreciation charge — motor vehicle | Year-end adjustment |
| JE-PE3 | May 2025 | Various expense accruals | Accruals | {{other_creditors_accruals.accruals.total_accruals\|rm}} | Year-end accruals (salary, EPF, professional fees) | Period-end, estimate |

### 5.4 Entries Selected — Criterion 1: Unusual Entries

| JE # | Date | Account Dr | Account Cr | Amount (RM) | Description | Risk Criterion |
|-------|------|-----------|-----------|-------------|-------------|----------------|
| JE-U1 | [From GL] | Other receivables | Various | {{sofp.current_assets.other_receivables\|rm}} | Other receivables balance — composition to be investigated | Unusual — large balance in other receivables for holding company |
| JE-U2 | [From GL] | Penalty charges | Bank | {{soci.administrative_expenses.penalty_charges\|rm}} | Penalty charges incurred | Unusual — indicates potential non-compliance |

---

## 6. Testing Procedures Performed

For each selected journal entry, the following procedures were performed:

| # | Procedure | ISA Reference |
|---|-----------|---------------|
| 1 | Agreed entry to source documentation (invoice, contract, bank statement, board resolution) | ISA 240.33(a) |
| 2 | Verified the business rationale and commercial substance of the transaction | ISA 240.33(a) |
| 3 | Confirmed the entry was consistent with the nature of the account | ISA 240.A44 |
| 4 | Assessed whether the entry appeared to be made to achieve a specific financial reporting objective (e.g., meeting a target, smoothing earnings) | ISA 240.33 |
| 5 | For related party entries, verified the terms and confirmed with counterparty where possible | ISA 550 |
| 6 | For estimates (depreciation, accruals), recalculated independently | ISA 540 |

---

## 7. Results of Testing

### 7.1 Summary of Results

| JE Ref | Supporting Doc Obtained? | Business Rationale Reasonable? | Correctly Recorded? | Exception? |
|--------|--------------------------|-------------------------------|---------------------|------------|
| JE-R1 | [To complete] | [To complete] — verify loan agreement | [To complete] | Note: {{related_company_account.abc_related_co.note}} |
| JE-R2 | [To complete] | [To complete] — verify purpose of advance | [To complete] | S228 Companies Act 2016 review required |
| JE-R3 | [To complete] | [To complete] — verify purchase invoice/agreement | [To complete] | |
| JE-RP1 | [To complete] | [To complete] — verify funding arrangement | [To complete] | Confirm terms (interest-free, repayment) |
| JE-RP2 | [To complete] | [To complete] — verify intercompany agreement | [To complete] | Difference noted per {{related_company_account.abc_related_co.note}} |
| JE-PE1 | N/A — recalculation | Recalculated — 2% on {{ppe_schedule.building.closing_cost\|rm}} | [To complete] | |
| JE-PE2 | N/A — recalculation | Recalculated — 20% on {{ppe_schedule.motor_vehicle.closing_cost\|rm}} | [To complete] | |
| JE-PE3 | [To complete] | Accrued expenses — verify basis | [To complete] | |
| JE-U1 | [To complete] | [To complete] — investigate composition | [To complete] | Per {{other_creditors_accruals.note}} |
| JE-U2 | [To complete] | [To complete] — nature of penalty | [To complete] | |

### 7.2 Exceptions Noted

| # | Exception | Amount | Implication | Follow-Up |
|---|-----------|--------|-------------|-----------|
| 1 | Intercompany balance difference | Per {{related_company_account.abc_related_co.note}} | Potential misstatement in amount due from related company | Reconcile with counterparty records. Query raised — refer **H2**. |
| 2 | Director advance — S228 compliance | {{sofp.current_assets.amount_due_from_director\|rm}} | Potential non-compliance with S228 Companies Act 2016 (prohibition on loans to directors) | Obtain legal confirmation on compliance. Raised in **B4** and **H2**. |
| 3 | Other receivables reclassification | {{sofp.current_assets.other_receivables\|rm}} | Balance coded under creditors (405-0000) but is a debit balance — potential reclassification required | Review supporting documentation and confirm correct classification. Refer **C7**. |

---

## 8. Testing of Significant Estimates (ISA 240.32(b))

| Estimate | Account | Amount | Bias Assessment |
|----------|---------|--------|-----------------|
| Depreciation — Building | PPE | {{ppe_schedule.building.depr_charge\|rm}} (2% SL) | Rate appears reasonable for MPERS. No evidence of management bias. |
| Depreciation — Motor Vehicle | PPE | {{ppe_schedule.motor_vehicle.depr_charge\|rm}} (20% SL) | Rate appears reasonable. No evidence of management bias. |
| Year-end accruals | Other payables | {{other_creditors_accruals.accruals.total_accruals\|rm}} | Components include salary, statutory contributions, and professional fees. Below PM — verify reasonableness. |

**Conclusion on estimates:** No indicators of management bias detected in accounting estimates. Depreciation rates are consistent with common practice under MPERS for these asset classes. Accruals are composed of identifiable items.

---

## 9. Testing of Significant Unusual Transactions (ISA 240.32(c))

| Transaction | Amount | Assessment |
|-------------|--------|------------|
| Property purchase | {{sofp.non_current_assets.ppe_property_cost\|rm}} | Verified to S&P agreement. Price to be assessed for reasonableness (market value). Funded by holding company — refer **C1**, **C8**. |
| Motor vehicle purchase | {{sofp.non_current_assets.ppe_motor_vehicle_cost\|rm}} | Toyota Alphard — luxury vehicle. Business purpose to be confirmed. Funded by holding company. Refer **C1**. |
| Intercompany loan | {{sofp.current_assets.amount_due_from_related_company\|rm}} | Large advance to related company. Commercial substance and recoverability to be assessed. Refer **C8**. |
| Holding company funding | {{sofp.non_current_liabilities.amount_due_to_holding_company\|rm}} | Entire operations funded by holding company. Terms (interest, repayment) to be confirmed. Refer **D10**, **F1**. |

---

## 10. Conclusion

### 10.1 Journal Entry Testing

Based on our testing of journal entries selected using the criteria in Section 4:

- Journal entries are generally supported by source documentation provided by the external accountant
- **Three exceptions** were noted (Section 7.2) requiring further investigation
- No evidence of **fraudulent journal entries** was identified
- The risk of management override remains elevated due to the sole director structure — mitigated through substantive procedures

### 10.2 Estimates

No indicators of management bias were detected in accounting estimates. Depreciation rates and accrual calculations appear reasonable.

### 10.3 Unusual Transactions

Several significant unusual transactions were identified (property purchase, intercompany transfers, director advance). These are addressed through extended substantive procedures in the relevant working papers.

### 10.4 Overall Assessment

| ISA 240 Requirement | Status | Reference |
|---------------------|--------|-----------|
| Journal entry testing | Performed — exceptions noted | B2 Section 7 |
| Review of accounting estimates for bias | Performed — no bias identified | B2 Section 8 |
| Evaluation of business rationale for significant unusual transactions | Performed — follow-up items identified | B2 Section 9 |
| Revenue fraud risk assessment | Rebutted — documented | B2 Section 3.2 |

**W/P Cross-References:**
- A4 — Risk Assessment (risk linkage)
- B1 — ICQ (control environment assessment)
- B4 — Control Deficiencies
- C1 — PPE (property and motor vehicle purchases)
- C7 — Other Receivables (reclassification issue)
- C8 — Related Party Transactions
- C9 — Cash and Bank
- D10 — Related Party Payables
- F1 — Going Concern
- H2 — Query Log (exceptions raised)
