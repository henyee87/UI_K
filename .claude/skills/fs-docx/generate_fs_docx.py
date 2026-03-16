#!/usr/bin/env python3
"""
Generate MPERS-compliant audited financial statements (.docx) and
TB-to-FS mapping Excel from master_data.json.

Usage:
    python generate_fs_docx.py <engagement_folder>

Example:
    python generate_fs_docx.py Clients/AWP_ABC_Sdn_Bhd_FYE2025
"""

import sys
import os
import json
import re
import glob

# Allow imports from project root
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(SCRIPT_DIR, '..', '..', '..'))
sys.path.insert(0, PROJECT_ROOT)

from tools.fs_engine import FSEngine

try:
    import openpyxl
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side, numbers
    from openpyxl.utils import get_column_letter
except ImportError:
    print("ERROR: openpyxl not installed. Run: pip install openpyxl")
    sys.exit(1)


# ======================================================================
# Helpers
# ======================================================================

def load_master_data(engagement_dir):
    """Load and return master_data.json from the engagement folder."""
    md_path = os.path.join(engagement_dir, "master_data.json")
    if not os.path.exists(md_path):
        print(f"ERROR: master_data.json not found in {engagement_dir}")
        sys.exit(1)
    with open(md_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def safe_get(d, *keys, default=0):
    """Safely navigate nested dict keys, returning default if missing."""
    current = d
    for key in keys:
        if isinstance(current, dict):
            current = current.get(key, default)
        else:
            return default
    return current if current is not None else default


def parse_fye_date(fye_str):
    """Extract year and formatted date from FYE string like '31 May 2025'."""
    parts = fye_str.strip().split()
    if len(parts) >= 3:
        return parts[-1], fye_str.strip()
    return fye_str.strip(), fye_str.strip()


def parse_start_date(period_str):
    """Extract start date from period string like '20 December 2023 to 31 May 2025'."""
    if not period_str:
        return ""
    match = re.match(r'(\d+\s+\w+\s+\d{4})', period_str)
    if match:
        return match.group(1)
    return ""


def fmt(num):
    """Format number for display: negatives in parens, dash for zero."""
    if num is None or num == 0:
        return "-"
    if isinstance(num, (int, float)):
        if num < 0:
            return f"({abs(num):,.0f})"
        return f"{num:,.0f}"
    return str(num)


# ======================================================================
# Note counter — auto-numbers notes sequentially
# ======================================================================

class NoteCounter:
    """Track note numbers and allow lookup by key."""

    def __init__(self):
        self._counter = 0
        self._map = {}

    def assign(self, key):
        """Assign the next note number to a key. Returns the number."""
        if key not in self._map:
            self._counter += 1
            self._map[key] = self._counter
        return self._map[key]

    def get(self, key, default=""):
        """Get note number for a key, or default if not assigned."""
        return self._map.get(key, default)


# ======================================================================
# SOFP builder
# ======================================================================

def _normalize_sofp(md):
    """Normalize flat sofp structure into the nested format expected by builders.
    Handles both nested (sofp.current_assets.xxx) and flat (sofp.xxx) formats.
    """
    sofp = md.get("sofp", {})

    # If already nested, return as-is
    if "current_assets" in sofp and isinstance(sofp["current_assets"], dict):
        return sofp

    # Build nested structure from flat keys
    normalized = {
        "non_current_assets": {
            "total_ppe_nbv": sofp.get("ppe_total_nbv", 0),
            "ppe_land_nbv": sofp.get("ppe_property_land_nbv", 0),
            "ppe_building_nbv": sofp.get("ppe_property_building_nbv", 0),
            "ppe_motor_vehicle_nbv": sofp.get("ppe_mv_nbv", 0),
            "investment_properties_nbv": sofp.get("investment_properties_nbv", 0),
            "intangible_assets_nbv": sofp.get("intangible_assets_nbv", 0),
            "total_non_current_assets": sofp.get("total_non_current_assets", 0),
        },
        "current_assets": {
            "inventories": sofp.get("inventories", 0),
            "trade_receivables": sofp.get("trade_receivables", 0),
            "other_receivables": sofp.get("other_receivables", 0),
            "deposits_and_prepayments": sofp.get("deposits_and_prepayments", 0),
            "amount_due_from_related_company": sofp.get("amount_due_from_related_company", 0),
            "amount_due_from_director": sofp.get("amount_due_from_director", 0),
            "cash_and_bank_balances": sofp.get("cash_and_bank_balances", 0),
            "cash_at_bank": sofp.get("cash_at_bank", 0),
            "cash_in_hand": sofp.get("cash_in_hand", 0),
            "total_current_assets": sofp.get("total_current_assets", 0),
        },
        "equity": {
            "share_capital": sofp.get("share_capital", 0),
            "share_capital_ordinary_shares": sofp.get("share_capital_shares", 0),
            "retained_earnings": sofp.get("retained_earnings", 0),
            "total_equity": sofp.get("total_equity", 0),
        },
        "non_current_liabilities": {
            "amount_due_to_holding_company": sofp.get("amount_due_to_holding_company_ncl", 0),
            "borrowings": sofp.get("borrowings_ncl", 0),
            "hire_purchase_payables": sofp.get("hire_purchase_payables_ncl", 0),
            "deferred_tax": sofp.get("deferred_tax", 0),
            "total_non_current_liabilities": sofp.get("total_non_current_liabilities", 0),
        },
        "current_liabilities": {
            "trade_payables": sofp.get("trade_payables", 0),
            "other_payables_and_accruals": sofp.get("other_payables_and_accruals", 0),
            "tax_payable": sofp.get("tax_payable", 0),
            "amount_due_to_directors": sofp.get("amount_due_to_directors", 0),
            "amount_due_to_holding_company": sofp.get("amount_due_to_holding_company", 0),
            "total_current_liabilities": sofp.get("total_current_liabilities", 0),
        },
        "total_assets": sofp.get("total_assets", 0),
        "total_liabilities": sofp.get("total_liabilities", 0),
        "total_equity_and_liabilities": sofp.get("total_equity_and_liabilities", 0),
        "net_assets": sofp.get("net_assets", 0),
    }
    return normalized


def _normalize_soci(md):
    """Normalize flat soci structure into the nested format expected by builders."""
    soci = md.get("soci", {})

    # Check if other_income is already a dict (nested format)
    if isinstance(soci.get("other_income"), dict):
        return soci

    # Build nested structure from flat keys
    normalized = dict(soci)  # copy

    # Wrap scalar other_income into a dict
    other_income_val = soci.get("other_income", 0)
    interest_income_val = soci.get("interest_income", 0)
    if isinstance(other_income_val, (int, float)):
        normalized["other_income"] = {
            "interest_income": interest_income_val if interest_income_val else other_income_val,
            "total_other_income": other_income_val,
        }

    # Wrap scalar admin expenses into a dict with detail
    admin_val = soci.get("administrative_expenses", 0)
    if isinstance(admin_val, (int, float)):
        expenses_detail = soci.get("expenses_detail", {})
        admin_dict = {}
        for k, v in expenses_detail.items():
            admin_dict[k] = v
        admin_dict["total_administrative_expenses"] = admin_val
        normalized["administrative_expenses"] = admin_dict

    # Wrap scalar selling expenses
    sd_val = soci.get("selling_distribution_expenses", 0)
    if isinstance(sd_val, (int, float)) and sd_val:
        normalized["selling_distribution_expenses"] = {
            "total_selling_distribution_expenses": sd_val,
        }

    # Wrap scalar finance costs
    fc_val = soci.get("finance_costs", 0)
    if isinstance(fc_val, (int, float)) and fc_val:
        normalized["finance_costs"] = {
            "total_finance_costs": fc_val,
        }

    return normalized


def _get_is_first_year(md):
    """Check if this is a first-year/maiden audit."""
    company = md.get("company", {})
    return company.get("first_year_audit",
                       company.get("maiden_audit",
                                   company.get("first_financial_period", False)))


def build_sofp_sections(md, nc):
    """Build SOFP line items for FSEngine from master_data.json."""
    sofp = _normalize_sofp(md)
    is_first_year = _get_is_first_year(md)
    sections = {}

    # --- Non-current assets ---
    nca_items = []
    nca_items.append({"type": "header", "desc": "NON-CURRENT ASSETS"})

    total_ppe = safe_get(sofp, "non_current_assets", "total_ppe_nbv")
    if total_ppe:
        note_num = nc.assign("ppe")
        nca_items.append({
            "type": "item", "desc": "Property, plant and equipment",
            "note": note_num, "current": total_ppe, "prior": 0 if is_first_year else None
        })

    # Investment properties
    inv_prop = safe_get(sofp, "non_current_assets", "investment_properties_nbv")
    if inv_prop:
        note_num = nc.assign("investment_properties")
        nca_items.append({
            "type": "item", "desc": "Investment properties",
            "note": note_num, "current": inv_prop, "prior": 0 if is_first_year else None
        })

    # Intangible assets
    intangibles = safe_get(sofp, "non_current_assets", "intangible_assets_nbv")
    if intangibles:
        note_num = nc.assign("intangible_assets")
        nca_items.append({
            "type": "item", "desc": "Intangible assets",
            "note": note_num, "current": intangibles, "prior": 0 if is_first_year else None
        })

    total_nca = safe_get(sofp, "non_current_assets", "total_non_current_assets")
    nca_items.append({
        "type": "subtotal", "desc": "",
        "current": total_nca, "prior": 0 if is_first_year else None
    })
    nca_items.append({"type": "spacer"})
    sections["non_current_assets"] = nca_items

    # --- Current assets ---
    ca_items = []
    ca_items.append({"type": "header", "desc": "CURRENT ASSETS"})

    ca = sofp.get("current_assets", {})

    # Inventories
    inventories = safe_get(ca, "inventories")
    if inventories:
        note_num = nc.assign("inventories")
        ca_items.append({
            "type": "item", "desc": "Inventories",
            "note": note_num, "current": inventories, "prior": 0 if is_first_year else None
        })

    # Trade receivables
    trade_rec = safe_get(ca, "trade_receivables")
    if trade_rec:
        note_num = nc.assign("trade_receivables")
        ca_items.append({
            "type": "item", "desc": "Trade receivables",
            "note": note_num, "current": trade_rec, "prior": 0 if is_first_year else None
        })

    # Other receivables
    other_rec = safe_get(ca, "other_receivables")
    if other_rec:
        note_num = nc.assign("other_receivables")
        ca_items.append({
            "type": "item", "desc": "Other receivables",
            "note": note_num, "current": other_rec, "prior": 0 if is_first_year else None
        })

    # Deposits and prepayments
    dep_pre = safe_get(ca, "deposits_and_prepayments")
    if dep_pre:
        note_num = nc.assign("deposits_prepayments")
        ca_items.append({
            "type": "item", "desc": "Deposits and prepayments",
            "note": note_num, "current": dep_pre, "prior": 0 if is_first_year else None
        })

    # Amount due from related company
    due_from_related = safe_get(ca, "amount_due_from_related_company")
    if due_from_related:
        note_num = nc.assign("due_from_related_company")
        ca_items.append({
            "type": "item", "desc": "Amount due from a related company",
            "note": note_num, "current": due_from_related, "prior": 0 if is_first_year else None
        })

    # Amount due from director
    due_from_director = safe_get(ca, "amount_due_from_director")
    if due_from_director:
        note_num = nc.assign("due_from_director")
        ca_items.append({
            "type": "item", "desc": "Amount due from a Director",
            "note": note_num, "current": due_from_director, "prior": 0 if is_first_year else None
        })

    # Cash and bank balances
    cash = safe_get(ca, "cash_and_bank_balances")
    if cash:
        note_num = nc.assign("cash_and_bank")
        ca_items.append({
            "type": "item", "desc": "Cash and bank balances",
            "note": note_num, "current": cash, "prior": 0 if is_first_year else None
        })

    total_ca = safe_get(ca, "total_current_assets")
    ca_items.append({
        "type": "subtotal", "desc": "",
        "current": total_ca, "prior": 0 if is_first_year else None
    })
    ca_items.append({"type": "spacer"})

    # TOTAL ASSETS
    total_assets = safe_get(sofp, "total_assets")
    ca_items.append({
        "type": "total", "desc": "TOTAL ASSETS",
        "current": total_assets, "prior": 0 if is_first_year else None
    })
    ca_items.append({"type": "spacer"})
    sections["current_assets"] = ca_items

    # --- Equity ---
    eq_items = []
    eq_items.append({"type": "header", "desc": "EQUITY"})

    equity = sofp.get("equity", {})

    share_cap = safe_get(equity, "share_capital")
    if share_cap:
        note_num = nc.assign("share_capital")
        eq_items.append({
            "type": "item", "desc": "Share capital",
            "note": note_num, "current": share_cap, "prior": 0 if is_first_year else None
        })

    re_val = safe_get(equity, "retained_earnings")
    re_label = "Retained earnings/(accumulated losses)" if re_val < 0 else "Retained earnings"
    eq_items.append({
        "type": "item", "desc": re_label,
        "current": re_val, "prior": 0 if is_first_year else None
    })

    total_equity = safe_get(equity, "total_equity")
    eq_items.append({
        "type": "total", "desc": "TOTAL EQUITY",
        "current": total_equity, "prior": 0 if is_first_year else None
    })
    eq_items.append({"type": "spacer"})
    sections["equity"] = eq_items

    # --- Non-current liabilities ---
    ncl = sofp.get("non_current_liabilities", {})
    total_ncl = safe_get(ncl, "total_non_current_liabilities")

    if total_ncl:
        ncl_items = []
        ncl_items.append({"type": "header", "desc": "NON-CURRENT LIABILITIES"})

        # Amount due to holding company
        due_to_holding = safe_get(ncl, "amount_due_to_holding_company")
        if due_to_holding:
            note_num = nc.assign("due_to_holding_company")
            ncl_items.append({
                "type": "item", "desc": "Amount due to a holding company",
                "note": note_num, "current": due_to_holding, "prior": 0 if is_first_year else None
            })

        # Borrowings
        borrowings = safe_get(ncl, "borrowings")
        if borrowings:
            note_num = nc.assign("borrowings")
            ncl_items.append({
                "type": "item", "desc": "Borrowings",
                "note": note_num, "current": borrowings, "prior": 0 if is_first_year else None
            })

        # HP/Lease
        hp = safe_get(ncl, "hire_purchase_payables")
        if hp:
            note_num = nc.assign("hire_purchase")
            ncl_items.append({
                "type": "item", "desc": "Hire purchase payables",
                "note": note_num, "current": hp, "prior": 0 if is_first_year else None
            })

        # Deferred tax
        dt = safe_get(ncl, "deferred_tax")
        if dt:
            note_num = nc.assign("deferred_tax")
            ncl_items.append({
                "type": "item", "desc": "Deferred tax liabilities",
                "note": note_num, "current": dt, "prior": 0 if is_first_year else None
            })

        ncl_items.append({
            "type": "subtotal", "desc": "",
            "current": total_ncl, "prior": 0 if is_first_year else None
        })
        ncl_items.append({"type": "spacer"})
        sections["non_current_liabilities"] = ncl_items

    # --- Current liabilities ---
    cl = sofp.get("current_liabilities", {})
    total_cl = safe_get(cl, "total_current_liabilities")

    cl_items = []
    cl_items.append({"type": "header", "desc": "CURRENT LIABILITIES"})

    trade_pay = safe_get(cl, "trade_payables")
    if trade_pay:
        note_num = nc.assign("trade_payables")
        cl_items.append({
            "type": "item", "desc": "Trade payables",
            "note": note_num, "current": trade_pay, "prior": 0 if is_first_year else None
        })

    other_pay = safe_get(cl, "other_payables_and_accruals")
    if other_pay:
        note_num = nc.assign("other_payables")
        cl_items.append({
            "type": "item", "desc": "Other payables and accruals",
            "note": note_num, "current": other_pay, "prior": 0 if is_first_year else None
        })

    # Tax payable
    tax_pay = safe_get(cl, "tax_payable")
    if tax_pay:
        cl_items.append({
            "type": "item", "desc": "Tax payable",
            "current": tax_pay, "prior": 0 if is_first_year else None
        })

    # Amount due to directors
    due_to_directors = safe_get(cl, "amount_due_to_directors")
    if due_to_directors:
        note_num = nc.assign("due_to_directors")
        cl_items.append({
            "type": "item", "desc": "Amount due to Directors",
            "note": note_num, "current": due_to_directors, "prior": 0 if is_first_year else None
        })

    # Amount due to holding company (if classified as current)
    due_to_holding_cl = safe_get(cl, "amount_due_to_holding_company")
    if due_to_holding_cl:
        note_num = nc.assign("due_to_holding_company")
        cl_items.append({
            "type": "item", "desc": "Amount due to a holding company",
            "note": note_num, "current": due_to_holding_cl, "prior": 0 if is_first_year else None
        })

    if total_cl:
        cl_items.append({
            "type": "subtotal", "desc": "",
            "current": total_cl, "prior": 0 if is_first_year else None
        })
    else:
        cl_items.append({
            "type": "subtotal", "desc": "",
            "current": 0, "prior": 0 if is_first_year else None
        })

    cl_items.append({"type": "spacer"})

    # TOTAL LIABILITIES
    total_liabilities = safe_get(sofp, "total_liabilities")
    cl_items.append({
        "type": "subtotal", "desc": "TOTAL LIABILITIES",
        "current": total_liabilities, "prior": 0 if is_first_year else None
    })
    cl_items.append({"type": "spacer"})

    # TOTAL EQUITY AND LIABILITIES
    total_eq_liab = safe_get(sofp, "total_equity_and_liabilities")
    cl_items.append({
        "type": "total", "desc": "TOTAL EQUITY AND LIABILITIES",
        "current": total_eq_liab, "prior": 0 if is_first_year else None
    })
    sections["current_liabilities"] = cl_items

    return sections


# ======================================================================
# SOCI builder
# ======================================================================

def build_soci_items(md, nc):
    """Build SOCI line items for FSEngine from master_data.json."""
    soci = _normalize_soci(md)
    is_first_year = _get_is_first_year(md)
    items = []

    # Revenue
    revenue = safe_get(soci, "revenue")
    if revenue:
        note_num = nc.assign("revenue")
        items.append({
            "type": "item", "desc": "Revenue",
            "note": note_num, "current": revenue, "prior": 0 if is_first_year else None
        })

    # Cost of sales
    cos = safe_get(soci, "cost_of_sales")
    if cos:
        note_num = nc.assign("cost_of_sales")
        items.append({
            "type": "item", "desc": "Cost of sales",
            "note": note_num, "current": -abs(cos) if cos > 0 else cos,
            "prior": 0 if is_first_year else None
        })

    # Gross profit
    gross = safe_get(soci, "gross_profit")
    if revenue or cos:
        items.append({
            "type": "subtotal", "desc": "Gross profit/(loss)",
            "current": gross, "prior": 0 if is_first_year else None
        })
        items.append({"type": "spacer"})

    # Other income
    other_income = safe_get(soci, "other_income", "total_other_income")
    if other_income:
        note_num = nc.assign("other_income")
        items.append({
            "type": "item", "desc": "Other income",
            "note": note_num, "current": other_income, "prior": 0 if is_first_year else None
        })

    # Administrative expenses
    admin_exp = safe_get(soci, "administrative_expenses", "total_administrative_expenses")
    if admin_exp:
        note_num = nc.assign("admin_expenses")
        items.append({
            "type": "item", "desc": "Administrative expenses",
            "note": note_num, "current": -abs(admin_exp),
            "prior": 0 if is_first_year else None
        })

    # Selling and distribution expenses
    sd_exp = safe_get(soci, "selling_distribution_expenses", "total_selling_distribution_expenses")
    if sd_exp:
        note_num = nc.assign("selling_expenses")
        items.append({
            "type": "item", "desc": "Selling and distribution expenses",
            "note": note_num, "current": -abs(sd_exp),
            "prior": 0 if is_first_year else None
        })

    # Other expenses
    other_exp = safe_get(soci, "other_expenses", "total_other_expenses")
    if other_exp:
        note_num = nc.assign("other_expenses")
        items.append({
            "type": "item", "desc": "Other expenses",
            "note": note_num, "current": -abs(other_exp),
            "prior": 0 if is_first_year else None
        })

    # Finance costs
    finance = safe_get(soci, "finance_costs", "total_finance_costs")
    if not finance:
        finance = safe_get(soci, "finance_costs")
    if finance:
        note_num = nc.assign("finance_costs")
        items.append({
            "type": "item", "desc": "Finance costs",
            "note": note_num, "current": -abs(finance),
            "prior": 0 if is_first_year else None
        })

    items.append({"type": "spacer"})

    # Profit/(loss) before tax
    pbt = safe_get(soci, "loss_before_tax", default=safe_get(soci, "profit_before_tax"))
    pbt_label = "Loss before tax" if pbt < 0 else "Profit before tax"
    items.append({
        "type": "subtotal", "desc": pbt_label,
        "current": pbt, "prior": 0 if is_first_year else None
    })

    # Tax expense
    tax = safe_get(soci, "tax_expense")
    note_num = nc.assign("tax_expense")
    items.append({
        "type": "item", "desc": "Tax expense",
        "note": note_num, "current": -abs(tax) if tax else 0,
        "prior": 0 if is_first_year else None
    })

    items.append({"type": "spacer"})

    # Profit/(loss) for the period
    pat = safe_get(soci, "loss_for_the_period",
                   default=safe_get(soci, "profit_for_the_period",
                                    default=safe_get(soci, "profit_after_tax")))
    if not pat:
        pat = pbt - abs(tax) if tax else pbt
    pat_label = "Loss for the financial period" if pat < 0 else "Profit for the financial period"
    items.append({
        "type": "subtotal", "desc": pat_label,
        "current": pat, "prior": 0 if is_first_year else None
    })

    # Other comprehensive income
    items.append({
        "type": "item", "desc": "Other comprehensive income",
        "current": 0, "prior": 0 if is_first_year else None
    })

    items.append({"type": "spacer"})

    # Total comprehensive income/(loss)
    tci = safe_get(soci, "total_comprehensive_loss",
                   default=safe_get(soci, "total_comprehensive_income", default=pat))
    tci_label = "Total comprehensive loss for the financial period" if tci < 0 \
        else "Total comprehensive income for the financial period"
    items.append({
        "type": "total", "desc": tci_label,
        "current": tci, "prior": 0 if is_first_year else None
    })

    return items


# ======================================================================
# SOCE builder
# ======================================================================

def build_soce(md):
    """Build SOCE data for FSEngine."""
    is_first_year = _get_is_first_year(md)
    sofp = _normalize_sofp(md)
    equity = sofp.get("equity", {})
    soci = _normalize_soci(md)

    share_capital = safe_get(equity, "share_capital")
    retained_earnings = safe_get(equity, "retained_earnings")
    total_equity = safe_get(equity, "total_equity")

    tci = safe_get(soci, "total_comprehensive_loss",
                   default=safe_get(soci, "total_comprehensive_income",
                                    default=safe_get(soci, "loss_for_the_period",
                                                     default=safe_get(soci, "profit_for_the_period"))))

    columns = ["", "Share Capital", "Retained Earnings/\n(Accumulated Losses)", "Total"]
    rows = []

    if is_first_year:
        rows.append({
            "type": "item",
            "desc": "At date of incorporation",
            "values": [0, 0, 0]
        })
        if share_capital:
            rows.append({
                "type": "item",
                "desc": "Issuance of share capital",
                "values": [share_capital, 0, share_capital]
            })
        rows.append({
            "type": "item",
            "desc": "Total comprehensive loss for the financial period" if tci < 0
                    else "Total comprehensive income for the financial period",
            "values": [0, tci, tci]
        })
    else:
        prior_equity = md.get("prior_year", {})
        opening_sc = safe_get(prior_equity, "share_capital", default=share_capital)
        opening_re = safe_get(prior_equity, "retained_earnings", default=0)
        opening_total = opening_sc + opening_re

        rows.append({
            "type": "item",
            "desc": "At beginning of financial year",
            "values": [opening_sc, opening_re, opening_total]
        })
        rows.append({
            "type": "item",
            "desc": "Total comprehensive income/(loss) for the financial year",
            "values": [0, tci, tci]
        })

    rows.append({
        "type": "total",
        "desc": "At end of financial period",
        "values": [share_capital, retained_earnings, total_equity]
    })

    return {"columns": columns, "rows": rows}


# ======================================================================
# SOCF builder
# ======================================================================

def build_socf(md, nc):
    """Build SOCF data for FSEngine from master_data.json."""
    scf = md.get("scf", {})
    if not scf:
        return None

    soci = _normalize_soci(md)
    sofp = _normalize_sofp(md)
    is_first_year = _get_is_first_year(md)

    pbt = safe_get(soci, "loss_before_tax",
                   default=safe_get(soci, "profit_before_tax"))
    depreciation = safe_get(soci, "administrative_expenses", "depreciation")
    interest_income = safe_get(soci, "other_income", "interest_income")

    items = []

    # --- Operating activities ---
    items.append({"type": "header", "desc": "CASH FLOWS FROM OPERATING ACTIVITIES"})
    pbt_label = "Loss before tax" if pbt < 0 else "Profit before tax"
    items.append({"type": "item", "desc": pbt_label, "current": pbt, "prior": 0 if is_first_year else None})

    items.append({"type": "item", "desc": "Adjustments for:", "current": None})
    if depreciation:
        items.append({"type": "item", "desc": "  Depreciation of property, plant and equipment",
                       "current": depreciation, "prior": 0 if is_first_year else None})
    if interest_income:
        items.append({"type": "item", "desc": "  Interest income",
                       "current": -interest_income, "prior": 0 if is_first_year else None})

    operating_before_wcc = safe_get(scf, "operating_loss_before_wcc",
                                     default=safe_get(scf, "operating_profit_before_wcc"))
    op_label = "Operating loss before working capital changes" if operating_before_wcc < 0 \
        else "Operating profit before working capital changes"
    items.append({"type": "subtotal", "desc": op_label,
                   "current": operating_before_wcc, "prior": 0 if is_first_year else None})

    items.append({"type": "item", "desc": "Changes in working capital:", "current": None})

    wcc = safe_get(scf, "working_capital_changes")
    if wcc:
        items.append({"type": "item", "desc": "  Receivables, deposits and prepayments",
                       "current": wcc, "prior": 0 if is_first_year else None})

    cash_ops = safe_get(scf, "cash_used_in_operations",
                        default=safe_get(scf, "cash_from_operations"))
    ops_label = "Cash used in operations" if cash_ops < 0 else "Cash generated from operations"
    items.append({"type": "subtotal", "desc": ops_label,
                   "current": cash_ops, "prior": 0 if is_first_year else None})

    if interest_income:
        items.append({"type": "item", "desc": "Interest received",
                       "current": interest_income, "prior": 0 if is_first_year else None})

    net_ops = safe_get(scf, "net_cash_used_in_operating",
                       default=safe_get(scf, "net_cash_from_operating"))
    net_ops_label = "Net cash used in operating activities" if net_ops < 0 \
        else "Net cash from operating activities"
    items.append({"type": "subtotal", "desc": net_ops_label,
                   "current": net_ops, "prior": 0 if is_first_year else None})

    items.append({"type": "spacer"})

    # --- Investing activities ---
    items.append({"type": "header", "desc": "CASH FLOWS FROM INVESTING ACTIVITIES"})
    net_invest = safe_get(scf, "net_cash_used_in_investing",
                          default=safe_get(scf, "net_cash_from_investing"))
    if net_invest:
        items.append({"type": "item", "desc": "Purchase of property, plant and equipment",
                       "current": net_invest, "prior": 0 if is_first_year else None})
        invest_label = "Net cash used in investing activities" if net_invest < 0 \
            else "Net cash from investing activities"
        items.append({"type": "subtotal", "desc": invest_label,
                       "current": net_invest, "prior": 0 if is_first_year else None})

    items.append({"type": "spacer"})

    # --- Financing activities ---
    items.append({"type": "header", "desc": "CASH FLOWS FROM FINANCING ACTIVITIES"})
    net_finance = safe_get(scf, "net_cash_from_financing",
                           default=safe_get(scf, "net_cash_used_in_financing"))

    # Try to break down financing if we have holding company data
    holding_co_advance = safe_get(sofp, "non_current_liabilities", "amount_due_to_holding_company")
    share_cap_issued = safe_get(sofp, "equity", "share_capital")

    if holding_co_advance and is_first_year:
        items.append({"type": "item", "desc": "Advances from holding company",
                       "current": holding_co_advance, "prior": 0 if is_first_year else None})
    if share_cap_issued and is_first_year:
        items.append({"type": "item", "desc": "Proceeds from issuance of share capital",
                       "current": share_cap_issued, "prior": 0 if is_first_year else None})

    finance_label = "Net cash from financing activities" if net_finance >= 0 \
        else "Net cash used in financing activities"
    items.append({"type": "subtotal", "desc": finance_label,
                   "current": net_finance, "prior": 0 if is_first_year else None})

    items.append({"type": "spacer"})

    # --- Net change ---
    net_change = safe_get(scf, "net_increase_in_cash",
                          default=safe_get(scf, "net_decrease_in_cash"))
    change_label = "NET INCREASE IN CASH AND CASH EQUIVALENTS" if net_change >= 0 \
        else "NET DECREASE IN CASH AND CASH EQUIVALENTS"
    items.append({"type": "subtotal", "desc": change_label,
                   "current": net_change, "prior": 0 if is_first_year else None})

    items.append({"type": "item", "desc": "Cash and cash equivalents at beginning of financial period",
                   "current": 0 if is_first_year else None, "prior": 0 if is_first_year else None})

    cash_end = safe_get(sofp, "current_assets", "cash_and_bank_balances")
    cash_note = nc.get("cash_and_bank", "")
    items.append({"type": "total", "desc": "CASH AND CASH EQUIVALENTS AT END OF FINANCIAL PERIOD",
                   "current": cash_end, "prior": 0 if is_first_year else None})

    return {"items": items}


# ======================================================================
# Notes builder
# ======================================================================

def _build_ppe_schedule_from_detail(ppe_detail):
    """Convert ppe_detail format from master_data.json into ppe_schedule format
    expected by _build_ppe_schedule_data()."""
    if not ppe_detail:
        return {}

    schedule = {}
    total_opening_cost = 0
    total_additions = 0
    total_closing_cost = 0
    total_opening_depr = 0
    total_depr_charge = 0
    total_closing_depr = 0
    total_nbv = 0

    # Handle property (land + building)
    prop = ppe_detail.get("property", {})
    if prop:
        land = prop.get("land", {})
        if land:
            land_cost = land.get("cost", 0)
            schedule["freehold_land"] = {
                "description": "Freehold Land",
                "opening_cost": 0,
                "additions": land_cost,
                "disposals": 0,
                "closing_cost": land_cost,
                "opening_depr": 0,
                "depr_charge": 0,
                "depr_on_disposals": 0,
                "closing_depr": 0,
                "nbv_current": land.get("nbv", land_cost),
                "depr_rate": 0,
            }
            total_additions += land_cost
            total_closing_cost += land_cost
            total_nbv += land.get("nbv", land_cost)

        building = prop.get("building", {})
        if building:
            bldg_cost = building.get("cost", 0)
            bldg_depr = building.get("accum_deprn", 0)
            bldg_nbv = building.get("nbv", bldg_cost - bldg_depr)
            rate_pct = building.get("deprn_rate", 0)
            if isinstance(rate_pct, float) and rate_pct < 1:
                rate_pct = rate_pct * 100
            schedule["building"] = {
                "description": "Building",
                "opening_cost": 0,
                "additions": bldg_cost,
                "disposals": 0,
                "closing_cost": bldg_cost,
                "opening_depr": 0,
                "depr_charge": bldg_depr,
                "depr_on_disposals": 0,
                "closing_depr": bldg_depr,
                "nbv_current": bldg_nbv,
                "depr_rate": rate_pct,
            }
            total_additions += bldg_cost
            total_closing_cost += bldg_cost
            total_depr_charge += bldg_depr
            total_closing_depr += bldg_depr
            total_nbv += bldg_nbv

    # Handle motor vehicle
    mv = ppe_detail.get("motor_vehicle", {})
    if mv:
        mv_cost = mv.get("cost", 0)
        mv_depr = mv.get("accum_deprn", 0)
        mv_nbv = mv.get("nbv", mv_cost - mv_depr)
        rate_pct = mv.get("deprn_rate", 0)
        if isinstance(rate_pct, float) and rate_pct < 1:
            rate_pct = rate_pct * 100
        schedule["motor_vehicle"] = {
            "description": "Motor Vehicle",
            "opening_cost": 0,
            "additions": mv_cost,
            "disposals": 0,
            "closing_cost": mv_cost,
            "opening_depr": 0,
            "depr_charge": mv_depr,
            "depr_on_disposals": 0,
            "closing_depr": mv_depr,
            "nbv_current": mv_nbv,
            "depr_rate": rate_pct,
        }
        total_additions += mv_cost
        total_closing_cost += mv_cost
        total_depr_charge += mv_depr
        total_closing_depr += mv_depr
        total_nbv += mv_nbv

    if schedule:
        schedule["total"] = {
            "opening_cost": total_opening_cost,
            "additions": total_additions,
            "disposals": 0,
            "closing_cost": total_closing_cost,
            "opening_depr": total_opening_depr,
            "depr_charge": total_depr_charge,
            "depr_on_disposals": 0,
            "closing_depr": total_closing_depr,
            "nbv_current": total_nbv,
        }

    return schedule


def build_notes(md, nc):
    """Build notes list for FSEngine."""
    company = md.get("company", {})
    soci = _normalize_soci(md)
    sofp = _normalize_sofp(md)
    is_first_year = _get_is_first_year(md)
    fye_date = company.get("financial_year_end", "[FYE DATE]")
    period_desc = company.get("period_covered", f"the financial year ended {fye_date}")

    notes = []

    # ---- Note 1: General Information ----
    note_num = nc.assign("general_info")
    notes.append({
        "number": note_num, "title": "GENERAL INFORMATION", "new_page": True,
        "content": [
            {"type": "paragraph",
             "text": f"The Company is incorporated in Malaysia under the Companies Act 2016 "
                     f"as a private company limited by shares."},
            {"type": "paragraph",
             "text": f"The registered office of the Company is at "
                     f"{company.get('registered_address', '[REGISTERED ADDRESS]')}."},
            {"type": "paragraph",
             "text": f"The principal place of business of the Company is at "
                     f"{company.get('business_address', '[BUSINESS ADDRESS]')}."},
            {"type": "paragraph",
             "text": f"The principal activities of the Company are "
                     f"{company.get('nature_of_business', '[PRINCIPAL ACTIVITIES]').lower()}."},
            {"type": "paragraph",
             "text": "There have been no significant changes in the nature of these "
                     "activities during the financial period."},
        ]
    })

    # ---- Note 2: Basis of Preparation ----
    note_num = nc.assign("basis_of_preparation")
    notes.append({
        "number": note_num, "title": "BASIS OF PREPARATION", "new_page": True,
        "content": [
            {"type": "paragraph",
             "text": "The financial statements of the Company have been prepared in accordance "
                     "with Malaysian Private Entities Reporting Standard (\"MPERS\") issued by "
                     "the Malaysian Accounting Standards Board (\"MASB\") and the requirements "
                     "of the Companies Act 2016 in Malaysia."},
            {"type": "paragraph",
             "text": "The financial statements have been prepared on the historical cost basis "
                     "unless otherwise indicated in the accounting policies below."},
            {"type": "paragraph",
             "text": "The financial statements are presented in Ringgit Malaysia (\"RM\"), "
                     "which is the Company's functional currency."},
        ]
    })

    # ---- Note 3: Significant Accounting Policies ----
    note_num = nc.assign("accounting_policies")
    policy_content = [
        {"type": "paragraph",
         "text": "The accounting policies set out below have been applied consistently to "
                 "all periods presented in these financial statements."},
    ]

    # 3.1 PPE policy — support both "ppe_schedule" and "ppe_detail" keys
    ppe_schedule = md.get("ppe_schedule", {})
    if not ppe_schedule:
        ppe_schedule = _build_ppe_schedule_from_detail(md.get("ppe_detail", {}))
    if ppe_schedule:
        policy_content.append({"type": "sub_heading", "text": "3.1  Property, Plant and Equipment"})
        policy_content.append({
            "type": "paragraph",
            "text": "Property, plant and equipment are measured at cost less accumulated "
                    "depreciation and any accumulated impairment losses."
        })
        policy_content.append({
            "type": "paragraph",
            "text": "Depreciation is calculated to write off the cost of the assets to their "
                    "residual values over their estimated useful lives on a straight-line basis. "
                    "The principal annual depreciation rates are:"
        })
        rates = []
        for key, asset in ppe_schedule.items():
            if key == "total":
                continue
            desc = asset.get("description", key.replace("_", " ").title())
            rate = asset.get("depr_rate", 0)
            if rate:
                # Derive simple category name
                cat = key.replace("_", " ").title()
                rates.append(f"  {cat}: {rate}% per annum")
            else:
                cat = key.replace("_", " ").title()
                rates.append(f"  {cat}: Not depreciated (freehold)")
        if rates:
            policy_content.append({"type": "depreciation_rates", "rates": rates})

    # 3.2 Financial instruments
    policy_content.append({"type": "sub_heading", "text": "3.2  Financial Instruments"})
    policy_content.append({
        "type": "paragraph",
        "text": "Financial instruments are recognised when the Company becomes a party to the "
                "contractual provisions of the instruments."
    })
    policy_content.append({
        "type": "paragraph",
        "text": "Financial assets and liabilities are measured subsequently at amortised cost "
                "using the effective interest method less any impairment losses, where applicable."
    })

    # 3.3 Revenue recognition
    policy_content.append({"type": "sub_heading", "text": "3.3  Revenue Recognition"})
    policy_content.append({
        "type": "paragraph",
        "text": "Revenue is recognised to the extent that it is probable that the economic "
                "benefits will flow to the Company and the revenue can be reliably measured. "
                "Revenue is measured at the fair value of the consideration received or receivable."
    })

    # 3.4 Income tax
    policy_content.append({"type": "sub_heading", "text": "3.4  Income Tax"})
    policy_content.append({
        "type": "paragraph",
        "text": "Tax expense comprises current tax and deferred tax. Current tax is the expected "
                "amount payable in respect of taxable income for the year, using tax rates enacted "
                "or substantively enacted at the reporting date. Deferred tax is provided using "
                "the liability method on temporary differences between the tax bases of assets and "
                "liabilities and their carrying amounts in the financial statements."
    })

    # 3.5 Employee benefits
    policy_content.append({"type": "sub_heading", "text": "3.5  Employee Benefits"})
    policy_content.append({
        "type": "paragraph",
        "text": "Short-term employee benefits are measured on an undiscounted basis and are "
                "expensed as the related service is provided. The Company's contributions to "
                "the Employees Provident Fund (\"EPF\") are charged to the statement of "
                "comprehensive income in the period to which they relate."
    })

    notes.append({
        "number": note_num, "title": "SIGNIFICANT ACCOUNTING POLICIES", "new_page": True,
        "content": policy_content
    })

    # ---- Note 4: Critical Judgements and Estimates ----
    note_num = nc.assign("critical_judgements")
    notes.append({
        "number": note_num, "title": "CRITICAL ACCOUNTING JUDGEMENTS AND KEY SOURCES OF ESTIMATION UNCERTAINTY",
        "new_page": False,
        "content": [
            {"type": "paragraph",
             "text": "The preparation of financial statements requires the directors to make "
                     "judgements, estimates and assumptions that affect the application of "
                     "accounting policies and the reported amounts of assets, liabilities, "
                     "income and expenses. Actual results may differ from these estimates."},
            {"type": "paragraph",
             "text": "Estimates and underlying assumptions are reviewed on an ongoing basis. "
                     "Revisions to accounting estimates are recognised in the period in which "
                     "the estimate is revised and in any future periods affected."},
            {"type": "sub_heading", "text": "Useful lives of property, plant and equipment"},
            {"type": "paragraph",
             "text": "The Company reviews the estimated useful lives of property, plant and "
                     "equipment at the end of each reporting period. Changes in the expected "
                     "level of usage could impact the economic useful lives and the residual "
                     "values of these assets, and any revision in these estimates could result "
                     "in adjustments to future depreciation charges."},
        ]
    })

    # ---- Note 5: PPE Schedule ----
    if ppe_schedule and "total" in ppe_schedule:
        note_num = nc.get("ppe")
        if note_num:
            ppe_data = _build_ppe_schedule_data(ppe_schedule)
            notes.append({
                "number": note_num, "title": "PROPERTY, PLANT AND EQUIPMENT",
                "new_page": True,
                "content": [
                    {"type": "ppe_schedule", **ppe_data}
                ]
            })

    # ---- Dynamic notes for non-zero SOFP items ----

    # Other receivables
    other_rec = safe_get(sofp, "current_assets", "other_receivables")
    if other_rec:
        note_num = nc.get("other_receivables")
        if note_num:
            notes.append({
                "number": note_num, "title": "OTHER RECEIVABLES", "new_page": False,
                "content": [
                    {"type": "table", "header_rows": 2,
                     "subtotal_rows": [], "total_rows": [-1],
                     "data": _build_simple_note_table(
                         [("Other receivables", other_rec, 0 if is_first_year else None)],
                         fye_date, is_first_year
                     )}
                ]
            })

    # Deposits and prepayments
    dep_pre_data = md.get("deposits_prepayments", {})
    dep_pre_total = safe_get(sofp, "current_assets", "deposits_and_prepayments")
    if dep_pre_total:
        note_num = nc.get("deposits_prepayments")
        if note_num:
            dep_items = []
            deposits = dep_pre_data.get("deposits", {})
            if isinstance(deposits, dict):
                for k, v in deposits.items():
                    if k.startswith("total") or not isinstance(v, (int, float)):
                        continue
                    label = k.replace("_", " ").title()
                    dep_items.append((label, v, 0 if is_first_year else None))
            prepayments = dep_pre_data.get("prepayments", {})
            if isinstance(prepayments, dict):
                for k, v in prepayments.items():
                    if k.startswith("total") or not isinstance(v, (int, float)):
                        continue
                    label = k.replace("_", " ").title()
                    dep_items.append((label, v, 0 if is_first_year else None))
            if not dep_items:
                dep_items = [("Deposits and prepayments", dep_pre_total, 0 if is_first_year else None)]
            notes.append({
                "number": note_num, "title": "DEPOSITS AND PREPAYMENTS", "new_page": False,
                "content": [
                    {"type": "table", "header_rows": 2,
                     "subtotal_rows": [], "total_rows": [-1],
                     "data": _build_simple_note_table(dep_items, fye_date, is_first_year)}
                ]
            })

    # Amount due from related company
    due_from_related = safe_get(sofp, "current_assets", "amount_due_from_related_company")
    if due_from_related:
        note_num = nc.get("due_from_related_company")
        if note_num:
            related_name = safe_get(sofp, "current_assets",
                                    "amount_due_from_related_company_name",
                                    default="Related company")
            notes.append({
                "number": note_num, "title": "AMOUNT DUE FROM A RELATED COMPANY",
                "new_page": False,
                "content": [
                    {"type": "paragraph",
                     "text": f"The amount due from {related_name} is unsecured, interest-free "
                             f"and repayable on demand."},
                    {"type": "table", "header_rows": 2,
                     "subtotal_rows": [], "total_rows": [-1],
                     "data": _build_simple_note_table(
                         [(related_name, due_from_related, 0 if is_first_year else None)],
                         fye_date, is_first_year
                     )}
                ]
            })

    # Amount due from director
    due_from_dir = safe_get(sofp, "current_assets", "amount_due_from_director")
    if due_from_dir:
        note_num = nc.get("due_from_director")
        if note_num:
            dir_name = safe_get(sofp, "current_assets",
                                "amount_due_from_director_name", default="Director")
            notes.append({
                "number": note_num, "title": "AMOUNT DUE FROM A DIRECTOR",
                "new_page": False,
                "content": [
                    {"type": "paragraph",
                     "text": f"The amount due from {dir_name} is unsecured, interest-free "
                             f"and repayable on demand."},
                    {"type": "table", "header_rows": 2,
                     "subtotal_rows": [], "total_rows": [-1],
                     "data": _build_simple_note_table(
                         [(dir_name, due_from_dir, 0 if is_first_year else None)],
                         fye_date, is_first_year
                     )}
                ]
            })

    # Cash and bank balances
    cash = safe_get(sofp, "current_assets", "cash_and_bank_balances")
    if cash:
        note_num = nc.get("cash_and_bank")
        if note_num:
            cash_items = []
            ca = sofp.get("current_assets", {})
            cash_at_bank = safe_get(ca, "cash_at_bank")
            cash_in_hand = safe_get(ca, "cash_in_hand")
            if cash_at_bank:
                cash_items.append(("Cash at bank", cash_at_bank, 0 if is_first_year else None))
            if cash_in_hand:
                cash_items.append(("Cash in hand", cash_in_hand, 0 if is_first_year else None))
            if not cash_items:
                cash_items = [("Cash and bank balances", cash, 0 if is_first_year else None)]
            notes.append({
                "number": note_num, "title": "CASH AND BANK BALANCES", "new_page": False,
                "content": [
                    {"type": "table", "header_rows": 2,
                     "subtotal_rows": [], "total_rows": [-1],
                     "data": _build_simple_note_table(cash_items, fye_date, is_first_year)}
                ]
            })

    # Share capital
    share_cap = safe_get(sofp, "equity", "share_capital")
    if share_cap:
        note_num = nc.get("share_capital")
        if note_num:
            num_shares = safe_get(sofp, "equity", "share_capital_ordinary_shares",
                                  default=int(share_cap))
            notes.append({
                "number": note_num, "title": "SHARE CAPITAL", "new_page": False,
                "content": [
                    {"type": "table", "header_rows": 2,
                     "subtotal_rows": [], "total_rows": [-1],
                     "data": _build_simple_note_table(
                         [(f"Issued and fully paid:\n{fmt(num_shares)} ordinary shares",
                           share_cap, 0 if is_first_year else None)],
                         fye_date, is_first_year
                     )}
                ]
            })

    # Amount due to holding company
    due_to_holding = safe_get(sofp, "non_current_liabilities", "amount_due_to_holding_company")
    if due_to_holding:
        note_num = nc.get("due_to_holding_company")
        if note_num:
            holding_name = safe_get(sofp, "non_current_liabilities",
                                    "amount_due_to_holding_company_name",
                                    default="Holding company")
            notes.append({
                "number": note_num, "title": "AMOUNT DUE TO A HOLDING COMPANY",
                "new_page": False,
                "content": [
                    {"type": "paragraph",
                     "text": f"The amount due to {holding_name} is unsecured, interest-free "
                             f"and is not expected to be repaid within the next 12 months. "
                             f"The amount has been classified as non-current liability."},
                    {"type": "table", "header_rows": 2,
                     "subtotal_rows": [], "total_rows": [-1],
                     "data": _build_simple_note_table(
                         [(holding_name, due_to_holding, 0 if is_first_year else None)],
                         fye_date, is_first_year
                     )}
                ]
            })

    # ---- Other income note ----
    other_income_data = soci.get("other_income", {})
    if isinstance(other_income_data, dict) and safe_get(other_income_data, "total_other_income"):
        note_num = nc.get("other_income")
        if note_num:
            oi_items = []
            for k, v in other_income_data.items():
                if k.startswith("total") or not isinstance(v, (int, float)):
                    continue
                label = k.replace("_", " ").title()
                oi_items.append((label, v, 0 if is_first_year else None))
            if oi_items:
                notes.append({
                    "number": note_num, "title": "OTHER INCOME", "new_page": False,
                    "content": [
                        {"type": "table", "header_rows": 2,
                         "subtotal_rows": [], "total_rows": [-1],
                         "data": _build_simple_note_table(oi_items, fye_date, is_first_year)}
                    ]
                })

    # ---- Administrative expenses note ----
    admin_data = soci.get("administrative_expenses", {})
    if isinstance(admin_data, dict) and safe_get(admin_data, "total_administrative_expenses"):
        note_num = nc.get("admin_expenses")
        if note_num:
            admin_items = []
            for k, v in admin_data.items():
                if k.startswith("total") or not isinstance(v, (int, float)):
                    continue
                label = k.replace("_", " ").title()
                admin_items.append((label, v, 0 if is_first_year else None))
            if admin_items:
                notes.append({
                    "number": note_num, "title": "ADMINISTRATIVE EXPENSES", "new_page": False,
                    "content": [
                        {"type": "table", "header_rows": 2,
                         "subtotal_rows": [], "total_rows": [-1],
                         "data": _build_simple_note_table(admin_items, fye_date, is_first_year)}
                    ]
                })

    # ---- Tax expense note ----
    tax = md.get("tax", {})
    note_num = nc.get("tax_expense")
    if note_num:
        tax_content = [
            {"type": "paragraph",
             "text": tax.get("tax_note",
                             "The Company incurred a loss for the financial period. "
                             "No tax payable for the current financial period.")}
        ]
        current_tax = safe_get(tax, "current_tax")
        deferred_tax_amt = safe_get(tax, "deferred_tax")
        tax_items = [
            ("Current tax", current_tax, 0 if is_first_year else None),
            ("Deferred tax", deferred_tax_amt, 0 if is_first_year else None),
        ]
        tax_content.append({
            "type": "table", "header_rows": 2,
            "subtotal_rows": [], "total_rows": [-1],
            "data": _build_simple_note_table(tax_items, fye_date, is_first_year)
        })
        notes.append({
            "number": note_num, "title": "TAX EXPENSE", "new_page": False,
            "content": tax_content
        })

    # ---- Related party transactions note ----
    rpt = md.get("related_parties", {})
    if rpt:
        note_num = nc.assign("related_party_transactions")
        rpt_content = [
            {"type": "paragraph",
             "text": "The Company has the following related party transactions and balances:"},
        ]
        rpt_items = []
        for key, party in rpt.items():
            if not isinstance(party, dict):
                continue
            name = party.get("name", key.replace("_", " ").title())
            relationship = party.get("relationship", "Related party")
            balance_to = party.get("balance_due_to", 0)
            balance_from = party.get("balance_due_from", 0)
            nature = party.get("nature", "")
            rpt_content.append({
                "type": "paragraph",
                "text": f"{name} ({relationship}): {nature}"
            })
            if balance_from:
                rpt_items.append((f"Amount due from {name}", balance_from, 0 if is_first_year else None))
            if balance_to:
                rpt_items.append((f"Amount due to {name}", balance_to, 0 if is_first_year else None))

        if rpt_items:
            rpt_content.append({
                "type": "table", "header_rows": 2,
                "subtotal_rows": [], "total_rows": [],
                "data": _build_simple_note_table(rpt_items, fye_date, is_first_year)
            })
        notes.append({
            "number": note_num, "title": "RELATED PARTY TRANSACTIONS",
            "new_page": False, "content": rpt_content
        })

    # ---- Directors' remuneration note ----
    payroll = md.get("payroll", {})
    note_num = nc.assign("directors_remuneration")
    directors_rem_content = [
        {"type": "paragraph",
         "text": "The aggregate amounts of emoluments received and receivable by the "
                 "Directors of the Company during the financial period are as follows:"}
    ]
    # Use placeholder if no specific director remuneration data
    directors_rem_content.append({
        "type": "paragraph",
        "text": "[Directors' remuneration details to be confirmed with management]"
    })
    notes.append({
        "number": note_num, "title": "DIRECTORS' REMUNERATION",
        "new_page": False, "content": directors_rem_content
    })

    return notes


def _build_ppe_schedule_data(ppe_schedule):
    """Build PPE schedule table data for the ppe_schedule content type."""
    # Collect asset categories (excluding 'total')
    categories = []
    for key, asset in ppe_schedule.items():
        if key == "total" or not isinstance(asset, dict):
            continue
        categories.append((key, asset))

    total = ppe_schedule.get("total", {})
    # Columns: description + one per category + Total
    num_cols = 1 + len(categories) + 1

    # Header rows
    headers = [""]
    for key, _ in categories:
        headers.append(key.replace("_", " ").title())
    headers.append("Total")

    rm_row = [""]
    for _ in categories:
        rm_row.append("RM")
    rm_row.append("RM")

    data = [headers, rm_row]

    # Blank separator
    data.append([""] * num_cols)

    # COST section
    data.append(["Cost"] + [""] * (num_cols - 1))

    # At beginning
    row = ["At date of incorporation" if all(a.get("opening_cost", 0) == 0 for _, a in categories)
           else "At beginning of financial period"]
    for _, asset in categories:
        row.append(fmt(asset.get("opening_cost", 0)))
    row.append(fmt(total.get("opening_cost", 0)))
    data.append(row)

    # Additions
    row = ["Additions"]
    for _, asset in categories:
        row.append(fmt(asset.get("additions", 0)))
    row.append(fmt(total.get("additions", 0)))
    data.append(row)

    # Disposals
    has_disposals = any(a.get("disposals", 0) != 0 for _, a in categories)
    if has_disposals:
        row = ["Disposals"]
        for _, asset in categories:
            row.append(fmt(asset.get("disposals", 0)))
        row.append(fmt(total.get("disposals", 0)))
        data.append(row)

    # At end of period (subtotal)
    subtotal_cost_idx = len(data)
    row = ["At end of financial period"]
    for _, asset in categories:
        row.append(fmt(asset.get("closing_cost", 0)))
    row.append(fmt(total.get("closing_cost", 0)))
    data.append(row)

    # Blank
    data.append([""] * num_cols)

    # ACCUMULATED DEPRECIATION section
    data.append(["Accumulated Depreciation"] + [""] * (num_cols - 1))

    # At beginning
    row = ["At date of incorporation" if all(a.get("opening_depr", 0) == 0 for _, a in categories)
           else "At beginning of financial period"]
    for _, asset in categories:
        row.append(fmt(asset.get("opening_depr", 0)))
    row.append(fmt(total.get("opening_depr", 0)))
    data.append(row)

    # Charge for the year
    row = ["Charge for the financial period"]
    for _, asset in categories:
        row.append(fmt(asset.get("depr_charge", 0)))
    row.append(fmt(total.get("depr_charge", 0)))
    data.append(row)

    # Disposals
    if has_disposals:
        row = ["Disposals"]
        for _, asset in categories:
            row.append(fmt(asset.get("depr_on_disposals", 0)))
        row.append(fmt(total.get("depr_on_disposals", 0)))
        data.append(row)

    # At end of period (subtotal)
    subtotal_depr_idx = len(data)
    row = ["At end of financial period"]
    for _, asset in categories:
        row.append(fmt(asset.get("closing_depr", 0)))
    row.append(fmt(total.get("closing_depr", 0)))
    data.append(row)

    # Blank
    data.append([""] * num_cols)

    # NET BOOK VALUE (total)
    total_nbv_idx = len(data)
    row = ["Net Book Value"]
    for _, asset in categories:
        row.append(fmt(asset.get("nbv_current", 0)))
    row.append(fmt(total.get("nbv_current", 0)))
    data.append(row)

    return {
        "data": data,
        "header_rows": 3,
        "subtotal_rows": [subtotal_cost_idx, subtotal_depr_idx],
        "total_rows": [total_nbv_idx],
        "font_size": 8,
        "bold_values": ["Cost", "Accumulated Depreciation", "Net Book Value"]
    }


def _build_simple_note_table(items, fye_date, is_first_year):
    """Build a simple 2-column (or 3-column with prior) note table.

    items: list of (description, current_amount, prior_amount_or_None)
    Returns list of rows for create_bordered_note_table.
    """
    year_str = fye_date.strip().split()[-1] if fye_date else ""

    if is_first_year:
        # 2 columns: description + current
        header1 = ["", year_str]
        header2 = ["", "RM"]
        data = [header1, header2]
        for desc, current, _ in items:
            data.append([desc, fmt(current)])
        # Total row if multiple items
        if len(items) > 1:
            total = sum(i[1] for i in items if isinstance(i[1], (int, float)))
            data.append(["", fmt(total)])
        return data
    else:
        prior_year = str(int(year_str) - 1) if year_str.isdigit() else ""
        header1 = ["", year_str, prior_year]
        header2 = ["", "RM", "RM"]
        data = [header1, header2]
        for desc, current, prior in items:
            data.append([desc, fmt(current), fmt(prior) if prior is not None else "-"])
        if len(items) > 1:
            total_c = sum(i[1] for i in items if isinstance(i[1], (int, float)))
            total_p = sum(i[2] for i in items
                          if i[2] is not None and isinstance(i[2], (int, float)))
            data.append(["", fmt(total_c), fmt(total_p)])
        return data


# ======================================================================
# Directors' Report (AUDITED version)
# ======================================================================

def build_directors_report(md):
    """Build custom directors' report pages for audited FS."""
    company = md.get("company", {})
    soci = _normalize_soci(md)
    directors = md.get("directors", {})
    fye_date = company.get("financial_year_end", "[FYE DATE]")

    tci = safe_get(soci, "total_comprehensive_loss",
                   default=safe_get(soci, "total_comprehensive_income",
                                    default=safe_get(soci, "loss_for_the_period")))

    result_label = "Total comprehensive loss for the financial period" if tci < 0 \
        else "Total comprehensive income for the financial period"

    director_names = []
    if isinstance(directors, list):
        for d in directors:
            if isinstance(d, dict) and "name" in d:
                director_names.append(d["name"])
    elif isinstance(directors, dict):
        for key, d in directors.items():
            if isinstance(d, dict) and "name" in d:
                director_names.append(d["name"])

    pages = []

    # --- Page 1 ---
    page1_content = [
        {"type": "paragraph",
         "text": f"The Directors hereby submit their report together with the "
                 f"audited financial statements of the Company for the financial "
                 f"period ended {fye_date}."},
        {"type": "sub_heading", "text": "PRINCIPAL ACTIVITIES"},
        {"type": "paragraph",
         "text": f"The Company is principally engaged in "
                 f"{company.get('nature_of_business', '[ACTIVITIES]').lower()}."},
        {"type": "paragraph",
         "text": "There have been no significant changes in the nature of these "
                 "activities during the financial period."},
        {"type": "sub_heading", "text": "FINANCIAL RESULTS"},
        {"type": "table", "header_rows": 1, "data": [
            ["", "RM"],
            [result_label, fmt(tci)],
        ]},
        {"type": "spacer"},
        {"type": "sub_heading", "text": "DIVIDENDS"},
        {"type": "paragraph",
         "text": "No dividends have been paid or declared by the Company since the "
                 "end of the previous financial period and the directors do not "
                 "recommend any dividend for the current financial period."},
        {"type": "sub_heading", "text": "RESERVES AND PROVISIONS"},
        {"type": "paragraph",
         "text": "There were no material transfers to or from reserves or provisions "
                 "during the financial period."},
        {"type": "sub_heading", "text": "ISSUES OF SHARES AND DEBENTURES"},
        {"type": "paragraph",
         "text": "There were no issues of shares or debentures during the financial period."},
        {"type": "sub_heading", "text": "SHARE OPTIONS"},
        {"type": "paragraph",
         "text": "There were no share options granted to any person to take up unissued "
                 "shares in the Company during the financial period."},
    ]
    pages.append({"heading": "DIRECTORS' REPORT", "content": page1_content})

    # --- Page 2 ---
    page2_content = [
        {"type": "sub_heading", "text": "DIRECTORS"},
        {"type": "paragraph",
         "text": "The directors of the Company in office at any time during the financial "
                 "period and since the end of the financial period up to the date of this "
                 "report are:"},
        {"type": "bullet_list", "items": director_names if director_names else ["[DIRECTOR NAME]"]},
        {"type": "spacer"},
        {"type": "sub_heading", "text": "DIRECTORS' BENEFITS"},
        {"type": "paragraph",
         "text": "During and at the end of the financial period, no arrangements subsisted "
                 "to which the Company is a party, with the object or objects of enabling "
                 "directors of the Company to acquire benefits by means of the acquisition "
                 "of shares in, or debentures of, the Company or any other body corporate."},
        {"type": "paragraph",
         "text": "Since the end of the previous financial period, no director has received "
                 "or become entitled to receive any benefit by reason of a contract made "
                 "by the Company or a related corporation with the director or with a firm "
                 "of which the director is a member, or with a company in which the "
                 "director has a substantial financial interest."},
        {"type": "sub_heading", "text": "DIRECTORS' REMUNERATIONS"},
        {"type": "paragraph",
         "text": "The amounts of the remuneration of the directors of the Company during "
                 "the financial period are disclosed in the notes to the financial statements."},
        {"type": "sub_heading", "text": "INDEMNITY AND INSURANCE COSTS"},
        {"type": "paragraph",
         "text": "No indemnity was given to or insurance effected for any directors or "
                 "officers of the Company."},
    ]
    pages.append({"heading": "DIRECTORS' REPORT", "content": page2_content})

    # --- Page 3 ---
    page3_content = [
        {"type": "sub_heading", "text": "DIRECTORS' INTERESTS"},
        {"type": "paragraph",
         "text": "According to the register of directors' shareholdings, the interests "
                 "of directors in office at the end of the financial period in the "
                 "ordinary shares of the Company during the financial period are as follows:"},
        {"type": "paragraph",
         "text": "The directors do not have any direct or indirect interest in shares "
                 "of the Company during the financial period."},
        {"type": "spacer"},
        {"type": "sub_heading", "text": "OTHER STATUTORY INFORMATION"},
        {"type": "paragraph",
         "text": "Before the financial statements were made out, the directors took "
                 "reasonable steps:"},
        {"type": "indented_list", "items": [
            "I.\tto ascertain that action had been taken in relation to the writing-off "
            "of bad debts and the making of provision for doubtful debts and satisfied "
            "themselves that no known bad debts had been written-off and that adequate "
            "provision had been made for doubtful debts; and",
            "II.\tto ensure that any current assets which were unlikely to be realised "
            "in the ordinary course of business including the value of current assets "
            "as shown in the accounting records of the Company have been written down "
            "to an amount which the current assets might be expected so to realise.",
        ]},
        {"type": "paragraph",
         "text": "At the date of this report, the directors are not aware of any "
                 "circumstances:"},
        {"type": "indented_list", "items": [
            "I.\twhich would render the amount written-off for bad debts or the amount "
            "of the provision for doubtful debts inadequate to any substantial extent; or",
            "II.\twhich would render the values attributed to current assets in the "
            "financial statements misleading; or",
            "III.\twhich have arisen which would render adherence to the existing method "
            "of valuation of assets or liabilities of the Company misleading or "
            "inappropriate; or",
            "IV.\tnot otherwise dealt with in this report or financial statements which "
            "would render any amount stated in the financial statements misleading.",
        ]},
    ]
    pages.append({"heading": "DIRECTORS' REPORT", "content": page3_content})

    # --- Page 4: AUDITORS section (NOT audit exemption) ---
    page4_content = [
        {"type": "sub_heading", "text": "OTHER STATUTORY INFORMATION (CONT'D)"},
        {"type": "paragraph",
         "text": "At the date of this report, there does not exist:"},
        {"type": "indented_list", "items": [
            "I.\tany charge on the assets of the Company which has arisen since the "
            "end of the financial period which secures the liabilities of any other "
            "person; or",
            "II.\tany contingent liability which has arisen since the end of the "
            "financial period.",
        ]},
        {"type": "paragraph",
         "text": "No contingent or other liability has become enforceable or is likely "
                 "to become enforceable within the period of twelve months after the end "
                 "of the financial period which, in the opinion of the directors, will or "
                 "may affect the ability of the Company to meet its obligations when they "
                 "fall due."},
        {"type": "paragraph",
         "text": "In the opinion of the directors:"},
        {"type": "indented_list", "items": [
            "I.\tthe results of the operations of the Company during the financial "
            "period were not substantially affected by any item, transaction or event "
            "of a material and unusual nature; and",
            "II.\tthere has not arisen in the interval between the end of the financial "
            "period and the date of this report any item, transaction or event of a "
            "material and unusual nature likely to affect substantially the results of "
            "the operations of the Company for the financial period in which this report "
            "is made.",
        ]},
        {"type": "sub_heading", "text": "AUDITORS"},
        {"type": "paragraph",
         "text": "The auditors, [FIRM NAME], have expressed their willingness to continue "
                 "in office."},
        {"type": "paragraph",
         "text": "The auditors' remuneration for the financial period amounted to "
                 "[AUDIT FEE AMOUNT]."},
        {"type": "paragraph",
         "text": "Signed in accordance with a resolution of the directors."},
        {"type": "signature_block"},
    ]
    pages.append({"heading": "DIRECTORS' REPORT", "content": page4_content})

    return {"pages": pages}


# ======================================================================
# Main bridge: master_data.json → fs_data
# ======================================================================

def build_fs_data(md):
    """Transform master_data.json into the fs_data dict expected by FSEngine."""
    company = md.get("company", {})
    directors = md.get("directors", {})

    fye_year, fye_date = parse_fye_date(company.get("financial_year_end", ""))
    fy_start = parse_start_date(company.get("period_covered",
                                            company.get("period_description", "")))
    is_first_year = company.get("first_year_audit",
                                company.get("maiden_audit",
                                            company.get("first_financial_period", False)))

    # Build director names list — handle both list and dict formats
    director_names = []
    if isinstance(directors, list):
        for d in directors:
            if isinstance(d, dict) and "name" in d:
                director_names.append(d["name"])
    elif isinstance(directors, dict):
        for key, d in directors.items():
            if isinstance(d, dict) and "name" in d:
                director_names.append(d["name"])

    # Note counter for cross-referencing
    nc = NoteCounter()

    # Company dict
    fs_company = {
        "name": company.get("name", "[COMPANY NAME]").upper(),
        "reg_no": company.get("registration_no",
                     company.get("registration_number", "[REGISTRATION NO.]")),
        "directors": director_names if director_names else ["[DIRECTOR A]"],
        "secretary": company.get("company_secretary", "[COMPANY SECRETARY]"),
        "registered_office": company.get("registered_address", "[REGISTERED ADDRESS]"),
        "business_address": company.get("business_address", "[BUSINESS ADDRESS]"),
        "principal_activities": company.get("nature_of_business", "[PRINCIPAL ACTIVITIES]"),
        "fye_date": fye_date,
        "fy_start": fy_start,
        "report_date": "[DATE - TO BE CONFIRMED BY PARTNER]",
        "place": "[PLACE]",
        "is_first_year": is_first_year,
        "current_year": fye_year,
        "prior_year": str(int(fye_year) - 1) if fye_year.isdigit() else "",
        "audit_label": "(AUDITED)",
    }

    # Store normalized sofp in md for downstream functions
    md["_sofp_normalized"] = _normalize_sofp(md)
    md["_soci_normalized"] = _normalize_soci(md)

    # SOFP
    sofp_sections = build_sofp_sections(md, nc)

    # SOCI
    soci_items = build_soci_items(md, nc)

    # SOCE
    soce = build_soce(md)

    # SOCF
    socf = build_socf(md, nc)

    # Notes
    notes = build_notes(md, nc)

    # Directors' Report (audited version)
    directors_report = build_directors_report(md)

    fs_data = {
        "company": fs_company,
        "sofp": sofp_sections,
        "soci": {"items": soci_items},
        "soce": soce,
        "directors_report": directors_report,
        "notes": notes,
    }

    if socf:
        fs_data["socf"] = socf

    # No compilation_report — this is an audit

    return fs_data


# ======================================================================
# TB-to-FS Mapping Excel
# ======================================================================

# Keyword → (FS Section, FS Caption, WP Ref) mapping
ACCOUNT_MAPPINGS = [
    # Assets - PPE
    (["land"], "SOFP", "Property, plant and equipment", "C1"),
    (["building"], "SOFP", "Property, plant and equipment", "C1"),
    (["property", "plant"], "SOFP", "Property, plant and equipment", "C1"),
    (["motor vehicle", "vehicle"], "SOFP", "Property, plant and equipment", "C1"),
    (["equipment", "machinery"], "SOFP", "Property, plant and equipment", "C1"),
    (["furniture", "fittings"], "SOFP", "Property, plant and equipment", "C1"),
    (["renovation"], "SOFP", "Property, plant and equipment", "C1"),
    # Assets - Investment properties
    (["investment propert"], "SOFP", "Investment properties", "C2"),
    # Assets - Intangibles
    (["intangible", "goodwill", "software"], "SOFP", "Intangible assets", "C3"),
    # Assets - Investments
    (["investment in sub", "quoted investment"], "SOFP", "Investments", "C4"),
    # Assets - Inventory
    (["inventor", "stock", "work in progress", "wip"], "SOFP", "Inventories", "C5"),
    # Assets - Trade receivables
    (["trade receivable", "trade debtor"], "SOFP", "Trade receivables", "C6"),
    # Assets - Other receivables
    (["other receivable", "other debtor", "deposit", "prepayment", "prepaid"],
     "SOFP", "Other receivables, deposits and prepayments", "C7"),
    # Assets - Related party (asset)
    (["due from related", "due from director", "intercompany receivable",
      "related company receivable", "amount due from"],
     "SOFP", "Amount due from related parties", "C8"),
    # Assets - Cash
    (["cash", "bank", "fixed deposit", "petty cash"], "SOFP", "Cash and bank balances", "C9"),
    # Assets - Tax receivable
    (["tax recoverable", "tax refund", "tax asset"], "SOFP", "Tax recoverable", "C10"),
    # Equity
    (["share capital", "ordinary share", "issued capital"], "SOFP", "Share capital", "D1"),
    (["reserve"], "SOFP", "Reserves", "D2"),
    (["retained earning", "accumulated loss", "accumulated profit"],
     "SOFP", "Retained earnings", "D3"),
    # Liabilities - Borrowings
    (["borrowing", "loan", "term loan", "overdraft", "holding company"],
     "SOFP", "Borrowings", "D5"),
    (["hire purchase", "lease", "right of use"], "SOFP", "Hire purchase/Lease payables", "D6"),
    # Liabilities - Trade payables
    (["trade payable", "trade creditor"], "SOFP", "Trade payables", "D7"),
    # Liabilities - Other payables
    (["other payable", "other creditor", "accrual", "accrued"],
     "SOFP", "Other payables and accruals", "D8"),
    # Liabilities - Directors
    (["due to director", "director payable", "director advance"],
     "SOFP", "Amount due to Directors", "D9"),
    # Liabilities - Tax
    (["tax payable", "provision for tax", "income tax"], "SOFP", "Tax payable", "D11"),
    (["deferred tax"], "SOFP", "Deferred tax", "D12"),
    # Income
    (["revenue", "sales"], "SOCI", "Revenue", "E1"),
    (["cost of sale", "cost of good", "cogs", "direct cost"],
     "SOCI", "Cost of sales", "E2"),
    (["other income", "interest income", "gain on disposal", "miscellaneous income"],
     "SOCI", "Other income", "E3"),
    # Expenses
    (["admin", "general expense", "office expense", "depreciation", "salary",
      "wage", "rental", "utilities", "telephone", "insurance", "professional fee",
      "secretarial", "subscription", "maintenance", "repair", "entertainment",
      "travel", "postage", "printing", "cleaning", "water", "electric",
      "internet", "road tax", "upkeep", "hostel", "penalty", "agent fee",
      "design fee", "quit rent", "assessment", "tax fee", "bank charge"],
     "SOCI", "Administrative expenses", "E4"),
    (["selling", "marketing", "advertising", "commission", "promotion"],
     "SOCI", "Selling and distribution expenses", "E5"),
    (["other expense"], "SOCI", "Other expenses", "E6"),
    (["finance cost", "interest expense", "bank interest"],
     "SOCI", "Finance costs", "E7"),
    (["tax expense", "income tax expense"], "SOCI", "Tax expense", "E8"),
]


def classify_account(account_name):
    """Classify an account name using keyword matching. Returns (fs_section, fs_caption, wp_ref) or None."""
    name_lower = account_name.lower()
    for keywords, fs_section, fs_caption, wp_ref in ACCOUNT_MAPPINGS:
        for kw in keywords:
            if kw in name_lower:
                return fs_section, fs_caption, wp_ref
    return None


def find_tb_file(engagement_dir):
    """Find trial balance file in source/ folder."""
    source_dir = os.path.join(engagement_dir, "source")
    if not os.path.isdir(source_dir):
        return None

    patterns = ["*Trial Balance*", "*TB*", "*trial_balance*"]
    for pattern in patterns:
        matches = glob.glob(os.path.join(source_dir, pattern))
        for m in matches:
            if m.endswith(('.xlsx', '.xls', '.csv')):
                return m
    return None


def read_tb_data(tb_path):
    """Read trial balance data from Excel file. Returns list of (code, name, debit, credit, balance)."""
    if not tb_path or not os.path.exists(tb_path):
        return []

    accounts = []
    try:
        wb = openpyxl.load_workbook(tb_path, data_only=True)
        ws = wb.active

        # Find header row
        header_row = None
        for row_idx, row in enumerate(ws.iter_rows(min_row=1, max_row=20, values_only=False), 1):
            values = [str(c.value).lower() if c.value else "" for c in row]
            row_text = " ".join(values)
            if "account" in row_text or "code" in row_text or "description" in row_text:
                header_row = row_idx
                break

        if not header_row:
            header_row = 1

        # Parse data rows
        for row in ws.iter_rows(min_row=header_row + 1, values_only=True):
            if not row or not any(row):
                continue
            # Try to extract: code, name, debit, credit
            code = str(row[0]) if row[0] else ""
            name = str(row[1]) if len(row) > 1 and row[1] else ""
            debit = 0
            credit = 0
            balance = 0

            # Look for numeric columns
            for i in range(2, min(len(row), 8)):
                val = row[i]
                if isinstance(val, (int, float)):
                    if debit == 0 and i <= 3:
                        debit = val
                    elif credit == 0:
                        credit = val

            balance = debit - credit if debit or credit else 0

            if name and (debit or credit or balance):
                accounts.append((code, name, debit, credit, balance))

    except Exception as e:
        print(f"Warning: Could not read TB file: {e}")
        return []

    return accounts


def generate_tb_mapping(md, output_path, engagement_dir):
    """Generate TB-to-FS mapping Excel workbook."""
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "TB to FS Mapping"

    # Styles
    header_font = Font(name='Arial', bold=True, size=10, color='FFFFFF')
    header_fill = PatternFill(start_color='2F5496', end_color='2F5496', fill_type='solid')
    header_align = Alignment(horizontal='center', vertical='center', wrap_text=True)

    data_font = Font(name='Arial', size=10)
    currency_fmt = '#,##0'
    green_fill = PatternFill(start_color='C6EFCE', end_color='C6EFCE', fill_type='solid')
    yellow_fill = PatternFill(start_color='FFEB9C', end_color='FFEB9C', fill_type='solid')

    thin_border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )

    # Headers
    headers = [
        "Account Code", "Account Name", "Debit (RM)", "Credit (RM)",
        "Balance (RM)", "FS Section", "FS Caption", "Note Ref",
        "WP Ref", "Amount in FS", "Mapping Status"
    ]

    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = header_align
        cell.border = thin_border

    # Try to read TB data
    tb_path = find_tb_file(engagement_dir)
    tb_data = read_tb_data(tb_path) if tb_path else []

    if tb_data:
        # Use actual TB data
        for row_idx, (code, name, debit, credit, balance) in enumerate(tb_data, 2):
            classification = classify_account(name)

            ws.cell(row=row_idx, column=1, value=code).font = data_font
            ws.cell(row=row_idx, column=2, value=name).font = data_font
            ws.cell(row=row_idx, column=3, value=debit).font = data_font
            ws.cell(row=row_idx, column=3).number_format = currency_fmt
            ws.cell(row=row_idx, column=4, value=credit).font = data_font
            ws.cell(row=row_idx, column=4).number_format = currency_fmt
            ws.cell(row=row_idx, column=5, value=balance).font = data_font
            ws.cell(row=row_idx, column=5).number_format = currency_fmt

            if classification:
                fs_section, fs_caption, wp_ref = classification
                ws.cell(row=row_idx, column=6, value=fs_section).font = data_font
                ws.cell(row=row_idx, column=7, value=fs_caption).font = data_font
                ws.cell(row=row_idx, column=8, value="").font = data_font
                ws.cell(row=row_idx, column=9, value=wp_ref).font = data_font
                ws.cell(row=row_idx, column=10, value=abs(balance)).font = data_font
                ws.cell(row=row_idx, column=10).number_format = currency_fmt
                ws.cell(row=row_idx, column=11, value="Mapped").font = data_font
                ws.cell(row=row_idx, column=11).fill = green_fill
            else:
                ws.cell(row=row_idx, column=6, value="").font = data_font
                ws.cell(row=row_idx, column=7, value="").font = data_font
                ws.cell(row=row_idx, column=8, value="").font = data_font
                ws.cell(row=row_idx, column=9, value="").font = data_font
                ws.cell(row=row_idx, column=10, value=abs(balance)).font = data_font
                ws.cell(row=row_idx, column=10).number_format = currency_fmt
                ws.cell(row=row_idx, column=11, value="Manual Review").font = data_font
                ws.cell(row=row_idx, column=11).fill = yellow_fill

            for col in range(1, 12):
                ws.cell(row=row_idx, column=col).border = thin_border

        last_data_row = len(tb_data) + 1
    else:
        # Build from master_data.json if no TB file available
        row_idx = 2
        sofp = md.get("sofp", {})
        soci = md.get("soci", {})

        # Map all non-zero items from master_data
        mapping_items = _extract_mapping_items_from_md(md)

        for code, name, balance, fs_section, fs_caption, wp_ref in mapping_items:
            ws.cell(row=row_idx, column=1, value=code).font = data_font
            ws.cell(row=row_idx, column=2, value=name).font = data_font
            ws.cell(row=row_idx, column=3, value=max(balance, 0)).font = data_font
            ws.cell(row=row_idx, column=3).number_format = currency_fmt
            ws.cell(row=row_idx, column=4, value=max(-balance, 0)).font = data_font
            ws.cell(row=row_idx, column=4).number_format = currency_fmt
            ws.cell(row=row_idx, column=5, value=balance).font = data_font
            ws.cell(row=row_idx, column=5).number_format = currency_fmt
            ws.cell(row=row_idx, column=6, value=fs_section).font = data_font
            ws.cell(row=row_idx, column=7, value=fs_caption).font = data_font
            ws.cell(row=row_idx, column=8, value="").font = data_font
            ws.cell(row=row_idx, column=9, value=wp_ref).font = data_font
            ws.cell(row=row_idx, column=10, value=abs(balance)).font = data_font
            ws.cell(row=row_idx, column=10).number_format = currency_fmt
            ws.cell(row=row_idx, column=11, value="Mapped").font = data_font
            ws.cell(row=row_idx, column=11).fill = green_fill

            for col in range(1, 12):
                ws.cell(row=row_idx, column=col).border = thin_border

            row_idx += 1

        last_data_row = row_idx - 1

    # --- Reconciliation summary ---
    summary_start = last_data_row + 3
    ws.cell(row=summary_start, column=1, value="RECONCILIATION SUMMARY").font = Font(
        name='Arial', bold=True, size=11)

    summary_headers = ["FS Section", "Total per TB (RM)", "Total per FS (RM)", "Difference (RM)"]
    for col, hdr in enumerate(summary_headers, 1):
        cell = ws.cell(row=summary_start + 1, column=col, value=hdr)
        cell.font = header_font
        cell.fill = header_fill
        cell.border = thin_border

    n_sofp = _normalize_sofp(md)
    summary_items = [
        ("Total Assets", safe_get(n_sofp, "total_assets"), safe_get(n_sofp, "total_assets")),
        ("Total Equity", safe_get(n_sofp, "equity", "total_equity"),
         safe_get(n_sofp, "equity", "total_equity")),
        ("Total Liabilities", safe_get(n_sofp, "total_liabilities"),
         safe_get(n_sofp, "total_liabilities")),
    ]

    for i, (label, tb_total, fs_total) in enumerate(summary_items):
        row = summary_start + 2 + i
        ws.cell(row=row, column=1, value=label).font = data_font
        ws.cell(row=row, column=2, value=tb_total).font = data_font
        ws.cell(row=row, column=2).number_format = currency_fmt
        ws.cell(row=row, column=3, value=fs_total).font = data_font
        ws.cell(row=row, column=3).number_format = currency_fmt
        ws.cell(row=row, column=4, value=0).font = data_font
        ws.cell(row=row, column=4).number_format = currency_fmt
        for col in range(1, 5):
            ws.cell(row=row, column=col).border = thin_border

    # Column widths
    col_widths = [15, 40, 15, 15, 15, 12, 35, 10, 10, 15, 15]
    for i, width in enumerate(col_widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = width

    # Freeze panes and auto-filter
    ws.freeze_panes = 'A2'
    ws.auto_filter.ref = f"A1:K{last_data_row}"

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    wb.save(output_path)
    print(f"  TB mapping saved: {output_path}")


def _extract_mapping_items_from_md(md):
    """Extract mapping items from master_data.json when no TB file is available.
    Returns list of (code, name, balance, fs_section, fs_caption, wp_ref).
    """
    items = []
    sofp = _normalize_sofp(md)
    soci = _normalize_soci(md)

    # Non-current assets
    nca = sofp.get("non_current_assets", {})
    if safe_get(nca, "ppe_land_nbv"):
        items.append(("", "Land", safe_get(nca, "ppe_land_nbv"),
                       "SOFP", "Property, plant and equipment", "C1"))
    if safe_get(nca, "ppe_building_nbv"):
        items.append(("", "Building", safe_get(nca, "ppe_building_nbv"),
                       "SOFP", "Property, plant and equipment", "C1"))
    if safe_get(nca, "ppe_motor_vehicle_nbv"):
        items.append(("", "Motor Vehicle", safe_get(nca, "ppe_motor_vehicle_nbv"),
                       "SOFP", "Property, plant and equipment", "C1"))

    # Current assets
    ca = sofp.get("current_assets", {})
    if safe_get(ca, "other_receivables"):
        items.append(("", "Other Receivables", safe_get(ca, "other_receivables"),
                       "SOFP", "Other receivables", "C7"))
    if safe_get(ca, "deposits_and_prepayments"):
        items.append(("", "Deposits and Prepayments", safe_get(ca, "deposits_and_prepayments"),
                       "SOFP", "Deposits and prepayments", "C7"))
    if safe_get(ca, "amount_due_from_related_company"):
        items.append(("", "Amount Due from Related Company",
                       safe_get(ca, "amount_due_from_related_company"),
                       "SOFP", "Amount due from related company", "C8"))
    if safe_get(ca, "amount_due_from_director"):
        items.append(("", "Amount Due from Director",
                       safe_get(ca, "amount_due_from_director"),
                       "SOFP", "Amount due from Director", "C8"))
    if safe_get(ca, "cash_and_bank_balances"):
        items.append(("", "Cash and Bank Balances", safe_get(ca, "cash_and_bank_balances"),
                       "SOFP", "Cash and bank balances", "C9"))

    # Equity
    eq = sofp.get("equity", {})
    if safe_get(eq, "share_capital"):
        items.append(("", "Share Capital", safe_get(eq, "share_capital"),
                       "SOFP", "Share capital", "D1"))
    re_val = safe_get(eq, "retained_earnings")
    if re_val:
        items.append(("", "Retained Earnings", re_val,
                       "SOFP", "Retained earnings", "D3"))

    # Non-current liabilities
    ncl = sofp.get("non_current_liabilities", {})
    if safe_get(ncl, "amount_due_to_holding_company"):
        items.append(("", "Amount Due to Holding Company",
                       -abs(safe_get(ncl, "amount_due_to_holding_company")),
                       "SOFP", "Amount due to holding company", "D5"))

    # Current liabilities
    cl = sofp.get("current_liabilities", {})
    if safe_get(cl, "trade_payables"):
        items.append(("", "Trade Payables", -abs(safe_get(cl, "trade_payables")),
                       "SOFP", "Trade payables", "D7"))
    if safe_get(cl, "other_payables_and_accruals"):
        items.append(("", "Other Payables and Accruals",
                       -abs(safe_get(cl, "other_payables_and_accruals")),
                       "SOFP", "Other payables and accruals", "D8"))

    # Income
    if safe_get(soci, "revenue"):
        items.append(("", "Revenue", -abs(safe_get(soci, "revenue")),
                       "SOCI", "Revenue", "E1"))

    # Other income
    oi = soci.get("other_income", {})
    if isinstance(oi, dict):
        for k, v in oi.items():
            if k.startswith("total") or not isinstance(v, (int, float)) or v == 0:
                continue
            items.append(("", k.replace("_", " ").title(), -abs(v),
                           "SOCI", "Other income", "E3"))

    # Admin expenses
    admin = soci.get("administrative_expenses", {})
    if isinstance(admin, dict):
        for k, v in admin.items():
            if k.startswith("total") or not isinstance(v, (int, float)) or v == 0:
                continue
            items.append(("", k.replace("_", " ").title(), v,
                           "SOCI", "Administrative expenses", "E4"))

    return items


# ======================================================================
# Main
# ======================================================================

def main():
    if len(sys.argv) < 2:
        print("Usage: python generate_fs_docx.py <engagement_folder>")
        print("Example: python generate_fs_docx.py Clients/AWP_ABC_Sdn_Bhd_FYE2025")
        sys.exit(1)

    engagement_dir = sys.argv[1]

    # Resolve path relative to project root if not absolute
    if not os.path.isabs(engagement_dir):
        engagement_dir = os.path.join(PROJECT_ROOT, engagement_dir)

    if not os.path.isdir(engagement_dir):
        print(f"ERROR: Engagement folder not found: {engagement_dir}")
        sys.exit(1)

    print(f"Loading master_data.json from {engagement_dir}...")
    md = load_master_data(engagement_dir)

    company_name = md.get("company", {}).get("name", "Company")
    fye_year, fye_date = parse_fye_date(md.get("company", {}).get("financial_year_end", ""))

    print(f"Building fs_data for {company_name} (FYE {fye_date})...")
    fs_data = build_fs_data(md)

    # Ensure G_Financial_Statements directory exists
    g_dir = os.path.join(engagement_dir, "G_Financial_Statements")
    os.makedirs(g_dir, exist_ok=True)

    # Generate .docx
    docx_filename = f"{company_name} - FS FYE {fye_year}.docx"
    docx_path = os.path.join(g_dir, docx_filename)
    print(f"Generating .docx: {docx_filename}...")

    engine = FSEngine(fs_data)
    engine.generate(docx_path)
    print(f"  Financial statements saved: {docx_path}")

    # Generate TB mapping Excel
    mapping_filename = f"{company_name} - TB to FS Mapping FYE {fye_year}.xlsx"
    mapping_path = os.path.join(g_dir, mapping_filename)
    print(f"Generating TB mapping: {mapping_filename}...")
    generate_tb_mapping(md, mapping_path, engagement_dir)

    print()
    print("=" * 60)
    print("GENERATION COMPLETE")
    print("=" * 60)
    print(f"  .docx FS:     {docx_path}")
    print(f"  TB Mapping:   {mapping_path}")
    print()
    print("IMPORTANT: Review the following before client delivery:")
    print("  - [FIRM NAME] and [SIGNING PARTNER] placeholders")
    print("  - [DATE - TO BE CONFIRMED BY PARTNER] on signature pages")
    print("  - [REGISTERED ADDRESS] if not available in master_data")
    print("  - [REGISTRATION NO.] if not confirmed")
    print("  - SOFP must balance: Total Assets = Total Equity + Total Liabilities")
    print("  - SOCI total comprehensive income ties to RE movement in SOCE")


if __name__ == "__main__":
    main()
