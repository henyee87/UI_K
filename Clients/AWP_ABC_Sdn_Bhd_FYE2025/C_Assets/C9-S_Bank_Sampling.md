# C9-S — Bank Transactions: Audit Sampling

| Field | Detail |
|-------|--------|
| **Client** | {{company.name}} |
| **Financial Year End** | {{company.financial_year_end}} |
| **Subject** | ISA 530 — Sampling: Bank Transactions |
| **W/P Ref** | C9-S |
| **Prepared By** | [Preparer] |
| **Date** | [Date] |
| **Reviewed By** | [Reviewer] |

---

## 1. Objective

To design and execute an audit sampling plan for bank transactions at {{company.bankers}} during the period ended {{company.financial_year_end}}, in accordance with **ISA 530 (Audit Sampling)**, to obtain sufficient appropriate audit evidence that:

- Recorded bank transactions **occurred** and relate to the entity (Occurrence)
- Transactions are recorded at **correct amounts** (Accuracy)
- All bank transactions **have been recorded** (Completeness)
- Transactions are recorded in the **correct period** (Cut-off)
- Transactions are properly **classified** in the financial statements (Classification)

**Cross-reference:** C9 (Cash and Bank Main Working Paper), A4 (Risk Assessment)

---

## 2. Population Definition

### 2.1 Population Description

| Parameter | Detail |
|-----------|--------|
| **Population** | All bank transactions (receipts and payments) recorded in the General Ledger for RHB Bank account during the period 20 December 2023 to {{company.financial_year_end}} |
| **Source** | General Ledger — Bank (RHB) account, Bank Statements |
| **Total GL Rows** | Approximately 408 rows (entire GL); bank-specific transactions to be isolated |
| **Bank Balance at Period End** | RM {{sofp.current_assets.cash_at_bank|rm}} |
| **Completeness of Population** | Bank GL balance agreed to bank reconciliation and bank statement — reconciled: {{bank.rhb_bank.reconciled}} |

### 2.2 Transaction Stratification

| Stratum | Description | Estimated No. of Items | Estimated Value (RM) | Approach |
|---------|-------------|------------------------|----------------------|----------|
| 1 | Items individually > PM (RM {{audit.materiality.performance_materiality|rm}}) | [To be determined from GL] | [To be determined] | 100% testing |
| 2 | Items between trivial threshold and PM (RM {{audit.materiality.trivial_threshold|rm}} — RM {{audit.materiality.performance_materiality|rm}}) | [To be determined] | [To be determined] | MUS sampling |
| 3 | Items < trivial threshold (RM {{audit.materiality.trivial_threshold|rm}}) | [To be determined] | [To be determined] | Analytical review only |

---

## 3. Sampling Methodology — Monetary Unit Sampling (MUS)

### 3.1 Sampling Parameters (Stratum 2)

| Parameter | Value | Basis |
|-----------|-------|-------|
| **Sampling Method** | Monetary Unit Sampling (MUS) per ISA 530 | Statistical sampling — gives each RM an equal probability of selection; larger items more likely to be selected |
| **Tolerable Misstatement (TM)** | RM {{audit.materiality.performance_materiality|rm}} | Performance materiality per A3 |
| **Expected Misstatement (EM)** | RM {{audit.materiality.trivial_threshold|rm}} | Conservative estimate — first year audit, limited prior knowledge |
| **Confidence Level** | 95% | Higher risk — first year audit, no prior year reliance |
| **Risk of Incorrect Acceptance** | 5% (R-factor = 3.0) | Corresponds to 95% confidence |
| **Risk Factor (adjusted for EM)** | R-factor at 0 expected errors = 3.0; adjustment for expected errors applied below |

### 3.2 Sample Size Calculation

**Formula (MUS):**

```
Sample Size = (Population Value × R-factor) / (Tolerable Misstatement − Expected Misstatement)
```

**Calculation (Stratum 2 — items between RM {{audit.materiality.trivial_threshold|rm}} and RM {{audit.materiality.performance_materiality|rm}}):**

```
n = (Stratum 2 Population Value × 3.0) / ({{audit.materiality.performance_materiality|rm}} − {{audit.materiality.trivial_threshold|rm}})
n = (Stratum 2 Population Value × 3.0) / (PM − Trivial)
```

**Note:** Final sample size to be computed once Stratum 2 population value is determined from the GL analysis. Given the entity's limited transaction volume, the sample is expected to be manageable.

### 3.3 Sampling Interval

```
Sampling Interval = Tolerable Misstatement / R-factor
                  = PM / 3.0
                  = RM {{audit.materiality.performance_materiality|rm}} / 3.0
```

### 3.4 Selection Method

| Step | Action |
|------|--------|
| 1 | Extract all bank transactions from GL into a listing |
| 2 | Stratify: Separate items > PM (Stratum 1) for 100% testing |
| 3 | Remove items < trivial threshold (Stratum 3) for analytical review |
| 4 | For Stratum 2: Apply systematic MUS selection using calculated sampling interval |
| 5 | Random start point selected using random number generator |

---

## 4. Stratum 1 — Individually Significant Items (100% Testing)

All items exceeding performance materiality of RM {{audit.materiality.performance_materiality|rm}} are tested in full.

### 4.1 Expected Individually Significant Items

Based on known large transactions:

| # | Date | Description | Amount (RM) | Debit/Credit | Testing Procedure | Result | Ref |
|---|------|-------------|-------------|--------------|-------------------|--------|-----|
| 1 | Various | Property purchase payments (land + building) | {{sofp.non_current_assets.ppe_property_cost|rm}} | Debit PPE | Agree to SPA, bank statement, title docs | [Result] | C1-S |
| 2 | Various | Motor vehicle purchase | {{sofp.non_current_assets.ppe_motor_vehicle_cost|rm}} | Debit PPE | Agree to invoice, bank statement, registration | [Result] | C1-S |
| 3 | Various | Amounts from holding company | {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} | Credit — Interco | Agree to bank statement, holding co records | [Result] | D5 |
| 4 | Various | Amount to related company | {{sofp.current_assets.amount_due_from_related_company|rm}} | Debit — Interco | Agree to bank statement, related co confirmation | [Result] | C8 |

### 4.2 Testing Procedures for Stratum 1

For each individually significant item:

| # | Procedure | ISA Reference |
|---|-----------|---------------|
| 1 | Agree transaction amount to bank statement | ISA 500 — External evidence |
| 2 | Inspect supporting document (SPA, invoice, agreement, transfer instruction) | ISA 500 — Documentary evidence |
| 3 | Verify transaction is recorded in the correct period | ISA 500 — Cut-off |
| 4 | Verify correct GL account classification | ISA 500 — Classification |
| 5 | For intercompany transfers: agree to counterparty records / confirmation | ISA 505 — External confirmations |
| 6 | Verify authorisation (board resolution for significant items) | ISA 500 — Internal evidence |

---

## 5. Stratum 2 — MUS Sample Testing

### 5.1 Sample Selection

| Parameter | Value |
|-----------|-------|
| **Stratum 2 population value** | [To be determined from GL] |
| **Calculated sample size (n)** | [To be calculated] |
| **Sampling interval** | [To be calculated] |
| **Random start** | [To be generated] |
| **Items selected** | [List below] |

### 5.2 Selected Items and Testing

| Sample # | GL Date | Description | Amount (RM) | Bank Stmt Agreed? | Supporting Doc | Correct Period? | Correct Classification? | Exception? |
|----------|---------|-------------|-------------|-------------------|----------------|-----------------|-------------------------|------------|
| 1 | | | | [ ] | [ ] | [ ] | [ ] | [ ] |
| 2 | | | | [ ] | [ ] | [ ] | [ ] | [ ] |
| 3 | | | | [ ] | [ ] | [ ] | [ ] | [ ] |
| 4 | | | | [ ] | [ ] | [ ] | [ ] | [ ] |
| 5 | | | | [ ] | [ ] | [ ] | [ ] | [ ] |
| 6 | | | | [ ] | [ ] | [ ] | [ ] | [ ] |
| 7 | | | | [ ] | [ ] | [ ] | [ ] | [ ] |
| 8 | | | | [ ] | [ ] | [ ] | [ ] | [ ] |
| 9 | | | | [ ] | [ ] | [ ] | [ ] | [ ] |
| 10 | | | | [ ] | [ ] | [ ] | [ ] | [ ] |

*Additional rows to be added based on calculated sample size.*

### 5.3 Testing Procedures for Each Sampled Item

| # | Procedure | Evidence Expected |
|---|-----------|-------------------|
| 1 | Agree amount to bank statement | Debit/credit per bank matches GL |
| 2 | Inspect supporting document (invoice, receipt, voucher) | Proper authorization, amount agrees, business purpose evident |
| 3 | Verify recording date vs bank statement date | Within same period; no cut-off issues |
| 4 | Verify GL account classification | Expense/asset/liability correctly categorized |
| 5 | Check for unusual features (round amounts, related party, management entries) | No indicators of fraud or error |

---

## 6. Stratum 3 — Analytical Review (Below Trivial Threshold)

Items below the trivial threshold of RM {{audit.materiality.trivial_threshold|rm}} are addressed through analytical procedures only:

| Procedure | Result |
|-----------|--------|
| Review for unusual patterns (duplicate amounts, weekend entries, same payee clusters) | [Result] |
| Compare monthly bank transaction volumes for consistency | [Result] |
| Scan for round-amount transactions that may indicate estimation or fictitious entries | [Result] |
| Verify total of Stratum 3 items is immaterial in aggregate | [Result] |

---

## 7. Evaluation of Results

### 7.1 Misstatement Summary

| Stratum | Items Tested | Misstatements Found | Total Misstatement (RM) | Nature |
|---------|--------------|---------------------|-------------------------|--------|
| 1 — Individually significant | [#] | [#] | [Amount] | [Factual/Judgmental] |
| 2 — MUS sample | [#] | [#] | [Amount] | [Factual/Judgmental] |
| 3 — Analytical | N/A | [#] | [Amount] | [Projected] |
| **Total** | | | **[Amount]** | |

### 7.2 Projected Misstatement (Stratum 2 only)

Per ISA 530.14, misstatements found in the MUS sample are projected to the population:

```
Projected Misstatement = (Misstatement in sample item / Book value of sample item) × Sampling Interval
```

| Sample Item | Book Value (RM) | Misstatement (RM) | Tainting % | Projected Misstatement (RM) |
|-------------|-----------------|--------------------|-----------|-----------------------------|
| | | | | |
| **Total Projected** | | | | **[Amount]** |

### 7.3 Comparison to Materiality

| Metric | Amount (RM) | Conclusion |
|--------|-------------|------------|
| Total known misstatements (Stratum 1) | [Amount] | |
| Total projected misstatements (Stratum 2) | [Amount] | |
| **Total estimated misstatement** | **[Amount]** | |
| Performance materiality | {{audit.materiality.performance_materiality|rm}} | |
| Planning materiality | {{audit.materiality.planning_materiality|rm}} | |
| **Assessment** | | [Acceptable / Further procedures required] |

---

## 8. Matters Arising

| # | Matter | Risk Level | Status | Resolution |
|---|--------|------------|--------|------------|
| 1 | Obtain bank statements for full period (Dec 2023 — May 2025) from RHB Bank | High | Open | Included in PBC (H1) |
| 2 | Verify large intercompany transfers to/from holding company against bank records | High | Open | Cross-ref to D5, C8 |
| 3 | Confirm bank balance per statement = RM {{bank.rhb_bank.balance_per_bank_statement|rm}} | Medium | Open | Bank confirmation (ISA 505) |
| 4 | Investigate any unreconciled items between GL and bank statement | Medium | Open | Review bank reconciliation |

---

## 9. Conclusion

Based on the sampling procedures performed over bank transactions at {{company.bankers}} for the period ended {{company.financial_year_end}}:

**[To be concluded upon completion of testing]**

Preliminary assessment: The bank transaction population has been stratified appropriately. Individually significant items (Stratum 1) are subject to 100% testing. MUS sampling is applied to Stratum 2 in accordance with ISA 530. Subject to satisfactory completion of all procedures and resolution of matters arising, the bank transactions [are/are not] materially misstated.

Closing bank balance per GL: RM {{sofp.current_assets.cash_at_bank|rm}}
Closing bank balance per bank statement: RM {{bank.rhb_bank.balance_per_bank_statement|rm}}
Reconciliation status: {{bank.rhb_bank.reconciled}}

---

**Cross-references:**
- C9 — Cash and Bank Main Working Paper
- C1-S — PPE Additions Sampling (payment verification)
- A4 — Risk Assessment
- A3 — Materiality Calculation
- D5 — Amount Due to Holding Company
- C8 — Related Party Transactions (Assets)
- F6 — Summary of Audit Differences
- H2 — Query Log
