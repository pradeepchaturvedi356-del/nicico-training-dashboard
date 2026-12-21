"""Simple local HTTP server to browse the offline copy of training.nicico.ir."""

from __future__ import annotations

import functools
import http.server
import mimetypes
import socketserver
import threading
import webbrowser
from pathlib import Path

SITE_DIR = Path(__file__).resolve().parent / "site"

mimetypes.add_type("font/woff2", ".woff2")
mimetypes.add_type("font/woff", ".woff")
mimetypes.add_type("font/ttf", ".ttf")
mimetypes.add_type("image/webp", ".webp")
mimetypes.add_type("image/svg+xml", ".svg")


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args) -> None:
        pass


def main() -> None:
    if not SITE_DIR.exists():
        raise SystemExit(f"Site directory not found: {SITE_DIR}")

    handler = functools.partial(QuietHandler, directory=str(SITE_DIR))
    with socketserver.TCPServer(("127.0.0.1", 0), handler) as httpd:
        port = httpd.server_address[1]
        url = f"http://127.0.0.1:{port}/"
        print(f"Serving offline copy at {url} (Press Ctrl+C to stop)")
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")


if __name__ == "__main__":
    main()
