# F7 — Management Representation Letter (ISA 580)

| Field | Details |
|---|---|
| **Client** | {{company.name}} |
| **Financial Year End** | {{company.financial_year_end}} |
| **Subject** | Draft Management Representation Letter — ISA 580 |
| **W/P Ref** | F7 |
| **Prepared By** | [Preparer] |
| **Date** | [Date] |
| **Reviewed By** | [Reviewer] |
| **Date** | [Date] |

---

## 1. Objective

To obtain written representations from management confirming certain matters relevant to the audit of {{company.name}} for the period ended {{company.financial_year_end}}, in accordance with ISA 580 (Written Representations).

**Note:** This letter must be signed by the director(s) and dated as of the date of the auditor's report. It must NOT be dated earlier than the auditor's report.

---

## 2. Draft Management Representation Letter

---

[Date of auditor's report]

[Auditor's Name]
[Auditor's Address]

Dear Sirs,

### MANAGEMENT REPRESENTATION LETTER

### {{company.name}} (Company No. {{company.registration_no}})
### FINANCIAL STATEMENTS FOR THE PERIOD FROM {{company.date_of_incorporation}} TO {{company.financial_year_end}}

This representation letter is provided in connection with your audit of the financial statements of {{company.name}} ("the Company") for the period from {{company.date_of_incorporation}} to {{company.financial_year_end}}, for the purpose of expressing an opinion as to whether the financial statements give a true and fair view in accordance with the Malaysian Private Entities Reporting Standard ("MPERS") and the provisions of the Companies Act 2016.

We confirm, to the best of our knowledge and belief, having made such inquiries as we considered necessary for the purpose of appropriately informing ourselves, the following representations made to you during your audit:

---

### A. Financial Statements

1. We have fulfilled our responsibilities, as set out in the terms of the audit engagement dated [date], for the preparation of the financial statements in accordance with MPERS and the Companies Act 2016; in particular, the financial statements give a true and fair view in accordance therewith.

2. Significant assumptions used by us in making accounting estimates, including those measured at fair value, are reasonable.

3. Related party relationships and transactions have been appropriately accounted for and disclosed in accordance with MPERS Section 33.

4. All events subsequent to the date of the financial statements and for which MPERS requires adjustment or disclosure have been adjusted or disclosed.

5. The effects of uncorrected misstatements are immaterial, both individually and in the aggregate, to the financial statements as a whole. A list of the uncorrected misstatements is attached to this letter. [Cross-ref: F6]

6. The financial statements have been prepared on the going concern basis, which we consider to be appropriate for the reasons set out in paragraph G below.

---

### B. Completeness of Information

7. We have provided you with:
   - Access to all information of which we are aware that is relevant to the preparation of the financial statements, such as records, documentation and other matters
   - Additional information that you have requested from us for the purpose of the audit
   - Unrestricted access to persons within the entity from whom you determined it necessary to obtain audit evidence

8. All transactions have been recorded in the accounting records and are reflected in the financial statements.

9. We have disclosed to you the results of our assessment of the risk that the financial statements may be materially misstated as a result of fraud.

10. We have disclosed to you all information in relation to fraud or suspected fraud that we are aware of and that affects the entity and involves:
    - Management
    - Employees who have significant roles in internal control
    - Others where the fraud could have a material effect on the financial statements

11. We have disclosed to you all information in relation to allegations of fraud, or suspected fraud, affecting the entity's financial statements communicated by employees, former employees, analysts, regulators, or others.

12. We have disclosed to you all known instances of non-compliance or suspected non-compliance with laws and regulations whose effects should be considered when preparing the financial statements.

13. We have disclosed to you the identity of the entity's related parties and all the related party relationships and transactions of which we are aware.

---

### C. Related Party Transactions

14. We confirm that the following are the complete list of related parties and related party transactions and balances for the period:

| Related Party | Relationship | Nature of Transaction | Balance Outstanding |
|---|---|---|---|
| {{related_parties.holding_company.name}} | {{related_parties.holding_company.relationship}} | {{related_parties.holding_company.nature}} | {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} (payable) |
| {{related_parties.related_company.name}} | {{related_parties.related_company.relationship}} | {{related_parties.related_company.nature}} | {{sofp.current_assets.amount_due_from_related_company|rm}} (receivable) |
| {{related_parties.director.name}} | {{related_parties.director.relationship}} | {{related_parties.director.nature}} | {{sofp.current_assets.amount_due_from_director|rm}} (receivable) |

15. The above related party transactions have been conducted on terms as disclosed in the financial statements. We have disclosed all significant terms and conditions of the related party transactions.

16. There are no related party transactions that have not been properly recorded or disclosed in the financial statements.

---

### D. Director's Advance

17. We confirm that the amount of {{sofp.current_assets.amount_due_from_director|rm}} due from {{related_parties.director.name}} represents [state nature — personal advance / advance for company expenses / other]. [Amend as appropriate]

18. We confirm that this advance [complies / does not comply] with Section 228 of the Companies Act 2016. [Amend as appropriate — if compliant, state the applicable exemption]

19. We confirm that the full amount is recoverable and no impairment allowance is necessary.

---

### E. Holding Company Financial Support

20. We confirm that {{related_parties.holding_company.name}}, the holding company and 100% shareholder of the Company, has provided and will continue to provide financial support to the Company to enable it to meet its obligations as and when they fall due for at least twelve (12) months from the date of approval of the financial statements.

21. We confirm that we have obtained / will obtain a formal letter of financial support from {{related_parties.holding_company.name}} confirming its intention and ability to provide such continued financial support.

22. We are not aware of any circumstances that would prevent {{related_parties.holding_company.name}} from continuing to provide financial support to the Company.

---

### F. Property, Plant and Equipment

23. We confirm that all property, plant and equipment are beneficially owned by the Company and are free from any lien, encumbrance, or charge, except as disclosed in the financial statements.

24. We confirm that the property at No.1, Jalan Eko Botani 2/12, Taman Eko Botani, Johor is held for the purpose of property investment and that there has been no impairment in its value as at {{company.financial_year_end}}.

25. We confirm that the depreciation rates and methods adopted are appropriate and consistently applied.

---

### G. Going Concern

26. We confirm that the financial statements have been prepared on a going concern basis which we consider to be appropriate notwithstanding that:
    - The Company has negative equity of {{sofp.equity.total_equity|rm}}
    - The Company has incurred a net loss of {{soci.loss_for_the_period|rm}} for the period
    - The Company has no operating revenue (revenue: {{soci.revenue|rm}})
    - The Company is dependent on continued financial support from {{related_parties.holding_company.name}}

27. We consider the going concern basis to be appropriate because:
    - {{related_parties.holding_company.name}} has confirmed its intention and ability to continue providing financial support
    - The Company holds property assets with a carrying value of {{sofp.non_current_assets.ppe_property_nbv|rm}}
    - We have plans to generate rental income from the property
    - There is no intention to liquidate the Company or cease trading

28. We have disclosed in the financial statements the material uncertainty that may cast significant doubt about the Company's ability to continue as a going concern.

---

### H. Subsequent Events

29. We confirm that all events occurring subsequent to the date of the financial statements and for which MPERS requires adjustment or disclosure have been adjusted or disclosed in the financial statements.

30. We are not aware of any events or circumstances since {{company.financial_year_end}} that would require adjustment of or disclosure in the financial statements, other than those already disclosed.

---

### I. Litigation and Contingencies

31. We have disclosed to you all known actual or possible litigation and claims whose effects should be considered when preparing the financial statements.

32. There are no pending or threatened litigation, claims, or assessments against the Company as at {{company.financial_year_end}} or up to the date of this letter, other than those already disclosed to you.

---

### J. Compliance with Laws and Regulations

33. We confirm that the Company has complied with all applicable laws and regulations, including but not limited to:
    - Companies Act 2016
    - Income Tax Act 1967
    - Employees Provident Fund Act 1991
    - Employees' Social Security Act 1969
    - Employment Insurance System Act 2017
    - Employment Act 1955

    except as disclosed to you during the audit.

34. We confirm that the Company has filed all required statutory returns with the Suruhanjaya Syarikat Malaysia (SSM).

---

### K. Other Matters

35. We confirm that the Company has satisfactory title to all assets and there are no liens or encumbrances on the Company's assets.

36. We confirm that the Company has complied with all aspects of contractual agreements that could have a material effect on the financial statements in the event of non-compliance.

37. We confirm that we are not aware of any material misstatement in the financial statements.

---

Yours faithfully,

For and on behalf of
**{{company.name}}**

---

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
**{{directors.director_1.name}}**
Director

Date: [Date of auditor's report]

---

## 3. Checklist — MRL Completeness

| # | Required Representation (ISA 580) | Included | Para # |
|---|----------------------------------|----------|--------|
| 1 | Responsibility for FS preparation (ISA 580.10) | Yes | 1 |
| 2 | Provided all relevant information and access (ISA 580.11) | Yes | 7 |
| 3 | All transactions recorded (ISA 580.11) | Yes | 8 |
| 4 | Fraud disclosure (ISA 580.A16) | Yes | 9-11 |
| 5 | Non-compliance with laws disclosure (ISA 580.A17) | Yes | 12, 33 |
| 6 | Related party completeness (ISA 550) | Yes | 13-16 |
| 7 | Going concern appropriateness (ISA 570) | Yes | 26-28 |
| 8 | Subsequent events (ISA 560) | Yes | 29-30 |
| 9 | Uncorrected misstatements (ISA 450) | Yes | 5 |
| 10 | Litigation and contingencies (ISA 501) | Yes | 31-32 |

### Entity-Specific Representations

| # | Specific Matter | Included | Para # |
|---|----------------|----------|--------|
| 1 | Director advance — nature and S228 compliance | Yes | 17-19 |
| 2 | Holding company financial support | Yes | 20-22 |
| 3 | Property ownership and valuation | Yes | 23-25 |
| 4 | Going concern — specific indicators acknowledged | Yes | 26-28 |

---

## 4. Notes for Audit Team

- The MRL must be dated **the same date as the auditor's report**
- Must be signed by {{directors.director_1.name}} as the sole director
- Attach the schedule of unadjusted differences from F6
- Obtain the MRL **BEFORE** signing the auditor's report
- If management refuses to provide any representation, this is a **scope limitation** (ISA 580.19-20) — consider the impact on the audit opinion (F9)

---

| Prepared By | Date | Reviewed By | Date |
|---|---|---|---|
| [Preparer] | [Date] | [Reviewer] | [Date] |

**Cross-references:** F1 — Going Concern | F2 — Subsequent Events | F3 — RPT | F4 — Commitments & Contingencies | F6 — Summary of Differences | F9 — Audit Report | A1 — Engagement Letter
