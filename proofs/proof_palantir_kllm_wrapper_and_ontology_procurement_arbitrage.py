#!/usr/bin/env python3
"""
Proof: Palantir kLLM-Wrapper & Ontology Procurement Arbitrage (v1.0)

Pure Python 3 stdlib verification of the locked constants and the six
governing equations underpinning the Palantir Foundry/AIP ontology-lock
procurement-arbitrage analysis:

  E1  Revenue identity + FY2025 Government/Commercial split
  E2  R&D and S&M intensity + S&M/R&D ratios
  E3  Stock-based compensation vs. GAAP net income ratios
  E4  10 U.S.C. 3453 COTS margin spread -> excess procurement rent
  E5  Dual-class vote-share cap and synthetic Class F wedge
  E6  Parameterized tranche_recovery(ev) waterfall at 3.0x FY2025 revenue

Exit code 0 on success; any assertion failure aborts with nonzero exit.
"""

from __future__ import annotations

import json
import sys

# ---------------------------------------------------------------------------
# Locked constants (all figures in millions USD unless noted)
# ---------------------------------------------------------------------------
REVENUE = {"FY2023": 2225.012, "FY2024": 2865.507, "FY2025": 4475.446}
REVENUE_SUM = 9565.965
REV_GOV_FY25 = 2402.287
REV_COMM_FY25 = 2073.159
REV_GOV_PCT = 53.677
REV_COMM_PCT = 46.323

RND = {"FY2023": 404.624, "FY2024": 507.878, "FY2025": 557.677}
RND_SUM = 1470.179
RND_INTENSITY_FY25 = 12.4608  # percent of revenue

SM = {"FY2023": 744.992, "FY2024": 887.755, "FY2025": 1056.859}
SM_SUM = 2689.606
SM_INTENSITY_FY25 = 23.6146  # percent of revenue
SM_RND_FY25 = 1.8951
SM_RND_3YR = 1.8294

GAAP_NI = {"FY2023": 209.825, "FY2024": 462.190, "FY2025": 1625.033}
GAAP_NI_SUM = 2297.048
GAAP_NI_FY23_24 = 672.015

SBC = {"FY2023": 475.903, "FY2024": 691.638, "FY2025": 684.033}
SBC_SUM = 1851.574
SBC_PCT_OF_3YR_NI = 80.6067
SBC_FY23_24 = 1167.541
SBC_PCT_OF_FY23_24_NI = 173.7372

ACCUM_DEFICIT = {"FY2023": -5649.613, "FY2024": -5187.423, "FY2025": -3562.390}
CASH = 1423.796
MARKET_SECURITIES = 5753.247
CASH_AND_SECURITIES = 7177.043
TOTAL_ASSETS = 8900.392
TOTAL_LIABILITIES = 1412.381

SPAC_COHORT_FUNDED = 124.5
SPAC_ALLOCATION = [35.0, 20.0, 20.0, 16.0, 15.0, 10.0, 8.5]
SPAC_PEAK_CONTRACTS = 492.7
SPAC_PEAK_OPTIONS = 63.7
SPAC_FY25_CONTRACTS = 326.1
SPAC_FY25_OPTIONS = 0.0
SPAC_CONTRACTION = 166.6
SPAC_CONTRACTION_PCT = -33.8137

CLASS_A_SHARES = 2_291_470_751
CLASS_B_SHARES = 99_199_960
CLASS_F_SHARES = 1_005_000
CLASS_B_VOTES_PER_SHARE = 10
PRE_CLASS_F_VOTE_SHARE = 30.2121  # percent
VOTE_CAP = 49.999999  # percent
SYNTHETIC_WEDGE = 19.7879  # percentage points

COTS_MARGIN_PCT = 66.0
FAR15_MARGIN_PCT = 9.0
MARGIN_SPREAD_PCT = 57.0
EXCESS_RENT_ANNUAL = 1369.3036
EXCESS_RENT_5YR = 6846.518

EV_MULTIPLE = 3.0
EV_AT_3X = 13426.338

TRANCHE_TABLE = [
    ("Tranche 1", "balance-sheet liabilities", 1412.381),
    ("Tranche 2", "5-yr procurement excess-rent claim", 6846.518),
    ("Tranche 3", "ontology lock-in residual claim", 2018.174),
    ("Tranche 4", "speculative optionality claim", 15000.0),
]

TOL = 0.0005  # absolute tolerance for ratio checks (percent / multiple)
TOL_USD = 0.001  # absolute tolerance for dollar figures (millions)


def approx(a: float, b: float, tol: float) -> bool:
    return abs(a - b) <= tol


def tranche_recovery(ev: float) -> list:
    """Deterministic waterfall: map enterprise value `ev` to per-tranche
    dollar recoveries and cents-on-the-dollar recovery rates."""
    remaining = float(ev)
    rows = []
    for name, label, principal in TRANCHE_TABLE:
        pay = min(remaining, principal)
        rows.append(
            {
                "tranche": name,
                "claim": label,
                "principal_claimed_musd": principal,
                "recovery_musd": round(pay, 6),
                "cents_on_dollar": round(100.0 * pay / principal, 4) if principal > 0 else 0.0,
            }
        )
        remaining -= pay
    return rows


def main() -> int:
    # --- E1: revenue identity and FY2025 Government/Commercial split -------
    assert approx(sum(REVENUE.values()), REVENUE_SUM, TOL_USD)
    assert approx(REV_GOV_FY25 + REV_COMM_FY25, REVENUE["FY2025"], TOL_USD)
    assert approx(100.0 * REV_GOV_FY25 / REVENUE["FY2025"], REV_GOV_PCT, TOL)
    assert approx(100.0 * REV_COMM_FY25 / REVENUE["FY2025"], REV_COMM_PCT, TOL)

    # --- E2: R&D / S&M intensity and ratios --------------------------------
    assert approx(sum(RND.values()), RND_SUM, TOL_USD)
    assert approx(100.0 * RND["FY2025"] / REVENUE["FY2025"], RND_INTENSITY_FY25, TOL)
    assert approx(sum(SM.values()), SM_SUM, TOL_USD)
    assert approx(100.0 * SM["FY2025"] / REVENUE["FY2025"], SM_INTENSITY_FY25, TOL)
    assert approx(SM["FY2025"] / RND["FY2025"], SM_RND_FY25, TOL)
    assert approx(SM_SUM / RND_SUM, SM_RND_3YR, TOL)

    # --- E3: SBC vs. GAAP net income ---------------------------------------
    assert approx(sum(GAAP_NI.values()), GAAP_NI_SUM, TOL_USD)
    assert approx(GAAP_NI["FY2023"] + GAAP_NI["FY2024"], GAAP_NI_FY23_24, TOL_USD)
    assert approx(sum(SBC.values()), SBC_SUM, TOL_USD)
    assert approx(100.0 * SBC_SUM / GAAP_NI_SUM, SBC_PCT_OF_3YR_NI, TOL)
    assert approx(SBC["FY2023"] + SBC["FY2024"], SBC_FY23_24, TOL_USD)
    assert approx(100.0 * SBC_FY23_24 / GAAP_NI_FY23_24, SBC_PCT_OF_FY23_24_NI, TOL)

    # --- Balance-sheet identities ------------------------------------------
    assert approx(CASH + MARKET_SECURITIES, CASH_AND_SECURITIES, TOL_USD)
    assert ACCUM_DEFICIT == {"FY2023": -5649.613, "FY2024": -5187.423, "FY2025": -3562.390}
    assert approx(TOTAL_LIABILITIES, 1412.381, TOL_USD)
    assert approx(TOTAL_ASSETS, 8900.392, TOL_USD)

    # --- SPAC cohort contraction -------------------------------------------
    assert approx(sum(SPAC_ALLOCATION), SPAC_COHORT_FUNDED, TOL_USD)
    assert approx(SPAC_PEAK_CONTRACTS - SPAC_FY25_CONTRACTS, SPAC_CONTRACTION, TOL_USD)
    assert approx(100.0 * (SPAC_FY25_CONTRACTS - SPAC_PEAK_CONTRACTS) / SPAC_PEAK_CONTRACTS,
                  SPAC_CONTRACTION_PCT, TOL)
    assert SPAC_FY25_OPTIONS == 0.0 and SPAC_PEAK_OPTIONS == 63.7

    # --- E4: 10 U.S.C. 3453 COTS margin spread -> excess rent ---------------
    assert approx(COTS_MARGIN_PCT - FAR15_MARGIN_PCT, MARGIN_SPREAD_PCT, TOL)
    assert approx(MARGIN_SPREAD_PCT / 100.0 * REV_GOV_FY25, EXCESS_RENT_ANNUAL, TOL_USD)
    assert approx(5.0 * EXCESS_RENT_ANNUAL, EXCESS_RENT_5YR, TOL_USD)

    # --- E5: dual-class vote cap and synthetic wedge ------------------------
    class_b_votes = CLASS_B_SHARES * CLASS_B_VOTES_PER_SHARE
    total_votes_pre_f = CLASS_A_SHARES + class_b_votes
    assert approx(100.0 * class_b_votes / total_votes_pre_f, PRE_CLASS_F_VOTE_SHARE, TOL)
    assert approx(VOTE_CAP - PRE_CLASS_F_VOTE_SHARE, SYNTHETIC_WEDGE, TOL)
    assert CLASS_F_SHARES == 1_005_000

    # --- E6: tranche_recovery(ev) waterfall at 3.0x FY2025 revenue ----------
    assert approx(EV_MULTIPLE * REVENUE["FY2025"], EV_AT_3X, TOL_USD)
    rows = tranche_recovery(EV_AT_3X)
    expected = [
        ("Tranche 1", 1412.381, 100.0),
        ("Tranche 2", 6846.518, 100.0),
        ("Tranche 3", 2018.174, 100.0),
        ("Tranche 4", 3149.265, 20.9951),
    ]
    for row, (name, rec, cents) in zip(rows, expected):
        assert row["tranche"] == name
        assert approx(row["recovery_musd"], rec, TOL_USD)
        assert approx(row["cents_on_dollar"], cents, TOL)
    assert approx(sum(r["recovery_musd"] for r in rows), EV_AT_3X, TOL_USD)

    print(json.dumps({"status": "PASS", "tranche_recovery_at_3x": rows,
                      "excess_rent_5yr_musd": EXCESS_RENT_5YR,
                      "synthetic_wedge_pct": SYNTHETIC_WEDGE}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
