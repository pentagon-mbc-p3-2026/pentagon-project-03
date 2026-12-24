"""Local synthetic v2 preview. No disk exports or external data sources."""
import argparse
import hashlib
import sys
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

sys.dont_write_bytecode = True
from backend.kingdom import verified_page
from backend.snapshot import build_manifest, _json_bytes
from backend.synthetic_v2 import synthetic_v2_bytes

ROOT = Path(__file__).resolve().parent / "frontend"
STATIC = (
    "styles/main.css", "assets/city-hub-v06.png", "assets/pentagon.ico",
    "js/main.js", "js/chart-model.js", "js/data-loader.js", "js/world-model.js",
    "js/world-loader.js", "js/world-charts.js", "compat/handoff.js",
    "compat/snapshot.js", "compat/synthetic-v2.js",
)
TYPES = {".css": "text/css", ".js": "text/javascript", ".png": "image/png",
         ".ico": "image/x-icon"}


def routes(g3=False):
    data = synthetic_v2_bytes()
    manifest = build_manifest(data, expected_schema_version=2)
    raw = _json_bytes(manifest)
    if (manifest["publication_approved"] is not False
            or hashlib.sha256(raw).hexdigest() != "9afdb5b15a60876f684f51c9f26885db175bf68eca974bc936b1855d4c315f78"
            or hashlib.sha256(data).hexdigest() != "8141ee5d10bc0f70d3dabe9a33bd3fa8e30e65b0eb77bb1d2da6ab695bc6fadf"):
        raise ValueError("Unrecognized synthetic snapshot")
    if not g3:
        page = verified_page(ROOT / "kingdom-charts-2.html", raw,
                             manifest["chart_data_path"], data)
        return {"/": ("text/html; charset=utf-8", page)}
    page = (ROOT / "index.html").read_bytes()
    marker = b'<html lang="ko">'
    if page.count(marker) != 1:
        raise ValueError("Check the synthetic preview entry point")
    page = page.replace(marker, b'<html lang="ko" data-snapshot="synthetic-v2">')
    files = {"/": ("text/html; charset=utf-8", page),
             "/data/manifest.json": ("application/json", raw),
             "/data/" + manifest["chart_data_path"]: ("application/json", data)}
    for name in STATIC:
        path = (ROOT / name).resolve()
        if not path.is_relative_to(ROOT):
            raise ValueError(name)
        files["/" + name] = (TYPES[path.suffix], path.read_bytes())
    return files


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-browser", action="store_true")
    parser.add_argument("--g3", action="store_true", help="Open the original modular G3 preview")
    args = parser.parse_args()
    files = routes(g3=args.g3)

    class Preview(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.headers.get("Host") != f"127.0.0.1:{self.server.server_port}":
                return self.send_error(403)
            if self.path not in files:
                return self.send_error(404)
            mime, body = files[self.path]
            self.send_response(200)
            self.send_header("Content-Type", mime)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(body)

    for port in (8080, 8081):
        try:
            server = ThreadingHTTPServer(("127.0.0.1", port), Preview)
            break
        except OSError:
            if port == 8081:
                raise SystemExit("Ports 8080 and 8081 are busy. Close one preview and retry.")
    with server:
        url = f"http://127.0.0.1:{port}/"
        print(url, flush=True)
        if not args.no_browser:
            webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
