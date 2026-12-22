"""End-to-end verification tests for the DoxKitchen Saffron showcase cookbook."""

from __future__ import annotations

import json
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_doxkitchen_sources_complete() -> None:
    expected_imgs = [
        "sourdough.jpg",
        "cardamom-buns.jpg",
        "shakshuka.jpg",
        "dutch-baby.jpg",
        "risotto.jpg",
        "roast-chicken.jpg",
        "miso-eggplant.jpg",
        "butternut-veloute.jpg",
        "broccolini-burrata.jpg",
        "chocolate-torte.jpg",
        "pantry-lemons.jpg",
    ]
    for img in expected_imgs:
        p = ROOT / "source" / "images" / img
        assert p.is_file() and p.stat().st_size > 10_000, f"Missing or tiny image: {p}"


def test_doxkitchen_built_artifacts_if_present() -> None:
    build_dir = ROOT / "build"
    if not (build_dir / "html" / "index.html").is_file():
        return
    idx_payload = json.loads(
        (build_dir / "html" / "_static" / "doxtr-recipes-index.json").read_text(encoding="utf-8")
    )
    assert idx_payload["count"] == 11
    titles = {r["title"] for r in idx_payload["recipes"]}
    assert "Country Sourdough Boule" in titles
    assert "Risotto alla Milanese" in titles
    assert "Baked Shakshuka with Feta & Za'atar" in titles

    # EPUB zero-JS + XML check
    epub_path = build_dir / "epub" / "doxkitchen.epub"
    if epub_path.is_file():
        with zipfile.ZipFile(epub_path) as zf:
            names = set(zf.namelist())
            assert not any(n.endswith(("doxtr-core.js", "doxtr-recipe-calc.js", "doxtr-recipe-finder.js")) for n in names)
            for n in names:
                if n.endswith((".xhtml", ".svg", ".opf", ".xml", ".ncx")):
                    ET.fromstring(zf.read(n))
