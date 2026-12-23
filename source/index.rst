*****************
The Saffron Table
*****************

Seasonal baking, vibrant weeknight mains, slow Sunday braises, and pantry
classics — curated in an editorial cookbook where **every ingredient quantity
is live-editable**. Short on eggs? Half-bag of flour left? Just type what you
have into any ingredient field (using `.` or `,`, or even another unit like
*750 g* inside a *1 kg* field) and the entire recipe recalculates instantly.
Every dish is stored in the open `schema.org/Recipe <https://schema.org/Recipe>`_
JSON-LD standard and includes a downloadable ``.jsonld`` file for easy sharing.
Recipes without manual nutrition facts are calculated automatically offline from
their ingredients using a bundled USDA FoodData Central base catalog plus
project ``pantry.json`` overrides — inspect or adjust any ingredient live in the
nutrition card, or import USDA FoodData Central, BLS 4.0, or Open Food Facts
data with ``doxtr-saffron nutrition``.
To copy, tweak, or add your own dish, click **Remix** on any recipe (or drag the
browser bookmarklet inside **Remix → Import** to pull a recipe from any blog),
or run ``doxtr-saffron recipe import`` / ``fork`` and drop the ``.jsonld`` file
straight into any chapter folder — no ``.rst`` wrapper needed.

.. recipe-index::
   :title: Find Your Next Dish
   :columns: 3

.. only:: html and not epub

   .. rubric:: Offline & Printable Editions

   Review **The Saffron Table** in light/dark LuaLaTeX PDF or zero-JS EPUB3 editions built with the Saffron renderers.

   .. raw:: html

      <div class="dox-download-grid" role="region" aria-label="Downloadable cookbook editions">
        <a class="dox-download-card" href="_static/downloads/doxkitchen-light.pdf" download>
          <span class="dox-download-badge">PDF</span>
          <strong>Light Edition</strong>
          <span class="dox-download-meta">Printable warm parchment LuaLaTeX cookbook</span>
        </a>
        <a class="dox-download-card" href="_static/downloads/doxkitchen-dark.pdf" download>
          <span class="dox-download-badge">PDF</span>
          <strong>Dark Edition</strong>
          <span class="dox-download-meta">Low-glare espresso LuaLaTeX cookbook</span>
        </a>
        <a class="dox-download-card" href="_static/downloads/doxkitchen.epub" download>
          <span class="dox-download-badge">EPUB3</span>
          <strong>Adaptive Edition</strong>
          <span class="dox-download-meta">Auto light/dark zero-JS e-reader edition</span>
        </a>
        <a class="dox-download-card" href="_static/downloads/doxkitchen-light.epub" download>
          <span class="dox-download-badge">EPUB3</span>
          <strong>Light Edition</strong>
          <span class="dox-download-meta">Explicit light palette EPUB3 package</span>
        </a>
        <a class="dox-download-card" href="_static/downloads/doxkitchen-dark.epub" download>
          <span class="dox-download-badge">EPUB3</span>
          <strong>Dark Edition</strong>
          <span class="dox-download-meta">Explicit dark palette EPUB3 package</span>
        </a>
        <a class="dox-download-card dox-download-card-meta" href="_static/downloads/artifacts.json" download>
          <span class="dox-download-badge">JSON</span>
          <strong>Checksums Manifest</strong>
          <span class="dox-download-meta">SHA-256 digests and file sizes</span>
        </a>
      </div>

.. toctree::
   :maxdepth: 2
   :caption: Chapters

   bread-baking/index
   breakfast/index
   mains/index
   soups-salads/index
   desserts-pantry/index
