=========
Changelog
=========

0.2.2 (2026-12-07)
==================

* **Fixed**: Lazy-load ``assemble_edition`` via PEP 562 ``__getattr__`` in ``geometor.staudt.__init__`` so importing ``geometor.staudt`` in Sphinx ``docsrc/conf.py`` on GitHub Actions does not eagerly pull in build-time ``photon_platform.publish.folio_assemble`` helpers.

0.2.1 (2026-12-06)
==================

* **Publication-Grade Title & Track-Language Parity**: Verified all 28 units of *Geometrie der Lage* (1847) directly against 300-DPI scans and all 3 units of *Beiträge zur Geometrie der Lage* (1857) against the 1857 TOC/witness, trimming parenthetical/editorial glosses (`Preface (Vorwort)` → `Preface`, `Table of Contents (Inhalt)` → `Contents`, `Appendix: Metric Properties... (Anhang)` → `Appendix`, `§ 6`, `§ 7`, `§ 15`, `§ 21`), restoring von Staudt's exact 1857 *Beiträge* headings (`§. 19. Summen von Würfen.` / `§ 19. Sums of Throws`, `§. 20. Produkte aus Würfen.` / `§ 20. Products of Throws`, `§. 29. Von den Abscissen.` / `§ 29. On Abscissae`), and moving trimmed topical glosses cleanly into ``:excerpt:`` cards and ``.. rubric::`` headers inside ``summary.rst`` and ``notes.rst``.
* **Provenance Colophon & Hygiene**: Upgraded ``src/geometor/staudt/assemble.py`` to use shared ``render_provenance_colophon`` across both books, preserved clean ``docsrc/sources/`` without ``_stats.rst.inc``, fixed ``§ 8``/``§ 9`` highlight labels in ``docsrc/index.rst``, and added title-parity & colophon regression tests in ``tests/test_assemble.py``.
* **Verification**: Passed ``publish assemble --check`` (``diffs=[]``), ``publish audit-book --strict`` (``0`` errors/warnings), ``publish folio-links`` (1079/1079 badges resolved), ``pytest`` (23 passed), ``ruff`` (``0`` issues), title-parity validation (``0`` issues), and ``publish build --clean`` (``0`` warnings).

0.2.0 (2026-12-04)
==================

* **Complete 1847 Archival Folio Witness (236 Scans)**: Ingested and visually transcribed all 236 scans of Karl Georg Christian von Staudt's *Geometrie der Lage* (Nürnberg: Fr. Korn, 1847; Internet Archive ``geometriederlage00stauuoft``, University of Toronto Library) into ``resources/geometrie_der_lage/folios/`` (**221 unique printed pages** across 28 units + **15 documented skipped/rescan leaves**).
* **Deterministic Source-First Assembler (``geometor.staudt.assemble``)**: Added ``src/geometor/staudt/assemble.py`` (``EDITION_SLUG = "geometrie_der_lage"``, ``assemble_edition``) compiling 100% of ``docsrc/geometrie_der_lage/`` directly from ``resources/geometrie_der_lage/``—Book Root ``.. collection::`` container, 28-unit German ``title-de.rst``, book-root ``summary.rst``, and all 28 units (*Vorwort*, *Inhalt*, §§ 1–25, *Anhang*, Arts. 1–360 + *Berichtigung*) across 4 synchronized tracks (``index.rst``, ``de.rst``, ``summary.rst``, ``notes.rst``) with lossless mid-page section splitting, cross-folio German hyphenation and 2-column ``duality-columns`` table merging, preserved canonical + legacy anchors, and deterministic **Archival Folio Provenance** tables.
* **Book Codex Audit Compliance (``beitraege_1857`` & Sources)**: Added ``docsrc/beitraege_1857/summary.rst``, synchronized book-root track tabs and hidden toctree, added curated ``:excerpt:`` fields across ``beitraege_1857/sec_{19,20,29}``, and documented the 236-scan archival provenance and 15-leaf skip/rescan ledger in ``docsrc/sources/``.
* **Regression Test Suite (``tests/test_assemble.py``)**: Added deterministic tests verifying 236-scan partitioning, lossless mid-page boundary splits, cross-folio duality-table healing, byte-for-byte cold rebuild parity, ``--check`` dry-run cleanliness, and zero ``.. py_file::`` / ``.. folio::`` directives.

0.1.5 (2026-11-15)
==================

* Rebuilt codex documentation with ``photon-platform/publish`` ``v0.4.6`` so every inline ``.euclid-graphic`` SVG carries explicit ``viewBox`` pixel dimensions, per-diagram scoped ``<style>`` rules, and Nocturnal Codex dark/light theme parity.

0.1.4 (2026-11-15)
==================

- Ensure canonical GEOMETOR ``logo.png`` and ``favicon.ico`` brand assets are provisioned in ``docsrc/_static/`` and rendered in site headers and browser tabs.

0.1.3 (2026-11-14)
==================

- Standardized top-level ``About`` page (``docsrc/about/index.rst`` promoted to top header ``:order: 10``) with the three-pillar GEOMETOR semantic-extraction mission and archival provenance; retired ``docsrc/mission/`` stubs cleanly into Home and ``About``.

0.1.2 (2026-11-14)
==================

* Standardized Book Title Page with publication metadata, reading instructions, and structured navigation.
* Added top-level Header Navigation (``Book``, ``People``, ``Bibliography``, ``Usage``) and dedicated Reader's Guide (``docsrc/usage/``).
* Enhanced ``People`` directory with featured Author and Translator biographical profiles.
* Standardized structural section headings and terminology in English across codex indices.

0.1.1 (2026-11-13)
==================

* **added**: Added track-aware primary-source folio map (``resources/staudt/folio_map.json``) resolving 32/32 folio directives to verified German text loci and source files across *Geometrie der Lage* and *Vorlesungen über neuere Geometrie*.

0.1.0 (2026-11-12)
==================

* **Codex I (*Geometrie der Lage* 1847 & *Beiträge* 1856–1860)**: Synchronized 4-track Bilingual Book Codex (``English · Deutsch · Summary · Notes``) across 4 curated units covering pure projective incidence, complete quadrangles and harmonic conjugates, the Fundamental Theorem and polar conics, and von Staudt's *Rechnung mit Würfen* (*Algebra of Throws*, §§ 19, 20, 29).
* **Codex II (*Vorlesungen über neuere Geometrie* 1882)**: Synchronized 4-track Bilingual Book Codex across 2 curated units covering Pasch's *Grundbegriffe* / *Grundsätze*, linear betweenness (§ 1), Pasch's Line–Triangle Separation Axiom (*IV. Grundsatz* in § 2, p. 21 & *10. Lehrsatz*, p. 25), ideal elements, and the § 12 hypothetico-deductive criterion (pp. 98–100).
* **Exact Symbolic Straightedge-Only Library (``geometor.staudt``)**: Implemented ``construct_harmonic_fourth_straightedge``, ``verify_quadrangle_independence``, ``construct_von_staudt_addition``, ``construct_von_staudt_multiplication``, ``verify_golden_throw_identity``, ``demonstrate_pasch_axiom``, and symbolic Euclid ``I.16`` / ``I.21`` order-gap analyses with zero ``Float`` values and zero compass circles.
* **Visual & Cross-Corpus Apparatus**: Generated 8 theme-adaptive ``.euclid-graphic`` SVGs, 4 runnable ``demos/`` scripts, SHA-256 verified German archival source witnesses, and cross-corpus concordance linking ``euclid``, ``elements``, ``pappus``, ``hilbert``, ``bertrand-russell``, ``hoenen``, ``altshiller-court``, ``lemoine``, and ``codes`` (``GeoCoq`` / ``LeanEuclid``).

