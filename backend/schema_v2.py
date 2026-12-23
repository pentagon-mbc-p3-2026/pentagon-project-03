"""Approved G1 synthetic v2 profile, not a team-data validator."""
from __future__ import annotations

import math
import re
from datetime import datetime, timedelta
from typing import Any

from .schema_validator import (
    SYNTHETIC_DATE, YEARS, _keys, _int, _bool, _date, _text, _fail,
    _rate, _unique, _release, validate_review_metrics,
)

DATASETS = {
    "release_candidates", "genre_share_by_year", "price_distribution",
    "dlc_cost_comparison", "korean_support_by_feature", "korean_support_by_year",
    "review_comparison", "choice_funnel", "choice_filter_combinations",
}
FEATURES = {"korean_interface", "korean_subtitles", "korean_audio"}
COMBOS = {"00": (False, False), "10": (True, False),
          "01": (False, True), "11": (True, True)}
STEP_KEYS = ("all_kr55_games", "price_lte_20000_krw", "korean_interface_supported")
SOURCE_KEYS = {"release", "price_and_feature_and_choice", "language_trend",
               "reviews", "choice", "genre_share", "dlc_cost"}
SOURCE_VERSION_KEYS = {"integrated_zip_sha256", "analytics_zip_sha256",
                       "analytics_schema_version", "analytics_chart_json_sha256",
                       "web_source_role"}


def _synthetic_text(value: object, where: str) -> str:
    value = _text(value, where)
    if not value.startswith("SYNTHETIC "):
        _fail(where, "synthetic source/label required")
    return value


def _synthetic_sources(value: object, where: str) -> None:
    if type(value) is not list or not value:
        _fail(where, "nonempty source list required")
    for label in value:
        _synthetic_text(label, where)


def _nonempty_rows(value: object, keys: set[str], where: str) -> list[dict]:
    if type(value) is not list or not value:
        _fail(where, "nonempty array required")
    return [_keys(r, keys, where) for r in value]


def _count_fields(row: dict, fields: tuple[str, ...], where: str) -> tuple[int, ...]:
    return tuple(_int(row[k], f"{where}.{k}") for k in fields)


def _decimal_id(value: object, where: str) -> str:
    if type(value) is not str or re.fullmatch(r"[1-9][0-9]*", value) is None:
        _fail(where, "positive decimal string required")
    return value


def _synthetic_day(value: object, where: str) -> str:
    if _date(value, where) > _date(SYNTHETIC_DATE, "fixture date"):
        _fail(where, "source date later than fixture")
    return value


def _partial(row: dict, where: str) -> int:
    year = _int(row["release_year"], where)
    if year not in YEARS or _bool(row["partial_year"], where) != (year == 2026):
        _fail(where, "year/partial flag mismatch")
    return year


def _partition(r: dict, where: str, denominator: str) -> tuple[int, int, int, int]:
    total, selected, excluded, unknown = _count_fields(
        r, (denominator, "selected_count", "excluded_known_count", "unknown_count"), where)
    if total != selected + excluded + unknown:
        _fail(where, "partition mismatch")
    return total, selected, excluded, unknown


def validate_synthetic_v2(data: object) -> None:
    """Validate real-shaped fields using exclusively local synthetic provenance."""
    obj = _keys(data, {"schema_version", "project", "scope", "generated_on_kst",
                       "charts", "web_source", "source_windows", "source_versions",
                       "contract_status", "publication_approved"}, "v2 envelope")
    if (type(obj["schema_version"]) is not int or obj["schema_version"] != 2
            or obj["project"] != "PENTAGON" or obj["scope"] != "synthetic_dev"
            or obj["generated_on_kst"] != SYNTHETIC_DATE
            or obj["contract_status"] != "REVIEW_REQUIRED"
            or obj["publication_approved"] is not False):
        _fail("v2 envelope", "unsupported or unapproved synthetic profile")
    web = _keys(obj["web_source"], {"name", "sha256"}, "web_source")
    if web != {"name": "synthetic fixture", "sha256": None}:
        _fail("web_source", "synthetic provenance required")
    lineage = _keys(obj["source_versions"], SOURCE_VERSION_KEYS, "source_versions")
    if any(lineage[k] is not None for k in SOURCE_VERSION_KEYS - {"web_source_role"}) or lineage["web_source_role"] != "synthetic fixture only":
        _fail("source_versions", "source lineage must be synthetic/null")
    sw = _keys(obj["source_windows"], SOURCE_KEYS, "source_windows")
    rel = _keys(sw["release"], {"source_table", "dataset", "partial_year", "cutoff_inclusive"}, "release")
    for k in ("source_table", "dataset"):
        _synthetic_text(rel[k], "release." + k)
    if _int(rel["partial_year"], "release.partial_year") != 2026 or _date(_synthetic_day(rel["cutoff_inclusive"], "release.cutoff"), "cutoff").year != 2026:
        _fail("release", "cutoff mismatch")
    g = _keys(sw["genre_share"], {"source_tables", "dataset", "cutoff_inclusive", "partial_year", "denominator", "share_rule"}, "genre")
    _synthetic_sources(g["source_tables"], "genre.source_tables")
    for k in ("dataset", "denominator", "share_rule"):
        _synthetic_text(g[k], "genre." + k)
    if g["dataset"] != rel["dataset"] or g["cutoff_inclusive"] != rel["cutoff_inclusive"] or _int(g["partial_year"], "genre.partial_year") != 2026:
        _fail("genre", "release window mismatch")
    p = _keys(sw["price_and_feature_and_choice"], {"source_table", "dataset", "observed_on", "sample_count", "known_price_count", "positive_price_count", "zero_price_count", "unknown_price_count"}, "price")
    for k in ("source_table", "dataset"):
        _synthetic_text(p[k], "price." + k)
    _synthetic_day(p["observed_on"], "price.observed_on")
    sample, known, positive, zero, unknown = _count_fields(p, ("sample_count", "known_price_count", "positive_price_count", "zero_price_count", "unknown_price_count"), "price")
    if sample < 1 or known != positive + zero or sample != known + unknown:
        _fail("price", "population mismatch")
    d = _keys(sw["dlc_cost"], {"source_table", "dataset", "observed_on", "region", "currency", "sample_count", "cycle", "scope"}, "dlc")
    for k in ("source_table", "dataset", "scope"):
        _synthetic_text(d[k], "dlc." + k)
    _synthetic_day(d["observed_on"], "dlc.observed_on")
    if (d["region"], d["currency"], d["cycle"]) != ("KR", "KRW", "1회"):
        _fail("dlc", "KR/KRW one-off required")
    dlc_sample = _int(d["sample_count"], "dlc.sample_count", 1)
    hf = _keys(sw["language_trend"], {"source_url", "range", "dataset", "observed_on"}, "language")
    for k in ("source_url", "range", "dataset"):
        _synthetic_text(hf[k], "language." + k)
    if hf["dataset"] == rel["dataset"]:
        _fail("language", "separate population required")
    _synthetic_day(hf["observed_on"], "language.observed_on")
    rv = _keys(sw["reviews"], {"source_tables", "scope", "sample_count", "plotted_count", "zero_count"}, "reviews")
    _synthetic_sources(rv["source_tables"], "reviews.source_tables")
    _synthetic_text(rv["scope"], "reviews.scope")
    review_n, plot_n, zero_n = _count_fields(rv, ("sample_count", "plotted_count", "zero_count"), "reviews")
    if review_n < 1 or review_n != plot_n + zero_n:
        _fail("reviews", "sample mismatch")
    choice = _keys(sw["choice"], {"budget_krw", "review_filter_applied", "kr55_a20_common_app_ids"}, "choice")
    if (_int(choice["budget_krw"], "choice.budget") != 20000
            or _bool(choice["review_filter_applied"], "choice.review_filter")
            or _int(choice["kr55_a20_common_app_ids"], "choice.common_ids") != 0):
        _fail("choice", "fixed budget/no review join required")

    c = _keys(obj["charts"], DATASETS, "charts")
    releases = _release(c["release_candidates"], "release_year", 2026, "release_candidates")
    by_year = {r["release_year"]: r["candidate_count"] for r in releases}
    genres = _nonempty_rows(c["genre_share_by_year"], {"release_year", "genre", "base", "app_count", "weighted_share", "partial_year"}, "genre")
    grouped: dict[int, list[dict]] = {}
    for row in genres:
        year = _partial(row, "genre")
        _synthetic_text(row["genre"], "genre.name")
        base = _int(row["base"], "genre.base", 1)
        count = _int(row["app_count"], "genre.app_count")
        share = row["weighted_share"]
        if base > by_year[year] or count > base or type(share) not in (int, float) or not 0 <= share <= 1:
            _fail("genre", "base/count/share bounds")
        if share > count / base + 1e-8 or (count == 0 and share != 0) or (count > 0 and share <= 0):
            _fail("genre", "share inconsistent with memberships")
        grouped.setdefault(year, []).append(row)
    _unique([(r["release_year"], r["genre"]) for r in genres], "genre")
    if set(grouped) != {y for y, n in by_year.items() if n > 0}:
        _fail("genre", "year coverage mismatch")
    series = None
    for rows in grouped.values():
        names = {r["genre"] for r in rows}
        if series is not None and names != series:
            _fail("genre", "genre series mismatch")
        series = names
        if len({r["base"] for r in rows}) != 1 or sum(r["app_count"] for r in rows) < rows[0]["base"]:
            _fail("genre", "base/membership mismatch")
        if not math.isclose(sum(r["weighted_share"] for r in rows), 1.0, rel_tol=0, abs_tol=len(rows)*5e-9+1e-12):
            _fail("genre", "weighted shares do not sum to one")

    bins = _nonempty_rows(c["price_distribution"], {"bin_id", "bin_label_10000_krw", "lower_krw_inclusive", "upper_krw_exclusive", "game_count"}, "bins")
    upper = count = 0
    for i, row in enumerate(bins, 1):
        bid, low, high, n = _count_fields(row, ("bin_id", "lower_krw_inclusive", "upper_krw_exclusive", "game_count"), "bin")
        _text(row["bin_label_10000_krw"], "bin.label")
        if bid != i or low != upper or high - low != 10000:
            _fail("bins", "order/interval mismatch")
        upper, count = high, count+n
    if count != positive:
        _fail("bins", "positive price count mismatch")

    dlc = _nonempty_rows(c["dlc_cost_comparison"], {"route_id", "app_id", "game_name", "product_id", "dlc_name", "base_krw", "additional_krw", "first_krw", "cycle", "recurring", "condition", "evidence_id", "observed_at", "region", "currency"}, "dlc")
    if len(dlc) != dlc_sample:
        _fail("dlc", "sample mismatch")
    for row in dlc:
        for k in ("route_id", "game_name", "dlc_name", "condition", "evidence_id"):
            _synthetic_text(row[k], "dlc." + k)
        app, product = (_decimal_id(row[k], "dlc." + k) for k in ("app_id", "product_id"))
        if app == product:
            _fail("dlc", "base and product IDs must differ")
        base, add, first = _count_fields(row, ("base_krw", "additional_krw", "first_krw"), "dlc")
        if first != base+add or _bool(row["recurring"], "dlc.recurring") or (row["region"], row["currency"], row["cycle"], row["observed_at"]) != (d["region"], d["currency"], d["cycle"], d["observed_on"]):
            _fail("dlc", "cost/region/cycle/observation mismatch")
    _unique([r["route_id"] for r in dlc], "dlc.route_id")

    features = _nonempty_rows(c["korean_support_by_feature"], {"feature", "supported_count", "unsupported_count", "unknown_count", "sample_count"}, "features")
    for row in features:
        yes, no, missing, n = _count_fields(row, ("supported_count", "unsupported_count", "unknown_count", "sample_count"), "feature")
        if type(row["feature"]) is not str or n != sample or yes+no+missing != n:
            _fail("feature", "partition mismatch")
    if len(features) != len(FEATURES) or {r["feature"] for r in features} != FEATURES:
        _fail("features", "feature keys")
    menu = next(r for r in features if r["feature"] == "korean_interface")

    trend = _nonempty_rows(c["korean_support_by_year"], {"release_year", "eligible_app_count", "language_known_count", "korean_supported_count", "language_unknown_count", "korean_support_rate", "partial_year"}, "language trend")
    if [_partial(r, "language trend") for r in trend] != list(YEARS):
        _fail("language trend", "year sequence")
    for row in trend:
        eligible, known_lang, supported, missing = _count_fields(row, ("eligible_app_count", "language_known_count", "korean_supported_count", "language_unknown_count"), "language trend")
        if eligible != known_lang+missing or supported > known_lang or known_lang == 0:
            _fail("language trend", "invalid denominator (G2 zero-denominator rule pending)")
        _rate(row["korean_support_rate"], supported, known_lang, "language trend.rate")

    reviews = _nonempty_rows(c["review_comparison"], {"app_id", "game_name", "total_reviews", "positive_reviews", "negative_reviews", "positive_rate", "observed_at_kst", "review_scope", "plotted", "chart_order"}, "reviews")
    orders = []
    for row in reviews:
        _decimal_id(row["app_id"], "review.app_id")
        _synthetic_text(row["game_name"], "review.game_name")
        try:
            stamped = datetime.fromisoformat(_text(row["observed_at_kst"], "review.date"))
        except ValueError:
            _fail("review", "invalid timestamp")
        if stamped.utcoffset() != timedelta(hours=9) or stamped.date() > _date(SYNTHETIC_DATE, "fixture date") or row["review_scope"] != rv["scope"]:
            _fail("review", "scope/observation mismatch")
        validate_review_metrics(row["total_reviews"], row["positive_reviews"], row["negative_reviews"], row["positive_rate"], row["plotted"], row["chart_order"])
        if row["plotted"]:
            orders.append(row["chart_order"])
    _unique([r["app_id"] for r in reviews], "review.app_id")
    if len(reviews) != review_n or sorted(orders) != list(range(1, plot_n+1)) or len(reviews)-len(orders) != zero_n:
        _fail("reviews", "sample/plot order mismatch")

    funnel = _nonempty_rows(c["choice_funnel"], {"step", "step_key", "input_count", "selected_count", "excluded_known_count", "unknown_count"}, "funnel")
    if len(funnel) != 3:
        _fail("funnel", "three steps required")
    parts = [_partition(r, "funnel", "input_count") for r in funnel]
    for i, (r, part) in enumerate(zip(funnel, parts), 1):
        if _int(r["step"], "funnel.step") != i or r["step_key"] != STEP_KEYS[i-1] or part[0] != (sample if i == 1 else parts[i-2][1]):
            _fail("funnel", "step/denominator mismatch")
    if parts[0] != (sample, sample, 0, 0) or parts[1][3] != unknown or parts[1][1] < zero or parts[1][1]+parts[1][2] != known:
        _fail("funnel", "price population mismatch")
    # Under the inclusive budget, full bins below the boundary must pass;
    # the bin starting at the boundary may include exact-budget observations.
    min_budget = zero + sum(r["game_count"] for r in bins if r["upper_krw_exclusive"] <= choice["budget_krw"])
    max_budget = zero + sum(r["game_count"] for r in bins if r["lower_krw_inclusive"] <= choice["budget_krw"])
    if not min_budget <= parts[1][1] <= max_budget:
        _fail("funnel", "budget count impossible for price bins")
    if any(parts[2][i] > menu[k] for i,k in ((1,"supported_count"),(2,"unsupported_count"),(3,"unknown_count"))):
        _fail("funnel", "menu subset exceeds population")
    helper = _nonempty_rows(c["choice_filter_combinations"], {"combination_id", "budget_enabled", "korean_menu_enabled", "budget_krw", "sample_count", "selected_count", "excluded_known_count", "unknown_count"}, "choice helper")
    if len(helper) != 4:
        _fail("choice", "four combinations required")
    expect = {"00": parts[0], "10": parts[1],
              "01": (sample, menu["supported_count"], menu["unsupported_count"], menu["unknown_count"]),
              "11": (sample, parts[2][1], parts[1][2]+parts[2][2], parts[1][3]+parts[2][3])}
    ids = []
    for row in helper:
        key = row["combination_id"]
        if type(key) is not str or key not in COMBOS:
            _fail("choice", "unknown combination ID")
        ids.append(key)
        flags = (_bool(row["budget_enabled"], "choice.budget_enabled"), _bool(row["korean_menu_enabled"], "choice.menu_enabled"))
        if flags != COMBOS[key] or (flags[0] and _int(row["budget_krw"], "choice.budget_krw") != 20000) or (not flags[0] and row["budget_krw"] is not None):
            _fail("choice", "toggle/budget mismatch")
        if _partition(row, "choice", "sample_count") != expect[key]:
            _fail("choice", "combination differs from verified partition")
    _unique(ids, "choice.combination_id")
