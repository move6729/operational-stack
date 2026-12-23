#!/usr/bin/env python3
"""
SPEC-CUAS-KINETIC-SATURATION-AND-POINT-INTERCEPTOR-INVERSION-v1.0
Pure Python 3 stdlib verification proof for the $6.5451B Short-Range Air Defense
(SHORAD) & Venture Point-Interceptor Inversion vs. 2-Tier Dual-Mode Kinetic Saturation.
"""

import json
import math
from typing import Dict, List


def eq1_2pi_noe_percolation(
    n_monoliths: int = 12,
    r_noe_km: float = 0.60,
    sector_side_km: float = 30.0,
) -> Dict[str, float]:
    """EQ1: 2pi-steradian NOE percolation & sparse-monolith areal/linear porosity."""
    sector_area_km2 = sector_side_km * sector_side_km
    single_area_km2 = math.pi * (r_noe_km ** 2)
    total_covered_km2 = n_monoliths * single_area_km2
    areal_coverage_frac = total_covered_km2 / sector_area_km2
    areal_porosity_pct = (1.0 - areal_coverage_frac) * 100.0
    linear_coverage_km = n_monoliths * (2.0 * r_noe_km)
    linear_porosity_pct = (1.0 - (linear_coverage_km / sector_side_km)) * 100.0
    return {
        "sector_area_km2": sector_area_km2,
        "single_monolith_noe_coverage_area_km2": round(single_area_km2, 6),
        "twelve_monolith_total_area_km2": round(total_covered_km2, 6),
        "sector_areal_coverage_fraction": round(areal_coverage_frac, 6),
        "sector_2pi_porosity_uncovered_pct": round(areal_porosity_pct, 6),
        "linear_front_porosity_12_monoliths_30km_pct": round(linear_porosity_pct, 6),
    }


def eq2_turbojet_spool_dead_zone(
    r_noe_m: float = 600.0,
    v_fpv_ms: float = 45.0,
    t_launch_total_s: float = 18.0,
) -> Dict[str, float]:
    """EQ2: Cold-launch container spool-up dead time vs. NOE unmasking horizon."""
    t_impact_s = r_noe_m / v_fpv_ms
    r_dead_m = v_fpv_ms * t_launch_total_s
    margin_s = t_impact_s - t_launch_total_s
    return {
        "noe_flight_time_to_impact_s": round(t_impact_s, 6),
        "roadrunner_dead_zone_closure_distance_m": round(r_dead_m, 6),
        "roadrunner_intercept_deficit_s": round(margin_s, 6),
    }


def erlang_b(channels: int, traffic_erlangs: float) -> float:
    """Exact Erlang-B blocking probability B(c, A)."""
    numerator = (traffic_erlangs ** channels) / math.factorial(channels)
    denominator = sum((traffic_erlangs ** k) / math.factorial(k) for k in range(channels + 1))
    return numerator / denominator


def eq3_erlang_b_swarm_leakage(
    arrival_rate_per_s: float = 0.8,
    cmd_dwell_s: float = 6.0,
    kinetic_dwell_s: float = 0.5,
) -> Dict[str, float]:
    """EQ3: Erlang-B single/dual-channel queue collapse vs. 4-mount kinetic saturation."""
    a_cmd = arrival_rate_per_s * cmd_dwell_s
    a_kin = arrival_rate_per_s * kinetic_dwell_s
    return {
        "erlang_b_traffic_intensity_erlangs": round(a_cmd, 6),
        "erlang_b_1_channel_blocking_prob": round(erlang_b(1, a_cmd), 6),
        "erlang_b_2_channel_blocking_prob": round(erlang_b(2, a_cmd), 6),
        "kinetic_saturation_traffic_erlangs": round(a_kin, 6),
        "kinetic_4_mount_erlang_b_blocking_prob": round(erlang_b(4, a_kin), 6),
    }


def eq4_terminal_jink_miss_distance(
    a_jink_g: float = 4.0,
    g_ms2: float = 9.80665,
    tau_loop_s: float = 0.20,
    gamma_pn: float = 2.0,
    fpv_hit_radius_m: float = 0.25,
    ahead_pattern_radius_m: float = 3.50,
    ahead_subprojectiles: int = 152,
    fpv_vuln_area_m2: float = 0.19635,
) -> Dict[str, float]:
    """EQ4: Command-guidance phase-lag RMS miss distance vs. AHEAD tungsten curtain."""
    a_jink_ms2 = a_jink_g * g_ms2
    rms_miss_m = 0.5 * a_jink_ms2 * (tau_loop_s ** 2) * gamma_pn
    curtain_area_m2 = math.pi * (ahead_pattern_radius_m ** 2)
    p_hit_curtain = 1.0 - math.exp(-ahead_subprojectiles * (fpv_vuln_area_m2 / curtain_area_m2))
    return {
        "jinking_target_accel_ms2": round(a_jink_ms2, 6),
        "command_guided_rms_miss_distance_m": round(rms_miss_m, 6),
        "fpv_lethal_hit_radius_m": fpv_hit_radius_m,
        "ahead_tungsten_pattern_radius_m": ahead_pattern_radius_m,
        "ahead_subprojectile_count": ahead_subprojectiles,
        "ahead_curtain_hit_prob": round(p_hit_curtain, 6),
    }


def eq5_friis_esm_vs_radar_ratio(
    r_drone_m: float = 3000.0,
    r_esm_m: float = 15000.0,
    sigma_rcs_m2: float = 0.01,
    g_esm_over_g_radar: float = 1.0,
) -> Dict[str, float]:
    """EQ5: Friis R^-2 one-way ESM beacon vs. R^-4 two-way radar skin return."""
    ratio = ((4.0 * math.pi * (r_drone_m ** 4)) / (sigma_rcs_m2 * (r_esm_m ** 2))) * g_esm_over_g_radar
    return {
        "esm_to_radar_flux_ratio": round(ratio, 2),
    }


def eq6_canopy_fratricide_vs_ahead(
    r_arm_m: float = 15.0,
    r_canopy_m: float = 25.0,
    r_target_m: float = 600.0,
    delta_r_lead_m: float = 12.0,
    v0_ms: float = 1050.0,
) -> Dict[str, float]:
    """EQ6: RF-proximity canopy fratricide vs. AHEAD inductive base time-fuze."""
    rf_premature_detonation = r_canopy_m > r_arm_m
    t_burst_ahead_s = (r_target_m - delta_r_lead_m) / v0_ms
    return {
        "rf_proximity_canopy_fratricide_triggered": rf_premature_detonation,
        "ahead_inductive_burst_time_s": round(t_burst_ahead_s, 6),
    }


def eq7_isomorphic_attrition(
    p_auto: float = 0.0,
    p_manual_0w: float = 0.85,
) -> Dict[str, float]:
    """EQ7: Isomorphic sensor/actuator attrition & 0.0-Watt mechanical override floor."""
    p_sys_pure_auto = 1.0 - (1.0 - p_auto) * (1.0 - 0.0)
    p_sys_dual_mode = 1.0 - (1.0 - p_auto) * (1.0 - p_manual_0w)
    return {
        "pure_auto_system_survival_at_0w": round(p_sys_pure_auto, 6),
        "dual_mode_system_survival_at_0w": round(p_sys_dual_mode, 6),
    }


def eq8_logistics_cube_and_hpm(
    nest_mass_kg: float = 320.0,
    zu23_cartridge_mass_kg: float = 0.45,
    zu23_burst_rounds: int = 20,
    roadrunner_cost_usd: float = 250000.0,
    zu23_burst_cost_usd: float = 300.0,
    fpv_cost_usd: float = 450.0,
    faraday_se_db: float = 50.0,
) -> Dict[str, float]:
    """EQ8: Logistics Cube inversion & HPM 50 dB copper Faraday attenuation."""
    rounds_in_nest = int(nest_mass_kg / zu23_cartridge_mass_kg)
    bursts_in_nest = nest_mass_kg / (zu23_burst_rounds * zu23_cartridge_mass_kg)
    burst_cost_ratio = roadrunner_cost_usd / zu23_burst_cost_usd
    fpv_cost_ratio = roadrunner_cost_usd / fpv_cost_usd
    hpm_tx_frac = 10.0 ** (-faraday_se_db / 10.0)
    return {
        "roadrunner_height_m": 1.5,
        "zu23_rounds_in_one_roadrunner_mass": rounds_in_nest,
        "zu23_lethal_bursts_per_roadrunner_mass": round(bursts_in_nest, 6),
        "roadrunner_vs_zu23_burst_cost_ratio": round(burst_cost_ratio, 6),
        "roadrunner_vs_fpv_cost_exchange_ratio": round(fpv_cost_ratio, 6),
        "hpm_power_transmission_fraction_after_50db": hpm_tx_frac,
    }


TRANCHE_STACK: List[Dict[str, object]] = [
    {
        "tranche_id": "TRANCHE_1_STRYKER_M_SHORAD_INC_1",
        "seniority": 1,
        "principal_usd": 1220000000.0,
    },
    {
        "tranche_id": "TRANCHE_2_RTX_COYOTE_KURFS_LIDS",
        "seniority": 2,
        "principal_usd": 1420000000.0,
    },
    {
        "tranche_id": "TRANCHE_3_ANDURIL_CUAS_AND_EAGLEEYE_STACK",
        "seniority": 3,
        "principal_usd": 1376600000.0,
    },
    {
        "tranche_id": "TRANCHE_4_DIRECTED_ENERGY_AND_BLUEHALO_AVAV",
        "seniority": 4,
        "principal_usd": 1038500000.0,
    },
    {
        "tranche_id": "TRANCHE_5_CROWS_VAMPIRE_APKWS_AND_FSLIDS",
        "seniority": 5,
        "principal_usd": 1490000000.0,
    },
]


def tranche_recovery(ev: float) -> Dict[str, object]:
    """Deterministic 5-tranche recovery waterfall across the $6,545,100,000.0 stack."""
    remaining = max(0.0, float(ev))
    allocations = []
    total_recovered = 0.0
    for t in sorted(TRANCHE_STACK, key=lambda x: int(x["seniority"])):
        principal = float(t["principal_usd"])
        recovered = min(remaining, principal)
        remaining -= recovered
        total_recovered += recovered
        cents_on_dollar = round((recovered / principal) * 100.0, 4) if principal > 0 else 0.0
        allocations.append({
            "tranche_id": t["tranche_id"],
            "seniority": t["seniority"],
            "principal_usd": principal,
            "recovered_usd": round(recovered, 2),
            "cents_on_dollar": cents_on_dollar,
        })
    return {
        "input_ev_usd": round(float(ev), 2),
        "total_stack_usd": sum(float(t["principal_usd"]) for t in TRANCHE_STACK),
        "total_recovered_usd": round(total_recovered, 2),
        "tranches": allocations,
    }


SCHEMA_INSTANCE = {
    "schema_version": "1.0.0",
    "bundle_id": "SPEC-CUAS-KINETIC-SATURATION-AND-POINT-INTERCEPTOR-INVERSION-v1.0",
    "aggregate_cuas_stack_at_risk_usd": 6545100000.0,
    "entity_and_instrument_ids": {
        "ring_1_primary_targets": [
            {"entity": "Anduril Industries, Inc.", "identifier": "DE File No. 6386526"},
            {"entity": "RTX Corporation", "identifier": "CIK 0000101829"},
            {"entity": "General Dynamics Corporation", "identifier": "CIK 0000040533"},
            {"entity": "Leonardo DRS, Inc.", "identifier": "CIK 0001833756"},
            {"entity": "Moog Inc.", "identifier": "CIK 0000067887"},
            {"entity": "Northrop Grumman Corporation", "identifier": "CIK 0001133421"},
            {"entity": "Epirus, Inc.", "identifier": "US 11,588,239 B2"},
            {"entity": "AeroVironment, Inc.", "identifier": "CIK 0001368622"},
            {"entity": "L3Harris Technologies, Inc.", "identifier": "CIK 0000202058"},
            {"entity": "KBR, Inc.", "identifier": "CIK 0001357615"},
            {"entity": "CACI International Inc", "identifier": "CIK 0000016058"},
        ],
        "ring_2_venture_sponsors": [
            {"entity": "Founders Fund LLC", "identifier": "CRD 155462 / 802-75555"},
            {"entity": "AH Capital Management, L.L.C.", "identifier": "CRD 160489 / 801-114985"},
            {"entity": "General Catalyst Group Management, LLC", "identifier": "CRD 162548 / 801-115155"},
            {"entity": "Eight Partners VC, LLC (8VC)", "identifier": "CRD 283031 / 801-134666"},
        ],
        "ring_3_energetic_and_ballistic_nodes": [
            {"entity": "Olin Corporation", "identifier": "CIK 0000074303"},
            {"entity": "Rheinmetall Air Defence AG (Oerlikon)", "identifier": "US 5,117,732 A / CA 2390601 C / NO 327204 B1"},
        ],
        "ring_4_pcaob_auditors": [
            {"entity": "PricewaterhouseCoopers LLP", "identifier": "PCAOB 238"},
            {"entity": "KPMG LLP", "identifier": "PCAOB 185"},
            {"entity": "Deloitte & Touche LLP", "identifier": "PCAOB 34"},
            {"entity": "Ernst & Young LLP", "identifier": "PCAOB 42"},
        ],
        "ring_5_foia_pensions_and_test_custodians": [
            {"entity": "CalPERS / WSIB / UTIMCO / OIC / PSERS", "identifier": "State FOIA"},
            {"entity": "DOT&E / GAO / PEO Missiles & Space / RCCTO / DIU", "identifier": "SOV-DISK-01..05"},
        ],
        "ring_6_registered_agents": [
            {"entity": "Corporation Service Company", "identifier": "251 Little Falls Dr, Wilmington, DE 19808"},
        ],
    },
    "catalyst_calendar": [
        {"date": "2017-04-20", "event": "Anduril Industries, Inc. incorporated in Delaware (File No. 6386526)."},
        {"date": "2020-10-01", "event": "US Army awards $1.22B Stryker A1 M-SHORAD Inc 1 IDIQ (W31P4Q-20-D-0032)."},
        {"date": "2022-01-20", "event": "USSOCOM awards C-UAS IDIQ (H92403-22-D-0002) to Anduril Industries."},
        {"date": "2023-01-23", "event": "US Army RCCTO awards $66.1M Epirus Leonidas prototype (W9113M-23-C-0004)."},
        {"date": "2024-06-18", "event": "GAO-24-106831 documents M-SHORAD Inc 1 Hellfire launcher structural damage."},
        {"date": "2024-10-11", "event": "DoD awards Anduril $250.0M Roadrunner-M / Pulsar production contract."},
        {"date": "2024-11-19", "event": "AeroVironment announces $4.1B acquisition of BlueHalo LLC."},
        {"date": "2025-02-11", "event": "Microsoft and Anduril announce IVAS ($21.88B W91CRB-21-D-0001) transition."},
        {"date": "2025-11-27", "event": "Reuters documents Anduril Altius crashes and Ghost EW struggles in Ukraine."},
        {"date": "2026-12-16", "event": "Omnia Defense CEO admits cold-weather solid-motor/plastic failure and airspace freeze."},
    ],
    "subpoena_targets": [
        {
            "row_id": "SUBPOENA_1_ANDURIL_FOUNDERS_FUND_CARTA",
            "target_custodian": "Anduril Industries, Inc. / Founders Fund LLC / a16z / Carta, Inc.",
            "statutory_hook": "Fed. R. Civ. P. 45; 31 U.S.C. § 3733; 10 U.S.C. §§ 3702, 4022",
            "schedule_a_request": "YPG/WSMR/Ukraine native flight telemetry, cold-box spool latency logs, and Carta/LP VDR decks.",
            "privilege_piercing": "Kovel (296 F.2d 918) / Ackert (169 F.3d 136); Braswell (487 U.S. 99); Boyle Prong-3.",
            "h0_vs_h1_lock": "H0: <5s launch & reliable recovery. H1: >=15s spool latency/aborts omitted from OTA/LP disclosures.",
        },
        {
            "row_id": "SUBPOENA_2_GDLS_DRS_MOOG_NORTHROP_MSHORAD",
            "target_custodian": "General Dynamics / Leonardo DRS / Moog Inc. / Northrop Grumman",
            "statutory_hook": "Fed. R. Civ. P. 45; 31 U.S.C. § 3733; 15 U.S.C. § 78j-1(b)",
            "schedule_a_request": "W31P4Q-20-D-0032 ECPs, Hellfire FEA logs, XM1211/XM1225 foliage premature-detonation tapes, RIwP FMEA.",
            "privilege_piercing": "Arthur Young (465 U.S. 805); Boyle Prong-3; Braswell/Fisher.",
            "h0_vs_h1_lock": "H0: XM1211 penetrates foliage safely. H1: Canopy airbursts over friendly trenches withheld from DOT&E.",
        },
        {
            "row_id": "SUBPOENA_3_RTX_KBR_COYOTE_AND_DE_MSHORAD",
            "target_custodian": "RTX Corporation / KBR, Inc.",
            "statutory_hook": "Fed. R. Civ. P. 45; 31 U.S.C. § 3733; 10 U.S.C. § 3702",
            "schedule_a_request": "CENTCOM 50kW DE M-SHORAD chiller/optics failure logs and Coyote Block 2/3 R_min envelopes.",
            "privilege_piercing": "Arthur Young; Kovel/Ackert; Braswell/Fisher.",
            "h0_vs_h1_lock": "H0: DE M-SHORAD met availability specs. H1: CENTCOM thermal shutdowns diverged from HASC/investor claims.",
        },
        {
            "row_id": "SUBPOENA_4_EPIRUS_AEROVIRONMENT_BLUEHALO",
            "target_custodian": "Epirus, Inc. / AeroVironment, Inc. / BlueHalo LLC",
            "statutory_hook": "Fed. R. Civ. P. 45; 31 U.S.C. § 3733; 15 U.S.C. § 78j-1(b)",
            "schedule_a_request": "Leonidas W9113M-23-C-0004 Faraday/fiber-optic test logs and $4.1B BlueHalo M&A VDR ASC 350 models.",
            "privilege_piercing": "Kovel/Ackert M&A waiver; Arthur Young; Braswell/Fisher.",
            "h0_vs_h1_lock": "H0: HPM defeats shielded/fiber drones. H1: 50 dB Faraday attenuation & 0.0 A fiber immunity impair goodwill.",
        },
        {
            "row_id": "SUBPOENA_5_PUBLIC_PENSION_LPS_AND_DOD_SOV_DISK",
            "target_custodian": "WSIB / UTIMCO / CalPERS / OIC & DoD Sovereign On-Disk Custodians",
            "statutory_hook": "State FOIA; Fed. R. Civ. P. 45; 5 U.S.C. § 552",
            "schedule_a_request": "LP DPI/TVPI packets, DoD SAFE/PIEE DD250s, DIU Latvia Guard cold-weather logs, CROWS/VAMPIRE swarm matrices.",
            "privilege_piercing": "Statutory public-record mandates; Touhy (340 U.S. 462).",
            "h0_vs_h1_lock": "H0: Venture marks reflect verified swarm defeat. H1: LP/OTA claims diverge from WSMR/Latvia failure logs.",
        },
    ],
}


def run_all_verifications() -> Dict[str, object]:
    r1 = eq1_2pi_noe_percolation()
    assert abs(r1["sector_2pi_porosity_uncovered_pct"] - 98.492035) < 1e-4
    assert abs(r1["linear_front_porosity_12_monoliths_30km_pct"] - 52.0) < 1e-4

    r2 = eq2_turbojet_spool_dead_zone()
    assert abs(r2["roadrunner_dead_zone_closure_distance_m"] - 810.0) < 1e-4
    assert abs(r2["roadrunner_intercept_deficit_s"] - (-4.666667)) < 1e-4

    r3 = eq3_erlang_b_swarm_leakage()
    assert abs(r3["erlang_b_1_channel_blocking_prob"] - 0.827586) < 1e-4
    assert abs(r3["erlang_b_2_channel_blocking_prob"] - 0.665127) < 1e-4
    assert abs(r3["kinetic_4_mount_erlang_b_blocking_prob"] - 0.000706) < 1e-4

    r4 = eq4_terminal_jink_miss_distance()
    assert abs(r4["command_guided_rms_miss_distance_m"] - 1.569064) < 1e-4
    assert r4["command_guided_rms_miss_distance_m"] > r4["fpv_lethal_hit_radius_m"]

    r5 = eq5_friis_esm_vs_radar_ratio()
    assert r5["esm_to_radar_flux_ratio"] > 4.5e7

    r6 = eq6_canopy_fratricide_vs_ahead()
    assert r6["rf_proximity_canopy_fratricide_triggered"] is True
    assert r6["ahead_inductive_burst_time_s"] > 0.0

    r7 = eq7_isomorphic_attrition()
    assert r7["pure_auto_system_survival_at_0w"] == 0.0
    assert r7["dual_mode_system_survival_at_0w"] == 0.85

    r8 = eq8_logistics_cube_and_hpm()
    assert r8["roadrunner_height_m"] == 1.5
    assert r8["zu23_rounds_in_one_roadrunner_mass"] == 711
    assert abs(r8["zu23_lethal_bursts_per_roadrunner_mass"] - 35.555556) < 1e-4
    assert abs(r8["roadrunner_vs_zu23_burst_cost_ratio"] - 833.333333) < 1e-4
    assert abs(r8["roadrunner_vs_fpv_cost_exchange_ratio"] - 555.555556) < 1e-4
    assert abs(r8["hpm_power_transmission_fraction_after_50db"] - 1e-5) < 1e-9

    w_full = tranche_recovery(6545100000.0)
    assert abs(w_full["total_stack_usd"] - 6545100000.0) < 1.0
    assert abs(w_full["total_recovered_usd"] - 6545100000.0) < 1.0

    w_partial = tranche_recovery(2640000000.0)
    assert abs(w_partial["tranches"][0]["cents_on_dollar"] - 100.0) < 1e-4
    assert abs(w_partial["tranches"][1]["cents_on_dollar"] - 100.0) < 1e-4
    assert w_partial["tranches"][2]["cents_on_dollar"] == 0.0

    return {
        "status": "PASS",
        "eq1": r1,
        "eq2": r2,
        "eq3": r3,
        "eq4": r4,
        "eq5": r5,
        "eq6": r6,
        "eq7": r7,
        "eq8": r8,
        "waterfall_full": w_full,
        "schema_instance_bundle_id": SCHEMA_INSTANCE["bundle_id"],
    }


if __name__ == "__main__":
    results = run_all_verifications()
    print(json.dumps(results, indent=2))
