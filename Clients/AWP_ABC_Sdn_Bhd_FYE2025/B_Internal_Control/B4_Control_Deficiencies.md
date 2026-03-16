# B4 - Control Deficiencies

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

To document significant deficiencies in internal control identified during the audit that, in the auditor's professional judgement, are of sufficient importance to merit the attention of those charged with governance, in accordance with **ISA 265 — Communicating Deficiencies in Internal Control to Those Charged with Governance and Management**.

## 2. Standards Reference

| Requirement | ISA Reference |
|-------------|---------------|
| Determine whether deficiencies constitute significant deficiencies | ISA 265.8 |
| Communicate significant deficiencies in writing to TCWG | ISA 265.9 |
| Communicate other deficiencies to management | ISA 265.10 |
| Include description of deficiency and explanation of potential effects | ISA 265.11 |

## 3. Classification Framework

| Classification | Definition | Communication |
|---------------|------------|---------------|
| **Significant Deficiency** | Deficiency or combination of deficiencies that is of sufficient importance to merit TCWG attention | Written communication to TCWG (management letter) |
| **Other Deficiency** | Control deficiency that does not rise to significant level but merits management attention | Communication to management |

---

## 4. Identified Control Deficiencies

### CD-1: Lack of Segregation of Duties

| Attribute | Detail |
|-----------|--------|
| **Classification** | **Significant Deficiency** |
| **Area affected** | All transaction cycles — purchases, payroll, banking |
| **WP Reference** | B1, B3 |
| **Description** | {{company.name}} operates with a single director ({{directors.0.name}}) who has sole authority over all aspects of the business including initiation, authorisation, execution, and recording of transactions. The outsourced accountant ({{company.accountant}}) records entries based solely on information provided by the director. There is no independent oversight or review function. |
| **Risk/Impact** | Errors or irregularities may not be detected on a timely basis. The risk of management override of controls is elevated. Transactions could be initiated and executed without independent verification. |
| **Recommendation** | We recognise that full segregation of duties may not be practical given the entity's size. We recommend: (a) Implementing a periodic independent review of transactions by a second authorised person; (b) Formalising the outsourced accountant's role to include basic verification procedures; (c) Engaging a bookkeeper or accounts executive to provide an additional layer of review. |
| **Management Response** | [TO BE OBTAINED] |

### CD-2: No Formal Purchase Order System

| Attribute | Detail |
|-----------|--------|
| **Classification** | **Other Deficiency** |
| **Area affected** | Expenditure cycle |
| **WP Reference** | B1, B3 |
| **Description** | The company does not operate a formal purchase order system. Expenditure is initiated and approved verbally by the director. There is no documented trail from requisition to order to receipt to payment. |
| **Risk/Impact** | Unauthorised or inappropriate expenditure may not be detected. Lack of audit trail makes it difficult to verify the propriety and necessity of purchases. The advance payment to DE Creative Art Design (resulting in the debit balance of {{sofp.other_receivables|rm}}) may partly reflect the absence of formal purchasing controls. |
| **Recommendation** | Implement a simple purchase order system, even if using basic templates or digital approvals. For expenditure above a defined threshold (e.g., RM5,000), require written authorisation with supporting quotations. |
| **Management Response** | [TO BE OBTAINED] |

### CD-3: Single Bank Signatory

| Attribute | Detail |
|-----------|--------|
| **Classification** | **Significant Deficiency** |
| **Area affected** | Cash and banking cycle |
| **WP Reference** | B1, B3 |
| **Description** | The director is the sole authorised signatory for the company's {{bank.bank_name}} bank account. All payments, including material amounts (property acquisition of {{sofp.ppe_property_cost|rm}}, advances to related company of {{sofp.amount_due_from_related_company|rm}}), are executed with single-person authorisation. |
| **Risk/Impact** | Unauthorised or fraudulent payments could be made without detection. There is no independent check on outgoing payments. Given the material values transacted (total assets of {{sofp.total_assets|rm}}), the absence of dual signatory controls represents a significant risk. |
| **Recommendation** | Appoint at least one additional authorised bank signatory. Implement a dual signatory requirement for payments exceeding a defined threshold (e.g., RM10,000). Consider requiring holding company approval for payments above RM100,000. |
| **Management Response** | [TO BE OBTAINED] |

### CD-4: No Imprest System for Petty Cash

| Attribute | Detail |
|-----------|--------|
| **Classification** | **Other Deficiency** |
| **Area affected** | Cash management |
| **WP Reference** | B1, B3 |
| **Description** | Cash in hand of {{sofp.cash_in_hand|rm}} is maintained without a formal imprest system. There are no documented petty cash policies, no formal custodian designation, and no periodic cash counts or reconciliations. |
| **Risk/Impact** | Cash may be misappropriated or used for unauthorised purposes without detection. The actual cash in hand may differ from the recorded amount. |
| **Recommendation** | Implement a formal petty cash system with: (a) Designated custodian; (b) Defined imprest amount; (c) Documented policies for permissible expenditure; (d) Periodic independent cash counts; (e) Supporting vouchers for all disbursements. |
| **Management Response** | [TO BE OBTAINED] |

### CD-5: No Formal Related Party Transaction Register

| Attribute | Detail |
|-----------|--------|
| **Classification** | **Significant Deficiency** |
| **Area affected** | Related party transactions |
| **WP Reference** | B1, C5 |
| **Description** | The company does not maintain a formal register of related party transactions despite having material related party balances: amount due from related company {{sofp.amount_due_from_related_company|rm}}, amount due from director {{sofp.amount_due_from_director|rm}}, and amount due to holding company {{sofp.amount_due_to_holding_company|rm}}. Terms and conditions of these transactions are not formally documented. |
| **Risk/Impact** | Non-compliance with MPERS Section 33 (Related Party Disclosures). Transactions may not be conducted at arm's length. Difficulty in verifying the nature and terms of transactions. Potential non-compliance with Section 228 Companies Act 2016 for director advances. |
| **Recommendation** | (a) Maintain a formal register of all related party transactions; (b) Document terms and conditions of all intercompany arrangements in formal agreements; (c) Obtain board resolutions for all director transactions per s.228; (d) Perform periodic reconciliation of intercompany balances with counterparties. |
| **Management Response** | [TO BE OBTAINED] |

### CD-6: Informal Supplier Advance Tracking

| Attribute | Detail |
|-----------|--------|
| **Classification** | **Other Deficiency** |
| **Area affected** | Expenditure cycle / receivables |
| **WP Reference** | B1, C6 |
| **Description** | The company made advance payments totalling {{sofp.other_receivables|rm}} to DE Creative Art Design which resulted in a debit balance in the creditor account. This advance/overpayment is not formally tracked, and there is no system to monitor the delivery of services/goods against advances paid. |
| **Risk/Impact** | Advances may not be recovered. Services/goods may not be delivered as expected. The balance may become irrecoverable without active monitoring. |
| **Recommendation** | (a) Implement a formal tracking system for supplier advances; (b) Establish milestones/deliverables against which advances are offset; (c) Perform regular aging reviews of outstanding advances; (d) Reclassify the debit balance from creditors to other receivables (accounting reclassification). |
| **Management Response** | [TO BE OBTAINED] |

### CD-7: No Independent Review of Bank Reconciliations

| Attribute | Detail |
|-----------|--------|
| **Classification** | **Other Deficiency** |
| **Area affected** | Cash and banking |
| **WP Reference** | B1, B3 |
| **Description** | While monthly bank reconciliations are prepared by the outsourced accountant ({{company.accountant}}), there is no formal independent review or sign-off of the reconciliations by the director or any other person. |
| **Risk/Impact** | Errors in the bank reconciliation may go undetected. Unusual or unexplained reconciling items may not be investigated. |
| **Recommendation** | The director should formally review and sign off on each monthly bank reconciliation. Any outstanding reconciling items over 30 days should be investigated and resolved. |
| **Management Response** | [TO BE OBTAINED] |

---

## 5. Summary of Control Deficiencies

| # | Description | Classification | Impact Area | Communicated To |
|---|-------------|---------------|-------------|-----------------|
| CD-1 | Lack of segregation of duties | Significant | All cycles | TCWG |
| CD-2 | No formal PO system | Other | Expenditure | Management |
| CD-3 | Single bank signatory | Significant | Banking | TCWG |
| CD-4 | No petty cash imprest system | Other | Cash | Management |
| CD-5 | No RPT register | Significant | Related parties | TCWG |
| CD-6 | Informal supplier advance tracking | Other | Expenditure/Receivables | Management |
| CD-7 | No independent review of bank reconciliations | Other | Banking | Management |

## 6. Communication Plan

| Action | Target Date | Responsibility |
|--------|-------------|---------------|
| Draft management letter incorporating CD-1 to CD-7 | [DATE] | {{audit.preparer}} |
| Review of management letter | [DATE] | {{audit.engagement_partner}} |
| Issue management letter to TCWG | Before audit report date | {{audit.engagement_partner}} |
| Obtain management responses | [DATE] | {{audit.preparer}} |

## 7. Impact on Audit Approach

The identified deficiencies confirm the assessment in B1 that a **fully substantive audit approach** is appropriate. No reliance is placed on internal controls for any audit area.

The significant deficiencies in particular (CD-1, CD-3, CD-5) require:
- Enhanced professional skepticism throughout the engagement
- Extended substantive procedures for related party transactions (C5)
- Bank confirmation procedures per ISA 505 (C9)
- Mandatory journal entry testing (B2) with focus on management override risk

## 8. Conclusion

Seven control deficiencies have been identified, of which three are assessed as **significant deficiencies** requiring written communication to those charged with governance:

1. **CD-1** — Lack of segregation of duties (inherent in small owner-managed entity)
2. **CD-3** — Single bank signatory (no dual authorisation for payments)
3. **CD-5** — No formal related party transaction register (despite material RPT balances)

These deficiencies are consistent with expectations for a small, newly incorporated entity with a single director. While some deficiencies may be mitigated as the entity matures, we recommend implementing the recommendations above as a matter of priority, particularly regarding dual bank signatory and RPT documentation.

All deficiencies will be formally communicated via the management letter (see T15 template).

| **Prepared by** | {{audit.preparer}} | **Date** | {{current_date}} |
|---|---|---|---|
| **Reviewed by** | {{audit.reviewer}} | **Date** | |
