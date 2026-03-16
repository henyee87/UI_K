# C9-S — Bank Transaction Sampling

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

To design and execute audit sampling procedures over bank receipts and payments for the financial period ending {{company.financial_year_end}}, to obtain sufficient appropriate audit evidence regarding the **occurrence, completeness, accuracy, and classification** of cash transactions per **ISA 530 (Audit Sampling)**.

**Cross-reference:** Cash and Bank substantive testing — C9, Risk Assessment — A4

---

## 2. Population Definition

| Parameter | Detail |
|-----------|--------|
| **Population** | All bank receipts and payments per GL account 310-1000 (Cash at Bank — RHB) |
| **Bank** | {{bank.bank_name}} |
| **Account number** | {{bank.account_number}} |
| **Period covered** | Incorporation to {{company.financial_year_end}} (maiden financial period) |
| **Closing balance per books** | {{sofp.cash_at_bank|rm}} |
| **Closing balance per bank statement** | {{bank.balance_per_bank_statement|rm}} |
| **Reconciliation status** | Reconciled — no outstanding items |
| **Source** | General ledger (310-1000), bank statements |

### 2.1 Population Analysis

| Category | Estimated Value (RM) | Nature |
|----------|---------------------|--------|
| **Receipts (credits to bank)** | Primarily from holding company injections | Funding from ABC Holding Co., Ltd |
| **Payments (debits from bank)** | Property purchase, motor vehicle, operating expenses, related party payments | Acquisition costs, admin expenses |
| **Total throughput** | To be quantified from GL 310-1000 | All transactions for maiden period |

> **Note:** The total debit throughput in the bank account is expected to significantly exceed the closing balance, as the account received ~RM 6.97M from the holding company and disbursed the majority for property acquisition, motor vehicle purchase, and related party advances.

---

## 3. Sample Size Calculation — Monetary Unit Sampling (MUS)

### 3.1 Receipts Sample

$$n = \frac{CF \times PV}{TM}$$

| Variable | Description | Value |
|----------|-------------|-------|
| **CF** | Confidence Factor (moderate risk — receipts are primarily from one source) | 1.90 |
| **PV** | Population Value — total bank receipts for the period | To be quantified from GL |
| **TM** | Tolerable Misstatement (performance materiality) | {{audit.materiality.performance_materiality|rm}} |

> **Practical note:** Given that receipts are predominantly from a single source (ABC Holding Co., Ltd — {{related_parties.holding_company.balance_due_to|rm}}), the receipts population may be amenable to 100% testing or targeted selection of the major receipt(s) rather than statistical sampling.

### 3.2 Payments Sample

| Variable | Description | Value |
|----------|-------------|-------|
| **CF** | Confidence Factor (moderate-high risk — multiple payment types) | 2.31 |
| **PV** | Population Value — total bank payments for the period | To be quantified from GL |
| **TM** | Tolerable Misstatement (performance materiality) | {{audit.materiality.performance_materiality|rm}} |

**Sample size will be calculated once the GL extract for account 310-1000 is available and the total debit/credit throughput is quantified.**

---

## 4. Selection Strategy — Combined Approach

Given the nature of {{company.name}} as a maiden-year property holding entity with concentrated cash flows, a **combined selection strategy** is applied:

### 4.1 Stratum 1: Items Above Performance Materiality (100% Testing)

All individual bank transactions exceeding {{audit.materiality.performance_materiality|rm}} are selected for **100% testing**. Expected items in this stratum:

| # | Expected Transaction | Estimated Amount (RM) | Direction |
|---|---------------------|----------------------|-----------|
| 1 | Property acquisition — No.1, Jalan Eko Botani 2/12 | {{sofp.ppe_property_cost|rm}} | Payment |
| 2 | Motor vehicle acquisition — Toyota Alphard VG7733 | {{sofp.ppe_mv_cost|rm}} | Payment |
| 3 | Advance to related company — ABC Related Co | {{related_parties.related_company.balance_due_from|rm}} | Payment |
| 4 | Fund injection(s) from holding company | {{related_parties.holding_company.balance_due_to|rm}} | Receipt |
| 5 | Advance to director — Tan Leng Zai | {{related_parties.director.balance_due_from|rm}} | Payment |

> Items in Stratum 1 are expected to cover the majority of total bank throughput by value.

### 4.2 Stratum 2: Items Between Trivial Threshold and Performance Materiality (Systematic Selection)

For transactions between {{audit.materiality.trivial_threshold|rm}} and {{audit.materiality.performance_materiality|rm}}:

| Parameter | Detail |
|-----------|--------|
| **Selection method** | Systematic selection (every nth item) |
| **Sampling interval** | To be calculated: Population value / Sample size |
| **Random start** | To be generated |

Expected items in this range include:
- Agent fee payments (~RM 20,680)
- Secretarial fee payments (~RM 20,985)
- Hostel rental payments (~RM 9,800)
- Road tax & insurance payments (~RM 8,340)
- Design fee payments (~RM 7,560)
- Deposit payments (~RM 12,600 aggregate)
- General expense payments (~RM 4,657)

### 4.3 Stratum 3: Items Below Trivial Threshold (Limited/No Testing)

Transactions below {{audit.materiality.trivial_threshold|rm}} are individually immaterial. A small number may be selected for **coverage purposes** only:

| Parameter | Detail |
|-----------|--------|
| **Selection method** | Haphazard / judgmental |
| **Sample size** | 3-5 items for coverage |
| **Purpose** | Verify completeness and classification of small items |

Expected items: bank charges (RM 118.80), water & electricity (RM 63.80), penalty charges (RM 12.35), telephone (RM 621.60).

---

## 5. Testing Procedures

For each selected bank transaction, perform the following:

| # | Procedure | Assertion | ISA Ref |
|---|-----------|-----------|---------|
| 1 | **Agree to bank statement** — verify the transaction appears on the bank statement with matching date and amount | Occurrence, Accuracy | ISA 500 |
| 2 | **Inspect supporting documentation** — invoice, receipt, contract, SPA, board resolution as applicable | Occurrence, Accuracy | ISA 500 |
| 3 | **Verify authorization** — cheque signatory, online banking approval, board approval for large items | Authorization | ISA 500 |
| 4 | **Verify account coding** — correct GL account classification | Classification | ISA 500 |
| 5 | **Verify payee/payer** — confirm identity and relationship (flag related parties) | Occurrence, RPT | ISA 550 |
| 6 | **Verify period** — transaction recorded in correct accounting period | Cut-off | ISA 500 |
| 7 | **Assess business rationale** — is the payment/receipt consistent with the company's operations? | Occurrence | ISA 240 |
| 8 | **For related party payments** — verify terms, board approval, commercial substance | RPT | ISA 550 |

---

## 6. Sample Selection Results

### 6.1 Stratum 1 — Items Above Performance Materiality

| # | Date | Description | Payee/Payer | Amount (RM) | Direction | Agreed to Bank Stmt | Supporting Doc | Auth | Result |
|---|------|-------------|-------------|-------------|-----------|---------------------|---------------|------|--------|
| 1 | | Property acquisition | | | Payment | [ ] | [ ] | [ ] | |
| 2 | | Motor vehicle purchase | | | Payment | [ ] | [ ] | [ ] | |
| 3 | | Advance to related co | | | Payment | [ ] | [ ] | [ ] | |
| 4 | | Holding co fund injection | | | Receipt | [ ] | [ ] | [ ] | |
| 5 | | Director advance | | | Payment | [ ] | [ ] | [ ] | |

### 6.2 Stratum 2 — Systematic Selection

| # | Date | Description | Payee/Payer | Amount (RM) | Direction | Agreed to Bank Stmt | Supporting Doc | Auth | Result |
|---|------|-------------|-------------|-------------|-----------|---------------------|---------------|------|--------|
| 1 | | | | | | [ ] | [ ] | [ ] | |
| 2 | | | | | | [ ] | [ ] | [ ] | |
| 3 | | | | | | [ ] | [ ] | [ ] | |
| ... | | | | | | | | | |

### 6.3 Stratum 3 — Coverage Items

| # | Date | Description | Payee/Payer | Amount (RM) | Direction | Agreed to Bank Stmt | Supporting Doc | Auth | Result |
|---|------|-------------|-------------|-------------|-----------|---------------------|---------------|------|--------|
| 1 | | | | | | [ ] | [ ] | [ ] | |
| 2 | | | | | | [ ] | [ ] | [ ] | |
| 3 | | | | | | [ ] | [ ] | [ ] | |

---

## 7. Assertion Testing Summary

| Assertion | Relevance | Procedure | Risk Level |
|-----------|-----------|-----------|------------|
| **Occurrence** | Bank transactions relate to real events | Agree to bank statement and supporting docs | Moderate |
| **Completeness** | All bank transactions recorded in GL | Reconcile bank statement to GL, review reconciliation | Moderate |
| **Accuracy** | Amounts correctly recorded | Agree amounts per bank statement to GL entries | Moderate |
| **Cut-off** | Transactions in correct period | Review transactions near period end | High |
| **Classification** | Correct account allocation | Review GL coding of selected items | Moderate |
| **Rights & Obligations** | Payments relate to company's obligations | Verify payee and purpose | Moderate |

---

## 8. Evaluation of Results

### 8.1 Summary of Exceptions

| Exception # | Date | Description | Amount (RM) | Nature of Exception | Impact | Projected Misstatement (RM) |
|-------------|------|-------------|-------------|--------------------|---------|-----------------------------|
| | | | | | | |

### 8.2 Evaluation Against Materiality

| Measure | Amount |
|---------|--------|
| Total projected misstatement | RM _______ |
| Performance materiality | {{audit.materiality.performance_materiality|rm}} |
| Planning materiality | {{audit.materiality.planning_materiality|rm}} |
| Trivial threshold | {{audit.materiality.trivial_threshold|rm}} |
| **Conclusion** | [ ] Below trivial — no further action / [ ] Above trivial but below PM — accumulate / [ ] Above PM — extend procedures |

---

## 9. Conclusion

Based on the bank transaction sampling performed:

- [ ] No exceptions were noted. Bank receipts and payments are appropriately supported, authorized, and recorded in the correct period and at the correct amounts.
- [ ] Exceptions were noted as documented above. [Describe impact and further procedures required.]

---

## 10. Cross-References

| Reference | Working Paper |
|-----------|--------------|
| Bank and cash substantive testing | C9 — Cash and Bank Balances |
| Bank reconciliation | C9 — Cash and Bank Balances (Reconciliation) |
| Bank confirmation | T3 — Bank Confirmation Letter |
| Related party transactions | F3 — Related Party Transactions |
| Risk assessment | A4 — Risk Assessment |
| Materiality | A5 — Audit Strategy (Materiality) |
