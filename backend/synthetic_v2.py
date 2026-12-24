"""Generate only the approved synthetic v2 profile; never reads team inputs."""
from __future__ import annotations

from pathlib import Path
import argparse
import json
from uuid import uuid4

from .schema_validator import SYNTHETIC_DATE, YEARS
from .schema_v2 import FEATURES, STEP_KEYS, validate_synthetic_v2
from .snapshot import write_synthetic_snapshot

def synthetic_v2_payload() -> dict:
    releases = [{"release_year": year, "candidate_count": 12 + 3*i,
                 "partial_year": year == 2026} for i,year in enumerate(YEARS)]
    genres = []
    for year in YEARS:
        weights = (5, 3, 0) if year % 2 else (4, 3, 1)
        for name, count in zip(("Alpha", "Beta", "Gamma"), weights):
            genres.append({"release_year": year, "genre": "SYNTHETIC " + name, "base": 8,
                           "app_count": count, "weighted_share": count/8,
                           "partial_year": year == 2026})
    bins = [{"bin_id": i+1, "bin_label_10000_krw": f"{i}-{i+1}",
             "lower_krw_inclusive": i*10000, "upper_krw_exclusive": (i+1)*10000,
             "game_count": count} for i,count in enumerate((3,1,0,1,1,1,0))]
    dlc = []
    for i,(base,extra) in enumerate(((0,7300),(17300,2100),(27100,6300)),1):
        dlc.append({"route_id": f"SYNTHETIC ROUTE {i}", "app_id": str(9000000100+i),
                    "game_name": f"SYNTHETIC Game {i}", "product_id": str(9000000200+i),
                    "dlc_name": f"SYNTHETIC Expansion {i}", "base_krw": base,
                    "additional_krw": extra, "first_krw": base+extra,
                    "cycle": "1회", "recurring": False, "condition": "SYNTHETIC optional example",
                    "evidence_id": f"SYNTHETIC EVIDENCE {i}", "observed_at": "2026-12-02",
                    "region": "KR", "currency": "KRW"})
    features = [{"feature": feature, "supported_count": yes, "unsupported_count": no,
                 "unknown_count": unknown, "sample_count": 12}
                for feature,yes,no,unknown in (("korean_interface",7,3,2),
                    ("korean_subtitles",6,4,2),("korean_audio",3,5,4))]
    language = []
    for i,year in enumerate(YEARS):
        n = 16+2*i
        yes = 3+i
        language.append({"release_year": year, "eligible_app_count": n+2, "language_known_count": n,
                         "korean_supported_count": yes, "language_unknown_count": 2,
                         "korean_support_rate": yes/n, "partial_year": year == 2026})
    reviews = []
    for i,(positive,negative) in enumerate(((0,4),(3,2),(0,0),(7,1),(2,5),(1,1)),1):
        total = positive+negative
        order = sum(r["plotted"] for r in reviews)+1 if total else None
        reviews.append({"app_id": str(9000000300+i), "game_name": f"SYNTHETIC Review {i}",
                        "total_reviews": total,"positive_reviews": positive,"negative_reviews":negative,
                        "positive_rate": positive/total if total else None,
                        "observed_at_kst": "2026-12-03T10:00:00+09:00",
                        "review_scope": "SYNTHETIC review scope", "plotted": bool(total), "chart_order": order})
    funnel = [{"step": i, "step_key": key, "input_count": n, "selected_count": selected,
               "excluded_known_count": excluded, "unknown_count": missing}
              for i,(key,n,selected,excluded,missing) in enumerate(
                  zip(STEP_KEYS,(12,12,6),(12,6,4),(0,3,1),(0,3,1)),1)]
    helper = [{"combination_id": key, "budget_enabled": budget, "korean_menu_enabled": menu,
               "budget_krw": 20000 if budget else None, "sample_count": 12,
               "selected_count": selected, "excluded_known_count": excluded, "unknown_count": missing}
              for key,budget,menu,selected,excluded,missing in (
                  ("00",False,False,12,0,0),("10",True,False,6,3,3),
                  ("01",False,True,7,3,2),("11",True,True,4,4,4))]
    return {
        "schema_version": 2, "project": "PENTAGON", "scope": "synthetic_dev",
        "generated_on_kst": SYNTHETIC_DATE, "contract_status": "REVIEW_REQUIRED", "publication_approved": False,
        "web_source": {"name": "synthetic fixture", "sha256": None},
        "source_versions": {"integrated_zip_sha256": None, "analytics_zip_sha256": None,
                            "analytics_schema_version": None, "analytics_chart_json_sha256": None,
                            "web_source_role": "synthetic fixture only"},
        "source_windows": {
            "release": {"source_table":"SYNTHETIC releases", "dataset":"SYNTHETIC supply", "partial_year":2026, "cutoff_inclusive":"2026-11-30"},
            "genre_share": {"source_tables":["SYNTHETIC genre membership"],"dataset":"SYNTHETIC supply",
                            "cutoff_inclusive":"2026-11-30","partial_year":2026,
                            "denominator":"SYNTHETIC identified genre base", "share_rule":"SYNTHETIC one over k distribution"},
            "price_and_feature_and_choice": {"source_table":"SYNTHETIC sample", "dataset":"SYNTHETIC price sample",
                "observed_on":"2026-12-01","sample_count":12,"known_price_count":9,"positive_price_count":7,"zero_price_count":2,"unknown_price_count":3},
            "dlc_cost":{"source_table":"SYNTHETIC paths","dataset":"SYNTHETIC DLC","observed_on":"2026-12-02",
                        "region":"KR","currency":"KRW","sample_count":3,"cycle":"1회","scope":"SYNTHETIC optional examples"},
            "language_trend":{"source_url":"SYNTHETIC not a URL","range":"SYNTHETIC decade",
                              "dataset":"SYNTHETIC language population","observed_on":"2026-12-02"},
            "reviews":{"source_tables":["SYNTHETIC reviews"],"scope":"SYNTHETIC review scope",
                       "sample_count":6,"plotted_count":5,"zero_count":1},
            "choice":{"budget_krw":20000,"review_filter_applied":False,"kr55_a20_common_app_ids":0},
        },
        "charts": {"release_candidates":releases,"genre_share_by_year":genres,
                   "price_distribution":bins,"dlc_cost_comparison":dlc,"korean_support_by_feature":features,
                   "korean_support_by_year":language,"review_comparison":reviews,"choice_funnel":funnel,
                   "choice_filter_combinations":helper},
    }

def synthetic_v2_bytes() -> bytes:
    obj = synthetic_v2_payload()
    validate_synthetic_v2(obj)
    return (json.dumps(obj, ensure_ascii=False, allow_nan=False, indent=2)+"\n").encode("utf-8")

def main() -> None:
    parser = argparse.ArgumentParser(description="Generate local synthetic v2 only")
    parser.add_argument("--run-id", default=f"DEV08_04_R1_{SYNTHETIC_DATE.replace('-', '')}_{uuid4().hex[:8]}")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[2] / "reference_packages" / "validation" / "DEV07_08_20261221" / "be-output"
    print(json.dumps(write_synthetic_snapshot(synthetic_v2_bytes(), root, args.run_id, expected_schema_version=2),
                     ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
