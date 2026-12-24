"""G1 synthetic v2 tests; real-data serving not authorized."""
from copy import deepcopy
import json
from pathlib import Path

import pytest

from backend import snapshot
from backend.data_loader import DataValidationError, parse_json_bytes, sha256_bytes
from backend.schema_v2 import validate_synthetic_v2, DATASETS
from backend.synthetic_v2 import synthetic_v2_payload, synthetic_v2_bytes


def patch(obj, path, value, delete=False):
    item = obj
    for key in path[:-1]:
        item = item[key]
    if delete:
        del item[path[-1]]
    else:
        item[path[-1]] = value


def encode(obj):
    return (json.dumps(obj, ensure_ascii=False, allow_nan=False)+"\n").encode("utf-8")


def test_full_fixture_independent_expected():
    p = synthetic_v2_payload()
    before = deepcopy(p)
    validate_synthetic_v2(p)
    assert p == before
    assert set(p["charts"]) == DATASETS
    assert [len(p["charts"][k]) for k in (
        "release_candidates","genre_share_by_year","price_distribution","dlc_cost_comparison",
        "korean_support_by_feature","korean_support_by_year","review_comparison",
        "choice_funnel","choice_filter_combinations")] == [10,30,7,3,3,10,6,3,4]
    assert [r["selected_count"] for r in p["charts"]["choice_filter_combinations"]] == [12,6,7,4]
    assert [r["unknown_count"] for r in p["charts"]["choice_filter_combinations"]] == [0,3,2,4]
    assert [r["excluded_known_count"] for r in p["charts"]["choice_filter_combinations"]] == [0,3,3,4]
    assert p["charts"]["review_comparison"][0]["positive_rate"] == 0
    assert p["charts"]["review_comparison"][2]["positive_rate"] is None
    assert p["charts"]["dlc_cost_comparison"][0]["base_krw"] == 0
    assert p["charts"]["choice_filter_combinations"][0]["budget_enabled"] is False
    assert p["charts"]["choice_filter_combinations"][0]["budget_krw"] is None
    assert p["charts"]["release_candidates"][-1]["partial_year"] is True
    assert p["web_source"]["sha256"] is None
    assert all(v is None for k,v in p["source_versions"].items() if k != "web_source_role")
    assert synthetic_v2_bytes() == synthetic_v2_bytes()


@pytest.mark.parametrize("path,value", [
    (("schema_version",),1), (("schema_version",),True), (("schema_version",),"2"),
    (("schema_version",),3), (("scope",),"team_internal"), (("project",),"TEAM PENTAGON / STEAM"),
    (("contract_status",),"APPROVED"), (("publication_approved",),True),
    (("publication_approved",),0), (("generated_on_kst",),"2026-02-30"),
    (("web_source","sha256"),"a"*64), (("source_versions","analytics_schema_version"),1),
    (("source_versions","integrated_zip_sha256"),"a"*64),
    (("source_windows","genre_share","dataset"),"not synthetic"),
    (("source_windows","genre_share","cutoff_inclusive"),"2026-11-29"),
    (("source_windows","genre_share","partial_year"),False),
    (("source_windows","genre_share","source_tables"),[]),
    (("source_windows","release","partial_year"),2025),
    (("source_windows","price_and_feature_and_choice","known_price_count"),8),
    (("source_windows","dlc_cost","region"),"US"), (("source_windows","dlc_cost","sample_count"),4),
    (("source_windows","language_trend","source_url"),"https://example.invalid"),
    (("source_windows","language_trend","dataset"),"SYNTHETIC supply"),
    (("source_windows","reviews","plotted_count"),6),
    (("source_windows","choice","review_filter_applied"),True),
    (("source_windows","choice","kr55_a20_common_app_ids"),1),
    (("charts","release_candidates",0,"candidate_count"),False),
    (("charts","release_candidates",0,"candidate_count"),"12"),
    (("charts","release_candidates",9,"partial_year"),False),
    (("charts","release_candidates",1,"release_year"),2017),
    (("charts","genre_share_by_year",0,"base"),999),
    (("charts","genre_share_by_year",0,"app_count"),False),
    (("charts","genre_share_by_year",0,"weighted_share"),float("nan")),
    (("charts","genre_share_by_year",0,"weighted_share"),float("inf")),
    (("charts","genre_share_by_year",0,"weighted_share"),0.1),
    (("charts","genre_share_by_year",1,"genre"),"SYNTHETIC Alpha"),
    (("charts","genre_share_by_year",0,"partial_year"),True),
    (("charts","price_distribution",0,"game_count"),False),
    (("charts","price_distribution",1,"lower_krw_inclusive"),1),
    (("charts","price_distribution",0,"game_count"),6),
    (("charts","dlc_cost_comparison",0,"base_krw"),False),
    (("charts","dlc_cost_comparison",0,"first_krw"),123),
    (("charts","dlc_cost_comparison",0,"product_id"),123),
    (("charts","dlc_cost_comparison",0,"region"),"US"),
    (("charts","dlc_cost_comparison",0,"recurring"),True),
    (("charts","dlc_cost_comparison",0,"currency"),"USD"),
    (("charts","dlc_cost_comparison",1,"route_id"),"SYNTHETIC ROUTE 1"),
    (("charts","korean_support_by_feature",0,"unknown_count"),0),
    (("charts","korean_support_by_feature",0,"feature"),"korean_audio"),
    (("charts","korean_support_by_year",0,"language_known_count"),0),
    (("charts","korean_support_by_year",0,"korean_support_rate"),None),
    (("charts","korean_support_by_year",0,"korean_support_rate"),0.99),
    (("charts","review_comparison",0,"app_id"),9000000301),
    (("charts","review_comparison",1,"app_id"),"9000000301"),
    (("charts","review_comparison",2,"positive_rate"),0),
    (("charts","review_comparison",0,"positive_rate"),False),
    (("charts","review_comparison",0,"observed_at_kst"),"2026-12-03T01:00:00+00:00"),
    (("charts","review_comparison",0,"chart_order"),2),
    (("charts","review_comparison",0,"review_scope"),"A20_CUMULATIVE"),
    (("charts","choice_funnel",1,"input_count"),11),
    (("charts","choice_funnel",2,"step_key"),"unexpected"),
    (("charts","choice_filter_combinations",0,"combination_id"),0),
    (("charts","choice_filter_combinations",0,"budget_krw"),0),
    (("charts","choice_filter_combinations",1,"budget_enabled"),1),
    (("charts","choice_filter_combinations",1,"budget_krw"),19999),
    (("charts","choice_filter_combinations",1,"unknown_count"),0),
    (("charts","choice_filter_combinations",2,"combination_id"),"11"),
])
def test_invalid_profile_and_semantics(path,value):
    p = synthetic_v2_payload()
    patch(p,path,value)
    with pytest.raises(DataValidationError):
        validate_synthetic_v2(p)


@pytest.mark.parametrize("path", [
    ("charts","genre_share_by_year"), ("charts","dlc_cost_comparison"),
    ("charts","choice_filter_combinations"), ("source_windows","genre_share"),
    ("source_versions","analytics_chart_json_sha256"), ("web_source","sha256"),
    ("charts","review_comparison",2,"positive_rate"),
    ("charts","choice_filter_combinations",0,"budget_krw"),
    ("charts","dlc_cost_comparison",0,"evidence_id"),
])
def test_missing_required(path):
    p = synthetic_v2_payload()
    patch(p,path,None,delete=True)
    with pytest.raises(DataValidationError):
        validate_synthetic_v2(p)


def test_partition_only_tamper_fails():
    p = synthetic_v2_payload()
    row = p["charts"]["choice_filter_combinations"][3]
    row["selected_count"] -= 1
    row["excluded_known_count"] += 1
    assert row["sample_count"] == row["selected_count"]+row["excluded_known_count"]+row["unknown_count"]
    with pytest.raises(DataValidationError,match="verified partition"):
        validate_synthetic_v2(p)


def test_duplicate_combo_even_with_valid_row_fails():
    p = synthetic_v2_payload()
    p["charts"]["choice_filter_combinations"][3] = deepcopy(p["charts"]["choice_filter_combinations"][0])
    with pytest.raises(DataValidationError,match="duplicate"):
        validate_synthetic_v2(p)


@pytest.mark.parametrize("raw", [b'{"schema_version":2,"schema_version":2}',b'{"x":NaN}',b'{"x":1e999}',b'{"x":Infinity}',b'{"x":',b'\xff'])
def test_strict_common_parser(raw):
    with pytest.raises(DataValidationError):
        parse_json_bytes(raw)


def test_v2_snapshot_and_explicit_version(tmp_path):
    raw = synthetic_v2_bytes()
    result = snapshot.write_synthetic_snapshot(raw,tmp_path,"v2",expected_schema_version=2)
    run = Path(result["run_dir"])
    manifest = parse_json_bytes((run/"data"/"manifest.json").read_bytes())
    digest = sha256_bytes(raw)
    assert manifest["manifest_version"] == 1 and manifest["schema_version"] == 2
    assert manifest["publication_approved"] is False
    assert manifest["analytics_zip_sha256"] is None and manifest["source_integrated_sha256"] is None
    assert manifest["chart_data_path"] == f"{digest}/chart_data.json"
    assert (run/"data"/digest/"chart_data.json").read_bytes() == raw
    assert snapshot.load_synthetic_snapshot(run,digest,expected_schema_version=2) == synthetic_v2_payload()
    with pytest.raises(DataValidationError):
        snapshot.load_synthetic_snapshot(run,digest)
    with pytest.raises(DataValidationError):
        snapshot.build_manifest(snapshot.synthetic_bytes(),expected_schema_version=2)
    with pytest.raises(DataValidationError):
        snapshot.build_manifest(raw)


@pytest.mark.parametrize("key,value", [
    ("manifest_version",2),("schema_version",1),("schema_version",True),("schema_version","2"),
    ("scope","team_internal"),("data_kind","team_internal"),("analytics_zip_sha256","a"*64),
    ("source_integrated_sha256","b"*64),("publication_approved",True),
    ("chart_data_path","../chart_data.json"),("chart_data_path","https://example.invalid/chart_data.json"),
    ("chart_data_sha256","0"*64),("generated_on_kst","2026-12-19"),
])
def test_manifest_rejects_v2_wrong_profile(key,value):
    raw = synthetic_v2_bytes()
    m = snapshot.build_manifest(raw,expected_schema_version=2)
    m[key] = value
    with pytest.raises(DataValidationError):
        snapshot.validate_manifest(m,sha256_bytes(raw),expected_schema_version=2)


@pytest.mark.parametrize("version",[True,False,0,3,"2",None])
def test_unsupported_expected_version(version):
    with pytest.raises(DataValidationError):
        snapshot.build_manifest(synthetic_v2_bytes(),expected_schema_version=version)


def test_v2_tamper_missing_and_no_fallback(tmp_path):
    raw = synthetic_v2_bytes()
    data = snapshot.write_synthetic_snapshot(raw,tmp_path,"v2",expected_schema_version=2)
    root = Path(data["run_dir"])
    v1 = snapshot.write_synthetic_snapshot(snapshot.synthetic_bytes(),tmp_path,"v1")
    assert v1["schema_version"] == 1
    path = root/"data"/data["chart_data_path"]
    path.write_bytes(raw+b" ")
    with pytest.raises(DataValidationError,match="SHA-256"):
        snapshot.load_synthetic_snapshot(root,data["chart_data_sha256"],expected_schema_version=2)
    path.unlink()
    with pytest.raises(DataValidationError,match="unavailable"):
        snapshot.load_synthetic_snapshot(root,data["chart_data_sha256"],expected_schema_version=2)
    (root/"data"/"manifest.json").unlink()
    with pytest.raises(DataValidationError,match="unavailable"):
        snapshot.load_synthetic_snapshot(root,data["chart_data_sha256"],expected_schema_version=2)
    assert snapshot.load_synthetic_snapshot(Path(v1["run_dir"]),v1["chart_data_sha256"])


def test_trusted_digest_cannot_be_self_asserted(tmp_path):
    p = synthetic_v2_payload()
    raw = synthetic_v2_bytes()
    p["charts"]["dlc_cost_comparison"][0]["base_krw"] = 1
    p["charts"]["dlc_cost_comparison"][0]["first_krw"] += 1
    edited = encode(p)
    d = snapshot.write_synthetic_snapshot(edited,tmp_path,"changed",expected_schema_version=2)
    with pytest.raises(DataValidationError,match="trusted handoff"):
        snapshot.load_synthetic_snapshot(Path(d["run_dir"]),sha256_bytes(raw),expected_schema_version=2)


def test_atomic_failure_existing_untouched(tmp_path,monkeypatch):
    raw = synthetic_v2_bytes()
    existing = snapshot.write_synthetic_snapshot(raw,tmp_path,"existing",expected_schema_version=2)
    root = Path(existing["run_dir"])
    before = {p.relative_to(root):p.read_bytes() for p in root.rglob("*") if p.is_file()}
    with pytest.raises(DataValidationError,match="already exists"):
        snapshot.write_synthetic_snapshot(raw,tmp_path,"existing",expected_schema_version=2)
    def fail(*args,**kwargs):
        raise DataValidationError("simulated failure")
    monkeypatch.setattr(snapshot,"load_synthetic_snapshot",fail)
    with pytest.raises(DataValidationError,match="simulated failure"):
        snapshot.write_synthetic_snapshot(raw,tmp_path,"partial",expected_schema_version=2)
    assert {p.name for p in tmp_path.iterdir()} == {"existing"}
    assert before == {p.relative_to(root):p.read_bytes() for p in root.rglob("*") if p.is_file()}



def test_inclusive_budget_count_bounded_by_positive_bins_and_zero():
    p = synthetic_v2_payload()
    # Keep all partitions valid but make the budget count smaller than
    # the known below-threshold positive bins plus observed zeros.
    f = p["charts"]["choice_funnel"]
    f[1].update(selected_count=5, excluded_known_count=4)
    f[2].update(input_count=5, selected_count=3)
    h = p["charts"]["choice_filter_combinations"]
    h[1].update(selected_count=5, excluded_known_count=4)
    h[3].update(selected_count=3, excluded_known_count=5)
    with pytest.raises(DataValidationError,match="budget count impossible"):
        validate_synthetic_v2(p)


def test_price_bin_width_required_in_krw():
    p = synthetic_v2_payload()
    rows = p["charts"]["price_distribution"]
    rows[0]["upper_krw_exclusive"] = 9000
    rows[1]["lower_krw_inclusive"] = 9000
    with pytest.raises(DataValidationError,match="interval"):
        validate_synthetic_v2(p)


def test_inclusive_budget_can_include_boundary_bin():
    p = synthetic_v2_payload()
    bins = p["charts"]["price_distribution"]
    # Move one positive from above the threshold to the boundary bin,
    # allowing either inclusion or exclusion depending on exact price.
    bins[2]["game_count"] = 1
    bins[3]["game_count"] = 0
    validate_synthetic_v2(p)
    f = p["charts"]["choice_funnel"]
    f[1].update(selected_count=7, excluded_known_count=2)
    f[2].update(input_count=7, selected_count=5)
    h=p["charts"]["choice_filter_combinations"]
    h[1].update(selected_count=7,excluded_known_count=2)
    h[3].update(selected_count=5,excluded_known_count=3)
    validate_synthetic_v2(p)
