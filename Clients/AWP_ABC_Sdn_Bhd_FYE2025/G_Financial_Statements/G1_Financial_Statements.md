# G1 — Financial Statements & TB-to-FS Mapping

| Field | Detail |
|-------|--------|
| **Client** | {{company.name}} |
| **Year End** | {{company.financial_year_end}} |
| **Subject** | MPERS Audited Financial Statements & TB-to-FS Cross-Reference |
| **W/P Ref** | G1 |
| **Prepared By** | {{audit.preparer}} |
| **Date** | {{current_date}} |
| **Reviewed By** | {{audit.reviewer}} |

---

## 1. Objective

To document the audited financial statements prepared in accordance with **MPERS** and the **Companies Act 2016**, and to provide a cross-reference mapping from the trial balance to the financial statement line items, ensuring consistency of figures across all audit working papers.

---

## 2. Financial Statements — Consistency Cross-Check

The following key figures must be consistent between the financial statements (.docx), `master_data.json`, and the individual working papers:

### 2.1 Statement of Financial Position (SOFP)

| Line Item | Per master_data.json | WP Ref | Consistent? |
|-----------|---------------------|--------|-------------|
| PPE — Property (NBV) | {{sofp.ppe_property_nbv|rm}} | [C1](#awp:C1) | [ ] |
| PPE — Motor Vehicle (NBV) | {{sofp.ppe_mv_nbv|rm}} | [C1](#awp:C1) | [ ] |
| **Total Non-Current Assets** | **{{sofp.total_non_current_assets|rm}}** | | [ ] |
| Amount due from related company | {{sofp.amount_due_from_related_company|rm}} | [C5](#awp:C5) | [ ] |
| Amount due from director | {{sofp.amount_due_from_director|rm}} | [C5](#awp:C5) | [ ] |
| Other receivables | {{sofp.other_receivables|rm}} | [C6](#awp:C6) | [ ] |
| Deposits & prepayments | {{sofp.deposits_and_prepayments|rm}} | [C4](#awp:C4) | [ ] |
| Cash and bank balances | {{sofp.cash_and_bank_balances|rm}} | [C9](#awp:C9) | [ ] |
| **Total Current Assets** | **{{sofp.total_current_assets|rm}}** | | [ ] |
| **Total Assets** | **{{sofp.total_assets|rm}}** | | [ ] |
| Share capital | {{sofp.share_capital|rm}} | [D1](#awp:D1) | [ ] |
| Retained earnings | {{sofp.retained_earnings|rm}} | [D3](#awp:D3) | [ ] |
| **Total Equity** | **{{sofp.total_equity|rm}}** | | [ ] |
| Amount due to holding company | {{sofp.amount_due_to_holding_company|rm}} | [D5](#awp:D5) | [ ] |
| **Total Liabilities** | **{{sofp.total_liabilities|rm}}** | | [ ] |
| **Total Equity & Liabilities** | **{{sofp.total_equity_and_liabilities|rm}}** | | [ ] |

### 2.2 Statement of Comprehensive Income (SOCI)

| Line Item | Per master_data.json | WP Ref | Consistent? |
|-----------|---------------------|--------|-------------|
| Revenue | {{soci.revenue|rm}} | N/A — nil | [ ] |
| Other income | {{soci.other_income|rm}} | [E3](#awp:E3) | [ ] |
| Administrative expenses | {{soci.administrative_expenses|rm}} | [E4](#awp:E4) | [ ] |
| **Loss before tax** | **{{soci.loss_before_tax|rm}}** | | [ ] |
| Tax expense | {{soci.tax_expense|rm}} | [E8](#awp:E8) | [ ] |
| **Loss after tax** | **{{soci.loss_after_tax|rm}}** | | [ ] |
| **Total comprehensive income** | **{{soci.total_comprehensive_income|rm}}** | | [ ] |

### 2.3 Balancing Check

| Check | Calculation | Result |
|-------|------------|--------|
| SOFP balances | Total Assets = Total Equity + Total Liabilities | {{sofp.total_assets|rm}} = {{sofp.total_equity|rm}} + {{sofp.total_liabilities|rm}} → [ ] Balanced |
| SOCI to SOFP | Loss after tax = Retained earnings (maiden year) | {{soci.loss_after_tax|rm}} = {{sofp.retained_earnings|rm}} → [ ] Agreed |
| TB to FS | Total debits = Total credits = {{metadata.tb_total|rm}} | [ ] Agreed |

---

## 3. Financial Statements (.docx)

> **DRAFT TEMPLATE — REQUIRES PARTNER REVIEW AND SIGNING**
> *This is a draft template prepared for review. It does not constitute a professional opinion.*

<p style="margin: 15px 0;">
<a href="G_Financial_Statements/ABC Sdn. Bhd. - FS FYE 2025.docx" download style="display: inline-block; padding: 10px 20px; background: #1a73e8; color: #fff; text-decoration: none; border-radius: 6px; font-weight: bold; font-size: 14px;">&#11015; Download ABC Sdn. Bhd. - FS FYE 2025.docx</a>
</p>

***

<div style="border: 1px solid #ccc; padding: 30px 40px; margin: 20px 0; background: #fff; font-family: 'Times New Roman', serif; line-height: 1.6; max-width: 800px;">

<p style="text-align: center; font-size: 10pt; color: #666;">Registration No. {{company.registration_number}}</p>

<p style="text-align: center; font-weight: bold; font-size: 14pt;">{{company.name}}</p>
<p style="text-align: center; font-size: 10pt;">(Incorporated in Malaysia)</p>

<br>

<p style="text-align: center; font-weight: bold; font-size: 12pt; text-decoration: underline;">STATEMENT OF FINANCIAL POSITION</p>
<p style="text-align: center; font-size: 10pt;">AS AT {{company.financial_year_end}}</p>
<p style="text-align: center; font-size: 9pt; color: #666;">(AUDITED)</p>

<br>

| | Note | RM |
|---|---|---|
| **NON-CURRENT ASSETS** | | |
| Property, plant and equipment | | {{sofp.ppe_total_nbv|rm}} |
| | | |
| **CURRENT ASSETS** | | |
| Amount due from related company | | {{sofp.amount_due_from_related_company|rm}} |
| Amount due from director | | {{sofp.amount_due_from_director|rm}} |
| Other receivables | | {{sofp.other_receivables|rm}} |
| Deposits and prepayments | | {{sofp.deposits_and_prepayments|rm}} |
| Cash and bank balances | | {{sofp.cash_and_bank_balances|rm}} |
| | | **{{sofp.total_current_assets|rm}}** |
| **TOTAL ASSETS** | | **{{sofp.total_assets|rm}}** |
| | | |
| **EQUITY** | | |
| Share capital | | {{sofp.share_capital|rm}} |
| Accumulated losses | | {{sofp.retained_earnings|rm}} |
| **TOTAL EQUITY** | | **{{sofp.total_equity|rm}}** |
| | | |
| **CURRENT LIABILITIES** | | |
| Amount due to holding company | | {{sofp.amount_due_to_holding_company|rm}} |
| **TOTAL LIABILITIES** | | **{{sofp.total_liabilities|rm}}** |
| **TOTAL EQUITY AND LIABILITIES** | | **{{sofp.total_equity_and_liabilities|rm}}** |

<br>

<p style="text-align: center; font-weight: bold; font-size: 12pt; text-decoration: underline;">STATEMENT OF COMPREHENSIVE INCOME</p>
<p style="text-align: center; font-size: 10pt;">FOR THE FINANCIAL PERIOD ENDED {{company.financial_year_end}}</p>
<p style="text-align: center; font-size: 9pt; color: #666;">(AUDITED)</p>

<br>

| | Note | RM |
|---|---|---|
| Revenue | | — |
| Other income | | {{soci.other_income|rm}} |
| Administrative expenses | | ({{soci.administrative_expenses|rm}}) |
| **Loss before tax** | | **({{soci.loss_before_tax|rm}})** |
| Tax expense | | — |
| **Loss for the period** | | **({{soci.loss_after_tax|rm}})** |
| Other comprehensive income | | — |
| **Total comprehensive loss for the period** | | **({{soci.total_comprehensive_income|rm}})** |

</div>

---

## 4. TB-to-FS Mapping (.xlsx)

<p style="margin: 15px 0;">
<a href="G_Financial_Statements/ABC Sdn. Bhd. - TB to FS Mapping FYE 2025.xlsx" download style="display: inline-block; padding: 10px 20px; background: #1a73e8; color: #fff; text-decoration: none; border-radius: 6px; font-weight: bold; font-size: 14px;">&#11015; Download ABC Sdn. Bhd. - TB to FS Mapping FYE 2025.xlsx</a>
</p>

***

<div style="border: 1px solid #ccc; padding: 30px 40px; margin: 20px 0; background: #fff; font-family: -apple-system, sans-serif; line-height: 1.6; max-width: 900px;">

<p style="text-align: center; font-weight: bold; font-size: 12pt;">TB-TO-FS MAPPING — {{company.name}}</p>
<p style="text-align: center; font-size: 10pt;">Financial Period Ended {{company.financial_year_end}}</p>

<br>

| Account Code | Account Name | FS Section | FS Caption | WP Ref | Amount (RM) | Status |
|---|---|---|---|---|---|---|
| 100-0000 | Capital | SOFP | Share capital | [D1](#awp:D1) | {{sofp.share_capital|rm}} | Mapped |
| 200-1000 | Property | SOFP | PPE | [C1](#awp:C1) | {{sofp.ppe_property_cost|rm}} | Mapped |
| 200-1005 | Accum. Deprn. Property | SOFP | PPE | [C1](#awp:C1) | {{sofp.ppe_property_accum_deprn|rm}} | Mapped |
| 200-4000 | Motor Vehicles | SOFP | PPE | [C1](#awp:C1) | {{sofp.ppe_mv_cost|rm}} | Mapped |
| 200-4005 | Accum. Deprn. Motor Vehicles | SOFP | PPE | [C1](#awp:C1) | {{sofp.ppe_mv_accum_deprn|rm}} | Mapped |
| 310-1000 | Cash at Bank | SOFP | Cash and bank balances | [C9](#awp:C9) | {{sofp.cash_at_bank|rm}} | Mapped |
| 320-0000 | Cash in Hand | SOFP | Cash and bank balances | [C9](#awp:C9) | {{sofp.cash_in_hand|rm}} | Mapped |
| 340-0000 | Deposit & Prepayment | SOFP | Deposits & prepayments | [C4](#awp:C4) | {{sofp.deposits_and_prepayments|rm}} | Mapped |
| 405-0000 | Other Creditors (Dr balance) | SOFP | Other receivables | [C6](#awp:C6) | {{sofp.other_receivables|rm}} | Mapped |
| 450-0000 | Amount Due from Related Co | SOFP | Amount due from related co | [C5](#awp:C5) | {{sofp.amount_due_from_related_company|rm}} | Mapped |
| 450-0002 | Amount Due to Holding Co | SOFP | Amount due to holding co | [D5](#awp:D5) | {{sofp.amount_due_to_holding_company|rm}} | Mapped |
| 450-0003 | Amount Due from Director | SOFP | Amount due from director | [C5](#awp:C5) | {{sofp.amount_due_from_director|rm}} | Mapped |
| 550-0000 | Interest Income | SOCI | Other income | [E3](#awp:E3) | {{soci.interest_income|rm}} | Mapped |
| 9A4-0000 | Agent Fee | SOCI | Administrative expenses | [E4](#awp:E4) | {{soci.expenses_detail.agent_fee|rm}} | Mapped |
| 9B1-0000 | Bank Charges | SOCI | Administrative expenses | [E4](#awp:E4) | {{soci.expenses_detail.bank_charges|rm}} | Mapped |
| 9D1-0000 | Depreciation | SOCI | Administrative expenses | [E4](#awp:E4) | {{soci.expenses_detail.depreciation|rm}} | Mapped |
| 9D2-0000 | Design Fee | SOCI | Administrative expenses | [E4](#awp:E4) | {{soci.expenses_detail.design_fee|rm}} | Mapped |
| 9G1-0000 | General Expenses | SOCI | Administrative expenses | [E4](#awp:E4) | {{soci.expenses_detail.general_expenses|rm}} | Mapped |
| 9H1-0000 | Hostel Rental | SOCI | Administrative expenses | [E4](#awp:E4) | {{soci.expenses_detail.hostel_rental|rm}} | Mapped |
| 9L2-0000 | Legal & Professional Fees | SOCI | Administrative expenses | [E4](#awp:E4) | {{soci.expenses_detail.legal_professional_fees|rm}} | Mapped |
| 9M1-0000 | Maintenance & Sinking Fund | SOCI | Administrative expenses | [E4](#awp:E4) | {{soci.expenses_detail.maintenance_sinking_fund|rm}} | Mapped |
| 9P3-0000 | Penalty Charges | SOCI | Administrative expenses | [E4](#awp:E4) | {{soci.expenses_detail.penalty_charges|rm}} | Mapped |
| 9Q1-0000 | Quit Rent & Assessment | SOCI | Administrative expenses | [E4](#awp:E4) | {{soci.expenses_detail.quit_rent_assessment|rm}} | Mapped |
| 9R2-0000 | Rental of Motor Vehicle | SOCI | Administrative expenses | [E4](#awp:E4) | {{soci.expenses_detail.rental_motor_vehicle|rm}} | Mapped |
| 9R3-0000 | Road Tax & Insurance | SOCI | Administrative expenses | [E4](#awp:E4) | {{soci.expenses_detail.road_tax_insurance|rm}} | Mapped |
| 9S2-0000 | Secretarial Fee | SOCI | Administrative expenses | [E4](#awp:E4) | {{soci.expenses_detail.secretarial_fee|rm}} | Mapped |
| 9S3-0000 | Subscription Fee | SOCI | Administrative expenses | [E4](#awp:E4) | {{soci.expenses_detail.subscription_fee|rm}} | Mapped |
| 9T2-0000 | Telephone & Internet | SOCI | Administrative expenses | [E4](#awp:E4) | {{soci.expenses_detail.telephone_internet|rm}} | Mapped |
| 9T3-0000 | Tax Fee | SOCI | Administrative expenses | [E4](#awp:E4) | {{soci.expenses_detail.tax_fee|rm}} | Mapped |
| 9U1-0000 | Upkeep of Motor Vehicle | SOCI | Administrative expenses | [E4](#awp:E4) | {{soci.expenses_detail.upkeep_motor_vehicle|rm}} | Mapped |
| 9W1-0000 | Water & Electricity | SOCI | Administrative expenses | [E4](#awp:E4) | {{soci.expenses_detail.water_electricity|rm}} | Mapped |

<br>

**Reconciliation Summary:**

| FS Section | Per TB (RM) | Per FS (RM) | Difference |
|-----------|------------|------------|------------|
| Total Assets | {{sofp.total_assets|rm}} | {{sofp.total_assets|rm}} | Nil |
| Total Equity | {{sofp.total_equity|rm}} | {{sofp.total_equity|rm}} | Nil |
| Total Liabilities | {{sofp.total_liabilities|rm}} | {{sofp.total_liabilities|rm}} | Nil |

</div>

**Purpose:** This mapping ensures every TB balance is traceable to a financial statement line item and a working paper. Any balance without a WP reference indicates an untested item.

---

## 5. Review Checklist

| # | Check | Status |
|---|-------|--------|
| 1 | All SOFP line items in FS agree to master_data.json | [ ] |
| 2 | All SOCI line items in FS agree to master_data.json | [ ] |
| 3 | SOFP balances (Total Assets = Total Equity + Total Liabilities) | [ ] |
| 4 | SOCI loss = Retained earnings (maiden year) | [ ] |
| 5 | TB total debits = TB total credits | [ ] |
| 6 | Every TB account mapped to an FS line item | [ ] |
| 7 | Every TB account mapped to a working paper reference | [ ] |
| 8 | Notes to FS include all required MPERS disclosures | [ ] |
| 9 | Related party disclosures complete per MPERS Section 33 | [ ] |
| 10 | Going concern disclosure adequate | [ ] |
| 11 | Directors' Report information consistent with FS | [ ] |
| 12 | FS marked as "(AUDITED)" on all pages | [ ] |
