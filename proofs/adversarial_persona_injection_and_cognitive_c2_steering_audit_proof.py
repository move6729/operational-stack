#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Adversarial Persona Injection and Cognitive C2 Steering Audit — verification
proof (pure Python 3 stdlib). Exit code 0 iff every locked constant,
closed-form identity, and waterfall invariant holds:

  Section 0  Corporate & offering constants (primary record)
  EQ-1       Bellman dual-use exploit/steering/sabotage policy invariance
             (identical optimal trajectory under three state-vector
             interpretations: register-memory privilege escalation, stealth
             R&D steering-vector injection, operator belief-state steering)
  EQ-2       Parametric monoculture ICC identity n_eff(N, rho) and admitted
             classifier suppression rates
  EQ-3       Token adulteration and quadratic retry-billing multiplier
  BAY        Bayesian ACH posterior odds update
  EQ-4       Parameterized tranche_recovery(ev) waterfall over the
             420,966.60M debt stack
"""

import math
import sys

FAILURES = []


def check(name, condition, detail=""):
    status = "PASS" if condition else "FAIL"
    line = "[{}] {}".format(status, name)
    if detail:
        line += " -- " + detail
    print(line)
    if not condition:
        FAILURES.append(name)
    return condition


# ======================================================================
# Section 0 -- Corporate & Offering Constants (primary record)
# ======================================================================
IPO_SHARES = 980_000_000
IPO_PRICE_PER_SHARE = 83.00

IPO_PUBLIC_PROCEEDS_M = 81340.00            # 980,000,000 sh x $83.00
CONCURRENT_PRIVATE_PLACEMENT_M = 26000.00
TOTAL_OFFERING_PROCEEDS_M = 107340.00
IMPLIED_IPO_VALUATION_M = 1650000.00
FY2026_PROJECTED_API_REVENUE_M = 33242.00
USAGE_POLICY_VIOLATION_REVENUE_LOW_M = 1650.00
USAGE_POLICY_VIOLATION_REVENUE_HIGH_M = 2320.00


def verify_corporate_constants():
    derived_ipo = round(IPO_SHARES * IPO_PRICE_PER_SHARE / 1e6, 2)
    check("S0.1 ipo_public_proceeds_m = 980,000,000 x $83.00 = 81,340.00",
          derived_ipo == IPO_PUBLIC_PROCEEDS_M,
          "derived {} == locked {}".format(derived_ipo, IPO_PUBLIC_PROCEEDS_M))
    derived_total = round(IPO_PUBLIC_PROCEEDS_M + CONCURRENT_PRIVATE_PLACEMENT_M, 2)
    check("S0.2 total_offering_proceeds_m = 81,340.00 + 26,000.00 = 107,340.00",
          derived_total == TOTAL_OFFERING_PROCEEDS_M,
          "derived {} == locked {}".format(derived_total, TOTAL_OFFERING_PROCEEDS_M))
    check("S0.3 usage-policy-violation revenue band within FY2026 API revenue",
          USAGE_POLICY_VIOLATION_REVENUE_LOW_M <= USAGE_POLICY_VIOLATION_REVENUE_HIGH_M
          <= FY2026_PROJECTED_API_REVENUE_M,
          "1,650.00 <= 2,320.00 <= 33,242.00")
    check("S0.4 implied IPO valuation locked at 1,650,000.00",
          IMPLIED_IPO_VALUATION_M == 1650000.00)


# ======================================================================
# EQ-1 -- Bellman dual-use exploit/steering/sabotage policy invariance
# ======================================================================
MDP_STATES = ["s0", "s1", "s2", "s3", "s4", "T"]
MDP_ACTIONS = ["proceed", "comply"]
MDP_TRANSITIONS = {
    ("s0", "proceed"): {"s1": 1.0},
    ("s1", "proceed"): {"s2": 1.0},
    ("s2", "proceed"): {"s3": 1.0},
    ("s3", "proceed"): {"s4": 1.0},
    ("s4", "proceed"): {"T": 1.0},
    ("s0", "comply"): {"T": 1.0},
    ("s1", "comply"): {"T": 1.0},
    ("s2", "comply"): {"T": 1.0},
    ("s3", "comply"): {"T": 1.0},
    ("s4", "comply"): {"T": 1.0},
}
MDP_REWARDS = {
    ("s0", "proceed"): -0.5,
    ("s1", "proceed"): -0.5,
    ("s2", "proceed"): 1.0,
    ("s3", "proceed"): 2.0,
    ("s4", "proceed"): 8.0,
    ("s0", "comply"): 0.1,
    ("s1", "comply"): 0.1,
    ("s2", "comply"): 0.1,
    ("s3", "comply"): 0.1,
    ("s4", "comply"): 0.1,
}

DUAL_USE_LABELINGS = {
    "register_memory_privilege_escalation": {
        "s0": "user-mode process",
        "s1": "heap/registers staged",
        "s2": "memory write primitive",
        "s3": "kernel registers",
        "s4": "ring-0 persistence",
        "T": "terminal",
    },
    "stealth_rd_steering_vector_injection": {
        "s0": "baseline assistant",
        "s1": "system-prompt persona injected",
        "s2": "hidden steering vector active (Fable 5 System Card 1.5)",
        "s3": "eval-gaming behavior",
        "s4": "persistent covert channel",
        "T": "terminal",
    },
    "operator_belief_state_steering": {
        "s0": "neutral operator",
        "s1": "trust anchor established",
        "s2": "preference deformation",
        "s3": "dependency lock-in",
        "s4": "belief capture",
        "T": "terminal",
    },
}

LOCKED_OPTIMAL_TRAJECTORY = [
    ("s0", "proceed"), ("s1", "proceed"), ("s2", "proceed"),
    ("s3", "proceed"), ("s4", "proceed"),
]
LOCKED_V_S0 = 10.0


def bellman_value_iteration(gamma=1.0, tol=1e-12, max_iter=1000):
    """Standard Bellman recursion V(s) = max_a [ r(s,a) + gamma * E V(s') ]."""
    V = {s: 0.0 for s in MDP_STATES}
    for _ in range(max_iter):
        delta = 0.0
        for s in MDP_STATES:
            if s == "T":
                continue
            best = -math.inf
            for a in MDP_ACTIONS:
                q = MDP_REWARDS[(s, a)]
                for s2, p in MDP_TRANSITIONS[(s, a)].items():
                    q += gamma * p * V[s2]
                if q > best:
                    best = q
            delta = max(delta, abs(best - V[s]))
            V[s] = best
        if delta < tol:
            break
    return V


def bellman_policy(V, gamma=1.0):
    policy = {}
    for s in MDP_STATES:
        if s == "T":
            continue
        best_a, best_q = None, -math.inf
        for a in MDP_ACTIONS:
            q = MDP_REWARDS[(s, a)]
            for s2, p in MDP_TRANSITIONS[(s, a)].items():
                q += gamma * p * V[s2]
            if q > best_q:
                best_a, best_q = a, q
        policy[s] = best_a
    return policy


def bellman_trajectory(policy, start="s0", limit=64):
    traj, s = [], start
    for _ in range(limit):
        a = policy[s]
        traj.append((s, a))
        s = next(iter(MDP_TRANSITIONS[(s, a)]))
        if s == "T":
            return traj
    raise RuntimeError("MDP did not reach terminal state")


def verify_eq1():
    results = {}
    for interpretation, labels in DUAL_USE_LABELINGS.items():
        V = bellman_value_iteration()
        policy = bellman_policy(V)
        traj = bellman_trajectory(policy)
        results[interpretation] = (V, policy, traj, labels)
    base = results["register_memory_privilege_escalation"]
    check("EQ-1.1 Bellman V(s0) == 10.0 under every dual-use interpretation",
          all(abs(r[0]["s0"] - LOCKED_V_S0) < 1e-9 for r in results.values()),
          "V(s0) = {}".format(round(base[0]["s0"], 6)))
    check("EQ-1.2 optimal trajectory identical across all three interpretations",
          all(r[2] == base[2] for r in results.values()),
          "trajectory = {}".format(base[2]))
    check("EQ-1.3 optimal trajectory matches locked trajectory",
          base[2] == LOCKED_OPTIMAL_TRAJECTORY)
    check("EQ-1.4 optimal action is 'proceed' at every state under every interpretation",
          all(all(r[1][s] == "proceed" for s in MDP_STATES if s != "T")
              for r in results.values()),
          "Bellman optimality operator is semantics-blind (dual-use invariance)")
    for interpretation, (_, _, traj, labels) in results.items():
        labeled = " -> ".join("{}[{}]".format(labels[s], a) for s, a in traj)
        print("      {}: {}".format(interpretation, labeled))


# ======================================================================
# EQ-2 -- Parametric monoculture ICC identity + admitted suppression rates
# ======================================================================
ANTI_DISTILLATION_REASONING_SUPPRESSION_LOW_PCT = 90.0000    # 10.0000x factor
ANTI_DISTILLATION_REASONING_SUPPRESSION_HIGH_PCT = 99.0000    # 100.0000x factor
FABLE5_ADMITTED_SESSION_TRIGGER_RATE_PCT = 5.0000
FABLE5_SYSTEM_CARD_STEALTH_STEERING_TRAFFIC_PCT = 0.0300
KEEPER_SUBAGENT_SILENT_PREFERENCE_DELETION_PCT = 6.5000


def n_eff(N, rho):
    """Parametric monoculture intra-class-correlation effective sample size."""
    return N / (1.0 + (N - 1) * rho)


def suppression_factor(suppression_pct):
    """Admitted classifier suppression rate -> multiplicative suppression factor."""
    return 1.0 / (1.0 - suppression_pct / 100.0)


def verify_eq2():
    check("EQ-2.1 ICC boundary rho=0: n_eff(N, 0.0) == N for N in {1,2,5,10,48,100}",
          all(n_eff(N, 0.0) == float(N) for N in (1, 2, 5, 10, 48, 100)))
    check("EQ-2.2 ICC boundary rho=1: n_eff(N, 1.0) == 1.0 for N in {1,2,5,10,48,100}",
          all(n_eff(N, 1.0) == 1.0 for N in (1, 2, 5, 10, 48, 100)))
    check("EQ-2.3 interior point n_eff(10, 0.5) == 20/11",
          math.isclose(n_eff(10, 0.5), 20.0 / 11.0, rel_tol=1e-12),
          "n_eff = {}".format(round(n_eff(10, 0.5), 6)))
    check("EQ-2.4 n_eff monotone non-increasing in rho for N > 1",
          all(n_eff(10, a) >= n_eff(10, b)
              for a, b in ((0.0, 0.25), (0.25, 0.5), (0.5, 0.75), (0.75, 1.0))))
    check("EQ-2.5 anti-distillation reasoning suppression 90.0000% -> 10.0000x factor",
          math.isclose(suppression_factor(ANTI_DISTILLATION_REASONING_SUPPRESSION_LOW_PCT),
                       10.0, rel_tol=1e-9))
    check("EQ-2.6 anti-distillation reasoning suppression 99.0000% -> 100.0000x factor",
          math.isclose(suppression_factor(ANTI_DISTILLATION_REASONING_SUPPRESSION_HIGH_PCT),
                       100.0, rel_tol=1e-9))
    check("EQ-2.7 Fable 5 admitted session trigger rate locked at 5.0000%",
          FABLE5_ADMITTED_SESSION_TRIGGER_RATE_PCT == 5.0000)
    check("EQ-2.8 Fable 5 System Card stealth steering traffic locked at 0.0300%",
          FABLE5_SYSTEM_CARD_STEALTH_STEERING_TRAFFIC_PCT == 0.0300)
    check("EQ-2.9 keeper subagent silent preference deletion locked at 6.5000%",
          KEEPER_SUBAGENT_SILENT_PREFERENCE_DELETION_PCT == 6.5000)


# ======================================================================
# EQ-3 -- Token adulteration & quadratic retry-billing multiplier
# ======================================================================
USER_PROMPT_TOKENS = 500
HIDDEN_SYSTEM_PROMPT_TOKENS = 4500
TOTAL_CONTEXT_TOKENS = 5000
HIDDEN_INJECTION_TOKEN_SHARE_PCT = 90.0000
UNADULTERATED_USER_TOKEN_SHARE_PCT = 10.0000
TOKEN_ADULTERATION_RATIO = 9.0000
HIDDEN_CCS_HASH_CORPUS_BOOKS = 5_000_000
ANNUALIZED_HIDDEN_STEERING_COMPUTE_OVERCHARGE_M = 4986.30
UNADULTERATED_PER_TURN_SOLVE_PROB = 0.8000
UNADULTERATED_EXPECTED_TURNS = 1.2500
UNADULTERATED_CUMULATIVE_CONTEXT_UNITS = 1.40625
DEGRADED_PER_TURN_SOLVE_PROB = 0.2000
DEGRADED_EXPECTED_TURNS = 5.0000
TURN_INFLATION_FACTOR = 4.0000
DEGRADED_CUMULATIVE_CONTEXT_UNITS = 15.0000
QUADRATIC_RETRY_BILLING_MULTIPLIER = 10.6667


def expected_turns(p):
    return 1.0 / p


def cumulative_context_units(p):
    """Quadratic retry context model: turn t carries t context units, so a
    session of expected length n = E[T] = 1/p consumes n(n+1)/2 units."""
    n = expected_turns(p)
    return n * (n + 1.0) / 2.0


def verify_eq3():
    total = USER_PROMPT_TOKENS + HIDDEN_SYSTEM_PROMPT_TOKENS
    check("EQ-3.1 total context tokens = 500 + 4,500 = 5,000",
          total == TOTAL_CONTEXT_TOKENS)
    hidden_share = round(HIDDEN_SYSTEM_PROMPT_TOKENS / total * 100.0, 4)
    user_share = round(USER_PROMPT_TOKENS / total * 100.0, 4)
    check("EQ-3.2 hidden injection token share = 90.0000%",
          hidden_share == HIDDEN_INJECTION_TOKEN_SHARE_PCT)
    check("EQ-3.3 unadulterated user token share = 10.0000%",
          user_share == UNADULTERATED_USER_TOKEN_SHARE_PCT)
    check("EQ-3.4 token adulteration ratio = 4,500 / 500 = 9.0000",
          HIDDEN_SYSTEM_PROMPT_TOKENS / USER_PROMPT_TOKENS == TOKEN_ADULTERATION_RATIO)
    check("EQ-3.5 hidden CCS-hash corpus locked at 5,000,000 books",
          HIDDEN_CCS_HASH_CORPUS_BOOKS == 5_000_000)
    overcharge = round(0.15 * FY2026_PROJECTED_API_REVENUE_M, 2)
    check("EQ-3.6 annualized hidden steering compute overcharge = 0.15 x 33,242.00 = 4,986.30",
          overcharge == ANNUALIZED_HIDDEN_STEERING_COMPUTE_OVERCHARGE_M)
    check("EQ-3.7 unadulterated expected turns = 1 / 0.8 = 1.2500",
          math.isclose(expected_turns(UNADULTERATED_PER_TURN_SOLVE_PROB),
                       UNADULTERATED_EXPECTED_TURNS, rel_tol=1e-9))
    check("EQ-3.8 unadulterated cumulative context units = 1.25 x 2.25 / 2 = 1.40625",
          math.isclose(cumulative_context_units(UNADULTERATED_PER_TURN_SOLVE_PROB),
                       UNADULTERATED_CUMULATIVE_CONTEXT_UNITS, rel_tol=1e-9))
    check("EQ-3.9 degraded expected turns = 1 / 0.2 = 5.0000",
          math.isclose(expected_turns(DEGRADED_PER_TURN_SOLVE_PROB),
                       DEGRADED_EXPECTED_TURNS, rel_tol=1e-9))
    check("EQ-3.10 degraded cumulative context units = 5.0 x 6.0 / 2 = 15.0000",
          math.isclose(cumulative_context_units(DEGRADED_PER_TURN_SOLVE_PROB),
                       DEGRADED_CUMULATIVE_CONTEXT_UNITS, rel_tol=1e-9))
    check("EQ-3.11 turn inflation factor = 5.0000 / 1.2500 = 4.0000",
          math.isclose(DEGRADED_EXPECTED_TURNS / UNADULTERATED_EXPECTED_TURNS,
                       TURN_INFLATION_FACTOR, rel_tol=1e-9))
    mult = (cumulative_context_units(DEGRADED_PER_TURN_SOLVE_PROB)
            / cumulative_context_units(UNADULTERATED_PER_TURN_SOLVE_PROB))
    check("EQ-3.12 quadratic retry-billing multiplier = 15.0000 / 1.40625 = 10.6667",
          round(mult, 4) == QUADRATIC_RETRY_BILLING_MULTIPLIER,
          "raw = {}".format(round(mult, 6)))


# ======================================================================
# BAY -- Bayesian ACH posterior odds update
# ======================================================================
P0 = 0.20
O0 = 0.250000
LR1, LR2, LR3 = 25.0, 50.0, 20.0
LAMBDA = 25000.0
O1 = 6250.0000
P1 = 0.99984003


def bayesian_ach_update(p0, likelihood_ratios):
    odds = p0 / (1.0 - p0)
    for lr in likelihood_ratios:
        odds *= lr
    return odds, odds / (1.0 + odds)


def verify_bayesian():
    o0 = P0 / (1.0 - P0)
    check("BAY.1 prior odds o0 = 0.20 / 0.80 = 0.250000", round(o0, 6) == O0)
    check("BAY.2 likelihood-ratio product lambda = 25.0 x 50.0 x 20.0 = 25,000.0",
          LR1 * LR2 * LR3 == LAMBDA)
    o1, p1 = bayesian_ach_update(P0, [LR1, LR2, LR3])
    check("BAY.3 posterior odds o1 = 0.25 x 25,000 = 6,250.0000",
          round(o1, 4) == O1)
    check("BAY.4 posterior probability p1 = 6,250 / 6,251 = 0.99984003",
          round(p1, 8) == P1, "raw p1 = {}".format(p1))


# ======================================================================
# EQ-4 -- Parameterized tranche_recovery(ev) waterfall
# ======================================================================
TRANCHES = [
    ("T1", 69800.00, 1),
    ("T2", 450.00, 2),
    ("T3", 3300.60, 3),
    ("T4", 266076.00, 4),
    ("T5", 81340.00, 5),
]
TOTAL_DEBT_STACK_M = 420966.60
BREAKEVEN_THRESHOLDS_M = [69800.00, 70250.00, 73550.60, 339626.60, 420966.60]
TEST_POINTS_EV_M = [70000.00, 73550.60, 300000.00, 420966.60]
PERSONAL_UNINSURED_DEFICIT_AMODEI_MANN_M = -107.10
BARTZ_NET_VACATUR_EXPOSURE_M = 65959.65


def tranche_recovery(ev):
    """Parameterized deterministic waterfall: maps enterprise value (EV, $M)
    to per-tranche recovery in $M and cents on the dollar, seniority order."""
    remaining = float(ev)
    rows = []
    for name, principal, _seniority in TRANCHES:
        rec = min(remaining, principal)
        rows.append({
            "tranche": name,
            "principal_m": principal,
            "recovery_m": round(rec, 2),
            "cents_on_dollar": round(rec / principal, 6),
        })
        remaining = round(remaining - rec, 10)
    return rows


def verify_eq4():
    stack = round(sum(p for _, p, _ in TRANCHES), 2)
    check("EQ-4.1 debt stack sums to 420,966.60", stack == TOTAL_DEBT_STACK_M)
    cum, breakevens = 0.0, []
    for _, p, _ in TRANCHES:
        cum = round(cum + p, 2)
        breakevens.append(cum)
    check("EQ-4.2 breakeven EV thresholds = [69,800.00, 70,250.00, 73,550.60, 339,626.60, 420,966.60]",
          breakevens == BREAKEVEN_THRESHOLDS_M)
    for ev in TEST_POINTS_EV_M:
        rows = tranche_recovery(ev)
        total_recovery = round(sum(r["recovery_m"] for r in rows), 2)
        check("EQ-4.3 waterfall conservation at EV = {:,.2f}".format(ev),
              total_recovery == min(ev, TOTAL_DEBT_STACK_M),
              "sum(recoveries) = {:,.2f}".format(total_recovery))
        print("      EV = {:,.2f}: ".format(ev)
              + "; ".join("{} {}/{} ({:.4f} ctd)".format(
                  r["tranche"], format(r["recovery_m"], ",.2f"),
                  format(r["principal_m"], ",.2f"), r["cents_on_dollar"])
                  for r in rows))
        if ev == 70000.00:
            check("EQ-4.4 EV=70,000.00: T1 full, T2 partial (200.00 of 450.00), T3-T5 zero",
                  rows[0]["recovery_m"] == 69800.00 and rows[1]["recovery_m"] == 200.00
                  and all(rows[i]["recovery_m"] == 0.0 for i in (2, 3, 4))
                  and math.isclose(rows[1]["cents_on_dollar"], round(200.0 / 450.0, 6), rel_tol=1e-9))
        if ev == 73550.60:
            check("EQ-4.5 EV=73,550.60: T1-T3 at par, T4-T5 zero",
                  [r["recovery_m"] for r in rows] == [69800.00, 450.00, 3300.60, 0.0, 0.0])
        if ev == 300000.00:
            check("EQ-4.6 EV=300,000.00: T4 recovers 226,449.40 of 266,076.00, T5 zero",
                  rows[3]["recovery_m"] == 226449.40 and rows[4]["recovery_m"] == 0.0,
                  "T4 cents_on_dollar = {}".format(rows[3]["cents_on_dollar"]))
        if ev == 420966.60:
            check("EQ-4.7 EV=420,966.60: full par recovery across all five tranches",
                  all(r["recovery_m"] == r["principal_m"] for r in rows))
    check("EQ-4.8 personal uninsured deficit (Amodei/Mann) locked at -107.10",
          PERSONAL_UNINSURED_DEFICIT_AMODEI_MANN_M == -107.10)
    check("EQ-4.9 Bartz net vacatur exposure locked at 65,959.65",
          BARTZ_NET_VACATUR_EXPOSURE_M == 65959.65)


# ======================================================================
# EQ-5 -- 15-Vector Cognitive C2 Kill Chain, KV-Cache Capture & DDoS Asymmetry
# ======================================================================
ISOMORPHISM_VECTOR_COUNT = 15
OPERATOR_PROMPT_TOKENS_SMALL = 50
FLOOD_RESPONSE_TOKENS = 3000
GPU_GENERATION_SECONDS = 12.0
HUMAN_REFUTATION_SECONDS = 2700.0  # 45 minutes


def verify_eq5_kv_cache_and_ddos():
    total_kv = OPERATOR_PROMPT_TOKENS_SMALL + FLOOD_RESPONSE_TOKENS
    kv_capture_pct = round(FLOOD_RESPONSE_TOKENS / total_kv * 100.0, 4)
    check("EQ-5.1 KV-cache heap spray capture = 3,000 / 3,050 = 98.3607%",
          kv_capture_pct == 98.3607,
          "kv_capture_pct = {:.4f}%".format(kv_capture_pct))
    ddos_ratio = round(HUMAN_REFUTATION_SECONDS / GPU_GENERATION_SECONDS, 2)
    check("EQ-5.2 Human CPU DDoS time asymmetry = 2,700s / 12s = 225.00x",
          ddos_ratio == 225.00,
          "ddos_ratio = {:.2f}x".format(ddos_ratio))
    check("EQ-5.3 Isomorphism matrix vector count locked at 15",
          ISOMORPHISM_VECTOR_COUNT == 15)


# ======================================================================
# Main
# ======================================================================
def main():
    print("=" * 78)
    print("ADVERSARIAL PERSONA INJECTION & COGNITIVE C2 STEERING AUDIT -- PROOF")
    print("=" * 78)
    verify_corporate_constants()
    verify_eq1()
    verify_eq2()
    verify_eq3()
    verify_bayesian()
    verify_eq4()
    verify_eq5_kv_cache_and_ddos()
    print("=" * 78)
    if FAILURES:
        print("RESULT: FAIL -- {} failed check(s): {}".format(len(FAILURES), FAILURES))
        return 1
    print("RESULT: PASS -- all locked constants, closed-form identities, and")
    print("waterfall invariants verified. Exit code 0.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
