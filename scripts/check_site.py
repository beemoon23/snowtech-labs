#!/usr/bin/env python3
"""Validate local references and core static assets for the SnowTech website."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "index.html"

class ReferenceParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.references = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for key in ("src", "href"):
            value = attrs.get(key, "")
            if not value or value.startswith(("#", "mailto:", "tel:", "data:", "http://", "https://", "//", "javascript:")):
                continue
            path = urlparse(value).path
            if path:
                self.references.append(path)

def main():
    if not HTML.is_file():
        raise SystemExit("ERROR: index.html is missing")
    parser = ReferenceParser()
    parser.feed(HTML.read_text(encoding="utf-8"))
    missing = [ref for ref in parser.references if not (ROOT / ref.lstrip("/")).is_file()]
    if missing:
        for ref in missing:
            print(f"ERROR: missing local reference: {ref}")
        raise SystemExit(1)

    svg_files = [
        ROOT / "assets/snowflake.svg",
        ROOT / "assets/snow-mascot.svg",
        ROOT / "assets/logo-lockup.svg",
        ROOT / "assets/snowflake-mono.svg",
        ROOT / "assets/favicon.svg",
    ]
    for svg in svg_files:
        if not svg.is_file():
            raise SystemExit(f"ERROR: required asset missing: {svg.relative_to(ROOT)}")
        try:
            ET.parse(svg)
        except ET.ParseError as exc:
            raise SystemExit(f"ERROR: invalid SVG {svg.relative_to(ROOT)}: {exc}")

    print(f"OK: {len(parser.references)} local HTML references resolved")
    print(f"OK: {len(svg_files)} SVG assets are well-formed")

if __name__ == "__main__":
    main()
