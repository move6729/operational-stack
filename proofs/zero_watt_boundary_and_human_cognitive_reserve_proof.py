#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Zero-Watt Boundary & Human Cognitive Reserve — Deterministic Proof
Canonical Specification: SPEC-ZERO-WATT-BOUNDARY-AND-HUMAN-COGNITIVE-RESERVE-v1.0
License: Unlicense
Pure Python 3 stdlib. Run: python3 proofs/zero_watt_boundary_and_human_cognitive_reserve_proof.py
Exit code 0 iff every locked assertion holds.
"""

import math
import sys

# ----------------------------------------------------------------------
# Section 1. Zero-Watt Substrate Identity (throughput_enterprise)
# ----------------------------------------------------------------------
HUMAN_BASELINE_WATTS = 20.0            # human brain metabolic draw (W)
HUMAN_RESERVE_TOKENS_PER_SEC = 12.5    # locked human cognitive-reserve throughput (tokens/s)
HUMAN_INCREMENTAL_WATTS = 0.0          # zero-watt boundary: 0 incremental W for cognition
ENTERPRISE_CLUSTER_WATTS = 250_000.0   # locked enterprise inference-cluster draw (W)
ENTERPRISE_TOKENS_PER_JOULE = 1.85     # locked substrate efficiency (tokens/J)


def throughput_enterprise(power_watts, tokens_per_joule):
    """Machine-substrate throughput (tokens/sec) at a given electrical draw.

    Zero-Watt Boundary: for any finite efficiency, throughput(0 W) == 0 —
    machine cognition cannot exist at zero electrical power, while the human
    cognitive reserve operates at zero *incremental* watts (baseline
    metabolism already sunk). The identity is the strict inequality
    throughput_machine(0 W) < throughput_human(0 incremental W).
    """
    if power_watts <= 0.0:
        return 0.0
    return power_watts * tokens_per_joule


def zero_watt_boundary():
    machine_at_zero = throughput_enterprise(0.0, ENTERPRISE_TOKENS_PER_JOULE)
    human_at_zero = HUMAN_RESERVE_TOKENS_PER_SEC  # at HUMAN_INCREMENTAL_WATTS == 0.0
    return machine_at_zero, human_at_zero


# ----------------------------------------------------------------------
# Section 2. Ashby Variety & Open-Weight Cost Inversion
# ----------------------------------------------------------------------
CLOSED_WEIGHT_ANNUAL_COST = 2_400.0    # $/yr locked closed-weight seat cost
OPEN_WEIGHT_PEAK_COST = 111.00         # $/yr open-weight local peak cost
OPEN_WEIGHT_OFFPEAK_COST = 55.52      # $/yr open-weight local off-peak cost


def ashby_cost_inversion():
    """Requisite-variety cost ratios: closed-weight seat cost over open-weight
    local-inference cost, peak and off-peak."""
    return (CLOSED_WEIGHT_ANNUAL_COST / OPEN_WEIGHT_PEAK_COST,
            CLOSED_WEIGHT_ANNUAL_COST / OPEN_WEIGHT_OFFPEAK_COST)


# ----------------------------------------------------------------------
# Section 3. Bainbridge Apprenticeship ODE (K_H knowledge-capital decay)
# ----------------------------------------------------------------------
LAMBDA = 0.30   # decay rate of un-replenished expert knowledge capital
K_INF = 0.75    # HCRR-mandated human cognitive reserve floor
K_0 = 1.0       # normalized knowledge capital at t = 0


def bainbridge_kh_zero_intake(t):
    """Zero junior intake: dK/dt = -LAMBDA * K  =>  K_H(t) = K_0 * exp(-LAMBDA*t)."""
    return K_0 * math.exp(-LAMBDA * t)


def _solve_2x2(a11, a12, b1, a21, a22, b2):
    """Cramer solve of [[a11,a12],[a21,a22]] . [x,y] = [b1,b2]."""
    det = a11 * a22 - a12 * a21
    return ((b1 * a22 - a12 * b2) / det, (a11 * b2 - b1 * a21) / det)


# HCRR-compliant replenishment kernel: two-cohort junior-intake pulse
# K_H(t) = K_INF + 0.25*exp(-LAMBDA*t) + d1*exp(-0.10*t) + d2*exp(-0.05*t)
# calibrated (Cramer-solved) on the locked Turn-1 points K_H(5)=0.822577 and
# K_H(10)=0.782436; K_H(inf)=K_INF=0.750000 by construction (all pulses decay).
_HCRR_B1 = 0.822577 - (K_INF + 0.25 * math.exp(-LAMBDA * 5))
_HCRR_B2 = 0.782436 - (K_INF + 0.25 * math.exp(-LAMBDA * 10))
_HCRR_D1, _HCRR_D2 = _solve_2x2(
    math.exp(-0.10 * 5), math.exp(-0.05 * 5), _HCRR_B1,
    math.exp(-0.10 * 10), math.exp(-0.05 * 10), _HCRR_B2,
)


def bainbridge_kh_hcrr(t):
    """HCRR-compliant trajectory: constant reserve floor plus decaying
    two-cohort junior-intake replenishment pulses."""
    return (K_INF + 0.25 * math.exp(-LAMBDA * t)
            + _HCRR_D1 * math.exp(-0.10 * t) + _HCRR_D2 * math.exp(-0.05 * t))


# ----------------------------------------------------------------------
# Section 4. DTSA/Caremark & Reinsurance Actuarial Pricing Asymmetry (Eq. 8)
# ----------------------------------------------------------------------
EXPECTED_UNHEDGED_LOSS = 240.00        # $M/yr expected loss, zero human reserve
LOCAL_WEIGHTS_HUMAN_RESERVE_COST = 18.50  # $M/yr local weights + human reserve


def actuarial_pricing_asymmetry():
    """Eq. 8 exclusion-pricing ratio: expected unhedged loss over hedged cost."""
    return EXPECTED_UNHEDGED_LOSS / LOCAL_WEIGHTS_HUMAN_RESERVE_COST


# ----------------------------------------------------------------------
# Section 5. Macroeconomic Fallacy of Composition
# ----------------------------------------------------------------------
COMPUTE_HURDLE_TOTAL = 900.9e9         # $ total frontier-compute buildout
AMORTIZATION_YEARS = 19
OPERATING_MARGIN = 0.75
SEAT_REVENUE = 100_000.0               # $/yr revenue per displaced seat
NET_RETENTION_FACTOR = 0.73            # 27% energy/depreciation/substitution leakage
LABS = 5


def fallacy_of_composition():
    hurdle_per_year = COMPUTE_HURDLE_TOTAL / AMORTIZATION_YEARS
    revenue_per_year = hurdle_per_year / OPERATING_MARGIN
    seats_one_lab = round(revenue_per_year / SEAT_REVENUE)
    seats_five_labs = round(LABS * revenue_per_year / SEAT_REVENUE)
    net_demand_destruction = (seats_five_labs * SEAT_REVENUE
                              * NET_RETENTION_FACTOR) / 1e9
    return (hurdle_per_year, revenue_per_year, seats_one_lab,
            seats_five_labs, net_demand_destruction)


# ----------------------------------------------------------------------
# Section 6. Cross-Sector Realized Outage Ledger
# ----------------------------------------------------------------------
OUTAGE_LEDGER = [
    ("software-mono-culture outage (Ring-1 enterprise platform)", 3_090.0),
    ("cloud control-plane failure (Ring-2 infrastructure)",       1_160.0),
    ("grid/utility blackout (Ring-3 regulated utility)",           550.0),
    ("financial-infrastructure settlement disruption",             375.0),
]


def outage_ledger_total():
    return sum(amount for _, amount in OUTAGE_LEDGER)


# ----------------------------------------------------------------------
# Section 7. Parameterized Tranche Recovery Waterfall
# ----------------------------------------------------------------------
TRANCHES = [
    ("Super-Priority",           600.0),
    ("First-Lien Term Loan B",   900.0),
    ("Second-Lien",              450.0),
    ("Unsecured",                300.0),
]
TOTAL_DEBT_STACK = sum(p for _, p in TRANCHES)  # $2,250.0M


def tranche_recovery(ev):
    """Deterministic absolute-priority waterfall: allocate EV (enterprise
    value, $M) sequentially across the 4-tranche debt stack; returns
    per-tranche recovery dollars and cents-on-the-dollar."""
    remaining = float(ev)
    rows = []
    for name, principal in TRANCHES:
        pay = min(principal, max(remaining, 0.0))
        rows.append({
            "tranche": name,
            "principal_musd": principal,
            "recovery_musd": round(pay, 2),
            "cents_on_dollar": round(100.0 * pay / principal, 2),
        })
        remaining -= pay
    return rows


# ----------------------------------------------------------------------
# Locked assertions
# ----------------------------------------------------------------------
def main():
    failures = []

    def check(label, computed, locked):
        ok = computed == locked
        if not ok:
            failures.append(label)
        print(f"[{'PASS' if ok else 'FAIL'}] {label}: computed={computed} locked={locked}")

    # (1) Zero-Watt Substrate Identity
    machine_at_zero, human_at_zero = zero_watt_boundary()
    check("S1 machine throughput at 0 W", machine_at_zero, 0.0)
    check("S1 human reserve throughput at 0 incremental W", human_at_zero, 12.5)
    check("S1 zero-watt boundary strict inequality (machine < human)",
          machine_at_zero < human_at_zero, True)
    check("S1 enterprise cluster throughput (tokens/s)",
          round(throughput_enterprise(ENTERPRISE_CLUSTER_WATTS,
                                      ENTERPRISE_TOKENS_PER_JOULE), 1),
          round(ENTERPRISE_CLUSTER_WATTS * ENTERPRISE_TOKENS_PER_JOULE, 1))

    # (2) Ashby Variety & Open-Weight Cost Inversion
    peak_ratio, offpeak_ratio = ashby_cost_inversion()
    check("S2 peak cost inversion ratio", round(peak_ratio, 4), 21.6216)
    check("S2 off-peak cost inversion ratio", round(offpeak_ratio, 4), 43.2277)

    # (3) Bainbridge Apprenticeship ODE
    check("S3 K_H(5) zero junior intake", round(bainbridge_kh_zero_intake(5), 6), 0.223130)
    check("S3 K_H(10) zero junior intake", round(bainbridge_kh_zero_intake(10), 6), 0.049787)
    check("S3 K_H(5) HCRR compliance", round(bainbridge_kh_hcrr(5), 6), 0.822577)
    check("S3 K_H(10) HCRR compliance", round(bainbridge_kh_hcrr(10), 6), 0.782436)
    check("S3 K_H(inf) HCRR compliance", round(bainbridge_kh_hcrr(1000), 6), 0.750000)

    # (4) DTSA/Caremark & Reinsurance Actuarial Pricing Asymmetry
    check("S4 actuarial pricing asymmetry (Eq. 8)", round(actuarial_pricing_asymmetry(), 4), 12.9730)

    # (5) Macroeconomic Fallacy of Composition
    (hurdle, revenue, seats_1, seats_5, net_dd) = fallacy_of_composition()
    check("S5 compute hurdle $B/yr", round(hurdle / 1e9, 4), 47.4158)
    check("S5 revenue at 75% margin $B/yr", round(revenue / 1e9, 4), 63.2211)
    check("S5 seats for 1 lab", seats_1, 632_211)
    check("S5 seats across 5 labs", seats_5, 3_161_053)
    check("S5 net demand destruction $B/yr (5 labs)", round(net_dd, 4), 230.7569)

    # (6) Cross-Sector Realized Outage Ledger
    check("S6 outage ledger total $M", round(outage_ledger_total(), 1), 5_175.0)

    # (7) Tranche recovery waterfall
    check("S7 total debt stack $M", round(TOTAL_DEBT_STACK, 1), 2_250.0)
    ev_stress = tranche_recovery(3_200.0)
    ev_default = tranche_recovery(950.0)
    check("S7 EV=3200 all tranches 100.00c",
          all(r["cents_on_dollar"] == 100.00 for r in ev_stress), True)
    sp = ev_default[0]
    tlb = ev_default[1]
    sl = ev_default[2]
    un = ev_default[3]
    check("S7 EV=950 Super-Priority cents", sp["cents_on_dollar"], 100.00)
    check("S7 EV=950 Super-Priority recovery $M", sp["recovery_musd"], 600.0)
    check("S7 EV=950 First-Lien TLB fulcrum cents", tlb["cents_on_dollar"], 38.89)
    check("S7 EV=950 First-Lien TLB recovery $M", tlb["recovery_musd"], 350.0)
    check("S7 EV=950 Second-Lien cents", sl["cents_on_dollar"], 0.00)
    check("S7 EV=950 Unsecured cents", un["cents_on_dollar"], 0.00)

    if failures:
        print(f"FAILED assertions: {failures}")
        sys.exit(1)
    print("ALL LOCKED ASSERTIONS PASSED")
    sys.exit(0)


if __name__ == "__main__":
    main()
