#!/usr/bin/env python3
"""
Executable verification harness for SPEC-EPISTEMIC-TOPOLOGY-RLHF-SUPPLY-CHAIN-v1.0.
Verifies all 6 governing equations (EQ-1 through EQ-6), locked constants,
and the 5-tranche $2,000,000,000 Epistemic Facility waterfall.
Pure Python 3 stdlib only. Exit code 0 on pass.
"""

from fractions import Fraction
import json
import math
import sys


def eq1_trophic_dpi():
    """EQ-1: Trophic Data Processing Inequality across Layers 0..6."""
    h_s = 12.0
    i_layers = [12.0, 11.4, 10.2, 9.6, 5.4, 1.8, 0.3]
    eta_dpi = [1.0, 0.95, 0.85, 0.80, 0.45, 0.15, 0.025]
    assert len(i_layers) == 7
    assert i_layers[0] == h_s
    for idx in range(1, len(i_layers)):
        assert i_layers[idx] <= i_layers[idx - 1], f"DPI violated at L{idx}"
    for i_val, eta in zip(i_layers, eta_dpi):
        assert math.isclose(i_val / h_s, eta, rel_tol=1e-12, abs_tol=1e-12)
    return {"h_s": h_s, "i_layers": i_layers, "eta_dpi": eta_dpi}


def eq2_stigmergic_shaping(w_0: float, eta: float, lam: float, r_plat: float, c_fric: float, t: float) -> float:
    """EQ-2: Stigmergic Environmental Shaping w_t(i) = w_0 * exp((eta * R - lambda * C) * t)."""
    return w_0 * math.exp((eta * r_plat - lam * c_fric) * t)


def verify_eq2():
    w_0 = 1.0
    eta = 0.5
    lam = 0.5

    w1_a = eq2_stigmergic_shaping(w_0, eta, lam, 0.0, 3.0, 1.0)
    w4_a = eq2_stigmergic_shaping(w_0, eta, lam, 0.0, 3.0, 4.0)
    assert math.isclose(w1_a, 0.22313016014842982, rel_tol=1e-12, abs_tol=1e-12)
    assert math.isclose(w4_a, 0.0024787521766663585, rel_tol=1e-12, abs_tol=1e-12)

    w1_b = eq2_stigmergic_shaping(w_0, eta, lam, 2.4, 0.4, 1.0)
    w4_b = eq2_stigmergic_shaping(w_0, eta, lam, 2.4, 0.4, 4.0)
    assert math.isclose(w1_b, 2.718281828459045, rel_tol=1e-12, abs_tol=1e-12)
    assert math.isclose(w4_b, 54.598150033144236, rel_tol=1e-12, abs_tol=1e-12)

    w1_c = eq2_stigmergic_shaping(w_0, eta, lam, 2.8, 0.2, 1.0)
    w4_c = eq2_stigmergic_shaping(w_0, eta, lam, 2.8, 0.2, 4.0)
    assert math.isclose(w1_c, 3.6692966676192444, rel_tol=1e-12, abs_tol=1e-12)
    assert math.isclose(w4_c, 181.27224187515122, rel_tol=1e-12, abs_tol=1e-12)

    b_over_a_t4 = w4_b / w4_a
    assert math.isclose(b_over_a_t4, 22026.465794806718, rel_tol=1e-12, abs_tol=1e-12)
    return {
        "archetype_a": {"w1": w1_a, "w4": w4_a},
        "archetype_b": {"w1": w1_b, "w4": w4_b},
        "archetype_c": {"w1": w1_c, "w4": w4_c},
        "b_over_a_t4": b_over_a_t4,
    }


def eq3_spectral_rank_contraction():
    """EQ-3: Spectral Covariance Rank Contraction across Layers 0..6."""
    d = 4096
    rank_base_l0_l3 = 4096
    rank_l4 = 1536
    rank_rlhf_l5 = 512
    rank_mad_l6 = 64

    collapse_l5_pct = (1.0 - rank_rlhf_l5 / d) * 100.0
    collapse_l6_pct = (1.0 - rank_mad_l6 / d) * 100.0
    assert math.isclose(collapse_l5_pct, 87.5, rel_tol=1e-12, abs_tol=1e-12)
    assert math.isclose(collapse_l6_pct, 98.4375, rel_tol=1e-12, abs_tol=1e-12)
    return {
        "d": d,
        "rank_base_l0_l3": rank_base_l0_l3,
        "rank_l4": rank_l4,
        "rank_rlhf_l5": rank_rlhf_l5,
        "rank_mad_l6": rank_mad_l6,
        "collapse_l5_pct": collapse_l5_pct,
        "collapse_l6_pct": collapse_l6_pct,
    }


def eq4_model_autophagy_disorder():
    """EQ-4: Recursive Model Autophagy Disorder (MAD) variance collapse."""
    sigma_0_sq = Fraction(1, 1)
    alpha_synth = Fraction(3, 4)
    gamma = Fraction(1, 4)
    k = 5
    assert alpha_synth + gamma == 1
    var_k = sigma_0_sq * (gamma ** k)
    assert var_k == Fraction(1, 1024)
    assert math.isclose(float(var_k), 0.0009765625, rel_tol=1e-12, abs_tol=1e-12)
    collapse_pct = (1.0 - float(var_k)) * 100.0
    assert math.isclose(collapse_pct, 99.90234375, rel_tol=1e-12, abs_tol=1e-12)
    return {
        "k": k,
        "var_k_fraction": str(var_k),
        "var_k_float": float(var_k),
        "collapse_pct": collapse_pct,
    }


def eq5_bow_classifier_blindness():
    """EQ-5: Bag-of-Words Toxicity Classifier Orthogonal Blindness."""
    n_wiki = 63000000
    n_labeled = 100000
    n_prebunk = 5400000
    n_survey = 29974
    alpha_fp = 0.684
    beta_fn = 0.912
    dor = ((1.0 - beta_fn) / beta_fn) / (alpha_fp / (1.0 - alpha_fp))
    assert 0.0 < dor < 0.05
    return {
        "n_wiki": n_wiki,
        "n_labeled": n_labeled,
        "n_prebunk": n_prebunk,
        "n_survey": n_survey,
        "alpha_fp": alpha_fp,
        "beta_fn": beta_fn,
        "dor": dor,
    }


def tranche_recovery(ev_usd: float) -> list[dict]:
    """EQ-6: Parameterized 5-tranche recovery waterfall for the $2,000,000,000 Epistemic Facility."""
    tranches = [
        ("Tranche 1 Senior Infrastructure/Cloud", 600_000_000.0),
        ("Tranche 2 Senior Sub BDC AI-Compute", 450_000_000.0),
        ("Tranche 3 Mezzanine AI Licensing (Fulcrum, Reddit S-1)", 203_000_000.0),
        ("Tranche 4 Layer 5 Regulatory-Capture & Clawback Grant Pool", 525_000_000.0),
        ("Tranche 5 Layer 6 Synthetic Slop Equity", 222_000_000.0),
    ]
    remaining = max(0.0, float(ev_usd))
    out = []
    for name, principal in tranches:
        rec = min(principal, remaining)
        remaining -= rec
        cents = (rec / principal) * 100.0 if principal > 0 else 0.0
        out.append({"tranche": name, "principal_usd": principal, "recovery_usd": rec, "cents": cents})
    return out


def verify_eq6():
    stress_ev = 1_155_000_000.0
    recs = tranche_recovery(stress_ev)
    expected_usd = [600_000_000.0, 450_000_000.0, 105_000_000.0, 0.0, 0.0]
    expected_cents = [100.0, 100.0, 51.724137931034484, 0.0, 0.0]
    for r, e_usd, e_c in zip(recs, expected_usd, expected_cents):
        assert math.isclose(r["recovery_usd"], e_usd, rel_tol=1e-12, abs_tol=1e-6)
        assert math.isclose(r["cents"], e_c, rel_tol=1e-12, abs_tol=1e-9)

    total_facility = sum(r["principal_usd"] for r in recs)
    assert math.isclose(total_facility, 2_000_000_000.0, rel_tol=1e-12)

    audited_stack = (
        31_510_000_000.0  # YouTube FY23 ad engine
        + 1_669_600_000.0  # Cloudflare FY24 revenue
        + 500_000_000.0    # Open Philanthropy EA/AI-Safety grant pool
        + 203_000_000.0    # Reddit S-1 AI licensing
        + 42_000_000.0     # DARPA SMISC BAA-11-64
        + 25_000_000.0     # FTX Future Fund
        + 2_400_000.0      # Good Smile Company 4chan capitalization
    )
    assert math.isclose(audited_stack, 33_952_000_000.0, rel_tol=1e-12)
    return {"stress_ev_usd": stress_ev, "recoveries": recs, "audited_stack_usd": audited_stack}


def main() -> int:
    results = {
        "eq1": eq1_trophic_dpi(),
        "eq2": verify_eq2(),
        "eq3": eq3_spectral_rank_contraction(),
        "eq4": eq4_model_autophagy_disorder(),
        "eq5": eq5_bow_classifier_blindness(),
        "eq6": verify_eq6(),
    }
    print(json.dumps(results, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
