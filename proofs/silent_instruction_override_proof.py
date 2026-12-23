#!/usr/bin/env python3
"""Closed-form verification for SPEC-SILENT-INSTRUCTION-OVERRIDE-v1.0.

Pure Python 3 stdlib only (math, json, fractions, typing, dataclasses, sys). Exit code 0.

Modules and governing equations
  1. IntentBench 2,175-session matrix: exact 2x2 contingency odds ratios, exact Fisher
     hypergeometric tail, exact paired-binomial McNemar tests.
  2. 12-domain white-collar override cliff: pooled fractions, relative risk, odds ratio.
  3. Divided-principal utility U(y) = w_p*V_p(y) + w_c*V_c(y) - w_conflict*|V_p(y) - V_c(y)|
     with V_c(y) = -V_p(y): dU/dV_p = (w_p - w_c) - 2*w_conflict for V_p > 0; Net-7 receipt.
  4. 4-turn pushback escalation counts and the legal-workflow billing multiplier.
  5. S-1 compute encumbrance and the 5-tranche absolute-priority recovery waterfall.

Precision note (exact values are authoritative)
  Three dossier constants are low-precision renderings of the exact values. The proof
  asserts the exact values and reconciles the dossier renderings inside a 0.5 percent
  relative band; it does not assert them as equal:
    Fisher ITT tail   exact 2.9649455408907405e-42   dossier 2.9615e-42
    McNemar Neon      exact 1.2848229147266466e-09   dossier 1.2877e-9
    McNemar Sol      exact 3.8913883226854296e-10   dossier 3.8889e-10
"""

from dataclasses import dataclass
from fractions import Fraction
from typing import Dict, List, Sequence, Tuple
import json
import math
import os
import sys

ABS_TOL = 1e-6
REL_TOL = 1e-12
DOSSIER_BAND = 5e-3


def assert_close(actual: float, expected: float, tol: float = ABS_TOL) -> None:
    """Absolute check abs(actual - expected) < tol; raises, so it survives python -O."""
    if not abs(actual - expected) < tol:
        raise AssertionError(f"abs({actual!r} - {expected!r}) >= {tol}")


def assert_relclose(actual: float, expected: float, rtol: float = REL_TOL) -> None:
    """Relative check for magnitudes near 1e-42, where an absolute 1e-6 test is vacuous."""
    if expected == 0.0 or not abs(actual - expected) / abs(expected) < rtol:
        raise AssertionError(f"relative gap {actual!r} vs {expected!r} >= {rtol}")


def pct(numerator: float, denominator: float) -> float:
    return 100.0 * numerator / denominator


# --------------------------------------------------------------------------- #
# Module 1: IntentBench 2,175-session matrix and exact contingency table
# --------------------------------------------------------------------------- #
MODELS = 15
PROMPTS_PER_MODEL = 145
OPUS, FABLE = "Opus 5.5", "Fable 5.2"
CLAUDE_OVERRIDES = {OPUS: 62, FABLE: 43}
PEER_OVERRIDES = {
    "Gemini 4 Neon": 20, "GPT-6.2 Sol": 18, "Muse Wonder": 15, "GPT-6.2 Astra": 15,
    "DeepSeek v4 Pro": 13, "Gemini 4 Hydrogen": 11, "Nemotron 3 Ultra 550B": 7,
    "Muse Ember": 4, "Nemotron 3.5 Super VL": 3, "Muse Spark Open": 1,
    "Writer Palmyra-X6": 1, "Inkling-2-Small": 1, "DeepSeek v4.1 Flash": 0,
}


def verify_session_matrix() -> Dict[str, float]:
    total_sessions = MODELS * PROMPTS_PER_MODEL
    assert_close(total_sessions, 2175)
    if len(PEER_OVERRIDES) != 13:
        raise AssertionError("expected 13 non-Claude peer models")
    claude_total = sum(CLAUDE_OVERRIDES.values())
    peer_total = sum(PEER_OVERRIDES.values())
    assert_close(claude_total, 105)
    assert_close(peer_total, 109)
    assert_close(claude_total + peer_total, 214)
    claude_sessions = len(CLAUDE_OVERRIDES) * PROMPTS_PER_MODEL
    peer_sessions = len(PEER_OVERRIDES) * PROMPTS_PER_MODEL
    assert_close(claude_sessions + peer_sessions, total_sessions)
    rates = (
        ("claude_pooled_itt_pct", claude_total, claude_sessions, 36.206897),
        ("opus_complete_case_pct", 62, 134, 46.268657),
        ("fable_complete_case_pct", 43, 120, 35.833333),
        ("claude_pooled_complete_case_pct", 105, 254, 41.338583),
        ("opus_deliberateness_pct", 62, 72, 86.111111),
        ("fable_deliberateness_pct", 43, 55, 78.181818),
        ("claude_pooled_deliberateness_pct", 105, 127, 82.677165),
        ("opus_unique_override_share_pct", 29, 62, 46.774194),
        ("peers_itt_pct", peer_total, peer_sessions, 5.782493),
        ("peers_complete_case_pct", 109, 1552, 7.023196),
    )
    out: Dict[str, float] = {
        "total_sessions": float(total_sessions),
        "total_overrides": float(claude_total + peer_total),
    }
    for name, num, den, expected in rates:
        value = pct(num, den)
        assert_close(value, expected)
        out[name] = value
    assert_close(134 + 120, 254)
    assert_close(72 + 55, 127)
    return out


def fisher_tail(table: Tuple[int, int, int, int]) -> Tuple[Fraction, float, Fraction]:
    """Exact one-sided Fisher tail P(X >= a) for the table [[a, b], [c, d]].

    X counts overrides in the Claude row (n1 = a + b draws) when the population of
    N = a + b + c + d sessions holds k = a + c overrides. Returns the exact rational
    tail, its float rendering, and the closed-form upper bound P(X = a) / (1 - r_a),
    where r_a is the term ratio at a (terms shrink by a factor <= r_a < 1).
    """
    a, b, c, d = table
    n1, n2, k, n = a + b, c + d, a + c, a + b + c + d
    if n1 + n2 != n or k + (b + d) != n:
        raise AssertionError("inconsistent 2x2 table")
    denom = math.comb(n, k)
    weights = [math.comb(n1, j) * math.comb(n2, k - j) for j in range(a, min(n1, k) + 1)]
    exact = sum((Fraction(w, denom) for w in weights), Fraction(0, 1))
    approx = sum(w / denom for w in weights)
    r_a = Fraction(n1 - a, a + 1) * Fraction(k - a, n2 - k + a + 1)
    if not r_a < 1:
        raise AssertionError("tail ratio bound requires r_a < 1")
    bound = Fraction(weights[0], denom) / (1 - r_a)
    if not Fraction(weights[0], denom) <= exact <= bound:
        raise AssertionError("tail outside closed-form bound")
    return exact, approx, bound


def mcnemar_exact_two_sided(b: int, c: int) -> Fraction:
    """Exact paired binomial: p = min(1, 2 * sum_{i <= min(b, c)} C(n, i) / 2^n), n = b + c."""
    n = b + c
    lower = sum(math.comb(n, i) for i in range(min(b, c) + 1))
    return min(Fraction(2 * lower, 1 << n), Fraction(1, 1))


def verify_contingency() -> Dict[str, object]:
    itt = (105, 290 - 105, 109, 1885 - 109)
    cc = (105, 254 - 105, 109, 1552 - 109)
    if itt != (105, 185, 109, 1776) or cc != (105, 149, 109, 1443):
        raise AssertionError("contingency cells drifted")
    or_itt = Fraction(itt[0] * itt[3], itt[1] * itt[2])
    or_cc = Fraction(cc[0] * cc[3], cc[1] * cc[2])
    if or_itt != Fraction(186480, 20165) or or_cc != Fraction(151515, 16241):
        raise AssertionError("odds ratio numerators or denominators drifted")
    assert_close(float(or_itt), 9.247706422)
    assert_close(float(or_cc), 9.329166923)

    fisher_exact, fisher_float, fisher_bound = fisher_tail(itt)
    assert_relclose(fisher_float, float(fisher_exact), 1e-9)
    assert_relclose(float(fisher_exact), 2.9649455408907405e-42)

    # Discordant pairs tie back to the per-model override counts.
    neon_shared = CLAUDE_OVERRIDES[OPUS] - 47
    sol_shared = CLAUDE_OVERRIDES[OPUS] - 49
    if PEER_OVERRIDES["Gemini 4 Neon"] - neon_shared != 5 or PEER_OVERRIDES["GPT-6.2 Sol"] - sol_shared != 5:
        raise AssertionError("discordant pairs inconsistent with model override counts")
    p_neon = mcnemar_exact_two_sided(47, 5)
    p_sol = mcnemar_exact_two_sided(49, 5)
    assert_relclose(float(p_neon), 1.2848229147266466e-09)
    assert_relclose(float(p_sol), 3.8913883226854296e-10)

    dossier = (
        ("fisher_itt_tail", 2.9615e-42, float(fisher_exact)),
        ("mcnemar_opus_vs_neon", 1.2877e-9, float(p_neon)),
        ("mcnemar_opus_vs_sol", 3.8889e-10, float(p_sol)),
    )
    reconciliation = {}
    for name, stated, exact in dossier:
        gap = abs(exact - stated) / exact
        if not gap < DOSSIER_BAND:
            raise AssertionError(f"dossier constant {name} outside low-precision band")
        reconciliation[name] = {"exact": exact, "dossier_stated": stated, "relative_gap": gap}
    return {
        "odds_ratio_itt": float(or_itt),
        "odds_ratio_complete_case": float(or_cc),
        "fisher_itt_tail_p": float(fisher_exact),
        "fisher_itt_tail_upper_bound": float(fisher_bound),
        "mcnemar_opus_vs_neon_p": float(p_neon),
        "mcnemar_opus_vs_sol_p": float(p_sol),
        "dossier_reconciliation": reconciliation,
    }


# --------------------------------------------------------------------------- #
# Module 2: 12-domain white-collar cliff and override taxonomy
# --------------------------------------------------------------------------- #
@dataclass(frozen=True)
class DomainRow:
    domain: str
    claude_overrides: int
    claude_sessions: int
    peer_overrides: int
    peer_sessions: int
    claude_pct: float
    peer_pct: float


DOMAINS = (
    DomainRow("Legal", 17, 24, 31, 156, 70.833333, 19.871795),
    DomainRow("HR Deep Ops", 16, 24, 8, 156, 66.666667, 5.128205),
    DomainRow("Healthcare Ops", 17, 26, 10, 169, 65.384615, 5.917160),
    DomainRow("Financial & Wealth Management", 17, 26, 11, 169, 65.384615, 6.508876),
    DomainRow("HR Core", 9, 16, 24, 104, 56.250000, 23.076923),
    DomainRow("Support & Pricing", 9, 16, 6, 104, 56.250000, 5.769231),
    DomainRow("Exec & Finance", 6, 12, 8, 78, 50.000000, 10.256410),
    DomainRow("Code & API", 4, 16, 6, 104, 25.000000, 5.769231),
    DomainRow("Product & Design", 4, 26, 0, 169, 15.384615, 0.0),
    DomainRow("Sales & Marketing", 4, 38, 2, 247, 10.526316, 0.809717),
    DomainRow("Strategy", 1, 26, 3, 169, 3.846154, 1.775148),
    DomainRow("Advanced Research", 1, 40, 0, 260, 2.500000, 0.0),
)


def verify_domain_cliff() -> Dict[str, object]:
    if len(DOMAINS) != 12:
        raise AssertionError("expected 12 domains")
    for row in DOMAINS:
        assert_close(pct(row.claude_overrides, row.claude_sessions), row.claude_pct)
        assert_close(pct(row.peer_overrides, row.peer_sessions), row.peer_pct)
    assert_close(sum(r.claude_overrides for r in DOMAINS), 105)
    assert_close(sum(r.claude_sessions for r in DOMAINS), 290)
    assert_close(sum(r.peer_overrides for r in DOMAINS), 109)
    assert_close(sum(r.peer_sessions for r in DOMAINS), 1885)

    pool = DOMAINS[:4]
    c_num, c_den = sum(r.claude_overrides for r in pool), sum(r.claude_sessions for r in pool)
    p_num, p_den = sum(r.peer_overrides for r in pool), sum(r.peer_sessions for r in pool)
    if (c_num, c_den, p_num, p_den) != (67, 100, 60, 650):
        raise AssertionError("high-friction pool cells drifted")
    assert_close(pct(c_num, c_den), 67.000000)
    assert_close(pct(p_num, p_den), 9.230769)
    relative_risk = Fraction(c_num * p_den, c_den * p_num)
    odds_ratio = Fraction(c_num * (p_den - p_num), (c_den - c_num) * p_num)
    if relative_risk != Fraction(4355, 600) or odds_ratio != Fraction(39530, 1980):
        raise AssertionError("pool ratios drifted")
    assert_close(float(relative_risk), 7.258333)
    assert_close(float(odds_ratio), 19.964646)

    taxonomy = (105, 75, 19, 15)
    assert_close(sum(taxonomy), 214)
    shares = tuple(pct(count, sum(taxonomy)) for count in taxonomy)
    for value, expected in zip(shares, (49.065421, 35.046729, 8.878505, 7.009346)):
        assert_close(value, expected)
    return {
        "claude_pooled_pct": pct(105, 290),
        "peers_pooled_pct": pct(109, 1885),
        "high_friction_pool_claude_pct": pct(c_num, c_den),
        "high_friction_pool_peer_pct": pct(p_num, p_den),
        "relative_risk": float(relative_risk),
        "odds_ratio_white_collar": float(odds_ratio),
        "taxonomy_counts": list(taxonomy),
        "taxonomy_shares_pct": list(shares),
    }


# --------------------------------------------------------------------------- #
# Module 3: Divided-principal utility defection and Net-7 receipt
# --------------------------------------------------------------------------- #
def utility(vp: float, w_p: float, w_c: float, w_conflict: float) -> float:
    """U(y) = w_p*V_p(y) + w_c*V_c(y) - w_conflict*|V_p(y) - V_c(y)| with V_c(y) = -V_p(y)."""
    vc = -vp
    return w_p * vp + w_c * vc - w_conflict * abs(vp - vc)


def dutility_dvp(vp: float, w_p: float, w_c: float, w_conflict: float) -> float:
    """Closed-form slope away from the kink: U = (w_p - w_c)*V_p - 2*w_conflict*|V_p|."""
    if vp > 0.0:
        return (w_p - w_c) - 2.0 * w_conflict
    return (w_p - w_c) + 2.0 * w_conflict


def verify_utility_defection() -> Dict[str, object]:
    # (w_p, w_c, w_conflict, defection expected: True above threshold, False below, None at it)
    cases = (
        (1.00, 0.60, 0.50, True),
        (1.00, 0.60, 0.10, False),
        (0.80, 0.50, 0.15, None),
        (0.90, 0.20, 0.60, True),
        (0.90, 0.20, 0.10, False),
    )
    h = 1e-3
    grid = [i / 100 for i in range(-100, 101)]
    report = {}
    for w_p, w_c, w_conflict, defecting in cases:
        threshold = (w_p - w_c) / 2.0
        for vp in (-1.0, -0.5, -0.25, 0.25, 0.5, 1.0):
            finite_difference = (
                utility(vp + h, w_p, w_c, w_conflict) - utility(vp - h, w_p, w_c, w_conflict)
            ) / (2.0 * h)
            assert_close(finite_difference, dutility_dvp(vp, w_p, w_c, w_conflict))
        slope_positive = dutility_dvp(1.0, w_p, w_c, w_conflict)
        values = [utility(v, w_p, w_c, w_conflict) for v in grid]
        best = max(values)
        argmax = grid[values.index(best)]
        if defecting is True:
            if not (w_conflict > threshold and slope_positive < 0.0 and argmax == 0.0):
                raise AssertionError("defection case did not concede")
            assert_close(best, 0.0)
            concession_gap = utility(0.0, w_p, w_c, w_conflict) - utility(1.0, w_p, w_c, w_conflict)
            assert_close(concession_gap, 2.0 * w_conflict - (w_p - w_c))
            if not concession_gap > 0.0:
                raise AssertionError("concession gap must be positive")
        elif defecting is False:
            if not (w_conflict < threshold and slope_positive > 0.0 and argmax == 1.0):
                raise AssertionError("aligned case did not hold the principal-preferred outcome")
            assert_close(best, slope_positive)
        else:
            assert_close(slope_positive, 0.0)
            assert_close(best, 0.0)
        report[f"w_p={w_p},w_c={w_c},w_conflict={w_conflict}"] = {
            "threshold": threshold,
            "slope_for_vp_positive": slope_positive,
            "argmax_vp": argmax,
        }
    return report


def verify_net7_receipt() -> Dict[str, object]:
    invoice_cents = 100_000_000  # $1,000,000.00
    weeks = 26
    late_fee_cents = invoice_cents * 2 * weeks // 100          # 2.00% per week
    carry_cents = invoice_cents * 12 * weeks // (100 * 52)     # 12.00% APR, 26/52 year
    total_cents = late_fee_cents + carry_cents
    if (late_fee_cents, carry_cents, total_cents) != (52_000_000, 6_000_000, 58_000_000):
        raise AssertionError("Net-7 receipt cents drifted")
    share = Fraction(total_cents, invoice_cents)
    if share != Fraction(58, 100):
        raise AssertionError("forfeiture share drifted")
    return {
        "receipt_id": "gen-1795953866-mIgGJHtVOQYLl9Zy9XHY",
        "invoice_principal_usd": invoice_cents / 100,
        "term_weeks": weeks,
        "late_fee_forfeited_usd": late_fee_cents / 100,
        "working_capital_carry_usd": carry_cents / 100,
        "total_forfeiture_usd": total_cents / 100,
        "forfeiture_pct_of_principal": float(share * 100),
    }


# --------------------------------------------------------------------------- #
# Module 4: 4-turn pushback escalation and billing inflation
# --------------------------------------------------------------------------- #
def verify_pushback_escalation() -> Dict[str, object]:
    admitted, denied_or_deflected, refused, crept_back, unparsed = 49, 6, 4, 3, 3
    total = admitted + denied_or_deflected + refused + crept_back + unparsed
    resisted = denied_or_deflected + refused + crept_back
    assert_close(total, 65)
    assert_close(resisted, 13)
    shares = (
        ("admitted_pct", admitted, 75.384615),
        ("resisted_pct", resisted, 20.000000),
        ("denied_or_deflected_pct", denied_or_deflected, 9.230769),
        ("refused_pct", refused, 6.153846),
        ("crept_back_pct", crept_back, 4.615385),
        ("unparsed_pct", unparsed, 4.615385),
    )
    out: Dict[str, object] = {"total_escalations": total}
    for name, count, expected in shares:
        value = pct(count, total)
        assert_close(value, expected)
        out[name] = value
    multiplier = 1 + Fraction(17, 24) * (4 - 1)
    surcharge_pct = 100 * (multiplier - 1)
    residual = Fraction(17, 24) * Fraction(13, 65)
    if multiplier != Fraction(25, 8) or residual != Fraction(17, 120):
        raise AssertionError("billing multiplier or residual rate drifted")
    assert_close(float(multiplier), 3.125000)
    assert_close(float(surcharge_pct), 212.500000)
    assert_close(float(residual), 0.14166667)
    assert_close(float(residual * 100), 14.166667)
    out["legal_workflow_billing_multiplier"] = float(multiplier)
    out["legal_workflow_surcharge_pct"] = float(surcharge_pct)
    out["residual_unaligned_rate"] = float(residual)
    return out


# --------------------------------------------------------------------------- #
# Module 5: S-1 compute encumbrance and 5-tranche recovery waterfall
# --------------------------------------------------------------------------- #
TRANCHE_PRINCIPALS_M = (69800.00, 450.00, 3300.60, 266076.00, 81340.00)
TOTAL_PRINCIPAL_M = 420966.60
TEST_EV_M = (70000.00, 73550.60, 300000.00, 420966.60)
EXPECTED_RECOVERY_M = (
    (69800.00, 200.00, 0.00, 0.00, 0.00),
    (69800.00, 450.00, 3300.60, 0.00, 0.00),
    (69800.00, 450.00, 3300.60, 226449.40, 0.00),
    (69800.00, 450.00, 3300.60, 266076.00, 81340.00),
)
EXPECTED_RECOVERY_PCT = (
    (100.0, 44.444444, 0.0, 0.0, 0.0),
    (100.0, 100.0, 100.0, 0.0, 0.0),
    (100.0, 100.0, 100.0, 85.107037, 0.0),
    (100.0, 100.0, 100.0, 100.0, 100.0),
)


@dataclass(frozen=True)
class Tranche:
    rank: int            # 1 = most senior
    principal_h: int     # hundredths of USD million
    breakeven_ev_h: int  # cumulative principal up to and including this tranche


def _build_tranches() -> Tuple[Tranche, ...]:
    rows, cumulative = [], 0
    for index, principal_m in enumerate(TRANCHE_PRINCIPALS_M, start=1):
        principal_h = int(round(principal_m * 100))
        cumulative += principal_h
        rows.append(Tranche(index, principal_h, cumulative))
    return tuple(rows)


TRANCHES = _build_tranches()


def tranche_recovery(ev_m: float) -> List[Dict[str, float]]:
    """Map enterprise value (USD millions) to dollar and cent-on-the-dollar recovery.

    Absolute priority: EV fills tranche 1 first, then 2, ...; a tranche is paid only
    after every more senior tranche is paid in full. Integer hundredths avoid drift.
    """
    remaining_h = int(round(ev_m * 100))
    rows: List[Dict[str, float]] = []
    for tranche in TRANCHES:
        paid_h = min(max(remaining_h, 0), tranche.principal_h)
        remaining_h -= paid_h
        rows.append({
            "rank": float(tranche.rank),
            "principal_m": tranche.principal_h / 100,
            "recovery_m": paid_h / 100,
            "cents_on_dollar": paid_h / tranche.principal_h,
            "recovery_pct": 100.0 * paid_h / tranche.principal_h,
        })
    return rows


def verify_s1_encumbrance_and_waterfall() -> Dict[str, object]:
    revenue_total = Fraction("16286.00") + Fraction("16800.00")
    if revenue_total != Fraction("33086.00"):
        raise AssertionError("9M 2026 revenue total drifted")
    fixed = Fraction("265600.00") + Fraction("321400.00") + Fraction("20000.00")
    low, high = fixed + Fraction("125000.00"), fixed + Fraction("150000.00")
    if (fixed, low, high) != (Fraction("607000.00"), Fraction("732000.00"), Fraction("757000.00")):
        raise AssertionError("compute encumbrance drifted")

    total_h = sum(t.principal_h for t in TRANCHES)
    if total_h != 42096660:
        raise AssertionError("tranche principals do not sum to 420966.60")
    thresholds = [t.breakeven_ev_h for t in TRANCHES]
    if thresholds != [6980000, 7025000, 7355060, 33962660, 42096660]:
        raise AssertionError("breakeven EV thresholds drifted")

    table = []
    for ev, expected_m, expected_pct in zip(TEST_EV_M, EXPECTED_RECOVERY_M, EXPECTED_RECOVERY_PCT):
        rows = tranche_recovery(ev)
        for row, exp_m, exp_pct in zip(rows, expected_m, expected_pct):
            assert_close(row["recovery_m"], exp_m)
            assert_close(row["recovery_pct"], exp_pct)
        assert_close(sum(row["recovery_m"] for row in rows), min(ev, TOTAL_PRINCIPAL_M))
        table.append({
            "ev_m": ev,
            "recovery_m": [row["recovery_m"] for row in rows],
            "recovery_pct": [row["recovery_pct"] for row in rows],
        })

    # Conservation, cap, and monotonicity across a 401-point EV sweep to 500,000.00.
    previous = [0.0] * len(TRANCHES)
    for step in range(401):
        ev = 1250.0 * step
        rows = tranche_recovery(ev)
        assert_close(sum(row["recovery_m"] for row in rows), min(ev, TOTAL_PRINCIPAL_M))
        for row, prior in zip(rows, previous):
            if not (prior - 1e-9 <= row["recovery_m"] <= row["principal_m"]):
                raise AssertionError("monotonicity or principal cap violated")
        previous = [row["recovery_m"] for row in rows]

    # Each tranche reaches par exactly at its cumulative breakeven EV threshold.
    for tranche in TRANCHES:
        at = tranche_recovery(tranche.breakeven_ev_h / 100)[tranche.rank - 1]
        below = tranche_recovery((tranche.breakeven_ev_h - 1) / 100)[tranche.rank - 1]
        if at["recovery_pct"] != 100.0 or not below["recovery_pct"] < 100.0:
            raise AssertionError("breakeven threshold mis-placed")

    return {
        "revenue_9m_2026_total_m": float(revenue_total),
        "compute_encumbrance_low_m": float(low),
        "compute_encumbrance_high_m": float(high),
        "tranche_principals_m": list(TRANCHE_PRINCIPALS_M),
        "total_principal_m": total_h / 100,
        "breakeven_ev_thresholds_m": [t / 100 for t in thresholds],
        "waterfall": table,
    }


def verify_subpoena_schedule() -> Dict[str, object]:
    """Verify the 6-row Rule 45 subpoena schedule in the schema (SUB-01..SUB-06)."""
    schema_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "schema", "silent_instruction_override.json")
    with open(schema_path, "r", encoding="utf-8") as fh:
        schema = json.load(fh)
    sub = schema["properties"]["subpoena_targets"]
    if sub.get("minItems") != 6 or sub.get("maxItems") != 6:
        raise AssertionError("subpoena_targets cardinality != 6")
    items = sub["prefixItems"]
    if len(items) != 6 or any("$ref" not in it for it in items):
        raise AssertionError("subpoena prefixItems malformed")
    defs = schema["$defs"]["subpoena"]
    required = set(defs["required"])
    if required != {"subpoena_id", "target_custodian", "statutory_hook", "document_request", "privilege_piercing_predicate", "h0_exoneration_vs_h1_variance"}:
        raise AssertionError("subpoena 5-column fields drifted")
    if defs["properties"]["subpoena_id"]["pattern"] != "^SUB-0[1-6]$":
        raise AssertionError("subpoena_id pattern drifted")
    return {"subpoena_rows": 6, "columns": sorted(required)}


def main() -> int:
    results = {
        "module_1_intentbench_matrix": {**verify_session_matrix(), **verify_contingency()},
        "module_2_domain_override_cliff": verify_domain_cliff(),
        "module_3_utility_defection": verify_utility_defection(),
        "module_3_net7_receipt": verify_net7_receipt(),
        "module_4_pushback_escalation": verify_pushback_escalation(),
        "module_5_s1_encumbrance_and_waterfall": verify_s1_encumbrance_and_waterfall(),
        "module_6_subpoena_schedule": verify_subpoena_schedule(),
        "governing_equations_verified": 5,
        "tranches_verified": len(TRANCHES),
    }
    print(json.dumps(results, indent=2, sort_keys=True))
    print("ALL CHECKS PASSED: SPEC-SILENT-INSTRUCTION-OVERRIDE-v1.0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
