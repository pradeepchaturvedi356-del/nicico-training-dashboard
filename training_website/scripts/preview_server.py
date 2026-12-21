"""Serve redesign_preview/ at / and fall back to site/ for /uploads/ and /assets/."""

import http.server
import mimetypes
import socketserver
from pathlib import Path
from urllib.parse import unquote

PREVIEW_DIR = Path(__file__).resolve().parent
SITE_DIR = PREVIEW_DIR.parent / "site"

mimetypes.add_type("font/ttf", ".ttf")
mimetypes.add_type("font/woff2", ".woff2")
mimetypes.add_type("image/jpeg", ".jpeg")


class PreviewHandler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path: str) -> str:
        clean = unquote(path.split("?", 1)[0].split("#", 1)[0]).lstrip("/")
        if not clean:
            clean = "index.html"
        p = PREVIEW_DIR / clean
        if p.exists():
            return str(p)
        s = SITE_DIR / clean
        if s.exists():
            return str(s)
        return str(p)

    def log_message(self, format: str, *args) -> None:
        pass


with socketserver.TCPServer(("127.0.0.1", 18091), PreviewHandler) as httpd:
    httpd.serve_forever()
