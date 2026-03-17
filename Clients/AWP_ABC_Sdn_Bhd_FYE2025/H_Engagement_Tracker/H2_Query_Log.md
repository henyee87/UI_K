# H2 - Audit Query Log

| Field | Detail |
|-------|--------|
| **Client** | {{company.name}} |
| **Year End** | {{company.financial_year_end}} |
| **Prepared by** | {{audit.preparer}} |
| **Date** | {{current_date}} |
| **Reviewed by** | {{audit.reviewer}} |
| **Review Date** | |

## Objective

To track all audit queries raised during the engagement, monitor client responses, and ensure timely resolution before completion.

---

## Query Summary

| Priority | Total | Open | Pending | Closed |
|----------|-------|------|---------|--------|
| High | 8 | 8 | 0 | 0 |
| Medium | 6 | 6 | 0 | 0 |
| Low | 0 | 0 | 0 | 0 |
| **Total** | **14** | **14** | **0** | **0** |

---

## Outstanding Queries

| Query # | Date Raised | WP Ref | Query Description | Raised By | Assigned To | Priority | Status | Response | Date Resolved |
|---------|-------------|--------|-------------------|-----------|-------------|----------|--------|----------|---------------|
| Q001 | {{current_date}} | C1 | Obtain SPA and title deed for property No.1, Jalan Eko Botani 2/12 to verify ownership, cost allocation, and stamp duty | {{audit.preparer}} | Client | High | Open | | |
| Q002 | {{current_date}} | C1 | Verify land/building split ratio (30%/70%) — obtain valuation report or SPA breakdown supporting the allocation | {{audit.preparer}} | Client | High | Open | | |
| Q003 | {{current_date}} | C5, D5 | Obtain confirmation of balance from ABC Holding Co., Ltd — amount due to holding company {{sofp.amount_due_to_holding_company|rm}} | {{audit.preparer}} | Client | High | Open | | |
| Q004 | {{current_date}} | C5 | Obtain confirmation of balance from ABC Related Co Sdn. Bhd. — amount due from related company {{sofp.amount_due_from_related_company|rm}} | {{audit.preparer}} | Client | High | Open | | |
| Q005 | {{current_date}} | C5 | Clarify nature and terms of loan to ABC Related Co (approx. RM3,950,000) — interest rate, repayment schedule, formal agreement | {{audit.preparer}} | Client | High | Open | | |
| Q006 | {{current_date}} | C6 | Clarify nature of DE Creative Art Design debit balance (RM275,699 per creditor aging) — is this an advance, deposit, or overpayment? Obtain supporting documents | {{audit.preparer}} | Client | High | Open | | |
| Q007 | {{current_date}} | F1 | Obtain written financial support letter from ABC Holding Co., Ltd confirming continued funding for at least 12 months from report date — required for going concern assessment | {{audit.preparer}} | Client | High | Open | | |
| Q008 | {{current_date}} | F1 | Obtain cash flow projections for 12 months from June 2025 to support going concern assessment | {{audit.preparer}} | Client | High | Open | | |
| Q009 | {{current_date}} | C5 | Verify Section 228 Companies Act 2016 compliance for director advance of {{sofp.amount_due_from_director|rm}} to Tan Leng Zai — board resolution required | {{audit.preparer}} | Client | Medium | Open | | |
| Q010 | {{current_date}} | D8 | Confirm whether proposed year-end accruals (salary, EPF, SOCSO, PCB, accounting fee, audit fee, tax fee — total approx. RM38,284 per YYC schedule) should be booked as adjusting entries | {{audit.preparer}} | Client | Medium | Open | | |
| Q011 | {{current_date}} | D1 | Obtain latest SSM company profile to verify current share capital, shareholders, and directors | {{audit.preparer}} | Client | Medium | Open | | |
| Q012 | {{current_date}} | C9, F2 | Obtain post-YE bank statements (June 2025 onwards) for subsequent events review and bank balance verification | {{audit.preparer}} | Client | Medium | Open | | |
| Q013 | {{current_date}} | E4 | Clarify nature of agent fee ({{soci.expenses_detail.agent_fee|rm}}) and secretarial fee ({{soci.expenses_detail.secretarial_fee|rm}}) — obtain invoices and agreements | {{audit.preparer}} | Client | Medium | Open | | |
| Q014 | {{current_date}} | F3 | Obtain directors' written declaration on completeness of related party disclosures per MPERS Section 33 and ISA 550 | {{audit.preparer}} | Client | Medium | Open | | |

---

## Escalation Protocol

| Day | Action | Responsible |
|-----|--------|-------------|
| Day 0 | PBC request and initial queries sent | Audit team |
| Day 7 | First follow-up (email/call) | Audit team |
| Day 14 | Second follow-up + escalate to engagement partner | Audit manager |
| Day 21 | Formal letter to client directors | Engagement partner |
| Day 28+ | Assess scope limitation impact on audit report | Engagement partner |

---

## Notes

1. High priority queries (Q001-Q008) are blocking — audit completion cannot proceed without resolution
2. Going concern queries (Q007, Q008) are critical for audit report
3. Related party confirmation queries (Q003, Q004) require ISA 505 formal confirmation procedures
4. All queries to be tracked in both this markdown file and H2_Query_Log.xlsx

***

## H2 - Audit Query Log (Excel Edition)

<p style="margin: 15px 0;">
<a href="H_Engagement_Tracker/H2_Query_Log.xlsx" download style="display: inline-block; padding: 10px 20px; background: #1a73e8; color: #fff; text-decoration: none; border-radius: 6px; font-weight: bold; font-size: 14px;">&#11015; Download H2_Query_Log.xlsx</a>
</p>

<div style="border: 1px solid #ccc; padding: 20px; margin: 20px 0; background: #fff; max-width: 100%; overflow-x: auto;">

<div style="overflow-x: auto;"><table style="border-collapse: collapse; width: 100%; font-family: Calibri, sans-serif; font-size: 11pt; border: 1px solid #ccc;">
  <tr>
    <th style="font-weight: bold;color: #FFFFFF;background-color: #1F4E79;border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Query #</th>
    <th style="font-weight: bold;color: #FFFFFF;background-color: #1F4E79;border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Date Raised</th>
    <th style="font-weight: bold;color: #FFFFFF;background-color: #1F4E79;border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Working Paper Ref</th>
    <th style="font-weight: bold;color: #FFFFFF;background-color: #1F4E79;border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Query Description</th>
    <th style="font-weight: bold;color: #FFFFFF;background-color: #1F4E79;border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Raised By</th>
    <th style="font-weight: bold;color: #FFFFFF;background-color: #1F4E79;border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Assigned To</th>
    <th style="font-weight: bold;color: #FFFFFF;background-color: #1F4E79;border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Priority</th>
    <th style="font-weight: bold;color: #FFFFFF;background-color: #1F4E79;border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Status</th>
    <th style="font-weight: bold;color: #FFFFFF;background-color: #1F4E79;border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Response</th>
    <th style="font-weight: bold;color: #FFFFFF;background-color: #1F4E79;border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Date Resolved</th>
  </tr>
  <tr>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Q-001</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">16/03/2026</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">C1</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Obtain SPA and title deed for property No.1, Jalan Eko Botani 2/12 to verify ownership and cost</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Auditor</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Client</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">High</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Open</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
  </tr>
  <tr>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Q-002</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">16/03/2026</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">C1</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Verify land/building split ratio (30/70) - obtain valuation report or SPA breakdown</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Auditor</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Client</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">High</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Open</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
  </tr>
  <tr>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Q-003</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">16/03/2026</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">C5</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Obtain confirmation of balance from ABC Holding Co., Ltd (RM6,974,388.16 due to company)</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Auditor</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Client</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">High</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Open</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
  </tr>
  <tr>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Q-004</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">16/03/2026</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">C5</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Obtain confirmation of balance from ABC Related Co Sdn. Bhd. (RM3,914,933 due from)</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Auditor</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Client</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">High</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Open</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
  </tr>
  <tr>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Q-005</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">16/03/2026</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">C5</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Clarify nature of loan to ABC Related Co (RM3,950,000) - terms, interest rate, repayment schedule</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Auditor</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Client</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">High</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Open</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
  </tr>
  <tr>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Q-006</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">16/03/2026</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">C5</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Verify Section 228 compliance for director advance (RM25,000 to Tan Leng Zai)</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Auditor</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Client</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Medium</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Open</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
  </tr>
  <tr>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Q-007</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">16/03/2026</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">C6</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Clarify nature of DE Creative Art Design debit balance (RM275,699) - advance or overpayment?</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Auditor</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Client</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">High</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Open</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
  </tr>
  <tr>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Q-008</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">16/03/2026</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">D8</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Confirm whether proposed accruals (RM38,284) from YYC should be booked as adjustments</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Auditor</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Client</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Medium</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Open</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
  </tr>
  <tr>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Q-009</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">16/03/2026</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">F1</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Obtain financial support letter from ABC Holding Co., Ltd for going concern assessment</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Auditor</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Client</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">High</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Open</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
  </tr>
  <tr>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Q-010</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">F1</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Obtain cash flow projections for 12 months from June 2025</td> 
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Auditor</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Client</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">High</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Open</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
  </tr>
  <tr>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Q-011</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">16/03/2026</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">D1</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Obtain latest SSM company profile to verify share capital and shareholders</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Auditor</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Client</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Medium</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Open</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
  </tr>
  <tr>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Q-012</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">16/03/2026</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">C9</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Obtain post-YE bank statements (June 2025) for subsequent events review</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Auditor</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Client</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Medium</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Open</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
  </tr>
  <tr>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Q-013</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">16/03/2026</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">E4</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Clarify nature of agent fee (RM20,680) and secretarial fee (RM20,985) - obtain invoices</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Auditor</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Client</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Medium</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Open</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
  </tr>
  <tr>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Q-014</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">16/03/2026</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">F3</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Obtain directors&#x27; declaration on completeness of related party disclosures</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Auditor</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Client</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Medium</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;">Open</td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
    <td style="border: 1px solid #ccc; padding: 4px 8px; vertical-align: top; text-align: left;"></td>
  </tr>
</table></div>

</div>

<!-- SIGNOFF: PREPARED BY {{audit.preparer}} ON {{current_date}} -->
