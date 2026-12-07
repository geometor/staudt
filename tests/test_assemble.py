"""Deterministic source-first assembly & archival-coverage tests for ``geometrie_der_lage``."""

from __future__ import annotations

import itertools
import json
import re
from pathlib import Path

from geometor.staudt.assemble import (
    EDITION_SLUG,
    _clean_folio_lines,
    _slice_folio_lines,
    assemble_edition,
    compile_unit_de_body,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
ED_DIR = REPO_ROOT / "resources" / EDITION_SLUG
BOOK_DOCSRC = REPO_ROOT / "docsrc" / EDITION_SLUG


def _load_structure_map() -> dict:
    return json.loads((ED_DIR / "structure_map.json").read_text(encoding="utf-8"))


def test_structure_map_covers_all_236_scans() -> None:
    """Verify structure_map.json partitions all 236 IA scans into 221 printed pages + 15 skipped."""
    smap = _load_structure_map()
    assert smap["edition"] == EDITION_SLUG
    assert smap["total_scans"] == 236

    units = smap["units"]
    assert len(units) == 28
    assert [u["slug"] for u in units] == [
        "vorwort",
        "inhalt",
        *(f"sec_{i:02d}" for i in range(1, 26)),
        "anhang",
    ]

    disk_scans = {p.stem for p in (ED_DIR / "folios").glob("[0-9][0-9][0-9][0-9].png")}
    assert len(disk_scans) == 236

    ignored = set(smap["ignored_folios"])
    assert len(ignored) == 15

    unit_folios = {fid for u in units for fid in u["folios"]}
    assert len(unit_folios) == 221
    assert unit_folios.isdisjoint(ignored)
    assert unit_folios | ignored == disk_scans

    # Every content folio must have .png, non-empty .rst, .notes.rst, and .json
    for fid in sorted(unit_folios):
        for suffix in (".png", ".rst", ".notes.rst", ".json"):
            assert (ED_DIR / "folios" / f"{fid}{suffix}").is_file(), f"Missing {fid}{suffix}"


def test_mid_page_section_splits_are_lossless() -> None:
    """Verify every shared boundary folio partitions without duplicating or dropping lines."""
    smap = _load_structure_map()
    units = smap["units"]
    checked_shared: set[str] = set()

    for prev_u, next_u in itertools.pairwise(units):
        if prev_u["folios"][-1] != next_u["folios"][0]:
            continue
        shared_fid = next_u["folios"][0]
        checked_shared.add(shared_fid)
        raw = _clean_folio_lines((ED_DIR / "folios" / f"{shared_fid}.rst").read_text("utf-8"))
        head = _slice_folio_lines(raw, end_marker=prev_u["end_marker"])
        tail = _slice_folio_lines(raw, start_marker=next_u["start_marker"])

        raw_content = [
            ln for ln in raw if ln.strip() and not re.fullmatch(r"-{4,}", ln.strip())
        ]
        rejoined = [
            ln for ln in (*head, *tail) if ln.strip() and not re.fullmatch(r"-{4,}", ln.strip())
        ]
        assert rejoined == raw_content, f"Lossy or duplicate split on folio {shared_fid}"

    # Spot-check key boundary folios called out in archival spec
    for key_fid in ("0022", "0033", "0038", "0142", "0213", "0220"):
        assert key_fid in checked_shared


def test_duality_tables_and_cross_folio_healing() -> None:
    """Verify cross-folio duality tables, braced math, and German hyphen healing compile cleanly."""
    smap = _load_structure_map()
    by_slug = {u["slug"]: u for u in smap["units"]}
    folios_dir = ED_DIR / "folios"

    # inhalt merges 0014 + 0015 into a single list-table covering §. 1. through Anhang
    inhalt_de = compile_unit_de_body(by_slug["inhalt"], folios_dir)
    assert inhalt_de.count(".. list-table::") == 1
    assert "§. 1." in inhalt_de
    assert "Anhang" in inhalt_de

    # sec_06 heals hyphenated dual-column split across 0045 -> 0046 ("be-" + "findlichen")
    sec_06_de = compile_unit_de_body(by_slug["sec_06"], folios_dir)
    assert "befindlichen Punkt" in sec_06_de
    assert ":class: duality-columns" in sec_06_de

    # anhang heals dual-column split across 0234 -> 0235 ("Te-" + "traeders") + keeps Berichtigung
    anhang_de = compile_unit_de_body(by_slug["anhang"], folios_dir)
    assert "Tetraeders" in anhang_de
    assert "**Berichtigung.**" in anhang_de


def test_cold_rebuild_matches_committed_docsrc_byte_for_byte(tmp_path: Path) -> None:
    """Verify a fresh cold rebuild into tmp_path matches docsrc/geometrie_der_lage/ identically."""
    tmp_repo = tmp_path / "staudt"
    (tmp_repo / "resources").mkdir(parents=True)
    (tmp_repo / "resources" / EDITION_SLUG).symlink_to(ED_DIR)
    (tmp_repo / "docsrc").mkdir()

    res = assemble_edition(tmp_repo, write=True)
    assert res["ok"] is True
    assert res["audit_ok"] is True
    assert res["units_count"] == 28
    assert res["diffs"] == []

    rebuilt_root = tmp_repo / "docsrc" / EDITION_SLUG
    rebuilt_files = sorted(
        p.relative_to(rebuilt_root).as_posix()
        for p in rebuilt_root.rglob("*")
        if p.is_file()
    )
    committed_files = sorted(
        p.relative_to(BOOK_DOCSRC).as_posix()
        for p in BOOK_DOCSRC.rglob("*")
        if p.is_file()
    )
    assert rebuilt_files == committed_files

    for rel in rebuilt_files:
        assert (rebuilt_root / rel).read_bytes() == (BOOK_DOCSRC / rel).read_bytes(), (
            f"Byte mismatch on cold rebuild: {rel}"
        )


def test_assemble_edition_check_mode_clean() -> None:
    """Verify assemble_edition(REPO_ROOT, write=False) reports diffs == [] and audit_ok is True."""
    res_write_false = assemble_edition(REPO_ROOT, write=False)
    assert res_write_false["audit_ok"] is True
    assert res_write_false["diffs"] == []
    assert res_write_false["ok"] is True

    res_check_true = assemble_edition(REPO_ROOT, check=True)
    assert res_check_true["audit_ok"] is True
    assert res_check_true["diffs"] == []
    assert res_check_true["ok"] is True


def test_docsrc_geometrie_der_lage_purity() -> None:
    """Verify zero .. py_file:: and zero .. folio:: directives anywhere in docsrc/geometrie_der_lage/."""
    rst_files = sorted(BOOK_DOCSRC.rglob("*.rst"))
    assert len(rst_files) >= 115  # index + title-de + summary + 28 units * 4 tracks
    for rst_path in rst_files:
        text = rst_path.read_text(encoding="utf-8")
        rel = rst_path.relative_to(REPO_ROOT).as_posix()
        assert ".. py_file::" not in text, f"Forbidden .. py_file:: found in {rel}"
        assert ".. folio::" not in text, f"Forbidden inline .. folio:: found in {rel}"


def _extract_h1(path: Path) -> str:
    lines = path.read_text(encoding="utf-8").splitlines()
    for i in range(len(lines) - 1):
        if lines[i].strip() and re.fullmatch(r"={3,}", lines[i + 1].strip()):
            return lines[i].strip()
    raise AssertionError(f"No H1 heading found in {path}")


def _assert_all_heading_underlines_valid(path: Path) -> None:
    heading_chars = set("=-~^\"+#*`")
    lines = path.read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(lines):
        cur = lines[i].strip()
        if (
            i + 2 < len(lines)
            and len(cur) >= 3
            and len(set(cur)) == 1
            and cur[0] in heading_chars
            and lines[i + 1].strip()
            and set(lines[i + 2].strip()) == {cur[0]}
        ):
            title = lines[i + 1].strip()
            assert len(cur) >= len(title), f"Short overline in {path}:{i + 2}: {title!r}"
            assert len(lines[i + 2].strip()) >= len(title), (
                f"Short underline in {path}:{i + 2}: {title!r}"
            )
            i += 3
            continue
        if (
            i + 1 < len(lines)
            and cur
            and not lines[i].startswith((" ", "\t", "..", ":"))
            and len(lines[i + 1].strip()) >= 3
            and len(set(lines[i + 1].strip())) == 1
            and lines[i + 1].strip()[0] in heading_chars
        ):
            assert len(lines[i + 1].strip()) >= len(cur), (
                f"Short underline in {path}:{i + 1}: {cur!r}"
            )
            i += 2
            continue
        i += 1


def test_title_parity_and_heading_hygiene_across_both_books() -> None:
    """Verify authentic 1847/1857 title parity, clean summaries/notes, and valid RST underlines."""
    forbidden_h1_tokens = (
        ":math:",
        "(Vorwort)",
        "(Inhalt)",
        "(Anhang)",
        "(Deutsch",
        "(Art.",
        "(arts.",
        "(Duality)",
        "(Cusps",
        "(1847)",
        "(1857)",
    )
    forbidden_allcaps_prefixes = ("SUMMARY:", "NOTES:", "CRITICAL NOTES:", "APPENDIX:")

    for book_name in ("geometrie_der_lage", "beitraege_1857"):
        book_dir = REPO_ROOT / "docsrc" / book_name
        for rst_path in sorted(book_dir.rglob("*.rst")):
            _assert_all_heading_underlines_valid(rst_path)
            h1 = _extract_h1(rst_path)
            rel = rst_path.relative_to(REPO_ROOT).as_posix()
            for token in forbidden_h1_tokens:
                assert token not in h1, f"Forbidden token {token!r} in H1 of {rel}: {h1!r}"
            for prefix in forbidden_allcaps_prefixes:
                assert not h1.startswith(prefix), (
                    f"Legacy ALL-CAPS prefix {prefix!r} in H1 of {rel}: {h1!r}"
                )

    # Book 1: geometrie_der_lage (1847) — primary-source witness parity across all 28 units
    smap = _load_structure_map()
    assert _extract_h1(BOOK_DOCSRC / "summary.rst") == "Summary: Geometry of Position"
    assert _extract_h1(BOOK_DOCSRC / "vorwort" / "index.rst") == "Preface"
    assert _extract_h1(BOOK_DOCSRC / "vorwort" / "de.rst") == "Vorwort"
    assert _extract_h1(BOOK_DOCSRC / "inhalt" / "index.rst") == "Contents"
    assert _extract_h1(BOOK_DOCSRC / "inhalt" / "de.rst") == "Inhalt"
    assert _extract_h1(BOOK_DOCSRC / "anhang" / "index.rst") == "Appendix"
    assert _extract_h1(BOOK_DOCSRC / "anhang" / "de.rst") == "Anhang"
    assert _extract_h1(BOOK_DOCSRC / "sec_06" / "index.rst") == "§ 6. The Law of Reciprocity"
    assert (
        _extract_h1(BOOK_DOCSRC / "sec_07" / "index.rst")
        == "§ 7. On n-Gons, n-Edges, etc. in Another Sense"
    )
    assert _extract_h1(BOOK_DOCSRC / "sec_15" / "index.rst") == "§ 15. Elements of Return"
    assert (
        _extract_h1(BOOK_DOCSRC / "sec_21" / "index.rst")
        == "§ 21. On the Number of Common Points & Tangents of Two Curves of the Second Order"
    )

    for unit in smap["units"]:
        slug = unit["slug"]
        if not slug.startswith("sec_"):
            continue
        first_folio = (ED_DIR / "folios" / f"{unit['folios'][0]}.rst").read_text(encoding="utf-8")
        marker = unit["start_marker"]
        witness_line = next(
            (ln.strip() for ln in first_folio.splitlines() if ln.strip().startswith(marker)),
            None,
        )
        assert witness_line is not None, f"Missing marker {marker!r} for {slug}"
        assert _extract_h1(BOOK_DOCSRC / slug / "de.rst") == witness_line

    # Book 2: beitraege_1857 (1857) — authentic Zweites Heft headings
    bdir = REPO_ROOT / "docsrc" / "beitraege_1857"
    assert _extract_h1(bdir / "summary.rst") == "Summary: Contributions to the Geometry of Position"
    expected_beitraege = {
        "sec_19": ("§ 19. Sums of Throws", "§. 19. Summen von Würfen."),
        "sec_20": ("§ 20. Products of Throws", "§. 20. Produkte aus Würfen."),
        "sec_29": ("§ 29. On Abscissae", "§. 29. Von den Abscissen."),
    }
    for slug, (exp_en, exp_de) in expected_beitraege.items():
        assert _extract_h1(bdir / slug / "index.rst") == exp_en
        assert _extract_h1(bdir / slug / "de.rst") == exp_de
        assert _extract_h1(bdir / slug / "summary.rst") == f"Summary: {exp_en}"
        assert _extract_h1(bdir / slug / "notes.rst") == f"Critical Notes: {exp_en}"


def test_provenance_colophon_and_sources_hygiene_across_both_books() -> None:
    """Verify render_provenance_colophon across all 31 unit notes.rst and zero _stats.rst.inc."""
    gdl_notes = sorted((REPO_ROOT / "docsrc" / "geometrie_der_lage").glob("*/notes.rst"))
    b1857_notes = sorted((REPO_ROOT / "docsrc" / "beitraege_1857").glob("*/notes.rst"))
    assert len(gdl_notes) == 28
    assert len(b1857_notes) == 3

    for notes_path in [*gdl_notes, *b1857_notes]:
        text = notes_path.read_text(encoding="utf-8")
        rel = notes_path.relative_to(REPO_ROOT).as_posix()
        assert ".. container:: provenance-colophon" in text, f"Missing colophon in {rel}"
        assert "**Archival Provenance:**" in text, f"Missing provenance line in {rel}"
        assert "Archival Folio Provenance" not in text, f"Legacy provenance table in {rel}"

    stats_files = list((REPO_ROOT / "docsrc" / "sources").rglob("_stats.rst.inc"))
    assert stats_files == [], f"Unexpected _stats.rst.inc files found: {stats_files}"
