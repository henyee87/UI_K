# D5 — Amount Due to Holding Company

| | |
|---|---|
| **Client** | {{company.name}} |
| **Year End** | {{company.financial_year_end}} |
| **Subject** | Amount Due to Holding Company — {{related_parties.holding_company.name}} |
| **W/P Ref** | D5 |
| **Prepared By** | [Preparer] |
| **Date** | 2026-03-15 |
| **Reviewed By** | [Reviewer] |

---

## 1. Objective

To obtain sufficient appropriate audit evidence that:
- The amount due to holding company is a valid obligation of the entity;
- The balance is complete, accurate, and correctly valued at the reporting date;
- The terms and conditions of the arrangement are identified and evaluated;
- Classification as current or non-current is appropriate;
- Related party disclosures comply with ISA 550, {{company.reporting_framework}} Section 33, and the Companies Act 2016;
- Going concern implications of the balance are assessed.

---

## 2. Risk Assessment & Assertion Linkage (ISA 315 / ISA 330)

| Assertion | Risk Level | Risk Description | Ref to A4 |
|---|---|---|---|
| **Existence/Occurrence** | Medium | Liability may not represent genuine obligation | A4-D5-1 |
| **Completeness** | High | Additional amounts due may not be recorded; cut-off risk | A4-D5-2 |
| **Accuracy/Valuation** | Medium | Balance may be misstated; FX translation if applicable | A4-D5-3 |
| **Rights & Obligations** | High | Terms not formally documented; repayment obligation unclear | A4-D5-4 |
| **Classification** | High | Current vs non-current depends on repayment terms (undocumented) | A4-D5-5 |
| **Presentation & Disclosure** | High | Related party balance requires extensive disclosure (ISA 550 / MPERS S.33) | A4-D5-6 |

**Overall Risk Assessment:** High — This is the single largest balance on the SOFP ({{sofp.non_current_liabilities.amount_due_to_holding_company|rm}}), represents funding from a foreign related party, terms are not formally documented, and the entity is entirely dependent on this funding. ISA 550 heightened procedures apply.

---

## 3. Balance Summary

| Detail | Amount / Description |
|---|---|
| **Holding company** | {{related_parties.holding_company.name}} |
| **Relationship** | {{related_parties.holding_company.relationship}} |
| **Country** | {{related_parties.holding_company.country}} |
| **Balance at {{company.financial_year_end}}** | {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} |
| **Opening balance** | Nil (first financial period) |
| **Nature of balance** | {{related_parties.holding_company.nature}} |
| **Interest rate** | Nil — appears interest-free |
| **Repayment terms** | Not formally documented — no fixed repayment schedule |
| **Security/collateral** | None identified |
| **Classification** | Non-current liability (no demand for repayment expected within 12 months) |

---

## 4. Movement Schedule

| | RM | Reference |
|---|---|---|
| **Opening balance** | Nil | First financial period |
| Funds received from {{related_parties.holding_company.name}} | {{related_company_account.abc_holding_co.cash_injected|rm}} | Bank statements / GL |
| Repayments made | Nil | No repayments during the period |
| Interest charged | Nil | Interest-free arrangement |
| Foreign exchange adjustment | Nil | To verify — original currency of funding |
| **Closing balance** | {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} | TB / SOFP |

---

## 5. Audit Procedures Performed

### 5.1 Existence & Occurrence (ISA 550)

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Agreed balance of {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} to trial balance and general ledger | [ ] | [Result] |
| 2 | Traced cash receipts from holding company to bank statements — verify actual funds received | [ ] | [Result] |
| 3 | Reviewed GL detail for nature of each transaction credited to this account | [ ] | [Result] |
| 4 | Confirmed {{related_parties.holding_company.name}} is the registered holding company per SSM records | [ ] | [Result] |
| 5 | Obtained board resolution / management representation on the nature and purpose of the advance | [ ] | [Result] |

### 5.2 Completeness

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Reviewed bank statements for any receipts from the holding company not recorded in the GL | [ ] | [Result] |
| 2 | Reviewed post year-end transactions for any additional amounts received before period-end but recorded late | [ ] | [Result] |
| 3 | Inquired of management whether all amounts from the holding company have been recorded | [ ] | [Result] |
| 4 | Compared total cash inflows from holding company per bank statements to total credits in GL | [ ] | [Result] |

### 5.3 Accuracy & Valuation

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Recalculated balance by summing all transactions in the holding company account during the period | [ ] | [Result] |
| 2 | Determined original currency of funding — if not RM, verify exchange rate applied | [ ] | [Result] |
| 3 | Assessed whether any interest should be imputed under MPERS (if below-market-rate terms) | [ ] | See Section 7 |
| 4 | Verified no foreign exchange gains/losses should be recognised | [ ] | [Result] |

### 5.4 Rights & Obligations

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Inspected any loan agreement or formal documentation between the parties | [ ] | [Result — expect none] |
| 2 | Obtained written confirmation of the terms from {{related_parties.holding_company.name}} | [ ] | [Result] |
| 3 | Confirmed no security or collateral has been pledged against this balance | [ ] | [Result] |
| 4 | Reviewed board minutes for any resolutions regarding the intercompany balance | [ ] | [Result] |

### 5.5 Classification (Current vs Non-Current)

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Inquired of management on expected repayment timeline | [ ] | [Result] |
| 2 | Obtained letter of financial support / confirmation that holding company will not demand repayment within 12 months | [ ] | [Result] |
| 3 | Assessed whether classification as non-current is appropriate under MPERS S.4 | [ ] | See Section 6 |
| 4 | Reviewed for any demand clauses that would require current classification | [ ] | [Result] |

### 5.6 Confirmation Procedures (ISA 505)

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Sent balance confirmation to {{related_parties.holding_company.name}} requesting confirmation of: | [ ] | [Result] |
| | — Balance outstanding at {{company.financial_year_end}} | | |
| | — Terms and conditions (interest rate, repayment schedule, security) | | |
| | — Whether holding company intends to demand repayment within 12 months | | |
| 2 | Follow up on non-reply (second request / alternative procedures) | [ ] | [Result] |
| 3 | If confirmation not received — perform alternative procedures: | [ ] | |
| | — Agree to holding company's accounting records (if accessible) | | |
| | — Trace all cash flows to/from holding company via bank statements | | |
| | — Obtain management representation | | |

### 5.7 Presentation & Disclosure (ISA 550 / MPERS S.33)

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Verified separate line item disclosure on SOFP | [ ] | [Result] |
| 2 | Verified related party disclosure note includes: | [ ] | |
| | — Name of holding company | | |
| | — Nature of relationship | | |
| | — Nature and amount of transaction | | |
| | — Outstanding balance and terms | | |
| 3 | Verified ultimate holding company disclosed | [ ] | [Result] |
| 4 | Confirmed going concern note cross-references this balance | [ ] | Refer F1 |

---

## 6. Classification Assessment — Current vs Non-Current

| Criterion | Assessment |
|---|---|
| **Formal repayment terms** | No formal loan agreement — no fixed repayment date |
| **Demand feature** | No formal demand clause identified |
| **Management intent** | Management expects holding company to continue supporting the entity |
| **Letter of financial support** | **To be obtained** — critical for non-current classification and going concern |
| **Holding company's financial capacity** | To be assessed — foreign entity, financial statements not available |

**Classification conclusion:** Classified as **non-current liability** on the basis that:
1. There is no expectation of repayment within 12 months of the reporting date;
2. The holding company has been providing ongoing financial support;
3. A letter of financial support is to be obtained confirming no demand for repayment within 12 months.

**If the letter of financial support is NOT obtained**, reclassification to current liability would be required, which would result in net current liabilities and further heighten the going concern risk.

---

## 7. Accounting Considerations — MPERS

### 7.1 Below-Market Interest Rate

Under MPERS Section 11 (Basic Financial Instruments), a loan at below-market rate from a related party may be accounted for at transaction price (i.e., at the actual amount advanced). No requirement to impute interest at fair value for private entities under MPERS (unlike MFRS 9).

**Conclusion:** The interest-free nature of the advance does not require a fair value adjustment under MPERS. The balance is correctly stated at the amount advanced of {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}}.

### 7.2 Foreign Currency

If the advance was denominated in a foreign currency:
- The balance must be retranslated at the closing rate per MPERS Section 30;
- Any exchange differences recognised in profit or loss.
- **Action required:** Confirm the original currency of the advance. If in RM, no FX adjustment needed.

---

## 8. Transfer Pricing Implications (S.140A Income Tax Act 1967)

| Consideration | Assessment |
|---|---|
| **Related party status** | Yes — 100% foreign-owned holding company |
| **Interest-free loan** | Below arm's length terms — a comparable third-party loan would bear interest |
| **S.140A exposure** | IRB may impute interest income in the holding company or disallow the interest-free benefit |
| **Transfer pricing documentation** | Entity should maintain contemporaneous transfer pricing documentation |
| **Action** | Raise with tax agent ({{company.tax_agent}}) for consideration in tax computation |

---

## 9. Going Concern Linkage

This balance is **central to the going concern assessment**:

| Factor | Detail |
|---|---|
| Entity's equity | {{sofp.equity.total_equity|rm}} (negative) |
| Amount due to holding company | {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} |
| Ratio: holding co balance to total assets | {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} / {{sofp.total_assets|rm}} = ~102% |
| Entity's dependency | **Total dependency** — entity cannot operate without holding company support |
| Key requirement | **Letter of financial support** from {{related_parties.holding_company.name}} |

**Cross-reference:** F1 — Going Concern Assessment

---

## 10. Evidence Evaluation (ISA 500)

| Evidence | Source | Reliability | Obtained |
|---|---|---|---|
| Balance confirmation from {{related_parties.holding_company.name}} | External (holding company) | High | [ ] |
| Bank statements — cash receipts traced | External (bank) | High | [ ] |
| General ledger — holding company account | Client records | Moderate | [ ] |
| Board minutes / resolutions | Client records | Moderate | [ ] |
| Loan agreement / formal documentation | Client records | High (if exists) | [ ] |
| Letter of financial support | External (holding company) | High | [ ] |
| Management representation letter | Client | Low-Moderate | [ ] |

---

## 11. Issues & Matters Arising

| # | Issue | Impact | Action Required | Status |
|---|---|---|---|---|
| 1 | **No formal loan agreement** — terms not documented | High | Obtain written confirmation of terms from holding company; include in management representation letter | Open |
| 2 | **Letter of financial support not yet obtained** | High | Critical for going concern and non-current classification. Must be obtained before signing. | Open |
| 3 | **Balance confirmation not yet received** | High | Send ISA 505 confirmation request to {{related_parties.holding_company.name}} | Open |
| 4 | **Transfer pricing risk** — interest-free loan from foreign holding company | Medium | Raise with tax agent ({{company.tax_agent}}); consider TP documentation requirements | Open |
| 5 | **Original currency of advance** — if not RM, FX retranslation needed | Medium | Confirm with management whether funds were received in RM or foreign currency | Open |
| 6 | **Holding company financial capacity** — not assessed | Medium | Request financial information on {{related_parties.holding_company.name}} to assess ability to provide ongoing support | Open |

---

## 12. Conclusion

Based on the audit procedures performed:

- The amount due to holding company of {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} represents funds advanced by {{related_parties.holding_company.name}} (sole shareholder) to finance the entity's operations and property acquisition during the first financial period.
- The balance is interest-free with no formal repayment terms.
- Classification as non-current liability is appropriate **subject to** obtaining a letter of financial support confirming no demand for repayment within 12 months.
- The entity is entirely dependent on the continued financial support of the holding company.

**The following must be obtained before the audit opinion is signed:**
1. Balance confirmation from {{related_parties.holding_company.name}} (ISA 505);
2. Letter of financial support (going concern / F1);
3. Management representation confirming terms and conditions.

**Subject to** the resolution of the above open items, the balance of {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} is **fairly stated** in accordance with {{company.reporting_framework}}. Related party disclosures must comply with MPERS Section 33.

| | |
|---|---|
| **Prepared by** | [Signature] |
| **Date** | [Date] |
| **Reviewed by** | [Signature] |
| **Date** | [Date] |
