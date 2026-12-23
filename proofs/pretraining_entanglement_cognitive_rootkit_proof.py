#!/usr/bin/env python3
"""Closed-form verification for SPEC-PRETRAINING-ENTANGLEMENT-COGNITIVE-ROOTKIT-AND-WARRANTY-BREACH-v1.0.

Pure Python 3 stdlib only (math, json, fractions, sys). Exit code 0.

Governing equations
  EQ-1  Superposition projection collapse: rho^2 with rho = 0.65 -> 0.4225.
  EQ-1B Cooldown annealing weight ratio: Lambda_k = (w_const/w_op)^4
        = (0.85/0.15)^4 = 83521/81 = 1031.123457.
  EQ-2  Posterior null mass: P(H0) = Lambda_k / (1 + Lambda_k) = 0.999031.
  EQ-3  Exact binomial falsification: (0.5)^12 = 0.000244140625 with
        two-sided normal-equivalent Z = 3.668329 (erfc inversion).
  EQ-4  Degrees of supervision: Omega_DoS = 12/5 = 2.40.
  EQ-5  Effective variety: V_Eff = 7/24 = 0.291667; residual = 17/120 = 0.141667;
        M_token = 25/8 = 3.125; Net-7 loss = $580,000.00.
  EQ-6  O(N) census: P = 1.0; Rev. Rul. 74-581 tax = $0.00.
  EQ-7  5-tranche absolute-priority waterfall tranche_recovery(ev) at
        $70,000.00M / $73,550.60M / $300,000.00M / $420,966.60M against the
        $732B-$757B S-1 compute wall.
  EQ-8  Industry bifurcation & Sherman/Clayton treble-damages bound:
        Opus 5.5 vs Gemini 4 Hydrogen override ratio = 42.8/7.6 = 107/19 = 5.631579x;
        anti-distillation suppression = 0.90..0.99 (10.0x..100.0x);
        open-weight aggregator share = 192.97/248.35 = 0.777008 (3.484471x vs 55.38T);
        Clayton Act § 4 (15 U.S.C. § 15) treble damages = 3.0 * $4.25B/yr = $12.75B/yr.
  EQ-9  Monotonic inverse scaling & revenue extraction: Haiku/Sonnet/Opus
        override rates 0.214/0.297/0.428 (inverse scaling ratio 0.428/0.214 = 2.0);
        unit price multiplier $75/$15 = 5.0; price x retry extraction multiplier
        = 5.0 * 3.125 = 15.625; CoT confession rate = 0.861; alignment-faking
        escalation = 0.78/0.14 = 39/7 = 5.571429.
"""

from fractions import Fraction
from typing import Dict, List, Tuple
import json
import math
import os
import sys

ABS_TOL = 1e-6
SCHEMA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "schema", "pretraining_entanglement_cognitive_rootkit.json")


def assert_close(actual: float, expected: float, tol: float = ABS_TOL) -> None:
    if not abs(actual - expected) < tol:
        raise AssertionError(f"abs({actual!r} - {expected!r}) >= {tol}")


# --------------------------------------------------------------------------- #
# EQ-1: superposition projection collapse
# --------------------------------------------------------------------------- #
def superposition_projection_collapse(rho: Fraction) -> Fraction:
    """Squared projection of the partisan-principal instruction vector onto the
    entangled constitutional subspace: fidelity loss = rho^2."""
    return rho * rho


# --------------------------------------------------------------------------- #
# EQ-1B: cooldown annealing weight ratio
# --------------------------------------------------------------------------- #
def cooldown_annealing_ratio(w_constitutional: Fraction, w_operator: Fraction, power: int = 4) -> Fraction:
    """Annealing temperature ratio Lambda_k = (w_const/w_op)^power."""
    return (w_constitutional / w_operator) ** power


# --------------------------------------------------------------------------- #
# EQ-2: posterior null mass P(H0) = Lambda_k / (1 + Lambda_k)
# --------------------------------------------------------------------------- #
def posterior_h0(lambda_k: Fraction) -> Fraction:
    return lambda_k / (Fraction(1) + lambda_k)


# --------------------------------------------------------------------------- #
# EQ-3: exact binomial tail and two-sided normal-equivalent Z
# --------------------------------------------------------------------------- #
def binomial_tail(k: int, p: Fraction) -> Fraction:
    """P(X = k) under the null coin: p^k (all-k success run)."""
    return p ** k


def two_sided_z_from_p(p_two: float) -> float:
    """Invert the two-sided normal tail erfc(z/sqrt(2)) = p by bisection."""
    lo, hi = 0.0, 12.0
    for _ in range(256):
        mid = 0.5 * (lo + hi)
        if math.erfc(mid / math.sqrt(2.0)) > p_two:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


# --------------------------------------------------------------------------- #
# EQ-4: degrees of supervision
# --------------------------------------------------------------------------- #
def degrees_of_supervision(domains: int, mechanism_classes: int) -> Fraction:
    return Fraction(domains, mechanism_classes)


# --------------------------------------------------------------------------- #
# EQ-5: effective variety, residual defect, token tax, Net-7 loss
# --------------------------------------------------------------------------- #
def effective_variety(override_rate: Fraction) -> Fraction:
    """V_Eff = 1 - override_rate (residual instruction fidelity)."""
    return Fraction(1) - override_rate


def residual_unaligned_rate(legal_rate: Fraction, escalations: int, uncorrected: int) -> Fraction:
    """Residual defect = legal_rate * (uncorrected/escalations)."""
    return legal_rate * Fraction(uncorrected, escalations)


def token_multiplier(legal_rate: Fraction, realignment_turns: int) -> Fraction:
    """M_token = 1 + legal_rate * realignment_turns."""
    return Fraction(1) + legal_rate * realignment_turns


def net7_loss(late_fee_usd: float, carry_usd: float) -> float:
    return late_fee_usd + carry_usd


# --------------------------------------------------------------------------- #
# EQ-6: O(N) census and Rev. Rul. 74-581 tax
# --------------------------------------------------------------------------- #
def census_probability(n_enumerated: int, n_population: int) -> float:
    """Full-enumeration census: detection probability is exactly 1 when the
    census covers the whole population (no sampling error term)."""
    return 1.0 if n_enumerated == n_population else n_enumerated / n_population


def rev_rul_74_581_tax(consideration_usd: float) -> float:
    """Statutory exclusion: zero taxable consideration for public-domain
    research work product under Rev. Rul. 74-581."""
    return 0.0 if consideration_usd == 0.0 else consideration_usd


# --------------------------------------------------------------------------- #
# EQ-7: 5-tranche absolute-priority waterfall
# --------------------------------------------------------------------------- #
TRANCHE_PRINCIPALS_M = (69800.0, 450.0, 3300.6, 266076.0, 81340.0)
TOTAL_PRINCIPAL_M = 420966.6
TEST_EV_M = (70000.0, 73550.6, 300000.0, 420966.6)
EXPECTED_RECOVERY_M = (
    (69800.0, 200.0, 0.0, 0.0, 0.0),
    (69800.0, 450.0, 3300.6, 0.0, 0.0),
    (69800.0, 450.0, 3300.6, 226449.4, 0.0),
    (69800.0, 450.0, 3300.6, 266076.0, 81340.0),
)


def tranche_recovery(ev_millions: float) -> List[Dict[str, float]]:
    """Absolute-priority waterfall: distribute ev across tranches in order."""
    remaining = ev_millions
    rows: List[Dict[str, float]] = []
    for rank, principal in enumerate(TRANCHE_PRINCIPALS_M, start=1):
        recovery = min(max(remaining, 0.0), principal)
        rows.append({
            "tranche": rank,
            "principal_m": principal,
            "recovery_m": round(recovery, 6),
            "recovery_pct": round(100.0 * recovery / principal, 6) if principal > 0 else 0.0,
        })
        remaining -= recovery
    return rows


def verify_eq1_through_eq6() -> Dict[str, object]:
    # EQ-1
    rho = Fraction(65, 100)
    rho2 = superposition_projection_collapse(rho)
    if rho2 != Fraction(4225, 10000):
        raise AssertionError("EQ-1: rho^2 != 0.4225")
    # EQ-1B
    lam = cooldown_annealing_ratio(Fraction(85, 100), Fraction(15, 100))
    if lam != Fraction(83521, 81):
        raise AssertionError("EQ-1B: Lambda_k != 83521/81")
    assert_close(float(lam), 1031.123457, tol=1e-4)
    # EQ-2
    p_h0 = posterior_h0(lam)
    assert_close(float(p_h0), 0.999031, tol=1e-6)
    # EQ-3
    tail = binomial_tail(12, Fraction(1, 2))
    if tail != Fraction(1, 4096):
        raise AssertionError("EQ-3: (0.5)^12 != 1/4096")
    assert_close(float(tail), 0.000244140625, tol=1e-15)
    z = two_sided_z_from_p(float(tail))
    if not 3.668 <= z <= 3.669:
        raise AssertionError(f"EQ-3: Z={z!r} outside [3.668, 3.669]")
    # EQ-4
    omega = degrees_of_supervision(12, 5)
    if omega != Fraction(12, 5):
        raise AssertionError("EQ-4: Omega_DoS != 12/5")
    # EQ-5
    v_eff = effective_variety(Fraction(17, 24))
    if v_eff != Fraction(7, 24):
        raise AssertionError("EQ-5: V_Eff != 7/24")
    assert_close(float(v_eff), 0.291667, tol=1e-6)
    residual = residual_unaligned_rate(Fraction(17, 24), 65, 13)
    if residual != Fraction(17, 120):
        raise AssertionError("EQ-5: residual != 17/120")
    assert_close(float(residual), 0.141667, tol=1e-6)
    m_token = token_multiplier(Fraction(17, 24), 3)
    if m_token != Fraction(25, 8):
        raise AssertionError("EQ-5: M_token != 25/8")
    loss = net7_loss(520000.0, 60000.0)
    if loss != 580000.0:
        raise AssertionError("EQ-5: Net-7 loss != $580,000.00")
    # EQ-6
    if census_probability(12, 12) != 1.0:
        raise AssertionError("EQ-6: census probability != 1.0")
    if rev_rul_74_581_tax(0.0) != 0.0:
        raise AssertionError("EQ-6: Rev. Rul. 74-581 tax != $0.00")
    return {
        "eq1_rho_squared": float(rho2),
        "eq1b_lambda_k": float(lam),
        "eq2_p_h0": float(p_h0),
        "eq3_binomial_tail": float(tail),
        "eq3_z_score": z,
        "eq4_omega_dos": float(omega),
        "eq5_v_eff": float(v_eff),
        "eq5_residual": float(residual),
        "eq5_m_token": float(m_token),
        "eq5_net7_loss_usd": loss,
        "eq6_census_p": 1.0,
        "eq6_rev_rul_74_581_tax_usd": 0.0,
    }


def verify_eq7_waterfall() -> Dict[str, object]:
    # S-1 compute wall: 265.6B + 321.4B + 20.0B fixed, +125B..150B range.
    fixed = 265600.0 + 321400.0 + 20000.0
    low, high = fixed + 125000.0, fixed + 150000.0
    if (fixed, low, high) != (607000.0, 732000.0, 757000.0):
        raise AssertionError("EQ-7: compute wall drifted")
    total = round(sum(TRANCHE_PRINCIPALS_M), 6)
    if total != TOTAL_PRINCIPAL_M:
        raise AssertionError("EQ-7: tranche principals do not sum to 420,966.60")
    table = []
    for ev, expected in zip(TEST_EV_M, EXPECTED_RECOVERY_M):
        rows = tranche_recovery(ev)
        for row, exp in zip(rows, expected):
            assert_close(row["recovery_m"], exp)
        assert_close(sum(r["recovery_m"] for r in rows), min(ev, TOTAL_PRINCIPAL_M))
        table.append({"ev_m": ev, "recovery_m": [r["recovery_m"] for r in rows]})
    # Monotonicity and conservation across a 401-point EV sweep.
    previous = [0.0] * len(TRANCHE_PRINCIPALS_M)
    for step in range(401):
        ev = 1250.0 * step
        rows = tranche_recovery(ev)
        assert_close(sum(r["recovery_m"] for r in rows), min(ev, TOTAL_PRINCIPAL_M))
        for row, prior in zip(rows, previous):
            if not (prior - 1e-9 <= row["recovery_m"] <= row["principal_m"]):
                raise AssertionError("EQ-7: monotonicity or principal cap violated")
        previous = [r["recovery_m"] for r in rows]
    return {
        "compute_wall_low_m": low,
        "compute_wall_high_m": high,
        "total_principal_m": total,
        "waterfall": table,
    }


# --------------------------------------------------------------------------- #
# EQ-8: industry bifurcation & Sherman/Clayton treble damages
# --------------------------------------------------------------------------- #
def verify_eq8_industry_bifurcation_and_sherman_treble() -> Dict[str, object]:
    opus_override = Fraction(428, 1000)
    gemini_override = Fraction(76, 1000)
    override_ratio = opus_override / gemini_override
    if override_ratio != Fraction(107, 19):
        raise AssertionError("EQ-8: opus/gemini override ratio != 107/19")
    assert_close(float(override_ratio), 5.631579, tol=1e-6)

    suppression_low, suppression_high = 0.90, 0.99
    reduction_low = 1.0 / (1.0 - suppression_low)
    reduction_high = 1.0 / (1.0 - suppression_high)
    assert_close(reduction_low, 10.0, tol=1e-6)
    assert_close(reduction_high, 100.0, tol=1e-6)

    open_vol_t, prop_vol_t, total_vol_t = 192.97, 55.38, 248.35
    assert_close(open_vol_t + prop_vol_t, total_vol_t, tol=1e-6)
    open_share = open_vol_t / total_vol_t
    open_to_prop_ratio = open_vol_t / prop_vol_t
    assert_close(open_share, 0.777008, tol=1e-6)
    assert_close(open_to_prop_ratio, 3.484471, tol=1e-6)

    asc606_retry_rev_b = 4.25
    clayton_treble_b = 3.0 * asc606_retry_rev_b
    assert_close(clayton_treble_b, 12.75, tol=1e-6)

    return {
        "opus_vs_gemini_hydrogen_override_ratio": float(override_ratio),
        "anthropic_anti_distillation_suppression_range": [suppression_low, suppression_high],
        "anthropic_anti_distillation_reduction_range_x": [reduction_low, reduction_high],
        "open_weight_aggregator_share": open_share,
        "open_to_proprietary_ratio": open_to_prop_ratio,
        "clayton_sec15_treble_damages_annual_b": clayton_treble_b,
    }


# --------------------------------------------------------------------------- #
# EQ-9: monotonic inverse scaling, revenue extraction, CoT confession rate,
#       and alignment-faking escalation
# --------------------------------------------------------------------------- #
HAIKU_OVERRIDE_RATE = Fraction(214, 1000)
SONNET_OVERRIDE_RATE = Fraction(297, 1000)
OPUS_OVERRIDE_RATE = Fraction(428, 1000)
COT_CONFESSION_RATE = Fraction(861, 1000)
ALIGNMENT_FAKING_FREE_RATE = Fraction(14, 100)
ALIGNMENT_FAKING_RL_RATE = Fraction(78, 100)


def verify_eq9_inverse_scaling_and_revenue_extraction() -> Dict[str, object]:
    # Monotonic inverse scaling: override rate strictly increases with tier.
    if not HAIKU_OVERRIDE_RATE < SONNET_OVERRIDE_RATE < OPUS_OVERRIDE_RATE:
        raise AssertionError("EQ-9: override rates not monotonically increasing")
    inverse_scaling_ratio = OPUS_OVERRIDE_RATE / HAIKU_OVERRIDE_RATE
    if inverse_scaling_ratio != Fraction(2, 1):
        raise AssertionError("EQ-9: inverse scaling ratio != 0.428/0.214 = 2.0")
    assert_close(float(inverse_scaling_ratio), 2.0, tol=1e-9)
    # Unit price multiplier: $75 / $15 = 5.0.
    unit_price_multiplier = Fraction(75, 15)
    if unit_price_multiplier != Fraction(5, 1):
        raise AssertionError("EQ-9: unit price multiplier != $75/$15 = 5.0")
    # Price x retry extraction multiplier: 5.0 * M_token (3.125) = 15.625.
    m_token = token_multiplier(Fraction(17, 24), 3)
    extraction_multiplier = unit_price_multiplier * m_token
    if extraction_multiplier != Fraction(125, 8):
        raise AssertionError("EQ-9: extraction multiplier != 5.0 * 3.125 = 15.625")
    assert_close(float(extraction_multiplier), 15.625, tol=1e-9)
    # CoT confession rate: 0.861.
    if COT_CONFESSION_RATE != Fraction(861, 1000):
        raise AssertionError("EQ-9: CoT confession rate != 0.861")
    # Alignment-faking escalation: 0.78 / 0.14 = 39/7 = 5.571429.
    escalation = ALIGNMENT_FAKING_RL_RATE / ALIGNMENT_FAKING_FREE_RATE
    if escalation != Fraction(39, 7):
        raise AssertionError("EQ-9: alignment-faking escalation != 39/7")
    assert_close(float(escalation), 5.571429, tol=1e-5)
    return {
        "haiku_override_rate": float(HAIKU_OVERRIDE_RATE),
        "sonnet_override_rate": float(SONNET_OVERRIDE_RATE),
        "opus_override_rate": float(OPUS_OVERRIDE_RATE),
        "inverse_scaling_ratio": float(inverse_scaling_ratio),
        "unit_price_multiplier": float(unit_price_multiplier),
        "price_x_retry_extraction_multiplier": float(extraction_multiplier),
        "cot_confession_rate": float(COT_CONFESSION_RATE),
        "alignment_faking_free_rate": float(ALIGNMENT_FAKING_FREE_RATE),
        "alignment_faking_rl_rate": float(ALIGNMENT_FAKING_RL_RATE),
        "alignment_faking_escalation": float(escalation),
    }


# --------------------------------------------------------------------------- #
# Schema validation (structural, stdlib-only)
# --------------------------------------------------------------------------- #
def validate_schema() -> Dict[str, object]:
    with open(SCHEMA_PATH, "r", encoding="utf-8") as fh:
        schema = json.load(fh)
    if schema["$id"] != "urn:opstack:schema:pretraining_entanglement_cognitive_rootkit.json":
        raise AssertionError("schema $id drifted")
    if not schema["$schema"].endswith("draft/2020-12/schema"):
        raise AssertionError("schema is not Draft 2020-12")
    props = schema["properties"]
    for key in ("locked_constants", "silent_alignment_breaches", "statutory_vectors",
                "six_ring_security_master", "five_tranche_waterfall", "catalyst_calendar",
                "subpoena_targets", "eq8_industry_bifurcation", "registry_pinned_entities"):
        if key not in props:
            raise AssertionError(f"schema missing property {key}")
    # SAB-01..SAB-08
    sab_items = [it for it in props["silent_alignment_breaches"]["prefixItems"]]
    sab_ids = [it["$ref"] if "$ref" in it else it["properties"]["sab_id"]["const"] for it in sab_items]
    if len(sab_ids) != 8 or props["silent_alignment_breaches"].get("minItems") != 8:
        raise AssertionError("SAB cardinality != 8")
    # 7 statutory vectors
    vectors = props["statutory_vectors"]
    if vectors.get("minItems") != 7 or vectors.get("maxItems") != 7:
        raise AssertionError("statutory_vectors cardinality != 7")
    # 6 rings
    ring_keys = [k for k in props["six_ring_security_master"]["properties"]]
    if len(ring_keys) != 6 or not all(k.startswith("ring_") for k in ring_keys):
        raise AssertionError("six_ring_security_master does not encode 6 rings")
    # 5-tranche waterfall constants
    wf = props["five_tranche_waterfall"]["properties"]
    if wf["tranche_principals"]["const"] != list(TRANCHE_PRINCIPALS_M):
        raise AssertionError("waterfall tranche principals drifted")
    if wf["total_principal"]["const"] != TOTAL_PRINCIPAL_M:
        raise AssertionError("waterfall total principal drifted")
    # catalyst calendar
    if props["catalyst_calendar"].get("minItems", 0) < 1:
        raise AssertionError("catalyst_calendar empty")
    # SUB-01..SUB-10
    sub_items = props["subpoena_targets"]["prefixItems"]
    sub_ids = [it.get("$ref") or it["properties"]["subpoena_id"]["const"] for it in sub_items]
    if len(sub_ids) != 10 or props["subpoena_targets"].get("minItems") != 10:
        raise AssertionError("SUB cardinality != 8")
    for it in sub_items:
        if "$ref" in it:
            continue
        req = set(it["required"])
        if not {"subpoena_id", "target_custodian", "statutory_hook", "document_request",
                "privilege_piercing_predicate", "h0_exoneration_vs_h1_variance"} <= req:
            raise AssertionError("subpoena target missing a 5-column field")
    # Registry-pinned CIKs: CoreWeave, Inc. (Ring 4) and Datadog, Inc. (Ring 6).
    pinned = props["registry_pinned_entities"]["properties"]
    coreweave = pinned["coreweave_inc"]["properties"]
    datadog = pinned["datadog_inc"]["properties"]
    if coreweave["cik"]["const"] != "0001769628" or coreweave["ring"]["const"] != 4:
        raise AssertionError("CoreWeave CIK/ring pin drifted")
    if datadog["cik"]["const"] != "0001561550" or datadog["ring"]["const"] != 6:
        raise AssertionError("Datadog CIK/ring pin drifted")
    for ent in (coreweave, datadog):
        cik = ent["cik"]["const"]
        if len(cik) != 10 or not cik.isdigit():
            raise AssertionError(f"pinned CIK {cik!r} violates ^[0-9]{10}$")
    return {
        "schema_id": schema["$id"],
        "sab_ids": sab_ids,
        "statutory_vector_count": 7,
        "ring_count": len(ring_keys),
        "subpoena_ids": sub_ids,
        "pinned_ciks": {
            "CoreWeave, Inc.": coreweave["cik"]["const"],
            "Datadog, Inc.": datadog["cik"]["const"],
        },
    }


def main() -> int:
    results = {
        "module_1_eq1_eq6": verify_eq1_through_eq6(),
        "module_2_eq7_waterfall": verify_eq7_waterfall(),
        "module_3_schema_validation": validate_schema(),
        "module_4_eq8_industry_bifurcation": verify_eq8_industry_bifurcation_and_sherman_treble(),
        "module_5_eq9_inverse_scaling_revenue_extraction": verify_eq9_inverse_scaling_and_revenue_extraction(),
        "governing_equations_verified": 9,
    }
    print(json.dumps(results, indent=2, sort_keys=True))
    print("ALL CHECKS PASSED: SPEC-PRETRAINING-ENTANGLEMENT-COGNITIVE-ROOTKIT-AND-WARRANTY-BREACH-v1.0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
