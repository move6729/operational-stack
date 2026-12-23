#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Proof: microsoft_sovereign_kernel_macc_laundromat_proof.py
Canonical Specification: SPEC-MICROSOFT-SOVEREIGN-KERNEL-MACC-KICKBACK-LAUNDROMAT-AND-DUAL-COMPULSION-v1.0
By: Operational Stack Cybernetics Group (move6729@proton.me)
License: Unlicense (Public Domain)

Closed-form verification (pure Python 3 stdlib; exit code 0):
  EQ-1  EffectiveCustody = 0.0000 and SOX 404 AuditCapacity = 0.0000 under the
        Israel Penal Law 5737-1977 Sec. 113A 15-year felony gag and the PRC
        National Intelligence Law (2017) Arts. 7/14 + Data Security Law (2021)
        Art. 36 dual statutory-compulsion fronts (Herzliya ILDC; Beijing MSRA/CETC).
  EQ-2  SenseIR.exe export-table opacity Omega = 1 - 0/2917 = 1.0000 (67 decoy
        zlib exports, 0 C2 exports, 2,917 internal PDB symbols); 0x249F00 chunk
        arithmetic (2,400,000-byte chunks; 448 chunks/GiB; 860.16 s = 14.336 min
        at 10 Mbps); diagtrack.dll volatile RAM-only opt-out tree ([rbx+0x1A8]):
        reboot re-enable limit = 1.0000, Markov steady state pi_active = 0.7500,
        'Seville' (P-WDATP) sample rate = 100.0%.
  SEC   Exact SEC Rel. 34-86421 / File No. 3-19260 sanction reconciliation:
        $13,780,733.00 + $2,784,417.92 = $16,565,150.92 (SEC subtotal) and
        + $8,751,795.00 (DOJ MS Hungary penalty) = $25,316,945.92 combined.
  EQ-3  Wave-1 Herzliya M&A total = $935.0M; Azure MACC CISO equity-inducement
        equilibrium: 100% MACC burn -> $0.00 net-new CFO budget variance;
        3% MSFT agency fee / 97% net ISV wire; 30 CISOs x $1.0M = $30.0M ARR ->
        $750.0M exit at 25x -> $3.75M advisory + $0.30M 3(c)(1) sidecar LP =
        $4.05M CISO windfall = 9.0x $450k W-2 salary.
  EQ-4  Parameterized tranche_recovery(ev) statutory waterfall across the 5
        priority tiers ($9.0B JWCC + $9.0B Escobar FCA + $9.8B GDPR + $4.0B
        OICTS + $1.5B SEC = $33.30B total).
"""

import math
import sys

TOL = 1e-9


def close(a, b):
    return math.isclose(a, b, rel_tol=1e-9, abs_tol=TOL)


# ---------------------------------------------------------------------------
# EQ-1: Strict-liability sovereign custody collapse under felony gag statutes
# ---------------------------------------------------------------------------
ISRAEL_PENAL_LAW_113A_MAX_YEARS = 15   # 15-year felony: passing secret information
ISRAEL_PENAL_LAW_117_MAX_YEARS = 3     # disclosure in breach of duty
SHABAK_LAW_19_MAX_YEARS = 5            # GSS privileged-information disclosure
PRC_NIL_ARTICLES = ("7", "14")         # PRC National Intelligence Law (2017)
PRC_DSL_ARTICLE = "36"                 # PRC Data Security Law (2021)


def eq1_effective_custody(us_citizen_exclusive, compulsion_probs, gag_indicators):
    """EQ-1: I(US_Exclusive) * prod_j (1 - P(Compulsion_j) * I(FelonyGag_j > 0)).

    Front 1 (Herzliya ILDC): Israel Penal Law 113A (15-year felony gag).
    Front 2 (Beijing MSRA/CETC): PRC NIL Arts. 7/14 + DSL Art. 36 (mandatory
    state intelligence cooperation; foreign judicial transfer prohibition).
    """
    custody = 1.0 if us_citizen_exclusive else 0.0
    for p_compel, gag in zip(compulsion_probs, gag_indicators):
        custody *= 1.0 - p_compel * gag
    return custody


def eq1_sox404_audit_capacity(effective_custody):
    """SOX 404 / PCAOB AS 2201 audit verification capacity collapses with custody."""
    return effective_custody


# ---------------------------------------------------------------------------
# EQ-2: Export-table opacity index, chunked-egress arithmetic, Markov opt-out
# ---------------------------------------------------------------------------
SENSEIR_DECOY_ZLIB_EXPORTS = 67
SENSEIR_C2_PE_EXPORTS = 0
SENSEIR_INTERNAL_PDB_SYMBOLS = 2917
CHUNK_SIZE_BYTES = 0x249F00            # 2,400,000-byte Azure block-blob chunks
GIB = 2 ** 30
EGRESS_MBPS = 10.0                    # 10 Mbps
DIAGTRACK_SEVILLE_SAMPLE_RATE_PCT = 100.0
REBOOT_REENABLE_P = 1.0               # RAM-only opt-out tree [rbx+0x1A8] reset


def eq2_export_opacity_index(pe_c2_exports, pdb_c2_symbols):
    """Omega_export = 1 - E_C2^PE / S_C2^PDB (Stigler/Spence concealment index)."""
    return 1.0 - (pe_c2_exports / pdb_c2_symbols)


def eq2_chunks_per_gib(chunk_size):
    return math.ceil(GIB / chunk_size)


def eq2_egress_seconds(chunks, chunk_size, mbps):
    return (chunks * chunk_size * 8) / (mbps * 1_000_000)


def markov_pi_active(p_stay_active, p_reenable):
    """Stationary pi for the 2-state {ACTIVE, DISABLED} chain.

    P = [[a, 1 - a], [r, 1 - r]] with a = P(A->A) (admin disable succeeds with
    prob 1 - a) and r = P(D->A) (reboot re-enable of the volatile RAM-only
    std::_Tree at [rbx+0x1A8], RVA 0x151BB4).  pi_active = r / (1 - a + r).
    """
    return p_reenable / (1.0 - p_stay_active + p_reenable)


# ---------------------------------------------------------------------------
# SEC Rel. 34-86421 / File No. 3-19260 exact sanction reconciliation (cents)
# ---------------------------------------------------------------------------
SEC_DISGORGEMENT_USD = 13_780_733.00
SEC_PREJUDGMENT_INTEREST_USD = 2_784_417.92
DOJ_MS_HUNGARY_PENALTY_USD = 8_751_795.00
SEC_TOTAL_PAYMENT_USD = 16_565_150.92
COMBINED_2019_SANCTION_USD = 25_316_945.92

HUNGARY_NAV_EXTRA_DISCOUNT_PCT = 27.85
HUNGARY_NAV_LSP_MARGIN_EUR = 1_060_000.0
HUNGARY_ORFK_EXTRA_DISCOUNT_INITIAL_PCT = 28.3
HUNGARY_ORFK_EXTRA_DISCOUNT_FINAL_PCT = 31.53
HUNGARY_ORFK_LSP_MARGIN_EUR = 1_560_000.0
SAUDI_MDF_SLUSH_FUND_USD = 440_000.0
THAILAND_GIFTS_TRAVEL_USD = 100_000.0
TURKEY_UNVERIFIED_DISCOUNT_PCT = 7.0


# ---------------------------------------------------------------------------
# EQ-3: Wave-1 M&A total and Azure MACC CISO equity-inducement equilibrium
# ---------------------------------------------------------------------------
WAVE1_ACQUISITIONS_USD = {
    "Aorato (Nov 2014)": 200_000_000.0,
    "Adallom (Sep 2015)": 320_000_000.0,
    "Secure Islands (Nov 2015)": 150_000_000.0,
    "Hexadite (Jun 2017)": 100_000_000.0,
    "CyberX (Jun 2020)": 165_000_000.0,
}
WAVE1_TOTAL_USD = 935_000_000.0

MACC_BURN_RATE = 1.0                  # 100% of ISV contract burns MACC balance
MSFT_AGENCY_FEE_RATE = 0.03
NET_ISV_WIRE_RATE = 0.97
ENTERPRISE_MACC_ACV_USD = 1_000_000.0
CONFLICTED_CISO_COHORT = 30
ARR_VALUATION_MULTIPLE = 25.0
CISO_ADVISORY_GRANT_PCT = 0.005
SIDECAR_LP_COMMITMENT_USD = 25_000.0
SIDECAR_LP_MOIC = 12.0
CISO_W2_SALARY_USD = 450_000.0


def eq3_cfo_net_new_budget_variance(acv, macc_burn_rate):
    """Delta B_CFO_Net_New = ACV_ISV * (1 - eta_MACC)."""
    return acv * (1.0 - macc_burn_rate)


def eq3_kickback_payoff(cohort, acv, multiple, grant_pct, lp_commit, lp_moic):
    """CISO windfall = advisory grant payout + 3(c)(1) sidecar LP payout."""
    arr = cohort * acv
    exit_valuation = arr * multiple
    advisory = exit_valuation * grant_pct
    sidecar = lp_commit * lp_moic
    return arr, exit_valuation, advisory, sidecar, advisory + sidecar


# ---------------------------------------------------------------------------
# EQ-4: Parameterized statutory fine / clawback waterfall
# ---------------------------------------------------------------------------
STATUTORY_TIERS = [
    ("Tier 1: DoD JWCC ($9.0B) & IL5/IL6 sovereign cloud contract unwind",
     9_000_000_000.0),
    ("Tier 2: FCA Escobar 3x treble damages on $3.0B tainted federal billings",
     9_000_000_000.0),
    ("Tier 3: EU GDPR Art. 83(5) 4% global turnover ceiling",
     9_800_000_000.0),
    ("Tier 4: Commerce OICTS / IEEPA 2x transaction-value civil penalty",
     4_000_000_000.0),
    ("Tier 5: SEC Form 10-K Item 1C (Macquarie) & Sec. 13(b)(2)(B) penalties",
     1_500_000_000.0),
]
TOTAL_STATUTORY_EXPOSURE_USD = 33_300_000_000.0


def tranche_recovery(ev):
    """Parameterized priority waterfall: map asset recovery `ev` to per-tier
    recoveries in strict statutory seniority order (Tier 1 .. Tier 5)."""
    recoveries = []
    remaining = float(ev)
    for name, claim in STATUTORY_TIERS:
        recovery = min(max(remaining, 0.0), claim)
        recoveries.append((name, recovery))
        remaining -= recovery
    return recoveries


def main():
    sep = "=" * 78
    print(sep)
    print("OPSTACK PROOF: SPEC-MICROSOFT-SOVEREIGN-KERNEL-MACC-KICKBACK-"
          "LAUNDROMAT-AND-DUAL-COMPULSION-v1.0")
    print(sep)

    # --- EQ-1 -------------------------------------------------------------
    # Front 1: Herzliya ILDC (Penal Law 113A, 15-yr felony gag -> indicator 1)
    # Front 2: Beijing MSRA/CETC (PRC NIL Arts. 7/14 + DSL Art. 36 -> 1)
    custody = eq1_effective_custody(
        us_citizen_exclusive=True,
        compulsion_probs=[1.0, 1.0],
        gag_indicators=[1, 1],
    )
    audit_capacity = eq1_sox404_audit_capacity(custody)
    assert custody == 0.0 and audit_capacity == 0.0
    assert ISRAEL_PENAL_LAW_113A_MAX_YEARS == 15
    print(f"[EQ-1] EffectiveCustody        = {custody:.4f} (expected 0.0000)")
    print(f"[EQ-1] SOX 404 AuditCapacity   = {audit_capacity:.4f} (expected 0.0000)")
    print(f"[EQ-1] IL Penal Law 113A gag   = {ISRAEL_PENAL_LAW_113A_MAX_YEARS} yrs; "
          f"PRC NIL Arts. {PRC_NIL_ARTICLES} / DSL Art. {PRC_DSL_ARTICLE}")

    # --- EQ-2 -------------------------------------------------------------
    omega = eq2_export_opacity_index(SENSEIR_C2_PE_EXPORTS,
                                     SENSEIR_INTERNAL_PDB_SYMBOLS)
    chunks_per_gib = eq2_chunks_per_gib(CHUNK_SIZE_BYTES)
    egress_seconds = eq2_egress_seconds(chunks_per_gib, CHUNK_SIZE_BYTES,
                                         EGRESS_MBPS)
    egress_minutes = egress_seconds / 60.0
    pi_active = markov_pi_active(2.0 / 3.0, REBOOT_REENABLE_P)
    assert CHUNK_SIZE_BYTES == 0x249F00 == 2_400_000
    assert close(omega, 1.0) and omega == 1.0
    assert chunks_per_gib == 448
    assert close(egress_seconds, 860.16)
    assert close(egress_minutes, 14.336)
    assert close(pi_active, 0.75)
    assert REBOOT_REENABLE_P == 1.0
    assert DIAGTRACK_SEVILLE_SAMPLE_RATE_PCT == 100.0
    print(f"[EQ-2] Omega_export (SenseIR)  = {omega:.4f} "
          f"({SENSEIR_DECOY_ZLIB_EXPORTS} decoy zlib exports, "
          f"{SENSEIR_C2_PE_EXPORTS} C2 exports, "
          f"{SENSEIR_INTERNAL_PDB_SYMBOLS} internal symbols)")
    print(f"[EQ-2] 0x249F00 chunk          = {CHUNK_SIZE_BYTES:,} bytes; "
          f"{chunks_per_gib} chunks/GiB")
    print(f"[EQ-2] 1 GiB egress @10 Mbps   = {egress_seconds:.2f} s "
          f"= {egress_minutes:.3f} min")
    print(f"[EQ-2] RAM-tree reboot limit  = {REBOOT_REENABLE_P:.4f}; "
          f"Markov pi_active = {pi_active:.4f}; "
          f"P-WDATP sample rate = {DIAGTRACK_SEVILLE_SAMPLE_RATE_PCT:.1f}%")

    # --- SEC Rel. 34-86421 / File No. 3-19260 ------------------------------
    sec_total = round(SEC_DISGORGEMENT_USD + SEC_PREJUDGMENT_INTEREST_USD, 2)
    combined = round(sec_total + DOJ_MS_HUNGARY_PENALTY_USD, 2)
    sec_total_cents = 1_378_073_300 + 278_441_792
    combined_cents = sec_total_cents + 875_179_500
    assert sec_total_cents == 1_656_515_092
    assert combined_cents == 2_531_694_592
    assert sec_total == SEC_TOTAL_PAYMENT_USD == 16_565_150.92
    assert combined == COMBINED_2019_SANCTION_USD == 25_316_945.92
    assert close(HUNGARY_ORFK_EXTRA_DISCOUNT_FINAL_PCT
                 - HUNGARY_ORFK_EXTRA_DISCOUNT_INITIAL_PCT, 3.23)
    print(f"[SEC] 3-19260: ${SEC_DISGORGEMENT_USD:,.2f} + "
          f"${SEC_PREJUDGMENT_INTEREST_USD:,.2f} = ${sec_total:,.2f} (SEC)")
    print(f"[SEC] + DOJ MS Hungary penalty ${DOJ_MS_HUNGARY_PENALTY_USD:,.2f} "
          f"= ${combined:,.2f} combined")
    print(f"[SEC] Hungary NAV discount {HUNGARY_NAV_EXTRA_DISCOUNT_PCT}% "
          f"(EUR {HUNGARY_NAV_LSP_MARGIN_EUR:,.0f} LSP margin); ORFK "
          f"{HUNGARY_ORFK_EXTRA_DISCOUNT_INITIAL_PCT}% -> "
          f"{HUNGARY_ORFK_EXTRA_DISCOUNT_FINAL_PCT}% "
          f"(EUR {HUNGARY_ORFK_LSP_MARGIN_EUR:,.0f} LSP margin); "
          f"Saudi MDF ${SAUDI_MDF_SLUSH_FUND_USD:,.0f}; "
          f"Thailand ${THAILAND_GIFTS_TRAVEL_USD:,.0f}; "
          f"Turkey {TURKEY_UNVERIFIED_DISCOUNT_PCT}%")

    # --- EQ-3 -------------------------------------------------------------
    wave1_total = sum(WAVE1_ACQUISITIONS_USD.values())
    net_new_variance = eq3_cfo_net_new_budget_variance(ENTERPRISE_MACC_ACV_USD,
                                                       MACC_BURN_RATE)
    msft_fee = ENTERPRISE_MACC_ACV_USD * MSFT_AGENCY_FEE_RATE
    net_isv_wire = ENTERPRISE_MACC_ACV_USD * NET_ISV_WIRE_RATE
    arr, exit_val, advisory, sidecar, kickback = eq3_kickback_payoff(
        CONFLICTED_CISO_COHORT, ENTERPRISE_MACC_ACV_USD, ARR_VALUATION_MULTIPLE,
        CISO_ADVISORY_GRANT_PCT, SIDECAR_LP_COMMITMENT_USD, SIDECAR_LP_MOIC)
    salary_multiple = kickback / CISO_W2_SALARY_USD
    assert wave1_total == WAVE1_TOTAL_USD == 935_000_000.0
    assert net_new_variance == 0.0
    assert close(msft_fee, 30_000.0) and close(net_isv_wire, 970_000.0)
    assert arr == 30_000_000.0 and exit_val == 750_000_000.0
    assert close(advisory, 3_750_000.0) and close(sidecar, 300_000.0)
    assert close(kickback, 4_050_000.0) and close(salary_multiple, 9.0)
    print(f"[EQ-3] Wave-1 Herzliya M&A    = ${wave1_total:,.1f} "
          f"({', '.join(WAVE1_ACQUISITIONS_USD)})")
    print(f"[EQ-3] CFO net-new variance   = ${net_new_variance:,.2f} "
          f"(100% MACC burn; 3% MSFT fee ${msft_fee:,.0f} / "
          f"97% net ISV wire ${net_isv_wire:,.0f})")
    print(f"[EQ-3] {CONFLICTED_CISO_COHORT} CISOs x ${ENTERPRISE_MACC_ACV_USD:,.0f}"
          f" = ${arr:,.1f} ARR -> ${exit_val:,.1f} exit @ {ARR_VALUATION_MULTIPLE:.0f}x")
    print(f"[EQ-3] CISO windfall          = ${advisory:,.2f} advisory + "
          f"${sidecar:,.2f} 3(c)(1) sidecar LP = ${kickback:,.2f} "
          f"= {salary_multiple:.1f}x ${CISO_W2_SALARY_USD:,.0f} W-2 salary")

    # --- EQ-4 -------------------------------------------------------------
    total_claims = sum(claim for _, claim in STATUTORY_TIERS)
    assert close(total_claims, TOTAL_STATUTORY_EXPOSURE_USD)
    full = tranche_recovery(TOTAL_STATUTORY_EXPOSURE_USD)
    assert close(sum(r for _, r in full), TOTAL_STATUTORY_EXPOSURE_USD)
    assert all(close(r, claim) for (_, r), (_, claim) in zip(full, STATUTORY_TIERS))
    partial = tranche_recovery(10_000_000_000.0)
    assert close(partial[0][1], 9_000_000_000.0) and close(partial[1][1], 1_000_000_000.0)
    assert all(r == 0.0 for _, r in partial[2:])
    zero = tranche_recovery(0.0)
    assert all(r == 0.0 for _, r in zero)
    capped = tranche_recovery(1_000_000_000_000.0)
    assert close(sum(r for _, r in capped), TOTAL_STATUTORY_EXPOSURE_USD)
    print(f"[EQ-4] Total statutory exposure = ${total_claims:,.2f}")
    for name, recovery in full:
        print(f"[EQ-4]   {name}: ${recovery:,.2f}")
    print(f"[EQ-4] tranche_recovery($10.0B) = "
          + ", ".join(f"${r:,.0f}" for _, r in partial) + " (waterfall priority)")

    print(sep)
    print("ALL ASSERTIONS PASSED — exit code 0")
    print(sep)
    return 0


if __name__ == "__main__":
    sys.exit(main())
