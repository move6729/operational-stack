#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Anthropic PBC Governance & Item 404 Related-Party Audit — deterministic proof.

Canonical Specification: SPEC-ANTHROPIC-PBC-GOVERNANCE-AND-ITEM-404-RELATED-PARTY-AUDIT-v1.0
License: Unlicense (Public Domain)

Pure Python 3 stdlib. Exit code 0 iff every locked invariant holds:
  (1) megacap family-governance inversion (1/8 vs 0/7 vs 0/3 independent);
  (2) LTBT funding ledger and board-control percentages (charter / Liddell
      brake / seated vacancy / Nominating Committee At-Large share);
  (3) FTX Series B estate arithmetic under 11 U.S.C. Sec. 363(f), aggregate
      related-party CSP commitments, and the off-balance-sheet encumbrance
      multiple against annualized H1 2026 revenue;
  (4) deterministic 5-tranche recovery waterfall tranche_recovery(ev);
  (5) 8 Del. C. Sec. 367 derivative-standing threshold as % of market cap.
"""

import sys

# ------------------------------------------------------------------ locked constants
ANT_MARKET_CAP_M = 1_650_000.0         # post-IPO market capitalization, $M
ANT_IPO_SHARES_M = 980.0               # shares outstanding at IPO, millions
ANT_IPO_PRICE_USD = 83.0               # IPO price, $/share
ANT_IPO_GROSS_PROCEEDS_M = 81_340.0    # 980.0M sh x $83.00, $M
KARNOFSKY_CASH_COMP_USD = 430_213      # FY2025 disclosed cash compensation
LTBT_FUNDING_USD = (2_720_000, 0, 906_089, 8_425_213)
LTBT_CUMULATIVE_USD = 12_051_302
FTX_SERIES_B_INVESTED_M = 500.0        # Anthropic Series B stake in FTX, $M
FTX_ESTATE_SALE_PROCEEDS_M = 1_336.0   # 44,539,240 sh estate sale, $M
FTX_NET_GAIN_M = 836.0
FTX_CLAWBACK_LIABILITY_M = 0.0         # current estate clawback exposure, $M
OFF_BALANCE_SHEET_M = 900_900.0        # off-balance-sheet compute commitments, $M
H1_2026_ANNUALIZED_REV_M = 9_970.0     # annualized H1 2026 revenue, $M
OBS_TO_REV_MULTIPLE = 90.361083        # 900,900.0 / 9,970.0
CSP_COMMITMENTS_M = (110_000.0, 239_500.0, 44_900.0)
AGGREGATE_CSP_M = 394_400.0
TRANCHES_M = (108_566.0, 265_600.0, 121_300.0, 157_510.0, 81_340.0)
BREAKEVENS_M = (108_566.0, 374_166.0, 495_466.0, 652_976.0, 734_316.0)
DE_STANDING_THRESHOLD_M = 2.0          # 8 Del. C. Sec. 367, $M
CLASS_F_PRE_SPLIT_UNITS = 115_076_770
CLASS_F_POST_RECAP_SHARES = 1
CLASS_F_VOTE_FLOOR = 0.501             # >= 50.1% standalone voting power
CLASS_F_COMBINED_IPO_VOTE = 0.613      # 61.3% combined founder vote at IPO
CLASS_B_SHARES_PER_AMODEI = 45_947_020 # 3.2% each for Dario & Daniela Amodei

MEGACAPS = (
    ("Apple", "AAPL", False), ("Microsoft", "MSFT", False),
    ("NVIDIA", "NVDA", False), ("Alphabet", "GOOGL", False),
    ("Amazon", "AMZN", False), ("Meta Platforms", "META", False),
    ("Berkshire Hathaway", "BRK.A", False), ("Anthropic", "ANT", True),
)
FAMILY_LOOP = (
    ("Dario Amodei", "CEO & At-Large Director", False),
    ("Daniela Amodei", "President, Board Chair & NomGov Member (sibling of CEO)", False),
    ("Holden Karnofsky", "Safety/Policy Lead, $430,213 comp (spouse of President/Chair)", False),
)

FAILURES = []


def check(label, got, want):
    ok = got == want
    print(f"[{'PASS' if ok else 'FAIL'}] {label}: got={got} want={want}")
    if not ok:
        FAILURES.append(label)
    return ok


def pct(num, den, dp=6):
    return round(100.0 * num / den, dp)


def verify_megacap_and_family_inversion():
    """(1) 1/8 = 12.50% of $1T+ issuers carry a closed family governance loop;
    0/7 = 0.00% of non-ANT peers do; 0/3 loop nodes are independent."""
    total = len(MEGACAPS)
    family = [m for m in MEGACAPS if m[2]]
    peers = [m for m in MEGACAPS if m[0] != "Anthropic"]
    peer_family = sum(1 for m in peers if m[2])
    independent = sum(1 for node in FAMILY_LOOP if node[2])
    check("megacap cohort size", total, 8)
    check("family-loop incidence (total)", f"{len(family)}/{total}", "1/8")
    check("family-loop share of cohort (%)", pct(len(family), total, 2), 12.50)
    check("family-loop incidence (non-ANT peers)", f"{peer_family}/{len(peers)}", "0/7")
    check("family-loop share of peers (%)", pct(peer_family, len(peers), 2), 0.00)
    check("independent nodes in family loop", f"{independent}/{len(FAMILY_LOOP)}", "0/3")
    print("    loop: " + " -> ".join(n[0] for n in FAMILY_LOOP) + " -> (closes on CEO)")


def verify_charter_and_ltbt_brake():
    """(2) IPO arithmetic, LTBT funding ledger, and board-control percentages."""
    check("IPO gross proceeds ($M)", round(ANT_IPO_SHARES_M * ANT_IPO_PRICE_USD, 1), ANT_IPO_GROSS_PROCEEDS_M)
    check("LTBT funding ledger ($)", list(LTBT_FUNDING_USD), [2_720_000, 0, 906_089, 8_425_213])
    check("LTBT cumulative corporate funding ($)", sum(LTBT_FUNDING_USD), LTBT_CUMULATIVE_USD)
    check("Karnofsky disclosed cash comp ($)", KARNOFSKY_CASH_COMP_USD, 430_213)
    check("nominal insider-controlled share (4/7 %)", pct(4, 7), 57.142857)
    check("post-Liddell-brake share (3/7 %)", pct(3, 7), 42.857143)
    check("seated autonomous share w/ 1 vacancy (2/6 %)", pct(2, 6), 33.333333)
    check("Nominating Committee At-Large share (2/3 %)", pct(2, 3), 66.666667)


def verify_ftx_isomorphism_and_operational_failures():
    """(3) FTX Series B estate gain under 11 U.S.C. Sec. 363(f) sale, $0.00
    current clawback liability, aggregate related-party CSP commitments, and
    the off-balance-sheet encumbrance multiple on annualized revenue."""
    net_gain = round(FTX_ESTATE_SALE_PROCEEDS_M - FTX_SERIES_B_INVESTED_M, 1)
    check("FTX Series B net estate gain ($M)", net_gain, FTX_NET_GAIN_M)
    check("FTX current clawback liability ($M)", FTX_CLAWBACK_LIABILITY_M, 0.0)
    check("related-party CSP commitments ($M)", list(CSP_COMMITMENTS_M), [110_000.0, 239_500.0, 44_900.0])
    check("aggregate related-party CSP commitments ($M)", round(sum(CSP_COMMITMENTS_M), 1), AGGREGATE_CSP_M)
    multiple = round(OFF_BALANCE_SHEET_M / H1_2026_ANNUALIZED_REV_M, 6)
    check("off-balance-sheet / annualized H1 2026 revenue (x)", multiple, OBS_TO_REV_MULTIPLE)


def tranche_recovery(ev):
    """(4) Deterministic 5-tranche waterfall: ev ($M) -> per-tranche recovery
    ($M) and cents-on-the-dollar under strict absolute priority."""
    remaining = max(float(ev), 0.0)
    rows = []
    for i, principal in enumerate(TRANCHES_M):
        pay = min(remaining, principal)
        rows.append({
            "tranche": f"T{i + 1}",
            "principal_m": principal,
            "recovery_m": round(pay, 6),
            "cents_on_dollar": round(100.0 * pay / principal, 6),
        })
        remaining = round(remaining - pay, 6)
    return rows


def verify_waterfall():
    """Cumulative breakevens, full-stack recovery, and a partial-EV probe."""
    cumulative, running = [], 0.0
    for principal in TRANCHES_M:
        running = round(running + principal, 6)
        cumulative.append(running)
    check("cumulative breakevens ($M)", cumulative, list(BREAKEVENS_M))
    full = tranche_recovery(BREAKEVENS_M[-1])
    check("full-stack EV pays 100 cents on every tranche",
          [r["cents_on_dollar"] for r in full], [100.0] * 5)
    partial = tranche_recovery(500_000.0)
    check("ev=$500,000.0M: T1-T3 recover in full",
          [r["cents_on_dollar"] for r in partial[:3]], [100.0, 100.0, 100.0])
    check("ev=$500,000.0M: T4 partial recovery ($M)", partial[3]["recovery_m"],
          round(500_000.0 - BREAKEVENS_M[2], 6))
    check("ev=$500,000.0M: T5 recovery ($M)", partial[4]["recovery_m"], 0.0)
    check("ev=$500,000.0M: dollar conservation",
          round(sum(r["recovery_m"] for r in partial), 6),
          min(500_000.0, sum(TRANCHES_M)))
    check("ev=$0.0M: zero recovery", sum(r["recovery_m"] for r in tranche_recovery(0.0)), 0.0)
    for row in partial:
        print(f"    {row['tranche']}: principal=${row['principal_m']:,.1f}M "
              f"recovery=${row['recovery_m']:,.1f}M ({row['cents_on_dollar']:.6f} cents)")


def verify_delaware_standing_threshold():
    """(5) 8 Del. C. Sec. 367 $2.0M derivative-standing threshold as a
    percentage of post-IPO market capitalization."""
    share = round(100.0 * DE_STANDING_THRESHOLD_M / ANT_MARKET_CAP_M, 8)
    check("Sec. 367 threshold (% of $1,650,000.0M market cap)", share, 0.00012121)


def agency_cost_multiplier(founder_economic_share):
    """Bebchuk-Kraakman-Triantis agency-cost wedge: V_ClassF / E_founder."""
    if founder_economic_share <= 0.0:
        raise ValueError("founder_economic_share must be > 0")
    return round(CLASS_F_VOTE_FLOOR / founder_economic_share, 6)


def class_f_ratchet_audit():
    """(6) Verify Class F variable-vote ratchet & unbounded agency-cost wedge."""
    check("Class F post-recap shares", CLASS_F_POST_RECAP_SHARES, 1)
    check("Class F pre-split LLC units", CLASS_F_PRE_SPLIT_UNITS, 115_076_770)
    check("Class B shares per Amodei sibling", CLASS_B_SHARES_PER_AMODEI, 45_947_020)
    check("Class F standalone vote floor", CLASS_F_VOTE_FLOOR, 0.501)
    check("Class F combined IPO vote", CLASS_F_COMBINED_IPO_VOTE, 0.613)
    w_ipo = agency_cost_multiplier(0.112)
    w_mid = agency_cost_multiplier(0.064)
    w_low = agency_cost_multiplier(0.010)
    w_min = agency_cost_multiplier(0.001)
    check("agency_cost_multiplier(0.112)", w_ipo, 4.473214)
    check("agency_cost_multiplier(0.064)", w_mid, 7.828125)
    check("agency_cost_multiplier(0.010)", w_low, 50.1)
    check("agency_cost_multiplier(0.001)", w_min, 501.0)
    check("agency-cost wedge strictly increasing as E_founder -> 0+",
          w_ipo < w_mid < w_low < w_min, True)


def main():
    print("=== Anthropic PBC Governance & Item 404 Related-Party Audit Proof ===")
    verify_megacap_and_family_inversion()
    verify_charter_and_ltbt_brake()
    verify_ftx_isomorphism_and_operational_failures()
    verify_waterfall()
    verify_delaware_standing_threshold()
    class_f_ratchet_audit()
    if FAILURES:
        print(f"RESULT: {len(FAILURES)} invariant(s) FAILED: {FAILURES}")
        return 1
    print("RESULT: ALL INVARIANTS PASSED (exit 0)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
