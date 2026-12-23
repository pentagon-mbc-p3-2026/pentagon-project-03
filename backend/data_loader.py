"""Strict byte-first JSON loader. No network access, extraction or serving."""
from __future__ import annotations

import hashlib
import json
import math
import re
from pathlib import Path
from typing import Any


class DataValidationError(ValueError):
    """An input must be rejected; never substitute invented values."""


def sha256_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def require_digest(value: object) -> str:
    if type(value) is not str or re.fullmatch(r"[0-9a-f]{64}", value) is None:
        raise DataValidationError("invalid SHA-256: expected 64 lowercase hex characters")
    return value


def verify_sha256(raw: bytes, expected: str) -> str:
    expected = require_digest(expected)
    actual = sha256_bytes(raw)
    if actual != expected:
        raise DataValidationError("SHA-256 mismatch")
    return actual


def _object_pairs(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise DataValidationError("duplicate JSON object key")
        result[key] = value
    return result


def _reject_constant(_: str) -> None:
    raise DataValidationError("non-finite JSON number")


def _finite_float(token: str) -> float:
    value = float(token)
    if not math.isfinite(value):
        raise DataValidationError("non-finite JSON number")
    return value


def parse_json_bytes(raw: bytes) -> dict[str, Any]:
    """Strict UTF-8 JSON object; reject duplicate keys and non-finite numbers."""
    try:
        obj = json.loads(
            raw.decode("utf-8"),
            object_pairs_hook=_object_pairs,
            parse_constant=_reject_constant,
            parse_float=_finite_float,
        )
    except DataValidationError:
        raise
    except (ValueError, UnicodeError, RecursionError) as exc:
        raise DataValidationError("invalid UTF-8/JSON") from exc
    if type(obj) is not dict:
        raise DataValidationError("JSON root must be an object")
    return obj


def read_json_file(path: Path) -> bytes:
    try:
        return path.read_bytes()
    except OSError as exc:
        raise DataValidationError("JSON input unavailable") from exc


def load_verified_json(path: Path, expected_sha256: str) -> dict[str, Any]:
    """Verify the exact bytes read once, then parse those same bytes."""
    raw = read_json_file(path)
    verify_sha256(raw, expected_sha256)
    return parse_json_bytes(raw)
