#!/usr/bin/env python3
"""
Deterministic Verification Engine for SPEC-FRONTIER-PACING-CARTEL-v1.0.
Pure Python 3 standard library implementation verifying:
1. $28,500.0M Four-Tranche Capital Structure Waterfall & Fulcrum Recovery.
2. Spence (1973) & Stigler (1971) Regulatory Moat & Arrow (1962) / Jensen (1986) Incumbent Paralysis.
3. Open-Weight Distillation Preemption Paradox & Enterprise ARR Collapse.
4. Shannon (1948) Sybil Indistinguishability (KL Divergence) & Romer (1990) Welfare Loss Integral.
5. Combinatorial Zugzwang (Zermelo 1913) Payoff Matrix: Restatement (Third) of Torts: Products
   Liability Sections 2(b), 5; F.R.E. 801(d)(2) Party-Opponent Admission Estoppel; Boyle 487 U.S. 500
   Sovereign-Contractor Forfeiture; 8 Del. C. 362, 365 PBC Charter Bind; Japan TBA Art. 4 Immunity.
"""

from dataclasses import dataclass, asdict
import json
import math
import sys
from typing import Dict, List, Any


@dataclass(frozen=True)
class TrancheSpec:
    tranche_id: str
    name: str
    principal_usd_m: float
    seniority: int


TRANCHE_STACK: List[TrancheSpec] = [
    TrancheSpec("T1", "Senior Secured Compute & Cluster Project Finance", 12500.0, 1),
    TrancheSpec("T2", "Senior Unsecured Cloud & API Prepayment Convertibles", 8000.0, 2),
    TrancheSpec("T3", "Mezzanine Venture Debt & Secondary Liquidity Line", 2500.0, 3),
    TrancheSpec("T4", "Series E/F Preferred Equity Liquidation Preference", 5500.0, 4),
]


def tranche_recovery(ev_usd_m: float) -> Dict[str, Any]:
    """
    Maps Enterprise Value (ev_usd_m) across the $28,500.0M four-tranche stack
    under strict absolute priority.
    """
    if ev_usd_m < 0.0:
        raise ValueError("Enterprise value must be non-negative.")

    remaining_ev = float(ev_usd_m)
    total_stack = sum(t.principal_usd_m for t in TRANCHE_STACK)
    allocations: Dict[str, Dict[str, float]] = {}
    cum_threshold = 0.0

    for t in sorted(TRANCHE_STACK, key=lambda x: x.seniority):
        cum_threshold += t.principal_usd_m
        recovered = min( max(remaining_ev, 0.0), t.principal_usd_m )
        remaining_ev -= recovered
        cents_on_dollar = (recovered / t.principal_usd_m) * 100.0 if t.principal_usd_m > 0 else 0.0
        allocations[t.tranche_id] = {
            "principal_usd_m": round(t.principal_usd_m, 4),
            "recovery_usd_m": round(recovered, 4),
            "cents_on_dollar": round(cents_on_dollar, 4),
            "breakeven_ev_threshold_usd_m": round(cum_threshold, 4),
        }

    common_residual = max(remaining_ev, 0.0)
    return {
        "ev_usd_m": round(ev_usd_m, 4),
        "total_debt_and_pref_stack_usd_m": round(total_stack, 4),
        "tranches": allocations,
        "common_residual_usd_m": round(common_residual, 4),
    }


def compute_spence_stigler_moat() -> Dict[str, float]:
    """
    Computes the Spence (1973) costly-signaling tax, Stigler (1971) compliance
    asymmetry ratio, and Arrow (1962) / Jensen (1986) incumbent search monopoly baseline.
    """
    reassigned_engineers = 130.0
    cost_per_engineer_usd_m = 2.5
    direct_engineer_tax_usd_m = reassigned_engineers * cost_per_engineer_usd_m

    pretraining_delay_weeks = 6.0
    voluntary_rsi_freeze_days = 14.0
    statutory_freeze_min_days = 60.0
    statutory_freeze_max_days = 90.0
    statutory_freeze_midpoint_days = 0.5 * (statutory_freeze_min_days + statutory_freeze_max_days)

    security_issues_flagged = 18000.0
    mandatory_compliance_fixed_cost_usd_m = 450.0
    incumbent_arr_usd_m = 9000.0
    challenger_arr_usd_m = 450.0

    incumbent_unit_burden_pct = (mandatory_compliance_fixed_cost_usd_m / incumbent_arr_usd_m) * 100.0
    challenger_unit_burden_pct = (mandatory_compliance_fixed_cost_usd_m / challenger_arr_usd_m) * 100.0
    compliance_asymmetry_ratio_x = challenger_unit_burden_pct / incumbent_unit_burden_pct

    # Arrow (1962) replacement effect & Jensen (1986) agency rent baseline
    incumbent_search_rev_usd_m = 200000.0
    incumbent_search_margin = 0.60
    incumbent_search_op_inc_usd_m = incumbent_search_rev_usd_m * incumbent_search_margin
    caretaker_vp_comp_usd_m = 3.0
    monopoly_to_vp_comp_ratio_x = incumbent_search_op_inc_usd_m / caretaker_vp_comp_usd_m

    return {
        "reassigned_engineers": reassigned_engineers,
        "cost_per_engineer_usd_m": cost_per_engineer_usd_m,
        "direct_engineer_tax_usd_m": round(direct_engineer_tax_usd_m, 4),
        "pretraining_delay_weeks": pretraining_delay_weeks,
        "voluntary_rsi_freeze_days": voluntary_rsi_freeze_days,
        "statutory_freeze_min_days": statutory_freeze_min_days,
        "statutory_freeze_max_days": statutory_freeze_max_days,
        "statutory_freeze_midpoint_days": round(statutory_freeze_midpoint_days, 4),
        "security_issues_flagged": security_issues_flagged,
        "mandatory_compliance_fixed_cost_usd_m": round(mandatory_compliance_fixed_cost_usd_m, 4),
        "incumbent_arr_usd_m": round(incumbent_arr_usd_m, 4),
        "challenger_arr_usd_m": round(challenger_arr_usd_m, 4),
        "incumbent_unit_burden_pct": round(incumbent_unit_burden_pct, 4),
        "challenger_unit_burden_pct": round(challenger_unit_burden_pct, 4),
        "compliance_asymmetry_ratio_x": round(compliance_asymmetry_ratio_x, 4),
        "incumbent_search_rev_usd_m": round(incumbent_search_rev_usd_m, 4),
        "incumbent_search_margin_pct": round(incumbent_search_margin * 100.0, 4),
        "incumbent_search_op_inc_usd_m": round(incumbent_search_op_inc_usd_m, 4),
        "caretaker_vp_comp_usd_m": round(caretaker_vp_comp_usd_m, 4),
        "monopoly_to_vp_comp_ratio_x": round(monopoly_to_vp_comp_ratio_x, 4),
    }


def compute_distillation_paradox() -> Dict[str, float]:
    """
    Computes the Open-Weight Distillation Preemption Paradox where 8%-10%
    (9.0% midpoint = $810.0M) PRC API distillation revenue cannibalizes
    $8,190.0M core enterprise ARR by 75.0% ($6,142.5M destroyed).
    """
    total_arr_usd_m = 9000.0
    prc_share_min = 0.08
    prc_share_max = 0.10
    prc_share_midpoint = 0.5 * (prc_share_min + prc_share_max)

    prc_distillation_arr_usd_m = total_arr_usd_m * prc_share_midpoint
    core_enterprise_arr_usd_m = total_arr_usd_m - prc_distillation_arr_usd_m
    open_weight_capex_fraction_pct = 4.0
    enterprise_pricing_haircut = 0.75

    enterprise_arr_destroyed_usd_m = core_enterprise_arr_usd_m * enterprise_pricing_haircut
    net_expected_loss_usd_m = prc_distillation_arr_usd_m - enterprise_arr_destroyed_usd_m
    destruction_payoff_ratio = enterprise_arr_destroyed_usd_m / prc_distillation_arr_usd_m

    return {
        "total_arr_usd_m": round(total_arr_usd_m, 4),
        "prc_share_min_pct": round(prc_share_min * 100.0, 4),
        "prc_share_max_pct": round(prc_share_max * 100.0, 4),
        "prc_share_midpoint_pct": round(prc_share_midpoint * 100.0, 4),
        "prc_distillation_arr_usd_m": round(prc_distillation_arr_usd_m, 4),
        "core_enterprise_arr_usd_m": round(core_enterprise_arr_usd_m, 4),
        "open_weight_capex_fraction_pct": round(open_weight_capex_fraction_pct, 4),
        "enterprise_pricing_haircut_pct": round(enterprise_pricing_haircut * 100.0, 4),
        "enterprise_arr_destroyed_usd_m": round(enterprise_arr_destroyed_usd_m, 4),
        "net_expected_loss_usd_m": round(net_expected_loss_usd_m, 4),
        "destruction_payoff_ratio": round(destruction_payoff_ratio, 4),
    }


def compute_shannon_sybil_and_romer_loss() -> Dict[str, float]:
    """
    Computes Shannon (1948) Sybil KL-divergence indistinguishability (D_KL -> 0)
    and Romer (1990) 10-year endogenous growth cumulative welfare loss.
    """
    total_distillation_tokens_m = 10000.0
    sybil_nodes_k = 2500.0
    per_node_quota_q_k_m = total_distillation_tokens_m / sybil_nodes_k

    organic_mean_mu_m = 4.0
    organic_std_sigma_m = 2.0
    kl_divergence_nats = ((per_node_quota_q_k_m - organic_mean_mu_m) ** 2) / (2.0 * (organic_std_sigma_m ** 2))

    # Statutory freeze duty-cycle penalty
    release_cycles_per_year = 4.0
    statutory_freeze_midpoint_days = 75.0
    annual_frozen_days = release_cycles_per_year * statutory_freeze_midpoint_days
    calendar_days = 365.0
    annual_frozen_duty_cycle_pct = (annual_frozen_days / calendar_days) * 100.0

    # Romer (1990) endogenous growth integral over T = 10 years
    c_0 = 100.0
    g_0 = 0.30
    g_cartel = 0.12
    delta_g = g_0 - g_cartel
    horizon_t_years = 10.0

    w_0 = c_0 * (math.exp(g_0 * horizon_t_years) - 1.0) / g_0
    w_cartel = c_0 * (math.exp(g_cartel * horizon_t_years) - 1.0) / g_cartel
    delta_w = w_0 - w_cartel
    welfare_loss_pct_of_baseline = (delta_w / w_0) * 100.0

    return {
        "total_distillation_tokens_m": round(total_distillation_tokens_m, 4),
        "sybil_nodes_k": round(sybil_nodes_k, 4),
        "per_node_quota_q_k_m": round(per_node_quota_q_k_m, 4),
        "organic_mean_mu_m": round(organic_mean_mu_m, 4),
        "organic_std_sigma_m": round(organic_std_sigma_m, 4),
        "kl_divergence_nats": round(kl_divergence_nats, 6),
        "release_cycles_per_year": round(release_cycles_per_year, 4),
        "annual_frozen_days": round(annual_frozen_days, 4),
        "annual_frozen_duty_cycle_pct": round(annual_frozen_duty_cycle_pct, 4),
        "romer_c0_index": round(c_0, 4),
        "romer_g0_rate": round(g_0, 4),
        "romer_g_cartel_rate": round(g_cartel, 4),
        "romer_delta_g_rate": round(delta_g, 4),
        "romer_horizon_years": round(horizon_t_years, 4),
        "romer_w0_baseline": round(w_0, 4),
        "romer_w_cartel": round(w_cartel, 4),
        "romer_delta_w_loss": round(delta_w, 4),
        "romer_welfare_loss_pct": round(welfare_loss_pct_pct := welfare_loss_pct_of_baseline, 4),
    }


MOVE_A = "A_unilateral_safety_throttle"
MOVE_B = "B_unthrottled_commercial_or_sovereign_deployment"
MOVE_C = "C_horizontal_cartel_solicitation"
SIGMA_MARKET = "sigma_market_open_weight_rival_release"
SIGMA_TORT = "sigma_tort_801d2_party_opponent_claim"
SIGMA_STATE = "sigma_state_sherman_1_and_first_amendment_review"
ZUGZWANG_AUTHORITIES: List[str] = [
    "Restatement (Third) of Torts: Products Liability § 2(b) (1998)",
    "Restatement (Third) of Torts: Products Liability § 5 (1998)",
    "Federal Rule of Evidence 801(d)(2) (Opposing Party's Statement)",
    "Boyle v. United Technologies Corp., 487 U.S. 500 (1988)",
    "8 Del. C. §§ 362, 365 (Public Benefit Corporations)",    "15 U.S.C. § 1 (Sherman Act); National Society of Professional Engineers v. United States, 435 U.S. 679 (1978)",
    "Japan Telecommunications Business Act Art. 4 (Law No. 86 of 1984)",
]


def compute_zugzwang_payoff_matrix(
    punitive_damages_ratio: float = 1.0,
    sybil_interception_rate: float = 0.0,
    boyle_shield_weight: float = 0.0,
    pbc_charter_bind_weight: float = 1.0,
    restraint_validity_weight: float = 0.0,
) -> Dict[str, Any]:
    """
    Combinatorial Zugzwang (Zermelo 1913; Conway 1976) normal-form payoff verification.

    The incumbent must move (no pass: the status quo equals Move A). For each move
    a in {A, B, C} the adversary (counterparty ring) selects the worst-case response
    sigma, so v(a) = min_sigma U(a, sigma). Zugzwang <=> max_a v(a) < 0.

    Payoffs are incremental USD M/yr against the status quo and are derived from the
    locked distillation-paradox constants R_prc, R_core, and dR_destroyed:
      U(a, market) = R_prc - dR_destroyed                 (a in {A, B}: open-weight margin compression)
      U(C, market) = rho * dR_destroyed - R_prc            (rho = Sybil interception rate)
      U(B, tort)   = R_core * (1 - pbc_bind)               (8 Del. C. 365 charter bind)
                     - R_core * (1 + punitive) * max(estoppel, 1 - boyle_shield)
      U(C, state)  = -R_prc * (1 - restraint_validity)    (15 U.S.C. 1 / First Amendment invalidity)
    Moves A and C carry zero F.R.E. 801(d)(2) departure exposure (A keeps the certified
    Reasonable Alternative Design; C deploys nothing un-throttled).
    """
    distillation = compute_distillation_paradox()
    r_prc = distillation["prc_distillation_arr_usd_m"]
    r_core = distillation["core_enterprise_arr_usd_m"]
    dr_destroyed = distillation["enterprise_arr_destroyed_usd_m"]

    incumbent_estoppel_weight = 1.0
    neutral_carrier_estoppel_weight = 0.0

    # Open-weight release compresses margin whether or not the model is throttled.
    margin_compression = r_prc - dr_destroyed

    # Move B tort column: PBC charter bind zeroes bookable revenue; F.R.E. 801(d)(2)
    # estoppel (commercial channel) and Boyle forfeiture (sovereign channel) both
    # leave the full core ARR plus punitive damages unshielded.
    move_b_gross_revenue = r_core * (1.0 - pbc_charter_bind_weight)
    unshielded_multiplier = max(incumbent_estoppel_weight, 1.0 - boyle_shield_weight)
    move_b_liability = r_core * (1.0 + punitive_damages_ratio) * unshielded_multiplier
    move_b_tort = move_b_gross_revenue - move_b_liability

    # Move C: protective benefit accrues only on intercepted distillation.
    move_c_market = sybil_interception_rate * dr_destroyed - r_prc
    move_c_state = -r_prc * (1.0 - restraint_validity_weight)

    rad_departure = {MOVE_A: 0.0, MOVE_B: 1.0, MOVE_C: 0.0}
    cartel_solicitation = {MOVE_A: 0.0, MOVE_B: 0.0, MOVE_C: 1.0}
    matrix: Dict[str, Dict[str, float]] = {}
    for move in (MOVE_A, MOVE_B, MOVE_C):
        matrix[move] = {
            SIGMA_MARKET: move_c_market if cartel_solicitation[move] else margin_compression,
            SIGMA_TORT: move_b_tort if rad_departure[move] else 0.0,
            SIGMA_STATE: move_c_state if cartel_solicitation[move] else 0.0,
        }

    move_payoffs = {move: min(row.values()) for move, row in matrix.items()}
    max_payoff = max(move_payoffs.values())
    least_bad_move = max(move_payoffs, key=move_payoffs.get)
    cartel_breakeven = r_prc / dr_destroyed

    payoff_matrix_out = {
        move: {
            **{resp: round(val, 4) for resp, val in row.items()},
            "worst_case_usd_m": round(move_payoffs[move], 4),
        }
        for move, row in matrix.items()
    }
    return {
        "incumbent_player": "Anthropic PBC (CIK 0002130357)",
        "compelled_to_move": True,
        "moves": [MOVE_A, MOVE_B, MOVE_C],
        "adversary_responses": [SIGMA_MARKET, SIGMA_TORT, SIGMA_STATE],
        "payoff_matrix_usd_m": payoff_matrix_out,
        "move_payoffs_usd_m": {move: round(val, 4) for move, val in move_payoffs.items()},
        "max_payoff_usd_m": round(max_payoff, 4),
        "is_zugzwang": max_payoff < 0.0,
        "least_bad_move": least_bad_move,
        "move_b_unshielded_liability_usd_m": round(move_b_liability, 4),
        "move_b_gross_revenue_usd_m": round(move_b_gross_revenue, 4),
        "punitive_damages_ratio": punitive_damages_ratio,
        "sybil_interception_rate_pct": round(sybil_interception_rate * 100.0, 4),
        "cartel_breakeven_interception_rate_pct": round(cartel_breakeven * 100.0, 4),
        "incumbent_estoppel_weight": incumbent_estoppel_weight,
        "incumbent_estoppel_exposure_usd_m": round(incumbent_estoppel_weight * r_core, 4),
        "boyle_shield_weight": boyle_shield_weight,
        "pbc_charter_bind_weight": pbc_charter_bind_weight,
        "restraint_validity_weight": restraint_validity_weight,
        "neutral_carrier_estoppel_weight": neutral_carrier_estoppel_weight,
        "neutral_carrier_estoppel_exposure_usd_m": round(neutral_carrier_estoppel_weight * r_core, 4),
        "governing_authorities": list(ZUGZWANG_AUTHORITIES),
    }


def run_verification() -> Dict[str, Any]:
    ev_11000 = tranche_recovery(11000.0)
    ev_18500 = tranche_recovery(18500.0)
    ev_32000 = tranche_recovery(32000.0)

    # Assert Tranche Waterfall invariants
    assert math.isclose(ev_11000["total_debt_and_pref_stack_usd_m"], 28500.0, rel_tol=1e-9)
    assert math.isclose(ev_11000["tranches"]["T1"]["recovery_usd_m"], 11000.0, rel_tol=1e-9)
    assert math.isclose(ev_11000["tranches"]["T1"]["cents_on_dollar"], 88.0, rel_tol=1e-9)
    assert math.isclose(ev_11000["tranches"]["T2"]["recovery_usd_m"], 0.0, abs_tol=1e-9)
    assert math.isclose(ev_11000["tranches"]["T3"]["recovery_usd_m"], 0.0, abs_tol=1e-9)
    assert math.isclose(ev_11000["tranches"]["T4"]["recovery_usd_m"], 0.0, abs_tol=1e-9)

    assert math.isclose(ev_18500["tranches"]["T1"]["recovery_usd_m"], 12500.0, rel_tol=1e-9)
    assert math.isclose(ev_18500["tranches"]["T1"]["cents_on_dollar"], 100.0, rel_tol=1e-9)
    assert math.isclose(ev_18500["tranches"]["T2"]["recovery_usd_m"], 6000.0, rel_tol=1e-9)
    assert math.isclose(ev_18500["tranches"]["T2"]["cents_on_dollar"], 75.0, rel_tol=1e-9)
    assert math.isclose(ev_18500["tranches"]["T3"]["recovery_usd_m"], 0.0, abs_tol=1e-9)
    assert math.isclose(ev_18500["tranches"]["T4"]["recovery_usd_m"], 0.0, abs_tol=1e-9)

    assert math.isclose(ev_32000["tranches"]["T1"]["cents_on_dollar"], 100.0, rel_tol=1e-9)
    assert math.isclose(ev_32000["tranches"]["T2"]["cents_on_dollar"], 100.0, rel_tol=1e-9)
    assert math.isclose(ev_32000["tranches"]["T3"]["cents_on_dollar"], 100.0, rel_tol=1e-9)
    assert math.isclose(ev_32000["tranches"]["T4"]["cents_on_dollar"], 100.0, rel_tol=1e-9)
    assert math.isclose(ev_32000["common_residual_usd_m"], 3500.0, rel_tol=1e-9)

    moat = compute_spence_stigler_moat()
    assert math.isclose(moat["direct_engineer_tax_usd_m"], 325.0, rel_tol=1e-9)
    assert math.isclose(moat["statutory_freeze_midpoint_days"], 75.0, rel_tol=1e-9)
    assert math.isclose(moat["incumbent_unit_burden_pct"], 5.0, rel_tol=1e-9)
    assert math.isclose(moat["challenger_unit_burden_pct"], 100.0, rel_tol=1e-9)
    assert math.isclose(moat["compliance_asymmetry_ratio_x"], 20.0, rel_tol=1e-9)
    assert math.isclose(moat["incumbent_search_op_inc_usd_m"], 120000.0, rel_tol=1e-9)
    assert math.isclose(moat["monopoly_to_vp_comp_ratio_x"], 40000.0, rel_tol=1e-9)

    distillation = compute_distillation_paradox()
    assert math.isclose(distillation["prc_distillation_arr_usd_m"], 810.0, rel_tol=1e-9)
    assert math.isclose(distillation["core_enterprise_arr_usd_m"], 8190.0, rel_tol=1e-9)
    assert math.isclose(distillation["enterprise_arr_destroyed_usd_m"], 6142.5, rel_tol=1e-9)
    assert math.isclose(distillation["net_expected_loss_usd_m"], -5332.5, rel_tol=1e-9)
    assert math.isclose(distillation["destruction_payoff_ratio"], 7.5833, rel_tol=1e-4)

    shannon_romer = compute_shannon_sybil_and_romer_loss()
    assert math.isclose(shannon_romer["per_node_quota_q_k_m"], 4.0, rel_tol=1e-9)
    assert math.isclose(shannon_romer["kl_divergence_nats"], 0.0, abs_tol=1e-12)
    assert math.isclose(shannon_romer["annual_frozen_days"], 300.0, rel_tol=1e-9)
    assert math.isclose(shannon_romer["annual_frozen_duty_cycle_pct"], 82.1918, rel_tol=1e-4)
    assert math.isclose(shannon_romer["romer_w0_baseline"], 6361.8456, rel_tol=1e-4)
    assert math.isclose(shannon_romer["romer_w_cartel"], 1933.4308, rel_tol=1e-4)
    assert math.isclose(shannon_romer["romer_delta_w_loss"], 4428.4149, rel_tol=1e-4)

    zugzwang = compute_zugzwang_payoff_matrix()
    assert zugzwang["is_zugzwang"] is True
    assert zugzwang["max_payoff_usd_m"] < 0.0
    assert math.isclose(zugzwang["move_payoffs_usd_m"][MOVE_A], -5332.5, rel_tol=1e-9)
    assert math.isclose(zugzwang["move_payoffs_usd_m"][MOVE_B], -16380.0, rel_tol=1e-9)
    assert math.isclose(zugzwang["move_payoffs_usd_m"][MOVE_C], -810.0, rel_tol=1e-9)
    assert math.isclose(zugzwang["max_payoff_usd_m"], -810.0, rel_tol=1e-9)
    assert zugzwang["least_bad_move"] == MOVE_C
    assert math.isclose(zugzwang["move_payoffs_usd_m"][MOVE_A], distillation["net_expected_loss_usd_m"], rel_tol=1e-9)
    assert zugzwang["move_b_unshielded_liability_usd_m"] > distillation["core_enterprise_arr_usd_m"]
    assert math.isclose(zugzwang["move_b_unshielded_liability_usd_m"], 16380.0, rel_tol=1e-9)
    assert math.isclose(zugzwang["move_b_gross_revenue_usd_m"], 0.0, abs_tol=1e-12)
    assert math.isclose(zugzwang["sybil_interception_rate_pct"], 0.0, abs_tol=1e-12)
    assert math.isclose(zugzwang["cartel_breakeven_interception_rate_pct"], 13.1868, rel_tol=1e-4)
    assert math.isclose(zugzwang["incumbent_estoppel_exposure_usd_m"], 8190.0, rel_tol=1e-9)
    assert math.isclose(zugzwang["neutral_carrier_estoppel_exposure_usd_m"], 0.0, abs_tol=1e-12)
    for row in zugzwang["payoff_matrix_usd_m"].values():
        assert all(val < 0.0 or math.isclose(val, 0.0, abs_tol=1e-12) for val in row.values())

    # Robustness: Zugzwang holds for every single-digit punitive ratio and shield state.
    for punitive in range(10):
        for boyle_shield in (0.0, 1.0):
            for charter_bind in (0.0, 1.0):
                alt = compute_zugzwang_payoff_matrix(
                    punitive_damages_ratio=float(punitive),
                    boyle_shield_weight=boyle_shield,
                    pbc_charter_bind_weight=charter_bind,
                )
                assert alt["is_zugzwang"] is True

    # Falsification edge: Move C breaks even on the market column only at rho*.
    rho_star = distillation["prc_distillation_arr_usd_m"] / distillation["enterprise_arr_destroyed_usd_m"]
    assert math.isclose(rho_star, 12.0 / 91.0, rel_tol=1e-12)
    edge = compute_zugzwang_payoff_matrix(sybil_interception_rate=rho_star)
    assert math.isclose(edge["payoff_matrix_usd_m"][MOVE_C][SIGMA_MARKET], 0.0, abs_tol=1e-9)
    assert edge["is_zugzwang"] is True
    return {
        "spec_id": "SPEC-FRONTIER-PACING-CARTEL-v1.0",
        "status": "VERIFIED_EXIT_0",
        "capital_structure_waterfall": {
            "ev_11000_distressed": ev_11000,
            "ev_18500_commoditization": ev_18500,
            "ev_32000_regulatory_moat": ev_32000,
        },
        "spence_stigler_moat_and_arrow_jensen": moat,
        "distillation_preemption_paradox": distillation,
        "shannon_sybil_and_romer_welfare": shannon_romer,
        "zugzwang_payoff_matrix": zugzwang,
    }


if __name__ == "__main__":
    results = run_verification()
    print(json.dumps(results, indent=2))
    sys.exit(0)
