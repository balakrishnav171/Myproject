#!/usr/bin/env python3
"""
Local full app server:
- Serves static frontend from ./web
- Exposes /api/tech_news_function by calling the Azure Function handler directly
"""

import json
import os
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

PROJECT_ROOT = Path(__file__).resolve().parent
WEB_DIR = PROJECT_ROOT / "web"
FUNCTION_DIR = PROJECT_ROOT / "tech_news_function"

sys.path.insert(0, str(FUNCTION_DIR))
from __init__ import main as tech_news_main  # noqa: E402


class LocalHttpRequest:
    def __init__(self, method: str, query: str):
        self.method = method
        parsed = parse_qs(query)
        self.params = {k: v[0] if v else "" for k, v in parsed.items()}


class AppHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB_DIR), **kwargs)

    def _send_json(self, payload: dict, status: int = 200):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/tech_news_function":
            req = LocalHttpRequest("GET", parsed.query)
            try:
                response = tech_news_main(req)
                status = getattr(response, "status_code", 200)
                raw = response.get_body()
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(raw)))
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()
                self.wfile.write(raw)
            except Exception as exc:
                self._send_json({"error": f"Local API bridge failed: {exc}"}, 500)
            return

        # Default: static files from /web
        super().do_GET()


def main():
    port = int(os.getenv("PORT", "8000"))
    server = ThreadingHTTPServer(("0.0.0.0", port), AppHandler)
    print(f"Local app running at http://localhost:{port}")
    print("Routes:")
    print("  /")
    print("  /api/tech_news_function")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
