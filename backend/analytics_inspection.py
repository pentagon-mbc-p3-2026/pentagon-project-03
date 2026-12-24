"""Read-only, frozen Analytics ZIP v1 audit. Never extract or publish team data."""
from __future__ import annotations

from io import BytesIO
from pathlib import Path, PurePosixPath
import stat
from zipfile import BadZipFile, ZipFile

from .data_loader import DataValidationError, parse_json_bytes, verify_sha256
from .schema_validator import ANALYTICS_ROWS, validate_analytics_v1

EXPECTED_ZIP_SIZE = 8758
EXPECTED_ZIP_SHA256 = "b69c7c9eb4f6b5fd349a9f7cddeb49b1ba4fa2ec3ee2bac34a26832b5b267fe4"
EXPECTED_JSON_SIZE = 15308
EXPECTED_JSON_SHA256 = "f2a54c8e1f263b02d5fa820d5c2e40a32bb7ce7202a281adc6857dc65739f23a"
EXPECTED_MEMBERS = {"README.md", "powerbi/PentagonChartData.pq", "chart_data.json",
                    *(f"csv/{name}.csv" for name in ANALYTICS_ROWS)}


def inspect_analytics_zip(path: Path) -> dict:
    try:
        raw = path.read_bytes()
    except OSError as exc:
        raise DataValidationError("Analytics ZIP unavailable") from exc
    if len(raw) != EXPECTED_ZIP_SIZE:
        raise DataValidationError("Analytics ZIP size mismatch")
    verify_sha256(raw, EXPECTED_ZIP_SHA256)
    try:
        with ZipFile(BytesIO(raw)) as archive:
            names = []
            for item in archive.infolist():
                name = item.filename
                path_name = PurePosixPath(name)
                if (not name or "\\" in name or ":" in name or path_name.is_absolute()
                        or any(p in ("", ".", "..") for p in name.split("/"))
                        or item.is_dir() or stat.S_ISLNK(item.external_attr >> 16)):
                    raise DataValidationError("unsafe ZIP member")
                names.append(name)
            if len(names) != len(EXPECTED_MEMBERS) or set(names) != EXPECTED_MEMBERS:
                raise DataValidationError("unexpected/duplicate ZIP member")
            if archive.testzip() is not None:
                raise DataValidationError("ZIP CRC failure")
            payload = archive.read("chart_data.json")
    except (BadZipFile, OSError, RuntimeError) as exc:
        raise DataValidationError("invalid Analytics ZIP") from exc
    if len(payload) != EXPECTED_JSON_SIZE:
        raise DataValidationError("Analytics JSON size mismatch")
    verify_sha256(payload, EXPECTED_JSON_SHA256)
    report = validate_analytics_v1(parse_json_bytes(payload))
    return {
        "zip_size": len(raw), "zip_sha256": EXPECTED_ZIP_SHA256,
        "members": len(names), "crc": "PASS",
        "json_size": len(payload), "json_sha256": EXPECTED_JSON_SHA256,
        "schema_version": 1, "scope": "team_internal",
        "read_only": True, "serving": False, **report,
    }
