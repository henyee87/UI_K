# B2 - Journal Entry Testing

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

To test the appropriateness of journal entries and other adjustments recorded in the general ledger, in accordance with **ISA 240 — The Auditor's Responsibilities Relating to Fraud in an Audit of Financial Statements**, paragraphs 32-34.

Journal entry testing is **mandatory on every audit engagement** to address the presumed risk of management override of controls.

## 2. Scope and Standards

| Requirement | Reference |
|-------------|-----------|
| Test appropriateness of journal entries | ISA 240.32(a) |
| Make inquiries of individuals involved in financial reporting about inappropriate/unusual activity | ISA 240.33 |
| Test journal entries made at end of reporting period | ISA 240.32(a)(ii) |
| Consider need to test throughout the period | ISA 240.32(a)(iii) |
| Address risk of management override of controls | ISA 240.31 |

## 3. Understanding the Journal Entry Process

| Factor | Detail |
|--------|--------|
| **Accounting system** | Records maintained by {{company.accountant}} (outsourced) |
| **Who can post JEs** | Outsourced accountant posts entries; director approves |
| **JE approval process** | No formal approval process — accountant posts based on source documents provided by director |
| **Automated vs manual entries** | Mix — standard entries from source docs; manual adjustments by accountant |
| **Period of GL available** | Full period from incorporation to {{company.financial_year_end}} |
| **Non-standard JEs** | Year-end adjustments posted by accountant (depreciation, accruals) |
| **IT controls over JE posting** | Minimal — basic accounting software used by outsourced accountant |

## 4. Risk Assessment for Journal Entry Testing

| Risk Factor | Assessment | Rationale |
|-------------|------------|-----------|
| **Management override** | **High** | Owner-managed entity; sole director controls all transactions |
| **Complexity of entries** | **Low** | Simple transactions — property holding, no revenue |
| **Volume of entries** | **Low** | Maiden year, limited number of transactions |
| **Period-end adjustments** | **Moderate** | Depreciation, accruals, reclassifications at year end |
| **Related party entries** | **High** | Material RPT balances — {{sofp.amount_due_from_related_company|rm}} due from related company, {{sofp.amount_due_to_holding_company|rm}} due to holding company |
| **Fraud risk indicators** | **Moderate** | Net loss position, going concern issues, significant RPT |

## 5. Selection Criteria for Testing

### 5.1 Flag Criteria — Entries Selected for Testing

Journal entries meeting ANY of the following criteria are flagged for detailed testing:

| # | Flag Criterion | ISA Reference | Rationale |
|---|---------------|---------------|-----------|
| F1 | **Round amounts** (multiples of RM1,000) | ISA 240.A46 | Round amounts may indicate estimates or fabricated entries |
| F2 | **Posted by management/director** | ISA 240.A46 | Management override risk — entries originated by director |
| F3 | **Manual/non-routine entries** | ISA 240.A46 | Non-routine entries may not receive same level of scrutiny |
| F4 | **Entries near period end** (May 2025) | ISA 240.32(a)(ii) | Period-end entries pose higher risk of manipulation |
| F5 | **Entries to unusual account combinations** | ISA 240.A46 | Debit/credit combinations not consistent with normal business |
| F6 | **Related party entries** | ISA 240.A46 / ISA 550 | Entries involving RPT accounts (450-xxxx series) |
| F7 | **Entries with no/inadequate description** | ISA 240.A46 | Lack of business rationale may indicate inappropriate entry |
| F8 | **Entries affecting profit/loss** | ISA 240.A46 | Entries that could be used to manipulate reported results |

### 5.2 Population

| Detail | Value |
|--------|-------|
| **Source** | General Ledger — {{company.financial_year_end}} |
| **Period covered** | Incorporation to {{company.financial_year_end}} |
| **Total entries in GL** | [TO BE COUNTED FROM GL] |
| **Entries flagged for testing** | [TO BE DETERMINED AFTER FLAG ANALYSIS] |

## 6. Journal Entry Analysis

### 6.1 Summary of GL Entries by Category

| Category | Count | Total Dr (RM) | Nature |
|----------|-------|---------------|--------|
| Property acquisition | [COUNT] | {{sofp.ppe_property_cost|rm}} | Purchase of No.1 Jalan Eko Botani 2/12 — SPA, legal fees, levies |
| Motor vehicle acquisition | [COUNT] | {{sofp.ppe_mv_cost|rm}} | Toyota Alphard VG7733 — purchase price and car plate |
| Depreciation entries | [COUNT] | {{soci.expenses_detail.depreciation|rm}} | Building 2% SL, MV 20% RB |
| Operating expenses | [COUNT] | Various | Admin expenses per income statement |
| Related party entries | [COUNT] | Various | Transfers between ABC entities and director |
| Interest income | [COUNT] | {{soci.interest_income|rm}} | Bank interest from {{bank.bank_name}} |
| Share capital | [COUNT] | {{sofp.share_capital|rm}} | Initial capital contribution |

### 6.2 Flagged Entries for Detailed Testing

#### Flag F1 — Round Amount Entries

| Date | GL Code | Description | Dr (RM) | Cr (RM) | Flag | Testing Result |
|------|---------|-------------|---------|---------|------|----------------|
| [DATE] | 450-0000 | Loan to related company | Various round amounts | | F1, F6 | [VERIFY to GL and supporting documentation — loan agreement, board resolution] |
| [DATE] | 450-0003 | Advance to director | 25,000.00 | | F1, F2, F6 | [VERIFY — board resolution per s.228, purpose of advance] |
| [DATE] | 200-1000 | Property acquisition | Various | | F1, F3 | [VERIFY to SPA, completion statement, title] |
| [DATE] | 200-4000 | Motor vehicle acquisition | Various | | F1, F3 | [VERIFY to invoice, registration card] |

#### Flag F4 — Period-End Entries (May 2025)

| Date | GL Code | Description | Dr (RM) | Cr (RM) | Flag | Testing Result |
|------|---------|-------------|---------|---------|------|----------------|
| May 2025 | 9D1-0000 | Depreciation — Fixed Assets | {{soci.expenses_detail.depreciation|rm}} | | F4, F8 | [RECALCULATE — Building: {{sofp.ppe_property_building_cost|rm}} x 2% x 11/12 = {{sofp.ppe_property_building_deprn|rm}}; MV: {{sofp.ppe_mv_cost|rm}} x 20% x 11.5/12 = {{sofp.ppe_mv_accum_deprn|rm}}] |
| May 2025 | 340-0000 | Prepayment entries | Various | | F4 | [VERIFY prepayment calculations — retainer fee, quit rent, assessment, maintenance] |

#### Flag F6 — Related Party Entries

| Date | GL Code | Description | Dr (RM) | Cr (RM) | Flag | Testing Result |
|------|---------|-------------|---------|---------|------|----------------|
| Various | 450-0000 | Amount due from related co | | | F6 | [TRACE to bank statements, verify RM {{sofp.amount_due_from_related_company|rm}} closing balance. Examine nature of each entry — loan, payment on behalf, etc.] |
| Various | 450-0002 | Amount due to holding co | | | F6 | [TRACE to bank statements, verify RM {{sofp.amount_due_to_holding_company|rm}} closing balance. Examine cash injection pattern.] |
| [DATE] | 450-0003 | Advance to director | {{sofp.amount_due_from_director|rm}} | | F1, F2, F6 | [VERIFY s.228 compliance, board resolution, repayment terms] |

#### Flag F7/F8 — Entries with Unusual Characteristics

| Date | GL Code | Description | Dr (RM) | Cr (RM) | Flag | Testing Result |
|------|---------|-------------|---------|---------|------|----------------|
| [DATE] | 405-0000 | Other Creditors (Dr balance) | {{sofp.other_receivables|rm}} | | F5, F7 | [UNUSUAL — creditor account with debit balance. Investigate DE Creative Art Design transactions. Verify whether this is an advance/overpayment and consider reclassification.] |
| [DATE] | 9P3-0000 | Penalty charges | {{soci.expenses_detail.penalty_charges|rm}} | | F7, F8 | [INVESTIGATE — nature of penalty. Was this avoidable? Indicates potential compliance issue.] |

## 7. Detailed Testing Procedures

### 7.1 For Each Flagged Entry

For every flagged journal entry, perform the following:

| Step | Procedure | Done? |
|------|-----------|-------|
| 1 | Obtain and inspect the supporting documentation (invoice, agreement, bank statement, board resolution) | [ ] |
| 2 | Verify the entry is authorised by appropriate authority | [ ] |
| 3 | Assess whether the business rationale is reasonable | [ ] |
| 4 | Confirm the accounting treatment is in accordance with MPERS | [ ] |
| 5 | Verify the entry is posted to the correct GL account and period | [ ] |
| 6 | For round amounts — obtain explanation and supporting evidence | [ ] |
| 7 | For related party entries — verify terms and compliance with s.228/s.229 | [ ] |

### 7.2 Specific Procedures

#### A. Depreciation Recalculation (Period-End Entry)

| Asset | Cost | Rate | Method | Period | Expected Deprn | Per Books | Difference |
|-------|------|------|--------|--------|---------------|-----------|------------|
| Building | {{sofp.ppe_property_building_cost|rm}} | 2% | Straight Line | 11/12 months (Jul 2024 – May 2025) | [RECALCULATE] | {{sofp.ppe_property_building_deprn|rm}} | [COMPUTE] |
| Motor Vehicle | {{sofp.ppe_mv_cost|rm}} | 20% | Reducing Balance | 11.5/12 months (Jun 2024 – May 2025) | [RECALCULATE] | {{sofp.ppe_mv_accum_deprn|rm}} | [COMPUTE] |
| **Total** | | | | | | {{sofp.ppe_total_accum_deprn|rm}} | |

#### B. Related Party Balance Reconciliation

| Account | GL Code | Opening | Movements | Closing per GL | Closing per TB | Difference |
|---------|---------|---------|-----------|---------------|----------------|------------|
| Due from related co | 450-0000 | Nil (maiden) | Per L3 schedule | {{sofp.amount_due_from_related_company|rm}} | {{sofp.amount_due_from_related_company|rm}} | [COMPUTE] |
| Due to holding co | 450-0002 | Nil (maiden) | Per L3 schedule | {{sofp.amount_due_to_holding_company|rm}} | {{sofp.amount_due_to_holding_company|rm}} | [COMPUTE] |
| Due from director | 450-0003 | Nil (maiden) | Per L3 schedule | {{sofp.amount_due_from_director|rm}} | {{sofp.amount_due_from_director|rm}} | [COMPUTE] |

## 8. Inquiries of Management (ISA 240.33)

| # | Inquiry | Response |
|---|---------|----------|
| 1 | Are you aware of any instances of actual, suspected, or alleged fraud? | [RECORD RESPONSE] |
| 2 | Have you identified any unusual journal entries or adjustments? | [RECORD RESPONSE] |
| 3 | Who has the ability to post journal entries to the accounting system? | Outsourced accountant ({{company.accountant}}) and [TO BE CONFIRMED] |
| 4 | What controls exist over journal entry posting? | [RECORD RESPONSE] |
| 5 | Have any entries been posted without adequate supporting documentation? | [RECORD RESPONSE] |
| 6 | Are there any side agreements or undisclosed related party arrangements? | [RECORD RESPONSE] |

## 9. Assertion-Level Testing Summary

| Assertion | Risk Level | Procedures Performed | Result |
|-----------|-----------|---------------------|--------|
| **Occurrence** | High | Verified flagged entries to supporting documentation | [RESULT] |
| **Completeness** | Moderate | Reviewed GL for unrecorded entries, traced bank transactions to GL | [RESULT] |
| **Accuracy** | Moderate | Recalculated depreciation, verified amounts to source documents | [RESULT] |
| **Cut-off** | Moderate | Tested period-end entries for proper period allocation | [RESULT] |
| **Classification** | Moderate | Reviewed account postings for correct classification (e.g., creditor Dr balance) | [RESULT] |

## 10. Evidence Evaluation

| Evidence Type | Source | Reliability | Sufficiency |
|---------------|--------|-------------|-------------|
| General Ledger printout | {{company.accountant}} | Moderate — outsourced provider | Complete period covered |
| Bank statements | {{bank.bank_name}} | High — external third party | Full period |
| SPA and title documents | External | High — legal documents | For property and MV |
| Board resolutions | Internal | Moderate | For RPT and director advance |
| Invoices/receipts | External | High | For expenses |

## 11. Findings and Issues

| # | Finding | Impact | Recommendation | Status |
|---|---------|--------|---------------|--------|
| 1 | Creditor account (405-0000) has a material debit balance of {{sofp.other_receivables|rm}} | Classification — should be reclassified as receivable | Reclassify to Other Receivables. See C6. | [PENDING] |
| 2 | Director advance of {{sofp.amount_due_from_director|rm}} — s.228 compliance to be verified | Compliance risk | Obtain board resolution and verify compliance with s.228 Companies Act 2016 | [PENDING] |
| 3 | Penalty charges of {{soci.expenses_detail.penalty_charges|rm}} recorded | Potential non-compliance indicator | Inquire nature of penalty and assess if indicative of control weakness | [PENDING] |
| 4 | No formal JE approval process | Control weakness | Recommend implementation of JE approval workflow | B4 |

## 12. Conclusion

Based on the journal entry testing procedures performed in accordance with ISA 240, the following conclusions are reached:

1. **Management override risk:** The entity is owner-managed with a single director controlling all transactions. No formal journal entry approval process exists. The risk of management override is assessed as **high**, mitigated by the limited volume and simple nature of transactions, and the involvement of an outsourced accountant.

2. **Flagged entries:** Key entries flagged relate to related party transactions (material balances), period-end depreciation adjustments, and the unusual creditor debit balance. Detailed testing of these entries is [IN PROGRESS/COMPLETED].

3. **Fraud indicators:** No definitive fraud indicators identified from the journal entry analysis. However, the following areas require continued professional skepticism:
   - Material related party balances with limited documentation
   - Director advance — compliance with statutory requirements
   - DE Creative Art Design advance — nature and recoverability

4. **Overall assessment:** Subject to completion of the detailed testing procedures above and satisfactory resolution of the outstanding items, the journal entries recorded in the general ledger appear [REASONABLE/TO BE CONCLUDED].

| **Prepared by** | {{audit.preparer}} | **Date** | {{current_date}} |
|---|---|---|---|
| **Reviewed by** | {{audit.reviewer}} | **Date** | |
