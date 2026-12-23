// Reviewed synthetic metadata pinned for DEV08_04_R1_20261221_64ebb290 only.
import {loadSnapshot} from "./snapshot.js";
const trust={
  "sha256": "8141ee5d10bc0f70d3dabe9a33bd3fa8e30e65b0eb77bb1d2da6ab695bc6fadf",
  "manifestHash": "9afdb5b15a60876f684f51c9f26885db175bf68eca974bc936b1855d4c315f78",
  "windows": {
    "release": {
      "source_table": "SYNTHETIC releases",
      "dataset": "SYNTHETIC supply",
      "partial_year": 2026,
      "cutoff_inclusive": "2026-11-30"
    },
    "genre_share": {
      "source_tables": [
        "SYNTHETIC genre membership"
      ],
      "dataset": "SYNTHETIC supply",
      "cutoff_inclusive": "2026-11-30",
      "partial_year": 2026,
      "denominator": "SYNTHETIC identified genre base",
      "share_rule": "SYNTHETIC one over k distribution"
    },
    "price_and_feature_and_choice": {
      "source_table": "SYNTHETIC sample",
      "dataset": "SYNTHETIC price sample",
      "observed_on": "2026-12-01",
      "sample_count": 12,
      "known_price_count": 9,
      "positive_price_count": 7,
      "zero_price_count": 2,
      "unknown_price_count": 3
    },
    "dlc_cost": {
      "source_table": "SYNTHETIC paths",
      "dataset": "SYNTHETIC DLC",
      "observed_on": "2026-12-02",
      "region": "KR",
      "currency": "KRW",
      "sample_count": 3,
      "cycle": "1회",
      "scope": "SYNTHETIC optional examples"
    },
    "language_trend": {
      "source_url": "SYNTHETIC not a URL",
      "range": "SYNTHETIC decade",
      "dataset": "SYNTHETIC language population",
      "observed_on": "2026-12-02"
    },
    "reviews": {
      "source_tables": [
        "SYNTHETIC reviews"
      ],
      "scope": "SYNTHETIC review scope",
      "sample_count": 6,
      "plotted_count": 5,
      "zero_count": 1
    },
    "choice": {
      "budget_krw": 20000,
      "review_filter_applied": false,
      "kr55_a20_common_app_ids": 0
    }
  }
};
export const loadHandoff=signal=>loadSnapshot(2,trust,signal);
