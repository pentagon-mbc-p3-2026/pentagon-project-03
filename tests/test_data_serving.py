"""DEV-08-03 local synthetic tests; no production output or network."""
from copy import deepcopy
import json
from pathlib import Path

import pytest

from backend.analytics_inspection import inspect_analytics_zip, EXPECTED_ZIP_SIZE
from backend.data_loader import (
    DataValidationError, load_verified_json, parse_json_bytes,
    sha256_bytes, verify_sha256,
)
from backend.schema_validator import (
    validate_synthetic, validate_price_observation, validate_review_metrics,
)
from backend import snapshot


def encode(value):
    return json.dumps(value, allow_nan=False).encode("utf-8")


def fixture():
    return parse_json_bytes(snapshot.synthetic_bytes())


def test_loader_digest_and_exact_values(tmp_path):
    raw = b'{"null":null,"zero":0,"false":false,"app_id":"123"}'
    p = tmp_path / "test.json"
    p.write_bytes(raw)
    loaded = load_verified_json(p, sha256_bytes(raw))
    assert loaded["null"] is None
    assert type(loaded["zero"]) is int and loaded["zero"] == 0
    assert loaded["false"] is False and loaded["app_id"] == "123"


def test_loader_missing_file(tmp_path):
    with pytest.raises(DataValidationError, match="unavailable"):
        load_verified_json(tmp_path / "missing.json", "0" * 64)


@pytest.mark.parametrize("raw", [
    b'{"a":', b'\xff', b'[]', b'null', b'{"a":1,"a":2}',
    b'{"a":{"nested":1,"nested":2}}', b'{"a":NaN}', b'{"a":Infinity}',
    b'{"a":-Infinity}', b'{"a":1e999}', b'{"a":' + b'1' * 5000 + b'}',
])
def test_strict_json_rejects_invalid(raw):
    with pytest.raises(DataValidationError):
        parse_json_bytes(raw)


@pytest.mark.parametrize("digest", ["0"*64, "A"*64, "short", None])
def test_sha256_rejects_invalid_or_incorrect(digest):
    with pytest.raises(DataValidationError):
        verify_sha256(b'{"a":1}', digest)


def test_synthetic_profile_has_ten_years_and_zero():
    payload = fixture()
    validate_synthetic(payload)
    rows = payload["charts"]["release_candidates"]
    assert [x["year"] for x in rows] == list(range(2017, 2027))
    assert [x["year"] for x in rows if x["partial_year"] is True] == [2026]
    assert any(type(x["candidate_count"]) is int and x["candidate_count"] == 0 for x in rows)


@pytest.mark.parametrize("field,value", [
    ("schema_version", 2), ("schema_version", True), ("schema_version", "1"),
    ("scope", "team_internal"), ("project", "other"),
    ("generated_on_kst", "2026-02-30"), ("generated_on_kst", "2026-12-20"),
])
def test_synthetic_envelope_rejects_invalid(field, value):
    payload = fixture()
    payload[field] = value
    with pytest.raises(DataValidationError):
        validate_synthetic(payload)


@pytest.mark.parametrize("field,value", [
    ("candidate_count", False), ("candidate_count", True), ("candidate_count", "0"),
    ("candidate_count", None), ("candidate_count", -1), ("candidate_count", 1.0),
    ("year", "2017"), ("year", 2018), ("partial_year", "false"),
    ("partial_year", True), ("partial_year", None),
])
def test_synthetic_wrong_row_type_or_value(field, value):
    payload = fixture()
    payload["charts"]["release_candidates"][0][field] = value
    with pytest.raises(DataValidationError):
        validate_synthetic(payload)


def test_synthetic_rejects_missing_fields_and_rows():
    for mutation in ("missing_field", "missing_row", "duplicate_year", "unexpected_chart", "wrong_year_key", "last_partial"):
        value = fixture()
        rows = value["charts"]["release_candidates"]
        if mutation == "missing_field":
            del rows[0]["candidate_count"]
        elif mutation == "missing_row":
            rows.pop()
        elif mutation == "duplicate_year":
            rows[1]["year"] = rows[0]["year"]
        elif mutation == "unexpected_chart":
            value["charts"]["extra"] = []
        elif mutation == "wrong_year_key":
            rows[0]["release_year"] = rows[0].pop("year")
        else:
            rows[-1]["partial_year"] = False
        with pytest.raises(DataValidationError):
            validate_synthetic(value)


@pytest.mark.parametrize("free,price,expected", [
    (True, 0, ()), (True, None, ()), (False, 20000, ()), (False, None, ()),
    (None, 20000, ()), (None, None, ()), (None, 0, ()),
    (False, 0, ("FREE_FALSE_ZERO_PRICE_CONFLICT",)),
])
def test_price_null_zero_false_preservation(free, price, expected):
    r = {"app_id":"1001", "is_free":free, "price_current":price}
    before = deepcopy(r)
    assert validate_price_observation(r) == expected
    assert r == before
    assert r["is_free"] is free
    assert r["price_current"] is price


@pytest.mark.parametrize("field,value", [
    ("is_free", "false"), ("is_free", ""), ("is_free", 0), ("is_free", 1),
    ("price_current", False), ("price_current", True), ("price_current", "0"),
    ("price_current", -1), ("price_current", float("nan")), ("price_current", float("inf")),
    ("app_id", 1001), ("app_id", False), ("app_id", None), ("app_id", "001"),
    ("app_id", "0"), ("app_id", "abc"),
])
def test_price_rejects_coercion_and_bad_appid(field, value):
    r = {"app_id":"1001", "is_free":False, "price_current":0}
    r[field] = value
    with pytest.raises(DataValidationError):
        validate_price_observation(r)


@pytest.mark.parametrize("metrics", [
    (0, 0, 0, None, False, None),
    (5, 0, 5, 0, True, 1),
    (5, 4, 1, 0.8, True, 1),
])
def test_review_zero_denominator_and_zero_rate_are_distinct(metrics):
    validate_review_metrics(*metrics)


@pytest.mark.parametrize("metrics", [
    (0, 0, 0, 0, False, None), (0, 0, 0, None, True, None),
    (0, 0, 0, None, False, 0), (5, 4, 0, 0.8, True, 1),
    (5, 4, 1, 0, True, 1), (5, 4, 1, "0.8", True, 1),
    (5, 4, 1, True, True, 1), (5, 4, 1, 0.8, "false", 1),
    (False, 0, 0, None, False, None),
])
def test_review_rejects_bad_arithmetic_or_types(metrics):
    with pytest.raises(DataValidationError):
        validate_review_metrics(*metrics)


def test_snapshot_content_address_and_manifest(tmp_path):
    raw = snapshot.synthetic_bytes()
    result = snapshot.write_synthetic_snapshot(raw, tmp_path, "run_valid")
    root = Path(result["run_dir"])
    digest = sha256_bytes(raw)
    assert result["chart_data_sha256"] == digest
    assert result["chart_data_path"] == digest + "/chart_data.json"
    assert (root / "data" / digest / "chart_data.json").read_bytes() == raw
    assert snapshot.load_synthetic_snapshot(root, digest) == fixture()
    manifest = parse_json_bytes((root / "data" / "manifest.json").read_bytes())
    assert set(manifest) == snapshot.MANIFEST_KEYS
    assert manifest["analytics_zip_sha256"] is None
    assert manifest["source_integrated_sha256"] is None
    assert manifest["publication_approved"] is False


@pytest.mark.parametrize("bad_path", [
    "../chart_data.json", "/chart_data.json", r"..\chart_data.json",
    "https://example.org/a.json", "C:/chart_data.json", "chart_data.json",
    "0"*64 + "/../chart_data.json", "0"*64 + r"\chart_data.json",
])
def test_manifest_path_escape_rejected(bad_path):
    raw = snapshot.synthetic_bytes()
    m = snapshot.build_manifest(raw)
    m["chart_data_path"] = bad_path
    with pytest.raises(DataValidationError):
        snapshot.validate_manifest(m, sha256_bytes(raw))


@pytest.mark.parametrize("field,value", [
    ("manifest_version", True), ("schema_version", 2), ("data_kind", "team_internal"),
    ("scope", "team_internal"), ("publication_approved", True),
    ("publication_approved", 0), ("analytics_zip_sha256", "1"*64),
    ("source_integrated_sha256", "1"*64), ("chart_data_sha256", "0"*64),
    ("generated_on_kst", "2026-12-20"),
])
def test_manifest_rejects_invalid_fields(field, value):
    raw = snapshot.synthetic_bytes()
    m = snapshot.build_manifest(raw)
    m[field] = value
    with pytest.raises(DataValidationError):
        snapshot.validate_manifest(m, sha256_bytes(raw))


def test_missing_manifest_field_rejected():
    raw = snapshot.synthetic_bytes()
    m = snapshot.build_manifest(raw)
    del m["scope"]
    with pytest.raises(DataValidationError):
        snapshot.validate_manifest(m, sha256_bytes(raw))


def test_snapshot_tampered_bytes_or_missing_file(tmp_path):
    raw = snapshot.synthetic_bytes()
    result = snapshot.write_synthetic_snapshot(raw, tmp_path, "tamper")
    root = Path(result["run_dir"])
    payload = root / "data" / result["chart_data_path"]
    original = payload.read_bytes()
    payload.write_bytes(original + b" ")
    with pytest.raises(DataValidationError, match="SHA-256 mismatch"):
        snapshot.load_synthetic_snapshot(root, result["chart_data_sha256"])
    payload.unlink()
    with pytest.raises(DataValidationError, match="unavailable"):
        snapshot.load_synthetic_snapshot(root, result["chart_data_sha256"])


def test_external_digest_cannot_be_replaced_by_manifest(tmp_path):
    raw = snapshot.synthetic_bytes()
    published = snapshot.write_synthetic_snapshot(raw, tmp_path, "trusted")
    with pytest.raises(DataValidationError, match="trusted handoff"):
        snapshot.load_synthetic_snapshot(Path(published["run_dir"]), "0"*64)


def test_failed_generation_and_existing_snapshot_unchanged(tmp_path, monkeypatch):
    raw = snapshot.synthetic_bytes()
    result = snapshot.write_synthetic_snapshot(raw, tmp_path, "existing")
    base = Path(result["run_dir"])
    before = {p.relative_to(base): p.read_bytes() for p in base.rglob("*") if p.is_file()}
    with pytest.raises(DataValidationError):
        snapshot.write_synthetic_snapshot(raw, tmp_path, "existing")
    with pytest.raises(DataValidationError):
        snapshot.write_synthetic_snapshot(b'{"broken":', tmp_path, "bad")
    changed = fixture()
    changed["scope"] = "team_internal"
    with pytest.raises(DataValidationError):
        snapshot.write_synthetic_snapshot(encode(changed), tmp_path, "real")
    def fail(*args, **kwargs):
        raise DataValidationError("forced post-write revalidation failure")
    monkeypatch.setattr(snapshot, "load_synthetic_snapshot", fail)
    with pytest.raises(DataValidationError, match="forced"):
        snapshot.write_synthetic_snapshot(raw, tmp_path, "failed")
    after = {p.relative_to(base): p.read_bytes() for p in base.rglob("*") if p.is_file()}
    assert before == after
    assert {p.name for p in tmp_path.iterdir()} == {"existing"}


@pytest.mark.parametrize("name", ["../escape", "/escape", r"a\b", ".", "", "C:drive"])
def test_unsafe_run_ids(tmp_path, name):
    with pytest.raises(DataValidationError):
        snapshot.write_synthetic_snapshot(snapshot.synthetic_bytes(), tmp_path, name)
    assert not list(tmp_path.iterdir())


def test_analytics_inspection_rejects_untrusted_zip(tmp_path):
    p = tmp_path / "not_analytics.zip"
    p.write_bytes(b"not a zip")
    with pytest.raises(DataValidationError, match="size mismatch"):
        inspect_analytics_zip(p)
    p.write_bytes(b"x" * EXPECTED_ZIP_SIZE)
    with pytest.raises(DataValidationError, match="SHA-256 mismatch"):
        inspect_analytics_zip(p)
    assert list(tmp_path.iterdir()) == [p]
