# Configuration file for DoxKitchen (Doxtr Saffron Culinary Showcase)

project = "The Saffron Table"
copyright = "2026, DoxKitchen · Doxtr Saffron Showcase"
author = "DoxKitchen Test Kitchen"
version = "0.5.1"
release = "0.5.1"
language = "en"

extensions = [
    "doxtr_theme_saffron",
    "sphinx.ext.todo",
]

exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]
templates_path = ["_templates"]
html_static_path = ["_static"]
html_css_files = ["doxkitchen-downloads.css"]
html_context = {
    "doxkitchen_downloads_enabled": True,
}

# -- Saffron Theme Configuration ---------------------------------------------
doxtr_theme_saffron_unit_system = "original"
doxtr_theme_saffron_decimal_separator = "auto"
doxtr_theme_saffron_smart_units = True
doxtr_theme_saffron_jsonld = True
doxtr_theme_saffron_default_format = "json-ld"
doxtr_theme_saffron_export_jsonld = True
doxtr_theme_saffron_nutrition_mode = "auto"
doxtr_theme_saffron_pantry = "pantry.json"
doxtr_theme_saffron_show_logo = True
doxtr_theme_saffron_native_jsonld = True
doxtr_theme_saffron_contribute_url = "https://github.com/doxtr/doxkitchen"
doxtr_theme_saffron_contribute_branch = "main"
doxtr_theme_saffron_contribute_dir = "source"
doxtr_theme_saffron_cookbook_meta = {
    "title": "The Saffron Table",
    "subtitle": "Seasonal Baking, Weeknight Mains & Pantry Classics — Scalable From Any Ingredient",
    "author": "DoxKitchen Test Kitchen",
    "edition": "0.5",
    "date": "December 2026",
}

html_theme = "doxtr_saffron"
html_theme_options = {
    "repo_url": "https://github.com/doxtr/doxtr-theme-saffron",
    "navigation_depth": 4,
}

epub_theme = "doxtr_epub_saffron"
epub_basename = "doxkitchen"
epub_title = project
epub_author = author
epub_copyright = copyright

latex_documents = [
    (
        "index",
        "doxkitchen.tex",
        project,
        author,
        "manual",
    ),
]
