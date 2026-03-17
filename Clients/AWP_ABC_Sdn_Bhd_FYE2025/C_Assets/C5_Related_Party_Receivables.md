# C5 - Related Party Receivables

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

To obtain sufficient appropriate audit evidence that amounts due from related parties as presented in the statement of financial position:
- **Exist** and are valid receivable balances at the reporting date
- Are **complete** — all related party receivables are identified and recorded
- Are **accurately** measured and **recoverable**
- The entity has **rights** to collect these amounts
- Are **properly disclosed** in accordance with MPERS Section 33 (Related Party Disclosures) and ISA 550

**Cross-reference:** Risk assessment A4 (significant risk — RPT), Materiality assessment (PM: {{audit.materiality.performance_materiality|rm}})

## 2. Standards Reference

| Standard | Requirement |
|----------|------------|
| **ISA 550** | Identify related parties, understand RPT, assess risk of material misstatement |
| **MPERS Section 33** | Disclosure of related party relationships and transactions |
| **Companies Act 2016 s.228** | Restrictions on loans to directors — board approval required |
| **Companies Act 2016 s.229** | Disclosure of director interests in contracts |

## 3. Materiality Assessment

| Measure | Amount | Comment |
|---------|--------|---------|
| Amount due from related company | {{sofp.amount_due_from_related_company|rm}} | **Highly material** — 57% of total assets |
| Amount due from director | {{sofp.amount_due_from_director|rm}} | Below PM individually — but director balance requires statutory compliance testing |
| Total related party receivables | [{{sofp.amount_due_from_related_company}} + {{sofp.amount_due_from_director}}] | Combined: highly material |
| Planning materiality | {{audit.materiality.planning_materiality|rm}} | |
| Performance materiality | {{audit.materiality.performance_materiality|rm}} | |
| Total assets | {{sofp.total_assets|rm}} | |

**Risk assessment:** Related party transactions are assessed as a **significant risk** due to:
- Material balances relative to total assets
- Owner-managed entity with potential for non-arm's length transactions
- Maiden year — no history of RPT management
- Director advance — statutory compliance requirements
- Going concern dependency on holding company funding

## 4. Related Party Identification (ISA 550)

### 4.1 Identified Related Parties

| # | Related Party | Relationship | Nature | Balance |
|---|--------------|-------------|--------|---------|
| 1 | ABC Holding Co., Ltd | Holding company | Shareholder | Amount due TO: {{sofp.amount_due_to_holding_company|rm}} (see D5) |
| 2 | ABC Related Co Sdn. Bhd. | Related company (common director/shareholder) | Related entity | Amount due FROM: {{sofp.amount_due_from_related_company|rm}} |
| 3 | {{directors.0.name}} | Director | Key management personnel | Amount due FROM: {{sofp.amount_due_from_director|rm}} |
| 4 | Long Xiongying | Shareholder | Shareholder | No balance identified |

### 4.2 Completeness of Related Party Identification

| Procedure | Done? | Result |
|-----------|-------|--------|
| Inquire management about related parties | [PENDING] | [TO BE COMPLETED] |
| Review SSM records for common directors/shareholders | [PENDING] | [TO BE COMPLETED] |
| Review GL for transactions with connected parties | [DONE] | Related party accounts identified (450-xxxx series) |
| Review minutes of directors' meetings | [PENDING] | [TO BE COMPLETED] |
| Review prior period financial statements | N/A | Maiden year — no prior period FS |
| Obtain written representation on completeness of RPT disclosure | [PENDING] | To be included in management representation letter (F7) |

---

## 5. Amount Due from Related Company — ABC Related Co Sdn. Bhd.

### 5.1 Balance Details

| Detail | Value |
|--------|-------|
| **Related party** | ABC Related Co Sdn. Bhd. |
| **Relationship** | Related company (common director/shareholder) |
| **GL Code** | 450-0000 |
| **Closing balance** | {{sofp.amount_due_from_related_company|rm}} (Dr) |
| **Nature** | Loan advanced, payments on behalf |
| **Terms** | [TO BE CONFIRMED — interest rate, repayment schedule, security] |

### 5.2 Movement Schedule

| Transaction | Amount (RM) |
|-------------|------------|
| Opening balance (maiden year) | Nil |
| Cash injected to related company | 1,000.00 |
| Payment received from related company | (200.00) |
| Payment on behalf — tax | 26,167.00 |
| Loan to related company | 3,950,000.00 |
| **Closing balance** | **{{sofp.amount_due_from_related_company|rm}}** |

**Reconciliation check:** 0 + 1,000 - 200 + 26,167 + 3,950,000 = 3,976,967 vs GL balance of {{sofp.amount_due_from_related_company|rm}}. [VERIFY — difference of RM62,034 to be investigated against detailed GL entries]

### 5.3 Substantive Testing Procedures

| # | Procedure | Status | Result |
|---|-----------|--------|--------|
| 1 | **Confirmation** — Send balance confirmation to ABC Related Co Sdn. Bhd. requesting confirmation of amount owing as at {{company.financial_year_end}} | [PENDING] | [ISA 505 — external confirmation. Prepare confirmation letter — see T4 template] |
| 2 | **Loan agreement** — Inspect formal loan agreement between {{company.name}} and ABC Related Co Sdn. Bhd. | [PENDING] | [CRITICAL — verify whether formal agreement exists. If not, this is a control deficiency (see B4-CD5)] |
| 3 | **Trace to bank statements** — Verify material transfers to related company against {{bank.bank_name}} bank statements | [PENDING] | [Trace loan of RM3,950,000 and other transfers to bank records] |
| 4 | **Board resolution** — Verify that the loan was approved by the board of directors | [PENDING] | [Obtain board resolution/director written resolution approving loan] |
| 5 | **Terms verification** — Confirm whether the loan is interest-bearing, secured, and has defined repayment terms | [PENDING] | [If non-interest bearing, assess whether below-market interest constitutes a related party benefit requiring disclosure per MPERS 33] |
| 6 | **Recoverability assessment** — Assess the ability of ABC Related Co Sdn. Bhd. to repay the amount | [PENDING] | [Request financial statements of ABC Related Co. Consider need for impairment assessment per MPERS Section 27] |
| 7 | **Transfer pricing** — Consider whether intercompany transactions are at arm's length | [PENDING] | [Assess transfer pricing risk under Income Tax Act 1967 s.140A] |
| 8 | **Counter-party GL reconciliation** — Request GL extract from ABC Related Co showing reciprocal balance | [PENDING] | [Verify counterparty records amount due TO {{company.name}}] |

### 5.4 Recoverability Assessment

| Factor | Assessment |
|--------|------------|
| Financial position of related company | [TO BE ASSESSED — request FS of ABC Related Co Sdn. Bhd.] |
| History of repayment | No history — maiden year |
| Formal repayment terms | [TO BE CONFIRMED] |
| Security/collateral | [TO BE CONFIRMED] |
| Management intent | [TO BE CONFIRMED — is this a long-term investment or short-term advance?] |
| Impairment required? | [TO BE DETERMINED after above assessment] |
| **Classification** | Current asset (repayable within 12 months) or non-current? [TO BE CONFIRMED based on terms] |

### 5.5 Key Concerns

1. **Materiality:** The balance of {{sofp.amount_due_from_related_company|rm}} represents approximately 57% of total assets — any impairment would have a significant impact on the financial statements and going concern assessment.
2. **No formal agreement:** If no formal loan agreement exists, this raises concerns about the enforceability of the receivable and the appropriateness of recognising it as an asset.
3. **Recoverability:** Without evidence of the related company's ability to repay, there may be a need for impairment provisioning.
4. **Current/non-current classification:** If no defined repayment date, consider whether classification as current asset is appropriate.

---

## 6. Amount Due from Director — {{directors.0.name}}

### 6.1 Balance Details

| Detail | Value |
|--------|-------|
| **Director** | {{directors.0.name}} |
| **GL Code** | 450-0003 |
| **Closing balance** | {{sofp.amount_due_from_director|rm}} (Dr) |
| **Nature** | Advance to director |
| **Opening balance** | Nil (maiden year) |

### 6.2 Movement Schedule

| Transaction | Amount (RM) |
|-------------|------------|
| Opening balance | Nil |
| Advance to director | {{sofp.amount_due_from_director|rm}} |
| Repayments during the year | Nil |
| **Closing balance** | **{{sofp.amount_due_from_director|rm}}** |

### 6.3 Companies Act 2016 — Section 228 Compliance

**Section 228 — Prohibition and Restriction on Loans to Directors**

| Requirement | Compliance Status |
|-------------|-------------------|
| s.228(1): Loan to director requires board approval | [TO BE VERIFIED — obtain board resolution] |
| s.228(2): Loan terms must be disclosed to members at next AGM | [TO BE VERIFIED] |
| s.228(3): Exceptions — advance for meeting expenses, home loan schemes | [ASSESS — does the advance of {{sofp.amount_due_from_director|rm}} fall within any exception?] |
| s.228(6): Contravention is an offence | [If no board approval, potential non-compliance] |

**Critical:** If the advance of {{sofp.amount_due_from_director|rm}} to {{directors.0.name}} was made without proper board approval, this constitutes a potential contravention of Section 228 of the Companies Act 2016. This must be reported to those charged with governance.

### 6.4 Substantive Testing Procedures — Director Advance

| # | Procedure | Status | Result |
|---|-----------|--------|--------|
| 1 | **Board resolution** — Obtain and inspect board resolution or written resolution approving the advance to {{directors.0.name}} | [PENDING] | [CRITICAL — s.228 compliance] |
| 2 | **Trace to bank statement** — Verify the advance of {{sofp.amount_due_from_director|rm}} was paid to director via bank | [PENDING] | [Trace to {{bank.bank_name}} bank statement] |
| 3 | **Terms** — Confirm terms of the advance (interest, repayment date, purpose) | [PENDING] | [Obtain from management] |
| 4 | **Recoverability** — Assess director's ability and intent to repay | [PENDING] | [Consider director's personal financial position] |
| 5 | **Confirmation** — Obtain written confirmation from {{directors.0.name}} of the amount owing | [PENDING] | [Include in director's representation or separate confirmation] |
| 6 | **Subsequent repayment** — Check if any repayment received post-year end | [PENDING] | [Review post-YE bank statements] |
| 7 | **Disclosure** — Ensure proper disclosure per MPERS 33 and s.228 | [PENDING] | [To be reflected in Notes to FS] |

### 6.5 Key Concerns — Director Advance

1. **Section 228 compliance** is critical — if no board resolution exists, this is a legal non-compliance matter that must be communicated to TCWG
2. The advance has a round amount ({{sofp.amount_due_from_director|rm}}) suggesting it is a deliberate cash advance rather than expenses reimbursement
3. No repayment during the period — recoverability to be assessed
4. As a related party transaction, proper disclosure in the financial statements is mandatory

---

## 7. Assertion-Level Testing Summary

| Assertion | Risk | Procedures | Result |
|-----------|------|-----------|--------|
| **Existence** | High | External confirmation from related company; trace to bank statements; director confirmation | [PENDING — confirmations to be sent] |
| **Rights & Obligations** | High | Inspect loan agreements; verify board resolutions; s.228 compliance | [PENDING — documents to be obtained] |
| **Completeness** | Moderate | GL scan for unidentified RPT; inquire management; review bank transfers for undisclosed RPT | [GL analysis completed — no undisclosed RPT identified from available records] |
| **Accuracy/Valuation** | High | Recoverability assessment for both balances; impairment assessment | [PENDING — financial position of related company to be obtained] |
| **Classification** | Moderate | Determine current vs non-current based on repayment terms | [PENDING — terms to be confirmed] |
| **Presentation/Disclosure** | High | MPERS 33 disclosure requirements; s.228 disclosure | [To be verified against final FS] |

## 8. Evidence Evaluation

| Evidence Type | Source | Reliability | Obtained? |
|---------------|--------|-------------|-----------|
| Balance confirmation — related company | External | **High** | [PENDING] |
| Director confirmation | Internal/Related party | **Moderate** | [PENDING] |
| Loan agreement | Internal | **Moderate** | [PENDING] |
| Board resolution | Internal | **Moderate** | [PENDING] |
| Bank statements | External ({{bank.bank_name}}) | **High** | [AVAILABLE] |
| Financial statements of related company | Related party | **Moderate** | [PENDING] |
| GL and TB | Internal | **Moderate** | [OBTAINED] |
| SSM company search | External | **High** | [PENDING] |

## 9. ISA 550 — Related Party Risk Assessment Summary

| Risk Factor | Assessment | Impact on Audit |
|-------------|------------|-----------------|
| Nature of relationship | High — holding company, related company, director | Extended procedures required |
| Significance of balances | High — {{sofp.amount_due_from_related_company|rm}} is 57% of total assets | Material to FS and going concern |
| Arm's length | Unknown — terms not formally documented | Verify with management; consider transfer pricing |
| Business rationale | To be assessed — appears to be group funding/investment | Inquire management |
| Management override | High — sole director controls all RPT | JE testing (B2), professional skepticism |
| Disclosure completeness | To be assessed | MPERS 33 checklist to be applied |

## 10. Outstanding Matters

| # | Item | Priority | Status |
|---|------|----------|--------|
| 1 | Balance confirmation from ABC Related Co Sdn. Bhd. | **Critical** | To be sent |
| 2 | Board resolution for loan to related company | **Critical** | PBC requested |
| 3 | Board resolution for advance to director (s.228) | **Critical** | PBC requested |
| 4 | Formal loan agreement with related company | **High** | PBC requested |
| 5 | Financial statements of ABC Related Co Sdn. Bhd. | **High** | PBC requested |
| 6 | Written confirmation from {{directors.0.name}} of balance owing | **High** | To be obtained |
| 7 | Terms of director advance (interest, repayment, purpose) | **High** | Query raised |
| 8 | SSM search — verify corporate structure | **Moderate** | PBC requested |
| 9 | Post-YE bank statements — check for repayments | **Moderate** | PBC requested |
| 10 | Transfer pricing documentation (if applicable) | **Low** | Query raised |

## 11. Conclusion

Based on the audit procedures performed:

1. **Amount due from related company ({{sofp.amount_due_from_related_company|rm}})** is the most material receivable balance, representing approximately 57% of total assets. This balance requires:
   - External confirmation (ISA 505)
   - Loan agreement inspection
   - Recoverability assessment (request related company FS)
   - Board approval verification
   - Appropriate disclosure per MPERS Section 33

2. **Amount due from director ({{sofp.amount_due_from_director|rm}})** requires:
   - Section 228 Companies Act 2016 compliance verification (board resolution)
   - Director confirmation
   - Recoverability assessment
   - Proper disclosure

3. **Key risk areas:**
   - Recoverability of the related company balance is critical to the going concern assessment (the company is already in a net liability position of {{sofp.net_assets|rm}})
   - If the related company cannot demonstrate ability to repay, impairment provisioning may be necessary, which would further worsen the net liability position
   - Section 228 compliance for the director advance is a legal compliance matter

**Subject to satisfactory completion of the outstanding procedures above (particularly confirmations, loan agreements, and recoverability assessments), the related party receivable balances will be assessed for fair presentation in accordance with MPERS and statutory requirements.**

| **Prepared by** | {{audit.preparer}} | **Date** | {{current_date}} |
|---|---|---|---|
| **Reviewed by** | {{audit.reviewer}} | **Date** | |

---

## 12. Confirmation Letters (ISA 505)

### 12.1 Related Company Confirmation — ABC Related Co Sdn. Bhd.

> **DRAFT TEMPLATE — REQUIRES PARTNER REVIEW AND SIGNING**
> *This is a draft template prepared for review. It does not constitute a professional opinion.*

<p style="margin: 15px 0;">
<a href="C_Assets/C5_Confirmation_Related_Company.docx" download style="display: inline-block; padding: 10px 20px; background: #1a73e8; color: #fff; text-decoration: none; border-radius: 6px; font-weight: bold; font-size: 14px;">&#11015; Download C5_Confirmation_Related_Company.docx</a>
</p>

***

<div style="border: 1px solid #ccc; padding: 30px 40px; margin: 20px 0; background: #fff; font-family: 'Times New Roman', serif; line-height: 1.6; max-width: 800px;">

<p style="text-align: center; font-weight: bold;">[FIRM LETTERHEAD]</p>
<p><strong>Our Ref:</strong>&emsp;[FIRM REF]/CONF/RPT-RC</p>
<p><strong>Date:</strong>&emsp;&emsp;[DATE]</p>
<br>
<p><strong>The Director</strong><br>ABC Related Co Sdn. Bhd.<br>[Address of Related Company]</p>
<br>
<p>Dear Sir/Madam,</p>
<br>
<p style="text-align: center; font-weight: bold; text-decoration: underline;">CONFIRMATION OF BALANCES AND TRANSACTIONS</p>
<br>
<p>In connection with the audit of the financial statements of {{company.name}} (Company No. {{company.registration_number}}) for the financial period ended {{company.financial_year_end}}, we would be grateful if you could confirm directly to us the following information as at {{company.financial_year_end}}.</p>

<p><strong>1.&emsp;Balance Confirmation</strong></p>

<p>According to the accounting records of {{company.name}}, the following balance was due from your company as at {{company.financial_year_end}}:</p>

| Description | Amount (RM) |
|-------------|-------------|
| **Amount due from ABC Related Co Sdn. Bhd.** | **{{sofp.amount_due_from_related_company|rm}}** |

<p><strong>2.&emsp;Transaction Listing</strong></p>

<p>The following transactions were recorded during the financial period ended {{company.financial_year_end}}:</p>

| Date | Reference | Description | Debit (RM) | Credit (RM) |
|------|-----------|-------------|-----------|------------|
| 17/06/2024 | OR-2406001 | Fund received | | 1,000 |
| 04/07/2024 | JV-2407002 | Government fee, car wrap, power door for car | | 3,100 |
| 22/07/2024 | PV-2407001 | Payment for dormant activation | 200 | |
| 31/07/2024 | JV-2407001 | Reclassification of payments on behalf | | 26,167 |
| 12/08/2024 | OR-2408001 | Refund — discount from motor vehicle purchase | | 5,000 |
| 08/03/2025 | PV-2503001 | Loan to related company | 3,950,000 | |
| | | **Total** | **3,950,200** | **35,267** |
| | | **Net balance due from your company** | | **3,914,933** |

<p><strong>3.&emsp;Terms and Conditions</strong></p>

<p>Please also confirm:</p>
<p>(a)&emsp;The terms of the balance (interest rate, repayment terms, security)</p>
<p>(b)&emsp;Whether any formal agreement exists for the above balance</p>
<p>(c)&emsp;Whether the balance is subject to any right of set-off</p>
<p>(d)&emsp;Whether there are any other balances or transactions not listed above</p>

<br>
<p>Yours faithfully,</p>
<br>
<p>______________________________<br><strong>[SIGNING PARTNER]</strong><br>[FIRM NAME]</p>

</div>

---

### 12.2 Director Confirmation — Tan Leng Zai

> **DRAFT TEMPLATE — REQUIRES PARTNER REVIEW AND SIGNING**
> *This is a draft template prepared for review. It does not constitute a professional opinion.*

<p style="margin: 15px 0;">
<a href="C_Assets/C5_Confirmation_Director.docx" download style="display: inline-block; padding: 10px 20px; background: #1a73e8; color: #fff; text-decoration: none; border-radius: 6px; font-weight: bold; font-size: 14px;">&#11015; Download C5_Confirmation_Director.docx</a>
</p>

***

<div style="border: 1px solid #ccc; padding: 30px 40px; margin: 20px 0; background: #fff; font-family: 'Times New Roman', serif; line-height: 1.6; max-width: 800px;">

<p style="text-align: center; font-weight: bold;">[FIRM LETTERHEAD]</p>
<p><strong>Our Ref:</strong>&emsp;[FIRM REF]/CONF/DIR</p>
<p><strong>Date:</strong>&emsp;&emsp;[DATE]</p>
<br>
<p><strong>Tan Leng Zai</strong><br>Director<br>{{company.name}}<br>[Director Address]</p>
<br>
<p>Dear Sir,</p>
<br>
<p style="text-align: center; font-weight: bold; text-decoration: underline;">CONFIRMATION OF DIRECTOR BALANCE AND TRANSACTIONS</p>
<br>
<p>In connection with the audit of the financial statements of {{company.name}} (Company No. {{company.registration_number}}) for the financial period ended {{company.financial_year_end}}, we would be grateful if you could confirm directly to us the following information as at {{company.financial_year_end}}.</p>

<p><strong>1.&emsp;Balance Confirmation</strong></p>

<p>According to the accounting records of {{company.name}}, the following balance was due from you as at {{company.financial_year_end}}:</p>

| Description | Amount (RM) |
|-------------|-------------|
| **Amount due from Director — Tan Leng Zai** | **{{sofp.amount_due_from_director|rm}}** |

<p><strong>2.&emsp;Transaction Listing</strong></p>

| Date | Reference | Description | Debit (RM) | Credit (RM) |
|------|-----------|-------------|-----------|------------|
| 03/09/2024 | PV-2409001 | Advance to director for business purpose | 10,000 | |
| 03/09/2024 | PV-2409001 | Advance to director for business purpose | 10,000 | |
| 02/12/2024 | PV-2412001 | Advance to director for business purpose | 5,000 | |
| | | **Total balance due from director** | **25,000** | |

<p><strong>3.&emsp;Terms and Conditions</strong></p>

<p>Please confirm:</p>
<p>(a)&emsp;The purpose of the above advances</p>
<p>(b)&emsp;The terms of repayment (if any)</p>
<p>(c)&emsp;Whether interest is charged on the balance</p>
<p>(d)&emsp;Whether a board resolution was passed approving the advance</p>
<p>(e)&emsp;Whether there are any other amounts due to/from the company</p>

<p><strong>4.&emsp;Section 228, Companies Act 2016</strong></p>

<p>We note that advances to directors are subject to Section 228 of the Companies Act 2016. Please confirm that the above advance complies with the requirements of Section 228, including any necessary approvals.</p>

<br>
<p>Yours faithfully,</p>
<br>
<p>______________________________<br><strong>[SIGNING PARTNER]</strong><br>[FIRM NAME]</p>

</div>

<!-- SIGNOFF:{"preparer":{"name":"CWK","date":"2026-03-17"},"reviews":[]} -->