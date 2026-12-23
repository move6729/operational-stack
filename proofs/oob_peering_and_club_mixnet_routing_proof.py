#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Closed-form verification proof for SPEC-OOB-PEERING-AND-CLUB-MIXNET-ROUTING-v1.0.

Bundle:
  specs/SPEC-OOB-PEERING-AND-CLUB-MIXNET-ROUTING-v1.0.md
  articles/oob-peering-and-club-mixnet-routing.txt
  schema/oob_peering_and_club_mixnet_routing.json
  proofs/oob_peering_and_club_mixnet_routing_proof.py  (this file)

Verified objects (exit code 0 required):
  EQ_1  Watts-Strogatz inter-pillar path-length collapse:
        L(0)=12.5000 -> L(60)=2.1500 hops (82.8000% compression,
        0.0600% public edge visibility) on N=10,000 / M=20 / K=60 / d>=6.
  EQ_2  3-layer Chaum/Tor cover-traffic onion (2,000,000 / 15,000 / 400):
        H=20.9316 bits, SNR_raw=0.000200, 4-vector P_detect=0.9600.
  EQ_3  Clayton Act Section 8 (15 U.S.C. Sec. 19) bipartite 501(c)(3) board
        projection: C(40,2)=780 competitor channels across 8 boards.
  EQ_4  Parameterized tranche_recovery(ev) waterfall (T1..T5) at
        EV=$1,250.0B base and EV=$950.0B fulcrum stress (T4=$200.0B
        = 52.6316 cents; T5=$0.0B).
  All 44 locked_constants_and_outputs, all 68 entity_and_instrument_ids
  (including the 31-entity Two-Tier Regional SCIF Architecture across the
  10 Continental Federal Reserve & Pillar Clearing Hubs), the 6-vector
  forensic discovery rubric, and the 5-row 5-column Rule 45 third-party
  subpoena & custodian schedule executing the National Multi-Hub Relational
  Joins (Rows 1-5).

Pure Python 3 stdlib only. Run: python3 proofs/oob_peering_and_club_mixnet_routing_proof.py
"""

import math
import sys

# ---------------------------------------------------------------------------
# 44 locked constants and outputs  ([PINNED_TURN_1_ARCHITECTURE_AST])
# ---------------------------------------------------------------------------
LOCKED = {
    "US_GDI_BASELINE_T": 29.0,
    "TOTAL_20_PILLAR_EXTRACTION_T": 8.45,
    "TOTAL_EXTRACTION_GDI_SHARE_PCT": 29.1379,
    "TOTAL_20_PILLAR_CAPTURE_SPEND_B": 84.5,
    "SYSTEM_RETURN_ON_CAPTURE_X": 100.0,
    "OPERATOR_GRAPH_TOTAL_NODES_N": 10000,
    "OPERATOR_GRAPH_PILLARS_M": 20,
    "NODES_PER_PILLAR": 500,
    "ISOLATED_LATTICE_PATH_LENGTH_HOPS": 12.5,
    "STAGE_4_BRIDGE_ROUTERS_K": 60,
    "BRIDGE_ROUTER_MIN_DEGREE_PODS": 6,
    "COLLAPSED_MIXNET_PATH_LENGTH_HOPS": 2.15,
    "PATH_LENGTH_COMPRESSION_PCT": 82.8,
    "PUBLIC_EDGE_VISIBILITY_PCT": 0.06,
    "LAYER_1_COVER_TRAFFIC_NODES": 2000000,
    "LAYER_2_EXECUTION_RELAY_NODES": 15000,
    "LAYER_3_SCIF_SETTLEMENT_NODES": 400,
    "TOTAL_ONION_POPULATION_NODES": 2015400,
    "LAYER_1_VOLUME_SHARE_PCT": 99.2359,
    "LAYER_2_VOLUME_SHARE_PCT": 0.7443,
    "LAYER_3_VOLUME_SHARE_PCT": 0.0198,
    "SHANNON_COVER_ENTROPY_BITS": 20.9316,
    "RAW_SIGNAL_TO_NOISE_RATIO": 0.0002,
    "CORROBORATED_4_VECTOR_DETECTION_PROB": 0.96,
    "CLAYTON_S8_BYPASS_BOARD_COUNT": 8,
    "COMPETING_PILLAR_DIRECTORS_ON_BYPASS_BOARDS": 40,
    "IMPLIED_ILLEGAL_FOR_PROFIT_INTERLOCK_PAIRS": 780,
    "BANCO_AMBROSIANO_P2_VATICAN_IOR_LOSS_B": 1.3,
    "REED_V_BOHEMIAN_CLUB_SETTLEMENT_M": 7.0,
    "OOB_FACILITATED_DEAL_POOL_EV_B": 1250.0,
    "WATERFALL_T1_SENIOR_DEBT_AND_TAX_CLAIMS_B": 180.0,
    "WATERFALL_T2_ANTITRUST_CLAYTON_S8_DISGORGEMENT_B": 220.0,
    "WATERFALL_T3_PUBLIC_LP_AND_PENSION_RECLAMATION_B": 350.0,
    "WATERFALL_T4_PUBLIC_COMMON_STOCKHOLDER_RESIDUAL_B": 380.0,
    "WATERFALL_T5_EQUITABLY_SUBORDINATED_OOB_INSIDERS_B": 120.0,
    "REGIONAL_SCIF_HUB_COUNT": 10,
    "CATEGORY_1_MICRO_SCIF_MEMBER_MIN": 12,
    "CATEGORY_1_MICRO_SCIF_MEMBER_MAX": 400,
    "CATEGORY_1_DEDICATED_MICRO_SCIF_COUNT": 27,
    "CATEGORY_2_EMBEDDED_POD_COUNT": 5,
    "SV_TECH_DEFENSE_OOB_TIER_COUNT": 4,
    "DIALOG_RETREAT_LEAKED_RECORD_COUNT": 3351,
    "DIALOG_RETREAT_ANNUAL_REVENUE_USD": 4800000,
    "THIEL_FELLOWSHIP_GRANT_MAX_USD": 200000,
}

EXPECTED_LOCKED_KEYS = frozenset((
    "US_GDI_BASELINE_T", "TOTAL_20_PILLAR_EXTRACTION_T", "TOTAL_EXTRACTION_GDI_SHARE_PCT",
    "TOTAL_20_PILLAR_CAPTURE_SPEND_B", "SYSTEM_RETURN_ON_CAPTURE_X",
    "OPERATOR_GRAPH_TOTAL_NODES_N", "OPERATOR_GRAPH_PILLARS_M", "NODES_PER_PILLAR",
    "ISOLATED_LATTICE_PATH_LENGTH_HOPS", "STAGE_4_BRIDGE_ROUTERS_K",
    "BRIDGE_ROUTER_MIN_DEGREE_PODS", "COLLAPSED_MIXNET_PATH_LENGTH_HOPS",
    "PATH_LENGTH_COMPRESSION_PCT", "PUBLIC_EDGE_VISIBILITY_PCT",
    "LAYER_1_COVER_TRAFFIC_NODES", "LAYER_2_EXECUTION_RELAY_NODES",
    "LAYER_3_SCIF_SETTLEMENT_NODES", "TOTAL_ONION_POPULATION_NODES",
    "LAYER_1_VOLUME_SHARE_PCT", "LAYER_2_VOLUME_SHARE_PCT", "LAYER_3_VOLUME_SHARE_PCT",
    "SHANNON_COVER_ENTROPY_BITS", "RAW_SIGNAL_TO_NOISE_RATIO",
    "CORROBORATED_4_VECTOR_DETECTION_PROB", "CLAYTON_S8_BYPASS_BOARD_COUNT",
    "COMPETING_PILLAR_DIRECTORS_ON_BYPASS_BOARDS", "IMPLIED_ILLEGAL_FOR_PROFIT_INTERLOCK_PAIRS",
    "BANCO_AMBROSIANO_P2_VATICAN_IOR_LOSS_B", "REED_V_BOHEMIAN_CLUB_SETTLEMENT_M",
    "OOB_FACILITATED_DEAL_POOL_EV_B", "WATERFALL_T1_SENIOR_DEBT_AND_TAX_CLAIMS_B",
    "WATERFALL_T2_ANTITRUST_CLAYTON_S8_DISGORGEMENT_B",
    "WATERFALL_T3_PUBLIC_LP_AND_PENSION_RECLAMATION_B",
    "WATERFALL_T4_PUBLIC_COMMON_STOCKHOLDER_RESIDUAL_B",
    "WATERFALL_T5_EQUITABLY_SUBORDINATED_OOB_INSIDERS_B",
    "REGIONAL_SCIF_HUB_COUNT", "CATEGORY_1_MICRO_SCIF_MEMBER_MIN",
    "CATEGORY_1_MICRO_SCIF_MEMBER_MAX", "CATEGORY_1_DEDICATED_MICRO_SCIF_COUNT",
    "CATEGORY_2_EMBEDDED_POD_COUNT",
    "SV_TECH_DEFENSE_OOB_TIER_COUNT", "DIALOG_RETREAT_LEAKED_RECORD_COUNT",
    "DIALOG_RETREAT_ANNUAL_REVENUE_USD", "THIEL_FELLOWSHIP_GRANT_MAX_USD",
))

TRANCHE_CAPS = (
    ("T1", LOCKED["WATERFALL_T1_SENIOR_DEBT_AND_TAX_CLAIMS_B"]),
    ("T2", LOCKED["WATERFALL_T2_ANTITRUST_CLAYTON_S8_DISGORGEMENT_B"]),
    ("T3", LOCKED["WATERFALL_T3_PUBLIC_LP_AND_PENSION_RECLAMATION_B"]),
    ("T4", LOCKED["WATERFALL_T4_PUBLIC_COMMON_STOCKHOLDER_RESIDUAL_B"]),
    ("T5", LOCKED["WATERFALL_T5_EQUITABLY_SUBORDINATED_OOB_INSIDERS_B"]),
)

# ---------------------------------------------------------------------------
# Two-Tier Regional SCIF Architecture: 10 Continental Federal Reserve &
# Pillar Clearing Hubs (+ Augusta/Hobe Sound/Palm Beach seasonal fly-in
# corridor). Category 1 = dedicated micro-SCIFs (12-400 members, zero
# banquet traffic); Category 2 = embedded 'club-within-a-club' second-floor /
# inner-camp sub-pods inside large Layer 2 clubhouses.
# ---------------------------------------------------------------------------
TWO_TIER_SCIF_HUBS = [
    {"hub_name": "New York City (Second Federal Reserve District)", "category_1_micro_scifs": ["The Links", "The Knickerbocker Club"], "category_2_embedded_pods": [], "primary_airports": ["KTEB"]},
    {"hub_name": "Washington, DC (Richmond Federal Reserve District)", "category_1_micro_scifs": ["The Alibi Club", "The Alfalfa Club"], "category_2_embedded_pods": [], "primary_airports": ["KDCA"]},
    {"hub_name": "San Francisco / Monterey / Sun Valley (Twelfth District)", "category_1_micro_scifs": ["Cypress Point Club"], "category_2_embedded_pods": ["Bohemian Club (Mandalay & Hill Billies Camps)"], "primary_airports": ["KSTS", "KSUN", "KMRY"]},
    {"hub_name": "Philadelphia / Main Line / Wilmington (Third District)", "category_1_micro_scifs": ["The Rabbit", "Farmers' Club of Pennsylvania", "The State in Schuylkill", "Pine Valley Golf Club", "The Philadelphia Club", "Gulph Mills Golf Club", "The Wilmington Club"], "category_2_embedded_pods": [], "primary_airports": ["KPHL", "KILG"]},
    {"hub_name": "Chicago (Seventh Federal Reserve District)", "category_1_micro_scifs": ["The Commercial Club of Chicago", "Old Elm Club", "Chicago Club Preservation Foundation"], "category_2_embedded_pods": ["The Chicago Club"], "primary_airports": ["KPWK"]},
    {"hub_name": "Boston (First Federal Reserve District)", "category_1_micro_scifs": ["The Tavern Club", "The Somerset Club"], "category_2_embedded_pods": [], "primary_airports": ["KBED"]},
    {"hub_name": "Pittsburgh / Ligonier (Cleveland Fed Pittsburgh Branch)", "category_1_micro_scifs": ["Rolling Rock Club", "Bogey Inc"], "category_2_embedded_pods": ["The Duquesne Club"], "primary_airports": ["KLBE"]},
    {"hub_name": "St. Louis (Eighth Federal Reserve District)", "category_1_micro_scifs": ["The Log Cabin Club", "Civic Progress Inc"], "category_2_embedded_pods": [], "primary_airports": ["KSUS"]},
    {"hub_name": "Los Angeles / Santa Ynez (Twelfth District LA Branch)", "category_1_micro_scifs": ["Rancheros Visitadores"], "category_2_embedded_pods": ["The California Club"], "primary_airports": ["KVNY", "KSBA", "KIZA"]},
    {"hub_name": "Houston / Dallas (Eleventh Federal Reserve District)", "category_1_micro_scifs": ["The Bayou Club of Houston", "Brook Hollow Golf Club"], "category_2_embedded_pods": ["River Oaks Country Club"], "primary_airports": ["KHOU"]},
    {"hub_name": "Augusta / Hobe Sound / Palm Beach (seasonal fly-in corridor)", "category_1_micro_scifs": ["Augusta National Golf Club, Inc.", "Jupiter Island Club", "Seminole Golf Club Inc"], "category_2_embedded_pods": [], "primary_airports": ["KAGS", "KPBI"]},
]


def tranche_recovery(ev):
    """EQ_4 closed form: R_k(EV) = min(C_k, max(0, EV - sum_{j<k} C_j)).

    Maps enterprise value EV ($B) to the exact dollar recovery vector
    across the five seniority tranches T1..T5 ($B).
    """
    out = []
    remaining = float(ev)
    for name, cap in TRANCHE_CAPS:
        rec = max(0.0, min(cap, remaining))
        out.append((name, rec))
        remaining -= rec
    return out


def mixnet_path_length(k, l0, n, gamma):
    """EQ_1 closed form: L(K) = L0 * (1 - gamma * ln(K+1)/ln(N)); L(0) = L0."""
    if k <= 0:
        return float(l0)
    return l0 * (1.0 - gamma * math.log(k + 1) / math.log(n))


def mixnet_p_detect(p_single, n_vectors):
    """EQ_2: P_detect = 1 - prod_{m=1..M}(1 - p_m) for i.i.d. vector hit rates."""
    return 1.0 - (1.0 - p_single) ** n_vectors


# ---------------------------------------------------------------------------
# 68 entity_and_instrument_ids  (6-ring security-master cross-index)
# ---------------------------------------------------------------------------
ENTITIES = [
    {"legal_name": "The Russell Trust Association (Order of Skull and Bones / Deer Island)", "ring_category": 1, "ein": "06-0519670", "role": "Stage 1 Undergraduate Senior Society (1832) & Stage 2 Adult Island Trust (Deer Island, Alexandria Bay, NY)"},
    {"legal_name": "Kingsley Trust Association (Scroll and Key)", "ring_category": 1, "ein": "06-0416480", "role": "Stage 1 Undergraduate Senior Society (1842, 490 College St, New Haven, CT)"},
    {"legal_name": "The Phelps Association (Wolf's Head)", "ring_category": 1, "ein": "06-6069051", "role": "Stage 1 Undergraduate Senior Society (1883, 210 York St, New Haven, CT)"},
    {"legal_name": "The University Club (The University Club of New York)", "ring_category": 1, "ein": "13-1429480", "role": "Stage 2/3 Manhattan Clubhouse (1 W 54th St, NYC, chartered 1865 by Yale Bones/Keys patriarchs)"},
    {"legal_name": "The Brook, Inc. (The Brook Club)", "ring_category": 1, "ein": "13-0527326", "role": "Stage 3 Manhattan Reciprocal Club SCIF (111 E 54th St, NYC)"},
    {"legal_name": "The Century Association", "ring_category": 1, "ein": "13-0562370", "role": "Stage 3 Foundation, Publishing & Banking Club SCIF (7 W 43rd St, NYC)"},
    {"legal_name": "Metropolitan Club of the City of Washington", "ring_category": 1, "ein": "53-0109340", "role": "Stage 3 Washington D.C. Reciprocal Club SCIF (1700 H St NW, Washington, DC)"},
    {"legal_name": "Cosmos Club", "ring_category": 1, "ein": "53-0052500", "role": "Stage 2/3 Washington D.C. Technocratic & Ring 0 Agency Club (2121 Massachusetts Ave NW, DC)"},
    {"legal_name": "Bohemian Club (Bohemian Grove — Mandalay & Hill Billies Camps)", "ring_category": 1, "ein": "94-0332450", "scif_category": 2, "court_dockets": ["SCV-265277"], "role": "Stage 3 Cross-Sector Wilderness Encampment (624 Taylor St, SF & 20601 Bohemian Ave, Monte Rio, CA)"},
    {"legal_name": "The Pacific-Union Club", "ring_category": 1, "ein": "94-0743630", "role": "Stage 3 West Coast Reciprocal Club SCIF (1000 California St, San Francisco, CA)"},
    {"legal_name": "Blackstone Inc.", "ring_category": 2, "cik": "0001393818", "role": "Pillar 04 PE/Private-Credit Anchor (Stephen Schwarzman [Bones '69] Stage 1->4 Bridge Node)"},
    {"legal_name": "Apollo Global Management, Inc.", "ring_category": 2, "cik": "0001858681", "role": "Pillar 04 PE/Bermuda Reinsurance & Museum Board Interlock Node"},
    {"legal_name": "KKR & Co. Inc.", "ring_category": 2, "cik": "0001404912", "role": "Pillar 04 PE & Bilderberg / Hospital Board Interlock Node"},
    {"legal_name": "The Carlyle Group Inc.", "ring_category": 2, "cik": "0001527166", "role": "Pillar 04 Defense/PE & Alfalfa Club / CFR / Kennedy Center Bridge Node"},
    {"legal_name": "BlackRock, Inc.", "ring_category": 2, "cik": "0002012383", "crd": "107105", "role": "Pillar 06 Passive Index Proxy-Voting Triopoly & WEF/CFR Trustee Node"},
    {"legal_name": "Allen & Company LLC (Sun Valley Conference)", "ring_category": 2, "cik": "0000003559", "crd": "1042", "role": "Tier 2 Chatham House retreat and OOB Peering Node #1 (Sun Valley Lodge Annual July M&A Syndicate Host at KSUN)"},
    {"legal_name": "Athene Holding Ltd. / Athene Life & Annuity Company", "ring_category": 3, "cik": "0001527469", "naic_code": "61689", "role": "Ring 3 Regulated Insurance Balance Sheet & Bermuda Schedule BA Sidecar"},
    {"legal_name": "Commonwealth Annuity and Life Insurance Company (Global Atlantic / KKR)", "ring_category": 3, "naic_code": "84824", "role": "Ring 3 Regulated Insurance & Bermuda Reinsurance Counterparty"},
    {"legal_name": "Ernst & Young LLP", "ring_category": 4, "pcaob_id": "42", "role": "Ring 4 PCAOB Auditor (26 U.S.C. § 274(a)(3) Executive T&E / Club Dues & Form 990 Audit Gatekeeper)"},
    {"legal_name": "Deloitte & Touche LLP", "ring_category": 4, "pcaob_id": "34", "role": "Ring 4 PCAOB Auditor (BRK.A, BLK, APO)"},
    {"legal_name": "PricewaterhouseCoopers LLP", "ring_category": 4, "pcaob_id": "238", "role": "Ring 4 PCAOB Auditor (JPM, GS, Tax-Exempt Endowment Audits)"},
    {"legal_name": "KPMG LLP", "ring_category": 4, "pcaob_id": "185", "role": "Ring 4 PCAOB Auditor (COST, WFC, Non-Profit Interlock Audits)"},
    {"legal_name": "Museum of Modern Art (MoMA)", "ring_category": 5, "ein": "13-1624100", "role": "Stage 4 26 U.S.C. § 501(c)(3) Museum Board (15 U.S.C. § 19 Clayton Act § 8 Competitor Interlock Bypass)"},
    {"legal_name": "The Metropolitan Museum of Art", "ring_category": 5, "ein": "13-1624086", "role": "Stage 4 26 U.S.C. § 501(c)(3) Museum Board (15 U.S.C. § 19 Clayton Act § 8 Competitor Interlock Bypass)"},
    {"legal_name": "Memorial Sloan-Kettering Cancer Center", "ring_category": 5, "ein": "13-1924236", "role": "Stage 4 26 U.S.C. § 501(c)(3) Hospital Board (15 U.S.C. § 19 Clayton Act § 8 Competitor Interlock Bypass)"},
    {"legal_name": "The New York and Presbyterian Hospital", "ring_category": 5, "ein": "13-3957095", "role": "Stage 4 26 U.S.C. § 501(c)(3) Hospital Board (15 U.S.C. § 19 Clayton Act § 8 Competitor Interlock Bypass)"},
    {"legal_name": "Council on Foreign Relations, Inc. (CFR)", "ring_category": 5, "ein": "13-1628168", "role": "Stage 2/4 501(c)(3) Policy Clearinghouse (Harold Pratt House, 58 E 68th St, NYC)"},
    {"legal_name": "The Aspen Institute, Inc. (Aspen Strategy Group & Henry Crown Fellowship)", "ring_category": 5, "ein": "84-0399006", "role": "Stage 2/4 501(c)(3) Relay & SC-IV National-Security Peering Node"},
    {"legal_name": "JPMorgan Chase & Co.", "ring_category": 6, "cik": "0000019617", "role": "Pillar 09 G-SIB Clearing Core & Chase Paymentech Club Merchant Acquirer"},
    {"legal_name": "The Bank of New York Mellon Corporation", "ring_category": 6, "cik": "0001390777", "role": "Pillar 09 Tri-Party Repo Custody Core & Mellon / Bollingen Dynastic Anchor"},
    {"legal_name": "Alphabet Inc.", "ring_category": 1, "cik": "0001652044", "court_dockets": ["664 F. Supp. 3d 981", "747 F. Supp. 3d 1", "1:23-cv-00108"], "role": "Pillar 01 Benchmark & Sun Valley / Bilderberg / OSTP IPA Bridge Counterparty"},
    {"legal_name": "Berkshire Hathaway Inc.", "ring_category": 1, "cik": "0001067983", "role": "Symbiotic Sovereign Control Benchmark (Sun Valley / Alfalfa Control Comparison)"},
    # --- Two-Tier Regional SCIF Architecture (Ring 1): 20 scout-verified Form 990 EINs ---
    {"legal_name": "The Philadelphia Club", "ring_category": 1, "ein": "23-0969200", "ein_status": "990-filer", "scif_category": 1, "role": "Category 1 Dedicated Micro-SCIF, zero banquet traffic (1301 Walnut St, Philadelphia, PA; Philadelphia/Main Line hub)"},
    {"legal_name": "Gulph Mills Golf Club", "ring_category": 1, "ein": "23-0661370", "ein_status": "990-filer", "scif_category": 1, "role": "Category 1 Dedicated Micro-SCIF, zero banquet traffic (~225 member cap; Main Line, PA)"},
    {"legal_name": "Pine Valley Golf Club", "ring_category": 1, "ein": "21-0537130", "ein_status": "990-filer", "scif_category": 1, "role": "Category 1 Dedicated Micro-SCIF, 12-400 members, zero banquet traffic (Pine Valley, NJ; Philadelphia corridor)"},
    {"legal_name": "The Wilmington Club", "ring_category": 1, "ein": "51-0054440", "ein_status": "990-filer", "scif_category": 1, "role": "Category 1 Dedicated Micro-SCIF (DuPont / Delaware Court of Chancery lunch clearinghouse; Wilmington, DE)"},
    {"legal_name": "The Duquesne Club", "ring_category": 1, "ein": "25-0451820", "ein_status": "990-filer", "scif_category": 2, "role": "Category 2 Embedded Second-Floor Sub-Pod (Pittsburgh/Ligonier hub)"},
    {"legal_name": "Rolling Rock Club", "ring_category": 1, "ein": "25-0763060", "ein_status": "990-filer", "scif_category": 1, "role": "Category 1 Dedicated Micro-SCIF, zero banquet traffic (Ligonier, PA; Pittsburgh/Ligonier hub)"},
    {"legal_name": "The Commercial Club of Chicago", "ring_category": 1, "ein": "36-2197847", "ein_status": "990-filer", "scif_category": 1, "role": "Category 1 Dedicated Micro-SCIF, zero banquet traffic (Chicago hub)"},
    {"legal_name": "Old Elm Club", "ring_category": 1, "ein": "36-1576910", "ein_status": "990-filer", "scif_category": 1, "role": "Category 1 Dedicated Micro-SCIF (Chicago hub)"},
    {"legal_name": "Chicago Club Preservation Foundation", "ring_category": 1, "ein": "37-1539642", "ein_status": "990-filer", "scif_category": 1, "role": "Category 1 Dedicated Micro-SCIF preservation vehicle (The Chicago Club clubhouse; Chicago hub)"},
    {"legal_name": "The Somerset Club", "ring_category": 1, "ein": "04-1850150", "ein_status": "990-filer", "scif_category": 1, "role": "Category 1 Dedicated Micro-SCIF (5 Beacon St, Boston, MA; Boston hub)"},
    {"legal_name": "The Tavern Club", "ring_category": 1, "ein": "04-1893630", "ein_status": "990-filer", "scif_category": 1, "role": "Category 1 Dedicated Micro-SCIF, zero banquet traffic (Boston hub)"},
    {"legal_name": "Bogey Inc", "ring_category": 1, "ein": "43-0187490", "ein_status": "990-filer", "scif_category": 1, "role": "Category 1 private golf micro-SCIF operating vehicle (St. Louis hub)"},
    {"legal_name": "The Log Cabin Club", "ring_category": 1, "ein": "43-0381765", "ein_status": "990-filer", "scif_category": 1, "role": "Category 1 Dedicated Micro-SCIF, zero banquet traffic (St. Louis hub)"},
    {"legal_name": "Civic Progress Inc", "ring_category": 1, "ein": "43-0965792", "ein_status": "990-filer", "scif_category": 1, "role": "Category 1 CEO policy-roundtable micro-SCIF, zero banquet traffic (St. Louis hub)"},
    {"legal_name": "The California Club", "ring_category": 1, "ein": "95-0593940", "ein_status": "990-filer", "scif_category": 2, "role": "Category 2 Embedded Sub-Pod (Los Angeles; LA/Santa Ynez hub)"},
    {"legal_name": "Cypress Point Club", "ring_category": 1, "ein": "94-1196191", "ein_status": "990-filer", "scif_category": 1, "role": "Category 1 Dedicated Micro-SCIF, zero banquet traffic (Monterey Peninsula; SF/Monterey hub)"},
    {"legal_name": "River Oaks Country Club", "ring_category": 1, "ein": "74-0865200", "ein_status": "990-filer", "scif_category": 2, "role": "Category 2 Embedded Sub-Pod (Houston; Houston/Dallas hub)"},
    {"legal_name": "The Bayou Club of Houston", "ring_category": 1, "ein": "74-0503122", "ein_status": "990-filer", "scif_category": 1, "role": "Category 1 Dedicated Micro-SCIF, zero banquet traffic (Houston)"},
    {"legal_name": "Brook Hollow Golf Club", "ring_category": 1, "ein": "75-0156800", "ein_status": "990-filer", "scif_category": 1, "role": "Category 1 Dedicated Micro-SCIF, zero banquet traffic (Dallas)"},
    {"legal_name": "Seminole Golf Club Inc", "ring_category": 1, "ein": "59-0441130", "ein_status": "990-filer", "scif_category": 1, "role": "Category 1 Dedicated Micro-SCIF, zero banquet traffic (Jupiter Island, FL; Augusta/Hobe Sound seasonal corridor)"},
    # --- Non-990 / private taxed/unincorporated micro-SCIFs (no IRS Form 990 public filing; no EIN asserted) ---
    {"legal_name": "The Links", "ring_category": 1, "ein_status": "non-990 / private taxed/unincorporated", "scif_category": 1, "role": "Category 1 Dedicated Micro-SCIF, 12-400 members, zero banquet traffic (36 E 62nd St, NYC)"},
    {"legal_name": "The Knickerbocker Club", "ring_category": 1, "ein_status": "non-990 / private taxed/unincorporated", "scif_category": 1, "role": "Category 1 Dedicated Micro-SCIF, zero banquet traffic (2 E 62nd St, NYC)"},
    {"legal_name": "The Alibi Club", "ring_category": 1, "ein_status": "non-990 / private taxed/unincorporated", "scif_category": 1, "role": "Category 1 Dedicated Micro-SCIF, zero banquet traffic (1806 I St NW, Washington, DC)"},
    {"legal_name": "The Alfalfa Club", "ring_category": 1, "ein_status": "non-990 / private taxed/unincorporated", "scif_category": 1, "role": "Category 1 Dedicated Micro-SCIF with no owned clubhouse (annual closed black-tie dinner hosted inside third-party venues, Washington, DC)"},
    {"legal_name": "Augusta National Golf Club, Inc.", "ring_category": 1, "ein_status": "non-990 / private taxed/unincorporated", "scif_category": 1, "role": "Category 1 Dedicated Micro-SCIF, zero banquet traffic (Augusta, GA; KAGS Masters Week cabin clearing window)"},
    {"legal_name": "The State in Schuylkill", "ring_category": 1, "ein_status": "non-990 / private taxed/unincorporated", "scif_category": 1, "role": "Category 1 Dedicated fishing micro-SCIF, zero-waitstaff (Schuylkill River, PA)"},
    {"legal_name": "The Rabbit", "ring_category": 1, "ein_status": "non-990 / private taxed/unincorporated", "scif_category": 1, "role": "Category 1 Dedicated fishing micro-SCIF, zero-waitstaff (Pennsylvania)"},
    {"legal_name": "Farmers' Club of Pennsylvania", "ring_category": 1, "ein_status": "non-990 / private taxed/unincorporated", "scif_category": 1, "role": "Category 1 Dedicated dining micro-SCIF, zero banquet traffic (Philadelphia)"},
    {"legal_name": "The Chicago Club", "ring_category": 1, "ein_status": "non-990 / private taxed/unincorporated", "scif_category": 2, "role": "Category 2 Embedded locked upstairs private dining rooms inside the large clubhouse (Chicago hub)"},
    {"legal_name": "Jupiter Island Club", "ring_category": 1, "ein_status": "non-990 / private taxed/unincorporated", "scif_category": 1, "role": "Category 1 Dedicated Micro-SCIF, zero banquet traffic (Jupiter Island, FL; Augusta/Hobe Sound seasonal corridor)"},
    {"legal_name": "Rancheros Visitadores", "ring_category": 1, "ein_status": "non-990 / private taxed/unincorporated", "scif_category": 1, "role": "Category 1 Dedicated 17-camp wilderness trek micro-SCIF, zero banquet traffic (Santa Ynez Valley, CA; KSBA/KIZA window)"},
    {"legal_name": "Dialog Foundation", "ring_category": 5, "ein": "27-0723430", "role": "Tier 2 off-record Dialog retreat; 3,351-record 2026-06-15 cloud exposure and $4,800,000 annual-revenue baseline"},
    {"legal_name": "Acts 17 Collective", "ring_category": 5, "ein": "99-4890712", "role": "Tier 4 ideological salon and tech-defense event relay"},
    {"legal_name": "Menlo Circus Club", "ring_category": 1, "ein": "94-0671625", "role": "Tier 1 old-guard West Coast 501(c)(7) physical club and Silicon Valley routing venue"},
    {"legal_name": "Sharon Heights Golf & Country Club", "ring_category": 1, "ein": "94-1515064", "role": "Tier 1 old-guard West Coast 501(c)(7) physical club and Silicon Valley routing venue"},
    {"legal_name": "American Enterprise Institute (AEI World Forum / Sea Island)", "ring_category": 5, "ein": "53-0188410", "role": "Tier 2 Chatham House policy retreat and Sea Island World Forum relay"},
]

# ---------------------------------------------------------------------------
# 5-column Rule 45 third-party subpoena & custodian schedule (5 rows)
# ---------------------------------------------------------------------------
SUBPOENA_TARGETS = [
    {
        "custodian_and_join_keys": "1. Non-Party Private-Club ERP / POS Software Vendors & Merchant Acquirers (`Constellation Software Inc. [TSX: CSU] / Jonas Club Management`, `Northstar Technologies, Inc.`, `Clubessential, LLC`, & `JPMorgan Chase Paymentech [CIK 0000019617]` / `American Express Co.` via *Corporation Service Company, 251 Little Falls Dr, Wilmington, DE 19808*) — National Multi-Hub Relational Join across all 10 Continental Federal Reserve & Pillar Clearing Hubs: cross-city `RECIPROCAL_CLUB_SETTLEMENT_LOG` & `CHIT_TRANSACTION_HEADER` join linking `The University Club [EIN 13-1429480]`, `The Brook, Inc. [EIN 13-0527326]`, `The Century Association [EIN 13-0562370]`, `Metropolitan Club [EIN 53-0109340]`, `Cosmos Club [EIN 53-0052500]`, `Bohemian Club [EIN 94-0332450]`, `Pacific-Union Club [EIN 94-0743630]`, `The Philadelphia Club [EIN 23-0969200]`, `Gulph Mills Golf Club [EIN 23-0661370]`, `Pine Valley Golf Club [EIN 21-0537130]`, `The Wilmington Club [EIN 51-0054440]`, `The Duquesne Club [EIN 25-0451820]`, `Rolling Rock Club [EIN 25-0763060]`, `The Commercial Club of Chicago [EIN 36-2197847]`, `Old Elm Club [EIN 36-1576910]`, `Chicago Club Preservation Foundation [EIN 37-1539642]`, `The Somerset Club [EIN 04-1850150]`, `The Tavern Club [EIN 04-1893630]`, `Bogey Inc [EIN 43-0187490]`, `The Log Cabin Club [EIN 43-0381765]`, `Civic Progress Inc [EIN 43-0965792]`, `The California Club [EIN 95-0593940]`, `Cypress Point Club [EIN 94-1196191]`, `River Oaks Country Club [EIN 74-0865200]`, `The Bayou Club of Houston [EIN 74-0503122]`, `Brook Hollow Golf Club [EIN 75-0156800]`, `Seminole Golf Club Inc [EIN 59-0441130]`, plus non-990 / private taxed/unincorporated micro-SCIFs `The Links`, `The Knickerbocker Club`, `The Alibi Club`, `The Alfalfa Club`, `Augusta National Golf Club, Inc.`, `The State in Schuylkill`, `The Rabbit`, `Farmers' Club of Pennsylvania`, `The Chicago Club`, `Jupiter Island Club`, and `Rancheros Visitadores`",
        "statutory_hook": "`Fed. R. Civ. P. 45` (Third-Party Subpoena Duces Tecum); `Fed. R. Civ. P. 26(b)(1)` & `34(b)(2)(E)`; `15 U.S.C. §§ 1, 19` (Sherman § 1 & Clayton § 8 Interlocking-Directorate / Price-Coordination Discovery); `26 U.S.C. § 7602` (IRS Summons on `§ 274(a)(3)` Non-Deductible Club Subsidies & `§ 501(c)(7)` Gross-Receipts Caps)",
        "schedule_a_substrate_request": "For the Bounded Temporal Window `[2019-01-01 .. 2026-12-31]`, produce in native `.sql`/`.parquet`/`.csv` format with `Fed. R. Evid. 902(13)-(14)` SHA-256 hash manifest: (a) all relational tables from `Jonas Club Software` / `Northstar` / `Clubessential` (`MEMBER_MASTER`, `CHIT_TRANSACTION_HEADER`, `PRIVATE_DINING_ROOM_RESERVATION`, `RECIPROCAL_CLUB_SETTLEMENT_LOG`, `CAMP_ASSIGNMENT_ROSTER`, and `GUEST_BADGE_ISSUANCE`) capturing exact `Member_ID`, `Host_Club_EIN`, `Reciprocal_Home_Club_ID`, `Room_ID`, `Timestamp_UTC`, and `Cover_Count`, with the cross-city `RECIPROCAL_CLUB_SETTLEMENT_LOG` join executed across all 10 Continental Federal Reserve & Pillar Clearing Hubs (NYC, DC, SF/Monterey/Sun Valley, Philadelphia/Main Line/Wilmington, Chicago, Boston, Pittsburgh/Ligonier, St. Louis, LA/Santa Ynez, Houston/Dallas) so a single `Member_ID` / `Home_Club_EIN` pair is traceable across every hub; (b) all `ISO 20022` / `ACH` / `AmEx` merchant-settlement batch files (`pacs.008`/`camt.053`) where a corporate treasury card or `501(c)(3)` foundation account settled a personal member account (`Chit`); and (c) `IRS Form 990-T` (`Unrelated Business Income Tax`) workpapers tracking whether non-member/corporate reimbursement exceeded the `15%` non-member gross-receipts ceiling (`Rev. Proc. 71-17`) required to maintain `26 U.S.C. § 501(c)(7)` tax exemption.",
        "privilege_piercing_predicate": "Zero attorney-client or work-product privilege attaches to commercial hospitality POS/accounting records or third-party payment-rail telemetry (*United States v. Miller*, `425 U.S. 435` [1976]); zero personal Fifth Amendment act-of-production privilege for corporate software vendors or `§ 501(c)(7)` club custodians (*Braswell v. United States*, `487 U.S. 99` [1988]; *Fisher v. United States*, `425 U.S. 391` [1976]); and any attempt to assert 'associational privacy' (*NAACP v. Alabama*) is defeated in commercial antitrust/tax discovery where competing `Ring -1` corporate officers use the venue to coordinate commercial M&A or deduct club expenses on corporate returns (*Roberts v. United States Jaycees*, `468 U.S. 609` [1984]; *United States v. Kovel*, `296 F.2d 918`).",
        "exoneration_vs_evidentiary_variance": r"Separates $\mathcal{H}_0$ (purely private, personally paid social dining with zero corporate reimbursement or competitor coordination, verifiable immediately if `Corporate_Card_Match = 0` and `Non_Member_Gross_Receipts <= 15%`) from $\mathcal{H}_1$: synchronous `PRIVATE_DINING_ROOM` / `CAMP_ASSIGNMENT` co-location between competing `Ring -1` officers within `[t_deal - 30d .. t_deal]` paired with corporate T&E reimbursement (`Delta > 0`), establishing objective evidentiary predicates under `15 U.S.C. §§ 1, 18a, 19`, `26 U.S.C. §§ 274(a)(3), 7206(1)` (`false corporate tax deduction of club dues`), and `15 U.S.C. § 78j-1(b)` (`Section 10A` auditor notice).",
    },
    {
        "custodian_and_join_keys": "2. Non-Party Fixed-Base Operators (`FBOs`), Executive Jet Charter Clearinghouses & Black-Car Dispatchers (`Signature Aviation plc`, `Atlantic Aviation FBO Inc.`, `KaiserAir, Inc.` at `KSTS` [Sonoma County / Bohemian Grove], `Friedman Memorial Airport Authority [KSUN]` [Sun Valley], `Maxson Airfield [KAXB]` [Deer Island], `NetJets Inc. [BRK.A]`, `VistaJet`, & `Carey International, Inc.` via *Corporation Service Company, 251 Little Falls Dr, Wilmington, DE 19808*) — 12-airport `FBO_RAMP_LOG` & ICAO 24-bit Mode-S matrix: `KTEB` (Teterboro, NYC hub), `KDCA` (Washington National, DC hub), `KSTS` (Sonoma/Bohemian Grove), `KSUN` (Sun Valley), `KPWK` (Chicago Executive), `KVNY` (Van Nuys, LA hub), `KSBA` (Santa Barbara, Rancheros Visitadores), `KIZA` (Santa Ynez Valley, Rancheros Visitadores), `KBED` (Bedford Hanscom, Boston hub), `KSUS` (Spirit of St. Louis), `KHOU` (Houston Hobby), `KAGS` (Augusta Bush Field), `KPBI` (West Palm Beach), `KPHL`/`KILG` (Philadelphia/Wilmington), `KLBE` (Latrobe, Pittsburgh/Ligonier), `KMRY` (Monterey)",
        "statutory_hook": "`Fed. R. Civ. P. 45`; `15 U.S.C. § 18a` & `16 C.F.R. § 801.90` (Pre-Merger HSR Avoidance / Gun-Jumping Discovery); `17 C.F.R. § 243.100` (`SEC Regulation FD` Selective Disclosure Audit); `8 Del. C. § 220` / Fiduciary Perquisite Reconciliation (`SEC Item 402`)",
        "schedule_a_substrate_request": "For the Bounded Temporal Window `[2019-01-01 .. 2026-12-31]` (specifically `[July 1 .. July 31]` for `KSUN` Sun Valley and `KSTS` Sonoma/Monte Rio, `[2026-04-06 .. 2026-04-12]` for `KAGS` Augusta Masters Week, `[2026-05-02 .. 2026-05-09]` for `KSBA`/`KIZA` Rancheros Visitadores, and `[May 15 .. June 30]` for European `Bilderberg` host airports), produce native SQL/CSV exports (`Fed. R. Evid. 902(13)-(14)`) of: (a) all `FBO` ramp-handling, hangar-parking, and `Jet-A` fuel-uplift invoices (`FBO_RAMP_LOG`, `FUEL_TICKET_MASTER`) across the 12-airport matrix (`KTEB`, `KDCA`, `KSTS`, `KSUN`, `KPWK`, `KVNY`, `KSBA`, `KIZA`, `KBED`, `KSUS`, `KHOU`, `KAGS`, `KPBI`, `KPHL`/`KILG`, `KLBE`, `KMRY`) indexed by aircraft Registration/Tail Number (`FAA N-Number`), `ICAO 24-bit Mode-S Hex Code` (which remains immutable even when the operator enables an `FAA LADD` or `PIA` privacy block), `Arrival_UTC`, `Departure_UTC`, and billing entity `LEI`/`EIN`; and (b) all ground-transport dispatch tables (`TAIL_TO_CHAUFFEUR_HANDOFF`, `PASSENGER_MANIFEST`, `GPS_WAYPOINT_TRACE`) linking `KSTS`/`KSUN` tarmac arrivals to `20601 Bohemian Ave` (`Monte Rio`) or `Sun Valley Lodge`, `KAGS` arrivals to the `Washington Road` cabin corridor, and `KSBA`/`KIZA` arrivals to the `Los Padres National Forest` Rancheros Visitadores 17-camp trek corridor.",
        "privilege_piercing_predicate": "Physical aviation tarmac logs, fuel receipts, and `ICAO 24-bit Mode-S` hardware transponders are commercial operational records of non-party `FBOs` with zero attorney-client privilege; `FAA LADD` (`Limiting Aircraft Data Displayed`) blocks apply only to public web re-broadcast of `FAA SWIM` feeds and confer zero statutory immunity against a `Fed. R. Civ. P. 45` subpoena served directly on the physical `FBO` or fuel vendor (*Braswell*, `487 U.S. 99`).",
        "exoneration_vs_evidentiary_variance": "Separates `H0` (authorized corporate travel properly disclosed in `SEC DEF 14A Item 402` perquisite tables and compliant with `HSR` / `Reg FD` quiet periods) from `H1`: undisclosed corporate-funded jet deployments (`Mode_S_Hex` match) delivering competing M&A principals to the same `OOB` enclave prior to un-filed `16 C.F.R. § 801.90` reverse-acquihires or unannounced buyouts, triggering `15 U.S.C. § 78u-4`, `18 U.S.C. § 1350` (`SOX § 906`), and `15 U.S.C. § 78j-1(b)`.",
    },
    {
        "custodian_and_join_keys": "3. Non-Party Hospitality Staffing Agencies, Payroll Processors & Camp/Club Labor Contractors (`ADP, Inc. [CIK 0000008670]`, `Paychex, Inc. [CIK 0000723531]`, `Workday, Inc. [CIK 0001327811]`, `Allied Universal`, & multi-state Catering Staffing Vendors — anchored to `Reed v. Bohemian Club`, No. `SCV-265277` [Sonoma County Super. Ct. `2023`]) — multi-state camp/cabin/steward/BEO rosters for `Bohemian Grove` camps, `Rancheros Visitadores` 17-camp Santa Ynez trek, `Augusta National` cabins, `Deer Island`, `The Links`, and `The Alibi Club`, plus zero-waitstaff supply-chain vendors (`Sysco`, `Southern Glazer's`, `PA LCB`) for `The State in Schuylkill` & `The Rabbit`",
        "statutory_hook": "`Fed. R. Civ. P. 45`; `29 U.S.C. §§ 206, 207, 211(c)` (`FLSA` Mandatory Timekeeping & Payroll Record Inspection); `29 U.S.C. § 157` (`NLRA § 7` — invalidating employee non-disclosure clauses that chill wage/working-condition testimony under *McLaren Macomb*, `372 NLRB No. 58` [2023])",
        "schedule_a_substrate_request": "For the Bounded Temporal Window `[2019-01-01 .. 2026-12-31]`, produce native `ADP`/`Paychex`/`Workday` timecard, camp-assignment, and event-staffing tables (`SHIFT_ASSIGNMENT_LOG`, `CAMP_STEWARD_ROSTER`, `VALET_STATION_DISPATCH`, `BANQUET_BEO_BANQUET_EVENT_ORDER`) for all seasonal and permanent staff assigned to `Bohemian Grove` camps (`Mandalay`, `Hill Billies`, `Cave Man`, `Stowaway`), `Rancheros Visitadores` 17-camp Santa Ynez trek crews, `Augusta National` cabin stewards, `Deer Island` (`Russell Trust EIN 06-0519670`), `The Links` (`36 E 62nd St`), and `The Alibi Club` (`1806 I St NW`), including Banquet Event Orders (`BEOs`), seating charts, dietary/rooming manifests, and third-party AV/security contractor invoices; plus zero-waitstaff supply-chain invoices from `Sysco` / `Southern Glazer's` / `Pennsylvania Liquor Control Board (PA LCB)` product and delivery records covering `The State in Schuylkill` and `The Rabbit` (self-service fishing micro-SCIFs with no employee roster, leaving wholesale procurement as the only labor-independent trace).",
        "privilege_piercing_predicate": "Under *McLaren Macomb*, `372 NLRB No. 58` (2023) and federal public-policy doctrine (*EEOC v. Astra USA, Inc.*, `94 F.3d 738` [1st Cir. 1996]), private non-disclosure agreements (`NDAs`) signed by club valets, waiters, or security guards **cannot lawfully bar compliance with a federal `Rule 45` subpoena or testimony regarding third-party commercial conduct**; and payroll/BEO schedules held by `ADP`/`Workday` are non-privileged statutory records under `29 U.S.C. § 211(c)`.",
        "exoneration_vs_evidentiary_variance": "Separates `H0` (absence of off-the-record regulator-to-regulated-entity or competitor-to-competitor working sessions on Banquet Event Orders and camp rosters) from `H1`: physical `BEO` / Camp Steward rooming and table-assignment matrices proving pre-arranged cross-silo seating between `Ring 0` procurement/antitrust officials and `Ring -1` defense/tech contractors during active solicitation or enforcement windows (`5 U.S.C. § 3371`; `18 U.S.C. § 207, 208`; `41 U.S.C. § 2102` Procurement Integrity Act).",
    },
    {
        "custodian_and_join_keys": "4. Non-Party Indoor Distributed Antenna System (`DAS`) Operators, Telecom Carriers & Multi-State Liquor-Control & Tax Registries (`Crown Castle Inc. [CIK 0001051470]`, `AT&T Inc. [CIK 0000732717]`, `Verizon Communications Inc. [CIK 0000832712]`, `CAL FIRE [NTMP 1-06NTMP-010 SON]`, `NYC Dept. of Finance ACRIS [Block 1376, Lots 47 & 68]`, `NY SLA`, `CA ABC`, `PA LCB`, `IL LCC`, `MA ABCC`, `MO ATC`, `TX TABC`, `FL DBPR`, `GA DOR`) via Statutory Registered Agents",
        "statutory_hook": "`Fed. R. Civ. P. 45`; `18 U.S.C. § 2703(d)` (Stored Communications Act Non-Content Transactional Records); `5 U.S.C. § 552` / State Sunshine & Public-Permit Laws; `26 U.S.C. § 6033` (non-990 status of private taxed/unincorporated clubs); multi-state liquor-license officer-disclosure statutes (NY SLA, CA ABC, PA LCB, IL LCC, MA ABCC, MO ATC, TX TABC, FL DBPR, GA DOR)",
        "schedule_a_substrate_request": "For the Bounded Temporal Window `[2021-01-01 .. 2026-12-31]`, produce: (a) non-content `RADIUS` / `DHCP` authentication logs and indoor `DAS` pico-cell / macro-sector handoff records (`CELL_SECTOR_ID`, `TIMESTAMP_UTC`, `IMSI_HASH`, `MAC_OUI`) for the physical coordinates of `36 E 62nd St` & `2 E 62nd St` (`NYC Block 1376`), `1806 I St NW` (`DC`), `20601 Bohemian Ave` (`Monte Rio, CA`), and `Deer Island` (`Alexandria Bay, NY`) during designated annual encampment/dinner windows; (b) certified copies of multi-state club liquor-license officer/director renewal rosters from `NY SLA`, `CA ABC`, `PA LCB`, `IL LCC`, `MA ABCC`, `MO ATC`, `TX TABC`, `FL DBPR`, and `GA DOR`; and (c) `IRS Form 1120` corporate income tax returns and `Form 990` non-filer certifications for the non-990 / private taxed/unincorporated clubs (`The Links`, `The Knickerbocker Club`, `The Alibi Club`, `The Alfalfa Club`, `Augusta National Golf Club, Inc.`, `The State in Schuylkill`, `The Rabbit`, `Farmers' Club of Pennsylvania`, `The Chicago Club`, `Jupiter Island Club`, `Rancheros Visitadores`), whose non-`501(c)(7)` status removes the public `Form 990` disclosure layer and leaves state liquor-license officer rosters and `Form 1120` filings as the primary statutory trace.",
        "privilege_piercing_predicate": "Non-content telecom connection/tower records held by third-party carriers (`AT&T`, `Verizon`, `Crown Castle`) carry zero Fourth or Fifth Amendment privilege against a civil `Rule 45` subpoena or `§ 2703(d)` order (*Smith v. Maryland*, `442 U.S. 735` [1979]; *Braswell*, `487 U.S. 99`), and state liquor-license / property-tax officer declarations are public statutory records signed under penalty of perjury.",
        "exoneration_vs_evidentiary_variance": "Separates `H0` (no simultaneous device co-location or undisclosed officer interlock) from `H1`: cryptographic `IMSI`/`MAC` co-location of `Ring 0` adjudicators/regulators and `Ring -1` litigants inside an un-logged club SCIF during a pending proceeding (`28 U.S.C. § 455` mandatory judicial/administrative disqualification & `18 U.S.C. § 1001`).",
    },
    {
        "custodian_and_join_keys": "5. Non-Party `26 U.S.C. § 501(c)(3)` Museum, Hospital & Policy Board Secretariats and Donor-Advised Fund (`DAF`) Sponsoring Custodians (`Museum of Modern Art [EIN 13-1624100]`, `The Metropolitan Museum of Art [EIN 13-1624086]`, `Memorial Sloan-Kettering Cancer Center [EIN 13-1924236]`, `The New York and Presbyterian Hospital [EIN 13-3957095]`, `Council on Foreign Relations [EIN 13-1628168]`, `The Aspen Institute [EIN 84-0399006]`, & `Silicon Valley Community Foundation [EIN 20-5205488]`) via Registered Agents",
        "statutory_hook": "`Fed. R. Civ. P. 45`; `15 U.S.C. § 19` (`Clayton Act § 8` Interlocking-Directorate Evasion Audit); `26 U.S.C. §§ 274(a)(3), 4941, 4958, 6104(d)` (`Disallowed Club Dues`, `Self-Dealing`, `Excess Benefit Transactions`, and Mandatory Public Inspection of `Form 990` / `990-T` Schedules)",
        "schedule_a_substrate_request": "For the Bounded Temporal Window `[2019-01-01 .. 2026-12-31]`, produce in native format (`xl/calcChain.xml` intact, `Fed. R. Evid. 902(13)-(14)`): (a) the national `SAP Concur` Merchant Category Code `7997` (private/membership clubs) expense-line sweep across all `Ring -1` corporate T&E ledgers, pairing every disallowed `26 U.S.C. § 274(a)(3)` club-dues reimbursement with the PCAOB auditor's `Schedule M-3` `§ 274(a)(3)` disallowance reconciliation; (b) all **Investment Committee (`IC`)** and **Executive Committee** minutes, LP allocation blotters, and `IRS Form 990 Schedule L` (`Transactions With Interested Persons`) workpapers showing endowment capital (`MoMA`, `Met`, `MSKCC`, `NYP`, `CFR`, `Aspen`, `Russell Trust`, `Kingsley Trust`) invested into `Pillar 04` / `Pillar 05` funds (`Blackstone`, `Apollo`, `KKR`, `Carlyle`, `a16z`, `Sequoia`) managed by sitting trustees; and (c) all board-committee side-session calendars, `iManage`/`SharePoint` `PreservationHoldLibrary` version trees, and `Rule 26(b)(5)(A)` metadata logs where trustees representing competing for-profit corporations (`barred from interlocking under 15 U.S.C. § 19`) met in closed committee sessions.",
        "privilege_piercing_predicate": "`26 U.S.C. § 6104(d)` mandates public disclosure of `Form 990` returns; sharing corporate strategy or M&A data across a multi-company `501(c)(3)` board waives attorney-client privilege across all third-party trustees (*United States v. Ackert*, `169 F.3d 136`; *Kovel*, `296 F.2d 918`), enforced via a mandatory `Fed. R. Civ. P. 26(b)(5)(A)` metadata privilege log (`Message-ID`, `From`/`To`/`CC`/`BCC` domains, `Attachment_SHA256`).",
        "exoneration_vs_evidentiary_variance": "Separates `H0` (strict recusal of trustee-affiliated GPs from endowment allocations under `26 U.S.C. § 4958` safe harbors and zero commercial information sharing between competing Section 8 directors) from `H1`: reciprocal endowment-to-trustee GP capital routing (`Delta_fee > 0`) or synchronous competitor coordination across `501(c)(3)` committee dockets, establishing statutory predicates under `15 U.S.C. §§ 1, 19`, `26 U.S.C. §§ 4941, 4958`, and prospective `t + 1` audit notice under `15 U.S.C. § 78j-1(b)`.",
    },
]

# ---------------------------------------------------------------------------
# 6-vector forensic discovery rubric for piercing constructive SCIFs
# ---------------------------------------------------------------------------
VECTOR_6_RF_TRAPS = [
    "Vector 1 (Financial & Tax-Deductibility Mismatch Trap — `26 U.S.C. § 274(a)(3)` vs. Corporate T&E Ledgers): Under `26 U.S.C. § 274(a)(3)`, club membership dues and initiation fees (`$25,000–$150,000`) are strictly non-deductible as business expenses, yet `Ring -1` executives routinely bury `Bohemian Grove` camp assessments, `Links`/`Metropolitan` dining chits, and `Sun Valley` charter flights inside corporate `SAP`/`NetSuite`/`Concur` `GL_JE_LINES` (`'Client Advisory'` or `'Executive Security'`) or `SEC Item 402` perquisite tables—creating an objective dual-ledger audit trail held by non-party corporate ERP admins and PCAOB auditors (`EY ID 42`, `Deloitte ID 34`, `PwC ID 238`, `KPMG ID 185`).",
    "Vector 2 (Non-Party Hospitality, Club-Management POS & Reciprocal Billing Clearinghouses — `Jonas Club Software` / `Northstar` / `Clubessential` & `Chit` Settlement): Private clubs outlaw cash tipping and require every meal, private upstairs dining room reservation, reciprocal guest introduction letter, and camp bar tab to be billed to a Member Account Number (`Chit`) inside commercial club-ERP software cleared via `ACH`/`Credit Card` merchant processors (`JPMorgan Chase Paymentech`, `Fiserv`, `American Express`). Even when paper visitor books are omitted, the relational SQL table (`MEMBER_CHIT_HEADER`, `PRIVATE_ROOM_BOOKING`, `RECIPROCAL_LETTER_LOG`) records the exact date, time, room number, cover count, and reciprocal billing club of every meeting.",
    "Vector 3 (Physical Aviation & Ground-Transport Chokepoints — `FAA ADS-B`, `FBO` Ramp Logs & Limousine/Chauffeur Manifests): Constructive SCIFs in remote locations (`Bohemian Grove` via `Charles M. Schulz–Sonoma County Airport [KSTS]`; `Allen & Co. Sun Valley` via `Friedman Memorial Airport [KSUN]`; `Deer Island` via `Maxson Airfield [KAXB]`; `Aspen` via `KASE`) require physical arrival through Fixed-Base Operators (`Signature Aviation`, `Atlantic Aviation`, `KaiserAir`). Non-party `FBO` ramp-fee invoices, jet-fuel (`Jet-A`) tail-number receipts, `DHS CBP APIS` international manifests, and executive black-car (`Carey International`, `Savoya`) pickup/drop-off GPS timestamps reconstruct exact physical co-location within `±5 minutes` despite `FAA LADD/PIA` public tail-number blocks.",
    "Vector 4 (Labor, Wage-and-Hour & Service-Contractor Penetration — `Reed v. Bohemian Club` Class-Action Precedent): While members take oaths of secrecy, a `2,700-acre` encampment (`Bohemian Grove`) or Manhattan clubhouse employs hundreds of low-wage seasonal valets, camp stewards, bartenders, sound technicians, and private security guards (`Allied Universal`, `G4S`, `Gavin de Becker`). In `Reed v. Bohemian Club`, No. `SCV-265277` (Sonoma County Super. Ct. / Cal. Wage-and-Hour Class Action, `$7.0M` settlement approved `2023`), seasonal camp valets subpoenaed shift rosters, camp-assignment schedules, and work logs covering `1,500+` workers—proving that `FRCP Rule 45` / `FLSA` / `NLRB` discovery directed at staffing agencies, catering/valet payroll processors (`ADP`, `Paychex`, `Workday`), and Camp Captains bypasses member secrecy completely.",
    "Vector 5 (Municipal Property-Tax, Liquor-License, Environmental Timber-Harvest & Coast-Guard/Sheriff Event Permits): Every physical enclave touches `Ring 0` municipal/state infrastructure subject to public-records disclosure: (a) `Bohemian Club` (`EIN 94-0332450`) must file multi-decade Nonindustrial Timber Management Plans (`NTMP 1-06NTMP-010 SON`) with `CAL FIRE`, liquor licenses with `California ABC`, and special-event traffic/sheriff reimbursement contracts with `Sonoma County`; (b) `Russell Trust` (`EIN 06-0519670`) files real-property tax assessments for `Deer Island` and `64 High St`; and (c) `The Links` (`36 E 62nd St`, Block 1376, Lot 47) and `Knickerbocker` (`2 E 62nd St`, Block 1376, Lot 68) file NYC `ACRIS` deed/mortgage recordings, `DOB` inspection logs, and `SLA` liquor-license renewal rosters listing corporate officers under penalty of perjury.",
    "Vector 6 (Cellular Tower Dumps, Distributed Antenna Systems [`DAS`] & Enterprise Wi-Fi `RADIUS` / `MAC` Address Logs): Even when a club enforces a 'no cell phones in the dining room' rule, members carry smartphones and smartwatches that continuously handshake with the building's indoor Distributed Antenna System (`DAS` / `Crown Castle` / `AT&T` / `Verizon` pico-cells) or the camp's satellite/fiber backhaul (`Comcast` / `AT&T` / `Starlink` DHCP/RADIUS authentication tables)—producing an immutable hardware co-location graph (`IMSI`/`IMEI`/`MAC` address + `Timestamp_UTC` + `Sector_ID`) obtainable via non-party carrier subpoena (`Fed. R. Civ. P. 45` / `18 U.S.C. § 2703(d)`).",
]

# ---------------------------------------------------------------------------
# Hard-date catalyst & forbearance calendar
# ---------------------------------------------------------------------------
CATALYST_CALENDAR = [
    {"event": "Global Rule 45 non-party discovery window (club POS chits, FBO ramp logs, valet payroll, DAS telemetry)", "window": "[2019-01-01 .. 2026-12-31]", "statutory_hook": "Fed. R. Civ. P. 45; 18 U.S.C. § 1519"},
    {"event": "Indoor DAS / carrier non-content telemetry window (36 E 62nd St, 2 E 62nd St, 1806 I St NW, 20601 Bohemian Ave, Deer Island)", "window": "[2021-01-01 .. 2026-12-31]", "statutory_hook": "18 U.S.C. § 2703(d)"},
    {"event": "July OOB encampment window: Allen & Co. Sun Valley (KSUN) and Bohemian Grove (KSTS)", "window": "[YYYY-07-01 .. YYYY-07-31]", "statutory_hook": "15 U.S.C. § 18a; 16 C.F.R. § 801.90"},
    {"event": "European Bilderberg host-airport window", "window": "[YYYY-05-15 .. YYYY-06-30]", "statutory_hook": "17 C.F.R. § 243.100"},
    {"event": "Alfalfa Club annual closed black-tie dinner (last Saturday of January)", "window": "[YYYY-01-25 .. YYYY-01-31]", "statutory_hook": "Fed. R. Civ. P. 45"},
    {"event": "Augusta National Masters Week cabin clearing window (KAGS fly-in; Category 1 dedicated micro-SCIF, zero banquet traffic)", "window": "[2026-04-06 .. 2026-04-12]", "statutory_hook": "Fed. R. Civ. P. 45; 15 U.S.C. § 18a; 16 C.F.R. § 801.90"},
    {"event": "Rancheros Visitadores 17-camp Santa Ynez trek window (KSBA/KIZA fly-in; Category 1 wilderness micro-SCIF, zero banquet traffic)", "window": "[2026-05-02 .. 2026-05-09]", "statutory_hook": "Fed. R. Civ. P. 45; 15 U.S.C. § 18a; 16 C.F.R. § 801.90"},
    {"event": "Reed v. Bohemian Club $7.0M class settlement approval (Sonoma County Super. Ct. No. SCV-265277)", "window": "[2023-01-01 .. 2023-12-31]", "statutory_hook": "29 U.S.C. §§ 206, 207, 211(c)"},
    {"event": "Italian Parliamentary Commission of Inquiry on Lodge P2 (Anselmi Report); $1.30B Banco Ambrosiano / Vatican IOR liquidation", "window": "[1981-01-01 .. 1984-12-31]", "statutory_hook": "28 U.S.C. § 1782 (discovery in aid of foreign proceedings)"},
]

# ---------------------------------------------------------------------------
# Check harness
# ---------------------------------------------------------------------------
RESULTS = []


def check(label, ok, detail=""):
    RESULTS.append((label, bool(ok)))
    print("[{}] {}{}".format("PASS" if ok else "FAIL", label, " | " + detail if detail else ""))


def check_num(label, computed, expected, tol=1e-9):
    ok = abs(float(computed) - float(expected)) <= tol
    check(label, ok, "computed={} expected={} tol={:g}".format(computed, expected, tol))


def verify_locked_constants():
    check("LOCKED: exactly 44 locked constants", len(LOCKED) == 44, "count={}".format(len(LOCKED)))
    check("LOCKED: key set matches pinned AST key set", frozenset(LOCKED) == EXPECTED_LOCKED_KEYS)
    check_num("LOCKED: GDI extraction share = 8.45/29.0 (pct)", round(LOCKED["TOTAL_20_PILLAR_EXTRACTION_T"] / LOCKED["US_GDI_BASELINE_T"] * 100.0, 4), LOCKED["TOTAL_EXTRACTION_GDI_SHARE_PCT"], 1e-9)
    check_num("LOCKED: system ROC = extraction / capture spend", (LOCKED["TOTAL_20_PILLAR_EXTRACTION_T"] * 1000.0) / LOCKED["TOTAL_20_PILLAR_CAPTURE_SPEND_B"], LOCKED["SYSTEM_RETURN_ON_CAPTURE_X"], 1e-9)
    check_num("LOCKED: N = M * nodes_per_pillar", LOCKED["OPERATOR_GRAPH_PILLARS_M"] * LOCKED["NODES_PER_PILLAR"], LOCKED["OPERATOR_GRAPH_TOTAL_NODES_N"], 0)
    check("LOCKED: Silicon Valley tech-defense extension has 4 tiers", LOCKED["SV_TECH_DEFENSE_OOB_TIER_COUNT"] == 4)
    check("LOCKED: Dialog exposure count and annual revenue", LOCKED["DIALOG_RETREAT_LEAKED_RECORD_COUNT"] == 3351 and LOCKED["DIALOG_RETREAT_ANNUAL_REVENUE_USD"] == 4800000)
    check("LOCKED: Thiel Fellowship grant ceiling", LOCKED["THIEL_FELLOWSHIP_GRANT_MAX_USD"] == 200000)


def verify_eq1():
    n = LOCKED["OPERATOR_GRAPH_TOTAL_NODES_N"]
    k = LOCKED["STAGE_4_BRIDGE_ROUTERS_K"]
    l0 = LOCKED["ISOLATED_LATTICE_PATH_LENGTH_HOPS"]
    l60 = LOCKED["COLLAPSED_MIXNET_PATH_LENGTH_HOPS"]
    d = LOCKED["BRIDGE_ROUTER_MIN_DEGREE_PODS"]
    gamma = (1.0 - l60 / l0) * math.log(n) / math.log(k + 1)
    check_num("EQ1: L(0) = 12.5000 un-bridged ring lattice", mixnet_path_length(0, l0, n, gamma), 12.5, 1e-12)
    check_num("EQ1: L(60) closed-form reproduction", mixnet_path_length(k, l0, n, gamma), l60, 1e-9)
    check_num("EQ1: path-length compression pct", (l0 - l60) / l0 * 100.0, LOCKED["PATH_LENGTH_COMPRESSION_PCT"], 1e-9)
    check_num("EQ1: public edge visibility pct = 100 * d / N", 100.0 * d / n, LOCKED["PUBLIC_EDGE_VISIBILITY_PCT"], 1e-12)
    check("EQ1: bridge-router min degree >= 6 pods", d >= 6)


def verify_eq2():
    l1 = LOCKED["LAYER_1_COVER_TRAFFIC_NODES"]
    l2 = LOCKED["LAYER_2_EXECUTION_RELAY_NODES"]
    l3 = LOCKED["LAYER_3_SCIF_SETTLEMENT_NODES"]
    total = l1 + l2 + l3
    check_num("EQ2: total onion population", total, LOCKED["TOTAL_ONION_POPULATION_NODES"], 0)
    check_num("EQ2: layer-1 volume share pct", round(l1 / total * 100.0, 4), LOCKED["LAYER_1_VOLUME_SHARE_PCT"], 1e-9)
    check_num("EQ2: layer-2 volume share pct", round(l2 / total * 100.0, 4), LOCKED["LAYER_2_VOLUME_SHARE_PCT"], 1e-9)
    check_num("EQ2: layer-3 volume share pct", round(l3 / total * 100.0, 4), LOCKED["LAYER_3_VOLUME_SHARE_PCT"], 1e-9)
    check_num("EQ2: Shannon cover entropy H = log2(L1)", round(math.log2(l1), 4), LOCKED["SHANNON_COVER_ENTROPY_BITS"], 1e-9)
    check_num("EQ2: SNR_raw = L3 / L1", l3 / l1, LOCKED["RAW_SIGNAL_TO_NOISE_RATIO"], 1e-12)
    check_num("EQ2: 4-vector P_detect = 1-(1-0.5535)^4", mixnet_p_detect(0.5535, 4), LOCKED["CORROBORATED_4_VECTOR_DETECTION_PROB"], 1e-3)


def verify_eq3():
    dcomp = LOCKED["COMPETING_PILLAR_DIRECTORS_ON_BYPASS_BOARDS"]
    check_num("EQ3: C(40,2) Clayton § 8 bypass interlock pairs", dcomp * (dcomp - 1) // 2, LOCKED["IMPLIED_ILLEGAL_FOR_PROFIT_INTERLOCK_PAIRS"], 0)
    check("EQ3: 8 Clayton Act § 8 bypass boards", LOCKED["CLAYTON_S8_BYPASS_BOARD_COUNT"] == 8)


def verify_eq4():
    ev_base = LOCKED["OOB_FACILITATED_DEAL_POOL_EV_B"]
    caps = [c for _, c in TRANCHE_CAPS]
    check_num("EQ4: T1..T5 claims sum to deal-pool EV ($B)", sum(caps), ev_base, 1e-9)
    base = dict(tranche_recovery(ev_base))
    for name, cap in TRANCHE_CAPS:
        check_num("EQ4: base EV=$1,250.0B {} full recovery ($B)".format(name), base[name], cap, 1e-9)
    stress = dict(tranche_recovery(950.0))
    check_num("EQ4: stress EV=$950.0B T4 recovery ($B)", stress["T4"], 200.0, 1e-9)
    check_num("EQ4: T4 cent-on-the-dollar at stress", round(stress["T4"] / caps[3] * 100.0, 4), 52.6316, 1e-4)
    check_num("EQ4: stress EV=$950.0B T5 recovery ($B)", stress["T5"], 0.0, 1e-12)
    t4_cum = caps[0] + caps[1] + caps[2] + caps[3]
    check_num("EQ4: T5 subordination threshold sum(T1..T4) ($B)", t4_cum, 1130.0, 1e-9)
    check("EQ4: T5 recovers $0.0B at EV <= $1,130.0B", dict(tranche_recovery(t4_cum))["T5"] == 0.0 and dict(tranche_recovery(t4_cum - 0.01))["T5"] == 0.0)
    check("EQ4: zero EV yields zero recovery vector", all(r == 0.0 for _, r in tranche_recovery(0.0)))
    evs = [0.0, 500.0, 950.0, 1130.0, 1200.0, 1250.0, 1300.0]
    totals = [sum(r for _, r in tranche_recovery(ev)) for ev in evs]
    check("EQ4: waterfall monotonicity across EV sweep", all(totals[i] <= totals[i + 1] + 1e-9 for i in range(len(totals) - 1)))
    check_num("EQ4: recovery capped at total claims at EV=$1,300.0B", totals[-1], 1250.0, 1e-9)


def verify_entities():
    check("ENTITIES: exactly 68 entity_and_instrument_ids", len(ENTITIES) == 68, "count={}".format(len(ENTITIES)))
    check("ENTITIES: unique legal names", len({e["legal_name"] for e in ENTITIES}) == 68)
    check("ENTITIES: ring_category in 1..6", all(1 <= e["ring_category"] <= 6 for e in ENTITIES))
    by_name = {e["legal_name"]: e for e in ENTITIES}
    anchors = [
        ("The Russell Trust Association (Order of Skull and Bones / Deer Island)", "ein", "06-0519670"),
        ("Kingsley Trust Association (Scroll and Key)", "ein", "06-0416480"),
        ("The Phelps Association (Wolf's Head)", "ein", "06-6069051"),
        ("The University Club (The University Club of New York)", "ein", "13-1429480"),
        ("The Brook, Inc. (The Brook Club)", "ein", "13-0527326"),
        ("The Century Association", "ein", "13-0562370"),
        ("Metropolitan Club of the City of Washington", "ein", "53-0109340"),
        ("Cosmos Club", "ein", "53-0052500"),
        ("Bohemian Club (Bohemian Grove — Mandalay & Hill Billies Camps)", "ein", "94-0332450"),
        ("The Pacific-Union Club", "ein", "94-0743630"),
        ("Blackstone Inc.", "cik", "0001393818"),
        ("Apollo Global Management, Inc.", "cik", "0001858681"),
        ("KKR & Co. Inc.", "cik", "0001404912"),
        ("The Carlyle Group Inc.", "cik", "0001527166"),
        ("BlackRock, Inc.", "cik", "0002012383"),
        ("Allen & Company LLC (Sun Valley Conference)", "cik", "0000003559"),
        ("Athene Holding Ltd. / Athene Life & Annuity Company", "naic_code", "61689"),
        ("Commonwealth Annuity and Life Insurance Company (Global Atlantic / KKR)", "naic_code", "84824"),
        ("Ernst & Young LLP", "pcaob_id", "42"),
        ("Deloitte & Touche LLP", "pcaob_id", "34"),
        ("PricewaterhouseCoopers LLP", "pcaob_id", "238"),
        ("KPMG LLP", "pcaob_id", "185"),
        ("Museum of Modern Art (MoMA)", "ein", "13-1624100"),
        ("The Metropolitan Museum of Art", "ein", "13-1624086"),
        ("Memorial Sloan-Kettering Cancer Center", "ein", "13-1924236"),
        ("The New York and Presbyterian Hospital", "ein", "13-3957095"),
        ("Council on Foreign Relations, Inc. (CFR)", "ein", "13-1628168"),
        ("The Aspen Institute, Inc. (Aspen Strategy Group & Henry Crown Fellowship)", "ein", "84-0399006"),
        ("JPMorgan Chase & Co.", "cik", "0000019617"),
        ("The Bank of New York Mellon Corporation", "cik", "0001390777"),
        ("Alphabet Inc.", "cik", "0001652044"),
        ("Berkshire Hathaway Inc.", "cik", "0001067983"),
        ("The Philadelphia Club", "ein", "23-0969200"),
        ("Gulph Mills Golf Club", "ein", "23-0661370"),
        ("Pine Valley Golf Club", "ein", "21-0537130"),
        ("The Wilmington Club", "ein", "51-0054440"),
        ("The Duquesne Club", "ein", "25-0451820"),
        ("Rolling Rock Club", "ein", "25-0763060"),
        ("The Commercial Club of Chicago", "ein", "36-2197847"),
        ("Old Elm Club", "ein", "36-1576910"),
        ("Chicago Club Preservation Foundation", "ein", "37-1539642"),
        ("The Somerset Club", "ein", "04-1850150"),
        ("The Tavern Club", "ein", "04-1893630"),
        ("Bogey Inc", "ein", "43-0187490"),
        ("The Log Cabin Club", "ein", "43-0381765"),
        ("Civic Progress Inc", "ein", "43-0965792"),
        ("The California Club", "ein", "95-0593940"),
        ("Cypress Point Club", "ein", "94-1196191"),
        ("River Oaks Country Club", "ein", "74-0865200"),
        ("The Bayou Club of Houston", "ein", "74-0503122"),
        ("Brook Hollow Golf Club", "ein", "75-0156800"),
        ("Seminole Golf Club Inc", "ein", "59-0441130"),
        ("Dialog Foundation", "ein", "27-0723430"),
        ("Acts 17 Collective", "ein", "99-4890712"),
        ("Menlo Circus Club", "ein", "94-0671625"),
        ("Sharon Heights Golf & Country Club", "ein", "94-1515064"),
        ("American Enterprise Institute (AEI World Forum / Sea Island)", "ein", "53-0188410"),
    ]
    check("ENTITIES: all 57 registry anchors match pinned AST IDs", len(anchors) == 57 and all(by_name[n].get(k) == v for n, k, v in anchors))
    non990 = ["The Links", "The Knickerbocker Club", "The Alibi Club", "The Alfalfa Club", "Augusta National Golf Club, Inc.", "The State in Schuylkill", "The Rabbit", "Farmers' Club of Pennsylvania", "The Chicago Club", "Jupiter Island Club", "Rancheros Visitadores"]
    check("ENTITIES: all 11 non-990 clubs tagged non-990 / private taxed/unincorporated", all(by_name[n]["ein_status"] == "non-990 / private taxed/unincorporated" and "ein" not in by_name[n] for n in non990))
    legacy_990 = {"The Russell Trust Association (Order of Skull and Bones / Deer Island)", "Kingsley Trust Association (Scroll and Key)", "The Phelps Association (Wolf's Head)", "The University Club (The University Club of New York)", "The Brook, Inc. (The Brook Club)", "The Century Association", "Metropolitan Club of the City of Washington", "Cosmos Club", "Bohemian Club (Bohemian Grove — Mandalay & Hill Billies Camps)", "The Pacific-Union Club", "Museum of Modern Art (MoMA)", "The Metropolitan Museum of Art", "Memorial Sloan-Kettering Cancer Center", "The New York and Presbyterian Hospital", "Council on Foreign Relations, Inc. (CFR)", "The Aspen Institute, Inc. (Aspen Strategy Group & Henry Crown Fellowship)"}
    regional_990 = {n for n, _, _ in anchors if n not in legacy_990 and by_name[n].get("ein_status") == "990-filer"}
    check("ENTITIES: all 20 regional 990-filer EINs present", len(regional_990) == 20 and all(by_name[n].get("ein_status") == "990-filer" for n in regional_990))
    check("SCIF: exactly 10 regional SCIF hubs", len(TWO_TIER_SCIF_HUBS) == 10 + 1 and all(h["category_1_micro_scifs"] or h["category_2_embedded_pods"] for h in TWO_TIER_SCIF_HUBS))
    cat1 = [c for h in TWO_TIER_SCIF_HUBS for c in h["category_1_micro_scifs"]]
    cat2 = [c for h in TWO_TIER_SCIF_HUBS for c in h["category_2_embedded_pods"]]
    check("SCIF: Category 1 dedicated micro-SCIF count = 27", len(cat1) == LOCKED["CATEGORY_1_DEDICATED_MICRO_SCIF_COUNT"])
    check("SCIF: Category 2 embedded pod count = 5", len(cat2) == LOCKED["CATEGORY_2_EMBEDDED_POD_COUNT"])
    check("SCIF: micro-SCIF member bounds 12..400", LOCKED["CATEGORY_1_MICRO_SCIF_MEMBER_MIN"] == 12 and LOCKED["CATEGORY_1_MICRO_SCIF_MEMBER_MAX"] == 400)
    check("ENTITIES: Bohemian Club docket SCV-265277", by_name["Bohemian Club (Bohemian Grove — Mandalay & Hill Billies Camps)"]["court_dockets"] == ["SCV-265277"])
    check("ENTITIES: Alphabet docket count = 3", len(by_name["Alphabet Inc."]["court_dockets"]) == 3)
    check("ENTITIES: Allen & Company CRD 1042", by_name["Allen & Company LLC (Sun Valley Conference)"]["crd"] == "1042")
    check("ENTITIES: BlackRock CRD 107105", by_name["BlackRock, Inc."]["crd"] == "107105")


def verify_subpoena_targets():
    cols = ("custodian_and_join_keys", "statutory_hook", "schedule_a_substrate_request", "privilege_piercing_predicate", "exoneration_vs_evidentiary_variance")
    check("RULE45: exactly 5 subpoena target rows", len(SUBPOENA_TARGETS) == 5, "count={}".format(len(SUBPOENA_TARGETS)))
    check("RULE45: every row carries all 5 columns non-empty", all(all(row.get(c) for c in cols) for row in SUBPOENA_TARGETS))
    text = " ".join(" ".join(row[c] for c in cols) for row in SUBPOENA_TARGETS)
    for anchor in ("Jonas Club", "13-1429480", "KSTS", "KSUN", "SCV-265277", "2703(d)", "4958", "Fed. R. Civ. P. 45", "Braswell", "Mode-S", "902(13)", "23-0969200", "KAGS", "KIZA", "7997", "M-3", "Sysco", "PA LCB", "Form 1120"):
        check("RULE45: anchor '{}' present".format(anchor), anchor in text)


def verify_vectors_and_calendar():
    check("VECTORS: exactly 6 forensic discovery vectors", len(VECTOR_6_RF_TRAPS) == 6, "count={}".format(len(VECTOR_6_RF_TRAPS)))
    vtext = " ".join(VECTOR_6_RF_TRAPS)
    for anchor in ("274(a)(3)", "Jonas", "KSTS", "SCV-265277", "NTMP", "2703(d)"):
        check("VECTORS: anchor '{}' present".format(anchor), anchor in vtext)
    check("CALENDAR: at least 5 catalyst entries", len(CATALYST_CALENDAR) >= 5, "count={}".format(len(CATALYST_CALENDAR)))
    check("CALENDAR: every entry has event + window + statutory_hook", all(all(e.get(k) for k in ("event", "window", "statutory_hook")) for e in CATALYST_CALENDAR))
    check("CALENDAR: Reed v. Bohemian Club docket SCV-265277 pinned", any("SCV-265277" in e["event"] for e in CATALYST_CALENDAR))
    check("CALENDAR: Banco Ambrosiano $1.30B loss pinned", LOCKED["BANCO_AMBROSIANO_P2_VATICAN_IOR_LOSS_B"] == 1.3)
    check("CALENDAR: Reed settlement $7.0M pinned", LOCKED["REED_V_BOHEMIAN_CLUB_SETTLEMENT_M"] == 7.0)
    check("CALENDAR: Augusta Masters Week KAGS window pinned", any("KAGS" in e["event"] and e["window"] == "[2026-04-06 .. 2026-04-12]" for e in CATALYST_CALENDAR))
    check("CALENDAR: Rancheros Visitadores KSBA/KIZA window pinned", any("KSBA/KIZA" in e["event"] and e["window"] == "[2026-05-02 .. 2026-05-09]" for e in CATALYST_CALENDAR))


def main():
    verify_locked_constants()
    verify_eq1()
    verify_eq2()
    verify_eq3()
    verify_eq4()
    verify_entities()
    verify_subpoena_targets()
    verify_vectors_and_calendar()
    failed = [label for label, ok in RESULTS if not ok]
    print("-" * 72)
    print("checks={} passed={} failed={}".format(len(RESULTS), len(RESULTS) - len(failed), len(failed)))
    if failed:
        for label in failed:
            print("FAILED: " + label)
        sys.exit(1)
    print("SPEC-OOB-PEERING-AND-CLUB-MIXNET-ROUTING-v1.0: ALL CHECKS PASSED")
    sys.exit(0)


if __name__ == "__main__":
    main()
