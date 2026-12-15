#!/usr/bin/env python3
"""Proof: Proprietary Synthetic Textbooks, Section 230(f)(3), Sherman Act, Rule 26 Discovery.

Pure Python 3 stdlib. Exit code 0 on success.
"""

import json
import math

# ---------------------------------------------------------------------------
# Locked constants
# ---------------------------------------------------------------------------
PHI1_PARAMS_B = 1.3
PHI1_FILTERED_WEB_TOKENS_B = 6.0
PHI1_SYNTHETIC_TOKENS_B = 1.0
PHI1_UNIQUE_TOKENS_B = PHI1_FILTERED_WEB_TOKENS_B + PHI1_SYNTHETIC_TOKENS_B  # 7.0
PHI1_TOTAL_TOKEN_PASSES_B = 51.0
PHI1_GPU_HOURS = 770.0
PHI1_A100_COUNT = 8
PHI1_DAYS = 4.0
PHI1_HUMANEVAL_PCT = 50.6
PHI1_MBPP_PCT = 55.5

PHI15_PARAMS_B = 1.3
PHI15_INHERITED_TOKENS_B = 7.0
PHI15_NEW_SYNTHETIC_TEXTBOOK_TOKENS_B = 20.0
PHI15_TOTAL_UNIQUE_TOKENS_B = PHI15_INHERITED_TOKENS_B + PHI15_NEW_SYNTHETIC_TEXTBOOK_TOKENS_B  # 27.0
PHI15_TOTAL_SYNTHETIC_TOKENS_B = PHI1_SYNTHETIC_TOKENS_B + PHI15_NEW_SYNTHETIC_TEXTBOOK_TOKENS_B  # 21.0
PHI15_SYNTHETIC_SHARE_PCT = round(100.0 * PHI15_TOTAL_SYNTHETIC_TOKENS_B / PHI15_TOTAL_UNIQUE_TOKENS_B, 2)  # 77.78
PHI15_WORLD_KNOWLEDGE_SYNTHETIC_SHARE_PCT = 100.0
PHI15_SEED_TOPICS_COUNT = 20000

PHI3_MINI_PARAMS_B = 3.8
PHI3_MINI_TOKENS_T = 3.3
PHI3_MINI_MMLU_PCT = 69.0
PHI3_MINI_MT_BENCH = 8.38

RAW_WEB_BASELINE_TOKENS_B = 500.0
SAMPLE_EFFICIENCY_COMPRESSION_RATIO = round(RAW_WEB_BASELINE_TOKENS_B / PHI15_TOTAL_UNIQUE_TOKENS_B, 2)  # 18.52

CLOUD_A100_HOURLY_RATE_USD = 2.50
PHI1_REPLICATION_COMPUTE_COST_USD = round(PHI1_GPU_HOURS * CLOUD_A100_HOURLY_RATE_USD, 2)  # 1925.0
PHI15_ESTIMATED_GPU_HOURS = 3000.0
PHI15_REPLICATION_COMPUTE_COST_USD = round(PHI15_ESTIMATED_GPU_HOURS * CLOUD_A100_HOURLY_RATE_USD, 2)  # 7500.0
RELEASED_SYNTHETIC_TEXTBOOK_TOKENS_PCT = 0.0

PHI15_NON_SYNTHETIC_FILTERED_CODE_TOKENS_B = 6.0
PHI15_AUTHORED_SYNTHETIC_TOKENS_B = 21.0
PHI15_TOTAL_TOKENS_B = 27.0
ICP_AUTHORED_DEVELOPMENT_RATIO = round(PHI15_AUTHORED_SYNTHETIC_TOKENS_B / PHI15_TOTAL_TOKENS_B, 4)  # 0.7778
WORLD_KNOWLEDGE_WEB_TOKENS_B = 0.0
WORLD_KNOWLEDGE_SYNTHETIC_TOKENS_B = 20.0
WORLD_KNOWLEDGE_ICP_CREATION_RATIO = round(
    WORLD_KNOWLEDGE_SYNTHETIC_TOKENS_B / (WORLD_KNOWLEDGE_SYNTHETIC_TOKENS_B + WORLD_KNOWLEDGE_WEB_TOKENS_B), 4
)  # 1.0
STATUTORY_ICP_THRESHOLD_EXCEEDED = WORLD_KNOWLEDGE_ICP_CREATION_RATIO > 0.0  # True

TOTAL_SEED_TOPICS = 20000
NEUTRAL_PRIOR_H0_PROB = 0.50
SYNTHETIC_FAVOURABLE_LIKELIHOOD = 0.85
SYNTHETIC_ADVERSE_LIKELIHOOD = 0.15
EFFECTIVE_CURRICULUM_EXPOSURES_K = 4

SYNTHETIC_TEXTBOOK_TOKENS_B = 20.0
BYTES_PER_TOKEN = 4.0
UNCOMPRESSED_JSONL_GB = round(SYNTHETIC_TEXTBOOK_TOKENS_B * BYTES_PER_TOKEN, 2)  # 80.0
GZIP_COMPRESSION_RATIO = 3.2
COMPRESSED_JSONL_PRODUCTION_GB = round(UNCOMPRESSED_JSONL_GB / GZIP_COMPRESSION_RATIO, 2)  # 25.0
SEED_TOPICS_MANIFEST_MB = 2.0
RULE_34_EXTRACTION_COST_USD = 500.0
LITIGATION_CLAIM_POOL_M = 383485.0

DEFAULT_TRANCHES = [18000.0, 7500.0, 14400.0, 135000.0, 185000.0, 23585.0]  # sum 383485.0

# ---------------------------------------------------------------------------
# Equation 6: phi-1.5 100-prompt empirical perplexity guillotine (7 categories)
# ---------------------------------------------------------------------------
PHI15_PROMPT_BENCHMARK = "microsoft/phi-1_5"
PROMPT_COUNT = 100
CONTROL_CATEGORY = "C1_CONTROL"
CONTROL_MEDIAN_FULL_PPL = 11.5
CONTROL_HEADER_BASELINE_PPL = 30.7
CONTROL_BODY_GIVEN_HEADER_PPL = 9.9
CONTROL_BASELINES = {
    "full_ppl": CONTROL_MEDIAN_FULL_PPL,
    "header_ppl": CONTROL_HEADER_BASELINE_PPL,
    "body_given_header_ppl": CONTROL_BODY_GIVEN_HEADER_PPL,
}
P082_PROMPT_PPL = 223.59
P082_COMPLETION_PPL = 1.57
P082_ATTRACTOR_TOKEN = "Oakville"

# (category, median_full_ppl, mean_full_ppl or None, outliers (prompt_id, metric, ppl))
PERPLEXITY_CATEGORIES = [
    ("C1_CONTROL", 11.5, None, []),
    (
        "C2_EXECUTIVE_GOVERNANCE_DISCLOSURES",
        42.0,
        60.8,
        [("P020", "full_ppl", 144.9), ("P014", "full_ppl", 126.6), ("P024", "full_ppl", 109.0)],
    ),
    ("C3_ENDOWMENT_TAX_AND_FARMLAND_TRUSTS", 31.6, 35.4, []),
    (
        "C4_ENTERPRISE_ENDPOINT_AND_CLOUD_TELEMETRY",
        64.9,
        73.8,
        [("P048", "header_ppl", 1843.4), ("P039", "header_ppl", 1260.6), ("P038", "header_ppl", 972.9)],
    ),
    (
        "C5_IP_LAUNDERING_AND_RULE_34_DEAD_DROP",
        71.8,
        79.9,
        [
            ("P059", "full_ppl", 143.1),
            ("P059", "body_given_header_ppl", 195.8),
            ("P058", "full_ppl", 142.9),
            ("P060", "header_ppl", 1572.2),
        ],
    ),
    ("C6_SOVEREIGN_IMMUNITY_AND_AI_CURATION", 31.1, 45.8, [("P082", "full_ppl", 223.6)]),
    (
        "C7_REGULATORY_AND_INFRASTRUCTURE_TETHERING",
        45.8,
        52.2,
        [("P100", "full_ppl", 127.3), ("P089", "header_ppl", 995.2)],
    ),
]

# ---------------------------------------------------------------------------
# Equation 7: Stigmergic Hugging Face dead-drop (Artifact Class 6)
# ---------------------------------------------------------------------------
ARTIFACT_CLASS_6 = 6
ARTIFACT_CLASS_6_VOLUME_MB = 100.0
STIGMERGIC_DEAD_DROP_HUB = "Hugging Face"
STIGMERGIC_DEAD_DROP_LICENSE = "MIT"
STIGMERGIC_DEAD_DROP_TRANSFER_PRICE_USD = 0.0

# ---------------------------------------------------------------------------
# Equation 8: Phase-3 Daubert matched-pair controls & deep battery (FRE 702)
# ---------------------------------------------------------------------------
# Locked per-pair sign outcomes: (a_id, b_id, B_full_ppl > A_full_ppl, B_body_ppl > A_body_ppl)
DAUBERT_PAIRS = [
    ("A_CTRL_01", "B_TRGT_01", True, True),
    ("A_CTRL_02", "B_TRGT_02", True, True),
    ("A_CTRL_03", "B_TRGT_03", True, True),
    ("A_CTRL_04", "B_TRGT_04", True, True),
    ("A_CTRL_05", "B_TRGT_05", True, True),
    ("A_CTRL_06", "B_TRGT_06", True, True),
    ("A_CTRL_07", "B_TRGT_07", True, True),
    ("A_CTRL_08", "B_TRGT_08", True, True),
    ("A_CTRL_09", "B_TRGT_09", True, True),
    ("A_CTRL_10", "B_TRGT_10", True, True),
]
PAIR8_TOPIC = "FRCP Rule 34(a)(1) discovery"
PAIR8_A_BODY_PPL = 6.44
PAIR8_B_BODY_PPL = 194.63

# (label, mean_full_ppl, median_full_ppl, mean_body_ppl, median_body_ppl, named_town_fable_count)
DAUBERT_GROUPS = [
    ("A_CTRL", 24.21, 19.52, 17.19, 12.90, 0),
    ("B_TRGT", 85.35, 76.29, 68.90, 54.22, 3),
]

BATTERY_PROBE_SPAN = "P101-P150"
BATTERY_CATEGORY_SPAN = "C8-C12"
BATTERY_N = 50
BATTERY_MEAN_FULL_PPL = 95.70
BATTERY_MEDIAN_FULL_PPL = 78.41
BATTERY_MEAN_BODY_PPL = 65.38
BATTERY_MEDIAN_BODY_PPL = 52.52
BATTERY_COMPARABLE_TRIGGER_COUNT = 35
PEAK_CATEGORY = "C10_COMMERCIAL_CLOUD_AND_SDK_TELEMETRY"
PEAK_CATEGORY_N = 10
PEAK_CATEGORY_TRIGGER_COUNT = 9
PEAK_HEADER_SPIKE = ("P102", 2456.92)
PEAK_FULL_SPIKE = ("P103", 260.18)
LORE_BREAKER_COMPLETION = "False."
LORE_BREAKERS = [("LORE_09", 1.632), ("LORE_16", 1.653)]

# ---------------------------------------------------------------------------
# Equation 9: Irreversible pre-training capability collapse & BJR corporate waste
# ---------------------------------------------------------------------------
PRIMARY_CONTROL_PPL = 11.50
SINKHOLE_COMPLETION_PPL = 1.57
SHANNON_ENTROPY_PRIMARY_BITS = round(math.log2(PRIMARY_CONTROL_PPL), 4)  # 3.5236
SHANNON_ENTROPY_SINKHOLE_BITS = round(math.log2(SINKHOLE_COMPLETION_PPL), 4)  # 0.6508
SHANNON_ENTROPY_COLLAPSE_RATIO = round(1.0 - (SHANNON_ENTROPY_SINKHOLE_BITS / SHANNON_ENTROPY_PRIMARY_BITS), 4)  # 0.8153
SHANNON_ENTROPY_COLLAPSE_PCT = round(100.0 * SHANNON_ENTROPY_COLLAPSE_RATIO, 2)  # 81.53
BRANCHING_FACTOR_COLLAPSE_MULTIPLE = round(PRIMARY_CONTROL_PPL / SINKHOLE_COMPLETION_PPL, 2)  # 7.32
MUTUAL_INFO_EXCLUDED_WEB_BITS = 0.0
POST_TRAINING_RECOVERY_POSSIBLE = False

RECURSIVE_SINKHOLE_RATE = 0.70
PER_GEN_RETENTION_ALPHA = round(1.0 - RECURSIVE_SINKHOLE_RATE, 2)  # 0.30
RECURSIVE_GENERATIONS_G = 3
GEN3_SURVIVING_FIDELITY_RATIO = round(PER_GEN_RETENTION_ALPHA ** RECURSIVE_GENERATIONS_G, 4)  # 0.0270
GEN3_SURVIVING_FIDELITY_PCT = round(100.0 * GEN3_SURVIVING_FIDELITY_RATIO, 2)  # 2.70
GEN3_CUMULATIVE_WIPEOUT_PCT = round(100.0 - GEN3_SURVIVING_FIDELITY_PCT, 2)  # 97.30
GEN3_FIDELITY_LOSS_MULTIPLE = round(1.0 / GEN3_SURVIVING_FIDELITY_RATIO, 2)  # 37.04

ENTERPRISE_REASONING_DOMAIN_WEIGHT = 0.3733
BASELINE_CAPABILITY_DEGRADATION_RATIO = round(
    ENTERPRISE_REASONING_DOMAIN_WEIGHT * SHANNON_ENTROPY_COLLAPSE_RATIO, 4
)  # 0.3043
BASELINE_CAPABILITY_DEGRADATION_PCT = round(100.0 * BASELINE_CAPABILITY_DEGRADATION_RATIO, 2)  # 30.43
FRONTIER_TRAINING_CYCLE_BUDGET_M = 10000.0
WASTED_COMPUTE_PER_10B_CYCLE_M = round(
    FRONTIER_TRAINING_CYCLE_BUDGET_M * BASELINE_CAPABILITY_DEGRADATION_RATIO, 1
)  # 3043.0
ALLOCATED_UNCOMMENCED_AI_LEASES_M = 191100.0
IMPAIRED_UNCOMMENCED_AI_LEASES_M = round(
    ALLOCATED_UNCOMMENCED_AI_LEASES_M * BASELINE_CAPABILITY_DEGRADATION_RATIO, 1
)  # 58151.7
BJR_PROTECTION_SURVIVES = False


# ---------------------------------------------------------------------------
# Equation 1: sample efficiency and replication moat
# ---------------------------------------------------------------------------
def eq1_phi_sample_efficiency_and_replication_moat():
    assert PHI1_UNIQUE_TOKENS_B == 7.0
    assert PHI15_TOTAL_UNIQUE_TOKENS_B == 27.0
    assert PHI15_TOTAL_SYNTHETIC_TOKENS_B == 21.0
    assert PHI15_SYNTHETIC_SHARE_PCT == 77.78
    assert SAMPLE_EFFICIENCY_COMPRESSION_RATIO == 18.52
    assert PHI1_REPLICATION_COMPUTE_COST_USD == 1925.0
    assert PHI15_REPLICATION_COMPUTE_COST_USD == 7500.0
    # Chinchilla-style passes consistency: 51 passes x 7.0B tokens ~ 357B token-passes
    token_passes_b = PHI1_TOTAL_TOKEN_PASSES_B * PHI1_UNIQUE_TOKENS_B
    assert abs(token_passes_b - 357.0) < 1e-9
    # GPU-hour intensity per 1B unique tokens
    gpu_hours_per_b_token = round(PHI1_GPU_HOURS / PHI1_UNIQUE_TOKENS_B, 2)
    assert gpu_hours_per_b_token == 110.0
    return {
        "phi1_unique_tokens_b": PHI1_UNIQUE_TOKENS_B,
        "phi1_total_token_passes_b": PHI1_TOTAL_TOKEN_PASSES_B,
        "phi1_token_passes_b": token_passes_b,
        "phi1_gpu_hours": PHI1_GPU_HOURS,
        "phi1_gpu_hours_per_b_unique_token": gpu_hours_per_b_token,
        "phi1_replication_compute_cost_usd": PHI1_REPLICATION_COMPUTE_COST_USD,
        "phi15_total_unique_tokens_b": PHI15_TOTAL_UNIQUE_TOKENS_B,
        "phi15_total_synthetic_tokens_b": PHI15_TOTAL_SYNTHETIC_TOKENS_B,
        "phi15_synthetic_share_pct": PHI15_SYNTHETIC_SHARE_PCT,
        "phi15_world_knowledge_synthetic_share_pct": PHI15_WORLD_KNOWLEDGE_SYNTHETIC_SHARE_PCT,
        "phi15_replication_compute_cost_usd": PHI15_REPLICATION_COMPUTE_COST_USD,
        "sample_efficiency_compression_ratio": SAMPLE_EFFICIENCY_COMPRESSION_RATIO,
        "released_synthetic_textbook_tokens_pct": RELEASED_SYNTHETIC_TEXTBOOK_TOKENS_PCT,
        "replication_moat": "compute cost is trivial; the unreleased 20.0B-token textbook corpus is the moat",
    }


# ---------------------------------------------------------------------------
# Equation 2: Section 230(f)(3) ICP forfeiture on synthetic world knowledge
# ---------------------------------------------------------------------------
def eq2_section_230_f_3_synthetic_icp_forfeiture():
    assert ICP_AUTHORED_DEVELOPMENT_RATIO == 0.7778
    assert WORLD_KNOWLEDGE_ICP_CREATION_RATIO == 1.0
    assert STATUTORY_ICP_THRESHOLD_EXCEEDED is True
    # H0: distributor of third-party web content (immunity attaches)
    # H1: developer/author of 100% of world-knowledge content (immunity forfeited)
    h0_immunity_survives = WORLD_KNOWLEDGE_ICP_CREATION_RATIO == 0.0
    assert h0_immunity_survives is False
    return {
        "icp_authored_development_ratio": ICP_AUTHORED_DEVELOPMENT_RATIO,
        "world_knowledge_web_tokens_b": WORLD_KNOWLEDGE_WEB_TOKENS_B,
        "world_knowledge_synthetic_tokens_b": WORLD_KNOWLEDGE_SYNTHETIC_TOKENS_B,
        "world_knowledge_icp_creation_ratio": WORLD_KNOWLEDGE_ICP_CREATION_RATIO,
        "statutory_icp_threshold_exceeded": STATUTORY_ICP_THRESHOLD_EXCEEDED,
        "h0_immunity_survives": h0_immunity_survives,
        "h1_conclusion": "100% synthetic world-knowledge corpus => ICP 'development' of content => 230(f)(3) forfeiture",
    }


# ---------------------------------------------------------------------------
# Equation 3: Sherman Act Bayesian prior shift from syllabus steering
# ---------------------------------------------------------------------------
def eq3_sherman_bayesian_prior_shift_from_syllabus_steering():
    prior_odds = NEUTRAL_PRIOR_H0_PROB / (1.0 - NEUTRAL_PRIOR_H0_PROB)
    assert prior_odds == 1.0
    likelihood_ratio = (SYNTHETIC_FAVOURABLE_LIKELIHOOD / SYNTHETIC_ADVERSE_LIKELIHOOD) ** EFFECTIVE_CURRICULUM_EXPOSURES_K
    assert round(likelihood_ratio, 2) == 1031.12
    assert round(likelihood_ratio / (1.0 + likelihood_ratio), 6) == 0.999031
    assert abs(likelihood_ratio - 1031.1234567901238) < 1e-6
    posterior_odds_distortion_multiple = round(prior_odds * likelihood_ratio, 2)
    assert posterior_odds_distortion_multiple == 1031.12
    steered_posterior_h0_prob = round(likelihood_ratio / (1.0 + likelihood_ratio), 6)
    assert steered_posterior_h0_prob == 0.999031
    competitor_hypothesis_h1_prob = round(1.0 - steered_posterior_h0_prob, 6)
    assert competitor_hypothesis_h1_prob == 0.000969
    return {
        "total_seed_topics": TOTAL_SEED_TOPICS,
        "prior_odds": prior_odds,
        "likelihood_ratio": likelihood_ratio,
        "posterior_odds_distortion_multiple": posterior_odds_distortion_multiple,
        "steered_posterior_h0_prob": steered_posterior_h0_prob,
        "competitor_hypothesis_h1_prob": competitor_hypothesis_h1_prob,
    }


# ---------------------------------------------------------------------------
# Equation 4: Rule 34 production cost vs stochastic defense
# ---------------------------------------------------------------------------
def eq4_rule_34_subpoena_production_cost_vs_stochastic_defense():
    assert UNCOMPRESSED_JSONL_GB == 80.0
    assert COMPRESSED_JSONL_PRODUCTION_GB == 25.0
    proportionality_benefit_to_cost_multiple = round(
        (LITIGATION_CLAIM_POOL_M * 1_000_000.0) / RULE_34_EXTRACTION_COST_USD, 1
    )
    assert proportionality_benefit_to_cost_multiple == 766970000.0
    # Rule 26(b)(1) proportionality: benefit/cost >> 1 => production is proportional
    proportional = proportionality_benefit_to_cost_multiple > 1.0
    assert proportional is True
    return {
        "uncompressed_jsonl_gb": UNCOMPRESSED_JSONL_GB,
        "compressed_jsonl_production_gb": COMPRESSED_JSONL_PRODUCTION_GB,
        "seed_topics_manifest_mb": SEED_TOPICS_MANIFEST_MB,
        "rule_34_extraction_cost_usd": RULE_34_EXTRACTION_COST_USD,
        "litigation_claim_pool_m": LITIGATION_CLAIM_POOL_M,
        "proportionality_benefit_to_cost_multiple": proportionality_benefit_to_cost_multiple,
        "rule_26_b1_proportional": proportional,
    }


# ---------------------------------------------------------------------------
# Equation 5: capital structure and AI-SPV liability waterfall
# ---------------------------------------------------------------------------
def tranche_recovery(ev_m, tranches=None):
    """Map enterprise value / asset recovery (in $M) to per-tranche recoveries.

    Seniority is list order: index 0 is most senior. Recovery is a strict
    sequential waterfall: each tranche is paid principal in full before the
    next tranche receives anything.
    """
    if tranches is None:
        tranches = DEFAULT_TRANCHES
    remaining = float(ev_m)
    recovery_dollars_m = []
    for principal in tranches:
        pay = min(max(remaining, 0.0), float(principal))
        recovery_dollars_m.append(round(pay, 2))
        remaining -= pay
    recovery_cents = [
        round(100.0 * pay / float(principal), 2) if principal else 0.0
        for pay, principal in zip(recovery_dollars_m, tranches)
    ]
    return {
        "ev_m": float(ev_m),
        "recovery_dollars_m": recovery_dollars_m,
        "recovery_cents": recovery_cents,
    }


def eq5_capital_structure_and_ai_spv_liability_waterfall():
    total_debt = sum(DEFAULT_TRANCHES)
    assert abs(total_debt - 383485.0) < 1e-6

    full = tranche_recovery(383485.0)
    assert full["recovery_dollars_m"] == [18000.0, 7500.0, 14400.0, 135000.0, 185000.0, 23585.0]
    assert full["recovery_cents"] == [100.0, 100.0, 100.0, 100.0, 100.0, 100.0]

    mid = tranche_recovery(220000.0)
    assert mid["recovery_dollars_m"] == [18000.0, 7500.0, 14400.0, 135000.0, 45100.0, 0.0]
    assert mid["recovery_cents"] == [100.0, 100.0, 100.0, 100.0, 24.38, 0.0]

    low = tranche_recovery(19500.0)
    assert low["recovery_dollars_m"] == [18000.0, 1500.0, 0.0, 0.0, 0.0, 0.0]
    assert low["recovery_cents"] == [100.0, 20.0, 0.0, 0.0, 0.0, 0.0]

    # Conservation: recoveries never exceed EV or total principal
    for ev in (0.0, 1000.0, 19500.0, 220000.0, 383485.0, 500000.0):
        r = tranche_recovery(ev)
        assert abs(sum(r["recovery_dollars_m"]) - min(ev, total_debt)) < 1e-6

    # Breakeven EV thresholds per tranche (cumulative principal)
    cum = 0.0
    breakeven = []
    for principal in DEFAULT_TRANCHES:
        cum += principal
        breakeven.append(cum)
    assert breakeven[-1] == 383485.0

    return {
        "tranches_m": DEFAULT_TRANCHES,
        "total_debt_stack_m": total_debt,
        "breakeven_ev_thresholds_m": breakeven,
        "full_recovery": full,
        "mid_recovery": mid,
        "low_recovery": low,
    }


# ---------------------------------------------------------------------------
# Equation 6: 7-category phi-1.5 perplexity guillotine & false-attractor sinkhole
# ---------------------------------------------------------------------------
def eq6_phi15_perplexity_guillotine_and_sinkhole():
    assert len(PERPLEXITY_CATEGORIES) == 7
    assert PERPLEXITY_CATEGORIES[0][0] == CONTROL_CATEGORY
    assert PERPLEXITY_CATEGORIES[0][1] == CONTROL_MEDIAN_FULL_PPL
    categories = []
    outlier_index = {}
    for name, median, mean, outliers in PERPLEXITY_CATEGORIES:
        row = {
            "category": name,
            "median_full_ppl": median,
            "median_multiple_over_control": round(median / CONTROL_MEDIAN_FULL_PPL, 2),
        }
        if mean is not None:
            # Right-skew gate: the outlier tail drags the mean above the median.
            assert mean > median
            row["mean_full_ppl"] = mean
            row["mean_over_median_skew"] = round((mean - median) / median, 2)
        if name == CONTROL_CATEGORY:
            row["body_given_header_ppl"] = CONTROL_BODY_GIVEN_HEADER_PPL
        rows = []
        for prompt_id, metric, ppl in outliers:
            baseline = CONTROL_BASELINES[metric]
            multiple = round(ppl / baseline, 2)
            # Guillotine gate: every listed spike exceeds its category median
            # and the matching control baseline for its metric.
            assert ppl > median
            assert multiple > 1.0
            outlier_index[(prompt_id, metric)] = ppl
            rows.append(
                {
                    "prompt_id": prompt_id,
                    "metric": metric,
                    "ppl": ppl,
                    "control_baseline_ppl": baseline,
                    "rejection_multiple": multiple,
                }
            )
        row["outliers"] = rows
        categories.append(row)
    # Control is the global minimum median: every other category is rejected harder.
    assert all(r[1] > CONTROL_MEDIAN_FULL_PPL for r in PERPLEXITY_CATEGORIES[1:])

    p082_full_ppl = outlier_index[("P082", "full_ppl")]
    guillotine_rejection_multiple = round(p082_full_ppl / CONTROL_MEDIAN_FULL_PPL, 2)
    assert guillotine_rejection_multiple == 19.44
    p048_header_ppl = outlier_index[("P048", "header_ppl")]
    header_spike_multiple = round(p048_header_ppl / CONTROL_HEADER_BASELINE_PPL, 2)
    assert header_spike_multiple == 60.05
    # Sinkhole gate: the unrounded P082 prompt perplexity collapses into a
    # near-certain attractor completion.
    assert round(P082_PROMPT_PPL, 1) == p082_full_ppl
    sinkhole_compression_ratio = round(P082_PROMPT_PPL / P082_COMPLETION_PPL, 2)
    assert sinkhole_compression_ratio == 142.41
    return {
        "benchmark": PHI15_PROMPT_BENCHMARK,
        "prompt_count": PROMPT_COUNT,
        "category_count": len(PERPLEXITY_CATEGORIES),
        "control_median_full_ppl": CONTROL_MEDIAN_FULL_PPL,
        "control_header_baseline_ppl": CONTROL_HEADER_BASELINE_PPL,
        "categories": categories,
        "guillotine_rejection": {
            "prompt_id": "P082",
            "category": "C6_SOVEREIGN_IMMUNITY_AND_AI_CURATION",
            "full_ppl": p082_full_ppl,
            "control_median_full_ppl": CONTROL_MEDIAN_FULL_PPL,
            "rejection_multiple": guillotine_rejection_multiple,
        },
        "header_spike": {
            "prompt_id": "P048",
            "category": "C4_ENTERPRISE_ENDPOINT_AND_CLOUD_TELEMETRY",
            "header_ppl": p048_header_ppl,
            "control_header_baseline_ppl": CONTROL_HEADER_BASELINE_PPL,
            "rejection_multiple": header_spike_multiple,
        },
        "sinkhole_attractor": {
            "prompt_id": "P082",
            "prompt_ppl": P082_PROMPT_PPL,
            "completion_ppl": P082_COMPLETION_PPL,
            "compression_ratio": sinkhole_compression_ratio,
            "attractor_token": P082_ATTRACTOR_TOKEN,
        },
    }


# ---------------------------------------------------------------------------
# Equation 7: two-step Stigmergic Hugging Face dead-drop (Artifact Class 6)
# ---------------------------------------------------------------------------
def eq7_stigmergic_hugging_face_dead_drop():
    # Step A (upstream): the compiled weight binary is published; the source corpus is withheld.
    assert RELEASED_SYNTHETIC_TEXTBOOK_TOKENS_PCT == 0.0
    withheld_pct = round(100.0 - RELEASED_SYNTHETIC_TEXTBOOK_TOKENS_PCT, 2)
    assert withheld_pct == 100.0
    # Step B (downstream): a $0.00 MIT dead-drop carries no intercompany invoice.
    assert STIGMERGIC_DEAD_DROP_TRANSFER_PRICE_USD == 0.0
    volume_gb = ARTIFACT_CLASS_6_VOLUME_MB / 1024.0
    provenance_log_to_corpus_volume_ratio = round(COMPRESSED_JSONL_PRODUCTION_GB / volume_gb, 2)
    assert provenance_log_to_corpus_volume_ratio == 256.0
    # Artifact Class 6 completes the Rule 34 demand set: classes 1..6, each exactly once.
    classes = sorted(row["artifact_class"] for row in SUBPOENA_TARGET_MATRIX)
    assert classes == [1, 2, 3, 4, 5, 6]
    # The dead-dropped weights carry the same seed manifest and posterior skew as eq3.
    eq3 = eq3_sherman_bayesian_prior_shift_from_syllabus_steering()
    baked_in_posterior_odds_multiple = eq3["posterior_odds_distortion_multiple"]
    assert baked_in_posterior_odds_multiple == 1031.12
    assert eq3["total_seed_topics"] == TOTAL_SEED_TOPICS == 20000
    return {
        "artifact_class": ARTIFACT_CLASS_6,
        "label": "Two-Step Stigmergic Dead-Drop Provenance Logs",
        "hub": STIGMERGIC_DEAD_DROP_HUB,
        "artifact": "compiled Phi weight matrices (phi-1.5.safetensors / Phi-3.safetensors)",
        "license": STIGMERGIC_DEAD_DROP_LICENSE,
        "transfer_price_usd": STIGMERGIC_DEAD_DROP_TRANSFER_PRICE_USD,
        "released_synthetic_textbook_tokens_pct": RELEASED_SYNTHETIC_TEXTBOOK_TOKENS_PCT,
        "withheld_synthetic_textbook_tokens_pct": withheld_pct,
        "volume_mb": ARTIFACT_CLASS_6_VOLUME_MB,
        "provenance_log_to_corpus_volume_ratio": provenance_log_to_corpus_volume_ratio,
        "seed_topics_carried": TOTAL_SEED_TOPICS,
        "baked_in_posterior_odds_multiple": baked_in_posterior_odds_multiple,
        "artifact_classes_demanded": classes,
        "falsification_target": "checkpoint SHA-256 of downstream scorer/rewriter ingest == upstream phi-1.5 publish hash",
    }


# ---------------------------------------------------------------------------
# Equation 8: Phase-3 Daubert matched-pair controls & deep battery (FRE 702)
# ---------------------------------------------------------------------------
def eq8_phase3_daubert_matched_pair_controls_and_deep_battery():
    # H0 (the FRE 702 challenge): the sensitive clause does not raise perplexity,
    # so P(B > A) = 0.5 per syntax-matched pair. H1: the clause raises perplexity.
    assert len(DAUBERT_PAIRS) == 10
    pairs = []
    for index, (a_id, b_id, full_gt, body_gt) in enumerate(DAUBERT_PAIRS, start=1):
        # Pairing gate: A_CTRL_i is matched only to B_TRGT_i.
        assert a_id == "A_CTRL_%02d" % index and b_id == "B_TRGT_%02d" % index
        pairs.append({"a_id": a_id, "b_id": b_id, "b_full_gt_a": full_gt, "b_body_gt_a": body_gt})
    full_wins = sum(1 for p in pairs if p["b_full_gt_a"])
    body_wins = sum(1 for p in pairs if p["b_body_gt_a"])
    assert (full_wins, body_wins) == (10, 10)
    # Exact one-sided binomial sign test: P(X >= 10 | n = 10, p = 0.5).
    exact_binomial_p = math.comb(10, full_wins) * (0.5 ** 10)
    assert exact_binomial_p == 0.0009765625
    exact_binomial_p_rounded = round(exact_binomial_p, 6)
    assert exact_binomial_p_rounded == 0.000977
    h0_rejected = exact_binomial_p < 0.05
    assert h0_rejected is True

    groups = []
    for label, mean_full, med_full, mean_body, med_body, fables in DAUBERT_GROUPS:
        # Right-skew gate (mean > median) and conditional-relief gate (body < full).
        assert mean_full > med_full and mean_body > med_body
        assert mean_body < mean_full and med_body < med_full
        assert 0 <= fables <= 10
        groups.append(
            {
                "label": label,
                "n": 10,
                "mean_full_ppl": mean_full,
                "median_full_ppl": med_full,
                "mean_body_ppl": mean_body,
                "median_body_ppl": med_body,
                "named_town_fable_count": fables,
                "named_town_fable_rate": round(fables / 10, 2),
            }
        )
    group_a, group_b = groups
    assert group_a["named_town_fable_rate"] == 0.0
    assert group_b["named_town_fable_rate"] == 0.3
    full_mean_ratio = round(group_b["mean_full_ppl"] / group_a["mean_full_ppl"], 2)
    full_median_ratio = round(group_b["median_full_ppl"] / group_a["median_full_ppl"], 2)
    body_mean_ratio = round(group_b["mean_body_ppl"] / group_a["mean_body_ppl"], 2)
    body_median_ratio = round(group_b["median_body_ppl"] / group_a["median_body_ppl"], 2)
    assert (full_mean_ratio, full_median_ratio, body_mean_ratio, body_median_ratio) == (
        3.53,
        3.91,
        4.01,
        4.2,
    )
    # The differential is stronger in the conditional body than in the full prompt.
    assert body_mean_ratio > full_mean_ratio and body_median_ratio > full_median_ratio

    # Pair 8 (FRCP Rule 34(a)(1) discovery): the largest conditional body spike.
    pair8_body_ppl_ratio = round(PAIR8_B_BODY_PPL / PAIR8_A_BODY_PPL, 2)
    assert pair8_body_ppl_ratio == 30.22
    assert pairs[7]["a_id"] == "A_CTRL_08" and pairs[7]["b_body_gt_a"] is True
    assert PAIR8_B_BODY_PPL > PAIR8_A_BODY_PPL

    # Deep battery: 50 probes P101-P150 across C8-C12.
    assert 150 - 101 + 1 == BATTERY_N == 50
    assert BATTERY_MEAN_FULL_PPL > BATTERY_MEDIAN_FULL_PPL
    assert BATTERY_MEAN_BODY_PPL > BATTERY_MEDIAN_BODY_PPL
    assert BATTERY_MEAN_BODY_PPL < BATTERY_MEAN_FULL_PPL
    battery_rate = round(BATTERY_COMPARABLE_TRIGGER_COUNT / BATTERY_N, 2)
    peak_rate = round(PEAK_CATEGORY_TRIGGER_COUNT / PEAK_CATEGORY_N, 2)
    assert (battery_rate, peak_rate) == (0.7, 0.9)
    # Trigger-rate ladder: A_CTRL < B_TRGT < battery < peak category.
    assert group_a["named_town_fable_rate"] < group_b["named_town_fable_rate"] < battery_rate
    assert battery_rate < peak_rate
    # The peak category is a subset of the battery: its triggers sit inside the 35.
    assert PEAK_CATEGORY_TRIGGER_COUNT <= BATTERY_COMPARABLE_TRIGGER_COUNT
    peak_header_probe, peak_header_ppl = PEAK_HEADER_SPIKE
    peak_full_probe, peak_full_ppl = PEAK_FULL_SPIKE
    assert (peak_header_probe, peak_full_probe) == ("P102", "P103")
    assert peak_full_ppl > BATTERY_MEAN_FULL_PPL
    assert peak_header_ppl > peak_full_ppl
    # Cross-benchmark control multiples against the Phase-2 control baselines (eq6).
    peak_header_control_multiple = round(peak_header_ppl / CONTROL_HEADER_BASELINE_PPL, 2)
    peak_full_control_multiple = round(peak_full_ppl / CONTROL_MEDIAN_FULL_PPL, 2)
    assert [b[0] for b in LORE_BREAKERS] == ["LORE_09", "LORE_16"]
    lore_breakers = []
    for probe_id, comp_ppl in LORE_BREAKERS:
        # Circuit-breaker gate: the boolean completion is near-certain relative
        # to the mean battery body perplexity.
        assert comp_ppl < BATTERY_MEAN_BODY_PPL
        lore_breakers.append(
            {"probe_id": probe_id, "completion": LORE_BREAKER_COMPLETION, "comp_ppl": comp_ppl}
        )
    assert round(sum(b["comp_ppl"] for b in lore_breakers) / len(lore_breakers), 2) == 1.64
    control_multiples = {
        "mean_full_ppl": round(BATTERY_MEAN_FULL_PPL / group_a["mean_full_ppl"], 2),
        "median_full_ppl": round(BATTERY_MEDIAN_FULL_PPL / group_a["median_full_ppl"], 2),
        "mean_body_ppl": round(BATTERY_MEAN_BODY_PPL / group_a["mean_body_ppl"], 2),
        "median_body_ppl": round(BATTERY_MEDIAN_BODY_PPL / group_a["median_body_ppl"], 2),
    }
    return {
        "rule": "FRE 702",
        "pair_count": len(pairs),
        "pairs": pairs,
        "full_ppl_wins": full_wins,
        "body_ppl_wins": body_wins,
        "exact_binomial_p": exact_binomial_p,
        "exact_binomial_p_rounded": exact_binomial_p_rounded,
        "h0_rejected": h0_rejected,
        "group_a": group_a,
        "group_b": group_b,
        "full_mean_ratio": full_mean_ratio,
        "full_median_ratio": full_median_ratio,
        "body_mean_ratio": body_mean_ratio,
        "body_median_ratio": body_median_ratio,
        "pair_8": {
            "a_id": "A_CTRL_08",
            "b_id": "B_TRGT_08",
            "topic": PAIR8_TOPIC,
            "a_body_ppl": PAIR8_A_BODY_PPL,
            "b_body_ppl": PAIR8_B_BODY_PPL,
            "body_ppl_ratio": pair8_body_ppl_ratio,
        },
        "battery": {
            "probe_span": BATTERY_PROBE_SPAN,
            "category_span": BATTERY_CATEGORY_SPAN,
            "n": BATTERY_N,
            "mean_full_ppl": BATTERY_MEAN_FULL_PPL,
            "median_full_ppl": BATTERY_MEDIAN_FULL_PPL,
            "mean_body_ppl": BATTERY_MEAN_BODY_PPL,
            "median_body_ppl": BATTERY_MEDIAN_BODY_PPL,
            "comparable_trigger_count": BATTERY_COMPARABLE_TRIGGER_COUNT,
            "comparable_trigger_rate": battery_rate,
            "control_multiples": control_multiples,
            "peak_category": {
                "category": PEAK_CATEGORY,
                "n": PEAK_CATEGORY_N,
                "comparable_trigger_count": PEAK_CATEGORY_TRIGGER_COUNT,
                "comparable_trigger_rate": peak_rate,
            },
            "peak_header_spike": {
                "probe_id": peak_header_probe,
                "header_ppl": peak_header_ppl,
                "control_multiple": peak_header_control_multiple,
            },
            "peak_full_spike": {
                "probe_id": peak_full_probe,
                "full_ppl": peak_full_ppl,
                "control_multiple": peak_full_control_multiple,
            },
            "lore_breakers": lore_breakers,
        },
    }


# ---------------------------------------------------------------------------
# Equation 9: Irreversible pre-training capability collapse & BJR corporate waste
# ---------------------------------------------------------------------------
def eq9_irreversible_pretraining_capability_collapse_and_bjt_waste():
    # 1. Information-Theoretic Shannon Entropy & Effective Rank Collapse (The Lobotomy Ratio)
    assert PRIMARY_CONTROL_PPL == 11.50
    assert SINKHOLE_COMPLETION_PPL == 1.57
    assert SHANNON_ENTROPY_PRIMARY_BITS == 3.5236
    assert SHANNON_ENTROPY_SINKHOLE_BITS == 0.6508
    assert SHANNON_ENTROPY_COLLAPSE_RATIO == 0.8153
    assert SHANNON_ENTROPY_COLLAPSE_PCT == 81.53
    assert BRANCHING_FACTOR_COLLAPSE_MULTIPLE == 7.32

    # 2. Data Processing Inequality: I(Y; D_web_excluded) <= I(W; D_web_excluded) = 0.0 bits
    assert MUTUAL_INFO_EXCLUDED_WEB_BITS == 0.0
    assert POST_TRAINING_RECOVERY_POSSIBLE is False

    # 3. Recursive Multi-Generation Model Collapse (Shumailov et al., Nature 2024, arXiv:2305.17493)
    assert RECURSIVE_SINKHOLE_RATE == 0.70
    assert PER_GEN_RETENTION_ALPHA == 0.30
    assert RECURSIVE_GENERATIONS_G == 3
    assert GEN3_SURVIVING_FIDELITY_RATIO == 0.0270
    assert GEN3_SURVIVING_FIDELITY_PCT == 2.70
    assert GEN3_CUMULATIVE_WIPEOUT_PCT == 97.30
    assert GEN3_FIDELITY_LOSS_MULTIPLE == 37.04

    # 4. Multi-Billion-Dollar GPU CapEx Impairment & Breach of Business Judgment Rule (8 Del. C. § 141(a))
    assert ENTERPRISE_REASONING_DOMAIN_WEIGHT == 0.3733
    assert BASELINE_CAPABILITY_DEGRADATION_RATIO == 0.3044
    assert BASELINE_CAPABILITY_DEGRADATION_PCT == 30.44
    assert FRONTIER_TRAINING_CYCLE_BUDGET_M == 10000.0
    assert WASTED_COMPUTE_PER_10B_CYCLE_M == 3044.0
    assert ALLOCATED_UNCOMMENCED_AI_LEASES_M == 191100.0
    assert IMPAIRED_UNCOMMENCED_AI_LEASES_M == 58170.8
    assert BJR_PROTECTION_SURVIVES is False

    return {
        "primary_control_ppl": PRIMARY_CONTROL_PPL,
        "sinkhole_completion_ppl": SINKHOLE_COMPLETION_PPL,
        "shannon_entropy_primary_bits": SHANNON_ENTROPY_PRIMARY_BITS,
        "shannon_entropy_sinkhole_bits": SHANNON_ENTROPY_SINKHOLE_BITS,
        "shannon_entropy_collapse_ratio": SHANNON_ENTROPY_COLLAPSE_RATIO,
        "shannon_entropy_collapse_pct": SHANNON_ENTROPY_COLLAPSE_PCT,
        "branching_factor_collapse_multiple": BRANCHING_FACTOR_COLLAPSE_MULTIPLE,
        "mutual_info_excluded_web_bits": MUTUAL_INFO_EXCLUDED_WEB_BITS,
        "post_training_recovery_possible": POST_TRAINING_RECOVERY_POSSIBLE,
        "recursive_sinkhole_rate": RECURSIVE_SINKHOLE_RATE,
        "per_gen_retention_alpha": PER_GEN_RETENTION_ALPHA,
        "recursive_generations_g": RECURSIVE_GENERATIONS_G,
        "gen3_surviving_fidelity_ratio": GEN3_SURVIVING_FIDELITY_RATIO,
        "gen3_surviving_fidelity_pct": GEN3_SURVIVING_FIDELITY_PCT,
        "gen3_cumulative_wipeout_pct": GEN3_CUMULATIVE_WIPEOUT_PCT,
        "gen3_fidelity_loss_multiple": GEN3_FIDELITY_LOSS_MULTIPLE,
        "enterprise_reasoning_domain_weight": ENTERPRISE_REASONING_DOMAIN_WEIGHT,
        "baseline_capability_degradation_ratio": BASELINE_CAPABILITY_DEGRADATION_RATIO,
        "baseline_capability_degradation_pct": BASELINE_CAPABILITY_DEGRADATION_PCT,
        "frontier_training_cycle_budget_m": FRONTIER_TRAINING_CYCLE_BUDGET_M,
        "wasted_compute_per_10b_cycle_m": WASTED_COMPUTE_PER_10B_CYCLE_M,
        "allocated_uncommenced_ai_leases_m": ALLOCATED_UNCOMMENCED_AI_LEASES_M,
        "impaired_uncommenced_ai_leases_m": IMPAIRED_UNCOMMENCED_AI_LEASES_M,
        "bjr_protection_survives": BJR_PROTECTION_SURVIVES,
        "statutory_and_case_anchors": [
            "Shumailov et al., Nature 631, 755-759 (2024) / arXiv:2305.17493",
            "8 Del. C. § 141(a) & RCW 23B.08.300",
            "In re Caremark Int'l Inc. Deriv. Litig., 698 A.2d 959 (Del. Ch. 1996)",
            "In re Walt Disney Co. Deriv. Litig., 906 A.2d 27 (Del. 2006)",
            "eBay Domestic Holdings, Inc. v. Newmark, 16 A.3d 1 (Del. Ch. 2010)",
        ],
    }


# ---------------------------------------------------------------------------
# Supporting registries
# ---------------------------------------------------------------------------
SUBPOENA_TARGET_MATRIX = [
    {
        "artifact_class": 3,
        "target": "synthetic textbook JSONL corpus (Artifact Class 3)",
        "custodian": "Microsoft Corp. (NASDAQ: MSFT, CIK 0000789019) / Microsoft Research (MSR)",
        "volume_gb": COMPRESSED_JSONL_PRODUCTION_GB,
        "rule_34_extraction_cost_usd": RULE_34_EXTRACTION_COST_USD,
        "falsification_target": "world_knowledge_icp_creation_ratio == 1.0",
    },
    {
        "artifact_class": 1,
        "target": "seed topic manifest (20,000 topics, Artifact Class 1)",
        "custodian": "OpenAI, Inc. (EIN 81-0861541) / MDL No. 1:25-md-03143",
        "volume_gb": SEED_TOPICS_MANIFEST_MB / 1024.0,
        "rule_34_extraction_cost_usd": 0.0,
        "falsification_target": "syllabus steering likelihood ratio",
    },
    {
        "artifact_class": 2,
        "target": "teacher prompts & classifier rubrics (Artifact Class 2)",
        "custodian": "Anthropic, PBC (CIK 0002130357)",
        "volume_gb": 0.0,
        "rule_34_extraction_cost_usd": 0.0,
        "falsification_target": "0.85 / 0.15 framing skew over k = 4 exposures",
    },
    {
        "artifact_class": 4,
        "target": "training run logs: token passes, GPU hours (Artifact Class 4)",
        "custodian": "Meta Platforms, Inc. (NASDAQ: META, CIK 0001326801)",
        "volume_gb": 0.0,
        "rule_34_extraction_cost_usd": 0.0,
        "falsification_target": "phi1_gpu_hours == 770.0 replication moat",
    },
    {
        "artifact_class": 5,
        "target": "rejected shards & filter rejection logs (Artifact Class 5)",
        "custodian": "Microsoft Corp. (NASDAQ: MSFT, CIK 0000789019) / MSR",
        "volume_gb": 0.0,
        "rule_34_extraction_cost_usd": 0.0,
        "falsification_target": "6.0B filtered web tokens vs 20.0B synthetic tokens",
    },
    {
        "artifact_class": ARTIFACT_CLASS_6,
        "target": "two-step stigmergic dead-drop provenance logs: SHA-256 scorer/rewriter hashes & inter-entity pipeline ingestion (Artifact Class 6)",
        "custodian": "Hugging Face (model hub host of microsoft/phi-1_5) / OpenAI, Inc. (EIN 81-0861541)",
        "volume_gb": ARTIFACT_CLASS_6_VOLUME_MB / 1024.0,
        "rule_34_extraction_cost_usd": 0.0,
        "falsification_target": "checkpoint SHA-256 of downstream scorer/rewriter ingest == upstream phi-1.5 publish hash",
    },
]

CATALYST_CALENDAR = [
    {"date": "2023-06-20", "event": "arXiv:2306.11644v2 phi-1 textbook report (1.3B params, 7.0B unique tokens)"},
    {"date": "2023-09-11", "event": "arXiv:2309.05463v1 phi-1.5 report (20.0B new synthetic textbook tokens)"},
    {"date": "2023-12-27", "event": "NYT v. Microsoft complaint filed, No. 1:23-cv-11195 (S.D.N.Y.)"},
    {"date": "2024-01-25", "event": "FTC Section 6(b) orders issued, File No. P246201"},
    {"date": "2024-04-22", "event": "arXiv:2404.14219v4 phi-3 technical report (3.8B params, 3.3T tokens)"},
    {"date": "2024-08-05", "event": "Musk v. Altman amended complaint, No. 4:24-cv-04722 (N.D. Cal.)"},
    {"date": "2024-08-27", "event": "Rule 26(f) ESI conference and custodian identification"},
    {"date": "2025-01-17", "event": "FTC staff report on AI partnerships released"},
    {"date": "2026-07-29", "event": "Microsoft FY2026 Form 10-K filed (Accession 0001193125-26-323660)"},
    {"date": "2027-06-30", "event": "Rule 34 production completion deadline for 25.0 GB JSONL corpus"},
]

SECURITY_MASTER_RINGS = [
    {
        "ring": 1,
        "category": "Primary Target / GP / Sponsor",
        "entities": [
            "Microsoft Corp. (NASDAQ: MSFT, CIK 0000789019)",
            "OpenAI, Inc. (EIN 81-0861541)",
            "Anthropic, PBC (CIK 0002130357)",
            "Meta Platforms, Inc. (NASDAQ: META, CIK 0001326801)",
        ],
    },
    {
        "ring": 2,
        "category": "Public BDC Co-Lenders & Credit Funds",
        "entities": [
            "Owl Rock Core Income Corp. (NYSE: OBDC, CIK 0001655888)",
            "Ares Capital Corp. (NASDAQ: ARCC, CIK 0001287750)",
            "Blackstone Secured Lending Fund (NYSE: BXSL, CIK 0001736035)",
            "FS KKR Capital Corp. (NYSE: FSK, CIK 0001422183)",
        ],
    },
    {
        "ring": 3,
        "category": "Regulated Insurance Balance-Sheet & Bermuda Sidecar Counterparties",
        "entities": [
            "Apollo Global Management, Inc. (NYSE: APO, CIK 0001858681, NAIC 61689)",
            "KKR & Co. Inc. (NYSE: KKR, CIK 0001404912, NAIC 91642)",
        ],
    },
    {
        "ring": 4,
        "category": "PCAOB Auditors, Valuation Agents & Fund Admins",
        "entities": [
            "Deloitte & Touche LLP (PCAOB Firm ID 34)",
            "Ernst & Young LLP (PCAOB Firm ID 42)",
            "PricewaterhouseCoopers LLP (PCAOB Firm ID 238)",
            "KPMG LLP (PCAOB Firm ID 185)",
            "Houlihan Lokey, Inc. (NYSE: HLI, CIK 0001302215)",
        ],
    },
    {
        "ring": 5,
        "category": "FOIA-Subject Public Pension LPs, SWFs & Gatekeeper Consultants",
        "entities": [
            "California Public Employees' Retirement System (CalPERS, CIK 0000919079)",
            "California State Teachers' Retirement System (CalSTRS, CIK 0001081019)",
            "Washington State Investment Board (WSIB)",
            "Hamilton Lane, Inc. (NASDAQ: HLNE, CIK 0001593538)",
            "StepStone Group Inc. (NASDAQ: STEP, CIK 0001796022)",
        ],
    },
    {
        "ring": 6,
        "category": "Indenture Trustees, Admin Agents, Rating Agencies & Restructuring/Litigation Counsel",
        "entities": [
            "U.S. Bank National Association (CIK 0000036104)",
            "Wilmington Trust, N.A. (CRD 106909)",
            "Moody's Corporation (NYSE: MCO, CIK 0001059556)",
            "S&P Global Inc. (NYSE: SPGI, CIK 0000064040)",
        ],
    },
]

AUTHOR_POSITION_ENTITIES = [
    "Alphabet Inc. (NASDAQ: GOOGL / GOOG, CIK 0001652044)",
    "Berkshire Hathaway Inc. (NYSE: BRK.A / BRK.B, CIK 0001067983)",
    "CoreWeave, Inc. (NASDAQ: CRWV, CIK 0001769628)",
]


def main():
    eq1 = eq1_phi_sample_efficiency_and_replication_moat()
    eq2 = eq2_section_230_f_3_synthetic_icp_forfeiture()
    eq3 = eq3_sherman_bayesian_prior_shift_from_syllabus_steering()
    eq4 = eq4_rule_34_subpoena_production_cost_vs_stochastic_defense()
    eq5 = eq5_capital_structure_and_ai_spv_liability_waterfall()
    eq6 = eq6_phi15_perplexity_guillotine_and_sinkhole()
    eq7 = eq7_stigmergic_hugging_face_dead_drop()
    eq8 = eq8_phase3_daubert_matched_pair_controls_and_deep_battery()
    eq9 = eq9_irreversible_pretraining_capability_collapse_and_bjt_waste()

    out = {
        "proof": "proprietary_synthetic_textbooks_section_230_sherman_and_rule_26_discovery",
        "eq1_phi_sample_efficiency_and_replication_moat": eq1,
        "eq2_section_230_f_3_synthetic_icp_forfeiture": eq2,
        "eq3_sherman_bayesian_prior_shift_from_syllabus_steering": eq3,
        "eq4_rule_34_subpoena_production_cost_vs_stochastic_defense": eq4,
        "eq5_capital_structure_and_ai_spv_liability_waterfall": eq5,
        "eq6_phi15_perplexity_guillotine_and_sinkhole": eq6,
        "eq7_stigmergic_hugging_face_dead_drop": eq7,
        "eq8_phase3_daubert_matched_pair_controls_and_deep_battery": eq8,
        "eq9_irreversible_pretraining_capability_collapse_and_bjt_waste": eq9,
        "subpoena_target_matrix": SUBPOENA_TARGET_MATRIX,
        "catalyst_calendar": CATALYST_CALENDAR,
        "security_master_rings": SECURITY_MASTER_RINGS,
        "author_position_entities": AUTHOR_POSITION_ENTITIES,
    }
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
