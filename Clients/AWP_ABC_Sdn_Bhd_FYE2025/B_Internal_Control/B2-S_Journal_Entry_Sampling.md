# B2-S — Journal Entry Testing: Audit Sampling

| Field | Detail |
|-------|--------|
| **Client** | {{company.name}} |
| **Financial Year End** | {{company.financial_year_end}} |
| **Subject** | ISA 240 / ISA 530 — Journal Entry Testing Sample |
| **W/P Ref** | B2-S |
| **Prepared By** | [Preparer] |
| **Date** | [Date] |
| **Reviewed By** | [Reviewer] |

---

## 1. Objective

To design and execute journal entry testing procedures in accordance with **ISA 240 (The Auditor's Responsibilities Relating to Fraud in an Audit of Financial Statements)** and **ISA 530 (Audit Sampling)**, to obtain sufficient appropriate audit evidence that:

- Journal entries are **appropriately authorised** and supported (Management Override risk — ISA 240.32)
- No **fraudulent journal entries** have been recorded to manipulate financial results (ISA 240.32(a))
- **Unusual or non-routine entries** are identified and investigated (ISA 240.A44)
- Journal entries are **accurate and valid** (Accuracy, Occurrence)

**ISA 240.32(a):** The auditor shall design and perform audit procedures to test the appropriateness of journal entries recorded in the general ledger and other adjustments made in the preparation of the financial statements.

**Cross-reference:** B2 (Journal Entry Testing Main Working Paper), A4 (Risk Assessment), A5 (Audit Strategy)

---

## 2. Fraud Risk Considerations

### 2.1 Presumed Fraud Risks (ISA 240)

| Risk | Relevance to {{company.name}} | Impact on Journal Entry Testing |
|------|-------------------------------|-------------------------------|
| **Management override of controls** | Always presumed — ISA 240.31 | Test all manual journal entries and adjusting entries |
| **Revenue recognition fraud** | Not applicable — entity has no revenue (RM {{soci.revenue|rm}}) | Reduced risk; focus on expense manipulation and asset misstatement |
| **Misstatement of asset values** | Property and motor vehicle are primary assets — total PPE RM {{sofp.non_current_assets.total_ppe_cost|rm}} | Test entries to PPE accounts, verify no fictitious capitalisation |
| **Intercompany manipulation** | Large related party balances — holding co RM {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}}, related co RM {{sofp.current_assets.amount_due_from_related_company|rm}} | Test entries affecting intercompany accounts for validity |
| **Director's advance** | Amount due from director RM {{sofp.current_assets.amount_due_from_director|rm}} | Verify entries are authorised and comply with S228 Companies Act 2016 |

### 2.2 Entity-Specific Risk Factors

| Factor | Assessment |
|--------|------------|
| First year audit — no prior audit history | Higher risk — no baseline for comparison |
| Small entity with limited segregation of duties | Higher risk of management override |
| {{payroll.number_of_employees}} employees — accounting handled externally by {{company.accounting_firm}} | Moderate — reliance on external accountant |
| Negative equity position (RM {{sofp.equity.total_equity|rm}}) | Potential pressure to misstate to improve financial position |
| Foreign holding company as sole shareholder | Risk of undisclosed related party transactions |

---

## 3. Population Definition

### 3.1 Population Description

| Parameter | Detail |
|-----------|--------|
| **Population** | All journal entries recorded in the General Ledger during the period 20 December 2023 to {{company.financial_year_end}} |
| **Source** | General Ledger export — all accounts |
| **Total GL Entries** | Approximately 408 rows |
| **Period Covered** | {{company.period_covered}} |
| **Completeness of Population** | GL extract agreed to Trial Balance — total debits = total credits |

### 3.2 Journal Entry Classification

| Category | Description | Estimated Count | Risk Level | Testing Approach |
|----------|-------------|-----------------|------------|------------------|
| **Standard / Routine** | Regular operating entries (payroll, expenses, bank transactions) | ~350 | Low | MUS sampling |
| **Non-routine** | PPE acquisitions, intercompany transfers, capital injection | ~30 | Medium-High | 100% testing of items meeting selection criteria |
| **Adjusting / Year-end** | Period-end adjustments (accruals, depreciation, prepayments, reclassifications) | ~28 | High | 100% testing |
| **Total** | | **~408** | | |

---

## 4. Selection Criteria (ISA 240.A44)

### 4.1 Risk-Based Selection Criteria

Journal entries meeting **any** of the following criteria are selected for testing:

| # | Criterion | ISA 240 Reference | Rationale |
|---|-----------|-------------------|-----------|
| 1 | **Entries to unusual account combinations** | ISA 240.A44(a) | Debit expense / credit asset; debit asset / credit revenue (if any) |
| 2 | **Round-amount entries** (exact thousands or larger round figures) | ISA 240.A44(b) | May indicate estimation rather than actual transaction |
| 3 | **Entries made at or near period end** (May 2025) | ISA 240.A44(c) | Higher risk of manipulation to achieve desired period-end balances |
| 4 | **Entries made by management / directors** | ISA 240.A44(d) | Management override — bypassing normal processing |
| 5 | **Entries affecting related party accounts** | ISA 240.A44 / ISA 550 | Intercompany balances: holding co, related co, director accounts |
| 6 | **Entries with no or inadequate description** | ISA 240.A44 | Lack of business rationale may indicate fictitious entries |
| 7 | **Entries outside normal business hours or dates** | ISA 240.A44 | Weekend or after-hours entries — unusual for small entity |
| 8 | **Entries to seldom-used accounts** | ISA 240.A44(a) | Accounts with few transactions may be used for manipulation |
| 9 | **Entries affecting the director advance account** | S228 Companies Act 2016 | Compliance and fraud risk |
| 10 | **Correcting or reversing entries** | ISA 240.A44 | May indicate errors or attempts to conceal misstatements |

### 4.2 Quantitative Thresholds

| Threshold | Amount | Application |
|-----------|--------|-------------|
| **All entries** > Planning Materiality | > RM {{audit.materiality.planning_materiality|rm}} | Mandatory 100% testing |
| **All entries** > Performance Materiality | > RM {{audit.materiality.performance_materiality|rm}} | Mandatory 100% testing |
| **Round amounts** > RM 5,000 | > RM 5,000 in exact round figures | Selected for investigation |
| **Period-end entries** (last month) | May 2025 | All adjusting entries tested |

---

## 5. Sampling Methodology

### 5.1 Dual Approach

Given the ISA 240 requirements and the small population size:

| Component | Method | Population | Rationale |
|-----------|--------|------------|-----------|
| **Component A: Risk-based selection** | Judgmental — all entries meeting criteria in Section 4 | Non-routine + adjusting entries (~58 entries) | ISA 240.32(a) — mandatory risk-based selection for fraud procedures |
| **Component B: MUS sampling of routine entries** | Statistical — MUS per ISA 530 | Routine entries (~350 entries) | Provides coverage of routine entries not captured by risk criteria |

### 5.2 Component A — Risk-Based Selection (ISA 240)

All entries meeting the criteria in Section 4.1 are selected. This is **not sampling** but targeted testing per ISA 240.32.

### 5.3 Component B — MUS Sampling of Routine Entries

| Parameter | Value | Basis |
|-----------|-------|-------|
| **Sampling Method** | Monetary Unit Sampling (MUS) | ISA 530 — statistical approach |
| **Tolerable Misstatement (TM)** | RM {{audit.materiality.performance_materiality|rm}} | Performance materiality |
| **Expected Misstatement (EM)** | RM {{audit.materiality.trivial_threshold|rm}} | Conservative — first year audit |
| **Confidence Level** | 95% | Higher risk engagement |
| **R-factor** | 3.0 | 5% risk of incorrect acceptance |

**Sample Size Formula:**

```
n = (Routine Entries Population Value × 3.0) / ({{audit.materiality.performance_materiality|rm}} − {{audit.materiality.trivial_threshold|rm}})
```

**Note:** Final calculation to be performed once routine entries population value is isolated from the GL.

---

## 6. Component A — Risk-Based Selection Results

### 6.1 Entries to Unusual Account Combinations

| # | GL Date | Debit Account | Credit Account | Amount (RM) | Description | Unusual? | Result |
|---|---------|---------------|----------------|-------------|-------------|----------|--------|
| | | | | | | | |

### 6.2 Round-Amount Entries (> RM 5,000)

| # | GL Date | Account | Amount (RM) | Description | Support Verified? | Result |
|---|---------|---------|-------------|-------------|-------------------|--------|
| | | | | | | |

### 6.3 Period-End Entries (May 2025)

| # | GL Date | Account | Amount (RM) | Description | Nature (Routine/Non-routine) | Support | Result |
|---|---------|---------|-------------|-------------|------------------------------|---------|--------|
| | | | | | | | |

### 6.4 Entries Affecting Related Party Accounts

| # | GL Date | Related Party | Account | Amount (RM) | Description | Authorised? | Support | Result |
|---|---------|---------------|---------|-------------|-------------|-------------|---------|--------|
| 1 | Various | {{related_parties.holding_company.name}} | Due to holding co | {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} | Capital injection / advances | [Result] | [Result] | [Result] |
| 2 | Various | {{related_parties.related_company.name}} | Due from related co | {{sofp.current_assets.amount_due_from_related_company|rm}} | Intercompany loan | [Result] | [Result] | [Result] |
| 3 | Various | {{related_parties.director.name}} | Due from director | {{sofp.current_assets.amount_due_from_director|rm}} | Director advance | [Result] | [Result] | [Result] |

### 6.5 Entries with No / Inadequate Description

| # | GL Date | Account | Amount (RM) | Description (as recorded) | Explanation Obtained? | Result |
|---|---------|---------|-------------|---------------------------|----------------------|--------|
| | | | | | | |

### 6.6 Entries to Director Advance Account

| # | GL Date | Amount (RM) | Description | Authorised by Board? | S228 Compliant? | Result |
|---|---------|-------------|-------------|----------------------|-----------------|--------|
| 1 | [Date] | {{sofp.current_assets.amount_due_from_director|rm}} | Advance to {{related_parties.director.name}} | [Result] | [Result] | [Result] |

### 6.7 Adjusting / Year-End Entries

| # | GL Date | Account | Debit (RM) | Credit (RM) | Description | Nature | Support | Result |
|---|---------|---------|------------|-------------|-------------|--------|---------|--------|
| 1 | Period-end | Depreciation | {{soci.administrative_expenses.depreciation|rm}} | | Depreciation charge for period | Routine estimate | Recalculated in C1 | [Result] |
| 2 | Period-end | Accruals | | {{other_creditors_accruals.accruals.total_accruals|rm}} | Accrued liabilities | Routine year-end | Vouched to invoices/computations | [Result] |
| 3 | Period-end | Prepayments | {{deposits_prepayments.prepayments.total_prepayments|rm}} | | Prepaid expenses | Routine year-end | Vouched to supporting docs | [Result] |

---

## 7. Component B — MUS Sample (Routine Entries)

### 7.1 Sample Selection

| Parameter | Value |
|-----------|-------|
| **Routine entries population value** | [To be calculated from GL] |
| **Calculated sample size (n)** | [To be calculated] |
| **Sampling interval** | [To be calculated] |
| **Random start** | [To be generated] |

### 7.2 Selected Items and Testing

| Sample # | GL Date | Account | Description | Amount (RM) | Support Doc | Authorised? | Correctly Classified? | Business Purpose? | Exception? |
|----------|---------|---------|-------------|-------------|-------------|-------------|----------------------|-------------------|------------|
| 1 | | | | | [ ] | [ ] | [ ] | [ ] | [ ] |
| 2 | | | | | [ ] | [ ] | [ ] | [ ] | [ ] |
| 3 | | | | | [ ] | [ ] | [ ] | [ ] | [ ] |
| 4 | | | | | [ ] | [ ] | [ ] | [ ] | [ ] |
| 5 | | | | | [ ] | [ ] | [ ] | [ ] | [ ] |
| 6 | | | | | [ ] | [ ] | [ ] | [ ] | [ ] |
| 7 | | | | | [ ] | [ ] | [ ] | [ ] | [ ] |
| 8 | | | | | [ ] | [ ] | [ ] | [ ] | [ ] |
| 9 | | | | | [ ] | [ ] | [ ] | [ ] | [ ] |
| 10 | | | | | [ ] | [ ] | [ ] | [ ] | [ ] |

*Additional rows to be added based on calculated sample size.*

### 7.3 Testing Procedures per Sampled Item

| # | Procedure | Evidence | ISA Reference |
|---|-----------|----------|---------------|
| 1 | Inspect supporting document (invoice, receipt, agreement, bank statement) | Valid source document matching entry | ISA 500 |
| 2 | Verify entry is authorised (approval signature, system log) | Evidence of appropriate authorisation | ISA 240.32(a) |
| 3 | Verify debit and credit accounts are appropriate | Correct account classification | ISA 500 |
| 4 | Confirm description matches economic substance of transaction | Business rationale is clear and valid | ISA 240.A44 |
| 5 | Verify recording date is consistent with transaction date | No cut-off manipulation | ISA 500 |
| 6 | Check for indicators of fraud (fictitious parties, unusual terms, lack of substance) | No fraud indicators present | ISA 240 |

---

## 8. Evaluation of Results

### 8.1 Component A — Risk-Based Selection

| Criterion | Entries Tested | Exceptions Found | Details |
|-----------|---------------|------------------|---------|
| Unusual account combinations | [#] | [#] | [Details] |
| Round-amount entries | [#] | [#] | [Details] |
| Period-end entries | [#] | [#] | [Details] |
| Related party entries | [#] | [#] | [Details] |
| No/inadequate description | [#] | [#] | [Details] |
| Director advance entries | [#] | [#] | [Details] |
| Adjusting entries | [#] | [#] | [Details] |
| **Total Component A** | **[#]** | **[#]** | |

### 8.2 Component B — MUS Results

| Metric | Value |
|--------|-------|
| Sample size | [#] |
| Items with exceptions | [#] |
| Total known misstatement | [RM Amount] |
| Total projected misstatement | [RM Amount] |
| Comparison to PM (RM {{audit.materiality.performance_materiality|rm}}) | [Below / Above] |

### 8.3 Projected Misstatement (Component B)

| Sample Item | Book Value (RM) | Misstatement (RM) | Tainting % | Projected Misstatement (RM) |
|-------------|-----------------|--------------------|-----------|-----------------------------|
| | | | | |
| **Total Projected** | | | | **[Amount]** |

### 8.4 Overall Assessment

| Metric | Amount (RM) | Conclusion |
|--------|-------------|------------|
| Component A — known misstatements | [Amount] | |
| Component B — known misstatements | [Amount] | |
| Component B — projected misstatements | [Amount] | |
| **Total estimated misstatement** | **[Amount]** | |
| Performance materiality | {{audit.materiality.performance_materiality|rm}} | |
| Planning materiality | {{audit.materiality.planning_materiality|rm}} | |
| Trivial threshold | {{audit.materiality.trivial_threshold|rm}} | |
| **Assessment** | | [No indicators of fraud or management override / Further investigation required] |

---

## 9. Fraud Indicators Checklist (ISA 240)

| # | Indicator | Found? | Details |
|---|-----------|--------|---------|
| 1 | Journal entries with no business rationale | [ ] Yes / [ ] No | |
| 2 | Entries to accounts not normally used | [ ] Yes / [ ] No | |
| 3 | Entries made by individuals who do not normally make entries | [ ] Yes / [ ] No | |
| 4 | Entries recorded at or near the end of the period with little or no explanation | [ ] Yes / [ ] No | |
| 5 | Entries made to related party accounts with no supporting documentation | [ ] Yes / [ ] No | |
| 6 | Entries containing round amounts or consistent ending numbers | [ ] Yes / [ ] No | |
| 7 | Entries made before or during preparation of financial statements that do not have account numbers | [ ] Yes / [ ] No | |
| 8 | Duplicate entries (same amount, same date, same accounts) | [ ] Yes / [ ] No | |

---

## 10. Matters Arising

| # | Matter | Risk Level | Status | Resolution |
|---|--------|------------|--------|------------|
| 1 | Director advance of RM {{sofp.current_assets.amount_due_from_director|rm}} — verify board authorisation and S228 Companies Act 2016 compliance | High | Open | Request board resolution |
| 2 | Intercompany entries — verify RM {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} holding company balance is supported by loan/advance documentation | High | Open | Request intercompany agreement |
| 3 | Intercompany difference — TB shows RM {{related_company_account.abc_related_co.tb_balance|rm}} vs ledger schedule RM {{related_company_account.abc_related_co.closing_balance|rm}} — difference to be investigated | Medium | Open | Reconcile and investigate |
| 4 | Verify all adjusting entries at period-end have been authorised by management | Medium | Open | Obtain management sign-off |
| 5 | Confirm external accountant ({{company.accounting_firm}}) prepared entries — obtain listing of all entries posted | Medium | Open | Request from accountant |

---

## 11. Conclusion

Based on the journal entry testing procedures performed in accordance with ISA 240.32(a) for the period ended {{company.financial_year_end}}:

**[To be concluded upon completion of testing]**

Preliminary assessment:
- **Component A (Risk-based selection):** [#] entries meeting risk criteria were identified and tested. [No exceptions / Exceptions noted — details above].
- **Component B (MUS sampling of routine entries):** [#] entries were selected and tested. [No misstatements / Misstatements identified and projected — details above].
- **Fraud indicators:** [None identified / Indicators identified requiring further investigation — details above].

Subject to satisfactory completion of all procedures and resolution of matters arising, [no evidence of management override of controls or fraudulent journal entries has been identified / the following matters require further investigation: ...].

---

**Cross-references:**
- B2 — Journal Entry Testing Main Working Paper
- A4 — Risk Assessment (fraud risks identified)
- A5 — Audit Strategy (planned response to fraud risk)
- C1-S — PPE Additions Sampling
- C9-S — Bank Transactions Sampling
- E4-S — Expenses Sampling
- D5 — Amount Due to Holding Company
- C8 — Related Party Transactions
- F6 — Summary of Audit Differences
- H2 — Query Log
