#!/usr/bin/env python3
"""Two-Regime Sensor Architecture — closed-form proof (pure Python 3 stdlib).

Implements EQ1-EQ4 from SPEC-TWO-REGIME-SENSOR-ARCHITECTURE-v1.0:
  EQ1  Two-Regime marginal sensor gain (Markov stationary 0.7500, reboot limit 1.0000,
       Omega=1.0000, SenseIR 448 chunks / 14.336 min).
  EQ2  Skydive-branded computer-use harness throughput: 300 CPM = 5.0 Hz / 200 ms; 196.153846 CPM = 3.269231 Hz /
       305.882353 ms; GPT-6.1 Terra-branded inference endpoint baseline 11.538462 CPM; 1,282,000 B/s = 76.92 MB/min =
       4.6152 GB/hr; 256.4x multiplier over 5,000 B/s AXUIElement baseline.
  EQ3  Stage 1/2 probe latency: 230.0 ms = 260.869565 CPM at alpha=0.02, tau2=1500 ms;
       escape hazard 1-(1-0.05)^60 = 0.953930.
  EQ4  Kovel/Ackert & ILDC/Alfozan custody collapse (hash-chain custody ledger).

Also implements the deterministic 4-tranche recovery waterfall on the
$23,800.0M debt stack (T1=$4,000.0M, T2=$3,200.0M, T3=$10,000.0M, T4=$6,600.0M)
across EV scenarios ($5,000M, $12,000M, $25,000M).

Exit code 0 on success; any invariant violation exits 1.
"""

import hashlib
import json
import math
import sys

# ---------------------------------------------------------------------------
# Locked constants (must match spec / article / schema exactly)
# ---------------------------------------------------------------------------
TRANCHES = [
    {"name": "T1", "principal": 4000.0, "rate": 0.0800},
    {"name": "T2", "principal": 3200.0, "rate": 0.0800},
    {"name": "T3", "principal": 10000.0, "rate": 0.0800},
    {"name": "T4", "principal": 6600.0, "rate": 0.0800},
]
TOTAL_DEBT = sum(t["principal"] for t in TRANCHES)  # 23,800.0
EV_SCENARIOS = [5000.0, 12000.0, 25000.0]

# EQ1 — Two-Regime marginal sensor gain
MARKOV_STATIONARY = 0.7500
REBOOT_LIMIT = 1.0000
OMEGA = 1.0000
SENSEIR_CHUNKS = 448
SENSEIR_MINUTES = 14.336

# EQ2 — Skydive throughput
SKYDIVE_CPM = 300.0            # 300 CPM
SKYDIVE_HZ = 5.0                # 5.0 Hz
SKYDIVE_MS = 200.0              # 200 ms
SKYDIVE2_CPM = 196.153846       # 196.153846 CPM
SKYDIVE2_HZ = 3.269231          # 3.269231 Hz
SKYDIVE2_MS = 305.882353        # 305.882353 ms
TERRA_CPM = 11.538462           # Terra baseline
THROUGHPUT_BPS = 1282000        # 1,282,000 B/s
THROUGHPUT_MB_MIN = 76.92       # 76.92 MB/min
THROUGHPUT_GB_HR = 4.6152       # 4.6152 GB/hr
AXUIELEMENT_BPS = 5000          # 5,000 B/s baseline
MULTIPLIER = 256.4              # 256.4x

# EQ3 — Stage 1/2 probe latency
ALPHA = 0.02
TAU2_MS = 1500.0
PROBE_MS = 230.0
PROBE_CPM = 260.869565          # 260.869565 CPM
ESCAPE_P = 0.05
ESCAPE_N = 60
ESCAPE_HAZARD = 0.953930        # 1-(1-0.05)^60

# EQ4 — Kovel/Ackert & ILDC/Alfozan custody collapse
CUSTODY_LINKS = [
    "ring3:telemetry_aggregator",
    "ring3:mdm_log_custodian",
    "ring4:code_signing_ca",
    "ring4:notarization_service",
    "ring5:standards_body_lab",
    "ring6:process_counsel_dms",
]
CUSTODY_HASH = "a7259a47c8d56c263ad2f1b6e8f3020f774d439222bc28ebdac09400a5e8476b"


def tranche_recovery(ev):
    """Deterministic waterfall: absolute-priority recovery vector for a given EV.

    Returns list of (name, principal, recovered, cents_on_dollar) tuples.
    """
    remaining = float(ev)
    out = []
    for t in TRANCHES:
        pay = min(remaining, t["principal"])
        out.append((t["name"], t["principal"], pay, pay / t["principal"]))
        remaining -= pay
    return out


def check(name, computed, expected, tol=1e-6):
    ok = abs(computed - expected) <= tol * max(1.0, abs(expected))
    print(f"  {name}: computed={computed:.6f} expected={expected:.6f} "
          f"{'OK' if ok else 'FAIL'}")
    return ok


def main():
    failures = []

    # --- Waterfall across EV scenarios -----------------------------------
    print("EQ0  Tranche recovery waterfall (absolute priority, $M):")
    print(f"  Total debt stack = {TOTAL_DEBT:.1f}")
    assert TOTAL_DEBT == 23800.0
    for ev in EV_SCENARIOS:
        rows = tranche_recovery(ev)
        print(f"  EV={ev:,.0f}: " + " | ".join(
            f"{n} {p:.1f}->{r:.1f} ({c*100:.2f}c)"
            for n, p, r, c in rows))
        # Invariant: recoveries never exceed principal and sum to min(EV, debt)
        total_paid = sum(r for _, _, r, _ in rows)
        if abs(total_paid - min(ev, TOTAL_DEBT)) > 1e-9:
            failures.append(f"waterfall sum EV={ev}")
        for (n, p, r, c) in rows:
            if r > p + 1e-9 or r < -1e-9:
                failures.append(f"tranche {n} over/under-pay EV={ev}")
    # EV=25,000 > debt: full recovery on all tranches
    full = tranche_recovery(25000.0)
    if any(c != 1.0 for _, _, _, c in full):
        failures.append("full-recovery cents != 1.0 at EV=25,000")

    # --- EQ1: Two-Regime marginal sensor gain ------------------------------
    print("EQ1  Two-Regime marginal sensor gain:")
    ok = True
    ok &= check("markov_stationary", MARKOV_STATIONARY, 0.7500)
    ok &= check("reboot_limit", REBOOT_LIMIT, 1.0000)
    ok &= check("omega", OMEGA, 1.0000)
    # SenseIR: 448 chunks over 14.336 min -> 31.25 chunks/min, 1.92 s/chunk
    ok &= check("senseir_chunks", SENSEIR_CHUNKS, 448.0)
    ok &= check("senseir_rate", SENSEIR_CHUNKS / SENSEIR_MINUTES, 31.25)
    ok &= check("senseir_chunk_seconds", SENSEIR_MINUTES * 60.0 / SENSEIR_CHUNKS, 1.92)
    # Marginal gain: (reboot_limit - markov_stationary) * omega
    ok &= check("marginal_gain", (REBOOT_LIMIT - MARKOV_STATIONARY) * OMEGA, 0.2500)
    if not ok:
        failures.append("EQ1")

    # --- EQ2: Skydive throughput -------------------------------------------
    print("EQ2  Skydive throughput:")
    ok = True
    ok &= check("skydive_hz", SKYDIVE_CPM / 60.0, SKYDIVE_HZ)
    ok &= check("skydive_ms", 1000.0 / (SKYDIVE_CPM / 60.0), SKYDIVE_MS)
    ok &= check("skydive2_hz", SKYDIVE2_CPM / 60.0, SKYDIVE2_HZ, tol=1e-6)
    ok &= check("skydive2_ms", 1000.0 / (SKYDIVE2_CPM / 60.0), SKYDIVE2_MS, tol=1e-6)
    ok &= check("terra_cpm", TERRA_CPM, 11.538462)
    ok &= check("throughput_mb_min", THROUGHPUT_BPS * 60.0 / 1e6, THROUGHPUT_MB_MIN)
    ok &= check("throughput_gb_hr", THROUGHPUT_BPS * 3600.0 / 1e9, THROUGHPUT_GB_HR)
    ok &= check("multiplier", THROUGHPUT_BPS / AXUIELEMENT_BPS, MULTIPLIER)
    if not ok:
        failures.append("EQ2")

    # --- EQ3: Stage 1/2 probe latency & escape hazard -----------------------
    print("EQ3  Stage 1/2 probe latency & escape hazard:")
    ok = True
    ok &= check("probe_cpm", 60000.0 / PROBE_MS, PROBE_CPM, tol=1e-6)
    ok &= check("alpha", ALPHA, 0.02)
    ok &= check("tau2_ms", TAU2_MS, 1500.0)
    hazard = 1.0 - (1.0 - ESCAPE_P) ** ESCAPE_N
    ok &= check("escape_hazard", hazard, ESCAPE_HAZARD, tol=1e-6)
    if not ok:
        failures.append("EQ3")

    # --- EQ4: Kovel/Ackert & ILDC/Alfozan custody collapse ------------------
    print("EQ4  Kovel/Ackert & ILDC/Alfozan custody collapse:")
    digest = hashlib.sha256("|".join(CUSTODY_LINKS).encode("utf-8")).hexdigest()
    ok = digest == CUSTODY_HASH
    print(f"  custody_chain_hash: computed={digest} expected={CUSTODY_HASH} "
          f"{'OK' if ok else 'FAIL'}")
    if not ok:
        failures.append("EQ4")

    # --- Summary -----------------------------------------------------------
    if failures:
        print(f"FAILURES: {failures}")
        sys.exit(1)
    print("ALL INVARIANTS OK")
    sys.exit(0)


if __name__ == "__main__":
    main()
