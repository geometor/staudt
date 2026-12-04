# GEOMETOR • staudt

**Synthetic Projective Foundations & Algebra of Throws**: Synchronized 4-Track Bilingual Digital Scriptorium Book Codices and exact symbolic straightedge-only constructive library for **Karl Georg Christian von Staudt (1798–1867)**:

1. **Codex I — *Geometrie der Lage* (Nürnberg: Fr. Korn / Bauer und Raspe, 1847)**:
   - Complete **28-unit** source-first Book Codex (`vorwort`, `inhalt`, `sec_01`–`sec_25`, `anhang`; VI + 216 pp., Arts. 1–360 + *Berichtigung*) deterministically assembled from all **236 archival folio scans** of the Internet Archive witness `geometriederlage00stauuoft` (**221 unique printed pages + 15 documented skipped/rescan leaves**).
   - Emancipation of projective geometry from metric cross-ratios, topological order parity in ray bundles (§§ 1–2, 12), Euler's polyhedron formula (§ 4), ideal elements (§ 5), two-column reciprocity/duality (§ 6), complete quadrangles and Desarguesian uniqueness of the fourth harmonic element (§§ 7–8), the Fundamental Theorem of Projective Geometry (§ 9), involutions (§§ 16–17), polar definitions of conics and quadric surfaces (§§ 18–25), and the metric Appendix (*Anhang*).
2. **Codex II — *Beiträge zur Geometrie der Lage, Zweites Heft* (Nürnberg: Fr. Korn, 1857)**:
   - Synchronized 4-track Book Codex covering *Die Rechnung mit Würfen* (*Algebra of Throws*, §§ 19, 20, 29): constructing projective addition ($X + Y$), projective multiplication ($X \cdot Y$), rational harmonic scales, and intrinsic projective abscissa coordinates purely from complete quadrangles and an unmarked straightedge—without a ruler scale or compass distance.
   - *(Note: Moritz Pasch's 1882 Vorlesungen codex lives in the sibling `geometor/pasch` repository, while `geometor.staudt.pasch` retains the exact symbolic Pasch separation and Euclid `I.16`/`I.21` gap-audit routines.)*

---

## Architectural Invariants

1. **100% Exact Symbolic Algebra & Pure Straightedge Incidence**:
   - Every construction in `src/geometor/staudt/` operates on `Model(..., auto_intersect=False)` over exact SymPy `Integer`, `Rational`, or quadratic/radical number fields ($\mathbb{Q}$, $\mathbb{Q}(\phi)$)—**zero `float` or `sp.Float` approximations**.
   - **Strict Straightedge Purity**: Projective constructions (`quadrangle.py`, `throws.py`) call **zero `model.construct_circle` operations** (`assert_straightedge_only(model)`), working seamlessly both when the horizon point $P_\infty$ is a **finite projective point** on the carrier line and when $P_\infty$ is an **ideal point at infinity**.
2. **100% Source-First Deterministic Assembly (`assemble.py` & `photon-platform/publish`)**:
   - `src/geometor/staudt/assemble.py` (`EDITION_SLUG = "geometrie_der_lage"`, `assemble_edition`) compiles **100% of `docsrc/geometrie_der_lage/`** directly from `resources/geometrie_der_lage/` (`structure_map.json`, `folio_map.json`, `apparatus/title-de.rst`, `folios/0001`–`0236.{png,rst,notes.rst,json}`, `en/`, `summaries/`, `notes/`).
   - Handles all 19 mid-page section splits losslessly via `start_marker`/`end_marker`, heals cross-folio German hyphenation and 2-column `duality-columns` tables, preserves all canonical + legacy Sphinx anchors, emits deterministic **Archival Folio Provenance** tables on every `notes.rst`, and enforces **zero `.. py_file::` and zero inline `.. folio::` directives** in `docsrc/geometrie_der_lage/`.
3. **Strict Historical Text / Executable Code Separation**:
   - Both 4-track Book Codices (`docsrc/geometrie_der_lage/` and `docsrc/beitraege_1857/`) use `:layout: book` across folder-per-unit `index.rst`, `de.rst`, `summary.rst`, and `notes.rst` tracks with standalone `.euclid-graphic` SVGs in `docsrc/_static/figures/` and **zero embedded `py_file` directives**.
   - All executable SymPy constructions and verification scripts live in `src/geometor/staudt/`, `demos/`, `scripts/`, and `tests/`.
4. **100% Public-Domain Archival Provenance**:
   - Primary German witnesses derive strictly from the public-domain 1847 Nuremberg witness (`resources/geometrie_der_lage/folios/`, IA `geometriederlage00stauuoft`, 236 scans) and the 1857/1882 SHA-256 verified texts in `resources/staudt/sources/`. All English translations are original scholarly GEOMETOR translations from the German originals.

---

## Key Modules (`src/geometor/staudt/`)

- `assemble.py`: Source-first Book Codex assembler (`assemble_edition`, `compile_unit_de_body`, `main`) registered with `publish assemble` for `geometrie_der_lage`.
- `projective.py`: Projective cross-ratio abscissae `(Pinf, P0; P1, X)` (both finite horizon and ideal parallel), linear betweenness `is_between`, 4-point cyclic separation `pair_separates`, and `assert_straightedge_only`.
- `quadrangle.py`: `construct_harmonic_fourth_straightedge` (von Staudt 1847 § 8 art. 93) and `verify_quadrangle_independence` proving Desarguesian invariance across distinct auxiliary quadrangles.
- `throws.py`: `construct_von_staudt_addition` (*Beiträge* § 19 arts. 256–267), `construct_von_staudt_multiplication` (§ 20 arts. 268–275), `construct_parallel_straightedge` (Steiner–trapezoid pure straightedge parallel), `construct_harmonic_scale`, and `verify_golden_throw_identity` ($\phi^2 = \phi + 1$ over $\mathbb{Q}(\phi)$).
- `pasch.py`: `demonstrate_pasch_axiom` (Pasch 1882 § 2 *IV. Grundsatz* & *10. Lehrsatz*) and symbolic audits of Euclid `I.16` and `I.21` (`demonstrate_euclid_i16_pasch_gap`, `demonstrate_euclid_i21_pasch_gap`).
- `concordance.py`: Cross-corpus concordance (`euclid`, `elements`, `pappus`, `hilbert`, `bertrand-russell`, `hoenen`, `altshiller-court`, `lemoine`, `codes` `GeoCoq`/`LeanEuclid`) and SHA-256 source witness auditor.
- `render.py` & `cli.py`: Theme-adaptive `.euclid-graphic` SVG generator and `geometor-staudt` CLI (`summary`, `verify`, `build-figures`).

---

## Verification Commands (Offline Python 3.13)

```bash
uv run --directory /home/phi/PROJECTS/geometor/staudt --no-sync pytest
ruff check --no-cache src tests
publish assemble --repo /home/phi/PROJECTS/geometor/staudt --check
publish audit-book --repo /home/phi/PROJECTS/geometor/staudt --strict
publish build --repo /home/phi/PROJECTS/geometor/staudt
```
