# -*- coding: utf-8 -*-
"""Compile cms_deploy/static_analytics_dashboard.html into analytics_bundles/dash_app.js and run Esprit hygiene checks."""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC_HTML = ROOT / "cms_deploy" / "static_analytics_dashboard.html"
OUT_JS = ROOT / "cms_deploy" / "analytics_bundles" / "dash_app.js"
HEADER = (
    "/* NICICO Sarcheshmeh Training Analytics Dashboard 1405 v2.7 "
    "(Exact Local Parity: Employees Default + Class-Level Evals + Teacher Summary + Session Ceiling) */\n"
)


def main():
    txt = SRC_HTML.read_text(encoding="utf-8")
    m_style = re.search(r"<style[^>]*>(.*?)</style>", txt, re.S)
    m_script = re.search(r"<script[^>]*>(.*?)</script>", txt, re.S)
    if not m_style or not m_script:
        raise RuntimeError("Missing <style> or <script> block in static_analytics_dashboard.html")

    css = m_style.group(1)
    js_body = m_script.group(1).strip()

    style_loader = (
        "(function () {\n"
        '  if (!document.getElementById("cuAnalyticsStyle")) {\n'
        '    var st = document.createElement("style");\n'
        '    st.id = "cuAnalyticsStyle";\n'
        "    st.textContent = " + json.dumps(css, ensure_ascii=False) + ";\n"
        "    (document.head || document.documentElement).appendChild(st);\n"
        "  }\n"
        "})();\n\n"
    )

    compiled = HEADER + style_loader + js_body + "\n"
    OUT_JS.parent.mkdir(parents=True, exist_ok=True)
    OUT_JS.write_text(compiled, encoding="utf-8", newline="\n")

    checks = {
        "non_bmp": sum(1 for ch in compiled if ord(ch) > 0xFFFF),
        "replacement_char": compiled.count("\uFFFD"),
        "js_backslash_dq": js_body.count('\\"'),
        "js_backslash_sq": js_body.count("\\'"),
        "esprit_literal": len(re.findall(r"esprit", compiled, re.I)),
        "img_src_literal": len(re.findall(r"<img[^>]+src=", js_body, re.I)),
    }
    print(f"Wrote {OUT_JS} ({OUT_JS.stat().st_size} bytes)")
    print("Hygiene:", checks)
    if any(checks.values()):
        print("WARNING: One or more Esprit hygiene checks are non-zero!", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
