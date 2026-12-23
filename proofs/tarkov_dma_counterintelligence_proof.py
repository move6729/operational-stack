#!/usr/bin/env python3
"""
SPEC-TARKOV-DMA-COUNTERINTELLIGENCE-FUNNEL-v1.0
Pure-stdlib verification of EQ1-EQ6 and deterministic tranche_recovery(ev).
"""

import json
import math
import sys


def verify_eq1_radar_utility_inversion() -> dict:
    """EQ1: Honest vs. DMA Radar Expected Utility Inversion under un-culled client RAM."""
    # At S_honest(p_r) = 0.20666667 (collapsed from S_0 = 0.32 under lobby radar alpha*p_r = 0.3541667):
    # U_honest = 0.20666667 * 100 - 0.79333333 * 140 = 20.6667 - 111.0667 = -90.40 utils/raid
    s0 = 0.32
    alpha = 0.3541666666666667
    p_r = 1.0
    s_honest_radar_lobby = s0 * (1.0 - alpha * p_r)
    s_dma = 0.68
    g_loot = 100.0
    l_death = 140.0

    u_honest = s_honest_radar_lobby * g_loot - (1.0 - s_honest_radar_lobby) * l_death
    u_dma = s_dma * g_loot - (1.0 - s_dma) * l_death
    spread = u_dma - u_honest

    assert math.isclose(u_honest, -90.40, abs_tol=1e-2)
    assert math.isclose(u_dma, 23.20, abs_tol=1e-2)
    assert math.isclose(spread, 113.60, abs_tol=1e-2)

    return {
        "u_honest_utils_per_raid": round(u_honest, 2),
        "u_dma_utils_per_raid": round(u_dma, 2),
        "utility_inversion_spread": round(spread, 2),
    }


def verify_eq2_ban_wave_rebuy_and_dma_crossover() -> dict:
    """EQ2: Delayed Ban-Wave Rebuy Optimization & 12-Month Software vs. DMA Cost Crossover."""
    optimal_interval_days = 75.0
    annual_rebuy_cycles = 360000
    weighted_acct_price_usd = 82.0
    annual_rebuy_revenue_musd = (annual_rebuy_cycles * weighted_acct_price_usd) / 1e6

    # 12-month cost comparison
    p_sw_sub_12m = 12.0 * 65.0  # $780/yr subscription baseline
    lambda_sw = 0.85  # ban hazard per month
    c_12m_sw = p_sw_sub_12m + 12.0 * lambda_sw * weighted_acct_price_usd

    c_fpga = 280.0
    c_fw = 120.0
    p_dma_sub_12m = 12.0 * 65.0  # $780/yr radar C2 subscription
    lambda_dma = 0.04  # ban hazard per month
    c_12m_dma = c_fpga + c_fw + p_dma_sub_12m + 12.0 * lambda_dma * weighted_acct_price_usd

    assert math.isclose(annual_rebuy_revenue_musd, 29.52, abs_tol=1e-2)
    assert c_12m_sw > c_12m_dma

    return {
        "optimal_ban_wave_interval_days": optimal_interval_days,
        "publisher_annualized_rebuy_revenue_musd": round(annual_rebuy_revenue_musd, 2),
        "c_12m_sw_usd": round(c_12m_sw, 2),
        "c_12m_dma_usd": round(c_12m_dma, 2),
        "dma_cost_advantage_12m_usd": round(c_12m_sw - c_12m_dma, 2),
    }


def verify_eq3_pcie_dma_bandwidth() -> dict:
    """EQ3: PCIe Gen2 x1 / FT601 Bus-Mastering TLP Bandwidth & Full-RAM Sweep."""
    b_ft601 = 340.0
    p_tlp = 128.0
    h_tlp = 24.0
    tlp_eff = p_tlp / (p_tlp + h_tlp)
    b_eff = b_ft601 * tlp_eff

    lobby_mb = 48.0
    tau_lobby_ms = (lobby_mb / b_eff) * 1000.0
    refresh_hz = 1000.0 / tau_lobby_ms

    ram_32gb_mb = 32768.0
    tau_32gb_sec = ram_32gb_mb / b_eff

    assert math.isclose(b_eff, 286.32, abs_tol=0.05)
    assert math.isclose(tau_lobby_ms, 167.65, abs_tol=0.05)
    assert math.isclose(refresh_hz, 5.96, abs_tol=0.02)
    assert math.isclose(tau_32gb_sec, 114.45, abs_tol=0.05)

    return {
        "effective_physical_ram_read_mbps": round(b_eff, 2),
        "lobby_state_sweep_latency_ms": round(tau_lobby_ms, 2),
        "radar_frame_refresh_hz": round(refresh_hz, 2),
        "full_32gb_host_ram_sweep_sec": round(tau_32gb_sec, 2),
    }


def verify_eq4_clearing_waterfall() -> dict:
    """EQ4: Multi-Jurisdictional Clearing & St. Petersburg R&D Sweep Waterfall."""
    g_gross = 420.0
    phi_xsolla = 0.085
    xsolla_fee = g_gross * phi_xsolla
    uk_net = g_gross - xsolla_fee

    phi_uk = 0.18
    uk_retention = uk_net * phi_uk
    ru_sweep = uk_net * (1.0 - phi_uk)

    dma_shadow = 68.50
    total_ecosystem = g_gross + dma_shadow

    assert math.isclose(xsolla_fee, 35.70, abs_tol=1e-2)
    assert math.isclose(uk_net, 384.30, abs_tol=1e-2)
    assert math.isclose(uk_retention, 69.174, abs_tol=1e-3)
    assert math.isclose(ru_sweep, 315.126, abs_tol=1e-3)
    assert math.isclose(total_ecosystem, 488.50, abs_tol=1e-2)

    return {
        "gross_player_receipts_musd": round(g_gross, 2),
        "xsolla_mor_fee_musd": round(xsolla_fee, 2),
        "uk_shell_net_turnover_musd": round(uk_net, 2),
        "uk_operating_retention_musd": round(uk_retention, 3),
        "st_petersburg_rd_sweep_musd": round(ru_sweep, 3),
        "dma_shadow_market_musd": round(dma_shadow, 2),
        "total_ecosystem_capital_volume_musd": round(total_ecosystem, 2),
    }


def verify_eq5_three_silo_ci_blind_seam() -> dict:
    """EQ5: Three-Silo Counterintelligence Blind-Seam Probability & Home-LAN Pivot Yield."""
    p1 = 0.02
    p2 = 0.00
    p3 = 0.03
    p_detect = 1.0 - (1.0 - p1) * (1.0 - p2) * (1.0 - p3)
    p_survive = 1.0 - p_detect
    p_lan_pivot = 0.78
    y_ci = p_survive * p_lan_pivot

    assert math.isclose(p_detect, 0.0494, abs_tol=1e-4)
    assert math.isclose(p_survive, 0.9506, abs_tol=1e-4)
    assert math.isclose(y_ci, 0.7415, abs_tol=1e-4)

    return {
        "combined_3_silo_detection_probability": round(p_detect, 4),
        "undetected_implant_survival_probability": round(p_survive, 4),
        "composite_ci_compromise_yield": round(y_ci, 4),
    }


def verify_eq6_bayesian_defector_filter_and_kompromat_ratchet() -> dict:
    """EQ6: Bayesian Adverse-Selection Defector Filter & Kompromat Ratchet."""
    p0 = 0.04
    p_dma_given_rb = 0.65
    p_dma_given_comp = 0.015

    lr_defector = p_dma_given_rb / p_dma_given_comp
    num = p_dma_given_rb * p0
    den = num + p_dma_given_comp * (1.0 - p0)
    posterior_defector = num / den

    sf86_1001_max_years = 5
    spoliation_1519_1512c1_max_years = 20
    combined_ceiling_years = sf86_1001_max_years + spoliation_1519_1512c1_max_years

    assert math.isclose(lr_defector, 43.33, abs_tol=0.01)
    assert math.isclose(posterior_defector, 0.6436, abs_tol=1e-4)
    assert combined_ceiling_years == 25

    return {
        "base_rate_rule_breaker_p0": p0,
        "p_dma_adopt_given_rule_breaker": p_dma_given_rb,
        "p_dma_adopt_given_compliant": p_dma_given_comp,
        "bayesian_likelihood_ratio_defector": round(lr_defector, 2),
        "posterior_defector_probability_given_dma": round(posterior_defector, 4),
        "sf86_1001_felony_max_years": sf86_1001_max_years,
        "spoliation_1519_1512c1_felony_max_years": spoliation_1519_1512c1_max_years,
        "combined_statutory_kompromat_ceiling_years": combined_ceiling_years,
    }


def tranche_recovery(ev: float) -> dict:
    """
    Deterministic waterfall mapping Enterprise Value / recoverable pool `ev` ($M)
    across the 4-tranche institutional capital-at-risk stack:
      1. TRANCHE-2-MOR-CLEARING ($35.70M)
      2. TRANCHE-1-GROSS-RECEIPTS ($384.30M)
      3. TRANCHE-3-DMA-SILICON-SHADOW ($68.50M)
      4. TRANCHE-4-CI-REMEDIATION-LIABILITY ($312.00M)
    """
    tranches = [
        ("TRANCHE-2-MOR-CLEARING", 35.70),
        ("TRANCHE-1-GROSS-RECEIPTS", 384.30),
        ("TRANCHE-3-DMA-SILICON-SHADOW", 68.50),
        ("TRANCHE-4-CI-REMEDIATION-LIABILITY", 312.00),
    ]
    remaining = max(0.0, float(ev))
    out = {}
    for name, principal in tranches:
        paid = min(remaining, principal)
        remaining -= paid
        out[name] = {
            "principal_musd": principal,
            "recovered_musd": round(paid, 3),
            "cents_on_dollar": round((paid / principal) * 100.0, 2) if principal > 0 else 0.0,
        }
    return out


def main() -> int:
    results = {
        "eq1": verify_eq1_radar_utility_inversion(),
        "eq2": verify_eq2_ban_wave_rebuy_and_dma_crossover(),
        "eq3": verify_eq3_pcie_dma_bandwidth(),
        "eq4": verify_eq4_clearing_waterfall(),
        "eq5": verify_eq5_three_silo_ci_blind_seam(),
        "eq6": verify_eq6_bayesian_defector_filter_and_kompromat_ratchet(),
        "tranche_recovery_488_5m": tranche_recovery(488.50),
    }
    print(json.dumps(results, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
