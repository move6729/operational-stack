#!/usr/bin/env python3
"""Human Actuator Variety Collapse and Sovereign OODA Truncation proof.

Pure Python 3 stdlib. Implements six governing equations and the
parameterized tranche_recovery(ev) waterfall. Exits 0 on all assertions.
"""
import json
import math

# Eq 1 constants
V_ARCHITECT_BITS = 1000.0
V_COMPILER_BITS = 600.0
V_ACTUATORS_1970_BITS = 450.0
V_ACTUATORS_2026_BITS = 36.0

# Eq 2 constants
D_STEPS = 6
TAU_STEP_S = 300.0
LAMBDA_IRQ_LOW = 0.0002
LAMBDA_IRQ_HIGH = 0.0050

# Eq 3 constants
TAU_CAPEX_YRS = 2.5
TAU_SCHOOL_YRS = 4.0
TAU_MYELIN_YRS = 10.0
T_MOBILIZATION_YRS = 3.0
TAU_LAG_50PCT_YRS = TAU_SCHOOL_YRS + TAU_MYELIN_YRS

# Eq 4 constants
P_NOVEL = 0.30
C_BLAME = 100.0
BASELINE_FAILURE_RATE = 0.02

# Eq 5 constants
N_WORKFORCE = 80_000_000
W_MEAN_USD = 100_000.0
PHI_ACTUATOR = 0.20
BOTTLENECK_MULTIPLIER = 1.55

# Eq 6 constants
TRANCHE_DEFS = [
    {
        "tranche": "T1",
        "principal_musd": 10000.0,
        "coupon_pik": "N/A (sustainment backlog)",
        "collateral_guarantor_box": "DoD/Navy/Air Force proprietary black-box sustainment & CLS backlogs (F-35 ODIN, LCS, M-SHORAD)",
        "seniority": 1,
        "breakeven_ev_musd": 10000.0,
    },
    {
        "tranche": "T2",
        "principal_musd": 8500.0,
        "coupon_pik": "N/A (service revenue)",
        "collateral_guarantor_box": "Deere & Co. / Apple Inc. proprietary diagnostic and parts-pairing service revenue; FTC/antitrust exposure",
        "seniority": 2,
        "breakeven_ev_musd": 18500.0,
    },
    {
        "tranche": "T3",
        "principal_musd": 9500.0,
        "coupon_pik": "N/A (ad-revenue)",
        "collateral_guarantor_box": "Meta / Snap youth and adolescent algorithmic interrupt ad-revenue; multi-state AG / MDL 3047 exposure",
        "seniority": 3,
        "breakeven_ev_musd": 28000.0,
    },
    {
        "tranche": "T4",
        "principal_musd": 7000.0,
        "coupon_pik": "N/A (SaaS/BDC credit)",
        "collateral_guarantor_box": "Workday / OBDC / ARCC / BXSL private-equity EdTech and HR credential-filtering SaaS credit exposure",
        "seniority": 4,
        "breakeven_ev_musd": 35000.0,
    },
]
TOTAL_STACK_MUSD = sum(t["principal_musd"] for t in TRANCHE_DEFS)


def eq_1_series_cascade():
    delivered_1970 = min(V_ARCHITECT_BITS, V_COMPILER_BITS, V_ACTUATORS_1970_BITS)
    delivered_2026 = min(V_ARCHITECT_BITS, V_COMPILER_BITS, V_ACTUATORS_2026_BITS)
    drop_pct = (delivered_1970 - delivered_2026) / delivered_1970 * 100.0
    stranded_pct = (V_COMPILER_BITS - delivered_2026) / V_COMPILER_BITS * 100.0
    return {
        "V_Architect_bits": V_ARCHITECT_BITS,
        "V_Compiler_bits": V_COMPILER_BITS,
        "V_Actuators_1970_bits": V_ACTUATORS_1970_BITS,
        "V_Actuators_2026_bits": V_ACTUATORS_2026_BITS,
        "V_Delivered_1970_bits": delivered_1970,
        "V_Delivered_2026_bits": delivered_2026,
        "delivered_variety_drop_pct": drop_pct,
        "stranded_compiler_capacity_pct": stranded_pct,
    }


def eq_2_poisson_irq():
    p_low = math.exp(-LAMBDA_IRQ_LOW * D_STEPS * TAU_STEP_S)
    p_high = math.exp(-LAMBDA_IRQ_HIGH * D_STEPS * TAU_STEP_S)
    collapse = p_low / p_high
    return {
        "D_steps": D_STEPS,
        "tau_step_s": TAU_STEP_S,
        "lambda_IRQ_low_per_s": LAMBDA_IRQ_LOW,
        "lambda_IRQ_high_per_s": LAMBDA_IRQ_HIGH,
        "P_complete_low": p_low,
        "P_complete_high": p_high,
        "collapse_factor": collapse,
    }


def eq_3_myelination_hysteresis(t_yrs):
    k_phys = 1.0 - math.exp(-t_yrs / TAU_CAPEX_YRS)
    v_hum = 1.0 - math.exp(-max(0.0, t_yrs - TAU_SCHOOL_YRS) / TAU_MYELIN_YRS)
    return k_phys, v_hum


def eq_4_sop_reward_inversion():
    improvise_payoff = P_NOVEL * (-C_BLAME)
    checklist_payoff = 0.0
    equilibrium = "CHECKLIST" if checklist_payoff > improvise_payoff else "IMPROVISE"
    checklist_failure_rate = P_NOVEL
    surge = checklist_failure_rate / BASELINE_FAILURE_RATE
    return {
        "p_novel": P_NOVEL,
        "C_blame": C_BLAME,
        "improvise_expected_payoff": improvise_payoff,
        "checklist_expected_payoff": checklist_payoff,
        "nash_equilibrium": equilibrium,
        "baseline_failure_rate": BASELINE_FAILURE_RATE,
        "checklist_failure_rate": checklist_failure_rate,
        "failure_surge_factor": surge,
    }


def eq_5_macro_dwl():
    wage_pool = N_WORKFORCE * W_MEAN_USD
    direct_waste = wage_pool * PHI_ACTUATOR
    total_dwl = direct_waste * BOTTLENECK_MULTIPLIER
    return {
        "W_mean_usd": W_MEAN_USD,
        "wage_pool_usd": wage_pool,
        "phi_actuator": PHI_ACTUATOR,
        "direct_waste_usd": direct_waste,
        "bottleneck_multiplier": BOTTLENECK_MULTIPLIER,
        "total_dwl_usd": total_dwl,
        "total_dwl_billions_usd": total_dwl / 1_000_000_000.0,
    }


def tranche_recovery(ev_musd):
    remaining = max(0.0, float(ev_musd))
    rows = []
    for t in TRANCHE_DEFS:
        principal = t["principal_musd"]
        recovery = min(remaining, principal)
        remaining -= recovery
        rows.append(
            {
                "tranche": t["tranche"],
                "principal_musd": principal,
                "recovery_musd": recovery,
                "recovery_cents_on_dollar": recovery / principal,
                "seniority": t["seniority"],
                "breakeven_ev_musd": t["breakeven_ev_musd"],
            }
        )
    return {
        "ev_musd": float(ev_musd),
        "tranches": rows,
        "residual_ev_musd": remaining,
    }


def main():
    e1 = eq_1_series_cascade()
    assert e1["V_Delivered_1970_bits"] == 450.0
    assert e1["V_Delivered_2026_bits"] == 36.0
    assert abs(e1["delivered_variety_drop_pct"] - 92.0) < 1e-12
    assert abs(e1["stranded_compiler_capacity_pct"] - 94.0) < 1e-12

    e2 = eq_2_poisson_irq()
    assert abs(e2["P_complete_low"] - 0.697676326071031) < 1e-12
    assert abs(e2["P_complete_high"] - 0.00012340980408667956) < 1e-15
    assert round(e2["collapse_factor"], 1) == 5653.3

    k3, v3 = eq_3_myelination_hysteresis(T_MOBILIZATION_YRS)
    k14, v14 = eq_3_myelination_hysteresis(TAU_LAG_50PCT_YRS)
    assert abs(k3 - 0.6988057880877979) < 1e-12
    assert abs(v3 - 0.0) < 1e-12
    assert abs(v14 - 0.6321205588285577) < 1e-12
    assert v14 > 0.5
    assert TAU_LAG_50PCT_YRS == 14.0

    e4 = eq_4_sop_reward_inversion()
    assert e4["improvise_expected_payoff"] == -30.0
    assert e4["checklist_expected_payoff"] == 0.0
    assert e4["nash_equilibrium"] == "CHECKLIST"
    assert e4["checklist_failure_rate"] == 0.30
    assert e4["failure_surge_factor"] == 15.0

    e5 = eq_5_macro_dwl()
    assert e5["wage_pool_usd"] == 8_000_000_000_000.0
    assert e5["direct_waste_usd"] == 1_600_000_000_000.0
    assert e5["total_dwl_usd"] == 2_480_000_000_000.0
    assert e5["total_dwl_billions_usd"] == 2480.0

    assert TOTAL_STACK_MUSD == 35000.0
    sample = {}
    for ev in [0.0, 5000.0, 10000.0, 15000.0, 18500.0, 25000.0, 28000.0, 35000.0, 50000.0]:
        sample[ev] = tranche_recovery(ev)
    assert sample[0.0]["tranches"][0]["recovery_musd"] == 0.0
    assert sample[5000.0]["tranches"][0]["recovery_musd"] == 5000.0
    assert sample[10000.0]["tranches"][0]["recovery_cents_on_dollar"] == 1.0
    assert sample[15000.0]["tranches"][1]["recovery_musd"] == 5000.0
    assert abs(sample[15000.0]["tranches"][1]["recovery_cents_on_dollar"] - 0.5882352941176471) < 1e-12
    assert sample[18500.0]["tranches"][1]["recovery_cents_on_dollar"] == 1.0
    assert sample[25000.0]["tranches"][2]["recovery_musd"] == 6500.0
    assert abs(sample[25000.0]["tranches"][2]["recovery_cents_on_dollar"] - 0.6842105263157895) < 1e-12
    assert sample[28000.0]["tranches"][2]["recovery_cents_on_dollar"] == 1.0
    assert sample[35000.0]["tranches"][3]["recovery_cents_on_dollar"] == 1.0
    assert sample[50000.0]["residual_ev_musd"] == 15000.0

    print(
        json.dumps(
            {
                "status": "ok",
                "eq_1": e1,
                "eq_2": e2,
                "eq_3": {
                    "K_phys_at_3yrs": k3,
                    "V_hum_at_3yrs": v3,
                    "V_hum_at_14yrs": v14,
                },
                "eq_4": e4,
                "eq_5": e5,
                "eq_6_total_stack_musd": TOTAL_STACK_MUSD,
            },
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
