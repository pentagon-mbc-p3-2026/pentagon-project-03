"""Bind the standalone Kingdom Charts 2 + Choice Dimensions page to the verified local snapshot."""
from base64 import b64decode
import hashlib
import json
from pathlib import Path


PAGE_SHA256 = "720ad247bc1b1d3b2b44c18c94f468a787b18540c3341621e9fe68fe35833a17"


def verified_page(path: Path, manifest: bytes, chart_path: str, data: bytes) -> bytes:
    """Refuse mismatched data without changing the inline scripts or their CSP."""
    page = path.read_bytes()
    marker = b"const modules={},files="
    if page.count(marker) != 1:
        raise ValueError("Kingdom Charts 2 + Choice Dimensions snapshot block missing or ambiguous")
    start = page.index(marker) + len(marker)
    embedded, _ = json.JSONDecoder().raw_decode(page[start:].decode("utf-8"))
    expected = {"data/manifest.json": manifest, "data/" + chart_path: data}
    if not isinstance(embedded, dict) or embedded.keys() != expected.keys():
        raise ValueError("Unexpected Kingdom Charts 2 + Choice Dimensions snapshot paths")
    for name, value in expected.items():
        if b64decode(embedded[name], validate=True) != value:
            raise ValueError(f"Kingdom Charts 2 + Choice Dimensions snapshot mismatch: {name}")
    if hashlib.sha256(page).hexdigest() != PAGE_SHA256:
        raise ValueError("Choice Dimensions HTML differs from the reviewed package")
    return page
