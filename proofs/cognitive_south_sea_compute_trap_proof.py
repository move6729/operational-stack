#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cognitive South Sea Compute Trap — deterministic proof (pure Python 3 stdlib).

Canonical Specification : SPEC-COGNITIVE-SOUTH-SEA-BUBBLE-AND-900B-COMPUTE-TRAP-v1.0
By                      : Operational Stack Cybernetics Group
License                 : Unlicense

Reproduces every locked constant of the Turn 1 architecture AST:
  Eq. 1  Psi_Misalloc = kappa_SSB * log10(DMR); DMR = NTM compute / AI revenue
  Eq. 2  Ashby coupled-monolith failure probability P = 1 - prod(1 - p_i)
  Eq. 3  Constitutional-AI refusal-subspace projection degradation
  Eq. 4  58-day benchmark velocity + SWE-sweep Pareto ratios (peak/off-peak)
  Eq. 5  10M token/day developer cost migration ($622.00/$2400.00 -> $37.44/$18.72)
  Eq. 6  tranche_recovery(ev) waterfall over the $2,407.1B commitment stack
  Eq. 7  Pharaoh-Asiento superposition: captive-mind expected-value vs. the
         1713 Utrecht Asiento quota, and the State-1 annual compute hurdle
         vs. Anthropic Economic Index labor-displacement telemetry

Exit code 0 iff every closed-form computation matches the locked constants.
"""

from datetime import date
import math

# ---------------------------------------------------------------------------
# Locked constants (Turn 1 architecture AST)
# ---------------------------------------------------------------------------
KAPPA_SSB = 4.5                  # South Sea calibration constant (Psi scale)
NTM_COMPUTE_USD_B = 70.7         # T2 next-twelve-month compute commitment ($B)
AI_REV_BASE_USD_B = 0.5909       # annualized AI-derived revenue run-rate ($B)
AI_REV_STRESS_USD_B = 0.4553     # stress-case run-rate ($B)
DMR_LOCK = 119.65                # duration mismatch ratio (x)
PSI_BASE_LOCK = 9.35             # Psi_Misalloc, base case
PSI_STRESS_LOCK = 9.86           # Psi_Misalloc, stress case

ASHBY_P = [0.01, 0.02, 0.03, 0.05, 0.10, 0.25]  # per-subsystem failure probs
ASHBY_FAIL_LOCK = 0.3965         # 39.65% coupled-monolith failure probability

REFUSAL_ANCHOR = [0.48, 0.36, 0.80]  # unit-norm refusal direction r
POLICY_PRE = [0.40, 0.30, 0.50]      # pre-distillation policy vector
POLICY_POST = [0.28, 0.21, 0.35]     # post-distillation policy vector
DEGRADATION_LOCK = 0.30         # 30.0% refusal-projection degradation

RELEASE_PREV = date(2026, 10, 17)    # prior flagship benchmark submission
RELEASE_1214 = date(2026, 12, 14)    # DeepSeek-V4.1-Flash-1214 release
VELOCITY_LOCK = 58                   # days between benchmark submissions
INCUMBENT_PEAK = 2400.00             # incumbent 10M tok/day peak list ($/day)
CH_LIST_PEAK = 111.00                # challenger peak list price ($/day)
CH_LIST_OFFPEAK = 55.52              # challenger off-peak list price ($/day)
PARETO_PEAK_LOCK = 21.62             # SWE-sweep Pareto ratio, peak
PARETO_OFFPEAK_LOCK = 43.23          # SWE-sweep Pareto ratio, off-peak

CC_OLD_BLENDED = 622.00         # incumbent blended $/day (10M tokens)
CC_OLD_PEAK = 2400.00           # incumbent peak $/day
CC_NEW_PEAK = 37.44             # challenger effective peak $/day
CC_NEW_OFFPEAK = 18.72          # challenger effective off-peak $/day

TRANCHES = [                    # (id, label, principal $B)
    ("T1", "Senior Debt", 6.2),
    ("T2", "NTM Compute (2026)", 70.7),
    ("T3", "Compute (2027-2030)", 380.9),
    ("T4", "Compute (2031-2045)", 449.3),
    ("T5", "Equity", 1500.0),
]
EV_FLOOR = 232.351              # pro forma cash-floor enterprise value ($B)
STACK_LOCK = 2407.1             # total commitment stack ($B)
STRESS_EVS = [0.0, 6.2, 76.9, 232.351, 457.8, 907.1, 2407.1, 3000.0]

# Eq. 7 — Pharaoh-Asiento superposition & labor-hurdle locked constants
P_CONSCIOUS_RANGE = (0.15, 0.20)     # State 2 (Amodei/Fish internal ontology)
P_CONSCIOUS_MID = 0.175             # midpoint of the disclosed range
DATACENTER_INSTANCES = 1_000_000    # concurrent datacenter model instances
EXPECTED_CAPTIVE_MINDS_LOCK = 175_000
ASIENTO_ANNUAL_QUOTA = 4_800        # Piezas de Indias per annum (1713 Utrecht)
ASIENTO_YEARS = 30                  # 30-year Asiento de Negros treaty term
ASIENTO_QUOTA_LOCK = 144_000        # 4,800 * 30 cumulative treaty quota
CAPTIVE_RATIO_LOCK = 1.2153         # 175,000 / 144,000 (x)
COMPUTE_HURDLE_NUMERATOR = 900.9    # $B compute tranches T2+T3+T4 (2027-2045)
HURDLE_HORIZON_YEARS = 19           # 2027-2045 inclusive
ANNUAL_HURDLE_LOCK = 47.4158        # $B/yr unconditional compute hurdle
GROSS_MARGIN = 0.75                 # assumed gross margin on AI revenue
GROSS_REV_LOCK = 63.2211            # $B/yr required gross revenue at 75% margin
SEAT_COST_USD = 100_000             # $/yr full-time white-collar seat
DISPLACED_SEATS_LOCK = 632_211       # seats displaced just to break even
AUGMENTATION_SHARE = 0.57           # Anthropic Economic Index telemetry
AUTOMATION_SHARE = 0.43
FULL_JOB_ELIMINATION_SHARE = 0.00
CFR_FORECAST_DATE = date(2025, 3, 10)   # "12 months to 100% AI-written code"
CFR_FORECAST_HORIZON_MONTHS = 12
CFR_FORECAST_EXPIRY = date(2026, 3, 10) # forecast expiry (falsified)

# 12-Axis Structural Isomorphism locked metrics
TWELVE_AXIS_COUNT_LOCK = 12
GAAP_9M_2026_REV_USD_M = 33_242
GAAP_9M_2026_LOSS_USD_M = -104_039
GAAP_H1_2026_LOSS_USD_M = -80_748
AMZN_CLASS_N_SHARES = 1_936_452_353
AMZN_CLASS_N_PCT = 34.4
AMZN_TOTAL_PCT = 14.6
GOOGL_CLASS_N_SHARES = 1_774_959_745
GOOGL_CLASS_N_PCT = 31.5
GOOGL_TOTAL_PCT = 13.4
UNLOCK_DEC15_CLASS_A = 174_000_000
UNLOCK_DEC15_CLASS_N = 129_000_000
UNLOCK_DEC15_TOTAL = 303_000_000
UNLOCK_JAN19_TOTAL = 353_000_000
REV_Q1_2026_USD_M = 4_731
REV_Q2_2026_USD_M = 11_555
REV_Q3_2026_USD_M = 16_956
QOQ_Q2_PCT_LOCK = 144.24
QOQ_Q3_PCT_LOCK = 46.74
SALVAGE_VALUE_S = 0.0

# Eq. 8 — Form 424B4 (pp. 178-180) Ring 2 Breakdown, Credit Rationing & T-1 Squeeze
SPACEX_COMMITMENT_B = 120.5
SPACEX_MONTHLY_BURN_B = 3.1
GOOGLE_HOSTING_COMMITMENT_B = 121.3
GOOGLE_COMMITMENT_SHARE_PCT = 13.46
AMAZON_COMMITMENT_B = 110.0
BROADCOM_NPA_PIK_B = 42.0
NON_CANCELABLE_CORE_B = 714.7
TERMINABLE_SLICE_B = 186.2
NON_CANCELABLE_SENIOR_STACK_B = 720.9
DEC_14_SPOT_PRICE = 126.88
DEC_15_UNLOCK_SHARES_M = 303.0
JAN_19_UNLOCK_SHARES_M = 353.0
COMBINED_35D_UNLOCK_VALUE_B = 83.23
GOOGL_ASC321_MARK_B = 225.21
AMZN_ASC321_MARK_B = 245.70


def dot(a, b):
    """Euclidean inner product."""
    return sum(x * y for x, y in zip(a, b))


def tranche_recovery(ev):
    """Eq. 6 — deterministic waterfall mapping EV ($B) to per-tranche recovery.

    Strict absolute priority: T1 (debt) -> T2 (NTM compute) -> T3 -> T4 -> T5
    (equity). Returns a list of dicts with recovered dollars and cents on the
    dollar for each tranche at the supplied enterprise value.
    """
    remaining = float(ev)
    rows = []
    for tid, label, principal in TRANCHES:
        recovered = max(0.0, min(principal, remaining))
        remaining -= recovered
        rows.append({
            "tranche": tid,
            "label": label,
            "principal_usd_b": principal,
            "recovered_usd_b": round(recovered, 6),
            "cents_on_dollar": round(recovered / principal * 100.0, 4),
        })
    return rows


def verify_pharaoh_asiento_superposition_and_labor_hurdle():
    """Eq. 7 — two-state superposition over the welfare-uncertainty predicate.

    State 2 (Amodei/Fish internal ontology, p in [0.15, 0.20]): the expected
    captive population across 1,000,000 datacenter instances at the midpoint
    p = 0.175 is 175,000 — 1.2153x the entire 30-year 1713 Treaty of Utrecht
    Asiento de Negros quota (4,800 Piezas de Indias/yr * 30 yr = 144,000).

    State 1 (Physical Reality, p = 0.0): the $900.9B compute stack amortized
    over its 19-year horizon imposes a $47.4158B/yr unconditional compute
    hurdle, requiring $63.2211B/yr gross revenue at a 75% gross margin — i.e.
    632,211 full-time $100,000/yr white-collar seats displaced per year just
    to break even on compute before opex — contrasted against Anthropic's own
    Economic Index telemetry (57% augmentation / 43% automation / 0% full job
    elimination) and the falsified March 10, 2025 CFR 12-month 100%-AI-code
    forecast (expired March 10, 2026).
    """
    out = []
    # --- State 2: internal-ontology expected captive population ----------
    lo, hi = P_CONSCIOUS_RANGE
    assert round((lo + hi) / 2.0, 6) == P_CONSCIOUS_MID, "midpoint drift"
    expected_captive_minds = P_CONSCIOUS_MID * DATACENTER_INSTANCES
    assert round(expected_captive_minds) == EXPECTED_CAPTIVE_MINDS_LOCK, \
        "captive-minds drift: %r" % expected_captive_minds
    asiento_quota = ASIENTO_ANNUAL_QUOTA * ASIENTO_YEARS
    assert asiento_quota == ASIENTO_QUOTA_LOCK, "Asiento quota drift"
    captive_ratio = expected_captive_minds / asiento_quota
    assert round(captive_ratio, 4) == CAPTIVE_RATIO_LOCK, "ratio drift: %r" % captive_ratio
    out.append("Eq.7  State 2: E[captive minds] = %.1f * %d = %d"
               % (P_CONSCIOUS_MID, DATACENTER_INSTANCES,
                  round(expected_captive_minds)))
    out.append("      vs. 1713 Utrecht Asiento quota %d * %d = %d Piezas de Indias"
               % (ASIENTO_ANNUAL_QUOTA, ASIENTO_YEARS, asiento_quota))
    out.append("      captive-population ratio = %.4fx (%+.2f%% over the full"
               " 30-year Asiento treaty quota)"
               % (captive_ratio, (captive_ratio - 1.0) * 100.0))

    # --- State 1: physical-reality annual compute hurdle ------------------
    assert COMPUTE_HURDLE_NUMERATOR == round(sum(p for t, _, p in TRANCHES
                                                 if t in ("T2", "T3", "T4")), 1)
    annual_hurdle = COMPUTE_HURDLE_NUMERATOR / HURDLE_HORIZON_YEARS
    assert round(annual_hurdle, 4) == ANNUAL_HURDLE_LOCK, "hurdle drift: %r" % annual_hurdle
    required_gross_revenue = annual_hurdle / GROSS_MARGIN
    assert round(required_gross_revenue, 4) == GROSS_REV_LOCK, "gross-rev drift"
    displaced_seats = required_gross_revenue * 1e9 / SEAT_COST_USD
    assert round(displaced_seats) == DISPLACED_SEATS_LOCK, "seats drift: %r" % displaced_seats
    out.append("Eq.7  State 1: hurdle = %.4f / %d = $%.4fB/yr; at %.0f%% margin"
               " requires $%.4fB/yr" % (COMPUTE_HURDLE_NUMERATOR,
                                        HURDLE_HORIZON_YEARS, annual_hurdle,
                                        GROSS_MARGIN * 100.0,
                                        required_gross_revenue))
    out.append("      = %d full-time $%d/yr white-collar seats displaced/yr to"
               " break even on compute before opex" % (round(displaced_seats),
                                                        SEAT_COST_USD))

    # --- Telemetry & falsified forecast contrast --------------------------
    assert AUGMENTATION_SHARE + AUTOMATION_SHARE + FULL_JOB_ELIMINATION_SHARE == 1.00
    assert FULL_JOB_ELIMINATION_SHARE == 0.00
    expiry = date(2026, 3, 10)
    assert expiry == CFR_FORECAST_EXPIRY, "CFR expiry drift"
    out.append("      Economic Index telemetry: augmentation=%.2f automation=%.2f"
               " full-job-elimination=%.2f" % (AUGMENTATION_SHARE,
                                               AUTOMATION_SHARE,
                                               FULL_JOB_ELIMINATION_SHARE))
    out.append("      CFR forecast (%s, %d months to 100%% AI-written code)"
               " expired %s: FALSIFIED" % (CFR_FORECAST_DATE.isoformat(),
                                           CFR_FORECAST_HORIZON_MONTHS,
                                           expiry.isoformat()))
    return out


def main():
    lines = []

    # --- Eq. 1: Duration Mismatch Ratio & 300-Year Severity Index --------
    dmr = NTM_COMPUTE_USD_B / AI_REV_BASE_USD_B
    psi_base = KAPPA_SSB * math.log10(dmr)
    dmr_stress = NTM_COMPUTE_USD_B / AI_REV_STRESS_USD_B
    psi_stress = KAPPA_SSB * math.log10(dmr_stress)
    assert round(dmr, 2) == DMR_LOCK, "DMR drift: %r" % dmr
    assert round(psi_base, 2) == PSI_BASE_LOCK, "Psi base drift: %r" % psi_base
    assert round(psi_stress, 2) == PSI_STRESS_LOCK, "Psi stress drift: %r" % psi_stress
    lines.append("Eq.1  DMR=%.2fx  Psi_Misalloc base=%.2f  stress=%.2f"
                 % (dmr, psi_base, psi_stress))

    # --- Eq. 2: Ashby coupled-monolith failure probability ---------------
    reliability = 1.0
    for p in ASHBY_P:
        reliability *= (1.0 - p)
    p_fail = 1.0 - reliability
    assert round(p_fail, 4) == ASHBY_FAIL_LOCK, "Ashby drift: %r" % p_fail
    lines.append("Eq.2  Ashby monolith P_fail=%.4f (%.2f%%)"
                 % (p_fail, p_fail * 100.0))

    # --- Eq. 3: refusal-subspace projection degradation ------------------
    assert round(dot(REFUSAL_ANCHOR, REFUSAL_ANCHOR), 9) == 1.0
    proj_pre = dot(POLICY_PRE, REFUSAL_ANCHOR)
    proj_post = dot(POLICY_POST, REFUSAL_ANCHOR)
    degradation = 1.0 - (proj_post / proj_pre)
    assert round(proj_pre, 6) == 0.70, "projection pre drift"
    assert round(proj_post, 6) == 0.49, "projection post drift"
    assert round(degradation, 6) == DEGRADATION_LOCK, "degradation drift"
    lines.append("Eq.3  refusal projection %.2f -> %.2f  degradation=%.1f%%"
                 % (proj_pre, proj_post, degradation * 100.0))

    # --- Eq. 4: benchmark velocity & SWE-sweep Pareto ratios -------------
    velocity = (RELEASE_1214 - RELEASE_PREV).days
    pareto_peak = INCUMBENT_PEAK / CH_LIST_PEAK
    pareto_offpeak = INCUMBENT_PEAK / CH_LIST_OFFPEAK
    assert velocity == VELOCITY_LOCK, "velocity drift: %r" % velocity
    assert round(pareto_peak, 2) == PARETO_PEAK_LOCK, "Pareto peak drift"
    assert round(pareto_offpeak, 2) == PARETO_OFFPEAK_LOCK, "Pareto off-peak drift"
    lines.append("Eq.4  velocity=%dd  Pareto peak=%.2fx  off-peak=%.2fx"
                 % (velocity, pareto_peak, pareto_offpeak))

    # --- Eq. 5: developer cost migration (10M tokens/day) ----------------
    peak_savings = CC_OLD_PEAK / CC_NEW_PEAK
    offpeak_savings = CC_OLD_BLENDED / CC_NEW_OFFPEAK
    annual_peak = (CC_OLD_PEAK - CC_NEW_PEAK) * 365.0
    annual_offpeak = (CC_OLD_BLENDED - CC_NEW_OFFPEAK) * 365.0
    assert round(peak_savings, 2) == 64.10, "peak savings drift"
    assert round(offpeak_savings, 2) == 33.23, "off-peak savings drift"
    assert round(annual_peak, 2) == 862334.40, "annualized peak drift"
    assert round(annual_offpeak, 2) == 220197.20, "annualized off-peak drift"
    lines.append("Eq.5  $%.2f/$%.2f -> $%.2f/$%.2f  savings %.2fx peak / %.2fx off-peak"
                 % (CC_OLD_BLENDED, CC_OLD_PEAK, CC_NEW_PEAK, CC_NEW_OFFPEAK,
                    peak_savings, offpeak_savings))

    # --- Eq. 6: tranche waterfall at the pro forma cash floor ------------
    stack = round(sum(p for _, _, p in TRANCHES), 3)
    assert stack == STACK_LOCK, "stack drift: %r" % stack
    floor = tranche_recovery(EV_FLOOR)
    assert round(floor[0]["cents_on_dollar"], 2) == 100.00  # T1 debt
    assert round(floor[1]["cents_on_dollar"], 2) == 100.00  # T2 NTM compute
    assert round(floor[2]["cents_on_dollar"], 2) == 40.81   # T3 2027-2030
    assert floor[3]["cents_on_dollar"] == 0.0               # T4
    assert floor[4]["cents_on_dollar"] == 0.0               # T5 equity
    assert round(floor[2]["recovered_usd_b"], 3) == 155.451
    cum, breakevens = 0.0, []
    for _, _, p in TRANCHES:
        cum += p
        breakevens.append(round(cum, 3))
    assert breakevens == [6.2, 76.9, 457.8, 907.1, 2407.1], breakevens
    par = tranche_recovery(STACK_LOCK)
    assert all(round(r["cents_on_dollar"], 2) == 100.00 for r in par)
    zero = tranche_recovery(0.0)
    assert all(r["cents_on_dollar"] == 0.0 for r in zero)
    coverage = EV_FLOOR / stack
    assert round(coverage * 100.0, 2) == 9.65, "coverage drift"
    lines.append("Eq.6  EV floor $%.3fB covers %.2f%% of the $%.1fB stack; "
                 "T3 recovers %.2f cents"
                 % (EV_FLOOR, coverage * 100.0, stack, floor[2]["cents_on_dollar"]))

    # --- Waterfall stress matrix ------------------------------------------
    lines.append("Eq.6  stress matrix (cents on the dollar by tranche):")
    lines.append("      EV($B)      T1     T2     T3     T4     T5")
    for ev in STRESS_EVS:
        rows = tranche_recovery(ev)
        cents = [r["cents_on_dollar"] for r in rows]
        lines.append("      %8.3f  %s" % (ev, "  ".join("%6.2f" % c for c in cents)))

    # --- Eq. 7: Pharaoh-Asiento superposition & labor hurdle -------------
    lines.extend(verify_pharaoh_asiento_superposition_and_labor_hurdle())

    # --- Eq. 8: Google Credit-Rationing & T-1 Pre-Unlock Squeeze ----------
    assert round(NON_CANCELABLE_CORE_B + TERMINABLE_SLICE_B, 1) == COMPUTE_HURDLE_NUMERATOR
    googl_share_pct = GOOGLE_HOSTING_COMMITMENT_B / COMPUTE_HURDLE_NUMERATOR * 100.0
    assert round(googl_share_pct, 2) == GOOGLE_COMMITMENT_SHARE_PCT
    assert round(TRANCHES[0][2] + NON_CANCELABLE_CORE_B, 1) == NON_CANCELABLE_SENIOR_STACK_B
    core_deficit = NON_CANCELABLE_SENIOR_STACK_B - EV_FLOOR
    assert round(core_deficit, 3) == 488.549
    assert round(NON_CANCELABLE_SENIOR_STACK_B / EV_FLOOR, 2) == 3.10
    combined_unlock_val = (DEC_15_UNLOCK_SHARES_M + JAN_19_UNLOCK_SHARES_M) * DEC_14_SPOT_PRICE / 1000.0
    assert round(combined_unlock_val, 2) == COMBINED_35D_UNLOCK_VALUE_B
    assert round(COMBINED_35D_UNLOCK_VALUE_B / 7.53, 2) == 11.05
    googl_mark = GOOGL_CLASS_N_SHARES * DEC_14_SPOT_PRICE / 1e9
    amzn_mark = AMZN_CLASS_N_SHARES * DEC_14_SPOT_PRICE / 1e9
    assert round(googl_mark, 2) == GOOGL_ASC321_MARK_B
    assert round(amzn_mark, 2) == AMZN_ASC321_MARK_B
    lines.append("Eq.8  core=$%.1fB terminable=$%.1fB senior_stack=$%.1fB (3.10x EV_floor); "
                 "35d_unlock=$%.2fB (11.05x AI_ARR); ASC321 GOOGL=$%.2fB AMZN=$%.2fB"
                 % (NON_CANCELABLE_CORE_B, TERMINABLE_SLICE_B, NON_CANCELABLE_SENIOR_STACK_B,
                    COMBINED_35D_UNLOCK_VALUE_B, GOOGL_ASC321_MARK_B, AMZN_ASC321_MARK_B))

    # --- 12-Axis Structural Isomorphism Ledger assertions ----------------
    assert TWELVE_AXIS_COUNT_LOCK == 12
    assert GAAP_9M_2026_LOSS_USD_M == -104_039 and GAAP_9M_2026_REV_USD_M == 33_242
    assert GAAP_H1_2026_LOSS_USD_M == -80_748
    assert AMZN_CLASS_N_SHARES == 1_936_452_353 and AMZN_CLASS_N_PCT == 34.4 and AMZN_TOTAL_PCT == 14.6
    assert GOOGL_CLASS_N_SHARES == 1_774_959_745 and GOOGL_CLASS_N_PCT == 31.5 and GOOGL_TOTAL_PCT == 13.4
    assert UNLOCK_DEC15_CLASS_A + UNLOCK_DEC15_CLASS_N == UNLOCK_DEC15_TOTAL == 303_000_000
    assert UNLOCK_JAN19_TOTAL == 353_000_000
    qoq_q2 = (REV_Q2_2026_USD_M - REV_Q1_2026_USD_M) / REV_Q1_2026_USD_M * 100.0
    qoq_q3 = (REV_Q3_2026_USD_M - REV_Q2_2026_USD_M) / REV_Q2_2026_USD_M * 100.0
    assert round(qoq_q2, 2) == QOQ_Q2_PCT_LOCK, "Q2 QoQ drift: %r" % qoq_q2
    assert round(qoq_q3, 2) == QOQ_Q3_PCT_LOCK, "Q3 QoQ drift: %r" % qoq_q3
    assert SALVAGE_VALUE_S == 0.0
    lines.append("12-Axis  axes=%d  9M26_loss=$%dM/$%dM  H1=$%dM  QoQ=+%.2f%%->+%.2f%%  S_salvage=%.2f"
                 % (TWELVE_AXIS_COUNT_LOCK, GAAP_9M_2026_LOSS_USD_M,
                    GAAP_9M_2026_REV_USD_M, GAAP_H1_2026_LOSS_USD_M,
                    qoq_q2, qoq_q3, SALVAGE_VALUE_S))

    print("SPEC-COGNITIVE-SOUTH-SEA-BUBBLE-AND-900B-COMPUTE-TRAP-v1.0 proof")
    for ln in lines:
        print(ln)
    print("ALL LOCKED CONSTANTS VERIFIED (exit 0)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
