#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Thermodynamic Grid Arbitrage - deterministic stdlib verification proof.

Canonical Specification: SPEC-THERMODYNAMIC-GRID-ARBITRAGE-v1.0

Module 1: Sovereign compute production function
    C(t) = eta_Arch(t) * Fab_Silicon(t) * Power_Grid(t)
    and the China-vs-US physical grid baselines.
Module 2: Sanctions-crucible algorithmic compression (MLA KV-cache,
    MoE active-parameter sparsity) and compile-time AST synthesis vs
    runtime token burn.
Module 3: PJM capacity-market shock and the Talen/Susquehanna
    behind-the-meter nuclear co-location rejection
    (FERC Docket No. ER24-2172-000; 189 FERC 61,078).
Module 4: Parameterized tranche_recovery(ev) waterfall over the
    CoreWeave, Inc. (SEC CIK 0001769628) FY2025 Form 10-K Note 10
    debt stack under substation-energization delay.

License: Unlicense
"""

import json
import math
import sys


def close(a, b, rel_tol=1e-6, abs_tol=1e-12):
    """Fuzzy floating-point equality helper."""
    return math.isclose(a, b, rel_tol=rel_tol, abs_tol=abs_tol)


# ---------------------------------------------------------------------------
# Module 1: Sovereign Compute Production Function & Physical Baselines
# ---------------------------------------------------------------------------

def compute_output(eta_arch, fab_silicon, power_grid):
    """C(t) = eta_Arch(t) * Fab_Silicon(t) * Power_Grid(t)."""
    return eta_arch * fab_silicon * power_grid


def module_1_sovereign_grid():
    china_twh = 10000.0
    us_twh = 4200.0
    twh_ratio = china_twh / us_twh
    assert close(twh_ratio, 2.380952380952381)
    assert close(round(twh_ratio, 2), 2.38)

    # China nuclear construction program
    cn_reactors = 38
    cn_gwe = 38.0
    cn_usd_per_kw = 2750.0
    cn_build_years = 5.5
    assert cn_gwe == float(cn_reactors)

    # US baseline: Southern Company (CIK 0000092122) Plant Vogtle U3/U4
    southern_cik = "0000092122"
    vogtle_gwe = 2.234
    vogtle_cost_musd = 36800.0
    vogtle_usd_per_kw = vogtle_cost_musd * 1.0e6 / (vogtle_gwe * 1.0e6)
    vogtle_build_years = 15.0
    us_large_ap1000_under_construction = 0
    cost_multiple = vogtle_usd_per_kw / cn_usd_per_kw
    assert close(vogtle_usd_per_kw, 16472.70, rel_tol=1e-4)
    assert close(cost_multiple, 5.99, rel_tol=1e-3)
    assert us_large_ap1000_under_construction == 0

    # UHV transmission asymmetry
    cn_uhvdc, cn_uhvac = 29, 28
    cn_uhv_total = cn_uhvdc + cn_uhvac
    us_hvdc_lines = 5
    us_frozen_queue_gw = 2600.0
    assert cn_uhv_total == 57

    # Production function: equal eta/fab isolates the grid-power term.
    c_china = compute_output(1.0, 1.0, china_twh)
    c_us = compute_output(1.0, 1.0, us_twh)
    assert close(c_china / c_us, twh_ratio)

    return {
        "china_twh": china_twh,
        "us_twh": us_twh,
        "china_us_twh_ratio": twh_ratio,
        "china_nuclear_reactors_under_construction": cn_reactors,
        "china_nuclear_gwe": cn_gwe,
        "china_nuclear_usd_per_kw": cn_usd_per_kw,
        "china_nuclear_build_years": cn_build_years,
        "us_large_ap1000_under_construction": us_large_ap1000_under_construction,
        "vogtle_gwe": vogtle_gwe,
        "vogtle_cost_musd": vogtle_cost_musd,
        "vogtle_usd_per_kw": round(vogtle_usd_per_kw, 2),
        "vogtle_build_years": vogtle_build_years,
        "vogtle_cost_multiple_vs_china": round(cost_multiple, 2),
        "southern_company_cik": southern_cik,
        "china_uhv_circuits": cn_uhv_total,
        "china_uhvdc_circuits": cn_uhvdc,
        "china_uhvac_circuits": cn_uhvac,
        "us_hvdc_lines": us_hvdc_lines,
        "us_frozen_interconnection_queue_gw": us_frozen_queue_gw,
    }


# ---------------------------------------------------------------------------
# Module 2: Algorithmic Compression & Compile-Time AST Synthesis
# ---------------------------------------------------------------------------

def module_2_algorithmic_compression():
    # MLA (multi-head latent attention) KV-cache compression
    mla_kv_reduction = 0.85
    mla_compression = 1.0 / (1.0 - mla_kv_reduction)
    assert close(mla_kv_reduction, 0.85)
    assert close(mla_compression, 6.6667, rel_tol=1e-4)

    # MoE active-parameter sparsity
    moe_active_b = 37.0
    moe_total_b = 671.0
    moe_active_ratio = moe_active_b / moe_total_b
    moe_sparsity = moe_total_b / moe_active_b
    assert close(moe_active_ratio, 0.05514157973174367)
    assert close(round(moe_active_ratio * 100.0, 4), 5.5142)
    assert close(moe_sparsity, 18.1351, rel_tol=1e-4)

    # Compile-time AST synthesis vs runtime token burn (N = 1,000,000)
    n_executions = 1_000_000
    ast_energy_wh = 5.0 + n_executions * 1.0e-6
    runtime_energy_wh = n_executions * 0.50
    energy_reduction_pct = (runtime_energy_wh - ast_energy_wh) / runtime_energy_wh * 100.0
    efficiency_factor = runtime_energy_wh / ast_energy_wh
    assert close(ast_energy_wh, 6.0)
    assert close(runtime_energy_wh, 500000.0)
    assert close(runtime_energy_wh / 1000.0, 500.0)
    assert close(energy_reduction_pct, 99.9988, rel_tol=1e-4)
    assert close(efficiency_factor, 83333.3333, rel_tol=1e-4)

    return {
        "mla_kv_cache_reduction": mla_kv_reduction,
        "mla_kv_compression_factor": round(mla_compression, 4),
        "moe_active_parameters_b": moe_active_b,
        "moe_total_parameters_b": moe_total_b,
        "moe_active_ratio": moe_active_ratio,
        "moe_active_ratio_pct": round(moe_active_ratio * 100.0, 4),
        "moe_sparsity_factor": round(moe_sparsity, 4),
        "compile_time_ast_energy_wh": ast_energy_wh,
        "runtime_llm_wrapper_energy_wh": runtime_energy_wh,
        "runtime_llm_wrapper_energy_kwh": runtime_energy_wh / 1000.0,
        "energy_reduction_pct": round(energy_reduction_pct, 4),
        "efficiency_factor": round(efficiency_factor, 4),
    }


# ---------------------------------------------------------------------------
# Module 3: PJM Capacity Market Shock & FERC Co-Location Rejection
# ---------------------------------------------------------------------------

def module_3_pjm_ferc_externality():
    prior_rto_clearing = 28.92   # PJM BRA 2024/2025 RTO clearing, $/MW-day
    new_rto_clearing = 269.92    # PJM BRA 2025/2026 RTO clearing, $/MW-day
    jump = new_rto_clearing - prior_rto_clearing
    jump_pct = jump / prior_rto_clearing * 100.0
    assert close(jump, 241.00)
    assert close(jump_pct, 833.3333, rel_tol=1e-4)

    prior_bill_busd = 2.2        # $B total PJM capacity bill, prior BRA
    new_bill_busd = 14.7         # $B total PJM capacity bill, 2025/2026 BRA
    bill_jump_busd = new_bill_busd - prior_bill_busd
    assert close(bill_jump_busd, 12.5)

    dominion_clearing = 444.26   # Dominion Zone clearing, $/MW-day
    dominion_jump_pct = (dominion_clearing - prior_rto_clearing) / prior_rto_clearing * 100.0
    assert close(dominion_jump_pct, 1436.1687, rel_tol=1e-4)

    talen_susquehanna_mw = 480.0
    ferc_dockets = ["ER24-2172-000", "EL25-49-000"]
    talen_order = "189 FERC 61,078"
    assert talen_susquehanna_mw == 480.0

    return {
        "pjm_bra_2024_2025_rto_clearing_usd_per_mw_day": prior_rto_clearing,
        "pjm_bra_2025_2026_rto_clearing_usd_per_mw_day": new_rto_clearing,
        "rto_clearing_jump_usd_per_mw_day": round(jump, 2),
        "rto_clearing_jump_pct": round(jump_pct, 4),
        "total_capacity_bill_prior_busd": prior_bill_busd,
        "total_capacity_bill_new_busd": new_bill_busd,
        "total_bill_jump_busd": round(bill_jump_busd, 1),
        "dominion_zone_clearing_usd_per_mw_day": dominion_clearing,
        "dominion_zone_jump_pct_vs_prior_rto": round(dominion_jump_pct, 4),
        "talen_susquehanna_colocation_mw": talen_susquehanna_mw,
        "ferc_dockets": ferc_dockets,
        "talen_rejection_order_citation": talen_order,
    }


# ---------------------------------------------------------------------------
# Module 4: CoreWeave Debt Waterfall (FY2025 Form 10-K Note 10)
# ---------------------------------------------------------------------------

COREWEAVE_CIK = "0001769628"
TRANCHE_STACK = [
    (1, "Revolver", 1000.0),
    (2, "DDTL 1.0/2.0/2.1/3.0 + OEM Financing (pari passu pool)", 13836.0),
    (3, "Magnetar Loan", 273.0),
    (4, "2030/2031 Senior Notes (pari passu pool)", 3750.0),
    (5, "2031 Convertible Senior Notes + Convertible Promissory Notes (pari passu pool)", 2756.0),
]
TOTAL_DEBT_MUSD = sum(p for _, _, p in TRANCHE_STACK)


def tranche_recovery(ev):
    """Deterministic waterfall: map EV ($M) to cent-on-the-dollar vector."""
    remaining = float(ev)
    cents = []
    for _, _, principal in TRANCHE_STACK:
        pay = min(remaining, principal)
        cents.append(pay / principal)
        remaining -= pay
    return cents, remaining


def module_4_coreweave_waterfall():
    # Pari passu pool composition integrity
    assert close(1553.0 + 5037.0 + 2741.0 + 340.0 + 4165.0, 13836.0)
    assert close(2000.0 + 1750.0, 3750.0)
    assert close(2588.0 + 168.0, 2756.0)
    assert close(TOTAL_DEBT_MUSD, 21615.0)

    # FY2025 vs FY2024 growth rates
    prior_debt, new_debt = 8033.0, 21615.0
    debt_growth_pct = (new_debt - prior_debt) / prior_debt * 100.0
    assert close(debt_growth_pct, 169.0776, rel_tol=1e-4)
    prior_interest, new_interest = 361.0, 1229.0
    interest_growth_pct = (new_interest - prior_interest) / prior_interest * 100.0
    assert close(interest_growth_pct, 240.4432, rel_tol=1e-4)

    # 18-month GPU economic decay prior to substation energization
    decay_lambda, horizon_years = 0.35, 1.5
    decay_factor = math.exp(-decay_lambda * horizon_years)
    value_loss_pct = (1.0 - decay_factor) * 100.0
    assert close(decay_factor, 0.59155536, rel_tol=1e-5)
    assert close(value_loss_pct, 40.8445, rel_tol=1e-4)

    # Stressed EV = $11,200M
    cents_s, residual_s = tranche_recovery(11200.0)
    expected_s = [1.0, 0.737207, 0.0, 0.0, 0.0]
    for got, want in zip(cents_s, expected_s):
        assert close(got, want, rel_tol=1e-4)
    total_recovery_s = 11200.0 / TOTAL_DEBT_MUSD
    assert close(total_recovery_s, 0.518159, rel_tol=1e-4)
    assert close(residual_s, 0.0, abs_tol=1e-9)

    # Moderate EV = $16,500M
    cents_m, residual_m = tranche_recovery(16500.0)
    expected_m = [1.0, 1.0, 1.0, 0.370933, 0.0]
    for got, want in zip(cents_m, expected_m):
        assert close(got, want, rel_tol=1e-4)
    assert close(residual_m, 0.0, abs_tol=1e-9)

    # Par EV = $22,000M
    cents_p, residual_p = tranche_recovery(22000.0)
    assert all(close(c, 1.0) for c in cents_p)
    assert close(residual_p, 385.0)

    return {
        "coreweave_cik": COREWEAVE_CIK,
        "fy2024_total_debt_musd": prior_debt,
        "fy2025_total_debt_musd": new_debt,
        "debt_growth_pct": round(debt_growth_pct, 4),
        "fy2024_net_interest_expense_musd": prior_interest,
        "fy2025_net_interest_expense_musd": new_interest,
        "net_interest_growth_pct": round(interest_growth_pct, 4),
        "gpu_decay_lambda": decay_lambda,
        "gpu_decay_horizon_years": horizon_years,
        "gpu_decay_factor_18mo": round(decay_factor, 8),
        "gpu_value_loss_pct": round(value_loss_pct, 4),
        "tranches": [
            {"seniority": s, "instrument": n, "principal_musd": p}
            for s, n, p in TRANCHE_STACK
        ],
        "recovery_scenarios": [
            {
                "label": "stressed",
                "ev_musd": 11200.0,
                "cents_on_dollar": [round(c, 4) for c in cents_s],
                "total_recovery_pct": round(total_recovery_s * 100.0, 4),
                "equity_residual_musd": round(residual_s, 4),
            },
            {
                "label": "moderate",
                "ev_musd": 16500.0,
                "cents_on_dollar": [round(c, 4) for c in cents_m],
                "total_recovery_pct": round(16500.0 / TOTAL_DEBT_MUSD * 100.0, 4),
                "equity_residual_musd": round(residual_m, 4),
            },
            {
                "label": "par",
                "ev_musd": 22000.0,
                "cents_on_dollar": [round(c, 4) for c in cents_p],
                "total_recovery_pct": 100.0,
                "equity_residual_musd": round(residual_p, 4),
            },
        ],
    }


def main():
    results = {
        "module_1_sovereign_grid": module_1_sovereign_grid(),
        "module_2_algorithmic_compression": module_2_algorithmic_compression(),
        "module_3_pjm_ferc_externality": module_3_pjm_ferc_externality(),
        "module_4_coreweave_waterfall": module_4_coreweave_waterfall(),
    }
    print(json.dumps(results, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
