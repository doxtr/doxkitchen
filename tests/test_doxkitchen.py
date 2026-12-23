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
        "spaghetti-bolognese.jpg",
        "roast-chicken.jpg",
        "miso-eggplant.jpg",
        "butternut-veloute.jpg",
        "broccolini-burrata.jpg",
        "chocolate-torte.jpg",
        "hildabroetchen.jpg",
        "pantry-lemons.jpg",
    ]
    for img in expected_imgs:
        p = ROOT / "source" / "images" / img
        assert p.is_file() and p.stat().st_size > 10_000, f"Missing or tiny image: {p}"

    jsonld_files = sorted((ROOT / "source").rglob("*.jsonld"))
    assert len(jsonld_files) == 13, f"Expected 13 .jsonld source recipes, got {len(jsonld_files)}"
    rst_files = sorted(p.relative_to(ROOT / "source").as_posix() for p in (ROOT / "source").rglob("*.rst"))
    assert rst_files == [
        "bread-baking/index.rst",
        "breakfast/index.rst",
        "desserts-pantry/index.rst",
        "index.rst",
        "mains/index.rst",
        "soups-salads/index.rst",
    ], f"Expected zero redundant recipe .rst wrappers, got: {rst_files}"
    for jf in jsonld_files:
        data = json.loads(jf.read_text(encoding="utf-8"))
        assert data.get("@type") == "Recipe", f"Invalid @type in {jf}"
        assert "schema.org" in str(data.get("@context", "")), f"Missing schema.org @context in {jf}"
        assert data.get("recipeIngredient"), f"Missing ingredients in {jf}"
        assert data.get("recipeInstructions"), f"Missing instructions in {jf}"


def test_doxkitchen_built_artifacts_if_present() -> None:
    build_dir = ROOT / "build"
    if not (build_dir / "html" / "index.html").is_file():
        return
    idx_payload = json.loads(
        (build_dir / "html" / "_static" / "doxtr-recipes-index.json").read_text(encoding="utf-8")
    )
    assert idx_payload["count"] == 13
    titles = {r["title"] for r in idx_payload["recipes"]}
    assert "Country Sourdough Boule" in titles
    assert "Risotto alla Milanese" in titles
    assert "Spaghetti Bolognese" in titles
    assert "Baked Shakshuka with Feta & Za'atar" in titles
    assert "Hildabrötchen" in titles

    # Exported JSON-LD download files for every recipe + schema.org/Recipe link
    recipes_dir = build_dir / "html" / "_static" / "recipes"
    for rec in idx_payload["recipes"]:
        rid = rec["id"]
        jf = recipes_dir / f"{rid}.jsonld"
        assert jf.is_file(), f"Missing exported JSON-LD: {jf}"
        exported = json.loads(jf.read_text(encoding="utf-8"))
        assert exported.get("@type") == "Recipe"
        page = build_dir / "html" / f"{rec['docname']}.html"
        page_txt = page.read_text(encoding="utf-8")
        assert f"{rid}.jsonld" in page_txt
        assert "data-saffron-download-jsonld" in page_txt
        assert f'data-saffron-remix-recipe="{rid}"' in page_txt
        assert "doxtr-remix-modal" in page_txt
        assert "doxtr-recipe-remix.js" in page_txt
        assert "https://github.com/doxtr/doxkitchen" in page_txt
        assert "https://schema.org/Recipe" in page_txt

    # Downloads links + Service Worker on HTML root
    assert (build_dir / "html" / "doxtr-saffron-sw.js").is_file()
    idx_html = (build_dir / "html" / "index.html").read_text(encoding="utf-8")
    for fname in (
        "doxkitchen-light.pdf",
        "doxkitchen-dark.pdf",
        "doxkitchen.epub",
        "doxkitchen-light.epub",
        "doxkitchen-dark.epub",
    ):
        assert f"_static/downloads/{fname}" in idx_html
        assert (build_dir / "html" / "_static" / "downloads" / fname).is_file()
    spag_html = (build_dir / "html" / "mains" / "spaghetti-bolognese.html").read_text(encoding="utf-8")
    assert "../_static/downloads/doxkitchen-light.pdf" in spag_html
    assert "152 kcal" in spag_html
    assert "data-saffron-nutr-breakdown" in spag_html

    # Preserved Lemons & Salsa Verde + Hildabrötchen have NO manual nutrition block -> auto-calculated!
    pl_html = (build_dir / "html" / "desserts-pantry" / "preserved-lemons-salsa-verde.html").read_text(encoding="utf-8")
    assert "data-saffron-nutrition" in pl_html
    assert "data-saffron-nutr-source" in pl_html
    assert "data-saffron-nutr-breakdown" in pl_html
    pl_jsonld = json.loads((recipes_dir / "preserved-lemons-salsa-verde.jsonld").read_text(encoding="utf-8"))
    assert pl_jsonld.get("nutrition", {}).get("@type") == "NutritionInformation"
    assert "calories" in pl_jsonld["nutrition"].get("calories", "")
    assert any(p.get("name") == "nutritionSource" for p in pl_jsonld.get("additionalProperty", []))

    hilda_html = (build_dir / "html" / "desserts-pantry" / "hildabroetchen.html").read_text(encoding="utf-8")
    assert "Hildabrötchen" in hilda_html
    assert "data-saffron-nutrition" in hilda_html
    assert "data-saffron-nutr-breakdown" in hilda_html
    hilda_jsonld = json.loads((recipes_dir / "hildabroetchen.jsonld").read_text(encoding="utf-8"))
    assert hilda_jsonld.get("nutrition", {}).get("@type") == "NutritionInformation"
    assert "calories" in hilda_jsonld["nutrition"].get("calories", "")

    # EPUB zero-JS + XML + per-100g check
    epub_path = build_dir / "epub" / "doxkitchen.epub"
    if epub_path.is_file():
        with zipfile.ZipFile(epub_path) as zf:
            names = set(zf.namelist())
            assert not any(
                n.endswith(
                    (
                        "doxtr-core.js",
                        "doxtr-recipe-calc.js",
                        "doxtr-kitchen-timers.js",
                        "doxtr-nutrition-mix.js",
                        "doxtr-saffron-sw.js",
                        "doxtr-recipe-finder.js",
                        "doxtr-recipe-remix.js",
                    )
                )
                for n in names
            )
            for n in names:
                if n.endswith((".xhtml", ".svg", ".opf", ".xml", ".ncx")):
                    ET.fromstring(zf.read(n))
            spag_xhtml = next(
                zf.read(n).decode("utf-8") for n in names if n.endswith("spaghetti-bolognese.xhtml")
            )
            assert "data-saffron-remix-recipe" not in spag_xhtml
            assert "doxtr-remix-modal" not in spag_xhtml
            assert "Per 100 g (mixed)" in spag_xhtml
            assert "152 kcal" in spag_xhtml
            pl_xhtml = next(
                zf.read(n).decode("utf-8") for n in names if n.endswith("preserved-lemons-salsa-verde.xhtml")
            )
            assert "Per 100 g (mixed)" in pl_xhtml
            assert "Auto-calculated from ingredients" in pl_xhtml
            hilda_xhtml = next(
                zf.read(n).decode("utf-8") for n in names if n.endswith("hildabroetchen.xhtml")
            )
            assert "Hildabrötchen" in hilda_xhtml
            assert "Per 100 g (mixed)" in hilda_xhtml
            assert "Auto-calculated from ingredients" in hilda_xhtml
