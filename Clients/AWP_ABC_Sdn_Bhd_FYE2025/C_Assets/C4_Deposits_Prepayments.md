# C4 - Deposits and Prepayments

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

To obtain sufficient appropriate audit evidence that deposits and prepayments as presented in the statement of financial position:
- **Exist** at the reporting date and represent valid future economic benefits
- Are **complete** — all deposits and prepayments are recorded
- Are **accurately** measured at the amounts recoverable or applicable to future periods
- Are **properly classified** between deposits (refundable) and prepayments (amortisable)
- The entity has **rights** to recover/utilise these amounts

**Cross-reference:** Risk assessment A4, Materiality assessment (PM: {{audit.materiality.performance_materiality|rm}})

## 2. Materiality Assessment

| Measure | Amount | Comment |
|---------|--------|---------|
| Total deposits & prepayments | {{sofp.deposits_and_prepayments|rm}} | **Below PM** — individually immaterial |
| Planning materiality | {{audit.materiality.planning_materiality|rm}} | |
| Performance materiality | {{audit.materiality.performance_materiality|rm}} | |
| Trivial threshold | {{audit.materiality.trivial_threshold|rm}} | |
| Balance as % of total assets | {{sofp.deposits_and_prepayments}} / {{sofp.total_assets}} = 0.2% | Immaterial individually but tested for completeness |

**Assessment:** The balance of {{sofp.deposits_and_prepayments|rm}} is below planning materiality. However, deposits and prepayments are tested to ensure proper classification, existence, and to identify any items that should be expensed or impaired.

## 3. Lead Schedule

| Category | Amount |
|----------|--------|
| Deposits | {{sofp.deposits|rm}} |
| Prepayments | {{sofp.prepayments|rm}} |
| **Total** | **{{sofp.deposits_and_prepayments|rm}}** |

TB Code: 340-0000 — Deposit & Prepayment: {{sofp.deposits_and_prepayments|rm}} (Dr)

---

## 4. Detailed Listing — Deposits

| # | Description | Amount (RM) | Category | Refundable? | Evidence |
|---|-------------|------------|----------|-------------|----------|
| 1 | Elegant — Deposit of Professional Advisory Fee | 6,000.00 | Deposit | Yes | [Verify to agreement/invoice] |
| 2 | Security Deposit for Renovation — Perbadanan Pengurusan Presint 1 Eko Botanic | 3,000.00 | Deposit | Yes | [Verify to receipt/agreement] |
| 3 | Deposit for Connection Water Meter — No.1 | 100.00 | Deposit | Yes | [Verify to receipt] |
| 4 | Security Deposit for Block C 08-01 Nusa Height Apartment | 2,800.00 | Deposit | Yes | [Verify to tenancy agreement] |
| 5 | Utility Deposit for Block C 08-01 | 700.00 | Deposit | Yes | [Verify to utility receipt] |
| | **Total Deposits** | **12,600.00** | | | |

### 4.1 Testing Procedures — Deposits

| # | Procedure | Status | Result |
|---|-----------|--------|--------|
| 1 | **Vouch to supporting documents** — Inspect invoices, agreements, or receipts for each deposit | [PENDING] | [TO BE COMPLETED] |
| 2 | **Verify recoverability** — Confirm deposits are refundable upon termination of respective arrangements | [PENDING] | [TO BE COMPLETED] |
| 3 | **Assess classification** — Confirm all items are correctly classified as deposits (refundable) rather than expenses | [PENDING] | [See assessment below] |
| 4 | **Related party check** — Verify if Elegant Advisory is a related party | [PENDING] | [TO BE CONFIRMED] |
| 5 | **Nusa Height Apartment** — Verify nature of the rental arrangement and company's interest in Block C 08-01 | [PENDING] | [The company appears to hold a rental unit — verify purpose (staff hostel? investment?). Note: hostel rental of {{soci.expenses_detail.hostel_rental|rm}} recorded in P&L.] |

### 4.2 Deposit Classification Assessment

| Item | Classification | Assessment |
|------|---------------|------------|
| Elegant advisory deposit (RM6,000) | Deposit — refundable upon termination | Appropriate — verify terms of engagement |
| Renovation security deposit (RM3,000) | Deposit — refundable upon restoration | Appropriate — common for management corporation |
| Water meter deposit (RM100) | Deposit — refundable | Appropriate — standard utility deposit |
| Nusa Height security deposit (RM2,800) | Deposit — refundable upon end of tenancy | Appropriate — verify tenancy agreement |
| Nusa Height utility deposit (RM700) | Deposit — refundable | Appropriate — standard utility deposit |

---

## 5. Detailed Listing — Prepayments

| # | Description | Amount (RM) | Period Covered | Months Prepaid | Evidence |
|---|-------------|------------|---------------|----------------|----------|
| 1 | Elegant — Retainer Fee Jun - Oct 2025 | 810.00 | Jun – Oct 2025 (5 months) | 5 months | [Verify to retainer agreement] |
| 2 | Quit Rent — No.1, Jalan Eko Botani 2/12 Jun - Dec 2025 | 576.33 | Jun – Dec 2025 (7 months) | 7 months | [Verify to quit rent notice/receipt] |
| 3 | Assessment Tax — No.1, Jalan Eko Botani 2/12 Jun 2025 | 100.83 | Jun 2025 (1 month) | 1 month | [Verify to assessment notice] |
| 4 | Eco Maintenance & Sinking Fund Jun 2025 | 333.96 | Jun 2025 (1 month) | 1 month | [Verify to management fee invoice] |
| | **Total Prepayments** | **1,821.12** | | | |

### 5.1 Testing Procedures — Prepayments

| # | Procedure | Status | Result |
|---|-----------|--------|--------|
| 1 | **Vouch to supporting documents** — Inspect invoices, notices, or agreements for each prepayment | [PENDING] | [TO BE COMPLETED] |
| 2 | **Verify period allocation** — Confirm the prepayment relates to periods after {{company.financial_year_end}} | [PENDING] | [See assessment below] |
| 3 | **Recalculate** — Independently compute the prepaid portion based on total cost and coverage period | [PENDING] | [See recalculation below] |
| 4 | **Verify expense recognition** — Confirm the corresponding expense for the current period has been recognised in P&L | [PENDING] | [Cross-check with admin expenses] |

### 5.2 Prepayment Recalculation

| Item | Total Paid | Period Covered | Current Period Expense | Prepaid Portion (Post-YE) | Per Books | Diff |
|------|-----------|---------------|----------------------|--------------------------|-----------|------|
| Retainer Fee | [VERIFY TOTAL] | [VERIFY PERIOD] | [COMPUTE] | RM810.00 (Jun-Oct) | 810.00 | [COMPUTE] |
| Quit Rent | [VERIFY TOTAL] | Calendar year 2025 | [Jan-May portion] | RM576.33 (Jun-Dec) | 576.33 | [COMPUTE] |
| Assessment Tax | [VERIFY TOTAL] | [Half-yearly?] | [Current portion] | RM100.83 (Jun) | 100.83 | [COMPUTE] |
| Maintenance Fee | [VERIFY TOTAL] | Monthly | [Current month] | RM333.96 (Jun) | 333.96 | [COMPUTE] |

**Note:** Quit rent and assessment are consistent with property ownership at No.1, Jalan Eko Botani 2/12 (see C1). Maintenance and sinking fund expense of {{soci.expenses_detail.maintenance_sinking_fund|rm}} recorded in P&L is consistent with property holding.

---

## 6. Assertion-Level Testing Summary

| Assertion | Risk | Procedures | Result |
|-----------|------|-----------|--------|
| **Existence** | Low | Vouch deposits to agreements/receipts, prepayments to invoices/notices | [PENDING] |
| **Rights & Obligations** | Low | Verify company is the depositor/payer, entitled to refund or future benefit | [PENDING] |
| **Completeness** | Low | Review GL for unrecorded deposits/prepayments, scan for expenses that may contain prepaid elements | [No omissions identified from GL review] |
| **Accuracy/Valuation** | Low | Recalculate prepayment amounts, assess recoverability of deposits | [PENDING — recalculation in progress] |
| **Classification** | Low | Verify deposits (refundable) vs prepayments (amortisable) vs expenses | [Classification appears appropriate] |
| **Cut-off** | Low | Verify prepayments relate to post-year-end periods | [All items relate to periods after 31 May 2025] |

## 7. Evidence Evaluation

| Evidence Type | Source | Reliability | Obtained? |
|---------------|--------|-------------|-----------|
| Deposit receipts/agreements | External | High | [PENDING] |
| Tenancy agreement (Nusa Height) | External | High | [PENDING] |
| Quit rent/assessment notices | External (local council) | High | [PENDING] |
| Maintenance fee invoices | External (management corp) | High | [PENDING] |
| Retainer agreement (Elegant) | External | High | [PENDING] |
| GL and TB | Internal | Moderate | [OBTAINED] |

## 8. Outstanding Matters

| # | Item | Priority | Status |
|---|------|----------|--------|
| 1 | Supporting documents for all 5 deposit items | Moderate | PBC requested |
| 2 | Elegant Advisory retainer agreement | Moderate | PBC requested |
| 3 | Tenancy agreement for Nusa Height Block C 08-01 | Moderate | PBC requested |
| 4 | Quit rent and assessment notices/receipts | Low | PBC requested |
| 5 | Clarify nature of Nusa Height rental (staff hostel or investment?) | Low | Query raised |

## 9. Conclusion

Based on the audit procedures performed:

1. **Total balance of {{sofp.deposits_and_prepayments|rm}}** is below planning materiality ({{audit.materiality.planning_materiality|rm}}) and is individually immaterial to the financial statements.

2. **Deposits ({{sofp.deposits|rm}})** comprise five items relating to property and advisory arrangements. All appear to be genuinely refundable deposits appropriately classified as current assets.

3. **Prepayments ({{sofp.prepayments|rm}})** comprise four items relating to property-related expenses and professional fees prepaid beyond the year end. Period allocations appear reasonable based on the coverage periods identified.

4. **Classification** — The split between deposits and prepayments appears appropriate. No items require reclassification to expenses or other categories.

**Subject to satisfactory completion of the vouching procedures above, the deposits and prepayments balance of {{sofp.deposits_and_prepayments|rm}} appears to be fairly stated in accordance with MPERS.**

| **Prepared by** | {{audit.preparer}} | **Date** | {{current_date}} |
|---|---|---|---|
| **Reviewed by** | {{audit.reviewer}} | **Date** | |
