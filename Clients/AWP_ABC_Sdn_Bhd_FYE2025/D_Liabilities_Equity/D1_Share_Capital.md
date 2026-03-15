# D1 — Share Capital

| | |
|---|---|
| **Client** | {{company.name}} |
| **Year End** | {{company.financial_year_end}} |
| **Subject** | Share Capital — Verification & Compliance |
| **W/P Ref** | D1 |
| **Prepared By** | [Preparer] |
| **Date** | 2026-03-15 |
| **Reviewed By** | [Reviewer] |

---

## 1. Objective

To obtain sufficient appropriate audit evidence that:
- Share capital is properly authorised, issued, and fully paid;
- Share capital is correctly presented and disclosed in accordance with {{company.reporting_framework}} and the Companies Act 2016;
- All changes in share capital during the period have been properly recorded.

---

## 2. Risk Assessment & Assertion Linkage (ISA 315 / ISA 330)

| Assertion | Risk Level | Risk Description | Ref to A4 |
|---|---|---|---|
| **Existence/Occurrence** | Low | Shares may not have been validly issued | A4-D1-1 |
| **Completeness** | Low | Not all share issuances may be recorded | A4-D1-2 |
| **Rights & Obligations** | Low | Shares may not be validly owned by recorded shareholders | A4-D1-3 |
| **Accuracy/Valuation** | Low | Par value may be incorrectly stated | A4-D1-4 |
| **Presentation & Disclosure** | Medium | Share capital may not be disclosed per MPERS/CA 2016 | A4-D1-5 |

**Overall Risk Assessment:** Low — Simple share capital structure, single issuance at incorporation, no changes during the period.

---

## 3. Share Capital Summary

| Detail | Current Period |
|---|---|
| **Authorised share capital** | No limit (Companies Act 2016 abolished authorised capital concept) |
| **Issued and fully paid** | {{sofp.equity.share_capital_ordinary_shares}} ordinary shares of RM1.00 each |
| **Total share capital** | {{sofp.equity.share_capital|rm}} |
| **Opening balance** | Nil (first financial period — incorporated {{company.date_of_incorporation}}) |
| **Shares issued during period** | {{sofp.equity.share_capital_ordinary_shares}} ordinary shares |
| **Closing balance** | {{sofp.equity.share_capital|rm}} |

---

## 4. Shareholder Details

| Shareholder | No. of Shares | % Holding | Amount (RM) | Relationship |
|---|---|---|---|---|
| {{shareholders.shareholder_1.name}} | {{shareholders.shareholder_1.shares}} | {{shareholders.shareholder_1.percentage}}% | {{shareholders.shareholder_1.amount|rm}} | Holding company (foreign) |
| **Total** | **{{sofp.equity.share_capital_ordinary_shares}}** | **100%** | **{{sofp.equity.share_capital|rm}}** | |

---

## 5. Audit Procedures Performed

### 5.1 Existence & Occurrence

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Obtained and reviewed SSM company profile (Form 9 / Section 14 information) | [ ] | [Result] |
| 2 | Verified date of incorporation ({{company.date_of_incorporation}}) with SSM records | [ ] | [Result] |
| 3 | Confirmed number of shares issued per SSM return matches TB balance | [ ] | [Result] |
| 4 | Inspected Constitution / Memorandum & Articles of Association | [ ] | [Result] |

### 5.2 Completeness

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Reviewed SSM annual return for any share allotments during the period | [ ] | [Result] |
| 2 | Confirmed no additional share issuances, buy-backs, or cancellations during the period | [ ] | [Result] |
| 3 | Reviewed board minutes for any resolutions related to share capital changes | [ ] | [Result] |

### 5.3 Rights & Obligations

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Verified sole shareholder is {{shareholders.shareholder_1.name}} per SSM records | [ ] | [Result] |
| 2 | Confirmed foreign ownership — {{shareholders.shareholder_1.name}} is a foreign holding company | [ ] | [Result] |
| 3 | Reviewed any share transfer forms (Form 32A) — expect none for first year | [ ] | [Result] |

### 5.4 Accuracy & Valuation

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Verified shares issued at par value of RM1.00 each | [ ] | [Result] |
| 2 | Confirmed total share capital = {{sofp.equity.share_capital_ordinary_shares}} shares x RM1.00 = {{sofp.equity.share_capital|rm}} | [ ] | [Result] |
| 3 | Confirmed payment received for shares issued — trace to bank statement | [ ] | [Result] |

### 5.5 Presentation & Disclosure

| # | Procedure | Done | Result |
|---|---|---|---|
| 1 | Verified share capital disclosed separately in equity section of SOFP | [ ] | [Result] |
| 2 | Confirmed note disclosure includes: number of shares, par value, rights attached | [ ] | [Result] |
| 3 | Verified disclosure of foreign ownership (100% by {{shareholders.shareholder_1.name}}) | [ ] | [Result] |
| 4 | Confirmed compliance with Section 74–95 of Companies Act 2016 | [ ] | [Result] |

---

## 6. Companies Act 2016 — Key Compliance Points

| Requirement | Status | Remarks |
|---|---|---|
| S.14 — Company incorporated under CA 2016 | To verify | Incorporation date: {{company.date_of_incorporation}} |
| S.74 — No par value concept (effective 31 Jan 2017) | Noted | Shares stated at RM1.00 each — this represents the issue price, not par value under CA 2016 |
| S.61 — Share certificates to be issued within 60 days | To verify | Obtain share certificate for inspection |
| S.58 — Register of members maintained | To verify | Inspect register of members |
| S.56 — Annual return lodged with SSM | To verify | Confirm AR filed |

---

## 7. Foreign Ownership Considerations

- {{company.name}} is 100% owned by {{shareholders.shareholder_1.name}}, a foreign company.
- **FIC/EPU approval** — Verify if the property acquisition required Foreign Investment Committee approval (property value exceeds RM1 million threshold for foreign ownership).
- **Transfer pricing** — Related party transactions with foreign holding company must comply with Malaysian transfer pricing rules (S.140A Income Tax Act 1967). Refer to D5 for amount due to holding company.
- **Thin capitalisation** — While S.140C has been deferred, the debt/equity structure (amount due to holding company {{sofp.non_current_liabilities.amount_due_to_holding_company|rm}} vs equity {{sofp.equity.total_equity|rm}}) should be assessed.

---

## 8. Evidence Evaluation (ISA 500)

| Evidence | Source | Reliability | Obtained |
|---|---|---|---|
| SSM company profile / Form 9 | External (SSM) | High | [ ] |
| Constitution / M&A | Client document | Moderate-High | [ ] |
| Share certificates | Client document | Moderate | [ ] |
| Board resolutions (incorporation) | Client document | Moderate | [ ] |
| Bank statement (receipt of share capital) | External (bank) | High | [ ] |

---

## 9. Issues & Matters Arising

| # | Issue | Impact | Action Required | Status |
|---|---|---|---|---|
| 1 | Share certificate — not yet sighted | Low | Request share certificate for inspection | Open |
| 2 | Foreign ownership — FIC/EPU approval for property | Medium | Confirm if FIC approval was obtained for property acquisition | Open |
| 3 | SSM annual return — confirm filing status | Low | Verify with company secretary ({{company.company_secretary}}) | Open |

---

## 10. Conclusion

Based on the audit procedures performed:

- Share capital of {{sofp.equity.share_capital|rm}} ({{sofp.equity.share_capital_ordinary_shares}} ordinary shares) is correctly stated in the trial balance.
- The company was incorporated on {{company.date_of_incorporation}} with {{shareholders.shareholder_1.name}} as sole shareholder.
- This is the first financial period — share capital was issued at incorporation and no changes occurred during the period.

**Subject to** the completion of the open items above (share certificate inspection, FIC verification, SSM filing confirmation), the share capital balance of {{sofp.equity.share_capital|rm}} is **fairly stated** in accordance with {{company.reporting_framework}} and the Companies Act 2016.

| | |
|---|---|
| **Prepared by** | [Signature] |
| **Date** | [Date] |
| **Reviewed by** | [Signature] |
| **Date** | [Date] |
