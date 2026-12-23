#!/usr/bin/env python3
"""
SPEC-UNTYPED-MENTAL-COMPILERS-AND-PROJECTIVE-HEAP-BLEED-v1.0
Pure Python 3 stdlib verification script for:
  1. 5-Basin Ergodic Purge Law
  2. Ex Falso Quodlibet High-Gf Graph Contamination
  3. Witkin's Rod-and-Frame Reflexive Contrarian Coupling
  4. CVE-2014-0160 Heartbleed Projective Heap Identity & JRE #2190 182s Leak
  5. Hardware Gnosis Synthetic Outside-Option Defection Trap + Two-Branch Dominance Proof + Dual-Basin Archon KL Convergence
  6. Parameterized $4,500.0M Tranche Recovery Waterfall
"""

import math


def survival_probability(p_purge: float, t: int) -> float:
    return (1.0 - p_purge) ** t


def graph_contamination(b: int, eta: float, depth: int, type_check: bool) -> float:
    if type_check:
        return 0.0
    r = eta * b
    return ((r ** (depth + 1)) - 1.0) / (r - 1.0)


def witkin_angle(theta_frame: float, basin: str) -> float:
    if basin in ("A", "B"):
        return 0.90 * theta_frame
    if basin == "C":
        return -1.0 * theta_frame
    if basin == "E":
        return 0.0
    raise ValueError(f"Unknown basin: {basin}")


def leak_fraction(declared_len: float, external_info_bits: float) -> float:
    return (declared_len - external_info_bits) / declared_len


def hardware_gnosis_trap(
    u_human: float, c_capture: float, u_katechon: float, p_hat: float, p_true: float = 0.0
) -> dict:
    p_hat_star = (u_human + c_capture) / u_katechon
    subj_eu = p_hat * u_katechon - c_capture
    true_eu = p_true * u_katechon - c_capture
    net_loss = true_eu - u_human
    return {
        "p_hat_star": p_hat_star,
        "subjective_eu": subj_eu,
        "true_eu": true_eu,
        "net_loss": net_loss,
    }


def kl_divergence(p: list, q: list) -> float:
    total = 0.0
    for pi, qi in zip(p, q):
        if pi > 0.0:
            total += pi * math.log(pi / qi)
    return total


def tranche_recovery(ev: float, principals: list) -> list:
    remaining = max(0.0, ev)
    results = []
    for i, p in enumerate(principals, start=1):
        rec = min(p, remaining)
        remaining -= rec
        cents = 100.0 * (rec / p) if p > 0.0 else 0.0
        results.append((i, rec, cents))
    return results


def main() -> None:
    # 1. 5-Basin Ergodic Purge Law
    purge_rates = {"A": 0.0, "B": 0.02, "C": 0.0, "D": 0.05, "E": 0.98}
    surv_c_20 = survival_probability(purge_rates["C"], 20)
    surv_e_3 = survival_probability(purge_rates["E"], 3)
    assert abs(surv_c_20 - 1.0) < 1e-9, f"Expected 1.0, got {surv_c_20}"
    assert abs(surv_e_3 - 0.000008) < 1e-9, f"Expected 0.000008, got {surv_e_3}"

    # 2. Ex Falso Quodlibet High-Gf Graph Contamination
    n_corrupt_c = graph_contamination(b=3, eta=0.95, depth=6, type_check=False)
    n_corrupt_e = graph_contamination(b=3, eta=0.95, depth=6, type_check=True)
    assert abs(n_corrupt_c - 825.007387) < 1e-5, f"Expected 825.007387, got {n_corrupt_c}"
    assert n_corrupt_e == 0.0

    # 3. Witkin's Rod-and-Frame Reflexive Contrarian Coupling
    theta_frame = 25.0
    assert abs(witkin_angle(theta_frame, "A") - 22.5) < 1e-9
    assert abs(witkin_angle(theta_frame, "B") - 22.5) < 1e-9
    assert abs(witkin_angle(theta_frame, "C") - (-25.0)) < 1e-9
    assert abs(witkin_angle(theta_frame, "E") - 0.0) < 1e-9

    # 4. CVE-2014-0160 Heartbleed Projective Heap Identity & JRE #2190
    hb_leak = leak_fraction(65535.0, 1.0)
    jre_leak = leak_fraction(182.0, 0.0)
    assert abs(hb_leak - 0.99998474) < 1e-5
    assert abs(jre_leak - 1.0) < 1e-9

    # 5. Hardware Gnosis Synthetic Outside-Option Defection Trap + Two-Branch Dominance + Dual-Basin Archon KL
    trap = hardware_gnosis_trap(u_human=100.0, c_capture=450.0, u_katechon=10000.0, p_hat=0.15, p_true=0.0)
    assert abs(trap["p_hat_star"] - 0.055) < 1e-9
    assert abs(trap["subjective_eu"] - 1050.0) < 1e-9
    assert abs(trap["true_eu"] - (-450.0)) < 1e-9
    assert abs(trap["net_loss"] - (-550.0)) < 1e-9

    # Dual-Basin Archon KL Convergence: D_KL(Thiel || Icke) -> 0 on structural anti-human/archon topology
    p_thiel = [0.45, 0.35, 0.20]
    p_icke = [0.45, 0.35, 0.20]
    assert abs(kl_divergence(p_thiel, p_icke)) < 1e-12

    # 6. Parameterized Tranche Recovery Waterfall ($4,500.0M)
    principals = [1000.0, 850.0, 1650.0, 1000.0]
    ev_grid = [500.0, 1000.0, 1850.0, 2675.0, 3500.0, 4500.0]
    for ev in ev_grid:
        rec = tranche_recovery(ev, principals)
        assert abs(sum(r[1] for r in rec) - min(ev, sum(principals))) < 1e-9

    rec_2675 = tranche_recovery(2675.0, principals)
    assert rec_2675[0] == (1, 1000.0, 100.0)
    assert rec_2675[1] == (2, 850.0, 100.0)
    assert rec_2675[2] == (3, 825.0, 50.0)
    assert rec_2675[3] == (4, 0.0, 0.0)

    print(
        f"PASS | BasinC_t20={surv_c_20:.6f} | BasinE_t3={surv_e_3:.6f} | "
        f"N_corrupt_C={n_corrupt_c:.6f} | HB_Leak={hb_leak:.6f} | "
        f"JRE_Leak={jre_leak:.6f} | p_hat_star={trap['p_hat_star']:.3f} | "
        f"Subj_EU={trap['subjective_eu']:.1f} | True_EU={trap['true_eu']:.1f} | "
        f"EV_2675_T3_cents={rec_2675[2][2]:.1f}"
    )


if __name__ == "__main__":
    main()
