"""Builds ../index.html (one self-contained file) from src.html and photos/. Run: python3 source/build.py"""
import base64
import re
from pathlib import Path

here = Path(__file__).parent


def photo(match):
    data = (here / "photos" / f"{match[1]}.jpg").read_bytes()
    return "data:image/jpeg;base64," + base64.b64encode(data).decode()


html = re.sub(r"\{\{([\w-]+)\}\}", photo, (here / "src.html").read_text(encoding="utf-8"))
(here.parent / "index.html").write_text(html, encoding="utf-8")
