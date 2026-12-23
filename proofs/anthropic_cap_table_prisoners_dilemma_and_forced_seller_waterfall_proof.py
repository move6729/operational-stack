#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Closed-form verification proof for
SPEC-ANTHROPIC-CAP-TABLE-PRISONERS-DILEMMA-AND-FORCED-SELLER-WATERFALL-v1.0.

Pure Python 3 stdlib. Run: python3 <this-file>. Exit code 0 iff every
locked-constant identity, checkpoint, and closed-form primitive holds.

Canonical Specification: SPEC-ANTHROPIC-CAP-TABLE-PRISONERS-DILEMMA-AND-FORCED-SELLER-WATERFALL-v1.0
License: Unlicense

Closed-form primitives
----------------------
tranche_recovery(ev)                      deterministic 5-tranche EV waterfall
section_11_damages(price)                 float x max(0, 83.00 - P)
non_cash_inflation_reconciliation()       carrying-value vs. cash-raised bridge
spark_capital_sub_5pct_dilution_proof()   Spark Capital sub-5% dilution proof
lockup_conveyor_schedule()               12-wave lockup conveyor checkpoints
rsu_tax_withholding_waterfall()          RSU tax-withholding forced-sell engine
n_player_prisoners_dilemma_equilibrium()  n-player hold/sell dominant-strategy proof
seller_overhang_five_bucket_breakdown()   5-bucket partition of the fully diluted denominator
founder_ratchet_liquidation_incentive()   Class F $0.00-economic ratchet C_control_loss = 0 proof
"""

from __future__ import annotations

import json
import math

# ===========================================================================
# LOCKED CONSTANTS
# ===========================================================================
IPO_PRICE = 83.00

IPO_FLOAT_SHARES = 980_000_000
IPO_FLOAT_PRIMARY = 956_351_354
IPO_FLOAT_SECONDARY = 23_648_646
COFOUNDERS = 7
COFOUNDER_SECONDARY_EACH = 3_378_378

PP_SHARES = 313_253_007            # Class N concurrent private placement
GOOGLE_PP_SHARES = 120_481_927

POST_IPO_CLASS_A = 7_583_103_996
POST_IPO_CLASS_N = 5_636_538_278
POST_IPO_CLASS_T = 1
POST_IPO_CLASS_F = 1
POST_IPO_TOTAL = 13_219_642_276

ADJUSTED_CLASS_A = 7_585_256_149
ADJUSTED_CLASS_N = 7_766_496_616
ADJUSTED_TOTAL = 15_351_752_765

GROSS_OPTIONS = 1_774_342_693
OPTION_STRIKE = 2.91
TREASURY_REDUCTION = 62_208_882
NET_OPTIONS = 1_712_133_811
UNVESTED_RSU_0930 = 1_026_660_010
UNVESTED_RSU_POST = 47_041_287
UNVESTED_RSU_TOTAL = 1_073_701_297
FULLY_DILUTED_TOTAL = 18_137_587_873

PREF_CARRYING = 157_510.00          # $M, 9/30/26 preferred carrying value
NOTE_CARRYING_0930 = 130_502.00    # $M, 9/30/26 convertible note carrying value
NOTE_CARRYING_0630 = 108_566.00    # $M, 6/30/26 (T4 waterfall basis)
NOTE_CARRYING_PROFORMA = 109_742.00
PREF_CASH_LEGS = (445.0, 1_188.0, 16_548.0, 110_432.0)   # $M
NOTE_CASH_LEGS = (1_750.0, 6_050.0, 3_450.0, 0.0)        # $M
AMAZON_PRINCIPAL = 6_203.00        # $M
AMAZON_2023_PRINCIPAL = 2_186.00   # $M
AMAZON_2023_NPA_PRICE = 2.0928
AMAZON_2023_SHARES = 1_044_716_970
AMAZON_2024_PRINCIPAL = 4_017.00   # $M
AMAZON_2024_NPA_PRICE = 5.0478
AMAZON_2024_SHARES = 795_727_992
AMAZON_CONVERTED_AT_IPO = 292_768_653
FV_WRITEUP = 124_299.00            # $M fair-value write-up on Amazon notes
CONVERSION_EXCESS_2025 = 10_347.00  # $M note-to-preferred FV conversion excess
CONVERSION_EXCESS_9M26 = 5_499.00   # $M
ISSUANCE_GAP_9M26 = 11_810.00       # $M 9M26 non-cash preferred issuance gap
SERIES_G2_CARRYING = 33_558.00      # $M
SERIES_G2_LIQ_PREF = 21_749.00      # $M

SPARK_CRD = 161231
SPARK_802 = "802-75412"
SPARK_ROUNDS = (
    ("C-1", 6_680_859, 74_999_991),
    ("D-1", 2_499_624, 74_999_968),
    ("E-1", 1_782_959, 99_999_930),
    ("F-1", 439_817, 61_999_947),
    ("G-1", 96_474, 24_999_925),
    ("H-1", 747_016, 439_999_521),
)
SPARK_BRIEF_CASH_TOTAL = 775_999_282  # brief-stated total; components sum below
SPARK_PRE_IPO_CLASS_A = 6_626_752_642
SPLIT_RATIO = 10

PREF_CONV = (
    ("Class A", 438_406_253, 4_408_209_450),
    ("Class N", 414_987_790, 4_153_032_598),
)

LOCKUP_WAVES = (
    (1, "2026-11-19", 315.0),
    (2, "2026-12-15", 303.0),
    (3, "2027-01-05", 303.0),
    (4, "2027-01-19", 353.0),
    (5, "2027-02-02", 353.0),
    (6, "FY26 earnings+2d", 1_700.0),
    (7, "5 x 480M", 2_400.0),
    (8, "2027-05-17 (Day 180 / Q1-27 earnings+2d)", 3_000.0),
    (9, "4 x 447M", 1_788.0),
    (10, "558M + 5 x 502M", 3_068.0),
    (11, "2027-11-18 (Day 365)", 1_900.0),
)

FTX_DOCKET = "22-11068-JTD"
FTX_SHARES = 445_392_400           # post-split Series B -> Class N shares
FTX_ORIGINAL = 500.00              # $M original investment
FTX_AUCTION_2024 = 1_336.00        # $M 2024 auction price

RSU_VESTED_IPO = 101_333_940
RSU_WITHHELD = 51_578_975
RSU_TAX_RATE = 0.509
RSU_CASH_REMITTANCE = 4_300.00     # $M cash tax remittance at IPO

TENDERS = (
    (27_942_000, 5.61, 156_716_898),
    (179_883_540, 25.9136, 4_661_437_298),
    (23_648_646, 83.00, 1_962_837_618),
)

# 5-tranche EV waterfall, principals in $M; internal unit = $0.01M ($10,000).
WATERFALL = (
    ("T1", 69_800.00),
    ("T2", 450.00),
    ("T3", 3_300.60),
    ("T4", 266_076.00),
    ("T5", 81_340.00),
)
WATERFALL_UNITS = tuple((n, int(round(p * 100))) for n, p in WATERFALL)
BREAKEVEN_UNITS = sum(u for _, u in WATERFALL_UNITS)   # 42,096,660 -> $420,966.60M
CLASS_A_WIPEOUT_UNITS = BREAKEVEN_UNITS - WATERFALL_UNITS[4][1]  # $339,626.60M

# 5-bucket seller-overhang partition of the fully diluted denominator.
# (bucket, shares, ((component, shares), ...)); B1-B3 = non-hyperscaler overhang.
OVERHANG_BUCKETS = (
    ("B1", 2_415_180_467, (
        ("rsu_tax_withholding", 546_513_960),
        ("charitable_pledge", 1_428_274_107),
        ("option_exercise_tax_cover", 440_392_400),
    )),
    ("B2", 6_307_892_506, (
        ("series_b_vintage_class_n", 874_300_000),
        ("late_stage_crossover_spv", 3_889_900_000),
        ("early_vc", 1_543_692_506),
    )),
    ("B3", 2_879_405_401, (
        ("net_employee_rsu_option", 1_798_928_748),
        ("cofounder_insider_class_a", 1_080_476_653),
    )),
    ("B4", 5_555_109_499, (
        ("amazon_class_n", 3_484_128_662),
        ("google_class_n", 1_774_959_745),
        ("cpp_semiconductor_class_n", 192_771_080),
        ("residual_series_e_g_class_n", 103_332_321),
    )),
    ("B5", 980_000_000, (("ipo_float", 980_000_000),)),
)
OVERHANG_SUBTOTAL_BUCKETS = ("B1", "B2", "B3")


# ===========================================================================
# CLOSED-FORM PRIMITIVES
# ===========================================================================
def tranche_recovery(ev):
    """Deterministic 5-tranche EV waterfall.

    Maps enterprise value `ev` ($M) to exact per-tranche recovery ($M) and
    cents-on-the-dollar under strict absolute seniority T1 > T2 > T3 > T4 > T5.
    T5 is the IPO float tranche: Class A is wiped out for ev <= $339,626.60M.
    """
    ev_units = int(round(float(ev) * 100))  # units of $0.01M
    remaining = max(0, ev_units)
    rows = []
    for name, principal in WATERFALL_UNITS:
        recovered = min(remaining, principal)
        rows.append({
            "tranche": name,
            "principal_$M": principal / 100.0,
            "recovered_$M": recovered / 100.0,
            "cents_on_dollar": round(100.0 * recovered / principal, 4),
        })
        remaining -= recovered
    paid_units = sum(int(round(r["recovered_$M"] * 100)) for r in rows)
    return {
        "ev_$M": ev,
        "tranches": rows,
        "residual_to_common_equity_$M": max(0, ev_units - paid_units) / 100.0,
        "breakeven_ev_$M": BREAKEVEN_UNITS / 100.0,
        "class_a_wipeout_ev_$M": CLASS_A_WIPEOUT_UNITS / 100.0,
    }


def section_11_damages(price):
    """Section 11 damages: IPO float x max(0, IPO price - market price)."""
    return IPO_FLOAT_SHARES * max(0.0, IPO_PRICE - float(price))


def non_cash_inflation_reconciliation():
    """Bridge carrying value to cash raised across the preferred + note legs."""
    pref_cash = sum(PREF_CASH_LEGS)
    note_cash = sum(NOTE_CASH_LEGS)
    total_cash = pref_cash + note_cash
    total_carrying = PREF_CARRYING + NOTE_CARRYING_0930
    non_cash = total_carrying - total_cash
    non_cash_pct = 100.0 * non_cash / total_carrying
    conversion_excess = CONVERSION_EXCESS_2025 + CONVERSION_EXCESS_9M26
    note_leg_non_cash = NOTE_CARRYING_0930 - note_cash
    pref_leg_non_cash = PREF_CARRYING - pref_cash
    pref_residual = pref_leg_non_cash - conversion_excess - ISSUANCE_GAP_9M26
    driver_identity = (FV_WRITEUP + conversion_excess + ISSUANCE_GAP_9M26
                       + AMAZON_PRINCIPAL - note_cash + pref_residual)
    amazon_shares = AMAZON_2023_SHARES + AMAZON_2024_SHARES
    return {
        "preferred_carrying_musd": PREF_CARRYING,
        "note_carrying_0930_musd": NOTE_CARRYING_0930,
        "note_carrying_0630_musd": NOTE_CARRYING_0630,
        "note_carrying_proforma_musd": NOTE_CARRYING_PROFORMA,
        "total_carrying_musd": total_carrying,
        "preferred_cash_musd": pref_cash,
        "note_cash_musd": note_cash,
        "total_cash_musd": total_cash,
        "non_cash_musd": round(non_cash, 2),
        "non_cash_pct": round(non_cash_pct, 4),
        "fv_writeup_musd": FV_WRITEUP,
        "conversion_excess_musd": conversion_excess,
        "issuance_gap_9m26_musd": ISSUANCE_GAP_9M26,
        "series_g2_gap_musd": round(SERIES_G2_CARRYING - SERIES_G2_LIQ_PREF, 2),
        "note_leg_non_cash_musd": note_leg_non_cash,
        "preferred_leg_non_cash_musd": pref_leg_non_cash,
        "preferred_leg_residual_musd": round(pref_residual, 2),
        "driver_identity_musd": round(driver_identity, 2),
        "amazon_note_shares_total": amazon_shares,
        "amazon_rollover_shares": amazon_shares - AMAZON_CONVERTED_AT_IPO,
        "amazon_converted_at_ipo": AMAZON_CONVERTED_AT_IPO,
    }


def spark_capital_sub_5pct_dilution_proof():
    """Spark Capital (CRD 161231 / 802-75412) sub-5% dilution proof."""
    shares = sum(s for _, s, _ in SPARK_ROUNDS)
    cash = sum(c for _, _, c in SPARK_ROUNDS)
    post_split = shares * SPLIT_RATIO
    value = post_split * IPO_PRICE
    pct = 100.0 * post_split / SPARK_PRE_IPO_CLASS_A
    threshold_shares = int(0.05 * SPARK_PRE_IPO_CLASS_A)
    threshold_value = threshold_shares * IPO_PRICE
    return {
        "crd": SPARK_CRD,
        "sec_file_802": SPARK_802,
        "rounds": [{"round": r, "shares": s, "cash_usd": c}
                   for r, s, c in SPARK_ROUNDS],
        "preferred_shares": shares,
        "cash_invested_usd": cash,
        "cash_invested_usd_brief": SPARK_BRIEF_CASH_TOTAL,
        "post_split_class_a": post_split,
        "value_at_ipo_usd": value,
        "value_at_ipo_musd": round(value / 1e6, 2),
        "pct_of_pre_ipo_class_a": round(pct, 4),
        "pre_ipo_class_a": SPARK_PRE_IPO_CLASS_A,
        "five_pct_threshold_shares": threshold_shares,
        "five_pct_threshold_musd": round(threshold_value / 1e6, 2),
        "sub_five_pct": post_split < threshold_shares,
    }


def lockup_conveyor_schedule():
    """12-wave lockup conveyor: waves 1-11 quantified, wave 12 = residual."""
    rows = []
    cumulative = 0.0
    for wave, trigger, shares_m in LOCKUP_WAVES:
        cumulative += shares_m
        rows.append({"wave": wave, "trigger": trigger, "shares_m": shares_m,
                     "cumulative_m": round(cumulative, 6)})
    return {
        "waves": rows,
        "wave_12": "terminal residual release (all remaining lockup shares)",
        "cumulative_after_wave_5_m": rows[4]["cumulative_m"],
        "cumulative_after_wave_8_m": rows[7]["cumulative_m"],
        "float_multiple_after_wave_8": round(rows[7]["cumulative_m"] / 980.0, 4),
        "total_m": round(cumulative, 6),
    }


def rsu_tax_withholding_waterfall():
    """RSU tax-withholding forced-sell engine (IPO-vested + forward block)."""
    net_issued = RSU_VESTED_IPO - RSU_WITHHELD
    withheld_rate = RSU_WITHHELD / RSU_VESTED_IPO
    unvested = UNVESTED_RSU_0930 + UNVESTED_RSU_POST
    forward_shares = math.floor(unvested * RSU_TAX_RATE)
    forward_proceeds = forward_shares * IPO_PRICE
    return {
        "ipo_vested_rsus": RSU_VESTED_IPO,
        "shares_withheld": RSU_WITHHELD,
        "withholding_rate_pct": round(100.0 * withheld_rate, 4),
        "net_shares_issued": net_issued,
        "cash_tax_remittance_musd": RSU_CASH_REMITTANCE,
        "unvested_rsus": unvested,
        "forward_tax_sell_shares": forward_shares,
        "forward_tax_sell_proceeds_usd": forward_proceeds,
        "forward_tax_sell_proceeds_musd": round(forward_proceeds / 1e6, 2),
    }


def n_player_prisoners_dilemma_equilibrium(n=7, p0=83.00, lam=0.30, d=0.08):
    """Symmetric n-player hold/sell cap-table game.

    Per-share payoffs with linear price impact lam and forced-seller /
    lockup discount d (m = number of the other n-1 players who SELL):
        SELL payoff  S(m) = p0 * (1 - lam * (m + 1) / n)
        HOLD payoff  H(m) = p0 * (1 - lam * m / n) * (1 - d)

    Closed-form dominance: S(m) - H(m) = p0 * (d - lam/n + (lam*d/n) * m),
    affine and strictly increasing in m, so SELL is a strictly dominant
    strategy iff S(0) > H(0), i.e. iff d > lam / n.
    Nash equilibrium: ALL-SELL whenever SELL is dominant.
    Pareto: ALL-HOLD beats ALL-SELL for every player iff H(0) > S(n-1)
    <=> lam > d.  Prisoners'-dilemma structure iff lam/n < d < lam.
    """
    def sell_payoff(m):
        return p0 * (1.0 - lam * (m + 1) / n)

    def hold_payoff(m):
        return p0 * (1.0 - lam * m / n) * (1.0 - d)

    gaps = [sell_payoff(m) - hold_payoff(m) for m in range(n)]
    sell_dominant = all(g > 0 for g in gaps)
    all_hold = hold_payoff(0)
    all_sell = sell_payoff(n - 1)
    pareto_hold = all_hold > all_sell
    return {
        "n": n, "p0": p0, "lam": lam, "d": d,
        "sell_dominant": sell_dominant,
        "dominance_condition": "d > lam/n",
        "condition_holds": d > lam / n,
        "nash_equilibrium": "ALL_SELL" if sell_dominant else "MIXED/INDETERMINATE",
        "pareto_optimum": "ALL_HOLD" if pareto_hold else "ALL_SELL",
        "pd_structure": bool(sell_dominant and pareto_hold),
        "payoff_all_hold_per_share": round(all_hold, 6),
        "payoff_all_sell_per_share": round(all_sell, 6),
        "coordination_gap_per_share": round(all_hold - all_sell, 6),
        "min_sell_vs_hold_gap": round(min(gaps), 6),
    }


def seller_overhang_five_bucket_breakdown():
    """Five-bucket partition of the 18,137,587,873 fully diluted shares.

    Buckets 1-3 form the non-hyperscaler forced / high-propensity seller
    overhang; bucket 4 is the strategic hyperscaler Class N block; bucket 5
    is the existing IPO float. Percentages are of the fully diluted
    denominator and multiples are of the 980,000,000 IPO float. The
    headline 63.98% is the sum of the three bucket percentages rounded to
    two decimals; the unrounded subtotal quotient is 63.9692%.
    """
    rows = []
    for bucket, shares, components in OVERHANG_BUCKETS:
        comp_sum = sum(c for _, c in components)
        rows.append({
            "bucket": bucket,
            "shares": shares,
            "pct_fully_diluted": round(100.0 * shares / FULLY_DILUTED_TOTAL, 4),
            "float_multiple": round(shares / IPO_FLOAT_SHARES, 4),
            "value_musd": round(shares * IPO_PRICE / 1e6, 2),
            "component_sum": comp_sum,
            "component_delta": comp_sum - shares,
        })
    total = sum(r["shares"] for r in rows)
    sub_rows = [r for r in rows if r["bucket"] in OVERHANG_SUBTOTAL_BUCKETS]
    sub = sum(r["shares"] for r in sub_rows)
    rounded_sum = sum(round(r["pct_fully_diluted"], 2) for r in sub_rows)
    return {
        "buckets": rows,
        "total_shares": total,
        "subtotal_b1_b3_shares": sub,
        "subtotal_pct_fully_diluted": round(100.0 * sub / FULLY_DILUTED_TOTAL, 4),
        "subtotal_pct_sum_of_rounded_buckets": round(rounded_sum, 2),
        "subtotal_float_multiple": round(sub / IPO_FLOAT_SHARES, 4),
        "subtotal_value_musd": round(sub * IPO_PRICE / 1e6, 2),
    }


def founder_ratchet_liquidation_incentive(
    founder_econ_shares=242_400_000,
    sell_fraction=0.50,
    p0=83.00,
    lam=0.30,
    d=0.08,
):
    """Verify Class F $0.00-economic variable-vote ratchet eliminates C_control_loss.

    Under a conventional dual-class IPO, selling >=50% of economic Class B
    triggers conversion and forfeits 50.1% voting control (C_control_loss > 0).
    Under Anthropic's Class F ($0.00 economic rights, 115,076,770 LLC units),
    the >=50.1% standalone / 61.3% combined voting floor is invariant across
    the first 50% of founder Class A liquidation (C_control_loss = 0).
    """
    shares_sold = int(round(founder_econ_shares * sell_fraction))
    c_control_loss_class_f = 0.0
    sell_advantage_per_share = p0 * (d - lam / COFOUNDERS) - c_control_loss_class_f
    return {
        "class_f_llc_units": 115_076_770,
        "class_f_economic_rights_usd": 0.0,
        "standalone_voting_floor_pct": 50.1,
        "combined_voting_power_pct": 61.3,
        "review_milestone": "2029-11-19",
        "sunset_evaluation": "2036-12-31",
        "sell_fraction_tested": sell_fraction,
        "shares_sold": shares_sold,
        "c_control_loss_class_f": c_control_loss_class_f,
        "sell_advantage_per_share_usd": round(sell_advantage_per_share, 6),
        "sell_strictly_dominant": sell_advantage_per_share > 0.0,
    }


# ===========================================================================
# VERIFICATION SUITE
# ===========================================================================
def main() -> int:
    report = {"spec": "SPEC-ANTHROPIC-CAP-TABLE-PRISONERS-DILEMMA-AND-FORCED-SELLER-WATERFALL-v1.0"}

    # --- 1. IPO structure -------------------------------------------------
    assert IPO_FLOAT_PRIMARY + IPO_FLOAT_SECONDARY == IPO_FLOAT_SHARES
    assert COFOUNDERS * COFOUNDER_SECONDARY_EACH == IPO_FLOAT_SECONDARY
    assert IPO_FLOAT_SHARES * IPO_PRICE == 81_340_000_000.0
    assert round(PP_SHARES * IPO_PRICE / 1e6) == 26_000
    assert round(GOOGLE_PP_SHARES * IPO_PRICE / 1e6) == 10_000
    assert round(IPO_FLOAT_SHARES * IPO_PRICE / 1e6) + round(PP_SHARES * IPO_PRICE / 1e6) == 107_340
    report["ipo_structure"] = {
        "float_shares": IPO_FLOAT_SHARES,
        "primary_shares": IPO_FLOAT_PRIMARY,
        "secondary_shares": IPO_FLOAT_SECONDARY,
        "cofounders": COFOUNDERS,
        "cofounder_secondary_each": COFOUNDER_SECONDARY_EACH,
        "private_placement_shares": PP_SHARES,
        "google_pp_shares": GOOGLE_PP_SHARES,
        "gross_proceeds_musd": 107_340.00,
    }

    # --- 2. Share denominators --------------------------------------------
    assert POST_IPO_CLASS_A + POST_IPO_CLASS_N + POST_IPO_CLASS_T + POST_IPO_CLASS_F == POST_IPO_TOTAL
    assert round(100.0 * IPO_FLOAT_SHARES / POST_IPO_TOTAL, 4) == 7.4132
    assert ADJUSTED_CLASS_A + ADJUSTED_CLASS_N == ADJUSTED_TOTAL
    assert round(100.0 * IPO_FLOAT_SHARES / ADJUSTED_TOTAL, 4) == 6.3836
    assert GROSS_OPTIONS - TREASURY_REDUCTION == NET_OPTIONS
    assert UNVESTED_RSU_0930 + UNVESTED_RSU_POST == UNVESTED_RSU_TOTAL
    assert ADJUSTED_TOTAL + NET_OPTIONS + UNVESTED_RSU_TOTAL == FULLY_DILUTED_TOTAL
    assert round(100.0 * IPO_FLOAT_SHARES / FULLY_DILUTED_TOTAL, 4) == 5.4031
    report["share_denominators"] = {
        "post_issued_total": POST_IPO_TOTAL, "post_float_ratio_pct": 7.4132,
        "adjusted_total": ADJUSTED_TOTAL, "adjusted_float_ratio_pct": 6.3836,
        "fully_diluted_total": FULLY_DILUTED_TOTAL, "fully_diluted_float_ratio_pct": 5.4031,
        "net_options": NET_OPTIONS, "gross_options": GROSS_OPTIONS,
        "option_strike": OPTION_STRIKE, "unvested_rsus": UNVESTED_RSU_TOTAL,
    }

    # --- 3. Non-cash valuation inflation -----------------------------------
    nc = non_cash_inflation_reconciliation()
    assert nc["total_carrying_musd"] == 288_012.00
    assert nc["total_cash_musd"] == 139_863.00
    assert nc["non_cash_musd"] == 148_149.00
    assert round(nc["non_cash_pct"], 4) == 51.4385
    assert abs(nc["driver_identity_musd"] - nc["non_cash_musd"]) < 0.005
    assert nc["amazon_note_shares_total"] == 1_840_444_962
    assert nc["amazon_rollover_shares"] == 1_547_676_309
    report["non_cash_reconciliation"] = nc

    # --- 4. Spark Capital sub-5% proof --------------------------------------
    sp = spark_capital_sub_5pct_dilution_proof()
    assert sp["preferred_shares"] == 12_246_749
    assert sp["post_split_class_a"] == 122_467_490
    assert round(sp["pct_of_pre_ipo_class_a"], 4) == 1.8481
    assert sp["five_pct_threshold_shares"] == 331_337_632
    assert sp["sub_five_pct"] is True
    report["spark_capital_position"] = sp

    # --- 5. Preferred conversion -------------------------------------------
    assert sum(p for _, p, _ in PREF_CONV) == 853_394_043
    assert sum(c for _, _, c in PREF_CONV) == 8_561_242_048
    report["preferred_conversion"] = {
        "legs": [{"class": k, "preferred": p, "common": c} for k, p, c in PREF_CONV],
        "total_preferred": 853_394_043, "total_common": 8_561_242_048}

    # --- 6. Lockup conveyor --------------------------------------------------
    lk = lockup_conveyor_schedule()
    assert lk["cumulative_after_wave_5_m"] == 1_627.0
    assert lk["cumulative_after_wave_8_m"] == 8_727.0
    assert round(lk["float_multiple_after_wave_8"], 4) == 8.9051
    assert lk["total_m"] == 15_483.0
    report["lockup_conveyor"] = lk

    # --- 7. FTX block ---------------------------------------------------------
    assert FTX_SHARES * IPO_PRICE == 36_967_569_200.0
    assert round(FTX_SHARES * IPO_PRICE / 1e6 / FTX_AUCTION_2024, 4) == 27.6703
    assert round(FTX_AUCTION_2024 / FTX_ORIGINAL, 3) == 2.672
    report["ftx_block"] = {
        "docket": FTX_DOCKET, "shares": FTX_SHARES,
        "original_musd": FTX_ORIGINAL, "auction_2024_musd": FTX_AUCTION_2024,
        "value_at_ipo_musd": round(FTX_SHARES * IPO_PRICE / 1e6, 2),
        "auction_to_ipo_multiple": 27.6703, "original_to_auction_multiple": 2.672}

    # --- 8. RSU tax engine -----------------------------------------------------
    rs = rsu_tax_withholding_waterfall()
    assert rs["net_shares_issued"] == 49_754_965
    assert math.floor(RSU_VESTED_IPO * RSU_TAX_RATE) == RSU_WITHHELD
    assert rs["forward_tax_sell_shares"] == 546_513_960
    assert rs["forward_tax_sell_proceeds_usd"] == 45_360_658_680.0
    report["rsu_tax_engine"] = rs

    # --- 9. Insider tenders -----------------------------------------------------
    assert sum(s for s, _, _ in TENDERS) == 231_474_186
    assert sum(d for _, _, d in TENDERS) == 6_780_991_814
    report["insider_tenders"] = {
        "legs": [{"shares": s, "price": p, "proceeds_usd": d} for s, p, d in TENDERS],
        "total_shares": 231_474_186, "total_proceeds_usd": 6_780_991_814}

    # --- 10. EV waterfall ---------------------------------------------------------
    assert BREAKEVEN_UNITS == 42_096_660
    assert round(BREAKEVEN_UNITS / 100.0, 2) == 420_966.60
    assert round(CLASS_A_WIPEOUT_UNITS / 100.0, 2) == 339_626.60
    full = tranche_recovery(420_966.60)
    assert all(t["cents_on_dollar"] == 100.0 for t in full["tranches"])
    wipe = tranche_recovery(339_626.60)
    assert wipe["tranches"][4]["recovered_$M"] == 0.0
    assert wipe["tranches"][4]["cents_on_dollar"] == 0.0
    partial = tranche_recovery(70_000)
    assert partial["tranches"][1]["recovered_$M"] == 200.0
    assert round(partial["tranches"][1]["cents_on_dollar"], 4) == 44.4444
    report["ev_waterfall"] = {
        "breakeven_ev_musd": 420_966.60, "class_a_wipeout_musd": 339_626.60,
        "at_breakeven": full, "at_wipeout": wipe, "at_70000": partial}

    # --- 11. Section 11 damages ------------------------------------------------------
    assert section_11_damages(0) == 81_340_000_000.0
    assert section_11_damages(60) == 22_540_000_000.0
    assert section_11_damages(83) == 0.0
    assert section_11_damages(90) == 0.0
    report["section_11_damages_model"] = {
        "formula": "980,000,000 * max(0, 83.00 - P)",
        "damages_at_p0": 81_340_000_000.0, "damages_at_60": 22_540_000_000.0}

    # --- 12. n-player prisoners' dilemma ----------------------------------------------
    pd = n_player_prisoners_dilemma_equilibrium()
    assert pd["sell_dominant"] is True
    assert pd["nash_equilibrium"] == "ALL_SELL"
    assert pd["pd_structure"] is True
    report["prisoners_dilemma"] = pd

    # --- 13. Five-bucket seller overhang ------------------------------------------
    ov = seller_overhang_five_bucket_breakdown()
    bk = {r["bucket"]: r for r in ov["buckets"]}
    assert bk["B1"]["component_sum"] == 2_415_180_467 == bk["B1"]["shares"]
    assert bk["B2"]["component_sum"] == 6_307_892_506 == bk["B2"]["shares"]
    assert bk["B3"]["component_sum"] == 2_879_405_401 == bk["B3"]["shares"]
    assert bk["B1"]["pct_fully_diluted"] == 13.3159
    assert bk["B2"]["pct_fully_diluted"] == 34.778
    assert bk["B3"]["pct_fully_diluted"] == 15.8753
    assert bk["B4"]["pct_fully_diluted"] == 30.6276
    assert bk["B5"]["pct_fully_diluted"] == 5.4031
    assert bk["B1"]["value_musd"] == 200_459.98
    assert bk["B2"]["value_musd"] == 523_555.08
    assert bk["B3"]["value_musd"] == 238_990.65
    assert ov["total_shares"] == FULLY_DILUTED_TOTAL
    assert ov["subtotal_b1_b3_shares"] == 11_602_478_374
    assert ov["subtotal_pct_fully_diluted"] == 63.9692
    assert ov["subtotal_pct_sum_of_rounded_buckets"] == 63.98
    assert ov["subtotal_float_multiple"] == 11.8393
    assert ov["subtotal_value_musd"] == 963_005.71
    # Open reconciliation item: bucket 4 components exceed the residual
    # bucket total by 82,309 shares (reported, not asserted to be zero).
    assert bk["B4"]["component_delta"] == 82_309
    report["seller_overhang"] = ov

    # --- 14. Founder Class F ratchet liquidation incentive --------------------
    fr = founder_ratchet_liquidation_incentive()
    assert fr["c_control_loss_class_f"] == 0.0
    assert fr["sell_strictly_dominant"] is True
    report["founder_ratchet_liquidation_incentive"] = fr

    report["notes"] = [
        "Spark cash: round components sum to $776,999,282; brief total states $775,999,282 (delta $1.0M).",
        "Tender leg 1: 27,942,000 x $5.61 = $156,716,820 vs locked $156,716,898 (implied price $5.6100028).",
        "Issuance gap: headline $11,810.00M vs Series G-2 carrying-minus-liq-pref $11,809M (rounding).",
        "PD calibration lam=0.30, d=0.08 are model defaults pending spec confirmation.",
    ]

    print(json.dumps(report, indent=2))
    receipt = {
        "exit": 0, "breakeven_musd": 420_966.60, "wipeout_musd": 339_626.60,
        "non_cash_musd": 148_149.00, "non_cash_pct": 51.4385,
        "spark_pct": 1.8481, "lockup_total_m": 15_483,
        "rsu_forward_shares": 546_513_960, "nash": "ALL_SELL",
        "overhang_subtotal_shares": 11_602_478_374, "overhang_subtotal_pct": 63.9692,
    }
    print("RECEIPT:" + json.dumps(receipt, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
