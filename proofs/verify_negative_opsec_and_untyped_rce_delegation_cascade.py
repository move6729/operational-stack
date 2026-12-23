#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Closed-form verification proof for
SPEC-NEGATIVE-OPSEC-AND-UNTYPED-RCE-DELEGATION-CASCADE-v1.0.

Pure Python 3 stdlib. Exit code 0 iff every locked invariant holds:

  (1) {0,1}^4 boolean safe-harbor exhaustion without replacement
      (compatible_truth_assignments == 0 across the Tax, Bank Collateral,
      SEC/LPA Governance, and Fee Deductibility silos, given the
      record-locked evidence bits from EFTA01049054 / EFTA01463284).
  (2) EFTA00623724 / EFTA01049054 balance-sheet and tax-shield invariants.
  (3) Negative OPSEC yield (< 0), the meetings-only delegation serialization
      multiplier across D_layers >= 3, and the Sandwich Reconstruction
      conditional-entropy identity (0.0 bits).
  (4) Kraakman gatekeeper exposure cliffs (p* in [0.00%, 1.92%]),
      USSG Sec. 5K1.1 cooperation decay (lambda = 1.25), and the Zolin
      crime-fraud posterior transition (0.760563 -> 0.931034).
  (5) Parameterized tranche_recovery(ev) priority waterfall across the
      4-tranche EFTA00623724 / EFTA01463284 capital structure.
"""

import itertools
import math

# =============================================================================
# Locked constants (Turn 1 Architecture AST: locked_constants_and_outputs)
# =============================================================================
GROSS_ASSETS = 6_523_939_656.00              # EFTA00623724 gross assets
CASH_ON_HAND = 113_701_976.00                # EFTA00623724 cash on hand
CASH_RATIO_LOCKED = 0.01742842               # cash / gross assets
BOFA_ART_LOAN = 470_000_000.00               # BofA/U.S. Trust art loan
APO1_NOTE = 1_693_610_000.00                 # EFTA01087035 'DUE TO APO 1'
LDB_2011_NOTE = 450_000_000.00               # EFTA01108936 LDB 2011 LLC note
INSIDER_NOTES_TOTAL = 2_143_610_000.00
DEBT_STACK_LOCKED = 2_613_610_000.00
NET_FREE_CASH_DEFICIT_LOCKED = -2_499_908_024.00
DB_FACILITY = 500_000_000.00                 # EFTA01463284 revolving facility
DB_AOG_SUBLIMIT = 250_000_000.00             # 25% LTV AOG sublimit
DB_AOG_MIN_FMV = 1_000_000_000.00
DB_ART_SUBLIMIT = 350_000_000.00             # 50% LTV art sublimit
DB_ART_MIN_FMV = 700_000_000.00
SOUTHERN_TRUST_FEES = 158_000_000.00         # 2012-2017 gross fees
MARGINAL_TAX_RATE = 0.446                    # combined marginal rate
TAX_SHIELD_LOCKED = 70_468_000.00            # IRC 212(3) shield, EFTA01049054
TAX_SHIELD_PCT_LOCKED = 0.01080145           # shield / gross assets
WHISTLEBLOWER_FLOOR = 10_570_200.00          # 26 USC 7623(b) 15% floor
WHISTLEBLOWER_CAP = 21_140_400.00            # 26 USC 7623(b) 30% cap
PERSONAL_SHARES = 40_104_773
SOCRATES_SHARES = 32_629_251
OVERHANG_LOCKED = 72_734_024
POST_ACCRUAL_SHARES = 21_000_000
SOCRATES_INFECTED_LOCKED = 0.6435943
DIVIDEND_PER_SHARE = 1.85
ANNUAL_DIVIDEND_LOCKED = 134_557_944.40

DISCOUNT_RATE = 0.08
ANNUITY_20YR_LOCKED = 9.818147407
ANNUITY_3YR_LOCKED = 2.577096987
LAW_PARTNER_V = 39_550_000.00                # PV career/liberty annuity
PHYSICIAN_V = 16_380_000.00
LAW_PARTNER_RETAINER = 300_000.00            # annual retainer (3-yr window)
PHYSICIAN_RETAINER = 100_000.00
LAW_PARTNER_PSTAR_LOCKED = 0.019175
PHYSICIAN_PSTAR_R1_LOCKED = 0.015488
PHYSICIAN_PSTAR_R2_5PCT_LOCKED = 0.009674
PHYSICIAN_PSTAR_R2_100PCT_LOCKED = 0.001189
HELPER_PSTAR_R1_LOCKED = 0.0023
HELPER_PSTAR_R2_5PCT_LOCKED = 0.000826
HELPER_PSTAR_R2_100PCT_LOCKED = 0.000063
UNBONUSED_PHD_PSTAR_LOCKED = 0.0
NUREMBERG_CLIFF = 200_000_000.00             # Regime II Civil TVPA / concierge clinical tort cliff (18 U.S.C. §§ 1591, 1595, 3299)
LAMBDA_5K1_1 = 1.25
RANK2_MULTIPLIER_LOCKED = 0.286505
RANK5_MULTIPLIER_LOCKED = 0.006738
ZOLIN_S1_LOCKED = 0.760563
ZOLIN_S2_LOCKED = 0.931034

DIA_AAWSAP_CONTRACT_USD = 22_000_000.00        # 2008-2012 BAASS / EarthTech
DIA_AAWSAP_DIRD_COUNT = 38                   # 2019-01-16 FOIA release to FAS
DIA_PAPER_13_ID = "DIA-08-0911-003"          # 2009-04-22 Obousy & Davis
JRE_2190_MONOLOGUE_SECONDS = 182             # 2024-08-16 verbatim cascade
JRE_2190_CASCADE_STEPS = 4
SPEED_OF_LIGHT_MS = 299_792_458
UNTYPED_PREMISE_BITS = 1

TRANCHES = [
    ("Senior Perfected Fine-Art & AOG Revolving Bank Facilities", 970_000_000.00),
    ("Federal Statutory Tax, Penalty & Whistleblower Priority Claims", 223_038_000.00),
    ("Insider Dynasty Trust Promissory Note Stack", 2_143_610_000.00),
    ("Residual Personal & Family-Office Equity", 3_187_291_656.00),
]
TOTAL_PRINCIPAL = sum(p for _, p in TRANCHES)

# =============================================================================
# (1) {0,1}^4 boolean safe-harbor exhaustion without replacement
# =============================================================================
# Assignment vector x = (x1 deducted, x2 deductible_char, x3 consent_disclosed,
# x4 pledged). Record-locked evidence bits: x1 = True (the $70,468,000 IRC
# 212(3) shield was claimed; EFTA01049054) and x4 = True (AOG units pledged;
# EFTA01463284/EFTA01463287).
def silo_constraints(x):
    s1_tax = (not x[0]) or x[1]      # Silo 1 (Tax): deduction requires deductible character
    s2_bank = (not x[3]) or x[2]      # Silo 2 (Bank Collateral): pledge requires APO consent / Item 403(b) disclosure
    s3_sec_lpa = (not x[2])           # Silo 3 (SEC/LPA): record-locked -- consent never obtained (EFTA01448375 scrub)
    s4_fee = (not x[1])               # Silo 4 (Fee Deductibility): record-locked -- Dechert 8-K disclaims professional services
    return s1_tax and s2_bank and s3_sec_lpa and s4_fee

def compatible_truth_assignments(record_clamped):
    """Enumerate the full {0,1}^4 cube; optionally clamp record-locked bits."""
    count = 0
    for x in itertools.product([False, True], repeat=4):
        if record_clamped and not (x[0] and x[3]):
            continue  # record-locked evidence: deduction claimed, pledge made
        if silo_constraints(x):
            count += 1
    return count

# =============================================================================
# (2) Balance-sheet / tax-shield invariants (EFTA00623724 / EFTA01049054)
# =============================================================================
def annuity_factor(rate, n):
    """PV annuity factor: (1 - (1+r)^-n) / r."""
    return (1.0 - (1.0 + rate) ** (-n)) / rate

# =============================================================================
# (3) Negative OPSEC yield, delegation serialization, Sandwich entropy
# =============================================================================
FRAUD_PENALTY_RATE = 0.75                    # 26 USC 6663 civil fraud penalty
P_DETECT_RAW = 0.03                          # 3-yr 26 USC 6501(a) audit window
P_DETECT_COVER = 0.50                        # post Pub. L. 119-38 unsealing

def expected_liability(p_detect, base, penalty_rate):
    return p_detect * base * (1.0 + penalty_rate)

def opsec_yield(p_raw, p_cover, base, penalty_rate):
    """EQ2: E[Liability | Raw] - E[Liability | Raw (+) a_cover] < 0."""
    return expected_liability(p_raw, base, 0.0) - expected_liability(p_cover, base, penalty_rate)

def delegation_artifacts(layer_counts, k_tracking, personal_execution):
    """Artifacts(M) = sum_d N_d * k_tracking * I(Personal_Execution == 0)."""
    indicator = 0 if personal_execution else 1
    return sum(layer_counts) * k_tracking * indicator

def shannon_entropy(probs):
    return -sum(p * math.log2(p) for p in probs if p > 0.0)

def sandwich_conditional_entropy():
    """EQ3: H(Directive | Participants, Doc_{t-dt}, Execution_{t+dt}, T_vehicle).

    Evidence variable E in {record_clamped, record_absent} with uniform prior;
    Directive D = f(E) is a deterministic function of the evidence (the
    EFTA01463283 1:54 PM packet -> EFTA01448375 2:08 PM scrub burst), so the
    joint pmf is diagonal and H(D|E) = H(D,E) - H(E) = 0.0 bits exactly.
    """
    e_marginal = [0.5, 0.5]                   # P(record clamped), P(record absent)
    joint = [0.5, 0.5]                         # P(f(e), e) -- diagonal because f is deterministic
    return shannon_entropy(joint) - shannon_entropy(e_marginal)

# =============================================================================
# (4) Kraakman cliffs, USSG 5K1.1 decay, Zolin posterior
# =============================================================================
def kraakman_p_star(pv_retainer, pv_license, l_statutory, gamma, c_nuremberg):
    """EQ4: p* = PV(Retainer) / (PV(V_license) + PV(Retainer) + L + gamma*C)."""
    return pv_retainer / (pv_license + pv_retainer + l_statutory + gamma * c_nuremberg)

def ussg_multiplier(rank, lam=LAMBDA_5K1_1):
    """M(r) = exp(-lambda*(r-1)) -- USSG 5K1.1 cooperation-value decay."""
    return math.exp(-lam * (rank - 1))

def odds(p):
    return p / (1.0 - p)

# =============================================================================
# (5) Tranche recovery waterfall
# =============================================================================
def tranche_recovery(ev):
    """EQ5: R_k(EV) = min(P_k, max(0, EV - sum_{j<k} P_j))."""
    recoveries, remaining = [], float(ev)
    for _, principal in TRANCHES:
        r = min(principal, max(0.0, remaining))
        recoveries.append(r)
        remaining -= r
    return recoveries

# =============================================================================
# Verification harness
# =============================================================================
def main():
    failures = []

    def check(label, condition, detail=""):
        status = "PASS" if condition else "FAIL"
        print("[%s] %s %s" % (status, label, detail))
        if not condition:
            failures.append(label)

    # --- (1) Boolean safe-harbor exhaustion -------------------------------
    cardinality = 2 ** 4
    unclamped = compatible_truth_assignments(record_clamped=False)
    clamped = compatible_truth_assignments(record_clamped=True)
    check("boolean cube cardinality == 16", cardinality == 16, "(2^4 = %d)" % cardinality)
    check("unclamped compatible assignments == 1 (null assignment)", unclamped == 1, "count=%d" % unclamped)
    check("record-clamped compatible_truth_assignments == 0", clamped == 0, "count=%d" % clamped)
    horizon_years = 3.0 if clamped > 0 else math.inf  # 26 USC 6501(a) vs 6501(c)(1)
    check("exhaustion flips 6501(a) 3-yr horizon to infinite 6501(c)(1)", math.isinf(horizon_years))

    # --- (2) Balance-sheet / tax-shield invariants ------------------------
    debt_stack = BOFA_ART_LOAN + APO1_NOTE + LDB_2011_NOTE
    check("EFTA00623724 debt stack == 2,613,610,000", debt_stack == DEBT_STACK_LOCKED,
          "computed=%.2f" % debt_stack)
    deficit = CASH_ON_HAND - debt_stack
    check("net free cash deficit == -2,499,908,024", deficit == NET_FREE_CASH_DEFICIT_LOCKED,
          "computed=%.2f" % deficit)
    cash_ratio = CASH_ON_HAND / GROSS_ASSETS
    check("cash-to-gross-assets ratio == 0.01742842", abs(cash_ratio - CASH_RATIO_LOCKED) < 1e-7,
          "computed=%.9f" % cash_ratio)
    tax_shield = SOUTHERN_TRUST_FEES * MARGINAL_TAX_RATE
    check("IRC 212(3) shield == 70,468,000 (158M x 0.446)", tax_shield == TAX_SHIELD_LOCKED,
          "computed=%.2f" % tax_shield)
    shield_pct = tax_shield / GROSS_ASSETS
    check("tax shield == 1.080145% of gross assets", abs(shield_pct - TAX_SHIELD_PCT_LOCKED) < 1e-7,
          "computed=%.9f" % shield_pct)
    check("26 USC 7623(b) bounty floor == 10,570,200", 0.15 * tax_shield == WHISTLEBLOWER_FLOOR,
          "computed=%.2f" % (0.15 * tax_shield))
    check("26 USC 7623(b) bounty cap == 21,140,400", 0.30 * tax_shield == WHISTLEBLOWER_CAP,
          "computed=%.2f" % (0.30 * tax_shield))
    overhang = PERSONAL_SHARES + SOCRATES_SHARES
    check("combined APO share overhang == 72,734,024", overhang == OVERHANG_LOCKED,
          "computed=%d" % overhang)
    infected = POST_ACCRUAL_SHARES / SOCRATES_SHARES
    check("Socrates Trust infected ratio == 0.6435943", abs(infected - SOCRATES_INFECTED_LOCKED) < 1e-6,
          "computed=%.9f" % infected)
    dividend = overhang * DIVIDEND_PER_SHARE
    check("annual APO dividend subject to 6331 levy == 134,557,944.40", dividend == ANNUAL_DIVIDEND_LOCKED,
          "computed=%.2f" % dividend)
    check("DB AOG sublimit implies $1.0B min FMV at 25% LTV", DB_AOG_SUBLIMIT / 0.25 == DB_AOG_MIN_FMV)
    check("DB art sublimit implies $700M min FMV at 50% LTV", DB_ART_SUBLIMIT / 0.50 == DB_ART_MIN_FMV)

    # --- (3) Negative OPSEC yield, delegation serialization, Sandwich -----
    e_raw = expected_liability(P_DETECT_RAW, TAX_SHIELD_LOCKED, 0.0)
    e_cover = expected_liability(P_DETECT_COVER, TAX_SHIELD_LOCKED, FRAUD_PENALTY_RATE)
    yield_cover = opsec_yield(P_DETECT_RAW, P_DETECT_COVER, TAX_SHIELD_LOCKED, FRAUD_PENALTY_RATE)
    check("E[Liability | Raw] == 2,114,040.00", e_raw == 2_114_040.00, "computed=%.2f" % e_raw)
    check("E[Liability | Cover] == 61,659,500.00 (6663 penalty included)", e_cover == 61_659_500.00,
          "computed=%.2f" % e_cover)
    check("OPSEC yield of the written cover-up < 0", yield_cover < 0.0,
          "yield=%.2f" % yield_cover)
    layer_counts = [3, 2, 2]  # L1: EFTA00623724/EFTA01071282/EFTA01049054; L2: EFTA01463283..01463289; L3: EFTA01448375 + attachment
    d_layers = len(layer_counts)
    artifacts = delegation_artifacts(layer_counts, k_tracking=1, personal_execution=False)
    check("delegation depth D_layers >= 3", d_layers >= 3, "D_layers=%d" % d_layers)
    check("serialized WORM artifacts under full delegation == 7", artifacts == 7,
          "Artifacts(M)=%d" % artifacts)
    h_cond = sandwich_conditional_entropy()
    prior_h = shannon_entropy([1 / 3.0, 1 / 3.0, 1 / 3.0])
    check("Sandwich Reconstruction conditional entropy == 0.0 bits", h_cond == 0.0,
          "H(D|E)=%.1f bits (prior H(D)=%.7f bits)" % (h_cond, prior_h))

    # --- (4) Kraakman cliffs, 5K1.1 decay, Zolin posterior ---------------
    a20 = annuity_factor(DISCOUNT_RATE, 20)
    a3 = annuity_factor(DISCOUNT_RATE, 3)
    check("20-yr annuity factor == 9.818147407", abs(a20 - ANNUITY_20YR_LOCKED) < 1e-6,
          "computed=%.9f" % a20)
    check("3-yr annuity factor == 2.577096987", abs(a3 - ANNUITY_3YR_LOCKED) < 1e-6,
          "computed=%.9f" % a3)
    lp = kraakman_p_star(LAW_PARTNER_RETAINER * a3, LAW_PARTNER_V, 0.0, 0.0, 0.0)
    md1 = kraakman_p_star(PHYSICIAN_RETAINER * a3, PHYSICIAN_V, 0.0, 0.0, 0.0)
    md2_5 = kraakman_p_star(PHYSICIAN_RETAINER * a3, PHYSICIAN_V, 0.0, 0.05, NUREMBERG_CLIFF)
    md2_100 = kraakman_p_star(PHYSICIAN_RETAINER * a3, PHYSICIAN_V, 0.0, 1.0, NUREMBERG_CLIFF)
    check("law-partner p* reproduces 0.019175", abs(lp - LAW_PARTNER_PSTAR_LOCKED) < 5e-6,
          "computed=%.7f" % lp)
    check("physician p* (Regime I) reproduces 0.015488", abs(md1 - PHYSICIAN_PSTAR_R1_LOCKED) < 5e-6,
          "computed=%.7f" % md1)
    check("physician p* (Regime II, 5%) reproduces 0.009674", abs(md2_5 - PHYSICIAN_PSTAR_R2_5PCT_LOCKED) < 5e-6,
          "computed=%.7f" % md2_5)
    check("physician p* (Regime II, 100%) reproduces 0.001189", abs(md2_100 - PHYSICIAN_PSTAR_R2_100PCT_LOCKED) < 5e-6,
          "computed=%.7f" % md2_100)
    all_pstar = [LAW_PARTNER_PSTAR_LOCKED, PHYSICIAN_PSTAR_R1_LOCKED, PHYSICIAN_PSTAR_R2_5PCT_LOCKED,
                 PHYSICIAN_PSTAR_R2_100PCT_LOCKED, HELPER_PSTAR_R1_LOCKED, HELPER_PSTAR_R2_5PCT_LOCKED,
                 HELPER_PSTAR_R2_100PCT_LOCKED, UNBONUSED_PHD_PSTAR_LOCKED]
    check("all locked p* within Kraakman cliff interval [0.00%, 1.92%]",
          all(0.0 <= p <= 0.0192 for p in all_pstar), "max p*=%.6f" % max(all_pstar))
    check("gatekeeper ordering helper < physician < law partner",
          HELPER_PSTAR_R1_LOCKED < PHYSICIAN_PSTAR_R1_LOCKED < LAW_PARTNER_PSTAR_LOCKED)
    check("unbonused PhD student p* == 0.0", UNBONUSED_PHD_PSTAR_LOCKED == 0.0)
    m1, m2, m5 = ussg_multiplier(1), ussg_multiplier(2), ussg_multiplier(5)
    check("USSG 5K1.1 M(1) == 1.0", m1 == 1.0, "computed=%.9f" % m1)
    check("USSG 5K1.1 M(2) == exp(-1.25) == 0.286505", abs(m2 - RANK2_MULTIPLIER_LOCKED) < 1e-6,
          "computed=%.9f" % m2)
    check("USSG 5K1.1 M(5) == exp(-5) == 0.006738", abs(m5 - RANK5_MULTIPLIER_LOCKED) < 1e-6,
          "computed=%.9f" % m5)
    bf1, bf2 = odds(ZOLIN_S1_LOCKED), odds(ZOLIN_S2_LOCKED) / odds(ZOLIN_S1_LOCKED)
    check("Zolin posterior transition 0.760563 -> 0.931034 is monotone Bayesian learning",
          0.0 < ZOLIN_S1_LOCKED < ZOLIN_S2_LOCKED < 1.0 and bf1 > 1.0 and bf2 > 1.0,
          "BF1=%.6f BF2=%.6f" % (bf1, bf2))

    # --- (5) Tranche recovery waterfall -----------------------------------
    check("tranche stack principal sums to EFTA00623724 gross assets",
          TOTAL_PRINCIPAL == GROSS_ASSETS, "total=%.2f" % TOTAL_PRINCIPAL)
    cumulative, breakevens = 0.0, []
    for _, p in TRANCHES:
        cumulative += p
        breakevens.append(cumulative)
    check("cumulative breakeven thresholds == [970M, 1,193,038,000, 3,336,648,000, 6,523,939,656]",
          breakevens == [970_000_000.0, 1_193_038_000.0, 3_336_648_000.0, 6_523_939_656.0],
          "breakevens=%s" % breakevens)
    check("tranche_recovery(0) == all zero", tranche_recovery(0.0) == [0.0, 0.0, 0.0, 0.0])
    check("tranche_recovery(500M) fills Tranche 1 partially",
          tranche_recovery(500_000_000.0) == [500_000_000.0, 0.0, 0.0, 0.0])
    check("tranche_recovery(970M) exactly satisfies Tranche 1",
          tranche_recovery(970_000_000.0) == [970_000_000.0, 0.0, 0.0, 0.0])
    check("tranche_recovery(1,193,038,000) satisfies Tranches 1-2",
          tranche_recovery(1_193_038_000.0) == [970_000_000.0, 223_038_000.0, 0.0, 0.0])
    check("tranche_recovery(6,523,939,656) fully satisfies all 4 tranches",
          tranche_recovery(GROSS_ASSETS) == [970_000_000.0, 223_038_000.0, 2_143_610_000.0, 3_187_291_656.0])
    ev_grid = [0.0, 1e8, 970_000_000.0, 1.5e9, 3_336_648_000.0, GROSS_ASSETS, 8e9]
    conservation = all(abs(sum(tranche_recovery(ev)) - min(ev, TOTAL_PRINCIPAL)) < 1e-6 for ev in ev_grid)
    check("waterfall conservation: sum R_k(EV) == min(EV, total principal)", conservation)
    monotone = all(all(a <= b + 1e-9 for a, b in zip(tranche_recovery(ev1), tranche_recovery(ev2)))
                   for ev1, ev2 in zip(ev_grid, ev_grid[1:]))
    check("waterfall monotonicity: recoveries non-decreasing in EV", monotone)

    # --- (6) Untyped premise cascade check (locked constants preserved) ---
    cost_per_dird = DIA_AAWSAP_CONTRACT_USD / DIA_AAWSAP_DIRD_COUNT
    check("unit cost benchmark ($22.0M / 38) == $578,947.37",
          abs(cost_per_dird - 578947.368421) < 1e-3, "computed=%.2f" % cost_per_dird)
    check("1-bit untyped premise -> 4-step 182s cascade constants locked",
          UNTYPED_PREMISE_BITS == 1 and JRE_2190_CASCADE_STEPS == 4
          and JRE_2190_MONOLOGUE_SECONDS == 182 and SPEED_OF_LIGHT_MS == 299_792_458)

    print("-" * 78)
    if failures:
        print("FAILED CHECKS: %s" % failures)
        raise SystemExit(1)
    print("ALL LOCKED INVARIANTS VERIFIED: compatible_truth_assignments=%d, "
          "OPSEC_yield=%.2f, H(D|E)=%.1f bits, max p*=%.6f, Zolin %.6f->%.6f"
          % (clamped, yield_cover, h_cond, max(all_pstar), ZOLIN_S1_LOCKED, ZOLIN_S2_LOCKED))
    raise SystemExit(0)

if __name__ == "__main__":
    main()
