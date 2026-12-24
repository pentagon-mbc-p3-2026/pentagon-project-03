"""Local synthetic-only, content-addressed snapshot writer/reader.

No route is mounted in FastAPI. Team-internal payloads are never published here.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import tempfile
from typing import Any
from uuid import uuid4

from .data_loader import (
    DataValidationError, load_verified_json, parse_json_bytes, read_json_file,
    require_digest, sha256_bytes,
)
from .schema_validator import SYNTHETIC_DATE, YEARS, validate_synthetic

MANIFEST_KEYS = {
    "manifest_version", "data_kind", "schema_version", "chart_data_sha256",
    "chart_data_path", "generated_on_kst", "scope", "analytics_zip_sha256",
    "source_integrated_sha256", "publication_approved",
}


def synthetic_bytes() -> bytes:
    counts = (10, 4, 0, 15, 8, 3, 16, 9, 5, 12)
    payload = {
        "schema_version": 1, "project": "PENTAGON", "scope": "synthetic_dev",
        "generated_on_kst": SYNTHETIC_DATE,
        "charts": {"release_candidates": [
            {"year": y, "candidate_count": n, "partial_year": y == 2026}
            for y, n in zip(YEARS, counts)
        ]},
    }
    return _json_bytes(payload)


def _json_bytes(value: dict[str, Any]) -> bytes:
    return (json.dumps(value, ensure_ascii=False, allow_nan=False, indent=2) + "\n").encode("utf-8")


def _validate_profile(obj: object, expected_schema_version: int) -> None:
    """Default to legacy v1; v2 must be explicitly selected by the caller."""
    if type(expected_schema_version) is not int or expected_schema_version not in (1, 2):
        raise DataValidationError("unsupported synthetic schema version")
    if expected_schema_version == 1:
        validate_synthetic(obj)
    else:
        from .schema_v2 import validate_synthetic_v2
        validate_synthetic_v2(obj)


def build_manifest(raw: bytes, *, expected_schema_version: int = 1) -> dict[str, Any]:
    obj = parse_json_bytes(raw)
    _validate_profile(obj, expected_schema_version)
    digest = sha256_bytes(raw)
    return {
        "manifest_version": 1, "data_kind": "synthetic", "schema_version": expected_schema_version,
        "chart_data_sha256": digest, "chart_data_path": f"{digest}/chart_data.json",
        "generated_on_kst": obj["generated_on_kst"], "scope": "synthetic_dev",
        "analytics_zip_sha256": None, "source_integrated_sha256": None,
        "publication_approved": False,
    }


def validate_manifest(value: object, expected_sha256: str, *, expected_schema_version: int = 1) -> str:
    if type(expected_schema_version) is not int or expected_schema_version not in (1, 2):
        raise DataValidationError("unsupported synthetic schema version")
    trusted = require_digest(expected_sha256)
    if type(value) is not dict or set(value) != MANIFEST_KEYS:
        raise DataValidationError("manifest missing/unexpected keys")
    m = value
    if (type(m["manifest_version"]) is not int or m["manifest_version"] != 1
            or type(m["schema_version"]) is not int or m["schema_version"] != expected_schema_version):
        raise DataValidationError("manifest version mismatch")
    if (m["data_kind"] != "synthetic" or m["scope"] != "synthetic_dev"
            or m["generated_on_kst"] != SYNTHETIC_DATE
            or m["analytics_zip_sha256"] is not None
            or m["source_integrated_sha256"] is not None
            or m["publication_approved"] is not False):
        raise DataValidationError("manifest not approved local synthetic profile")
    digest = require_digest(m["chart_data_sha256"])
    if digest != trusted:
        raise DataValidationError("manifest digest differs from trusted handoff")
    if m["chart_data_path"] != f"{digest}/chart_data.json":
        raise DataValidationError("manifest path not exact content-addressed relative path")
    return digest


def _safe_child(root: Path, *parts: str) -> Path:
    if root.is_symlink() or root.is_junction():
        raise DataValidationError("snapshot run symlink/junction forbidden")
    base = root.resolve(strict=True)
    candidate = base.joinpath(*parts)
    cursor = base
    for part in parts:
        cursor = cursor / part
        if cursor.is_symlink() or cursor.is_junction():
            raise DataValidationError("snapshot path symlink/junction forbidden")
    if not candidate.resolve().is_relative_to(base):
        raise DataValidationError("snapshot path escape")
    return candidate


def load_synthetic_snapshot(run_dir: Path, expected_sha256: str, *, expected_schema_version: int = 1) -> dict[str, Any]:
    """Use a trusted handoff hash; manifest alone does not authorize data."""
    run_dir = Path(run_dir)
    try:
        manifest_path = _safe_child(run_dir, "data", "manifest.json")
        manifest = parse_json_bytes(read_json_file(manifest_path))
        digest = validate_manifest(manifest, expected_sha256, expected_schema_version=expected_schema_version)
        payload_path = _safe_child(run_dir, "data", digest, "chart_data.json")
    except OSError as exc:
        raise DataValidationError("snapshot unavailable") from exc
    obj = load_verified_json(payload_path, digest)
    _validate_profile(obj, expected_schema_version)
    if obj["generated_on_kst"] != manifest["generated_on_kst"]:
        raise DataValidationError("manifest/payload date mismatch")
    return obj


def _exclusive_write(path: Path, raw: bytes) -> None:
    with path.open("xb") as handle:
        handle.write(raw)


def write_synthetic_snapshot(raw: bytes, output_root: Path, run_id: str, *, expected_schema_version: int = 1) -> dict[str, Any]:
    """Validate first; stage beside the new run and rename after revalidation.

    Windows target (same volume). Existing run IDs are never changed.
    """
    if type(run_id) is not str or re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,79}", run_id) is None:
        raise DataValidationError("invalid run-id")
    manifest = build_manifest(raw, expected_schema_version=expected_schema_version)
    digest = manifest["chart_data_sha256"]
    output_root = Path(output_root)
    output_root.mkdir(parents=True, exist_ok=True)
    if output_root.is_symlink() or output_root.is_junction():
        raise DataValidationError("snapshot output root symlink/junction forbidden")
    root = output_root.resolve(strict=True)
    target = root / run_id
    if target.exists() or target.is_symlink() or target.is_junction():
        raise DataValidationError("run-id already exists")
    stage = Path(tempfile.mkdtemp(prefix=f".{run_id}-staging-", dir=root))
    data_dir = stage / "data"
    hash_dir = data_dir / digest
    payload_path = hash_dir / "chart_data.json"
    manifest_path = data_dir / "manifest.json"
    try:
        hash_dir.mkdir(parents=True)
        _exclusive_write(payload_path, raw)
        _exclusive_write(manifest_path, _json_bytes(manifest))
        load_synthetic_snapshot(stage, digest, expected_schema_version=expected_schema_version)
        if target.exists() or target.is_symlink() or target.is_junction():
            raise DataValidationError("run-id already exists")
        os.rename(stage, target)  # same-volume, exclusive destination on Windows
    finally:
        # No recursive deletion: remove only the exact files/dirs created here.
        if stage.exists():
            for file in (manifest_path, payload_path):
                if file.is_file() and not file.is_symlink():
                    file.unlink()
            for directory in (hash_dir, data_dir, stage):
                if directory.is_dir() and not directory.is_symlink():
                    directory.rmdir()
    return {"run_id": run_id, "run_dir": str(target), **manifest}


def main() -> None:
    parser = argparse.ArgumentParser(description="Publish synthetic fixture only, locally")
    parser.add_argument("--run-id", default=f"DEV08_03_{SYNTHETIC_DATE.replace('-', '')}_{uuid4().hex[:8]}")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[2] / "reference_packages" / "validation" / "DEV07_08_20261221" / "be-output"
    result = write_synthetic_snapshot(synthetic_bytes(), root, args.run_id)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
