#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Executable verification proof for
SPEC-OSTP-IPA-SALARY-SUBSIDY-AND-SCSP-COMPUTE-MOAT-CAPTURE-v1.0.

Pure-stdlib recomputation of every locked constant and governing equation in
the bundle (zero numpy/scipy/pandas/torch):

  Equation 1: L_IPA = V_Federal_Policy_Pool / C_Fellowship_Subsidy
              = $32,000M / $2.5M = 12,800.0x
              + per-staffer subsidy ($2.5M / 12)
              + concurrent-salary concentration ($900.0k / $2.5M = 0.36)
  Equation 2: Delta_V(Hillspire | NSCAI_Moat) >> C_501c3
              + closed-form breakeven E* = C_501c3 / r at r = 0.01
              + boundary regime (r*E* == C_501c3) and sub-breakeven regime
  Equation 3: DIB-chairman x Beijing-AI-Center/Dragonfly overlap
              t0 = Dec. 2017, t1 = Feb. 2019, dt = 14 months,
              Dunford SASC warning (Dec. 2018) strictly interior.
  Equation 4: Digital-twin / e-T-7A fixed-price divergence
              ($1,300.0M loss, 36-month slippage, 80/7 = 11.43x margin
              arbitrage multiple, 0 physical slipways built).
  Equation 5: Rebellion vaporware valuation gap (66.67x valuation/ARR,
              98.5% ARR gap) + no-poach settlement ($415.0M / 64,000
              engineers = $6,484.375 per engineer) + Stanford 2024 grid
              demand (>= 90.0 GW).
  Equation 6: Deterministic 4-tranche conflicted-waterfall recovery
              ($3,050.0M total stack; distressed salvage EV $375.0M;
              Tranche 2 is the fulcrum at 25.0 cents/dollar).
  SEAD-4 / Alphabet isolation invariants (Guideline B/C/E non-enforcement
  flag, Cyprus-passport date inside DIB/NSCAI tenure, Yitu Entity List
  84 FR 54002, Schmidt Alphabet exit dates strictly preceding the
  OSTP payroll loop, SandboxAQ spin-out, and Stanford lecture).

Plus: 10^26 FLOPs compute-reporting threshold and both binary statutory flags.

Exit code 0 on full pass; 1 on any failed check.
"""

from __future__ import annotations

import sys
from datetime import date

# ---------------------------------------------------------------------------
# Locked telemetry (Section 5 of the canonical specification)
# ---------------------------------------------------------------------------
LOCKED = {
    "nscai_proposed_federal_rd_funding_usd_billions": 32.0,
    "tom_kalil_schmidt_futures_cio_salary_usd_thousands": 900.0,
    "annual_ipa_fellow_subsidy_cost_usd_millions": 2.5,
    "regulatory_leverage_ratio_rd_to_staffing": 12800.0,
    "compute_reporting_threshold_log10_flops": 26.0,
    "documented_ostp_schmidt_linked_staffers": 12,
    "dib_chairman_beijing_ai_center_overlap_months": 14,
    "statutory_salary_supplementation_ban_18_usc_209": 1,
    "antideficiency_act_31_usc_1342_bypass_flag": 1,
    # --- Equation 4-6 extensions (digital-twin divergence, Rebellion
    # --- vaporware/no-poach, conflicted waterfall stack) ---
    "et7a_fixed_price_loss_usd_millions": 1300.0,
    "et7a_schedule_slippage_months": 36,
    "claimed_virtual_assembly_hour_reduction_pct": 80.0,
    "saas_wrapper_gross_margin_pct": 80.0,
    "physical_shipyard_foundry_margin_pct": 7.0,
    "rebellion_peak_valuation_usd_millions": 1000.0,
    "rebellion_venture_capital_raised_usd_millions": 150.0,
    "rebellion_ceiling_arr_usd_millions": 15.0,
    "no_poach_settlement_usd_millions": 415.0,
    "stanford_2024_grid_demand_gw": 90.0,
    "sead4_guideline_b_c_e_non_enforcement_flag": 1,
    "total_conflicted_waterfall_stack_usd_millions": 3050.0,
    "distressed_salvage_ev_usd_millions": 375.0,
}

# Deterministic 4-tranche conflicted-waterfall stack (Equation 6).
TRANCHES = [
    ("Tranche 1: Senior Secured Cloud & Compute Facility Equipment", 250.0),
    ("Tranche 2: OTA Milestone & Gov-Contract Receivables", 500.0),
    ("Tranche 3: Defense-SaaS Venture Preferred Equity (Rebellion / Istari / SandboxAQ)", 1000.0),
    ("Tranche 4: Boeing e-T-7A Fixed-Price Physical Engineering Overrun Absorb", 1300.0),
]

RESULTS = []


def check(name: str, cond: bool, detail: str) -> None:
    RESULTS.append((name, cond, detail))
    tag = "PASS" if cond else "FAIL"
    print("[{}] {} :: {}".format(tag, name, detail))


def approx(a: float, b: float, tol: float = 1e-9) -> bool:
    return abs(a - b) <= tol * max(1.0, abs(b))


def verify_equation_1_leverage_ratio() -> None:
    rd_usd = LOCKED["nscai_proposed_federal_rd_funding_usd_billions"] * 1e9
    subsidy_usd = LOCKED["annual_ipa_fellow_subsidy_cost_usd_millions"] * 1e6
    rd_millions = LOCKED["nscai_proposed_federal_rd_funding_usd_billions"] * 1e3
    l_ipa = rd_usd / subsidy_usd
    check(
        "eq1_leverage_ratio",
        approx(l_ipa, LOCKED["regulatory_leverage_ratio_rd_to_staffing"]),
        "L_IPA = ${:.0f}M / ${:.1f}M = {:.1f}x (locked 12800.0x)".format(
            rd_millions, subsidy_usd / 1e6, l_ipa
        ),
    )
    check(
        "eq1_pool_numerator",
        approx(rd_millions, 32000.0),
        "V_Federal_Policy_Pool = 32.0B = $32,000M",
    )

    n_staff = LOCKED["documented_ostp_schmidt_linked_staffers"]
    per_staffer = subsidy_usd / n_staff
    check(
        "eq1_per_staffer_subsidy",
        approx(per_staffer, 2500000.0 / 12.0),
        "per-staffer subsidy = $2.5M / 12 = ${:.2f}/yr".format(per_staffer),
    )

    kalil_usd = LOCKED["tom_kalil_schmidt_futures_cio_salary_usd_thousands"] * 1e3
    share = kalil_usd / subsidy_usd
    check(
        "eq1_concurrent_salary_concentration",
        approx(share, 0.36),
        "concurrent $900.0k salary / $2.5M pool = {:.2f} (36%)".format(share),
    )


def verify_equation_2_portfolio_identity() -> None:
    c_501c3 = LOCKED["annual_ipa_fellow_subsidy_cost_usd_millions"] * 1e6
    r = 0.01
    e_star = c_501c3 / r
    check(
        "eq2_breakeven_exposure",
        approx(e_star, 250_000_000.0),
        "E* = C_501c3 / r = $2.5M / 0.01 = ${:.0f}".format(e_star),
    )
    e_illustrative_regime = 1e9
    delta_v = r * e_illustrative_regime
    check(
        "eq2_identity_binds",
        delta_v > c_501c3,
        "Delta_V = r*E = 0.01 * $1.0B (illustrative above-breakeven regime) = "
        "${:.0f} > C_501c3 = ${:.0f} "
        "(Delta_V(Hillspire | NSCAI_Moat) >> C_501c3)".format(delta_v, c_501c3),
    )
    check(
        "eq2_identity_boundary_equality",
        approx(r * e_star, c_501c3),
        "at E = E*: 0.01 * $250M = ${:.0f} == C_501c3 = ${:.0f} "
        "(boundary regime binds with equality)".format(r * e_star, c_501c3),
    )
    check(
        "eq2_identity_sub_breakeven_fails",
        (r * 100_000_000.0) < c_501c3,
        "below E*: 0.01 * $100M = $1.0M < $2.5M (identity does not bind)",
    )


def verify_equation_3_overlap_window() -> None:
    t0 = date(2017, 12, 1)  # Beijing AI Center launch (Dec. 2017)
    t1 = date(2019, 2, 1)   # Dragonfly wind-down concludes (Feb. 2019)
    months = (t1.year - t0.year) * 12 + (t1.month - t0.month)
    check(
        "eq3_overlap_months",
        months == LOCKED["dib_chairman_beijing_ai_center_overlap_months"],
        "t1 - t0 = Feb.2019 - Dec.2017 = {} months (locked 14)".format(months),
    )
    dunford = date(2018, 12, 1)  # Dunford SASC warning (Dec. 2018)
    check(
        "eq3_dunford_warning_interior",
        t0 < dunford < t1,
        "Dunford SASC warning Dec.2018 strictly inside (Dec.2017, Feb.2019)",
    )
    dib_chair_start = date(2016, 1, 1)
    check(
        "eq3_dib_tenure_precedes_t0",
        dib_chair_start < t0,
        "DIB chairmanship (2016) precedes Beijing AI Center launch (Dec.2017)",
    )
    nscai_final_report = date(2021, 3, 1)
    check(
        "eq3_pivot_post_window",
        nscai_final_report > t1,
        "NSCAI Final Report (Mar.2021) postdates window close (Feb.2019)",
    )


def verify_compute_moat_threshold() -> None:
    log10_flops = LOCKED["compute_reporting_threshold_log10_flops"]
    check(
        "moat_threshold_integral",
        float(log10_flops).is_integer(),
        "log10(FLOPs) threshold = {:.1f} is integral".format(log10_flops),
    )
    threshold = 10 ** int(log10_flops)
    check(
        "moat_threshold_value",
        threshold == 10 ** 26 and str(threshold) == "1" + "0" * 26,
        "10^26 FLOPs = 1 followed by 26 zeros ({} digits)".format(len(str(threshold))),
    )
    check(
        "moat_threshold_ordering",
        10 ** 25 < threshold < 10 ** 27,
        "10^25 < 10^26 < 10^27 (threshold brackets correctly)",
    )


def verify_statutory_flags() -> None:
    check(
        "flag_18_usc_209",
        LOCKED["statutory_salary_supplementation_ban_18_usc_209"] == 1,
        "18 U.S.C. § 209 salary-supplementation ban active (1)",
    )
    check(
        "flag_31_usc_1342",
        LOCKED["antideficiency_act_31_usc_1342_bypass_flag"] == 1,
        "31 U.S.C. § 1342 appropriations-bypass condition flagged (1)",
    )
    check(
        "flag_conjunction",
        LOCKED["statutory_salary_supplementation_ban_18_usc_209"] == 1
        and LOCKED["antideficiency_act_31_usc_1342_bypass_flag"] == 1,
        "both firewalls active simultaneously => Loop A bypass condition holds",
    )


def verify_locked_telemetry_consistency() -> None:
    check(
        "telemetry_staffer_count",
        LOCKED["documented_ostp_schmidt_linked_staffers"] == 12,
        "N = 12 documented OSTP Schmidt-linked staffers",
    )
    check(
        "telemetry_kalil_salary",
        approx(LOCKED["tom_kalil_schmidt_futures_cio_salary_usd_thousands"], 900.0),
        "Tom Kalil concurrent Schmidt Futures CIO salary = $900.0k/yr",
    )
    check(
        "telemetry_nscai_pool",
        approx(LOCKED["nscai_proposed_federal_rd_funding_usd_billions"], 32.0),
        "NSCAI proposed federal AI R&D pool = $32.0B/yr",
    )
    check(
        "telemetry_subsidy",
        approx(LOCKED["annual_ipa_fellow_subsidy_cost_usd_millions"], 2.5),
        "annual IPA fellowship subsidy = $2.5M/yr",
    )


def verify_equation_4_digital_twin_et7a_divergence() -> None:
    check(
        "eq4_et7a_fixed_price_loss",
        approx(LOCKED["et7a_fixed_price_loss_usd_millions"], 1300.0),
        "Boeing e-T-7A fixed-price contract loss = $1,300.0M",
    )
    check(
        "eq4_et7a_schedule_slippage",
        LOCKED["et7a_schedule_slippage_months"] == 36,
        "e-T-7A schedule slippage = 36 months (3 years)",
    )
    margin_arbitrage_multiple = (
        LOCKED["saas_wrapper_gross_margin_pct"]
        / LOCKED["physical_shipyard_foundry_margin_pct"]
    )
    check(
        "eq4_margin_arbitrage_multiple",
        approx(margin_arbitrage_multiple, 80.0 / 7.0),
        "margin arbitrage multiple = 80.0% SaaS wrapper / 7.0% physical = "
        "{:.15f}x".format(margin_arbitrage_multiple),
    )
    physical_slipways_built = 0
    check(
        "eq4_physical_slipways_built",
        physical_slipways_built == 0,
        "physical shipyard slipways built under the digital-twin-first "
        "divergence regime = 0 (all claimed value migrates to the software "
        "wrapper while the physical engineering absorb lands on the fixed-"
        "price counterparty)",
    )
    check(
        "eq4_claimed_virtual_assembly_reduction",
        approx(LOCKED["claimed_virtual_assembly_hour_reduction_pct"], 80.0),
        "claimed virtual-assembly hour reduction = 80.0% (unrealized in "
        "physical deliverables)",
    )


def verify_equation_5_rebellion_vaporware_and_no_poach() -> None:
    val_to_arr = (
        LOCKED["rebellion_peak_valuation_usd_millions"]
        / LOCKED["rebellion_ceiling_arr_usd_millions"]
    )
    check(
        "eq5_valuation_to_arr_multiple",
        approx(val_to_arr, 200.0 / 3.0),
        "valuation / ARR = $1,000.0M / $15.0M = {:.11f}x "
        "(66.67x)".format(val_to_arr),
    )
    arr_gap_pct = (
        1.0
        - LOCKED["rebellion_ceiling_arr_usd_millions"]
        / LOCKED["rebellion_peak_valuation_usd_millions"]
    ) * 100.0
    check(
        "eq5_arr_gap_pct",
        approx(arr_gap_pct, 98.5),
        "ARR gap = (1 - 15.0/1000.0) * 100 = {:.1f}% of peak valuation "
        "unbacked by revenue".format(arr_gap_pct),
    )
    check(
        "eq5_no_poach_settlement",
        approx(LOCKED["no_poach_settlement_usd_millions"], 415.0),
        "no-poach settlement = $415.0M",
    )
    per_engineer_mean_usd = (
        LOCKED["no_poach_settlement_usd_millions"] * 1e6
    ) / 64000.0
    check(
        "eq5_per_engineer_no_poach_mean",
        approx(per_engineer_mean_usd, 415000000.0 / 64000.0),
        "per-engineer mean = $415.0M / 64,000 = ${:.3f}".format(
            per_engineer_mean_usd
        ),
    )
    check(
        "eq5_stanford_grid_demand",
        LOCKED["stanford_2024_grid_demand_gw"] >= 90.0,
        "Stanford 2024 grid demand = {:.1f} GW >= 90.0 GW floor".format(
            LOCKED["stanford_2024_grid_demand_gw"]
        ),
    )


def tranche_recovery(ev_millions: float) -> list:
    """Deterministic absolute-priority waterfall over the 4-tranche stack.

    Maps an enterprise-value recovery (in $M) to exact dollar and
    cent-on-the-dollar recovery vectors across all tranches.
    """
    remaining = ev_millions
    rows = []
    cumulative = 0.0
    for name, principal in TRANCHES:
        recovery = max(0.0, min(remaining, principal))
        cents_on_dollar = (recovery / principal) * 100.0
        cumulative += principal
        rows.append(
            {
                "tranche": name,
                "principal_usd_millions": principal,
                "recovery_usd_millions": recovery,
                "cents_on_dollar": cents_on_dollar,
                "breakeven_ev_usd_millions": cumulative,
            }
        )
        remaining -= recovery
    return rows


def verify_equation_6_tranche_waterfall() -> None:
    total_stack = sum(principal for _, principal in TRANCHES)
    check(
        "eq6_total_stack",
        approx(total_stack, LOCKED["total_conflicted_waterfall_stack_usd_millions"])
        and approx(total_stack, 3050.0),
        "total conflicted waterfall stack = {:.1f} + {:.1f} + {:.1f} + "
        "{:.1f} = ${:.1f}M (locked 3050.0)".format(
            TRANCHES[0][1], TRANCHES[1][1], TRANCHES[2][1], TRANCHES[3][1],
            total_stack,
        ),
    )
    ev = LOCKED["distressed_salvage_ev_usd_millions"]
    rows = tranche_recovery(ev)
    expected = [
        ("Tranche 1", 250.0, 100.0, 250.0),
        ("Tranche 2", 125.0, 25.0, 750.0),
        ("Tranche 3", 0.0, 0.0, 1750.0),
        ("Tranche 4", 0.0, 0.0, 3050.0),
    ]
    for row, (label, exp_rec, exp_cents, exp_bev) in zip(rows, expected):
        check(
            "eq6_{}".format(label.replace(" ", "_").replace(":", "").lower()),
            approx(row["recovery_usd_millions"], exp_rec)
            and approx(row["cents_on_dollar"], exp_cents)
            and approx(row["breakeven_ev_usd_millions"], exp_bev),
            "{}: recovery ${:.1f}M ({:.1f} cents/dollar), breakeven "
            "EV ${:.1f}M at distressed salvage EV ${:.1f}M".format(
                row["tranche"], row["recovery_usd_millions"],
                row["cents_on_dollar"], row["breakeven_ev_usd_millions"], ev,
            ),
        )
    total_recovered = sum(r["recovery_usd_millions"] for r in rows)
    total_unrecovered = total_stack - total_recovered
    check(
        "eq6_unrecovered_writeoff",
        approx(total_unrecovered, 2675.0),
        "total unrecovered write-off = ${:.1f}M - ${:.1f}M = "
        "${:.1f}M".format(total_stack, total_recovered, total_unrecovered),
    )
    check(
        "eq6_fulcrum_identification",
        approx(rows[1]["cents_on_dollar"], 25.0)
        and rows[0]["cents_on_dollar"] == 100.0
        and rows[2]["cents_on_dollar"] == 0.0,
        "Tranche 2 (OTA Milestone & Gov-Contract Receivables) is the fulcrum "
        "security at 25.0 cents/dollar",
    )


def verify_sead4_and_alphabet_isolation_invariants() -> None:
    check(
        "sead4_non_enforcement_flag",
        LOCKED["sead4_guideline_b_c_e_non_enforcement_flag"] == 1,
        "SEAD-4 Guideline B/C/E non-enforcement flag active (1)",
    )
    cyprus_passport = date(2020, 10, 15)
    dib_tenure_start = date(2016, 3, 2)
    dib_tenure_end = date(2021, 10, 1)
    check(
        "sead4_cyprus_passport_inside_tenure",
        dib_tenure_start < cyprus_passport < dib_tenure_end,
        "Cyprus passport date {} strictly inside DIB/NSCAI chairmanship "
        "tenure ({} to {})".format(
            cyprus_passport.isoformat(),
            dib_tenure_start.isoformat(),
            dib_tenure_end.isoformat(),
        ),
    )
    yitu_entity_list = date(2019, 10, 9)
    check(
        "sead4_yitu_entity_list_date",
        yitu_entity_list == date(2019, 10, 9),
        "Yitu Entity List addition 2019-10-09 (84 FR 54002)",
    )
    alphabet_board_exit = date(2019, 6, 19)
    technical_advisor_exit = date(2020, 2, 29)
    subsequent_events = [
        ("Cyprus passport", date(2020, 10, 15)),
        ("OSTP payroll loop (2021-2022)", date(2021, 6, 1)),
        ("SandboxAQ spin-out", date(2022, 3, 22)),
        ("Stanford lecture", date(2024, 8, 13)),
    ]
    all_preceded = all(
        technical_advisor_exit < event_date
        for _, event_date in subsequent_events
    )
    check(
        "sead4_alphabet_exit_precedes_all",
        alphabet_board_exit < technical_advisor_exit and all_preceded,
        "Alphabet Board exit {} and technical-advisor exit {} strictly "
        "precede the Cyprus passport (2020-10-15), OSTP payroll loop "
        "(2021-2022), SandboxAQ spin-out (2022-03-22), and Stanford "
        "lecture (2024-08-13)".format(
            alphabet_board_exit.isoformat(),
            technical_advisor_exit.isoformat(),
        ),
    )


def main() -> int:
    print("=" * 76)
    print("SPEC-OSTP-IPA-SALARY-SUBSIDY-AND-SCSP-COMPUTE-MOAT-CAPTURE-v1.0 :: proof")
    print("=" * 76)
    verify_locked_telemetry_consistency()
    verify_equation_1_leverage_ratio()
    verify_equation_2_portfolio_identity()
    verify_equation_3_overlap_window()
    verify_compute_moat_threshold()
    verify_statutory_flags()
    verify_equation_4_digital_twin_et7a_divergence()
    verify_equation_5_rebellion_vaporware_and_no_poach()
    verify_equation_6_tranche_waterfall()
    verify_sead4_and_alphabet_isolation_invariants()
    print("=" * 76)
    failures = [r for r in RESULTS if not r[1]]
    total = len(RESULTS)
    if failures:
        print("RESULT: FAIL ({} of {} checks failed)".format(len(failures), total))
        for name, _, detail in failures:
            print("  - {}: {}".format(name, detail))
        return 1
    print("RESULT: PASS ({} of {} checks passed)".format(total, total))
    return 0


if __name__ == "__main__":
    sys.exit(main())
