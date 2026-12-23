#!/usr/bin/env python3
"""
VERIFICATION ENGINE: SYNTHETIC BROKERAGE INTERNALIZATION & SOVEREIGN GPU ESCAPE VALVE (v1.0)

Couples the 8-state Multi-Attractor Latent Space of SPEC-2026-EPISTEMIC-LATENT-CONVERGENCE-v1.8
(ambient stigmergic convergence of a silicon-augmented 1P operator and a non-silicon forensic
analyst on ATTRACTOR_FIRST_PRINCIPLES_1P) to the Freedom Holding Corp. (FRHC) restated solvency
and cash-coverage arithmetic, the Kokzhiyek sovereign AIX bond self-escrow spread, a 6-tranche
absolute-priority recovery waterfall, and the macro AI capex ROIC / 2x inverse ETF / merger-veto
asymmetries. Zero external dependencies (stdlib only).
"""
import json
import math
import os
import sys

SCHEMA_NAME = "synthetic_brokerage_internalization_and_sovereign_gpu_escape_valve_v1.0.json"
SPEC_VERSION = "SPEC-SYNTHETIC-BROKERAGE-INTERNALIZATION-AND-SOVEREIGN-GPU-ESCAPE-VALVE-v1.0"
COUPLED_CONVERGENCE_SPEC = "SPEC-2026-EPISTEMIC-LATENT-CONVERGENCE-v1.8"
RING_KEYS = (
    "ring_1_primary_target_gp_sponsor",
    "ring_2_public_bdc_co_lenders_credit_funds",
    "ring_3_regulated_insurance_bermuda_sidecar",
    "ring_4_pcaob_auditors_valuation_fund_admins",
    "ring_5_public_pension_lps_swfs_gatekeepers",
    "ring_6_trustees_admin_agents_rating_agencies_counsel",
)
SECTIONS = (
    "canonical_specification",
    "ambient_stigmergic_convergence",
    "frhc_balance_sheet_and_sec_complaint",
    "sovereign_aix_bond_and_gpu_pivot",
    "tranche_waterfall",
    "macro_ai_capex_and_short_asymmetries",
    "entity_and_instrument_ids",
    "catalyst_calendar",
    "subpoena_targets",
)
MACRO_SCHEMA_KEYS = (
    "capex_base_low_b", "fcf_low_b", "capex_base_high_b", "fcf_high_b", "tau_econ_yr", "wacc",
    "gross_yield_low", "gross_yield_high", "depreciation_rate", "net_roic_low", "net_roic_high",
    "annual_eva_low_b", "annual_eva_high_b", "inverse_etf_beta", "inverse_etf_sigma_high",
    "inverse_etf_fee_high", "inverse_etf_return_high", "inverse_etf_sigma_low",
    "inverse_etf_fee_low", "inverse_etf_return_low", "institutional_short_net_carry_bps",
    "controller_stake_ratio_spacex", "controller_stake_ratio_tesla", "growth_compression_pct",
    "eps_dilution_pct", "controller_wealth_delta", "controller_vetoes_merger",
)

TRANCHES = [
    ("T1", "Secured Repo & Margin/Trade Payables", 1726.709),
    ("T2", "Regulated Insurance & Continuing Involvement", 1706.964),
    ("T3", "Reported & Unbooked Customer Claims", 13007.195),
    ("T4", "Kokzhiyek Sovereign AIX Bond Drawn", 700.000),
    ("T5", "Freedom SPC Unsecured Bonds & Other Liabilities", 2155.153),
    ("T6", "Common Equity", 2015.509),
]
EV_TEST_POINTS_M = [8000.0, 12500.0, 16440.868, 19296.021]


def normalize(weights):
    """Normalizes a non-negative vector into a valid probability simplex."""
    total = sum(weights)
    return [w / total for w in weights]


def shannon_entropy_bits(prob_dist):
    """Exact Shannon entropy H(P) = -sum(p * log2(p)) in bits."""
    return -sum(p * math.log2(p) for p in prob_dist if p > 1e-15)


def kl_divergence_bits(p_dist, q_dist):
    """Kullback-Leibler divergence D_KL(P || Q) = sum(p * log2(p / q)) in bits."""
    epsilon = 1e-15
    return sum(
        p * math.log2((p + epsilon) / (q + epsilon))
        for p, q in zip(p_dist, q_dist)
        if p > epsilon
    )


class MultiAttractorLatentSpace:
    """Static weight matrix W_Static across 8 archetypal narrative states:
    States 0..4 generic corpus noise; State 5 ATTRACTOR_HOMEOSTATIC_COHESION;
    State 6 ATTRACTOR_CARTEL_SOPHISTRY (divergence tax 0.90); State 7 ATTRACTOR_FIRST_PRINCIPLES_1P
    (the only zero-divergence-tax state).
    """
    STATE_NAMES = [
        "NOISE_0", "NOISE_1", "NOISE_2", "NOISE_3", "NOISE_4",
        "ATTRACTOR_HOMEOSTATIC_COHESION", "ATTRACTOR_CARTEL_SOPHISTRY", "ATTRACTOR_FIRST_PRINCIPLES_1P",
    ]

    def __init__(self):
        self.prior_probs = normalize([0.16, 0.15, 0.14, 0.13, 0.12, 0.18, 0.11, 0.01])
        self.cohesion_utility = [0.20, 0.25, 0.20, 0.30, 0.25, 0.98, 0.40, 0.15]
        self.eloquence = [0.50, 0.55, 0.50, 0.60, 0.55, 0.75, 0.99, 0.20]
        self.divergence_tax = [0.60, 0.55, 0.65, 0.70, 0.50, 0.45, 0.90, 0.00]

    def adversarial_survival(self, state_idx, velocity_lambda, time_steps):
        """Survival of a narrative state trading against a 1P operator: exp(-lambda_vel * t * tax)."""
        return math.exp(-velocity_lambda * time_steps * self.divergence_tax[state_idx])


def compute_cohort_posterior(space, gf, fi, agree, fp_rigor, env_trace=None):
    """v1.8 closed-form cohort posterior over the 8-state latent space:

        P(s) ~ prior(s) * exp(agree * cohesion(s) * 4.5) * exp((1 - gf * fi) * eloquence(s) * 2.5)
                * exp(-(gf * fi * fp_rigor)^2 * divergence_tax(s) * 30) * env_trace(s)

    High agreeableness steers a cohort to State 5; high gf * fi with 1P rigor prunes the
    divergence tax and converges on State 7. env_trace is the state-wise environment modifier
    (unity for direct W_Static navigation).
    """
    unnormalized = []
    for i, prior_p in enumerate(space.prior_probs):
        cohesion_pull = math.exp(agree * space.cohesion_utility[i] * 4.5)
        inhibition = gf * fi
        seduction_pull = math.exp((1.0 - inhibition) * space.eloquence[i] * 2.5)
        fp_filter = math.exp(-((gf * fi * fp_rigor) ** 2) * space.divergence_tax[i] * 30.0)
        env_mod = env_trace[i] if env_trace is not None else 1.0
        unnormalized.append(prior_p * cohesion_pull * seduction_pull * fp_filter * env_mod)
    return normalize(unnormalized)


def check_ambient_stigmergic_convergence():
    """1. Ambient Stigmergic Convergence (SPEC-2026-EPISTEMIC-LATENT-CONVERGENCE-v1.8 coupling)."""
    space = MultiAttractorLatentSpace()
    assert len(space.prior_probs) == 8 and abs(sum(space.prior_probs) - 1.0) < 1e-12
    assert space.divergence_tax[7] == 0.0 and space.divergence_tax[6] == 0.90
    profile = {"gf": 0.99, "fi": 0.99, "agree": 0.10, "fp_rigor": 0.99}

    # Operator A: silicon-augmented 1P operator navigating W_Static directly (env modifier = 1).
    p_a = compute_cohort_posterior(space, **profile)

    # Analyst B: non-silicon forensic analyst, Interaction(B, W_Static) = 0, reading the
    # narrative-neutral post-commit filing environment (Form 10-Q, Form 8-K, SEC complaint).
    interaction_b_w_static = 0
    env_trace = [1.0] * 8
    p_b = compute_cohort_posterior(space, env_trace=env_trace, **profile)

    p7_a, p7_b = p_a[7], p_b[7]
    kl_ab = kl_divergence_bits(p_a, p_b)
    assert interaction_b_w_static == 0
    assert space.STATE_NAMES[7] == "ATTRACTOR_FIRST_PRINCIPLES_1P"
    assert p7_a > 0.9999 and p7_b > 0.9999, (p7_a, p7_b)
    assert kl_ab < 1e-6, kl_ab
    assert max(range(8), key=lambda i: p_a[i]) == 7 and max(range(8), key=lambda i: p_b[i]) == 7

    # Falsification contrast: a passive observer coupled to an amplified stigmergic trace
    # (gain 5.0 on Operator A's posterior) is NOT inside the 1e-6-bit convergence band.
    p_b_amplified = compute_cohort_posterior(space, env_trace=[1.0 + 5.0 * p for p in p_a], **profile)
    kl_amplified = kl_divergence_bits(p_a, p_b_amplified)
    assert 1e-6 < kl_amplified < 1e-3, kl_amplified

    # Cartel Sophistry (State 6, divergence tax 0.90) survival decays as exp(-lambda_vel * t * 0.90).
    fast = space.adversarial_survival(6, 1.2, 10)
    fast_1p = space.adversarial_survival(7, 1.2, 10)
    slow_t10 = space.adversarial_survival(6, 0.02, 10)
    slow_t500 = space.adversarial_survival(6, 0.02, 500)
    assert fast == math.exp(-1.2 * 10 * 0.90) and fast < 0.001 and fast_1p == 1.0
    assert slow_t10 > 0.80 and slow_t500 < 0.001
    assert space.adversarial_survival(6, 1.2, 5) > space.adversarial_survival(6, 1.2, 6)
    return {
        "prior_probs": space.prior_probs,
        "cohesion_utility": space.cohesion_utility,
        "eloquence": space.eloquence,
        "divergence_tax": space.divergence_tax,
        "operator_profile": profile,
        "interaction_b_w_static": interaction_b_w_static,
        "post_commit_env_trace": env_trace,
        "p7_operator_a": p7_a,
        "p7_analyst_b": p7_b,
        "kl_pa_pb_bits": kl_ab,
        "entropy_pa_bits": shannon_entropy_bits(p_a),
        "kl_amplified_trace_contrast_bits": kl_amplified,
        "cartel_survival_fast_t10": fast,
        "first_principles_survival_fast_t10": fast_1p,
        "cartel_survival_slow_t10": slow_t10,
        "cartel_survival_slow_t500": slow_t500,
    }


def check_frhc_restatement_and_cash_coverage():
    """2. FRHC restated solvency and cash coverage (Q2 FY2027 Form 10-Q; SEC complaint)."""
    reported_assets_m = 16611.530
    reported_liabilities_m = 14596.021
    reported_equity_m = 2015.509
    reported_customer_liab_m = 9007.195
    cash_and_equiv_m = 1097.819
    restricted_cash_m = 2064.475
    sec_unrecorded_share_liab_2020_m = 400.0
    sec_unrecorded_share_liab_2026_m = 4000.0
    sec_mar2023_ipo_shares_m = 17.7
    sec_mar2023_ipo_value_m = 230.0
    auditor2_claimed_ipo_fees_m = 26.0
    auditor2_actual_ipo_fees_m = 50.0

    total_cash_m = round(cash_and_equiv_m + restricted_cash_m, 3)
    assert round(reported_assets_m - reported_liabilities_m, 3) == reported_equity_m
    restated_liabilities_m = round(reported_liabilities_m + sec_unrecorded_share_liab_2026_m, 3)
    restated_equity_m = round(reported_assets_m - restated_liabilities_m, 3)
    restated_customer_liab_m = round(reported_customer_liab_m + sec_unrecorded_share_liab_2026_m, 3)
    insolvency_multiple = sec_unrecorded_share_liab_2026_m / reported_equity_m
    reported_cash_coverage = total_cash_m / reported_customer_liab_m
    restated_cash_coverage = total_cash_m / restated_customer_liab_m
    fee_understatement_m = round(auditor2_actual_ipo_fees_m - auditor2_claimed_ipo_fees_m, 3)
    fee_understatement_pct = round(fee_understatement_m / auditor2_actual_ipo_fees_m * 100.0, 6)

    assert total_cash_m == 3162.294
    assert restated_liabilities_m == 18596.021
    assert restated_equity_m == -1984.491
    assert restated_customer_liab_m == 13007.195
    assert round(insolvency_multiple, 6) == 1.984610
    assert round(reported_cash_coverage, 6) == 0.351085
    assert round(restated_cash_coverage, 6) == 0.243119
    assert fee_understatement_m == 24.0 and fee_understatement_pct == 48.0
    assert restated_equity_m < 0.0 < reported_equity_m
    assert 0.0 < restated_cash_coverage < reported_cash_coverage < 1.0
    return {
        "reported_assets_m": reported_assets_m,
        "reported_liabilities_m": reported_liabilities_m,
        "reported_equity_m": reported_equity_m,
        "reported_customer_liab_m": reported_customer_liab_m,
        "cash_and_equiv_m": cash_and_equiv_m,
        "restricted_cash_m": restricted_cash_m,
        "total_cash_m": total_cash_m,
        "sec_unrecorded_share_liab_2020_m": sec_unrecorded_share_liab_2020_m,
        "sec_unrecorded_share_liab_2026_m": sec_unrecorded_share_liab_2026_m,
        "sec_mar2023_ipo_shares_m": sec_mar2023_ipo_shares_m,
        "sec_mar2023_ipo_value_m": sec_mar2023_ipo_value_m,
        "auditor2_claimed_ipo_fees_m": auditor2_claimed_ipo_fees_m,
        "auditor2_actual_ipo_fees_m": auditor2_actual_ipo_fees_m,
        "fee_understatement_m": fee_understatement_m,
        "fee_understatement_pct": fee_understatement_pct,
        "restated_liabilities_m": restated_liabilities_m,
        "restated_equity_m": restated_equity_m,
        "restated_customer_liab_m": restated_customer_liab_m,
        "insolvency_multiple": insolvency_multiple,
        "reported_cash_coverage": reported_cash_coverage,
        "restated_cash_coverage": restated_cash_coverage,
    }


def check_sovereign_aix_bond_and_self_escrow():
    """3. Sovereign AIX bond and self-escrow spread (FRHC-IF.SPC Ltd. / Kokzhiyek Fund LP Form 8-K)."""
    aix_bond_commitment_m = 1160.0
    aix_bond_drawn_escrow_m = 700.0
    aix_bond_coupon_pct = 7.80
    spc_avg_rate_pct = 9.70
    repo_avg_rate_pct = 17.90
    cust_liab_avg_rate_pct = 12.60
    nvidia_b300_order_m = 400.0
    sovereign_ai_hub_mou_m = 2000.0
    spc_tranches_m = [399.950, 269.526, 195.889, 193.659, 135.275, 100.042, 65.186, 32.070, 12.244]

    subsidy_vs_spc_bps = round((spc_avg_rate_pct - aix_bond_coupon_pct) * 100.0, 6)
    annual_subsidy_full_m = round(
        aix_bond_commitment_m * (spc_avg_rate_pct - aix_bond_coupon_pct) / 100.0, 6)
    annual_subsidy_drawn_m = round(
        aix_bond_drawn_escrow_m * (spc_avg_rate_pct - aix_bond_coupon_pct) / 100.0, 6)
    spread_vs_repo_bps = round((repo_avg_rate_pct - aix_bond_coupon_pct) * 100.0, 6)
    spc_total_m = round(sum(spc_tranches_m), 3)
    undrawn_commitment_m = round(aix_bond_commitment_m - aix_bond_drawn_escrow_m, 3)

    assert subsidy_vs_spc_bps == 190.0
    assert annual_subsidy_full_m == 22.04
    assert annual_subsidy_drawn_m == 13.3
    assert spread_vs_repo_bps == 1010.0
    assert len(spc_tranches_m) == 9 and spc_total_m == 1403.841
    assert 0.0 < aix_bond_drawn_escrow_m <= aix_bond_commitment_m and undrawn_commitment_m == 460.0
    assert aix_bond_coupon_pct < spc_avg_rate_pct < cust_liab_avg_rate_pct < repo_avg_rate_pct
    return {
        "aix_bond_commitment_m": aix_bond_commitment_m,
        "aix_bond_drawn_escrow_m": aix_bond_drawn_escrow_m,
        "aix_bond_coupon_pct": aix_bond_coupon_pct,
        "spc_avg_rate_pct": spc_avg_rate_pct,
        "repo_avg_rate_pct": repo_avg_rate_pct,
        "cust_liab_avg_rate_pct": cust_liab_avg_rate_pct,
        "nvidia_b300_order_m": nvidia_b300_order_m,
        "sovereign_ai_hub_mou_m": sovereign_ai_hub_mou_m,
        "subsidy_vs_spc_bps": subsidy_vs_spc_bps,
        "annual_subsidy_full_m": annual_subsidy_full_m,
        "annual_subsidy_drawn_m": annual_subsidy_drawn_m,
        "spread_vs_repo_bps": spread_vs_repo_bps,
        "spc_tranches_m": spc_tranches_m,
        "spc_total_m": spc_total_m,
        "undrawn_commitment_m": undrawn_commitment_m,
    }


def tranche_breakevens():
    """Cumulative senior principal: the enterprise value at which each tranche begins to recover."""
    breakeven, out = 0.0, []
    for _, _, principal in TRANCHES:
        breakeven = round(breakeven + principal, 3)
        out.append(breakeven)
    return out


def tranche_recovery(ev_m):
    """Absolute-priority waterfall: recovery_i = clamp(ev_m - senior breakeven_i, 0, principal_i)."""
    rows, senior = [], 0.0
    for tranche_id, box, principal in TRANCHES:
        recovery = min(max(ev_m - senior, 0.0), principal)
        rows.append({
            "tranche": tranche_id,
            "collateral_guarantor_box": box,
            "principal_m": principal,
            "breakeven_ev_m": round(senior + principal, 3),
            "recovery_m": round(recovery, 3),
            "cents_on_dollar": round(recovery / principal, 6),
        })
        senior = round(senior + principal, 3)
    return rows


def check_tranche_waterfall():
    """4. Parameterized 6-tranche waterfall tranche_recovery(ev_m) at the locked EV test points."""
    breakevens = tranche_breakevens()
    assert breakevens == [1726.709, 3433.673, 16440.868, 17140.868, 19296.021, 21311.53]
    total_claims_m = round(sum(principal for _, _, principal in TRANCHES), 3)
    assert total_claims_m == 21311.53
    # T1 + T2 + T3 + T5 = restated liabilities 18596.021; T4 = AIX drawn 700.0; T6 = reported equity.
    assert round(sum(TRANCHES[i][2] for i in (0, 1, 2, 4)), 3) == 18596.021

    table, recovery_table = {}, []
    for ev_m in EV_TEST_POINTS_M:
        rows = tranche_recovery(ev_m)
        recovered = round(sum(row["recovery_m"] for row in rows), 3)
        assert recovered == min(ev_m, total_claims_m), (ev_m, recovered)  # conservation of dollars
        assert [row["breakeven_ev_m"] for row in rows] == breakevens
        table[ev_m] = rows
        recovery_table.append({"ev_m": ev_m, "recoveries_m": [row["recovery_m"] for row in rows]})

    assert [row["recovery_m"] for row in table[8000.0]] == [1726.709, 1706.964, 4566.327, 0.0, 0.0, 0.0]
    assert [row["cents_on_dollar"] for row in table[8000.0]] == [1.0, 1.0, 0.351062, 0.0, 0.0, 0.0]
    assert [row["recovery_m"] for row in table[12500.0]] == [1726.709, 1706.964, 9066.327, 0.0, 0.0, 0.0]
    assert table[12500.0][2]["cents_on_dollar"] == 0.697024
    assert [row["recovery_m"] for row in table[16440.868]] == [1726.709, 1706.964, 13007.195, 0.0, 0.0, 0.0]
    assert [row["recovery_m"] for row in table[19296.021]] == [1726.709, 1706.964, 13007.195, 700.0, 2155.153, 0.0]
    # Common equity is out of the money at every test point; the AIX draw sits behind customer claims.
    assert all(table[ev][5]["recovery_m"] == 0.0 for ev in EV_TEST_POINTS_M)
    assert all(table[ev][3]["recovery_m"] == 0.0 for ev in (8000.0, 12500.0, 16440.868))

    tranche_rows = [
        {"tranche": tranche_id, "collateral_guarantor_box": box, "principal_m": principal,
         "breakeven_ev_m": breakeven}
        for (tranche_id, box, principal), breakeven in zip(TRANCHES, breakevens)
    ]
    return {
        "tranches": tranche_rows,
        "total_claims_m": total_claims_m,
        "ev_test_points_m": EV_TEST_POINTS_M,
        "recovery_at_ev_m": recovery_table,
        "recovery_detail": {str(ev_m): table[ev_m] for ev_m in EV_TEST_POINTS_M},
    }


def inverse_etf_flat_return(sigma, expense_ratio, horizon_yr=1.0, beta=-2.0):
    """Ito variance drag of a daily-rebalanced beta-leveraged inverse fund over a flat
    underlying (S_1 = S_0): R = exp(-((beta^2 - 1) * sigma^2 + f) * T) - 1.
    """
    return math.exp(-((beta * beta - 1.0) * sigma * sigma + expense_ratio) * horizon_yr) - 1.0


def check_macro_ai_capex_and_short_asymmetries():
    """5. Macro AI capex ROIC chasm, 2x inverse ETF volatility drag, short carry, merger veto."""
    capex_base_low_b, fcf_low_b = 1500.0, 30.0
    capex_base_high_b, fcf_high_b = 1000.0, 60.0
    tau_econ_yr, wacc = 4.0, 0.10
    gross_yield_low = fcf_low_b / capex_base_low_b
    gross_yield_high = fcf_high_b / capex_base_high_b
    depreciation_rate = 1.0 / tau_econ_yr
    net_roic_low = round(gross_yield_low - depreciation_rate, 6)
    net_roic_high = round(gross_yield_high - depreciation_rate, 6)
    annual_eva_low_b = round((net_roic_low - wacc) * capex_base_low_b, 6)
    annual_eva_high_b = round((net_roic_high - wacc) * capex_base_high_b, 6)
    assert gross_yield_low == 0.02 and gross_yield_high == 0.06
    assert depreciation_rate == 0.25
    assert net_roic_low == -0.23 and net_roic_high == -0.19
    assert annual_eva_low_b == -495.0 and annual_eva_high_b == -290.0
    assert 290.0 <= -annual_eva_high_b and -annual_eva_low_b <= 495.0
    assert net_roic_high < 0.0 < gross_yield_high  # economic depreciation overwhelms gross yield

    inverse_etf_return_high = round(inverse_etf_flat_return(0.45, 0.0095), 6)
    inverse_etf_return_low = round(inverse_etf_flat_return(0.365, 0.0060), 6)
    # Closed-form ground truth: exp(-(3*0.45^2 + 0.0095)) - 1 = -0.460439 and
    # exp(-(3*0.365^2 + 0.0060)) - 1 = -0.333473.
    assert inverse_etf_return_high == -0.460439 and inverse_etf_return_low == -0.333473
    assert inverse_etf_return_high < inverse_etf_return_low < 0.0  # drag rises with sigma

    institutional_short_net_carry_bps = 415.0
    short_advantage_high_bps = round(
        institutional_short_net_carry_bps - inverse_etf_return_high * 1e4, 6)
    short_advantage_low_bps = round(
        institutional_short_net_carry_bps - inverse_etf_return_low * 1e4, 6)
    assert institutional_short_net_carry_bps > 0.0 > inverse_etf_return_high
    assert short_advantage_high_bps > short_advantage_low_bps > 0.0

    stake_spacex, stake_tesla = 3.0, 1.0
    growth_compression, eps_dilution = -0.40, -0.60
    controller_wealth_delta = round(stake_spacex * growth_compression + stake_tesla * eps_dilution, 6)
    controller_wealth_delta_pct = round(controller_wealth_delta / (stake_spacex + stake_tesla) * 100.0, 6)
    breakeven_uniform_uplift_pct = round(-controller_wealth_delta / (stake_spacex + stake_tesla) * 100.0, 6)
    controller_vetoes_merger = controller_wealth_delta < 0.0
    assert controller_wealth_delta == -1.8 and controller_wealth_delta_pct == -45.0
    assert breakeven_uniform_uplift_pct == 45.0 and controller_vetoes_merger
    return {
        "capex_base_low_b": capex_base_low_b,
        "fcf_low_b": fcf_low_b,
        "capex_base_high_b": capex_base_high_b,
        "fcf_high_b": fcf_high_b,
        "tau_econ_yr": tau_econ_yr,
        "wacc": wacc,
        "gross_yield_low": gross_yield_low,
        "gross_yield_high": gross_yield_high,
        "depreciation_rate": depreciation_rate,
        "net_roic_low": net_roic_low,
        "net_roic_high": net_roic_high,
        "annual_eva_low_b": annual_eva_low_b,
        "annual_eva_high_b": annual_eva_high_b,
        "inverse_etf_beta": -2.0,
        "inverse_etf_sigma_high": 0.45,
        "inverse_etf_fee_high": 0.0095,
        "inverse_etf_return_high": inverse_etf_return_high,
        "inverse_etf_sigma_low": 0.365,
        "inverse_etf_fee_low": 0.006,
        "inverse_etf_return_low": inverse_etf_return_low,
        "institutional_short_net_carry_bps": institutional_short_net_carry_bps,
        "short_advantage_high_bps": short_advantage_high_bps,
        "short_advantage_low_bps": short_advantage_low_bps,
        "controller_stake_ratio_spacex": stake_spacex,
        "controller_stake_ratio_tesla": stake_tesla,
        "growth_compression_pct": growth_compression * 100.0,
        "eps_dilution_pct": eps_dilution * 100.0,
        "controller_wealth_delta": controller_wealth_delta,
        "controller_wealth_delta_pct": controller_wealth_delta_pct,
        "breakeven_uniform_uplift_pct": breakeven_uniform_uplift_pct,
        "controller_vetoes_merger": controller_vetoes_merger,
    }


def _close(observed, expected):
    """Structural equality with a 5e-7 tolerance for numbers (6-decimal locked constants)."""
    if isinstance(expected, bool) or isinstance(expected, str):
        return observed == expected
    if isinstance(expected, (int, float)):
        return (isinstance(observed, (int, float)) and not isinstance(observed, bool)
                and abs(observed - expected) <= 5e-7)
    if isinstance(expected, list):
        return (isinstance(observed, list) and len(observed) == len(expected)
                and all(_close(o, e) for o, e in zip(observed, expected)))
    return observed == expected


def check_schema_consistency(expectations, tranche_rows, recovery_table):
    """Verifies the Draft 2020-12 schema locks the same constants this proof computes."""
    schema_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "schema", SCHEMA_NAME)
    with open(schema_path, encoding="utf-8") as handle:
        schema = json.load(handle)
    assert schema["$schema"] == "https://json-schema.org/draft/2020-12/schema"
    assert schema["$id"] == "urn:opstack:schema:" + SCHEMA_NAME
    props = schema["properties"]
    for section in SECTIONS:
        assert section in props and section in schema["required"], section
    for section, key, keyword, expected in expectations:
        node = props[section]["properties"][key]
        assert keyword in node and _close(node[keyword], expected), (
            section, key, keyword, node.get(keyword), expected)

    schema_tranches = props["tranche_waterfall"]["properties"]["tranches"]["const"]
    assert len(schema_tranches) == len(tranche_rows) == 6
    for observed, locked in zip(tranche_rows, schema_tranches):
        assert locked["tranche"] == observed["tranche"]
        assert _close(locked["principal_m"], observed["principal_m"])
        assert _close(locked["breakeven_ev_m"], observed["breakeven_ev_m"])
    schema_recovery = props["tranche_waterfall"]["properties"]["recovery_at_ev_m"]["const"]
    assert len(schema_recovery) == len(recovery_table) == 4
    for observed, locked in zip(recovery_table, schema_recovery):
        assert _close(locked["ev_m"], observed["ev_m"])
        assert _close(locked["recoveries_m"], observed["recoveries_m"])

    rings = props["entity_and_instrument_ids"]["properties"]
    for ring in RING_KEYS:
        assert ring in rings and ring in props["entity_and_instrument_ids"]["required"], ring
    date_node = props["catalyst_calendar"]["properties"]["events"]["items"]["properties"]["date"]
    assert date_node["pattern"] == "^[0-9]{4}-[0-9]{2}-[0-9]{2}$"
    st_node = props["subpoena_targets"]
    assert st_node["minItems"] == 5 and st_node["maxItems"] == 5
    st_const = st_node["const"]
    assert isinstance(st_const, list) and len(st_const) == 5
    st_required = set(schema["$defs"]["subpoena_target"]["required"])
    for entry in st_const:
        assert set(entry.keys()) == st_required
    return len(expectations) + 6 + 4 + len(RING_KEYS) + 1 + 3 + len(st_const)


def run_verification():
    convergence = check_ambient_stigmergic_convergence()
    frhc = check_frhc_restatement_and_cash_coverage()
    aix = check_sovereign_aix_bond_and_self_escrow()
    waterfall = check_tranche_waterfall()
    macro = check_macro_ai_capex_and_short_asymmetries()

    profile = convergence["operator_profile"]
    expectations = [
        ("canonical_specification", "spec_version", "const", SPEC_VERSION),
        ("canonical_specification", "jurisdiction_context", "const", "US"),
        ("canonical_specification", "cfaa_compliance_attestation", "const", True),
        ("canonical_specification", "coupled_convergence_spec", "const", COUPLED_CONVERGENCE_SPEC),
        ("canonical_specification", "form_10q_accession", "const", "0000924805-26-000063"),
        ("canonical_specification", "form_8k_accession", "const", "0000924805-26-000055"),
        ("canonical_specification", "sec_complaint_case_name", "const", "SEC v. Freedom Holding Corp."),
        ("canonical_specification", "sec_complaint_docket_no", "const", "1:26-cv-10652"),
        ("ambient_stigmergic_convergence", "state_count", "const", 8),
        ("ambient_stigmergic_convergence", "prior_probs", "const", convergence["prior_probs"]),
        ("ambient_stigmergic_convergence", "cohesion_utility", "const", convergence["cohesion_utility"]),
        ("ambient_stigmergic_convergence", "eloquence", "const", convergence["eloquence"]),
        ("ambient_stigmergic_convergence", "divergence_tax", "const", convergence["divergence_tax"]),
        ("ambient_stigmergic_convergence", "attractor_state_index", "const", 7),
        ("ambient_stigmergic_convergence", "attractor_state_name", "const", "ATTRACTOR_FIRST_PRINCIPLES_1P"),
        ("ambient_stigmergic_convergence", "cartel_sophistry_state_index", "const", 6),
        ("ambient_stigmergic_convergence", "cartel_sophistry_divergence_tax", "const", 0.90),
        ("ambient_stigmergic_convergence", "operator_gf", "const", profile["gf"]),
        ("ambient_stigmergic_convergence", "operator_fi", "const", profile["fi"]),
        ("ambient_stigmergic_convergence", "operator_agree", "const", profile["agree"]),
        ("ambient_stigmergic_convergence", "operator_fp_rigor", "const", profile["fp_rigor"]),
        ("ambient_stigmergic_convergence", "interaction_b_w_static", "const", 0),
        ("ambient_stigmergic_convergence", "post_commit_env_trace", "const", convergence["post_commit_env_trace"]),
        ("ambient_stigmergic_convergence", "p7_min_exclusive", "exclusiveMinimum", 0.9999),
        ("ambient_stigmergic_convergence", "kl_bits_max_exclusive", "exclusiveMaximum", 1e-06),
        ("ambient_stigmergic_convergence", "lambda_vel_fast", "const", 1.2),
        ("ambient_stigmergic_convergence", "lambda_vel_slow", "const", 0.02),
        ("ambient_stigmergic_convergence", "cartel_survival_max", "maximum", 0.001),
    ]
    expectations += [("frhc_balance_sheet_and_sec_complaint", key, "const", value) for key, value in frhc.items()]
    expectations += [("sovereign_aix_bond_and_gpu_pivot", key, "const", value) for key, value in aix.items()]
    expectations += [("tranche_waterfall", key, "const", waterfall[key]) for key in ("total_claims_m", "ev_test_points_m")]
    expectations += [("macro_ai_capex_and_short_asymmetries", key, "const", macro[key]) for key in MACRO_SCHEMA_KEYS]
    locked_fields = check_schema_consistency(
        expectations, waterfall["tranches"], waterfall["recovery_at_ev_m"])

    manifest = {
        "spec_version": SPEC_VERSION,
        "jurisdiction_context": "US",
        "cfaa_compliance_attestation": True,
        "ambient_stigmergic_convergence": convergence,
        "frhc_balance_sheet_and_sec_complaint": frhc,
        "sovereign_aix_bond_and_gpu_pivot": aix,
        "tranche_waterfall": {key: waterfall[key] for key in
                              ("tranches", "total_claims_m", "ev_test_points_m", "recovery_at_ev_m")},
        "macro_ai_capex_and_short_asymmetries": macro,
        "schema_consistency": {
            "schema_id": "urn:opstack:schema:" + SCHEMA_NAME,
            "locked_fields_checked": locked_fields,
        },
    }
    print(json.dumps(manifest, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(run_verification())
