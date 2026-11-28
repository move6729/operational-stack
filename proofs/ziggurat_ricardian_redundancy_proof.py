#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ziggurat_ricardian_redundancy_proof.py
Canonical Specification: SPEC-ZIGGURAT-EXTRACTION-AND-RICARDIAN-REDUNDANCY-FALLACY-v1.0
License: Unlicense

Closed-form falsification engines (pure Python 3 stdlib; exit code 0):
  (a) ricardian_comparative_advantage_engine(): 20.0x / 2.5x AI absolute
      advantage still leaves a +$180.0B (+36.0%) Pareto gain on the table under
      opportunity-cost divergence (OC_AI = 2.00 vs OC_H = 0.25).
  (b) macro_final_demand_collapse_engine(): $320.0B -> $45.0B UBI wage
      compression at c_MPC = 0.90 contracts expenditure $288.0B -> $40.5B
      (-$247.5B / -85.9375%) and realized Ziggurat revenue $180.0B -> $52.5B.
  (c) stigler_licensing_cartel_engine(): >10^26 FLOP licensing moat holds
      P_M = $20.00/M tokens over MC = $0.50/M tokens (Lerner 0.975; Harberger
      DWL $64.35B/yr) plus $42.0B FERC ratepayer cross-subsidy.
  (d) tranche_recovery(ev): parameterized Merton waterfall over the $300.0B
      Ziggurat stack at EV in {140.0, 210.0, 300.0, 450.0}.
"""

import json
import sys

TOL = 1e-9


def eq(a, b, tol=TOL):
    """Float-safe equality for locked constants."""
    return abs(a - b) <= tol


# ---------------------------------------------------------------------------
# (a) Ricardian comparative advantage vs. absolute-advantage displacement
# ---------------------------------------------------------------------------
RIC = {
    "ai_a": 20.0,  # AI Task-A capacity (units/period)
    "ai_b": 10.0,  # AI Task-B capacity (units/period)
    "h_a": 1.0,    # Human Task-A capacity (units/period)
    "h_b": 4.0,    # Human Task-B capacity (units/period)
    "p_a": 25.0,   # $B per Task-A unit
    "p_b": 45.0,   # $B per Task-B unit
}


def ricardian_comparative_advantage_engine():
    oc_ai = RIC["ai_a"] / RIC["ai_b"]   # 2.00 units of A per unit of B
    oc_h = RIC["h_a"] / RIC["h_b"]       # 0.25 units of A per unit of B
    adv_a = RIC["ai_a"] / RIC["h_a"]     # 20.0x absolute advantage (Task A)
    adv_b = RIC["ai_b"] / RIC["h_b"]     # 2.5x absolute advantage (Task B)
    # Ziggurat displacement equilibrium: AI monoculture in its dominant
    # absolute-advantage task; human comparative-advantage capacity (Task B)
    # is idled by full-stack substitution.
    y_ziggurat = RIC["ai_a"] * RIC["p_a"]
    # Ricardian equilibrium: AI specializes in A; humans specialize in B.
    y_ricardian = RIC["ai_a"] * RIC["p_a"] + RIC["h_b"] * RIC["p_b"]
    gain = y_ricardian - y_ziggurat
    gain_pct = 100.0 * gain / y_ziggurat
    assert eq(oc_ai, 2.00) and eq(oc_h, 0.25), "opportunity-cost divergence"
    assert eq(adv_a, 20.0) and eq(adv_b, 2.5), "absolute-advantage ratios"
    assert eq(y_ziggurat, 500.0) and eq(y_ricardian, 680.0), "output levels"
    assert eq(gain, 180.0) and eq(gain_pct, 36.0), "Pareto gain"
    return {
        "opportunity_cost_ai_a_per_b": oc_ai,
        "opportunity_cost_human_a_per_b": oc_h,
        "absolute_advantage_task_a_x": adv_a,
        "absolute_advantage_task_b_x": adv_b,
        "y_ziggurat_billions": y_ziggurat,
        "y_ricardian_billions": y_ricardian,
        "pareto_gain_billions": gain,
        "pareto_gain_pct": gain_pct,
    }


# ---------------------------------------------------------------------------
# (b) Macro final-demand collapse
# ---------------------------------------------------------------------------
def macro_final_demand_collapse_engine():
    W_FULL, W_UBI, MPC = 320.0, 45.0, 0.90
    c_full = MPC * W_FULL                       # 288.0
    c_ubi = MPC * W_UBI                         # 40.5
    CONSUMER_CAPTURE = 0.625                    # Ziggurat share of C (full emp.)
    ENTERPRISE_FLOOR_UBI = 27.1875              # $B enterprise/sovereign floor
    r_full = CONSUMER_CAPTURE * c_full          # 180.0
    r_ubi = CONSUMER_CAPTURE * c_ubi + ENTERPRISE_FLOOR_UBI  # 52.5
    d_c = c_ubi - c_full
    d_c_pct = 100.0 * d_c / c_full
    revenue_shortfall = r_ubi - r_full
    assert eq(c_full, 288.0) and eq(c_ubi, 40.5), "expenditure levels"
    assert eq(d_c, -247.5) and eq(d_c_pct, -85.9375), "expenditure contraction"
    assert eq(r_full, 180.0) and eq(r_ubi, 52.5), "revenue levels"
    assert eq(revenue_shortfall, -127.5), "annual revenue shortfall"
    return {
        "wage_bill_full_employment_billions": W_FULL,
        "wage_bill_ubi_billions": W_UBI,
        "marginal_propensity_to_consume": MPC,
        "consumer_expenditure_full_billions": c_full,
        "consumer_expenditure_ubi_billions": c_ubi,
        "expenditure_delta_billions": d_c,
        "expenditure_delta_pct": d_c_pct,
        "ziggurat_revenue_full_billions": r_full,
        "ziggurat_revenue_ubi_billions": r_ubi,
        "revenue_shortfall_billions": revenue_shortfall,
    }


# ---------------------------------------------------------------------------
# (c) Stigler licensing-cartel pricing
# ---------------------------------------------------------------------------
def stigler_licensing_cartel_engine():
    P_M, MC = 20.00, 0.50            # $ per M tokens
    Q_M, Q_C = 3.3, 9.9               # B M-token blocks per year
    lerner = (P_M - MC) / P_M         # 0.975
    dwl = 0.5 * (P_M - MC) * (Q_C - Q_M)      # Harberger triangle
    cartel_profit = (P_M - MC) * Q_M
    ferc_cross_subsidy = 42.0
    total_social_cost = dwl + ferc_cross_subsidy
    assert eq(lerner, 0.975), "Lerner index"
    assert eq(dwl, 64.35) and eq(cartel_profit, 64.35), "DWL / cartel profit"
    assert eq(total_social_cost, 106.35), "total social cost"
    return {
        "price_monopoly_per_m_tokens": P_M,
        "marginal_cost_per_m_tokens": MC,
        "lerner_index": lerner,
        "q_cartel_billion_blocks": Q_M,
        "q_competitive_billion_blocks": Q_C,
        "harberger_dwl_billions": dwl,
        "cartel_profit_billions": cartel_profit,
        "ferc_ratepayer_cross_subsidy_billions": ferc_cross_subsidy,
        "ferc_dockets": ["AD24-11-000", "EL25-49-000"],
        "total_social_cost_billions": total_social_cost,
    }


# ---------------------------------------------------------------------------
# (d) Merton debt waterfall over the $300.0B Ziggurat stack
# ---------------------------------------------------------------------------
TRANCHES = (
    ("T1 Senior Secured Term Loan", 175.0, 0.0950),
    ("T2 Mezzanine PIK Notes", 75.0, 0.1375),
    ("T3 Preferred Equity", 50.0, None),
    ("T4 Founder Super-Voting Common", None, None),
)
FOUNDER_STAKE_PCT = 88.0
EV_GRID = (140.0, 210.0, 300.0, 450.0)


def tranche_recovery(ev):
    """Deterministic Merton waterfall: EV -> per-tranche $ and cent-on-dollar."""
    remaining = float(ev)
    rows = []
    for name, par, coupon in TRANCHES:
        if par is None:  # residual common equity
            rows.append({
                "tranche": name, "principal": None, "coupon": None,
                "recovery_billions": max(0.0, remaining),
                "recovery_pct_of_par": None,
            })
            break
        pay = min(par, max(0.0, remaining))
        remaining -= pay
        rows.append({
            "tranche": name, "principal": par, "coupon": coupon,
            "recovery_billions": pay,
            "recovery_pct_of_par": pay / par,
        })
    return rows


def merton_ziggurat_debt_waterfall():
    table = {ev: tranche_recovery(ev) for ev in EV_GRID}
    t140, t210, t300, t450 = (table[ev] for ev in EV_GRID)
    # EV = 140.0: T1 impaired at 80 cents, everything below wiped out.
    assert eq(t140[0]["recovery_billions"], 140.0), "T1 @140"
    assert eq(t140[0]["recovery_pct_of_par"], 0.80), "T1 80 cents @140"
    assert eq(t140[1]["recovery_billions"], 0.0), "T2 wiped @140"
    # EV = 210.0: T1 par, T2 partial at 7/15 of par.
    assert eq(t210[0]["recovery_billions"], 175.0), "T1 par @210"
    assert eq(t210[1]["recovery_billions"], 35.0), "T2 partial @210"
    assert eq(t210[1]["recovery_pct_of_par"], 7.0 / 15.0), "T2 7/15 @210"
    # EV = 300.0: full stack par; common wiped out at the fulcrum.
    assert eq(t300[2]["recovery_billions"], 50.0), "T3 par @300"
    assert eq(t300[3]["recovery_billions"], 0.0), "common wiped @300"
    # EV = 450.0: residual accrues to founder super-voting common.
    assert eq(t450[3]["recovery_billions"], 150.0), "residual @450"
    founder_residual = t450[3]["recovery_billions"] * FOUNDER_STAKE_PCT / 100.0
    assert eq(founder_residual, 132.0), "founder 88.0% of residual"
    coupons = {
        "T1_annual_coupon_billions": round(175.0 * 0.0950, 6),   # 16.625
        "T2_annual_pik_billions": round(75.0 * 0.1375, 6),         # 10.3125
    }
    return {"ev_grid": {str(ev): table[ev] for ev in EV_GRID},
            "founder_residual_billions": founder_residual,
            "annual_coupons_billions": coupons}


def main():
    report = {
        "ricardian_comparative_advantage": ricardian_comparative_advantage_engine(),
        "macro_final_demand_collapse": macro_final_demand_collapse_engine(),
        "stigler_licensing_cartel": stigler_licensing_cartel_engine(),
        "merton_ziggurat_debt_waterfall": merton_ziggurat_debt_waterfall(),
    }
    print(json.dumps(report, indent=2))
    print("\nMerton Ziggurat Debt Waterfall ($300.0B stack, $B recoveries)")
    header = ("EV", "T1 Senior(175.0)", "T2 Mezz PIK(75.0)",
              "T3 Pfd(50.0)", "T4 Common(residual)")
    print("{0:>7} {1:>18} {2:>18} {3:>14} {4:>20}".format(*header))
    for ev in EV_GRID:
        rows = tranche_recovery(ev)
        cells = [ev] + [r["recovery_billions"] for r in rows]
        print("{0:>7} {1:>18} {2:>18} {3:>14} {4:>20}".format(*cells))
    return 0


if __name__ == "__main__":
    sys.exit(main())
