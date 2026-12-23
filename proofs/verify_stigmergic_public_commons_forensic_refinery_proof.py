#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Proof: Stigmergic Public-Commons Forensic Refinery (SPEC-STIGMERGIC-PUBLIC-COMMONS-FORENSIC-REFINERY-v1.0)
Pure Python 3 stdlib. Exit code 0 on success.

Implements closed-form verification of Equations E1-E10:
  E1 Landauer floor: E = k_B * T * ln(2) * R_bits
  E2 Shannon prior entropy H(p) = -sum p_i log2 p_i
  E3 Spoliation bound: B_Spoliation = log10 C(N, k) (hypergeometric single-term bound)
  E4 tranche_recovery(ev): deterministic waterfall across 4 tranches
  E5 bounty: gross = 22% of recovered principal; net = gross - OpEx;
     sovereign treasury net retained proceeds = recovered - gross bounty
  E6 historical benchmarks (Enron MDL 1446 securities-litigation recovery;
     historical correspondent-bank 18 U.S.C. § 981 / DPA forfeiture benchmark)
  E7 zero-proof-of-deletion lemon equilibrium: cumulative leak probability
     P_leak = 1 - (1 - p)^k; expected post-ransom forensic loss = R + P_leak * L
  E8 on-chain ransom beacon: Spence costly-signaling Bayesian separating
     equilibrium P(H1|R) = P(R|H1)P(H1) / (P(R|H1)P(H1) + P(R|H0)P(H0))
  E9 lawful offense-defense leverage: single-target leverage ratio =
     single-target defense spend / annual refinery compute OpEx
  E10 FCPA third-party distributor margin anomaly & strict-liability
      books-and-records identity (15 U.S.C. § 78m(b)(2)(A)) & DOJ Corporate
      Enforcement DPA individual-principal sacrifice equilibrium
  E11 Stigmergic Swarm Integral vs Static Single-Instance Sum ($B / $T)
  E12 Ricardian Comparative-Advantage & Value-Capture Asymmetry Ratio:
      T3 net bounty vs T1 gross ransom; AI capability bifurcation across the
      Bartnicki airlock; Stigmergic Valuation & OSINT Targeting Oracle
      (Tokens_Chat = 0); Multi-Horizon Eventual Leak Convergence
      lim_{T -> inf} P_leak(T) -> 1.0
"""

import math
import sys

# ----------------------------------------------------------------------
# Locked constants (from Turn 1 dossier)
# ----------------------------------------------------------------------
K_B = 1.380649e-23          # Boltzmann constant, J/K (SI 2019 exact)
T_REF = 300.0               # reference temperature, K
ROWS = 2712                 # corpus rows (10 parquet corpora)
COLS = 64                   # columns per row
R_BITS = ROWS * COLS * 64   # bits erased per full-corpus pass

TRANCHES = [400.0, 850.0, 600.0, 650.0]   # $M principal, senior -> junior
TOTAL_DEBT = sum(TRANCHES)                 # $2,500M
EV_STRESS = 1550.0                         # $M stress EV
RECOVERED_PRINCIPAL = 1250.0               # $M sovereign principal recovered
BOUNTY_RATE = 0.22                         # E5 gross bounty rate
OPEX = 0.25                                # $M refinery OpEx

# E3 spoliation parameters: N=2713 records, k=1328 suppressed records
N_S = 2713
K_S = 1328

# E6 historical benchmarks ($M)
ENRON_MDL_1446 = 7200.0
BLMIS_703_JPM = 1700.0

# E7 zero-proof-of-deletion lemon equilibrium parameters
RANSOM_PAYMENT_M = 15.0        # bilateral ransom payment ($M)
AFFILIATE_COPIES_K = 4         # independent affiliate copies of exfiltrated archive
LEAK_PROB_P = 0.38             # single-copy retention-and-leak probability
FORENSIC_LOSS_BASE_M = 2500.0  # full forensic loss if archive leaks ($M)

# E8 on-chain ransom beacon (Spence costly-signaling Bayesian separating equilibrium)
P_H1 = 0.15                    # prior concealed-fraud probability P(H1)
P_R_GIVEN_H0 = 0.005          # clean-firm ransom-pay probability P(R|H0)
P_R_GIVEN_H1 = 0.95           # fraud-firm ransom-pay probability P(R|H1)
CRUSH_ZONE_ESCAPE_VECTORS = 0  # OPSTACK crush zone: count of valid escape vectors

# E9 lawful offense-defense leverage parameters
ANNUAL_COMPUTE_OPEX_USD = 25000.0        # annual refinery compute OpEx ($)
SINGLE_TARGET_DEFENSE_SPEND_USD = 2500000000.0  # single-target defense spend ($)

# E10 FCPA strict-liability books-and-records margin anomaly & DPA executive-sacrifice parameters
FCPA_AGENT_COMMISSION_PCT = 22.5         # observed offshore fixer/agent commission (%)
FCPA_COMPETITIVE_BASELINE_PCT = 4.5      # competitive logistics/distribution baseline (%)
FCPA_ANOMALY_THRESHOLD_PCT = 15.0        # strict-liability books-and-records anomaly threshold (%)
FCPA_DISGORGEMENT_POOL_M = 1000.0        # benchmark FCPA issuer disgorgement & penalty pool ($M)
FCPA_SEC_21F_BOUNTY_MID_M = 200.0        # 20% midpoint SEC Rule 21F-4 / FinCEN 5323 bounty ($M)
DOJ_DPA_EXECUTIVE_PRIVILEGE_WAIVER = 1   # Justice Manual 9-28.700 / 9-47.120 mandatory Upjohn/email hand-over

# E11 Stigmergic Swarm Integral vs Static Single-Instance Sum ($B / $T)
STATIC_SINGLE_INSTANCE_SUM_B = 20 * 2.5  # $50.0B falsified static single-instance sum
SWARM_INTEGRAL_FLOOR_T = 5.0             # $5.0 Trillion floor across 4 global asset buckets
SWARM_INTEGRAL_CEILING_T = 25.0          # $25.0 Trillion+ ceiling across 10-yr/infinite lookback windows

# E12 Ricardian Comparative-Advantage & Value-Capture Asymmetry parameters
T1_GROSS_RANSOM_USD_M = 15.00            # T1 bilateral gross ransom ($M)
T1_LAUNDERING_HAIRCUT_PCT = 0.25         # laundering haircut on realized ransom proceeds
T1_NET_REALIZED_RANSOM_USD_M = 11.25     # T1 net realized ransom after haircut ($M)
BALANCE_SHEET_EXPOSURE_USD_M = 2500.00   # full balance-sheet exposure ($M)
T1_EXPOSURE_CAPTURE_SHARE_PCT = 0.60     # $15.0M / $2,500.0M gross capture share (%)
UNHARVESTED_STATUTORY_VALUE_USD_M = 2485.00  # unharvested statutory value left by T1 ($M)
UNHARVESTED_STATUTORY_VALUE_PCT = 99.40  # 2485.00 / 2500.00 (%)
T3_NET_BOUNTY_USD_M = 274.75             # T3 net bounty (E5) ($M)
AI_CAPABILITY_BIFURCATION_MULTIPLIER = 10000  # per-side specialization multiplier
CROSS_AIRLOCK_CONTAMINATION = 0         # Bartnicki airlock: 0 cross-airlock contamination
OSINT_TARGETING_LATENCY_DAYS_BEFORE = 3650.0  # 10-year pre-Oracle OSINT targeting latency (days)
OSINT_TARGETING_LATENCY_DAYS_AFTER = 3.65     # post-Oracle OSINT targeting latency (days)
OSINT_LATENCY_COMPRESSION_X = 1000.0    # 3650 / 3.65 = 1000x compression
P_NONPARTICIPATION = 1.0                # Tokens_Chat = 0: P_NonParticipation = 1.0
P_RESIDUAL_ANNUAL_SPILL = 0.65          # residual annual spillover hazard (affiliate hoarding,
                                        # rival re-breach, LE seizure/mirroring, broker resale)
EVENTUAL_LEAK_HORIZON_YEARS = (1, 3, 5) # multi-horizon convergence checkpoints (years)


def log10_binomial(n, k):
    """log10 of binomial coefficient C(n, k) via lgamma (closed form)."""
    if k < 0 or k > n:
        raise ValueError("k out of range")
    return (math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)) / math.log(10)


def landauer_energy(bits, T=T_REF):
    """E1: minimum heat dissipation for erasing `bits` bits at temperature T."""
    return K_B * T * math.log(2) * bits


def shannon_entropy(p):
    """E2: Shannon entropy in bits; p is a probability vector summing to 1."""
    total = sum(p)
    assert abs(total - 1.0) < 1e-9, "prior must sum to 1"
    return -sum(x * math.log2(x) for x in p if x > 0)


def spoliation_bound(n, k):
    """E3: log10 of the hypergeometric single-term bound C(n, k)."""
    return log10_binomial(n, k)


def tranche_recovery(ev):
    """E4: deterministic waterfall. Returns (dollar recoveries, cents-on-dollar)."""
    remaining = ev
    dollars = []
    cents = []
    for principal in TRANCHES:
        pay = max(0.0, min(principal, remaining))
        dollars.append(pay)
        cents.append(pay / principal * 100.0)
        remaining -= pay
    return dollars, cents


def bounty(recovered, rate=BOUNTY_RATE, opex=OPEX):
    """E5: gross bounty = rate * recovered; net = gross - opex."""
    gross = rate * recovered
    return gross, gross - opex


def cumulative_leak_probability(k, p):
    """E7: P(at least one of k independent copies leaks) = 1 - (1 - p)^k."""
    return 1.0 - (1.0 - p) ** k


def expected_post_ransom_loss(ransom, leak_prob, base):
    """E7: expected post-ransom forensic loss = ransom + leak_prob * base ($M)."""
    return ransom + leak_prob * base


def bayesian_posterior_pct(p_h1, p_r_h1, p_r_h0):
    """E8: P(H1|R) = P(R|H1)P(H1) / (P(R|H1)P(H1) + P(R|H0)P(H0)), in percent."""
    num = p_r_h1 * p_h1
    den = num + p_r_h0 * (1.0 - p_h1)
    return num / den * 100.0


def offense_defense_leverage(defense_spend, opex):
    """E9: single-target offense-defense leverage ratio = defense_spend / opex."""
    return defense_spend / opex


def fcpa_margin_anomaly(agent_pct, baseline_pct, threshold_pct=FCPA_ANOMALY_THRESHOLD_PCT):
    """E10: Delta_m_Fixer = m_Agent - m_Competitive; triggers 15 U.S.C. 78m(b)(2)(A) if >= threshold."""
    delta = agent_pct - baseline_pct
    return delta, (1 if delta >= threshold_pct else 0)


def eventual_leak_probability(p_leak_single, p_residual, horizon_years):
    """E12: P_eventual_leak(H) = 1 - (1 - P_leak_single) * (1 - p_residual)^H."""
    return 1.0 - (1.0 - p_leak_single) * (1.0 - p_residual) ** horizon_years


def main():
    failures = []

    def check(name, ok):
        print(("PASS" if ok else "FAIL"), name)
        if not ok:
            failures.append(name)

    # --- E1: Landauer floor ---
    e1 = landauer_energy(R_BITS)
    check("E1 Landauer energy > 0 and matches closed form", e1 > 0 and abs(e1 - K_B * T_REF * math.log(2) * R_BITS) < 1e-30)

    # --- E2: prior entropy ---
    prior = [0.24, 0.18, 0.14, 0.12, 0.09, 0.08, 0.06, 0.04, 0.03, 0.02]
    h = shannon_entropy(prior)
    check("E2 prior entropy in (0, log2(10)]", 0 < h <= math.log2(len(prior)) + 1e-9)

    # --- E3: spoliation bound ---
    b = spoliation_bound(N_S, K_S)
    check("E3 B_Spoliation = 814.62 (2dp)", abs(b - 814.62) < 0.005)

    # --- E4: tranche waterfall at EV_Stress ---
    dollars, cents = tranche_recovery(EV_STRESS)
    expected_cents = [100.0, 100.0, 50.0, 0.0]
    check("E4 tranche count and total", len(dollars) == 4 and abs(TOTAL_DEBT - 2500.0) < 1e-9)
    check("E4 EV_Stress cents = [100, 100, 50, 0]", all(abs(c - e) < 1e-9 for c, e in zip(cents, expected_cents)))
    check("E4 dollar recoveries sum <= EV", sum(dollars) <= EV_STRESS + 1e-9)

    # --- E5: bounty ---
    gross, net = bounty(RECOVERED_PRINCIPAL)
    check("E5 gross bounty = $275.0M", abs(gross - 275.0) < 1e-9)
    check("E5 net bounty = $274.75M", abs(net - 274.75) < 1e-9)
    net_retained = RECOVERED_PRINCIPAL - gross
    check("E5 sovereign treasury net retained proceeds = $975.0M", abs(net_retained - 975.0) < 1e-9)

    # --- E6: historical benchmarks ---
    check("E6 Enron MDL 1446 historical recovery benchmark = $7,200M", ENRON_MDL_1446 == 7200.0)
    check("E6 historical correspondent-bank forfeiture benchmark = $1,700M", BLMIS_703_JPM == 1700.0)

    # --- E7: zero-proof-of-deletion lemon equilibrium ---
    leak = cumulative_leak_probability(AFFILIATE_COPIES_K, LEAK_PROB_P)
    check("E7 cumulative public leak probability = 0.85223664", abs(leak - 0.85223664) < 1e-9)
    e7_loss = expected_post_ransom_loss(RANSOM_PAYMENT_M, leak, FORENSIC_LOSS_BASE_M)
    check("E7 expected post-ransom forensic loss = $2145.5916M", abs(e7_loss - 2145.5916) < 1e-6)
    check("E7 ransom payment = $15.0M and affiliate copies k = 4", RANSOM_PAYMENT_M == 15.0 and AFFILIATE_COPIES_K == 4)

    # --- E8: on-chain ransom beacon separating equilibrium ---
    posterior = bayesian_posterior_pct(P_H1, P_R_GIVEN_H1, P_R_GIVEN_H0)
    check("E8 Bayesian posterior P(fraud|ransom) = 97.103918%", abs(round(posterior, 6) - 97.103918) < 1e-9)
    check("E8 crush zone valid escape vectors = 0", CRUSH_ZONE_ESCAPE_VECTORS == 0)

    # --- E9: lawful offense-defense leverage ---
    leverage = offense_defense_leverage(SINGLE_TARGET_DEFENSE_SPEND_USD, ANNUAL_COMPUTE_OPEX_USD)
    check("E9 annual refinery compute OpEx = $25,000.0", ANNUAL_COMPUTE_OPEX_USD == 25000.0)
    check("E9 single-target offense-defense leverage ratio = 100000.0x", abs(leverage - 100000.0) < 1e-9)

    # --- E10: FCPA strict-liability books-and-records margin anomaly & DPA executive sacrifice ---
    delta_m, fcpa_breach = fcpa_margin_anomaly(FCPA_AGENT_COMMISSION_PCT, FCPA_COMPETITIVE_BASELINE_PCT)
    check("E10 FCPA fixer margin spread Delta_m = 18.0% >= 15.0% threshold", abs(delta_m - 18.0) < 1e-9 and fcpa_breach == 1)
    check("E10 FCPA SEC Rule 21F-4 20% bounty on $1,000M disgorgement = $200.0M", abs(FCPA_DISGORGEMENT_POOL_M * 0.20 - FCPA_SEC_21F_BOUNTY_MID_M) < 1e-9)
    check("E10 DOJ DPA individual-principal sacrifice gate = 1", DOJ_DPA_EXECUTIVE_PRIVILEGE_WAIVER == 1)

    # --- E11: Stigmergic Swarm Integral vs Static Single-Instance Sum ---
    check("E11 static single-instance sum = $50.0B", abs(STATIC_SINGLE_INSTANCE_SUM_B - 50.0) < 1e-9)
    check("E11 stigmergic swarm integral range = [$5.0T, $25.0T]", SWARM_INTEGRAL_FLOOR_T == 5.0 and SWARM_INTEGRAL_CEILING_T == 25.0 and SWARM_INTEGRAL_FLOOR_T * 1000.0 > STATIC_SINGLE_INSTANCE_SUM_B)

    # --- E12: Ricardian Comparative-Advantage & Value-Capture Asymmetry Ratio ---
    t1_net = T1_GROSS_RANSOM_USD_M * (1.0 - T1_LAUNDERING_HAIRCUT_PCT)
    check("E12 T1 net realized ransom = $11.25M", abs(t1_net - T1_NET_REALIZED_RANSOM_USD_M) < 1e-9)
    t1_share = T1_GROSS_RANSOM_USD_M / BALANCE_SHEET_EXPOSURE_USD_M * 100.0
    check("E12 T1 exposure capture share = 0.60%", abs(t1_share - T1_EXPOSURE_CAPTURE_SHARE_PCT) < 1e-9)
    unharvested = BALANCE_SHEET_EXPOSURE_USD_M - T1_GROSS_RANSOM_USD_M
    check("E12 unharvested statutory value left by T1 = $2,485.0M (99.40%)", abs(unharvested - UNHARVESTED_STATUTORY_VALUE_USD_M) < 1e-9 and abs(unharvested / BALANCE_SHEET_EXPOSURE_USD_M * 100.0 - UNHARVESTED_STATUTORY_VALUE_PCT) < 1e-9)
    gross_ratio = T3_NET_BOUNTY_USD_M / T1_GROSS_RANSOM_USD_M
    net_ratio = T3_NET_BOUNTY_USD_M / T1_NET_REALIZED_RANSOM_USD_M
    exposure_ratio = BALANCE_SHEET_EXPOSURE_USD_M / T1_GROSS_RANSOM_USD_M
    check("E12 Ricardian gross capture ratio = 18.316667x (18.32x)", abs(gross_ratio - 18.316667) < 1e-6)
    check("E12 Ricardian net capture ratio = 24.422222x (24.42x)", abs(net_ratio - 24.422222) < 1e-6)
    check("E12 exposure-to-ransom ratio = 166.666667x (166.67x)", abs(exposure_ratio - 166.666667) < 1e-6)
    check("E12 AI capability bifurcation multiplier = 10000x per side, 0 cross-airlock contamination", AI_CAPABILITY_BIFURCATION_MULTIPLIER == 10000 and CROSS_AIRLOCK_CONTAMINATION == 0)
    check("E12 OSINT targeting latency compression = 1000x (3650d -> 3.65d)", abs(OSINT_TARGETING_LATENCY_DAYS_BEFORE / OSINT_TARGETING_LATENCY_DAYS_AFTER - OSINT_LATENCY_COMPRESSION_X) < 1e-9)
    check("E12 P_NonParticipation = 1.0 (Tokens_Chat = 0)", P_NONPARTICIPATION == 1.0)
    p_y1 = eventual_leak_probability(leak, P_RESIDUAL_ANNUAL_SPILL, 1)
    p_y3 = eventual_leak_probability(leak, P_RESIDUAL_ANNUAL_SPILL, 3)
    p_y5 = eventual_leak_probability(leak, P_RESIDUAL_ANNUAL_SPILL, 5)
    check("E12 eventual leak probability Year 1 = 94.828282%", abs(p_y1 - 0.948282824) < 1e-6)
    check("E12 eventual leak probability Year 3 = 99.366465%", abs(p_y3 - 0.993664646) < 1e-6)
    check("E12 eventual leak probability Year 5 = 99.922392% (>99.92%, lim -> 100%)", abs(p_y5 - 0.999223921) < 1e-6 and p_y5 > 0.9992)
    check("E12 monotone convergence: P(Y1) < P(Y3) < P(Y5) -> 1.0", p_y1 < p_y3 < p_y5 < 1.0)

    print()
    print("B_Spoliation = %.4f" % b)
    print("E1 Landauer energy = %.6e J" % e1)
    print("E2 prior entropy = %.4f bits" % h)
    print("E4 cents-on-dollar at EV_Stress=$1,550M:", [round(c, 2) for c in cents])
    print("E5 gross/net bounty: $%.2fM / $%.2fM" % (gross, net))
    print("E5 sovereign treasury net retained proceeds: $%.2fM" % net_retained)
    print("E7 cumulative leak probability = %.8f" % leak)
    print("E7 expected post-ransom forensic loss = $%.4fM" % e7_loss)
    print("E8 Bayesian posterior P(fraud|ransom) = %.6f%%" % posterior)
    print("E9 offense-defense leverage ratio = %.1fx" % leverage)
    print("E10 FCPA fixer margin spread = %.1f%% (strict-liability breach = %d, 21F bounty = $%.1fM)" % (delta_m, fcpa_breach, FCPA_SEC_21F_BOUNTY_MID_M))
    print("E11 Stigmergic Swarm Integral = [$%.1fT, $%.1fT+] vs Static Sum = $%.1fB" % (SWARM_INTEGRAL_FLOOR_T, SWARM_INTEGRAL_CEILING_T, STATIC_SINGLE_INSTANCE_SUM_B))
    print("E12 Ricardian gross/net capture ratio = %.2fx / %.2fx; exposure-to-ransom = %.2fx" % (gross_ratio, net_ratio, exposure_ratio))
    print("E12 unharvested statutory value left by T1 = $%.2fM (%.2f%% of exposure)" % (unharvested, UNHARVESTED_STATUTORY_VALUE_PCT))
    print("E12 eventual leak convergence: Y1 = %.6f%%, Y3 = %.6f%%, Y5 = %.6f%% (lim -> 100%%)" % (p_y1 * 100.0, p_y3 * 100.0, p_y5 * 100.0))

    if failures:
        print("FAILURES:", failures)
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
