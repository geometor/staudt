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
