# D1 - Share Capital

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

To obtain sufficient appropriate audit evidence that:
- Share capital of {{sofp.share_capital|rm}} is properly recorded and classified
- All shares issued are authorised and validly allotted
- Share capital is completely and accurately disclosed in accordance with MPERS Section 22 and the Companies Act 2016
- SSM records agree to the company's books

## 2. Scope & Standards

| Standard | Requirement |
|----------|-------------|
| ISA 500 | Sufficient appropriate audit evidence |
| ISA 505 | External confirmation — SSM company search |
| Companies Act 2016, s.74-96 | Share capital requirements |
| MPERS Section 22 | Equity — recognition, measurement, disclosure |

## 3. Risk Assessment

| Risk | Level | Assertion | Response |
|------|-------|-----------|----------|
| Unauthorised share issuance | Low | Rights & Obligations | Verify against SSM records and board resolutions |
| Incorrect classification | Low | Classification | Review nature of shares — ordinary vs preference |
| Incomplete disclosure | Low | Presentation & Disclosure | Check MPERS s.22 disclosure requirements |

**Inherent Risk:** Low — share capital is a simple, infrequent transaction for a newly incorporated private company.

**Control Risk:** Low — SSM filing requirements provide external verification.

**Cross-reference:** Risk assessment per A4_Risk_Assessment.md

## 4. Procedures Performed

### 4.1 SSM Company Search

| Procedure | Detail |
|-----------|--------|
| Obtained SSM company profile (Section 14) | [Date obtained: ____________] |
| Company name per SSM | {{company.name}} |
| Registration number per SSM | {{company.registration_number}} |
| Date of incorporation per SSM | {{company.date_of_incorporation}} |
| Nature of business per SSM | {{company.nature_of_business}} |
| Registered address per SSM | {{company.registered_address}} |
| Agrees to books? | [ ] Yes / [ ] No — exceptions noted below |

### 4.2 Authorised and Issued Share Capital

| Detail | Per SSM | Per Books | Difference |
|--------|---------|-----------|------------|
| Authorised share capital | N/A (post-CA2016 — no par value regime) | N/A | N/A |
| Number of shares issued | [TO BE CONFIRMED FROM SSM] | {{sofp.share_capital_shares}} | |
| Total paid-up capital | [TO BE CONFIRMED FROM SSM] | {{sofp.share_capital|rm}} | |
| Share type | Ordinary shares | Ordinary shares | Nil |
| Par value | N/A (no par value per CA 2016 s.74) | N/A | N/A |

**Note:** Under the Companies Act 2016, the concept of par value and authorised share capital has been abolished. Shares are issued with no par value.

### 4.3 Shareholder Verification

| Shareholder | Shares Held | Percentage | Verified to SSM? |
|-------------|-------------|------------|-------------------|
| {{shareholders[0].name}} | {{shareholders[0].shares}} | {{shareholders[0].percentage}} | [ ] Yes / [ ] No |
| {{shareholders[1].name}} | {{shareholders[1].shares}} | {{shareholders[1].percentage}} | [ ] Yes / [ ] No |

### 4.4 Constitutional Documents

| Document | Obtained? | Key Findings |
|----------|-----------|--------------|
| Constitution (formerly M&A) | [ ] Yes / [ ] No | Review for restrictions on share transfers, class rights |
| Board resolution for share allotment | [ ] Yes / [ ] No | Verify authority to allot shares |
| Form 24 (Return of allotment) / Form 49 (Register of directors, managers and secretaries) | [ ] Yes / [ ] No | Cross-reference to SSM records |
| Share certificate(s) | [ ] Yes / [ ] No | Verify serial numbers and denominations |

### 4.5 Movement Schedule

| | Number of Shares | Amount (RM) |
|---|---|---|
| **Opening balance (at incorporation)** | — | — |
| Shares issued on incorporation | {{sofp.share_capital_shares}} | {{sofp.share_capital|rm}} |
| Shares issued during the period | Nil | Nil |
| Share buyback | Nil | Nil |
| **Closing balance at {{company.financial_year_end}}** | {{sofp.share_capital_shares}} | {{sofp.share_capital|rm}} |

**Note:** This is the maiden financial period — opening balance is nil (pre-incorporation). All shares were issued at incorporation.

## 5. Assertion-Level Testing

| Assertion | Procedure | Result | Conclusion |
|-----------|-----------|--------|------------|
| **Existence** | Verified share capital per SSM company search | [Result] | [Satisfactory / Exception] |
| **Completeness** | Confirmed no additional share issuances post-incorporation via SSM search and board minutes review | [Result] | [Satisfactory / Exception] |
| **Rights & Obligations** | Verified shareholders are correctly recorded; shares validly allotted per Companies Act 2016 | [Result] | [Satisfactory / Exception] |
| **Accuracy & Valuation** | Agreed paid-up capital of {{sofp.share_capital|rm}} to SSM records and bank statements (cash received for shares) | [Result] | [Satisfactory / Exception] |
| **Classification** | Classified as equity per MPERS Section 22; ordinary shares, no par value | [Result] | [Satisfactory / Exception] |
| **Presentation & Disclosure** | Verified disclosure of number of shares, paid-up capital, shareholder details per MPERS s.22 and CA 2016 | [Result] | [Satisfactory / Exception] |

## 6. Evidence Evaluation

| Evidence | Source | Reliability | Sufficiency |
|----------|--------|-------------|-------------|
| SSM company profile | External (SSM) | High | Sufficient |
| Constitution / M&A | Internal (client) | Moderate | Sufficient |
| Board resolutions | Internal (client) | Moderate | Sufficient |
| Bank statement (share capital injection) | External (bank) | High | Sufficient |
| Share certificates | Internal (client) | Moderate | Corroborative |

## 7. Issues & Findings

| # | Issue | Impact | Resolution |
|---|-------|--------|------------|
| 1 | Number of shares and percentage shareholding to be confirmed from SSM search | Low | Pending receipt of SSM company profile |
| 2 | Date of incorporation to be confirmed | Low | Pending SSM verification |

## 8. Disclosure Checklist (MPERS Section 22)

| Disclosure Requirement | Included? | Reference |
|------------------------|-----------|-----------|
| Number of shares authorised (N/A post-CA2016) | N/A | |
| Number of shares issued and fully paid | [ ] | Note [X] to FS |
| Number of shares issued and not fully paid | N/A (all fully paid) | |
| Rights, preferences and restrictions of each class | [ ] | Note [X] to FS |
| Shares held by subsidiaries or associates | N/A | |
| Shares reserved for issue under options and contracts | N/A | |
| Reconciliation of shares outstanding at beginning and end | [ ] | Note [X] to FS |

## 9. Conclusion

Based on the audit procedures performed, the share capital balance of {{sofp.share_capital|rm}} as at {{company.financial_year_end}} is fairly stated in all material respects, subject to completion of outstanding procedures noted above.

The share capital is correctly classified as equity and disclosed in accordance with MPERS Section 22 and the Companies Act 2016.

**This working paper is subject to completion of the following outstanding items:**
- [ ] SSM company search to confirm shareholder details and number of shares
- [ ] Inspection of share certificates
- [ ] Review of constitution for restrictions

---

| **Prepared by** | **Reviewed by** |
|-----------------|-----------------|
| {{audit.preparer}} | {{audit.reviewer}} |
| Date: {{current_date}} | Date: |
