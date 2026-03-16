# F7 - Management Representation Letter

| Field | Detail |
|-------|--------|
| **Client** | {{company.name}} |
| **Year End** | {{company.financial_year_end}} |
| **Prepared by** | {{audit.preparer}} |
| **Date** | {{current_date}} |
| **Reviewed by** | {{audit.reviewer}} |
| **Review Date** | |

---

> **DRAFT TEMPLATE — requires partner review and signing**
>
> This is a draft template prepared for review. It does not constitute a professional opinion.

## 1. Objective

To obtain written representations from management as required by ISA 580 (Written Representations), confirming matters that are fundamental to the audit of the financial statements.

## 2. Standards

| Standard | Requirement |
|----------|-------------|
| ISA 580 | Written representations |
| ISA 570 | Going concern representations |
| ISA 550 | Related party representations |
| ISA 560 | Subsequent events representations |
| ISA 450 | Uncorrected misstatements representations |

## 3. Status

| Item | Status |
|------|--------|
| Draft prepared | [ ] Yes / [ ] No |
| Sent to management for review | [ ] Yes — Date: [______] / [ ] No |
| Signed by management | [ ] Yes — Date: [______] / [ ] No |
| Filed on audit file | [ ] Yes / [ ] No |

**Timing requirement:** The MRL must be dated as of (and not before) the date of the auditor's report, and must cover all periods referred to in the auditor's report.

---

## DRAFT MANAGEMENT REPRESENTATION LETTER

[ON CLIENT LETTERHEAD]

[Date — same as auditor's report date]

[FIRM NAME]
[FIRM ADDRESS]

Dear Sirs,

**Re: Audit of Financial Statements of {{company.name}} for the Financial Period from Incorporation to {{company.financial_year_end}}**

This representation letter is provided in connection with your audit of the financial statements of {{company.name}} ("the Company") for the financial period from incorporation to {{company.financial_year_end}}, for the purpose of expressing an opinion as to whether the financial statements give a true and fair view of the financial position of the Company as at {{company.financial_year_end}} and of its financial performance and cash flows for the financial period then ended in accordance with the Malaysian Private Entities Reporting Standard ("MPERS") and the Companies Act 2016 in Malaysia.

We confirm, to the best of our knowledge and belief, having made such inquiries as we considered necessary for the purpose of appropriately informing ourselves, the following representations:

### General Representations (ISA 580.10-11)

1. We have fulfilled our responsibilities, as set out in the terms of the audit engagement, for the preparation of the financial statements in accordance with MPERS, including their fair presentation.

2. We have provided you with:
   - (a) Access to all information of which we are aware that is relevant to the preparation of the financial statements, such as records, documentation and other matters;
   - (b) Additional information that you have requested from us for the purpose of the audit; and
   - (c) Unrestricted access to persons within the entity from whom you determined it necessary to obtain audit evidence.

3. All transactions have been recorded in the accounting records and are reflected in the financial statements.

4. We acknowledge our responsibility for the design, implementation and maintenance of internal control relevant to the preparation and fair presentation of financial statements that are free from material misstatement, whether due to fraud or error.

### Financial Statements

5. The financial statements have been prepared in accordance with MPERS and give a true and fair view of the financial position of the Company as at {{company.financial_year_end}} and of its financial performance and cash flows for the financial period then ended.

6. Significant assumptions used in making accounting estimates, including those measured at fair value, are reasonable.

### Completeness of Information

7. We have disclosed to you the results of our assessment of the risk that the financial statements may be materially misstated as a result of fraud.

8. We have disclosed to you all information in relation to:
   - (a) Fraud or suspected fraud that we are aware of and that affects the Company and involves management, employees who have significant roles in internal control, or others where the fraud could have a material effect on the financial statements; and
   - (b) Allegations of fraud, or suspected fraud, affecting the Company's financial statements communicated by employees, former employees, analysts, regulators or others.

9. We have disclosed to you all known instances of non-compliance or suspected non-compliance with laws and regulations whose effects should be considered when preparing financial statements.

10. We have disclosed to you all known actual or possible litigation and claims whose effects should be considered when preparing the financial statements.

### Related Parties (ISA 550)

11. We have disclosed to you the identity of the Company's related parties and all the related party relationships and transactions of which we are aware. The related parties are:
   - (a) {{related_parties.holding_company.name}} — holding company
   - (b) {{related_parties.related_company.name}} — related company (common director/shareholder)
   - (c) {{related_parties.director.name}} — director

12. All related party transactions have been appropriately accounted for and disclosed in accordance with MPERS Section 33.

13. The related party balances as at {{company.financial_year_end}} are as follows:
   - Amount due to holding company: {{sofp.amount_due_to_holding_company|rm}}
   - Amount due from related company: {{sofp.amount_due_from_related_company|rm}}
   - Amount due from director: {{sofp.amount_due_from_director|rm}}

### Going Concern (ISA 570)

14. We confirm that the financial statements have been prepared on the going concern basis of accounting, which we consider to be appropriate.

15. We acknowledge the existence of the following conditions that may cast significant doubt on the Company's ability to continue as a going concern:
   - Net liability position of {{sofp.net_assets|rm}}
   - No revenue-generating activities during the period
   - Dependence on financial support from the holding company, {{related_parties.holding_company.name}}

16. We confirm that {{related_parties.holding_company.name}} has provided a financial support letter confirming continued financial support for at least 12 months from the date of approval of the financial statements. [Conditional — pending receipt of financial support letter]

17. We have disclosed in the financial statements all matters of which we are aware that are relevant to the Company's ability to continue as a going concern, including significant conditions and events, and our plans.

### Subsequent Events (ISA 560)

18. All events subsequent to the date of the financial statements and for which MPERS Section 32 requires adjustment or disclosure have been adjusted or disclosed.

19. There have been no events or transactions since {{company.financial_year_end}} that would require adjustment of or disclosure in the financial statements, other than those already disclosed. [Amend if subsequent events identified]

### Uncorrected Misstatements (ISA 450)

20. We have considered the uncorrected misstatements brought to our attention and summarised in the attached schedule, and believe the effects of these uncorrected misstatements are immaterial, both individually and in the aggregate, to the financial statements as a whole.

[Attach schedule of uncorrected misstatements from F6, if any]

### Tax

21. We have complied with all tax obligations and have made adequate provision for all tax liabilities. All tax returns have been filed on time.

22. There are no tax disputes, assessments, or penalties outstanding with the Inland Revenue Board of Malaysia (LHDN).

### Property, Plant and Equipment

23. The Company has satisfactory title to all assets, and there are no liens or encumbrances on the Company's assets other than those disclosed in the financial statements.

24. Property, plant and equipment are stated at cost less accumulated depreciation. The depreciation methods and useful lives are appropriate.

### Compliance

25. The Company has complied with all aspects of contractual agreements that could have a material effect on the financial statements in the event of non-compliance.

26. The Company has complied with all applicable provisions of the Companies Act 2016.

Yours faithfully,

For and on behalf of {{company.name}}

______________________________
{{directors[0].name}}
Director

Date: ___________________

---

## 4. MRL Checklist

| Representation Area | Included? | ISA Reference |
|---------------------|-----------|---------------|
| Responsibility for financial statements | [ ] | ISA 580.10 |
| Access to information provided | [ ] | ISA 580.11 |
| Completeness of transactions recorded | [ ] | ISA 580.11 |
| Fraud disclosure | [ ] | ISA 240 |
| Non-compliance with laws | [ ] | ISA 250 |
| Litigation and claims | [ ] | ISA 501 |
| Related party disclosures | [ ] | ISA 550 |
| Going concern | [ ] | ISA 570 |
| Subsequent events | [ ] | ISA 560 |
| Uncorrected misstatements | [ ] | ISA 450 |
| Accounting estimates | [ ] | ISA 540 |
| Title to assets | [ ] | General |
| Tax compliance | [ ] | General |

## 5. Conclusion

The management representation letter template has been prepared covering all required representations per ISA 580 and related standards. The letter must be:

1. Dated the same as the auditor's report
2. Signed by the director ({{directors[0].name}})
3. Obtained **before** the auditor's report is issued
4. Filed on the audit working paper file

**Outstanding:** Financial support letter from {{related_parties.holding_company.name}} must be obtained before the going concern representation (paragraph 16) can be finalised.

---

| **Prepared by** | **Reviewed by** |
|-----------------|-----------------|
| {{audit.preparer}} | {{audit.reviewer}} |
| Date: {{current_date}} | Date: |
