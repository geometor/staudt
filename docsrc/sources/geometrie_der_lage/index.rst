:type: source_record
:author: Karl Georg Christian von Staudt
:year: 1847
:card_image: _static/figures/unit2_complete_quadrangle_harmonic.svg
:description: Complete 236-scan archival witness of von Staudt's 1847 Geometrie der Lage (Nürnberg: Fr. Korn, Internet Archive geometriederlage00stauuoft) compiled deterministically across 28 units and 4 synchronized tracks.

.. _sources-geometrie-der-lage:

======================================
Geometry of Position — Sources & Build
======================================

.. rubric:: Source Provenance & Semantic Assembly — :doc:`Read Geometry of Position </geometrie_der_lage/index>`

The Journey
-----------

*Geometry of Position* (*Geometrie der Lage*, Nürnberg, 1847) is compiled verbatim from all **236 archival scans** of the Public Domain University of Toronto Library witness archived on the Internet Archive as `geometriederlage00stauuoft <https://archive.org/details/geometriederlage00stauuoft>`__ (*Verlag der Friedr. Korn'schen Buchhandlung*, Nürnberg — the Korn'sche issue retaining the original 1847 Bauer und Raspe sheets, VI + 216 pp., Arts. 1–360 plus Author's *Berichtigung*). Notably, von Staudt's 1847 first edition contains **zero printed diagrams**: every theorem, duality proof, involution, conic polarity, and quadric classification is reasoned purely in prose, notation, and two-column reciprocal tables.

Archival Witness Accounting (236 Scans = 221 Printed Pages + 15 Skipped)
------------------------------------------------------------------------

Every scan ``0001.png``–``0236.png`` under ``resources/geometrie_der_lage/folios/`` was visually inspected page-by-page, logged with a per-folio philological note (``<NNNN>.notes.rst``) and graphics manifest (``<NNNN>.json``), and partitioned deterministically in ``structure_map.json``:

* **221 unique printed pages** compiled across **28 units** (*Vorwort* pp. III–IV plus title leaf p. [i], *Inhalt* pp. V–VI, ``§§ 1–25`` pp. 1–203, and *Anhang* pp. 203–216):

  * ``0008`` (leaf 7, unnumbered title leaf p. [i])
  * ``0012``–``0013`` (leaves 11–12, *Vorwort*, pp. III–IV)
  * ``0014``–``0015`` (leaves 13–14, *Inhalt*, pp. V–VI)
  * ``0016``–``0138`` (leaves 15–137, printed pp. 1–123)
  * ``0141``–``0228`` (leaves 140–227, printed pp. 124–211; using clean rescans of pp. 124–125)
  * ``0231``–``0235`` (leaves 230–234, printed pp. 212–216 + *Berichtigung*; using clean captures of pp. 212–213)

* **15 skipped archival, blank, duplicate, or defective-rescan leaves** (``ignored_folios``):

.. list-table:: Excluded & Superseded Scan Ledger (15 Leaves)
   :header-rows: 1
   :widths: 12 12 18 58

   * - Folio
     - IA Leaf
     - Classification
     - Archival Disposition
   * - ``0001``
     - ``n0``
     - Outer backing
     - Dark textured scanner backing / binding surface preceding front cover.
   * - ``0002``
     - ``n1``
     - Library cover
     - University of Toronto cloth front cover (barcode ``3 1761 01080891 3``, call no. ``QA 471 S 8 1847a``).
   * - ``0003``
     - ``n2``
     - Blank pastedown
     - Blank inside front cover / pastedown with right gutter crease.
   * - ``0004``
     - ``n3``
     - Blank flyleaf
     - Blank front flyleaf recto (faint mirrored offset from title leaf).
   * - ``0005``
     - ``n4``
     - Blank flyleaf
     - Blank front flyleaf verso with cloth hinge tape along right gutter.
   * - ``0006``
     - ``n5``
     - Duplicate title
     - Uncropped duplicate capture of the Korn'sche title leaf; superseded by canonical cropped scan ``0008`` (leaf 7).
   * - ``0007``
     - ``n6``
     - Blank leaf
     - Blank verso leaf with cloth hinge preceding canonical title page ``0008``.
   * - ``0009``
     - ``n8``
     - Title verso
     - Unnumbered title-page verso (p. [ii]), blank except University of Toronto Library stamp (``MAR 18 1964``, accession ``887494``).
   * - ``0010``
     - ``n9``
     - Reprint notice
     - 20th-century facsimile notice (*Reproduced by DUOPAGE PROCESS, Micro Photo Division, Bell & Howell Company, Cleveland 12, Ohio*).
   * - ``0011``
     - ``n10``
     - Blank verso
     - Blank verso of the Bell & Howell Duopage reproduction notice leaf.
   * - ``0139``
     - ``n138``
     - Spine-creased rescan (p. 124)
     - Earlier capture of printed p. 124 (§ 16, Arts. 224–225) with narrow vertical spine-gutter softening along the right edge; superseded by clean rescan ``0141`` (leaf 140).
   * - ``0140``
     - ``n139``
     - Spine-creased rescan (p. 125)
     - Earlier capture of printed p. 125 (end of § 16 / start of § 17, Arts. 225–227) with vertical spine-gutter crease along the left edge; superseded by clean rescan ``0142`` (leaf 141).
   * - ``0229``
     - ``n228``
     - Motion-blurred scan
     - Defective capture of a turning leaf over pp. 210/212; clean transcription of p. 212 is taken from ``0231`` (leaf 230).
   * - ``0230``
     - ``n229``
     - Motion-blurred scan
     - Defective capture of a turning leaf partially obscuring p. 213 (Arts. 354–356); clean transcription of p. 213 is taken from ``0232`` (leaf 231).
   * - ``0236``
     - ``n235``
     - Blank flyleaf
     - Blank back flyleaf / endpaper at rear of volume.

Semantic Assembly & Graphics
----------------------------

* **Source-First Deterministic Assembly** — ``src/geometor/staudt/assemble.py`` (invoked via ``publish assemble``) compiles all 28 units across 4 synchronized tracks (EN · DE · Summary · Notes) directly from ``resources/geometrie_der_lage/``, healing cross-folio hyphenation and 2-column ``duality-columns`` tables while cleanly splitting all 19 mid-page section boundaries without duplicating or dropping a single line.
* **Structured Semantic Apparatus** — Prose tracks carry cross-corpus links to definitions, people, primary-source citations, and exact straightedge symbolic modeling studies in ``geometor.staudt``, while every ``notes.rst`` embeds a deterministic **Archival Folio Provenance** table linking each folio to its Internet Archive leaf and GitHub witness files.

.. include:: _stats.rst.inc

Specimen Pages
--------------

* :doc:`Preface (Vorwort) </geometrie_der_lage/vorwort/index>` — August 1847 Erlangen manifesto proclaiming a Geometry of Position independent of measurement (pp. III–IV).
* :doc:`§ 1. Introduction: Bundles of Rays, Angular Spaces & Angular Surfaces </geometrie_der_lage/sec_01/index>` — Opening treatise unit establishing topological order parity in the ray bundle (pp. 1–7, Arts. 1–17).
* :doc:`§ 8. Harmonic Forms </geometrie_der_lage/sec_08/index>` — Metric-free complete-quadrangle construction of the fourth harmonic element (pp. 43–49, Arts. 93–102).
* :doc:`§ 19. Curves & Cones of the Second Order </geometrie_der_lage/sec_19/index>` — Von Staudt's celebrated polar definition of conics and quadric cones (pp. 137–148, Arts. 246–263).

Witnesses & Apparatus
---------------------

Shared omnibus witnesses for this work are listed in the repository :doc:`Sources Hub </sources/index>`; works cited within the text appear in :doc:`Bibliography </bibliography/index>`, and downstream mappings in :doc:`Concordance </concordance/index>`.
