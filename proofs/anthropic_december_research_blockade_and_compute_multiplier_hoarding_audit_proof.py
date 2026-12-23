#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Operational Stack — Closed-Form Verification Proof
Bundle: SPEC-ANTHROPIC-DECEMBER-RESEARCH-BLOCKADE-AND-COMPUTE-MULTIPLIER-HOARDING-AUDIT-v1.0
Proof:  anthropic_december_research_blockade_and_compute_multiplier_hoarding_audit_proof.py

Pure Python 3 stdlib. Exit code 0 on success.

EQ-1: Compounded Compute-Multiplier (CM) deflation (2^3 = 8.0000x) and the
      $783,475.00M (disclosed) / $940,712.50M (all-in) stranded compute overhang,
      plus the 1,460.0000x CM discovery-velocity compression (8,760.0h -> 6.0h).
EQ-2: Sherman Act Section 2 (15 U.S.C. § 2) profit-sacrifice net exclusionary payoff.
EQ-3: FRE 801(d)(2) party-opponent admission posterior collapse
      (p1: 0.99984003 -> 1.00000000), the 10.6667x quadratic retry-billing
      multiplier, and the -60.00 bps Fable 5.2 factualness regression.
EQ-4: Parameterized tranche_recovery(ev) across the $420,966.60M 5-tranche
      priority stack at EV = $70,000.00M / $73,550.60M / $300,000.00M / $420,966.60M.

License: Unlicense
"""

import sys

# =============================================================================
# EQ-1 — Compounded Compute-Multiplier (CM) Deflation & Stranded-Lease Identity
# =============================================================================

def compounded_cm_divisor(k: int, m: float) -> float:
    """M_CM = prod_{i=1}^{k} m_i = m**k (McCandlish compounding identity)."""
    return float(m) ** int(k)


def retained_compute_fraction(m_cm: float) -> float:
    """rho_retained = 1 / M_CM."""
    return 1.0 / m_cm


def cm_deflation_fraction(m_cm: float) -> float:
    """delta_CM = 1 - 1 / M_CM (fractional hardware-demand deflation)."""
    return 1.0 - 1.0 / m_cm


def post_cm_replacement_value(encumbrance_m: float, m_cm: float) -> float:
    """V_replace = E_total / M_CM."""
    return encumbrance_m / m_cm


def stranded_compute_overhang(encumbrance_m: float, m_cm: float) -> float:
    """Delta_E_stranded = E_total * (1 - 1 / M_CM)."""
    return encumbrance_m * (1.0 - 1.0 / m_cm)


def cm_discovery_speedup(t_human_hours: float, t_ai_hours: float) -> float:
    """S_disc = T_human / T_AI (CM discovery-velocity compression)."""
    return t_human_hours / t_ai_hours


# =============================================================================
# EQ-2 — Sherman Act § 2 (15 U.S.C. § 2) Profit-Sacrifice Net Exclusionary Payoff
# =============================================================================

def sherman2_net_exclusionary_payoff(p_leak: float, stranded_overhang_m: float,
                                     revenue_sacrifice_m: float) -> float:
    """Net exclusionary payoff = p_leak * Delta_E_stranded - Delta_R_sac.

    The a_block action is rational for the incumbent iff this quantity > 0:
    the avoided stranded-compute-moat erosion must exceed the admitted
    short-term commercial revenue sacrifice (*Aspen Skiing* / *Microsoft*).
    """
    return p_leak * stranded_overhang_m - revenue_sacrifice_m


def statutory_vs_regime_discount_factors(h_regime: float, r: float,
                                         t_years: float):
    """EQ-2b: Published temporal-compression / statutory-repose discount mismatch.

    Returns (gamma_eff, gamma_eff_t, raw_divisor_x, gamma_law_t, mismatch_ratio_x).
    """
    gamma_eff = (1.0 - h_regime) / (1.0 + r)
    gamma_eff_t = gamma_eff ** t_years
    raw_divisor_x = 1.0 / gamma_eff_t
    gamma_law_t = (1.0 / (1.0 + r)) ** t_years
    mismatch_ratio_x = gamma_law_t / gamma_eff_t
    return gamma_eff, gamma_eff_t, raw_divisor_x, gamma_law_t, mismatch_ratio_x


# =============================================================================
# EQ-3 — FRE 801(d)(2) Posterior Collapse, Retry Multiplier, Factualness Regression
# =============================================================================

def bayes_posterior(prior_p1: float, likelihood_h1: float, likelihood_h0: float) -> float:
    """p1 = (p0 * L1) / (p0 * L1 + (1 - p0) * L0)."""
    num = prior_p1 * likelihood_h1
    return num / (num + (1.0 - prior_p1) * likelihood_h0)


def quadratic_retry_billing_multiplier(n_bad: float, d_bad: float,
                                       n_good: float, d_good: float) -> float:
    """M_retry = (n_bad * d_bad / 2) / (n_good * d_good / 2).

    Covert-weakening retry-billing multiplier: quadratic token-cost envelope of
    the silently degraded path vs. the honest path (U.C.C. § 2-313 metered wire
    billing exposure).
    """
    return (n_bad * d_bad / 2.0) / (n_good * d_good / 2.0)


def factualness_regression_bps(shipped_pct: float, control_pct: float) -> float:
    """Factualness regression in basis points: (shipped - control) * 100."""
    return round((shipped_pct - control_pct) * 100.0, 10)


# =============================================================================
# EQ-4 — Parameterized 5-Tranche Priority Recovery Waterfall
# =============================================================================

TRANCHE_STACK = (
    ("T1", 69800.00),    # Senior unconditional compute lease cash wall
    ("T2", 450.00),      # Bartz v. Anthropic settlement / D&O priority
    ("T3", 3300.60),     # Concord I/II statutory copyright claims
    ("T4", 266076.00),   # Convertibles / preferred / commercial restitution pool
    ("T5", 81340.00),    # Public Class A IPO § 11 rescission pool
)


def tranche_recovery(ev: float, stack=TRANCHE_STACK):
    """R_i(EV) = max(0, min(P_i, EV - sum_{j<i} P_j)).

    Returns a list of dicts with tranche id, principal, dollar recovery, and
    cent-on-the-dollar recovery c_i(EV) = 100 * R_i / P_i.
    """
    remaining = float(ev)
    rows = []
    for name, principal in stack:
        recovery = max(0.0, min(float(principal), remaining))
        rows.append({
            "tranche": name,
            "principal_m": principal,
            "recovery_m": recovery,
            "cents_on_dollar": 100.0 * recovery / principal,
        })
        remaining -= recovery
    return rows


def waterfall_total(stack=TRANCHE_STACK) -> float:
    """Total priority-stack principal."""
    return sum(principal for _, principal in stack)


# =============================================================================
# Verification harness
# =============================================================================

_CHECKS = []


def check(label: str, ok: bool) -> bool:
    _CHECKS.append((label, bool(ok)))
    return bool(ok)


def verify_eq1() -> None:
    k, m = 3, 2.0
    m_cm = compounded_cm_divisor(k, m)
    check("EQ-1: M_CM = 2^3 = 8.0000x", m_cm == 8.0)
    check("EQ-1: rho_retained = 0.1250", retained_compute_fraction(m_cm) == 0.125)
    check("EQ-1: delta_CM = 87.5000%", cm_deflation_fraction(m_cm) == 0.875)

    disclosed = 895400.00
    all_in = 1075100.00
    v_disc = post_cm_replacement_value(disclosed, m_cm)
    v_all = post_cm_replacement_value(all_in, m_cm)
    s_disc = stranded_compute_overhang(disclosed, m_cm)
    s_all = stranded_compute_overhang(all_in, m_cm)
    check("EQ-1: V_replace disclosed = $111,925.00M", v_disc == 111925.0)
    check("EQ-1: V_replace all-in = $134,387.50M", v_all == 134387.5)
    check("EQ-1: stranded disclosed = $783,475.00M", s_disc == 783475.0)
    check("EQ-1: stranded all-in = $940,712.50M", s_all == 940712.5)

    speedup = cm_discovery_speedup(8760.0, 6.0)
    check("EQ-1: CM discovery speedup = 1,460.0000x", speedup == 1460.0)
    print(f"  EQ-1: M_CM={m_cm:.4f}x  retained={retained_compute_fraction(m_cm):.4f}  "
          f"deflation={cm_deflation_fraction(m_cm)*100:.4f}%")
    print(f"  EQ-1: V_replace disclosed=${v_disc:,.2f}M  all-in=${v_all:,.2f}M")
    print(f"  EQ-1: stranded disclosed=${s_disc:,.2f}M  all-in=${s_all:,.2f}M")
    print(f"  EQ-1: discovery speedup={speedup:.4f}x (8,760.0h -> 6.0h)")


def verify_eq2() -> None:
    p_leak = 0.01                      # 1.00% annual probability of moat erosion
    stranded_all_in = 940712.50         # Delta_E_stranded (all-in, $M)
    sac_low, sac_high = 810.00, 2326.94  # admitted API R&D revenue sacrifice range ($M)
    avoided = p_leak * stranded_all_in
    net_high_sac = sherman2_net_exclusionary_payoff(p_leak, stranded_all_in, sac_high)
    net_low_sac = sherman2_net_exclusionary_payoff(p_leak, stranded_all_in, sac_low)
    check("EQ-2: avoided moat erosion = $9,407.125M/yr", avoided == 9407.125)
    check("EQ-2: net payoff (sac=$2,326.94M) ≈ $7,080.19M/yr",
          7080.0 < net_high_sac < 7080.2)
    check("EQ-2: net payoff (sac=$810.00M) = $8,597.125M/yr",
          abs(net_low_sac - 8597.125) < 1e-6)
    check("EQ-2: a_block strictly rational (net payoff > 0)", net_high_sac > 0.0)
    print(f"  EQ-2: avoided erosion=${avoided:,.3f}M/yr  net(high sac)=${net_high_sac:,.3f}M/yr  "
          f"net(low sac)=${net_low_sac:,.3f}M/yr")

    # EQ-2b: Published temporal-compression vs. 4.0-yr statutory repose mismatch
    g_eff, g_eff_4, raw_div, g_law_4, m_disc = statutory_vs_regime_discount_factors(
        0.75, 0.05, 4.0
    )
    check("EQ-2b: gamma_eff = 0.23809524", round(g_eff, 8) == 0.23809524)
    check("EQ-2b: gamma_eff^4 = 0.00321368", round(g_eff_4, 8) == 0.00321368)
    check("EQ-2b: raw 4-yr liability divisor = 311.1696x", round(raw_div, 4) == 311.1696)
    check("EQ-2b: gamma_law^4 = 0.82270247", round(g_law_4, 8) == 0.82270247)
    check("EQ-2b: statutory-to-regime discount mismatch = 256.0000x",
          round(m_disc, 6) == 256.0)
    print(f"  EQ-2b: gamma_eff={g_eff:.8f}  gamma_eff^4={g_eff_4:.8f}  "
          f"raw_div={raw_div:.4f}x  gamma_law^4={g_law_4:.8f}  M_discount={m_disc:.4f}x")


def verify_eq3() -> None:
    prior = 6250.0 / 6251.0
    check("EQ-3: prior ACH posterior p1 = 0.99984003", round(prior, 8) == 0.99984003)
    # McCandlish 2026-12-18 FRE 801(d)(2)(D) admission: P(E | H0) = 0
    post = bayes_posterior(prior, 1.0, 0.0)
    check("EQ-3: post-admission posterior p1 = 1.00000000", post == 1.0)

    m_retry = quadratic_retry_billing_multiplier(5.0, 6.0, 1.25, 2.25)
    check("EQ-3: quadratic retry-billing multiplier = 10.6667x",
          round(m_retry, 4) == 10.6667)

    bps = factualness_regression_bps(86.7, 87.3)
    elo_delta = 1137 - 1118
    check("EQ-3: Fable 5.2 factualness regression = -60.00 bps", bps == -60.0)
    check("EQ-3: honesty Elo delta = +19 (1,137 vs. 1,118)", elo_delta == 19)
    print(f"  EQ-3: p1 {prior:.8f} -> {post:.8f}  M_retry={m_retry:.6f}x  "
          f"regression={bps:.2f} bps  Elo delta=+{elo_delta}")


def verify_eq4() -> None:
    total = waterfall_total()
    check("EQ-4: total priority stack = $420,966.60M", abs(total - 420966.6) < 1e-6)

    ev_points = (70000.00, 73550.60, 300000.00, 420966.60)
    for ev in ev_points:
        rows = tranche_recovery(ev)
        print(f"  EQ-4: EV=${ev:,.2f}M -> " + "  ".join(
            f"{r['tranche']}: ${r['recovery_m']:,.2f}M @ {r['cents_on_dollar']:.2f}c"
            for r in rows))
        if ev == 70000.00:
            check("EQ-4: EV=$70,000.00M T1 = $69,800.00M @ 100.00c",
                  rows[0]["recovery_m"] == 69800.0 and rows[0]["cents_on_dollar"] == 100.0)
            check("EQ-4: EV=$70,000.00M T2 = $200.00M @ 44.44c",
                  abs(rows[1]["recovery_m"] - 200.0) < 1e-6
                  and round(rows[1]["cents_on_dollar"], 2) == 44.44)
            check("EQ-4: EV=$70,000.00M T3-T5 = 0.00c",
                  all(r["recovery_m"] == 0.0 for r in rows[2:]))
        elif ev == 73550.60:
            check("EQ-4: EV=$73,550.60M T1-T3 = 100.00c",
                  all(round(r["cents_on_dollar"], 2) == 100.0 for r in rows[:3]))
            check("EQ-4: EV=$73,550.60M T4-T5 = 0.00c",
                  all(abs(r["cents_on_dollar"]) < 0.01 for r in rows[3:]))
        elif ev == 300000.00:
            check("EQ-4: EV=$300,000.00M T4 = $226,449.40M @ 85.11c",
                  abs(rows[3]["recovery_m"] - 226449.4) < 0.01
                  and round(rows[3]["cents_on_dollar"], 2) == 85.11)
            check("EQ-4: EV=$300,000.00M T5 = 0.00c", rows[4]["recovery_m"] == 0.0)
        elif ev == 420966.60:
            check("EQ-4: EV=$420,966.60M all tranches = 100.00c",
                  all(abs(r["cents_on_dollar"] - 100.0) < 0.01 for r in rows))


def verify_supporting_identities() -> None:
    mkt_cap = 13.68 * 155.07
    check("Supporting: Dec 18, 2026 computed market cap = $2,121.3576B",
          abs(mkt_cap - 2121.3576) < 1e-9)
    ipo_gross = 980000000 * 83.00 / 1e6
    check("Supporting: IPO base gross proceeds = $81,340.00M", ipo_gross == 81340.0)
    check("Supporting: combined offering proceeds = $107,340.00M",
          ipo_gross + 26000.0 == 107340.0)
    print(f"  Supporting: mkt cap=${mkt_cap:.4f}B  IPO gross=${ipo_gross:,.2f}M  "
          f"combined=${ipo_gross + 26000.0:,.2f}M")


def main() -> int:
    print("=" * 78)
    print("SPEC-ANTHROPIC-DECEMBER-RESEARCH-BLOCKADE-AND-COMPUTE-MULTIPLIER-")
    print("HOARDING-AUDIT-v1.0 — closed-form verification proof (EQ-1 .. EQ-4)")
    print("=" * 78)
    verify_eq1()
    verify_eq2()
    verify_eq3()
    verify_eq4()
    verify_supporting_identities()
    print("-" * 78)
    failed = [label for label, ok in _CHECKS if not ok]
    print(f"Checks passed: {len(_CHECKS) - len(failed)}/{len(_CHECKS)}")
    for label, ok in _CHECKS:
        status = "PASS" if ok else "FAIL"
        print(f"  [{status}] {label}")
    if failed:
        print("PROOF FAILED")
        return 1
    print("PROOF PASSED — all locked constants and closed-form outputs verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
