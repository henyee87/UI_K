# A3-MAT - Materiality Assessment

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

To determine appropriate levels of materiality for the audit of {{company.name}} for the financial period ended {{company.financial_year_end}} in accordance with **ISA 320 — Materiality in Planning and Performing an Audit** and **ISA 450 — Evaluation of Misstatements Identified During the Audit**.

## 2. Benchmark Selection

### 2.1 Available Benchmarks

| Benchmark | Value | Typical % | Resulting PM | Suitability |
|-----------|-------|-----------|--------------|-------------|
| Revenue | {{soci.revenue|rm}} | 0.5%-1% | N/A — Nil revenue | **Not suitable** |
| Profit before tax | {{soci.profit_before_tax|rm}} | 5%-10% | Volatile / loss | **Not suitable** |
| Total assets | {{audit.materiality.benchmark_value|rm}} | 0.5%-2% | {{audit.materiality.planning_materiality|rm}} | **Selected** |
| Total equity | {{sofp.total_equity|rm}} | 2%-5% | Negative equity | **Not suitable** |
| Total expenses | {{soci.administrative_expenses|rm}} | 1%-2% | Below total assets basis | Possible alternative |

### 2.2 Benchmark Justification

**Selected benchmark:** {{audit.materiality.benchmark}}

**Justification:** {{audit.materiality.basis_justification}}

Specific reasons for rejecting alternative benchmarks:
1. **Revenue** — Nil; the company has no revenue-generating activities in this maiden period
2. **Profit before tax** — Loss of {{soci.loss_before_tax|rm}}; profit-based benchmarks are volatile and inappropriate for loss-making entities, particularly in the maiden year
3. **Total equity** — Negative at {{sofp.total_equity|rm}}; not a meaningful base
4. **Total expenses** — While viable, total assets better reflects the entity's scale as a property/investment holding company where the balance sheet is of primary interest to users

## 3. Materiality Calculation

### 3.1 Planning Materiality (PM)

| Component | Value |
|-----------|-------|
| Benchmark | {{audit.materiality.benchmark}} |
| Benchmark value | {{audit.materiality.benchmark_value|rm}} |
| Percentage applied | {{audit.materiality.percentage}}% |
| **Planning Materiality** | **{{audit.materiality.planning_materiality|rm}}** |

Calculation: {{audit.materiality.benchmark_value|rm}} x {{audit.materiality.percentage}}% = {{audit.materiality.planning_materiality|rm}}

### 3.2 Performance Materiality

| Component | Value |
|-----------|-------|
| Planning Materiality | {{audit.materiality.planning_materiality|rm}} |
| Percentage applied | 75% |
| **Performance Materiality** | **{{audit.materiality.performance_materiality|rm}}** |

**Justification for 75%:** This is a maiden audit with no prior period history. While there is no history of audit misstatements, the lack of prior audit experience with the client and the elevated risk profile (going concern, related parties) warrant a performance materiality at 75% of PM rather than a higher percentage. This provides an appropriate buffer for the risk of undetected misstatements.

Factors considered in setting performance materiality:
- Maiden audit — no history of misstatements (neutral factor)
- Going concern risk — elevated risk environment (reduces %)
- Related party complexity — material related party balances (reduces %)
- Simple business operations — limited transaction types (increases %)
- Outsourced accounting — professional accountant involved (increases %)
- **Net assessment: 75% is appropriate**

### 3.3 Trivial Threshold (Clearly Trivial / AMPT)

| Component | Value |
|-----------|-------|
| Planning Materiality | {{audit.materiality.planning_materiality|rm}} |
| Percentage applied | 5% |
| **Trivial Threshold** | **{{audit.materiality.trivial_threshold|rm}}** |

Misstatements below {{audit.materiality.trivial_threshold|rm}} are considered clearly trivial and will not be accumulated unless they are qualitatively material.

## 4. Materiality Summary

| Level | Amount | Purpose |
|-------|--------|---------|
| **Planning Materiality (PM)** | {{audit.materiality.planning_materiality|rm}} | Determines overall scope of audit, sample sizes, extent of testing |
| **Performance Materiality** | {{audit.materiality.performance_materiality|rm}} | Applied at individual account/assertion level to reduce aggregation risk |
| **Trivial Threshold (AMPT)** | {{audit.materiality.trivial_threshold|rm}} | Threshold below which misstatements are clearly trivial |

## 5. Application of Materiality to Audit Areas

### 5.1 Balances Exceeding Planning Materiality

| Account | Balance | Multiple of PM | Audit Response |
|---------|---------|----------------|----------------|
| Amount due to holding company | {{sofp.amount_due_to_holding_company|rm}} | ~102x | Full substantive testing, confirmation |
| Amount due from related company | {{sofp.amount_due_from_related_company|rm}} | ~57x | Full substantive testing, confirmation |
| PPE — Property | {{sofp.ppe_property_nbv|rm}} | ~29x | Full substantive testing, title verification |
| Cash and bank | {{sofp.cash_and_bank_balances|rm}} | ~6x | Bank confirmation, reconciliation |
| Other receivables | {{sofp.other_receivables|rm}} | ~4x | Vouch to supporting documents |
| PPE — Motor vehicle | {{sofp.ppe_mv_nbv|rm}} | ~3x | Verify registration, depreciation recalc |
| Administrative expenses | {{soci.administrative_expenses|rm}} | ~2x | Analytical review, vouch material items |

### 5.2 Balances Below Planning Materiality but Above Trivial

| Account | Balance | Treatment |
|---------|---------|-----------|
| Director's account | {{sofp.amount_due_from_director|rm}} | Substantive — qualitatively material (related party, S228) |
| Deposits & prepayments | {{sofp.deposits_and_prepayments|rm}} | Vouch to agreements |
| Other income | {{soci.other_income|rm}} | Verify to bank statements |
| Share capital | {{sofp.share_capital|rm}} | SSM verification — qualitatively material |

### 5.3 Qualitative Materiality Considerations

Even if quantitatively immaterial, the following require substantive audit attention:

| Item | Reason |
|------|--------|
| Director's advance ({{sofp.amount_due_from_director|rm}}) | S228 Companies Act 2016 disclosure, related party |
| Share capital ({{sofp.share_capital|rm}}) | Foundational equity, SSM compliance |
| Going concern assessment | Pervasive impact on financial statements |
| Penalty charges ({{soci.expenses_detail.penalty_charges|rm}}) | Indicator of non-compliance — investigate nature |
| Related party disclosures | MPERS Section 33 — all RPTs regardless of amount |

## 6. Revision of Materiality

Materiality will be revised if, during the course of the audit:
1. Information comes to light that would have caused the auditor to set a different materiality initially
2. The auditor becomes aware of misstatements that may cause the aggregate to approach materiality
3. Significant changes occur in the entity's circumstances

Any revision will be documented in a supplementary working paper.

## 7. ISA 320/450 Compliance Checklist

| Requirement | ISA Ref | Status |
|-------------|---------|--------|
| Materiality determined for FS as a whole | ISA 320.10 | Done — {{audit.materiality.planning_materiality|rm}} |
| Performance materiality determined | ISA 320.11 | Done — {{audit.materiality.performance_materiality|rm}} |
| Clearly trivial threshold set | ISA 450.A2 | Done — {{audit.materiality.trivial_threshold|rm}} |
| Benchmark selection documented and justified | ISA 320.A3-A7 | Done — Section 2 above |
| Factors affecting benchmark choice documented | ISA 320.A4 | Done — maiden year, no revenue, loss position |
| Revision provisions documented | ISA 320.12-13 | Done — Section 6 above |
| Qualitative factors considered | ISA 320.A1 | Done — Section 5.3 above |

---

**Cross-references:**
- A2 — Planning Memorandum (materiality summary)
- A4 — Risk Assessment (risk levels linked to materiality)
- A5 — Audit Strategy (scope driven by materiality)
- F6 — Summary of Audit Differences

**Status:** [ ] Draft | [ ] Reviewed | [ ] Approved
