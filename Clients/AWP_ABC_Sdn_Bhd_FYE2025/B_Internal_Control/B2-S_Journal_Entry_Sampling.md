# B2-S — Journal Entry Sampling (ISA 240)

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

To test the appropriateness of journal entries and other adjustments made in the preparation of the financial statements as required by **ISA 240 (The Auditor's Responsibilities Relating to Fraud in an Audit of Financial Statements)**, paragraphs 32-33.

Management override of controls is a **presumed significant risk** on every audit engagement. Journal entry testing is mandatory regardless of entity size or complexity.

**Cross-reference:** Risk Assessment — A4 (Management Override Risk)

---

## 2. Population Definition

| Parameter | Detail |
|-----------|--------|
| **Population** | All general ledger journal entries for the financial period ending {{company.financial_year_end}} |
| **Source** | General ledger export — ABC SDN BHD - Ledger 31.05.2025.xlsx |
| **Population value (total debits)** | {{metadata.tb_total|rm}} |
| **Period covered** | Incorporation to {{company.financial_year_end}} (maiden financial period) |
| **Number of GL accounts** | 28 accounts per trial balance |
| **Maiden audit note** | As this is the first financial period, ALL entries are effectively "new" — increased scrutiny required |

---

## 3. Sample Size Calculation — Monetary Unit Sampling (MUS)

Per ISA 530, sample size is calculated using the MUS formula:

$$n = \frac{CF \times PV}{TM}$$

Where:

| Variable | Description | Value |
|----------|-------------|-------|
| **CF** | Confidence Factor (risk of material misstatement = HIGH for management override) | 2.31 |
| **PV** | Population Value (total debits from TB) | {{metadata.tb_total|rm}} |
| **TM** | Tolerable Misstatement (performance materiality) | {{audit.materiality.performance_materiality|rm}} |

**Calculation:**

$$n = \frac{2.31 \times {{metadata.tb_total}}}{{{audit.materiality.performance_materiality}}}$$

$$n = \frac{2.31 \times 7,057,586.07}{51,125.00}$$

$$n = \frac{16,303,023.82}{51,125.00}$$

$$n = 319 \text{ (rounded up)}$$

| Result | Value |
|--------|-------|
| **Calculated sample size** | 319 journal entries |
| **Sampling interval** | {{metadata.tb_total}} / 319 = RM 22,124 |

> **Practical consideration:** Given this is a maiden audit of a property/investment holding company with limited transaction volume, the actual number of journal entries in the GL may be significantly fewer than 319. If the total population of journal entries is less than the calculated sample size, **100% testing** of all journal entries shall be performed.

---

## 4. Selection Criteria — Risk-Based Flagging

In addition to systematic MUS selection, the following **high-risk journal entry characteristics** are specifically targeted per ISA 240.A44:

### 4.1 Mandatory Flag Criteria

| # | Flag Criteria | ISA 240 Rationale | Selection Method |
|---|--------------|-------------------|------------------|
| 1 | **Round amounts exceeding RM 10,000** | Fabricated entries tend to be in round amounts | Filter: Amount = round number AND > RM 10,000 |
| 2 | **Entries posted by management / directors** | Management override risk — director Tan Leng Zai has operational involvement | Filter: Posted by = Director / Management |
| 3 | **Manual journal vouchers (JV)** | Manual entries bypass system controls | Filter: Source document type = JV / Manual |
| 4 | **Entries near period end (May 2025)** | Window dressing, earnings management | Filter: Date between 01/05/2025 and 31/05/2025 |
| 5 | **Entries with no description / narration** | Lack of audit trail, potential concealment | Filter: Description field = blank or generic |
| 6 | **Entries to unusual account combinations** | Unexpected debit/credit pairings may indicate manipulation | Filter: Revenue/expense to BS accounts, or vice versa |
| 7 | **Entries posted on weekends / public holidays** | Unusual timing may indicate unauthorized access | Filter: Day of week = Saturday/Sunday |
| 8 | **Entries affecting related party accounts** | Significant risk area — accounts 450-xxxx | Filter: Account codes 450-0000, 450-0002, 450-0003 |

### 4.2 Entity-Specific High-Risk Areas

Given the nature of {{company.name}} as a property/investment holding company in its maiden year:

| Focus Area | Accounts | Risk |
|------------|----------|------|
| **Property acquisition entries** | 200-1000, 200-4000 | Large value, capitalisation vs expense judgment |
| **Related party fund flows** | 450-0000, 450-0002, 450-0003 | RM 6.97M from holding co, RM 3.91M to related co — transfer pricing, substance |
| **Cash movements** | 310-1000, 320-0000 | All cash flows through single RHB account |
| **Year-end adjustments** | All accounts | Depreciation, accruals, reclassifications |

---

## 5. Sample Selection Results

### 5.1 MUS Systematic Selection

| Sample # | Date | Account Code | Description | Debit (RM) | Credit (RM) | Flag Criteria Met | Tested | Result |
|----------|------|-------------|-------------|-----------|------------|-------------------|--------|--------|
| 1 | | | | | | | [ ] | |
| 2 | | | | | | | [ ] | |
| 3 | | | | | | | [ ] | |
| ... | | | | | | | | |

> **Instruction to preparer:** Populate the above table from the GL export. Apply the sampling interval of RM 22,124 using systematic selection with a random start. If total entries < 319, test 100% of entries.

### 5.2 Judgmental / Flagged Items (Non-Statistical)

In addition to the MUS sample, ALL entries meeting the flag criteria in Section 4.1 must be tested regardless of whether they fall within the MUS sample:

| Flag # | Date | Account Code | Description | Amount (RM) | Flag Criteria | Tested | Result |
|--------|------|-------------|-------------|-------------|---------------|--------|--------|
| F1 | | | | | | [ ] | |
| F2 | | | | | | [ ] | |
| ... | | | | | | | |

---

## 6. Testing Procedures

For each selected journal entry, perform the following:

| # | Procedure | ISA Reference |
|---|-----------|---------------|
| 1 | Verify the journal entry is supported by **adequate documentation** (invoice, contract, bank statement, board resolution) | ISA 500 |
| 2 | Verify the **accounting treatment** is appropriate under MPERS | ISA 500 |
| 3 | Verify **proper authorization** — who approved the entry? | ISA 240.32 |
| 4 | Verify the **business rationale** is reasonable and consistent with entity activities | ISA 240.32(a) |
| 5 | Assess whether the entry was made to **appropriate accounts** (debit and credit logic) | ISA 240.A44 |
| 6 | For entries affecting **related party accounts**, verify terms, board approval, and commercial substance | ISA 550 |
| 7 | For entries affecting **estimates** (depreciation, accruals), verify calculation methodology | ISA 540 |
| 8 | Confirm the entry was posted in the **correct period** | ISA 240.32(b) |

---

## 7. Assertion Testing Summary

| Assertion | Relevance | Procedure | Risk Level |
|-----------|-----------|-----------|------------|
| **Occurrence** | Journal entries relate to real transactions | Trace to supporting documents | High |
| **Completeness** | All transactions recorded | Reconcile GL to TB totals | Moderate |
| **Accuracy** | Amounts correctly recorded | Recalculate, agree to source docs | High |
| **Cut-off** | Entries in correct period | Review dates vs. transaction dates | High |
| **Classification** | Correct account allocation | Review account coding logic | Moderate |
| **Authorization** | Proper approval obtained | Inspect approval evidence | High |

---

## 8. Evaluation of Results

### 8.1 Summary of Exceptions

| Exception # | Entry Date | Account | Amount (RM) | Nature of Exception | Impact | Projected Misstatement (RM) |
|-------------|-----------|---------|-------------|--------------------|---------|-----------------------------|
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

Based on the journal entry testing performed:

- [ ] No exceptions were noted. Journal entries are appropriately supported, authorized, and recorded in the correct period. No evidence of management override of controls was identified.
- [ ] Exceptions were noted as documented above. [Describe impact and further procedures required.]

**Fraud risk assessment conclusion:**
The presumed risk of management override of controls under ISA 240 has been addressed through this journal entry testing. [To be completed based on results.]

---

## 10. Cross-References

| Reference | Working Paper |
|-----------|--------------|
| Risk assessment — management override | A4 — Risk Assessment |
| Journal entry testing procedures | B2 — Journal Entry Testing |
| Fraud risk assessment | A4 — Risk Assessment (Fraud Risks) |
| Materiality | A5 — Audit Strategy (Materiality) |
| Related party transactions | F3 — Related Party Transactions |
