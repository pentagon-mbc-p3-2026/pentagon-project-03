"""Local synthetic transport and read-only Analytics v1 validation.

These are distinct profiles, not approval or a revision of Data Contract v0.3.
"""
from __future__ import annotations

from datetime import date, datetime
import math
import re
from typing import Any

from .data_loader import DataValidationError, require_digest

SYNTHETIC_DATE = "2026-12-21"
YEARS = tuple(range(2017, 2027))
ANALYTICS_ROWS = {
    "release_candidates": 10,
    "price_distribution": 7,
    "korean_support_by_feature": 3,
    "korean_support_by_year": 10,
    "review_comparison": 20,
    "choice_funnel": 3,
}


def _fail(where: str, why: str) -> None:
    raise DataValidationError(f"{where}: {why}")


def _keys(value: object, keys: set[str], where: str) -> dict[str, Any]:
    if type(value) is not dict or set(value) != keys:
        _fail(where, "missing/unexpected keys or not an object")
    return value


def _int(value: object, where: str, minimum: int = 0) -> int:
    if type(value) is not int or value < minimum:
        _fail(where, f"expected integer >= {minimum} (not boolean)")
    return value


def _bool(value: object, where: str) -> bool:
    if type(value) is not bool:
        _fail(where, "expected JSON boolean")
    return value


def _text(value: object, where: str) -> str:
    if type(value) is not str or not value.strip():
        _fail(where, "expected nonempty string")
    return value


def _date(value: object, where: str) -> date:
    if type(value) is not str or re.fullmatch(r"\d{4}-\d{2}-\d{2}", value) is None:
        _fail(where, "expected YYYY-MM-DD")
    try:
        return date.fromisoformat(value)
    except ValueError:
        _fail(where, "invalid calendar date")


def _timestamp(value: object, where: str) -> None:
    _text(value, where)
    try:
        parsed = datetime.fromisoformat(value)
        if parsed.utcoffset() is None:
            _fail(where, "timezone required")
    except ValueError:
        _fail(where, "invalid ISO timestamp")


def _rate(value: object, numerator: int, denominator: int, where: str) -> None:
    if denominator == 0:
        if value is not None:
            _fail(where, "zero denominator requires null")
        return
    if type(value) not in (int, float) or not 0 <= value <= 1:
        _fail(where, "expected numeric rate in [0, 1]")
    if not math.isclose(value, numerator / denominator, rel_tol=0, abs_tol=1e-8):
        _fail(where, "rate differs from original fraction")


def validate_review_metrics(total: object, positive: object, negative: object,
                            rate: object, plotted: object, chart_order: object) -> None:
    """Validate review arithmetic without conflating a missing rate and 0%."""
    total = _int(total, "review.total")
    positive = _int(positive, "review.positive")
    negative = _int(negative, "review.negative")
    if total != positive + negative:
        _fail("review", "count arithmetic mismatch")
    _rate(rate, positive, total, "review.positive_rate")
    if _bool(plotted, "review.plotted") != (total > 0):
        _fail("review", "plotted/denominator mismatch")
    if total > 0:
        _int(chart_order, "review.chart_order", 1)
    elif chart_order is not None:
        _fail("review", "unplotted chart order must be null")


def _unique(values: list[Any], where: str) -> None:
    if len(values) != len(set(values)):
        _fail(where, "duplicate key")


def _rows(value: object, count: int, keys: set[str], where: str) -> list[dict[str, Any]]:
    if type(value) is not list or len(value) != count:
        _fail(where, f"expected {count} rows")
    return [_keys(row, keys, f"{where}[{index}]") for index, row in enumerate(value)]


def validate_price_observation(row: object) -> tuple[str, ...]:
    """Isolated synthetic primitive test profile; not a real data/table schema.

    Preserve observations without coercing free status or settling disputed filters.
    """
    r = _keys(row, {"app_id", "is_free", "price_current"}, "observation")
    app_id = r["app_id"]
    if type(app_id) is not str or re.fullmatch(r"[1-9][0-9]*", app_id) is None:
        _fail("app_id", "expected nonzero decimal string")
    free, price = r["is_free"], r["price_current"]
    if free is not None:
        _bool(free, "is_free")
    if price is not None:
        if type(price) not in (int, float) or price < 0:
            _fail("price_current", "expected nonnegative number or null")
        if type(price) is float and not math.isfinite(price):
            _fail("price_current", "non-finite number")
    return ("FREE_FALSE_ZERO_PRICE_CONFLICT",) if free is False and price == 0 else ()


def _envelope(data: object, *, scope: str, project: str, keys: set[str]) -> dict[str, Any]:
    obj = _keys(data, keys, "envelope")
    if _int(obj["schema_version"], "schema_version") != 1:
        _fail("schema_version", "unsupported version")
    if obj["scope"] != scope or obj["project"] != project:
        _fail("envelope", "scope/project mismatch")
    _date(obj["generated_on_kst"], "generated_on_kst")
    return obj


def _release(rows: object, year_key: str, cutoff_year: int, where: str) -> list[dict[str, Any]]:
    rows = _rows(rows, len(YEARS), {year_key, "candidate_count", "partial_year"}, where)
    for i, r in enumerate(rows):
        year = _int(r[year_key], f"{where}.{year_key}")
        if year != YEARS[i]:
            _fail(where, "ordered years must be 2017..2026")
        _int(r["candidate_count"], f"{where}.candidate_count")
        if _bool(r["partial_year"], f"{where}.partial_year") != (year == cutoff_year):
            _fail(where, "partial_year mismatch")
    return rows


def validate_synthetic(data: object) -> None:
    obj = _envelope(
        data, scope="synthetic_dev", project="PENTAGON",
        keys={"schema_version", "project", "scope", "generated_on_kst", "charts"},
    )
    if obj["generated_on_kst"] != SYNTHETIC_DATE:
        _fail("synthetic", "local handoff date mismatch")
    charts = _keys(obj["charts"], {"release_candidates"}, "charts")
    _release(charts["release_candidates"], "year", 2026, "synthetic.release_candidates")


def validate_analytics_v1(data: object) -> dict[str, Any]:
    """Validate observed team-internal v1 shape/relations in memory only.

    Return aggregate audit metadata, never a transformed payload or serving file.
    """
    obj = _envelope(
        data, scope="team_internal", project="TEAM PENTAGON / STEAM",
        keys={"schema_version", "project", "scope", "generated_on_kst", "web_source",
              "source_windows", "charts"},
    )
    web = _keys(obj["web_source"], {"name", "sha256"}, "web_source")
    _text(web["name"], "web_source.name")
    require_digest(web["sha256"])
    sw = _keys(obj["source_windows"],
               {"release", "price_and_feature_and_choice", "language_trend", "reviews", "choice"},
               "source_windows")
    release_meta = _keys(sw["release"], {"source_table", "dataset", "partial_year", "cutoff_inclusive"}, "release")
    _text(release_meta["source_table"], "release.source_table")
    if release_meta["dataset"] != "H-008":
        _fail("release", "dataset mismatch")
    partial = _int(release_meta["partial_year"], "release.partial_year")
    if partial != 2026 or _date(release_meta["cutoff_inclusive"], "release.cutoff").year != partial:
        _fail("release", "partial cutoff mismatch")

    price_meta = _keys(sw["price_and_feature_and_choice"],
        {"source_table", "dataset", "observed_on", "sample_count", "known_price_count",
         "positive_price_count", "zero_price_count", "unknown_price_count"}, "KR55")
    _text(price_meta["source_table"], "KR55.source_table")
    if price_meta["dataset"] != "KR55":
        _fail("KR55", "dataset mismatch")
    _date(price_meta["observed_on"], "KR55.observed_on")
    sample, known, positive, zero, unknown = (
        _int(price_meta[k], f"KR55.{k}") for k in
        ("sample_count", "known_price_count", "positive_price_count", "zero_price_count", "unknown_price_count")
    )
    if known != positive + zero or sample != known + unknown:
        _fail("KR55", "price population arithmetic mismatch")

    hf = _keys(sw["language_trend"], {"source_url", "range", "dataset", "observed_on"}, "HF")
    _text(hf["source_url"], "HF.source_url")
    _text(hf["range"], "HF.range")
    if hf["dataset"] != "HF":
        _fail("HF", "dataset mismatch")
    _date(hf["observed_on"], "HF.observed_on")

    review_meta = _keys(sw["reviews"], {"source_tables", "scope", "sample_count", "plotted_count", "zero_count"}, "reviews")
    if type(review_meta["source_tables"]) is not list or not review_meta["source_tables"]:
        _fail("reviews", "source_tables must be a nonempty array")
    for table in review_meta["source_tables"]:
        _text(table, "reviews.source_tables")
    if review_meta["scope"] != "A20_CUMULATIVE":
        _fail("reviews", "scope mismatch")
    n_review, n_plot, n_zero = (
        _int(review_meta[k], f"reviews.{k}") for k in ("sample_count", "plotted_count", "zero_count")
    )
    if n_review != ANALYTICS_ROWS["review_comparison"] or n_review != n_plot + n_zero:
        _fail("reviews", "sample arithmetic mismatch")

    choice_meta = _keys(sw["choice"], {"budget_krw", "review_filter_applied", "kr55_a20_common_app_ids"}, "choice")
    if _int(choice_meta["budget_krw"], "choice.budget_krw") != 20000:
        _fail("choice", "observed v1 fixed budget mismatch")
    if _bool(choice_meta["review_filter_applied"], "choice.review_filter_applied"):
        _fail("choice", "review filter not supported in observed v1")
    _int(choice_meta["kr55_a20_common_app_ids"], "choice.common_app_ids")

    charts = _keys(obj["charts"], set(ANALYTICS_ROWS), "charts")
    releases = _release(charts["release_candidates"], "release_year", partial, "release_candidates")
    bins = _rows(charts["price_distribution"], 7,
                 {"bin_id", "bin_label_10000_krw", "lower_krw_inclusive",
                  "upper_krw_exclusive", "game_count"}, "price_distribution")
    last_upper = 0
    bin_counts = []
    for i, r in enumerate(bins, 1):
        if _int(r["bin_id"], "bin_id", 1) != i:
            _fail("price_distribution", "bin order/key mismatch")
        _text(r["bin_label_10000_krw"], "bin_label")
        lower = _int(r["lower_krw_inclusive"], "lower")
        upper = _int(r["upper_krw_exclusive"], "upper")
        if lower != last_upper or upper <= lower:
            _fail("price_distribution", "invalid/noncontiguous interval")
        last_upper = upper
        bin_counts.append(_int(r["game_count"], "game_count"))
    if sum(bin_counts) != positive:
        _fail("price_distribution", "positive-price count mismatch")

    features = _rows(charts["korean_support_by_feature"], 3,
                     {"feature", "supported_count", "unsupported_count", "unknown_count", "sample_count"},
                     "korean_support_by_feature")
    feature_ids = []
    for r in features:
        feature_ids.append(_text(r["feature"], "feature"))
        counts = [_int(r[k], f"feature.{k}") for k in ("supported_count", "unsupported_count", "unknown_count")]
        if _int(r["sample_count"], "feature.sample_count") != sample or sum(counts) != sample:
            _fail("feature", "sample arithmetic mismatch")
    if set(feature_ids) != {"korean_interface", "korean_subtitles", "korean_audio"}:
        _fail("feature", "missing/duplicate feature")

    hf_rows = _rows(charts["korean_support_by_year"], 10,
        {"release_year", "eligible_app_count", "language_known_count", "korean_supported_count",
         "language_unknown_count", "korean_support_rate", "partial_year"}, "korean_support_by_year")
    for i, r in enumerate(hf_rows):
        year = _int(r["release_year"], "HF.release_year")
        if year != YEARS[i] or _bool(r["partial_year"], "HF.partial_year") != (year == partial):
            _fail("HF", "year/partial year mismatch")
        eligible, lang_known, supported, lang_unknown = (
            _int(r[k], f"HF.{k}") for k in
            ("eligible_app_count", "language_known_count", "korean_supported_count", "language_unknown_count")
        )
        if eligible != lang_known + lang_unknown or supported > lang_known or lang_known == 0:
            _fail("HF", "observed v1 denominator arithmetic/shape mismatch")
        _rate(r["korean_support_rate"], supported, lang_known, "HF.korean_support_rate")

    reviews = _rows(charts["review_comparison"], 20,
        {"app_id", "game_name", "total_reviews", "positive_reviews", "negative_reviews",
         "positive_rate", "observed_at_kst", "review_scope", "plotted", "chart_order"}, "review_comparison")
    ids, orders = [], []
    for r in reviews:
        app_id = r["app_id"]
        if type(app_id) is not str or re.fullmatch(r"[1-9][0-9]*", app_id) is None:
            _fail("review.app_id", "expected decimal string")
        ids.append(app_id)
        _text(r["game_name"], "review.game_name")
        _timestamp(r["observed_at_kst"], "review.observed_at_kst")
        if r["review_scope"] != review_meta["scope"]:
            _fail("review", "scope mismatch")
        validate_review_metrics(r["total_reviews"], r["positive_reviews"], r["negative_reviews"],
                                r["positive_rate"], r["plotted"], r["chart_order"])
        if r["plotted"] is True:
            orders.append(r["chart_order"])
    _unique(ids, "review.app_id")
    if sorted(orders) != list(range(1, n_plot + 1)) or len(reviews) - len(orders) != n_zero:
        _fail("review", "plot order/sample mismatch")

    funnel = _rows(charts["choice_funnel"], 3,
        {"step", "step_key", "input_count", "selected_count", "excluded_known_count", "unknown_count"}, "choice_funnel")
    prior = sample
    step_keys = ("all_kr55_games", "price_lte_20000_krw", "korean_interface_supported")
    for i, r in enumerate(funnel, 1):
        if _int(r["step"], "funnel.step", 1) != i or r["step_key"] != step_keys[i-1]:
            _fail("funnel", "step order/key mismatch")
        incoming, selected, excluded, missing = (
            _int(r[k], f"funnel.{k}") for k in ("input_count", "selected_count", "excluded_known_count", "unknown_count")
        )
        if incoming != prior or incoming != selected + excluded + missing:
            _fail("funnel", "step population arithmetic mismatch")
        if i == 1 and selected != sample:
            _fail("funnel", "initial sample mismatch")
        prior = selected

    return {
        "dataset_rows": {k: len(v) for k, v in charts.items()},
        "total_rows": sum(len(v) for v in charts.values()),
        "release_candidates_total": sum(r["candidate_count"] for r in releases),
        "hf_eligible_total": sum(r["eligible_app_count"] for r in hf_rows),
        "review_plotted": len(orders),
        "review_zero_denominator": n_zero,
        "funnel_selected": [r["selected_count"] for r in funnel],
    }
