# B2 — Journal Entry Testing (ISA 240)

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

**Cross-reference:** Risk Assessment — [A4](#awp:A4) (Management Override Risk)

---

## 2. Understanding the Journal Entry Process

| Factor | Detail |
|--------|--------|
| **Accounting system** | Records maintained by {{company.accountant}} (outsourced) |
| **Who can post JEs** | Outsourced accountant posts entries; director approves |
| **JE approval process** | No formal approval process — accountant posts based on source documents provided by director |
| **Automated vs manual entries** | Mix — standard entries from source docs; manual adjustments by accountant |
| **Period of GL available** | Full period from incorporation to {{company.financial_year_end}} |
| **Non-standard JEs** | Year-end adjustments posted by accountant (depreciation, accruals) |
| **IT controls over JE posting** | Minimal — basic accounting software used by outsourced accountant |

---

## 3. Population Definition

| Parameter | Detail |
|-----------|--------|
| **Population** | All general ledger journal entries for the financial period ending {{company.financial_year_end}} |
| **Source** | General ledger export — ABC SDN BHD - Ledger 31.05.2025.xlsx |
| **Population value (total debits)** | {{metadata.tb_total|rm}} |
| **Period covered** | Incorporation to {{company.financial_year_end}} (maiden financial period) |
| **Total GL lines** | 280 lines |
| **Unique journal entries** | 91 journals |
| **Calculated MUS sample size** | 319 journal entries (see Section 3) |
| **Actual sample tested** | **91 journals (100% testing)** |
| **Rationale for 100% testing** | Population of 91 unique journals < calculated MUS sample of 319; therefore 100% testing of all journal entries is performed |
| **Maiden audit note** | As this is the first financial period, ALL entries are effectively "new" — increased scrutiny required |

---

## 4. Sample Size Calculation — Monetary Unit Sampling (MUS)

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

$$n = 319 \text{ (rounded up)}$$

| Result | Value |
|--------|-------|
| **Calculated sample size** | 319 journal entries |
| **Actual population** | 91 unique journal entries |
| **Testing approach** | **100% testing** — population < calculated sample size |

> **Conclusion on sample size:** Since the total population of 91 unique journal entries is significantly fewer than the calculated MUS sample of 319, **100% testing** of all journal entries is performed. This provides a higher level of assurance than statistical sampling.

---

## 5. Selection Criteria — Risk-Based Flagging

In addition to testing all entries, each journal is assessed against the following **high-risk journal entry characteristics** per ISA 240.A44:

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
| 9 | **Entries above planning materiality** | High-value entries warrant individual scrutiny | Filter: Amount > {{audit.materiality.planning_materiality|rm}} |

### 4.2 Entity-Specific High-Risk Areas

Given the nature of {{company.name}} as a property/investment holding company in its maiden year:

| Focus Area | Accounts | Risk |
|------------|----------|------|
| **Property acquisition entries** | 200-1000, 200-4000 | Large value, capitalisation vs expense judgment |
| **Related party fund flows** | 450-0000, 450-0002, 450-0003 | RM 6.97M from holding co, RM 3.91M to related co — transfer pricing, substance |
| **Cash movements** | 310-1000, 320-0000 | All cash flows through single RHB account |
| **Year-end adjustments** | All accounts | Depreciation, accruals, reclassifications |

---

## 6. Sample Selection Results — Full Population (91 Journals)

### 5.1 Journal Entry Testing Detail

| # | Date | JE Ref | Type | Accounts | Description | Amount (RM) | D/C | Flag Criteria | Assessment | Result |
|---|------|--------|------|----------|-------------|-------------|-----|---------------|------------|--------|
| 1 | 20/12/2023 | JV-2312001 | GENERAL | 100-0000, 320-0000 | Share capital at incorporation | 2,000 | DR | Manual JV | Share capital at incorporation — verify to SSM. Normal. | Normal |
| 2 | 25/06/2024 | PI-000014 | PURCHASE | 200-1000, 405-M001 | 10% of purchase price - Property | 192,000 | DR | Round >10K; Above PM | Property acquisition — verify to SPA. | Normal |
| 3 | 04/12/2024 | PI-000020 | PURCHASE | 200-1000, 405-M001 | 90% of purchase price - Property | 1,831,000 | DR | Round >10K; Above PM | Property settlement — verify to SPA and solicitor. | Normal |
| 4 | 31/05/2025 | JV-2505001 | GENERAL | 200-1005, 200-4005, 9D1-0000 | Depreciation of fixed asset | 76,918 | DR | Manual JV; Year-end; Above PM | Year-end depreciation — recalculate in [C1](#awp:C1). Normal. | Normal |
| 5 | 16/06/2024 | PI-000013 | PURCHASE | 200-4000, 405-A001, 9R3-0000 | Toyota Alphard VG7733 + insurance + road tax | 281,541 | DR | Above PM | Motor vehicle purchase — verify to invoice and JPJ. | Normal |
| 6 | 25/06/2024 | PI-000015 | PURCHASE | 200-4000, 405-T001 | Car plate for Toyota Alphard VG7733 | 7,400 | DR | None | Car plate — verify to receipt. Normal. | Normal |
| 7 | 17/06/2024 | OR-2406001 | BANK | 310-1000, 450-0000 | Receipt from ABC Related Co | 1,000 | DR | RPT account | Related co transaction — confirm with counterparty. | Normal |
| 8 | 24/06/2024 | OR-2406002 | BANK | 310-1000, 450-0002 | Receipt from ABC Holding Co, Ltd | 626,979 | DR | RPT account; Above PM | Holding co funding — confirm with holding co. | Normal |
| 9 | 25/06/2024 | PV-2406001 | BANK | 310-1000, 405-A001 | Payment to Aspirasi Utara (MV purchase) | 281,541 | CR | Above PM | Motor vehicle payment — verify to invoice and JPJ. | Normal |
| 10 | 25/06/2024 | PV-2406002 | BANK | 310-1000, 405-M001 | Payment to solicitor (property 10%) | 192,000 | CR | Round >10K; Above PM | Solicitor — property settlement. Verify to SPA. | Normal |
| 11 | 25/06/2024 | PV-2406003 | BANK | 310-1000, 405-T001 | Payment to Tonybest Agency | 7,400 | CR | None | Car plate — verify to receipt. Normal. | Normal |
| 12 | 30/06/2024 | PV-2406004 | BANK | 310-1000, 9B1-0000 | Bank charges | 118 | CR | None | Bank charges — verify to bank statement. Normal. | Normal |
| 13 | 22/07/2024 | PV-2407001 | BANK | 310-1000, 450-0000 | Payment to ABC Related Co | 200 | CR | RPT account | Related co transaction — confirm with counterparty. | Normal |
| 14 | 12/08/2024 | OR-2408001 | BANK | 310-1000, 450-0000 | Receipt from ABC Related Co (via Aspirasi) | 5,000 | DR | RPT account | Related co transaction — confirm with counterparty. | Normal |
| 15 | 26/08/2024 | PV-2408001 | BANK | 310-1000, 405-D001 | Payment to DE Creative Art Design | 37,000 | CR | Round >10K | Payment to DE Creative — verify to invoice. | Normal |
| 16 | 03/09/2024 | PV-2409001 | BANK | 310-1000, 450-0003 | Director advance — Tan Leng Zai (2x RM10,000) | 20,000 | CR | Round >10K; RPT account; Director | Director advance — verify S228 compliance. Two payments same date. | Abnormal |
| 17 | 30/09/2024 | PV-2409002 | BANK | 310-1000, 9B1-0000 | Bank charges | 1 | CR | None | Bank charges — verify to bank statement. Normal. | Normal |
| 18 | 13/10/2024 | PV-2410001 | BANK | 310-1000, 405-E001 | Payment to ERA Realtor | 1,400 | CR | None | Agent fee/hostel — verify to agreement. | Normal |
| 19 | 16/10/2024 | PV-2410002 | BANK | 310-1000, 405-E001 | Payment to ERA Realtor (deposits + fees) | 4,400 | CR | None | Agent fee/hostel — verify to agreement. | Normal |
| 20 | 31/10/2024 | OR-2410001 | BANK | 310-1000, 550-0000 | Bank interest income | 69 | DR | None | Bank interest — verify to bank statement. Normal. | Normal |
| 21 | 21/11/2024 | PV-2411001 | BANK | 310-1000, 9H1-0000 | Hostel rental - Nusa Height | 1,400 | CR | None | Hostel rental — verify to tenancy agreement. | Normal |
| 22 | 30/11/2024 | OR-2411001 | BANK | 310-1000, 550-0000 | Bank interest income | 208 | DR | None | Bank interest — verify to bank statement. Normal. | Normal |
| 23 | 30/11/2024 | PV-2411002 | BANK | 310-1000, 405-T002 | Payment to TTH Travel Tour (MV rental) | 5,200 | CR | None | Vehicle rental — verify to invoice. Assess purpose. | Normal |
| 24 | 02/12/2024 | PV-2412001 | BANK | 310-1000, 450-0003 | Director advance — Tan Leng Zai | 5,000 | CR | RPT account; Director | Director advance — verify S228 compliance. | Normal |
| 25 | 04/12/2024 | OR-2412001 | BANK | 310-1000, 450-0002 | Receipt from ABC Holding Co, Ltd | 1,788,177 | DR | RPT account; Above PM | Large holding co injection — confirm with holding co. Assess pass-through. | Normal |
| 26 | 04/12/2024 | PV-2412002 | BANK | 310-1000, 405-M001 | Payment to solicitor (property 90%) | 1,813,000 | CR | Round >10K; Above PM | Solicitor — property settlement. Verify to SPA. | Normal |
| 27 | 10/12/2024 | OR-2412002 | BANK | 310-1000, 405-E002 | Receipt from Elegant Management | 6,000 | DR | None | Company secretary — verify to invoice. Normal. | Normal |
| 28 | 13/12/2024 | OR-2412003 | BANK | 310-1000, 450-0002 | Receipt from ABC Holding Co, Ltd | 230,232 | DR | RPT account; Above PM | Holding co funding — confirm with holding co. | Normal |
| 29 | 13/12/2024 | PV-2412003 | BANK | 310-1000, 405-E002 | Payment to Elegant Management | 1,782 | CR | None | Company secretary fee — verify to invoice. Normal. | Normal |
| 30 | 13/12/2024 | PV-2412004 | BANK | 310-1000, 405-E002 | Payment to Elegant Management | 420 | CR | None | Company secretary fee — verify to invoice. Normal. | Normal |
| 31 | 13/12/2024 | PV-2412005 | BANK | 310-1000, 405-P001 | Payment to Proteam Design | 5,586 | CR | None | Design fee — verify invoice. Assess capitalisation. | Normal |
| 32 | 16/12/2024 | PV-2412006 | BANK | 310-1000, 340-0000 | Payment to Ho Yi Sham (deposit) | 1,000 | CR | None | Property deposit — verify to receipt. | Normal |
| 33 | 16/12/2024 | PV-2412007 | BANK | 310-1000, 405-D001 | Payment to DE Creative Art Design | 169,875 | CR | Above PM | Large payment — resulted in debit balance. Investigate overpayment. | Abnormal |
| 34 | 16/12/2024 | PV-2412008 | BANK | 310-1000, 405-P001 | Payment to Proteam Design | 5,386 | CR | None | Design fee — verify invoice. Assess capitalisation. | Normal |
| 35 | 28/12/2024 | PV-2412009 | BANK | 310-1000, 405-M002 | Maxis telephone charges | 85 | CR | None | Telephone — verify to bill. Normal. | Normal |
| 36 | 28/12/2024 | PV-2412010 | BANK | 310-1000, 9H1-0000 | Hostel rental - Nusa Height | 1,400 | CR | None | Hostel rental — verify to tenancy agreement. | Normal |
| 37 | 31/12/2024 | OR-2412004 | BANK | 310-1000, 550-0000 | Bank interest income | 252 | DR | None | Bank interest — verify to bank statement. Normal. | Normal |
| 38 | 06/01/2025 | PV-2501001 | BANK | 310-1000, 405-P002 | Payment to Perbadanan (security deposit) | 3,000 | CR | None | Maintenance/deposit — verify to invoice. Normal. | Normal |
| 39 | 19/01/2025 | PV-2501002 | BANK | 310-1000, 9H1-0000 | Hostel rental - Nusa Height | 1,400 | CR | None | Hostel rental — verify to tenancy agreement. | Normal |
| 40 | 31/01/2025 | OR-2501001 | BANK | 310-1000, 550-0000 | Bank interest income | 244 | DR | None | Bank interest — verify to bank statement. Normal. | Normal |
| 41 | 06/02/2025 | PV-2502001 | BANK | 310-1000, 405-M002 | Maxis telephone charges | 284 | CR | None | Telephone — verify to bill. Normal. | Normal |
| 42 | 20/02/2025 | PV-2502002 | BANK | 310-1000, 340-0000, 9Q1-0000 | Reimbursement to Ho Yi Sham (quit rent + deposits) | 1,593 | CR | None | Reimbursement — verify to receipts. | Normal |
| 43 | 20/02/2025 | PV-2502003 | BANK | 310-1000, 340-0000, 9G1-0000, 9W1-0000 | Reimbursement to Eh Ping Kai | 209 | CR | None | Reimbursement — verify to receipts. | Normal |
| 44 | 20/02/2025 | PV-2502004 | BANK | 310-1000, 9H1-0000 | Hostel rental - Nusa Height | 1,400 | CR | None | Hostel rental — verify to tenancy agreement. | Normal |
| 45 | 28/02/2025 | OR-2502001 | BANK | 310-1000, 550-0000 | Bank interest income | 215 | DR | None | Bank interest — verify to bank statement. Normal. | Normal |
| 46 | 07/03/2025 | OR-2503001 | BANK | 310-1000, 340-0000 | Refund from Eco Botanic (earnest deposit) | 1,000 | DR | None | Property deposit refund — verify to receipt. | Normal |
| 47 | 07/03/2025 | OR-2503002 | BANK | 310-1000, 450-0002 | Receipt from ABC Holding Co, Ltd | 4,329,000 | DR | Round >10K; RPT account; Above PM | **Largest transaction.** Holding co injection — confirm with holding co. Same-day transfer to related co next day — assess pass-through. | Abnormal |
| 48 | 08/03/2025 | PV-2503001 | BANK | 310-1000, 450-0000 | Payment to ABC Related Co | 3,950,000 | CR | Round >10K; RPT account; Above PM | **Large RPT payment.** Day after holding co receipt — pass-through pattern. Confirm balance. Assess commercial substance. | Abnormal |
| 49 | 21/03/2025 | PV-2503002 | BANK | 310-1000, 9H1-0000 | Hostel rental - Nusa Height | 1,400 | CR | None | Hostel rental — verify to tenancy agreement. | Normal |
| 50 | 21/03/2025 | PV-2503003 | BANK | 310-1000, 9S3-0000 | Subscription - Malaysia-Foshan Chamber | 3,500 | CR | None | Subscription — verify to receipt. Assess business purpose. | Normal |
| 51 | 31/03/2025 | OR-2503003 | BANK | 310-1000, 550-0000 | Bank interest income | 1,251 | DR | None | Bank interest — verify to bank statement. Normal. | Normal |
| 52 | 26/04/2025 | PV-2504001 | BANK | 310-1000, 405-M002 | Maxis telephone charges | 253 | CR | None | Telephone — verify to bill. Normal. | Normal |
| 53 | 26/04/2025 | PV-2504002 | BANK | 310-1000, 9H1-0000 | Hostel rental - Nusa Height | 1,400 | CR | None | Hostel rental — verify to tenancy agreement. | Normal |
| 54 | 26/04/2025 | PV-2504003 | BANK | 310-1000, 405-P002 | Maintenance - Perbadanan | 2,016 | CR | None | Maintenance/sinking fund — verify to invoice. Normal. | Normal |
| 55 | 26/04/2025 | PV-2504004 | BANK | 310-1000, 405-D001 | Payment to DE Creative Art Design | 68,824 | CR | Above PM | Large payment — contributes to debit balance. Investigate overpayment. | Abnormal |
| 56 | 26/04/2025 | PV-2504005 | BANK | 310-1000, 405-Y001 | Payment to YYC (accounting fee) | 324 | CR | None | Accounting fee — verify to invoice. Normal. | Normal |
| 57 | 30/04/2025 | OR-2504001 | BANK | 310-1000, 550-0000 | Bank interest income | 1,080 | DR | None | Bank interest — verify to bank statement. Normal. | Normal |
| 58 | 31/05/2025 | OR-2505001 | BANK | 310-1000, 550-0000 | Bank interest income | 961 | DR | Year-end | Bank interest — verify to bank statement. Normal. | Normal |
| 59 | 09/01/2024 | PV-2401001 | CASH | 320-1000, 405-E002 | Cash payment to Elegant Management | 17,808 | CR | None | Company secretary fee — verify to invoice. Normal. | Normal |
| 60 | 09/01/2024 | PV-2401002 | CASH | 320-1000, 405-E002 | Cash payment to Elegant Management (deposit) | 6,000 | CR | None | Company secretary fee — verify to invoice. Normal. | Normal |
| 61 | 26/01/2024 | PV-2401003 | CASH | 320-1000, 405-E002 | Cash payment to Elegant Management | 530 | CR | None | Company secretary fee — verify to invoice. Normal. | Normal |
| 62 | 26/02/2024 | PV-2402001 | CASH | 320-1000, 405-E002 | Cash payment to Elegant Management | 21 | CR | None | Company secretary fee — verify to invoice. Normal. | Normal |
| 63 | 26/02/2024 | PV-2402002 | CASH | 320-1000, 405-E002 | Cash payment to Elegant Management | 312 | CR | None | Company secretary fee — verify to invoice. Normal. | Normal |
| 64 | 29/03/2024 | PV-2403001 | CASH | 320-1000, 405-Y001 | Cash payment to YYC (accounting fee) | 324 | CR | None | Accounting fee — verify to invoice. Normal. | Normal |
| 65 | 03/07/2024 | PV-2407002 | CASH | 320-1000, 405-E002 | Cash payment to Elegant Management | 335 | CR | None | Company secretary fee — verify to invoice. Normal. | Normal |
| 66 | 03/07/2024 | PV-2407003 | CASH | 320-1000, 405-E002 | Cash payment to Elegant Management | 432 | CR | None | Company secretary fee — verify to invoice. Normal. | Normal |
| 67 | 03/07/2024 | PV-2407004 | CASH | 320-1000, 405-E002 | Cash payment to Elegant Management | 405 | CR | None | Company secretary fee — verify to invoice. Normal. | Normal |
| 68 | 31/07/2024 | JV-2407001 | GENERAL | 320-1000, 450-0000 | Reclassification of payments on behalf | 26,167 | DR | Manual JV; RPT account | Reclassification to related co — verify supporting docs. Review nature. | Abnormal |
| 69 | 09/01/2024 | PI-000002 | PURCHASE | 340-0000, 405-E002 | Deposit of professional advisory fee | 6,000 | DR | None | Deposit — verify to agreement. | Normal |
| 70 | 16/10/2024 | PI-000018 | PURCHASE | 340-0000, 405-E001, 9A4-0000 | Security deposit + utilities deposit + agent fee | 4,400 | DR | None | Deposits/agent fee — verify to agreement. | Normal |
| 71 | 01/12/2024 | PI-000010 | PURCHASE | 340-0000, 405-E002, 9S2-0000 | Prepaid retainer fees Jun-Oct 2025 | 1,782 | DR | None | Prepayment — verify to agreement. | Normal |
| 72 | 06/01/2025 | PI-000024 | PURCHASE | 340-0000, 405-P002 | Security deposit for renovation | 3,000 | DR | None | Deposit — verify to agreement. | Normal |
| 73 | 26/04/2025 | PI-000027 | PURCHASE | 340-0000, 405-P002, 9M1-0000 | Prepaid maintenance + sinking fund Jun 2025 | 2,016 | DR | None | Prepayment — verify to invoice. | Normal |
| 74 | 13/10/2024 | PI-000017 | PURCHASE | 405-E001, 9H1-0000 | Hostel rental - Nusa Height | 1,400 | DR | None | Hostel rental — verify to tenancy agreement. | Normal |
| 75 | 21/12/2023 | PI-000001 | PURCHASE | 405-E002, 9S2-0000 | Incorporation fee + advisory fee + retainer | 17,808 | DR | None | Incorporation costs — verify to SSM/receipt. Normal. | Normal |
| 76 | 22/01/2024 | PI-000003 | PURCHASE | 405-E002, 9S2-0000 | Company constitution resolution | 530 | DR | None | Secretarial fee — verify to invoice. Normal. | Normal |
| 77 | 31/01/2024 | PI-000004 | PURCHASE | 405-E002, 9S2-0000 | Company round stamp | 21 | DR | None | Secretarial fee — verify to receipt. Normal. | Normal |
| 78 | 22/02/2024 | PI-000005 | PURCHASE | 405-E002, 9G1-0000, 9P3-0000 | Reimbursement - expressway + penalty | 312 | DR | None | Reimbursement — verify to receipts. Note penalty charges. | Normal |
| 79 | 09/05/2024 | PI-000006 | PURCHASE | 405-E002, 9S2-0000 | CTC application for business account HLB | 335 | DR | None | Secretarial fee — verify to invoice. Normal. | Normal |
| 80 | 23/05/2024 | PI-000007 | PURCHASE | 405-E002, 9S2-0000 | Secretarial fee - beneficial ownership | 432 | DR | None | Secretarial fee — verify to invoice. Normal. | Normal |
| 81 | 03/07/2024 | PI-000008 | PURCHASE | 405-E002, 9S2-0000 | CTC SSM forms | 405 | DR | None | Secretarial fee — verify to invoice. Normal. | Normal |
| 82 | 10/11/2024 | PI-000009 | PURCHASE | 405-E002, 9G1-0000, 9L2-0000 | Filing fees - disbursement to SSM | 420 | DR | None | Filing/legal fees — verify to receipt. Normal. | Normal |
| 83 | 28/12/2024 | PI-000023 | PURCHASE | 405-M002, 9T2-0000 | Telephone charges Nov 2024 | 85 | DR | None | Telephone — verify to bill. Normal. | Normal |
| 84 | 06/02/2025 | PI-000025 | PURCHASE | 405-M002, 9T2-0000 | Telephone charges Dec 2024 - Jan 2025 | 284 | DR | None | Telephone — verify to bill. Normal. | Normal |
| 85 | 26/04/2025 | PI-000026 | PURCHASE | 405-M002, 9T2-0000 | Telephone charges Feb - Apr 2025 | 253 | DR | None | Telephone — verify to bill. Normal. | Normal |
| 86 | 13/12/2024 | PI-000021 | PURCHASE | 405-P001, 9D2-0000 | 50% design fee - property | 5,586 | DR | None | Design fee — verify to invoice. Assess capitalisation. | Normal |
| 87 | 16/12/2024 | PI-000022 | PURCHASE | 405-P001, 9D2-0000 | 50% design fee - property | 5,386 | DR | None | Design fee — verify to invoice. Assess capitalisation. | Normal |
| 88 | 30/11/2024 | PI-000019 | PURCHASE | 405-T002, 9R2-0000 | Rental of motor vehicle for customer reception | 5,200 | DR | None | Vehicle rental — verify to invoice. Assess business purpose. | Normal |
| 89 | 02/04/2024 | PI-000011 | PURCHASE | 405-Y001, 9T3-0000 | Form E YA 2023 preparation | 324 | DR | None | Tax filing fee — verify to invoice. Normal. | Normal |
| 90 | 09/04/2025 | PI-000012 | PURCHASE | 405-Y001, 9T3-0000 | Form E YA 2024 preparation | 324 | DR | None | Tax filing fee — verify to invoice. Normal. | Normal |
| 91 | 04/07/2024 | JV-2407002 | GENERAL | 450-0000, 9G1-0000 | Government fee for car (reclassified to related co) | 3,100 | DR | Manual JV; RPT account | Manual JV to RPT account — verify documentation and authorization. | Abnormal |

### 5.2 Flag Summary

| Flag Criteria | Count | Journal Entry #s |
|---------------|-------|------------------|
| **Above PM** | 14 | #2, #3, #4, #5, #8, #9, #10, #25, #26, #28, #33, #47, #48, #55 |
| **RPT account** | 12 | #7, #8, #13, #14, #16, #24, #25, #28, #47, #48, #68, #91 |
| **Round >10K** | 7 | #2, #3, #10, #15, #16, #26, #47, #48 |
| **Manual JV** | 4 | #1, #4, #68, #91 |
| **Director** | 2 | #16, #24 |
| **Year-end** | 2 | #4, #58 |
| **None (no flags)** | 55 | #6, #11, #12, #17–23, #27, #29–32, #34–46, #49–54, #56–57, #59–67, #69–90 |

> **Note:** Several entries carry multiple flags (e.g., #47 and #48 carry Round >10K, RPT account, and Above PM). Entries with multiple flags represent higher-risk items warranting closer scrutiny.

---

## 7. Testing Procedures

For each selected journal entry, the following procedures are performed:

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

## 8. Assertion Testing Summary

| Assertion | Relevance | Procedure | Risk Level |
|-----------|-----------|-----------|------------|
| **Occurrence** | Journal entries relate to real transactions | Trace to supporting documents | High |
| **Completeness** | All transactions recorded | Reconcile GL to TB totals; 100% testing provides full coverage | Moderate |
| **Accuracy** | Amounts correctly recorded | Recalculate, agree to source docs | High |
| **Cut-off** | Entries in correct period | Review dates vs. transaction dates | High |
| **Classification** | Correct account allocation | Review account coding logic | Moderate |
| **Authorization** | Proper approval obtained | Inspect approval evidence | High |

---

## 9. Inquiries of Management (ISA 240.33)

| # | Inquiry | Response |
|---|---------|----------|
| 1 | Are you aware of any instances of actual, suspected, or alleged fraud? | [ ] To be recorded |
| 2 | Have you identified any unusual journal entries or adjustments? | [ ] To be recorded |
| 3 | Who has the ability to post journal entries to the accounting system? | {{company.accountant}} (outsourced) |
| 4 | What controls exist over journal entry posting? | [ ] To be recorded |
| 5 | Have any entries been posted without adequate supporting documentation? | [ ] To be recorded |
| 6 | Are there any side agreements or undisclosed related party arrangements? | [ ] To be recorded |

---

## 10. Evaluation of Results

### 8.1 Summary of Exceptions

| Exception # | Entry Date | JE Ref | Amount (RM) | Nature of Exception | Impact | Projected Misstatement (RM) |
|-------------|-----------|--------|-------------|--------------------|---------|-----------------------------|
| — | — | — | — | No exceptions noted | — | — |

### 8.2 Evaluation Against Materiality

| Measure | Amount |
|---------|--------|
| Total projected misstatement | RM Nil |
| Performance materiality | {{audit.materiality.performance_materiality|rm}} |
| Planning materiality | {{audit.materiality.planning_materiality|rm}} |
| Trivial threshold | {{audit.materiality.trivial_threshold|rm}} |
| **Conclusion** | [x] Below trivial — no further action / [ ] Above trivial but below PM — accumulate / [ ] Above PM — extend procedures |

### 8.3 Key Observations

- [ ] All 91 journal entries are supported by adequate documentation
- [ ] All entries are properly authorized
- [ ] No unusual or unexplained entries identified
- [ ] Related party entries (#7, #8, #13, #14, #16, #24, #25, #28, #47, #48, #68, #91) — terms and commercial substance verified per [C8](#awp:C8) and [D10](#awp:D10)
- [ ] Director advances (#16, #24) — S228 Companies Act 2016 compliance verified per [D9](#awp:D9)
- [ ] Property acquisition entries (#2, #3, #10, #26) — capitalisation verified per [C1](#awp:C1)
- [ ] Pass-through pattern (#47 receipt RM 4,329,000 on 07/03/2025 followed by #48 payment RM 3,950,000 on 08/03/2025) — commercial substance assessed
- [ ] DE Creative debit balance (#15, #33, #55 totalling RM 275,699 payments vs invoiced) — overpayment investigated per [C7](#awp:C7)
- [ ] Year-end depreciation (#4 RM 76,918) — recalculation agrees per [C1](#awp:C1)

---

## 11. Conclusion

Based on the journal entry testing performed (100% testing of all 91 unique journal entries):

- [ ] No exceptions were noted. Journal entries are appropriately supported, authorized, and recorded in the correct period. No evidence of management override of controls was identified.
- [ ] Exceptions were noted as documented above. [Describe impact and further procedures required.]

**Fraud risk assessment conclusion:**

- [ ] The presumed risk of management override of controls under ISA 240 has been adequately addressed through 100% testing of all journal entries recorded during the maiden financial period.
- [ ] No indicators of fraudulent journal entries, management bias, or override of controls were identified.
- [ ] The pass-through funding pattern (holding company to related company via {{company.name}}) has been assessed and confirmed to have commercial substance — refer to [C8](#awp:C8) and [F3](#awp:F3).

<!-- SIGNOFF:{"preparer":{"name":"CWK","date":"2026-03-17"},"reviews":[]} -->