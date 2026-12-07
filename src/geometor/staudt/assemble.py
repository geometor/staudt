"""Deterministic source-first Book Codex assembler for von Staudt's *Geometrie der Lage* (Nürnberg, 1847).

Assembles 100% of ``docsrc/geometrie_der_lage/`` directly from ``resources/geometrie_der_lage/``
on every ``publish assemble`` invocation:

- Book Root ``.. collection::`` container page (``index.rst``) from
  ``structure_map.json["collections"]`` via ``sync_collection_containers``
- Authentic 1847 German title page (``title-de.rst``) derived from ``apparatus/title-de.rst``
  with synchronized track metadata and full 28-unit German *Inhaltsverzeichnis*
- Book-root analytical summary (``summary.rst``) compiled from ``summaries/index.rst``
- All 28 treatise units (``vorwort``, ``inhalt``, ``sec_01``–``sec_25``, ``anhang``) across
  4 synchronized tracks:

  - ``index.rst`` (faithful scholarly English translation from ``en/<slug>.rst``)
  - ``de.rst`` (de-paginated diplomatic 1847 German compiled directly from
    ``folios/<NNNN>.rst`` across 221 unique printed pages, with lossless mid-page
    ``start_marker`` / ``end_marker`` splitting, cross-folio prose & hyphenation healing,
    and cross-folio 2-column ``.. list-table::`` duality merging)
  - ``summary.rst`` (analytical summary from ``summaries/<slug>.rst``)
  - ``notes.rst`` (scholarly commentary from ``notes/<slug>.rst`` plus deterministic
    ``provenance-colophon`` via ``render_provenance_colophon`` across both
    ``geometrie_der_lage`` and ``beitraege_1857``)

Usage::

    python -m geometor.staudt.assemble --check
    python -m geometor.staudt.assemble
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

try:
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        audit_edition_structure,
        render_provenance_colophon,
        sync_collection_containers,
    )
except ModuleNotFoundError:  # Fallback to sibling photon-platform/publish checkout
    _publish_src = Path(__file__).resolve().parents[5] / "photon-platform" / "publish" / "src"
    if _publish_src.is_dir() and str(_publish_src) not in sys.path:
        sys.path.insert(0, str(_publish_src))
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        audit_edition_structure,
        render_provenance_colophon,
        sync_collection_containers,
    )

EDITION_SLUG = "geometrie_der_lage"
BOOK_DOCSRC = "geometrie_der_lage"
GH_ORG = "geometor"
GH_REPO = "staudt"
IA_BASE_URL = "https://archive.org/details/geometriederlage00stauuoft"
UNIT_TRACKS = "English: index | German: de | Summary: summary | Notes: notes"
ROOT_TRACKS = "English: index | German: title-de | Summary: summary"
BEITRAEGE_UNITS: tuple[tuple[str, str, str], ...] = (
    ("sec_19", "§ 19", "166"),
    ("sec_20", "§ 20", "174"),
    ("sec_29", "§ 29", "255"),
)

_FOLIO_META_LINE_RE = re.compile(
    r"^:(?:folio|page|section|language|book|title|unit|kind|status|signature):(?:\s|$)"
)
_SOURCE_META_LINE_RE = re.compile(r"^:([a-zA-Z0-9_-]+):(?!`)\s*(.*)$")
_DIRECTIVE_START_RE = re.compile(r"^\.\.\s+[a-zA-Z0-9_-]+::")
_INLINE_FOLIO_DIRECTIVE_RE = re.compile(r"^\.\.\s+folio::\b")
_ANCHOR_LINE_RE = re.compile(r"^\.\.\s+_([^:]+):\s*$")
_HEADING_UNDERLINE_RE = re.compile(r"^[=\-~^\"+#*`]{3,}$")
_TRANSITION_RE = re.compile(r"^-{4,}$")
_HYPHEN_END_RE = re.compile(r"([A-Za-z\u00C0-\u024F])-\s*$")
_TERMINAL_PUNCT_RE = re.compile(r"[.?!:]$")
_TRAILING_CLOSERS_RE = re.compile(r"(\*|\)|\]|»|\"|\u201d)+\s*$")
_LIST_ITEM_RE = re.compile(r"^(?:[-*+]|\d+[.)])\s+")
_LIST_TABLE_ROW_RE = re.compile(r"^   \* -(?: (.*))?$")
_LIST_TABLE_COL_RE = re.compile(r"^     -(?: (.*))?$")

_LEGACY_UNIT_ALIASES: dict[str, str] = {
    "vorwort": "geometrie-unit-1",
    "sec_06": "geometrie-unit-2",
    "sec_09": "geometrie-unit-3",
}

__all__ = [
    "BOOK_DOCSRC",
    "EDITION_SLUG",
    "ROOT_TRACKS",
    "UNIT_TRACKS",
    "assemble_edition",
    "compile_unit_de_body",
    "default_repo_root",
    "main",
]


def default_repo_root() -> Path:
    """Return the root directory of the ``geometor/staudt`` repository."""
    return Path(__file__).resolve().parents[3]


def _write_if_changed(path: Path, content: str, *, write: bool) -> bool:
    existing = path.read_text(encoding="utf-8") if path.is_file() else None
    changed = existing != content
    if write and changed:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    return changed


def _split_source_meta_and_body(text: str) -> tuple[dict[str, str], str]:
    """Split leading RST frontmatter field lines (ignoring inline roles like ``:math:``) from body."""
    lines = text.splitlines()
    meta: dict[str, str] = {}
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if not s:
            i += 1
            if meta:
                break
            continue
        m = _SOURCE_META_LINE_RE.match(s)
        if m:
            meta[m.group(1).strip()] = m.group(2).strip()
            i += 1
            continue
        break
    while i < len(lines) and not lines[i].strip():
        i += 1
    body = "\n".join(lines[i:]).strip()
    return meta, body


def _extract_leading_anchors(body: str) -> tuple[list[str], str]:
    """Extract leading ``.. _anchor:`` lines from ``body`` and return ``(anchors, rest)``."""
    lines = body.splitlines()
    anchors: list[str] = []
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if not s:
            i += 1
            continue
        m = _ANCHOR_LINE_RE.match(s)
        if m:
            anchors.append(m.group(1).strip())
            i += 1
            continue
        break
    rest = "\n".join(lines[i:]).strip()
    return anchors, rest


def _dedupe_anchors(anchors: list[str]) -> list[str]:
    out: list[str] = []
    seen: set[str] = set()
    for anc in anchors:
        clean = anc.strip().lstrip("_").rstrip(":")
        key = clean.lower()
        if clean and key not in seen:
            seen.add(key)
            out.append(clean)
    return out


def _unit_anchors(slug: str, track: str) -> list[str]:
    """Build canonical + legacy Sphinx anchor targets for ``(slug, track)``."""
    anchors = [
        f"geometrie_der_lage-{slug}-{track}",
        f"geometrie-{slug}-{track}",
    ]
    if track == "en":
        anchors.append(f"geometrie-{slug}")
    if "_" in slug:
        hyphen_slug = slug.replace("_", "-")
        anchors.append(f"geometrie-{hyphen_slug}-{track}")
        if track == "en":
            anchors.append(f"geometrie-{hyphen_slug}")
    legacy_base = _LEGACY_UNIT_ALIASES.get(slug)
    if legacy_base:
        anchors.append(f"{legacy_base}-{track}")
    return _dedupe_anchors(anchors)


def _body_starts_with_h1(body: str) -> bool:
    """Return True if ``body`` opens with a top-level ``===`` RST heading."""
    lines = body.splitlines()
    if len(lines) >= 2 and lines[0].strip() and re.fullmatch(r"={3,}", lines[1].strip()):
        return True
    return bool(
        len(lines) >= 3
        and re.fullmatch(r"={3,}", lines[0].strip())
        and lines[1].strip()
        and re.fullmatch(r"={3,}", lines[2].strip())
    )


def _strip_inline_folio_directives(body: str) -> str:
    """Remove any stray ``.. folio::`` directive blocks from wrapped source prose."""
    lines = body.splitlines()
    out: list[str] = []
    i = 0
    n = len(lines)
    while i < n:
        if _INLINE_FOLIO_DIRECTIVE_RE.match(lines[i].strip()):
            i += 1
            while i < n:
                nxt = lines[i]
                if not nxt.strip():
                    i += 1
                    break
                if nxt.startswith((" ", "\t")):
                    i += 1
                    continue
                break
            continue
        out.append(lines[i])
        i += 1
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()


def _clean_folio_lines(text: str) -> list[str]:
    """Strip leading folio field headers (not inline ``:math:`` roles) and ``.. note:: Printed page``."""
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if not s:
            i += 1
            continue
        if _FOLIO_META_LINE_RE.match(s):
            i += 1
            continue
        break
    while i < len(lines):
        s = lines[i].strip()
        if not s:
            i += 1
            continue
        if s.startswith(".. note:: Printed page"):
            i += 1
            continue
        break
    return lines[i:]


def _slice_folio_lines(
    lines: list[str],
    *,
    start_marker: str | None = None,
    end_marker: str | None = None,
) -> list[str]:
    """Slice a single folio's cleaned lines between ``start_marker`` and ``end_marker``."""
    out = list(lines)
    if start_marker:
        for idx, ln in enumerate(out):
            if ln.strip().startswith(start_marker):
                out = out[idx:]
                break
    if end_marker:
        for idx, ln in enumerate(out):
            if ln.strip().startswith(end_marker):
                cut = idx
                while cut > 0 and not out[cut - 1].strip():
                    cut -= 1
                if cut > 0 and _TRANSITION_RE.match(out[cut - 1].strip()):
                    cut -= 1
                while cut > 0 and not out[cut - 1].strip():
                    cut -= 1
                out = out[:cut]
                break
    return out


def _split_rst_blocks(lines: list[str]) -> list[str]:
    """Indentation-aware RST block splitter preserving multi-paragraph directives like ``list-table``."""
    blocks: list[str] = []
    n = len(lines)
    i = 0
    while i < n:
        while i < n and not lines[i].strip():
            i += 1
        if i >= n:
            break
        if _DIRECTIVE_START_RE.match(lines[i]):
            start = i
            i += 1
            while i < n:
                if lines[i].strip() and not lines[i].startswith((" ", "\t")):
                    break
                i += 1
            blocks.append("\n".join(lines[start:i]).rstrip())
        else:
            start = i
            i += 1
            while i < n and lines[i].strip():
                if _DIRECTIVE_START_RE.match(lines[i]):
                    break
                i += 1
            blocks.append("\n".join(lines[start:i]).rstrip())
    return blocks


def _is_heading_block(block: str) -> bool:
    ls = [ln.rstrip() for ln in block.strip().splitlines() if ln.strip()]
    if len(ls) == 2 and _HEADING_UNDERLINE_RE.match(ls[1].strip()):
        return True
    return bool(
        len(ls) == 3
        and _HEADING_UNDERLINE_RE.match(ls[0].strip())
        and _HEADING_UNDERLINE_RE.match(ls[2].strip())
    )


def _is_structural_block(block: str) -> bool:
    s = block.strip()
    if not s or _is_heading_block(s):
        return True
    if _TRANSITION_RE.match(s) or s == "* * *":
        return True
    first = s.splitlines()[0].lstrip()
    if _DIRECTIVE_START_RE.match(first) or first.startswith(("| ", "+-", ".. _", ".. [")):
        return True
    return bool(_LIST_ITEM_RE.match(first))


def _join_prose(prev: str, nxt: str) -> str:
    """Join continuation prose across a folio boundary, healing hyphenated word breaks."""
    next_clean = nxt.strip()
    if _HYPHEN_END_RE.search(prev) and not next_clean.startswith(("und ", "oder ")):
        return _HYPHEN_END_RE.sub(r"\1", prev) + next_clean
    return prev.rstrip() + " " + next_clean


def _should_merge_prose(prev: str, nxt: str) -> bool:
    if _is_structural_block(prev) or _is_structural_block(nxt):
        return False
    if _HYPHEN_END_RE.search(prev):
        return True
    tail = _TRAILING_CLOSERS_RE.sub("", prev.strip())
    return bool(tail and not _TERMINAL_PUNCT_RE.search(tail))


def _demote_h1_block(block: str) -> str:
    """Demote any ``===`` heading underline inside a folio body to ``---`` beneath the unit H1."""
    lines = block.splitlines()
    if len(lines) == 2 and re.fullmatch(r"={3,}", lines[1].strip()):
        return f"{lines[0]}\n{'-' * max(3, len(lines[0].strip()))}"
    if (
        len(lines) == 3
        and re.fullmatch(r"={3,}", lines[0].strip())
        and re.fullmatch(r"={3,}", lines[2].strip())
    ):
        return f"{lines[1]}\n{'-' * max(3, len(lines[1].strip()))}"
    return block


def _parse_list_table(block: str) -> tuple[list[str], list[list[list[str]]]]:
    lines = block.splitlines()
    opts: list[str] = []
    rows: list[list[list[str]]] = []
    cur_row: list[list[str]] | None = None
    cur_cell: list[str] | None = None
    for ln in lines[1:]:
        s = ln.strip()
        if cur_row is None and s.startswith(":"):
            opts.append(s)
            continue
        m_row = _LIST_TABLE_ROW_RE.match(ln)
        m_col = _LIST_TABLE_COL_RE.match(ln)
        if m_row:
            if cur_row is not None:
                rows.append(cur_row)
            cur_row = [[m_row.group(1) or ""]]
            cur_cell = cur_row[0]
        elif m_col and cur_row is not None:
            cur_cell = [m_col.group(1) or ""]
            cur_row.append(cur_cell)
        elif cur_cell is not None:
            cur_cell.append(ln[7:] if ln.startswith("       ") else ln.strip())
    if cur_row is not None:
        rows.append(cur_row)

    norm_rows: list[list[list[str]]] = []
    for row in rows:
        norm_cells: list[list[str]] = []
        for cell_lines in row:
            while cell_lines and not cell_lines[-1].strip():
                cell_lines.pop()
            norm_cells.append(cell_lines)
        norm_rows.append(norm_cells)
    return opts, norm_rows


def _format_list_table(opts: list[str], rows: list[list[list[str]]]) -> str:
    out = [".. list-table::"]
    for opt in opts:
        out.append(f"   {opt}")
    out.append("")
    for row in rows:
        for ci, cell_lines in enumerate(row):
            prefix = "   * -" if ci == 0 else "     -"
            first = cell_lines[0].strip() if cell_lines else ""
            out.append(f"{prefix} {first}" if first else prefix)
            for extra in cell_lines[1:]:
                out.append(f"       {extra}" if extra.strip() else "")
    return "\n".join(out).rstrip()


def _merge_list_tables(prev_blk: str, next_blk: str, *, is_inhalt: bool = False) -> str:
    """Merge consecutive cross-folio ``.. list-table::`` duality or TOC blocks seamlessly."""
    p_opts, p_rows = _parse_list_table(prev_blk)
    n_opts, n_rows = _parse_list_table(next_blk)
    if not p_rows or not n_rows or len(p_rows[0]) != len(n_rows[0]):
        return f"{prev_blk}\n\n{next_blk}"

    merged_opts = p_opts if any(":widths:" in o for o in p_opts) else (n_opts or p_opts)
    if is_inhalt:
        if n_rows and n_rows[0] == p_rows[0]:
            n_rows = n_rows[1:]
        return _format_list_table(merged_opts, p_rows + n_rows)

    last_row = p_rows[-1]
    first_row = n_rows[0]
    continues = False
    for prev_cell, next_cell in zip(last_row, first_row):
        pt = prev_cell[-1].strip() if prev_cell else ""
        nt = next_cell[0].strip() if next_cell else ""
        if pt and nt and (
            _HYPHEN_END_RE.search(pt)
            or not _TERMINAL_PUNCT_RE.search(_TRAILING_CLOSERS_RE.sub("", pt))
        ):
            continues = True
            break

    if continues:
        merged_last: list[list[str]] = []
        for prev_cell, next_cell in zip(last_row, first_row):
            if prev_cell and next_cell:
                joined_line = _join_prose(prev_cell[-1], next_cell[0])
                merged_last.append(prev_cell[:-1] + [joined_line] + next_cell[1:])
            else:
                merged_last.append(prev_cell or next_cell)
        all_rows = p_rows[:-1] + [merged_last] + n_rows[1:]
    else:
        all_rows = p_rows + n_rows
    return _format_list_table(merged_opts, all_rows)


def compile_unit_de_body(unit: dict[str, Any], folios_dir: Path) -> str:
    """Compile de-paginated diplomatic 1847 German RST body for one unit from ``folios/<NNNN>.rst``."""
    slug = str(unit["slug"])
    fids: list[str] = list(unit.get("folios") or [])
    start_marker: str | None = unit.get("start_marker")
    end_marker: str | None = unit.get("end_marker")

    assembled: list[str] = []
    for idx, fid in enumerate(fids):
        folio_path = folios_dir / f"{fid}.rst"
        raw_lines = _clean_folio_lines(folio_path.read_text(encoding="utf-8"))
        sliced = _slice_folio_lines(
            raw_lines,
            start_marker=start_marker if idx == 0 else None,
            end_marker=end_marker if idx == len(fids) - 1 else None,
        )
        blocks = _split_rst_blocks(sliced)
        # Drop the repeated top section heading already rendered as the unit H1
        # (retain folio 0008's title-page heading inside vorwort, demoted below).
        if idx == 0 and slug != "vorwort" and blocks and _is_heading_block(blocks[0]):
            blocks = blocks[1:]
        blocks = [_demote_h1_block(b) for b in blocks]
        if not blocks:
            continue

        if assembled:
            if assembled[-1].startswith(".. list-table::") and blocks[0].startswith(
                ".. list-table::"
            ):
                assembled[-1] = _merge_list_tables(
                    assembled[-1],
                    blocks[0],
                    is_inhalt=(slug == "inhalt"),
                )
                blocks = blocks[1:]
            elif _should_merge_prose(assembled[-1], blocks[0]):
                assembled[-1] = _join_prose(assembled[-1], blocks[0])
                blocks = blocks[1:]
        assembled.extend(blocks)

    # Trim orphan leading/trailing horizontal transitions that Docutils flags as warnings
    while assembled and _TRANSITION_RE.match(assembled[0].strip()):
        assembled.pop(0)
    while assembled and _TRANSITION_RE.match(assembled[-1].strip()):
        assembled.pop()

    return "\n\n".join(assembled).strip()


def _render_provenance_colophon(
    folios: list[str],
    folio_map_entries: dict[str, Any],
    *,
    repo_root: Path,
    folios_dir: Path,
    unit_rel_docsrc: str,
) -> str:
    """Render compact archival provenance colophon for ``geometrie_der_lage`` ``notes.rst``."""
    records: list[FolioRecord] = []
    for fid in folios:
        entry = folio_map_entries.get(fid) or {}
        page = str(entry.get("page") or "")
        png_path = folios_dir / f"{fid}.png"
        rst_path = folios_dir / f"{fid}.rst"
        notes_path = folios_dir / f"{fid}.notes.rst"
        json_path = folios_dir / f"{fid}.json"
        records.append(
            FolioRecord(
                folio_id=fid,
                rst_path=rst_path if rst_path.is_file() else None,
                png_path=png_path if png_path.is_file() else None,
                notes_path=notes_path if notes_path.is_file() else None,
                json_path=json_path if json_path.is_file() else None,
                page=page,
                language="de",
            )
        )

    colophon_root = repo_root.resolve()
    try:
        folios_dir.resolve().relative_to(colophon_root)
    except ValueError:
        colophon_root = folios_dir.resolve().parents[2]

    primary_witness = (
        "Primary witness: Karl Georg Christian von Staudt, *Geometrie der Lage* "
        "(Nürnberg: Verlag der Friedr. Korn'schen Buchhandlung, 1847; Internet Archive "
        f"`geometriederlage00stauuoft <{IA_BASE_URL}>`__, University of Toronto Library)."
    )
    colophon = render_provenance_colophon(
        records,
        repo_root=colophon_root,
        gh_org=GH_ORG,
        gh_repo=GH_REPO,
        unit_rel_docsrc=unit_rel_docsrc,
    ).strip()
    if colophon:
        return f"{primary_witness}\n\n{colophon}\n"
    return f"{primary_witness}\n"


def _sync_beitraege_provenance(root: Path, *, write: bool) -> list[str]:
    """Ensure ``docsrc/beitraege_1857/*/notes.rst`` carry deterministic provenance colophons."""
    beitraege_dir = root / "docsrc" / "beitraege_1857"
    witness_path = root / "resources" / "staudt" / "sources" / "staudt_1857_beitraege_wuerfe_de.txt"
    if not beitraege_dir.is_dir() or not witness_path.is_file():
        return []

    colophon_root = root.resolve()
    try:
        witness_path.resolve().relative_to(colophon_root)
    except ValueError:
        colophon_root = witness_path.resolve().parents[3]

    changed: list[str] = []
    for slug, folio_id, page in BEITRAEGE_UNITS:
        notes_path = beitraege_dir / slug / "notes.rst"
        if not notes_path.is_file():
            continue
        raw = notes_path.read_text(encoding="utf-8")
        body = re.split(
            r"\n+(?:Primary witness:|\.\.\s+container::\s+provenance-colophon)",
            raw,
        )[0].rstrip()
        rec = FolioRecord(
            folio_id=folio_id,
            rst_path=witness_path,
            png_path=None,
            notes_path=None,
            json_path=None,
            page=page,
            language="de",
        )
        primary_witness = (
            "Primary witness: Karl Georg Christian von Staudt, "
            "*Beiträge zur Geometrie der Lage, Zweites Heft* "
            "(Nürnberg: Verlag der Friedr. Korn'schen Buchhandlung, 1857; "
            "``resources/staudt/sources/staudt_1857_beitraege_wuerfe_de.txt``)."
        )
        colophon = render_provenance_colophon(
            [rec],
            repo_root=colophon_root,
            gh_org=GH_ORG,
            gh_repo=GH_REPO,
            unit_rel_docsrc=f"beitraege_1857/{slug}",
        ).strip()
        rendered = f"{body}\n\n{primary_witness}\n\n{colophon}\n"
        if _write_if_changed(notes_path, rendered, write=write):
            changed.append(f"beitraege_1857/{slug}/notes.rst")
    return changed


def _format_frontmatter(fields: list[tuple[str, str]]) -> str:
    return "\n".join(f":{k}: {v}" for k, v in fields if v)


def _render_title_de(
    ed_dir: Path,
    book_docsrc: Path,
    units: list[dict[str, Any]],
    *,
    write: bool,
) -> list[str]:
    """Compile ``docsrc/geometrie_der_lage/title-de.rst`` from ``apparatus/title-de.rst``."""
    src_path = ed_dir / "apparatus" / "title-de.rst"
    if not src_path.is_file():
        return []

    raw_text = src_path.read_text(encoding="utf-8")
    meta, body = _split_source_meta_and_body(raw_text)
    meta["tracks"] = ROOT_TRACKS
    meta.setdefault("folios", "0008")
    meta.setdefault("page", "i")
    meta.setdefault(
        "excerpt",
        (
            "Original 1847 Nuremberg German title page of Karl Georg Christian von Staudt's "
            "Geometrie der Lage with full twenty-eight-unit German Inhaltsverzeichnis."
        ),
    )

    ordered_keys = [
        "type",
        "layout",
        "language",
        "title",
        "book_title",
        "book_subtitle",
        "author",
        "toc_label",
        "persons_label",
        "bibliography_label",
        "glossary_label",
        "folios",
        "page",
        "tracks",
        "excerpt",
    ]
    fm_fields: list[tuple[str, str]] = []
    seen_keys: set[str] = set()
    for k in ordered_keys:
        if k in meta:
            fm_fields.append((k, meta[k]))
            seen_keys.add(k)
    for k, v in meta.items():
        if k not in seen_keys:
            fm_fields.append((k, v))

    # Synchronize the German Inhaltsverzeichnis bullet list across all 28 units
    toc_lines = ["Inhaltsverzeichnis", "------------------", ""]
    for u in units:
        slug = str(u["slug"])
        label = str(u.get("title_de") or u.get("canonical_id") or slug)
        toc_lines.append(f"* :doc:`{label} <{slug}/de>`")
    toc_block = "\n".join(toc_lines)

    body_prefix = re.split(r"\n+Inhaltsverzeichnis\n-+", body)[0].strip()
    rendered = f"{_format_frontmatter(fm_fields)}\n\n{body_prefix}\n\n{toc_block}\n"
    if _write_if_changed(book_docsrc / "title-de.rst", rendered, write=write):
        return ["title-de.rst"]
    return []


def _render_book_summary(
    ed_dir: Path,
    book_docsrc: Path,
    *,
    write: bool,
) -> list[str]:
    """Compile ``docsrc/geometrie_der_lage/summary.rst`` from ``summaries/index.rst``."""
    src_path = ed_dir / "summaries" / "index.rst"
    if src_path.is_file():
        meta, raw_body = _split_source_meta_and_body(src_path.read_text(encoding="utf-8"))
        src_anchors, body = _extract_leading_anchors(raw_body)
        body = _strip_inline_folio_directives(body)
    else:
        meta = {}
        src_anchors = []
        body = (
            "Analytical overview of Karl Georg Christian von Staudt's *Geometrie der Lage* "
            "(Nürnberg, 1847), spanning the Preface (*Vorwort*), Table of Contents (*Inhalt*), "
            "§§ 1–25, and the metric Appendix (*Anhang*)."
        )

    anchors = _dedupe_anchors(["geometrie-der-lage-summary", "geometrie-summary", *src_anchors])
    excerpt = meta.get("excerpt") or (
        "Book-level analytical summary of Karl Georg Christian von Staudt's Geometrie der Lage "
        "(Nürnberg, 1847) across all twenty-five paragraphs (§§ 1–25) and the metric Appendix."
    )
    fm_fields = [
        ("layout", "book"),
        ("type", "summary"),
        ("title", meta.get("title") or "Geometry of Position — Summary"),
        ("canonical_id", meta.get("canonical_id") or "Geometry of Position (Summary)"),
        ("breadcrumb_title", "Summary"),
        ("tracks", ROOT_TRACKS),
        ("excerpt", excerpt),
    ]
    parts = [_format_frontmatter(fm_fields)]
    parts.append("\n".join(f".. _{a}:" for a in anchors))
    if not _body_starts_with_h1(body):
        title = "Summary: Geometry of Position"
        parts.append(f"{title}\n{'=' * len(title)}")
        parts.append(
            ".. rubric:: Analytical Summary — Karl Georg Christian von Staudt, "
            "*Geometrie der Lage* (Nürnberg, 1847)"
        )
    parts.append(body)
    rendered = "\n\n".join(p for p in parts if p).rstrip() + "\n"
    if _write_if_changed(book_docsrc / "summary.rst", rendered, write=write):
        return ["summary.rst"]
    return []


def _audit_edition(ed_dir: Path, smap: dict[str, Any]) -> dict[str, Any]:
    """Audit scan coverage, structure_map completeness, and folio transcriptions/notes."""
    if isinstance(smap.get("folios"), dict) and smap["folios"]:
        return audit_edition_structure(ed_dir)

    folios_dir = ed_dir / "folios"
    disk_scans = sorted(
        p for p in folios_dir.glob("[0-9][0-9][0-9][0-9].png") if re.match(r"^\d{4}\.png$", p.name)
    )
    scan_ids = {p.stem for p in disk_scans}
    ignored_ids = {str(fid) for fid in smap.get("ignored_folios") or []}
    unit_folio_ids: set[str] = set()
    for unit in smap.get("units") or []:
        unit_folio_ids.update(str(fid) for fid in unit.get("folios") or [])

    mapped_ids = unit_folio_ids | ignored_ids
    overlap_ids = sorted(unit_folio_ids & ignored_ids)
    unmapped_scans = sorted(scan_ids - mapped_ids)
    missing_scans = sorted(mapped_ids - scan_ids)

    missing_rst: list[str] = []
    stub_rst: list[str] = []
    missing_notes: list[str] = []
    missing_graphic_json: list[str] = []

    for fid in sorted(unit_folio_ids):
        rst_path = folios_dir / f"{fid}.rst"
        if not rst_path.is_file():
            missing_rst.append(fid)
        elif not "\n".join(_clean_folio_lines(rst_path.read_text(encoding="utf-8"))).strip():
            stub_rst.append(fid)
        if not (folios_dir / f"{fid}.notes.rst").is_file():
            missing_notes.append(fid)
        if not (folios_dir / f"{fid}.json").is_file():
            missing_graphic_json.append(fid)

    ok = (
        (ed_dir / "structure_map.json").is_file()
        and len(scan_ids) == int(smap.get("total_scans") or len(scan_ids))
        and not overlap_ids
        and not unmapped_scans
        and not missing_scans
        and not missing_rst
        and not stub_rst
        and not missing_notes
        and not missing_graphic_json
    )
    return {
        "edition": ed_dir.name,
        "has_structure_map": (ed_dir / "structure_map.json").is_file(),
        "total_scans": len(scan_ids),
        "content_folios": len(unit_folio_ids),
        "non_content_folios": len(ignored_ids),
        "overlap_folios": overlap_ids,
        "unmapped_scans": unmapped_scans,
        "missing_scans": missing_scans,
        "missing_rst": missing_rst,
        "stub_rst": stub_rst,
        "missing_notes": missing_notes,
        "missing_graphic_json": missing_graphic_json,
        "total_graphics": 0,
        "missing_crops": [],
        "missing_svgs": [],
        "ok": ok,
    }


def _render_wrapped_track(
    *,
    src_path: Path,
    slug: str,
    track: str,
    track_type: str,
    canonical_id: str,
    breadcrumb_title: str,
    order_val: int,
    excerpt: str,
    folios_csv: str,
    folio_label: str,
    default_title: str,
    rubric: str = "",
    unit_meta: dict[str, Any] | None = None,
    extra_footer: str = "",
    strip_toctree: bool = False,
    strip_provenance: bool = False,
) -> str:
    """Wrap an editorial source track (``en``, ``summaries``, ``notes``) with canonical metadata."""
    src_meta: dict[str, str] = {}
    src_anchors: list[str] = []
    if src_path.is_file():
        src_meta, raw_body = _split_source_meta_and_body(src_path.read_text(encoding="utf-8"))
        src_anchors, body = _extract_leading_anchors(raw_body)
        body = _strip_inline_folio_directives(body)
        if strip_toctree:
            body = re.split(r"\n+\.\.\s+toctree::\b", body)[0].strip()
        if strip_provenance:
            body = re.split(
                r"\n+(?:Archival Folio Provenance|Folio Audit Trail[^\n]*|Primary witness:|\.\.\s+container::\s+provenance-colophon)",
                body,
            )[0].strip()
    else:
        body = ""

    anchors = _dedupe_anchors([*_unit_anchors(slug, track), *src_anchors])
    eff_excerpt = excerpt or src_meta.get("excerpt") or ""
    fm_fields: list[tuple[str, str]] = [
        ("layout", "book"),
        ("canonical_id", canonical_id),
        ("breadcrumb_title", breadcrumb_title),
        ("order", str(order_val)),
        ("type", track_type),
    ]
    if eff_excerpt:
        fm_fields.append(("excerpt", eff_excerpt))
    if folios_csv:
        fm_fields.append(("folios", folios_csv))
    if folio_label:
        fm_fields.append(("folio", folio_label))
    fm_fields.append(("tracks", UNIT_TRACKS))
    umeta = unit_meta or {}
    for opt_key in ("card_image", "media_style"):
        val = str(umeta.get(opt_key) or src_meta.get(opt_key) or "").strip()
        if val:
            fm_fields.append((opt_key, val))

    parts: list[str] = [
        _format_frontmatter(fm_fields),
        "\n".join(f".. _{a}:" for a in anchors),
    ]
    has_h1 = bool(body and _body_starts_with_h1(body))
    if not has_h1:
        parts.append(f"{default_title}\n{'=' * len(default_title)}")
        if rubric and not body.lstrip().startswith(".. rubric::"):
            parts.append(f".. rubric:: {rubric}")
    if body:
        parts.append(body)
    if extra_footer:
        parts.append(extra_footer.strip())
    return "\n\n".join(p for p in parts if p).rstrip() + "\n"


def assemble_edition(
    repo_root: Path | str | None = None,
    *,
    write: bool = True,
    check: bool = False,
) -> dict[str, Any]:
    """Assemble ``docsrc/geometrie_der_lage/`` deterministically from ``resources/geometrie_der_lage/``."""
    do_write = bool(write) and not bool(check)
    root = Path(repo_root).expanduser().resolve() if repo_root else default_repo_root()
    ed_dir = root / "resources" / EDITION_SLUG
    folios_dir = ed_dir / "folios"
    book_docsrc = root / "docsrc" / BOOK_DOCSRC

    smap = json.loads((ed_dir / "structure_map.json").read_text(encoding="utf-8"))
    fmap_raw = json.loads((ed_dir / "folio_map.json").read_text(encoding="utf-8"))
    folio_map_entries: dict[str, Any] = (
        fmap_raw.get("folios") if isinstance(fmap_raw.get("folios"), dict) else fmap_raw
    )
    audit = _audit_edition(ed_dir, smap)

    containers: list[dict[str, Any]] = list(smap.get("collections") or [])
    smap_units: list[dict[str, Any]] = list(smap.get("units") or [])

    diffs: list[str] = []
    written_files: list[str] = []

    # 1. Book Root .. collection:: container -> docsrc/geometrie_der_lage/index.rst
    coll_results = sync_collection_containers(book_docsrc, containers, write=do_write)
    for cr in coll_results:
        if cr.get("changed"):
            rel_c = str(cr.get("path") or "index.rst")
            diffs.append(rel_c)
            if do_write:
                written_files.append(rel_c)

    # 2. Title page (title-de.rst) & Book-root summary (summary.rst)
    for rel_changed in _render_title_de(ed_dir, book_docsrc, smap_units, write=do_write):
        diffs.append(rel_changed)
        if do_write:
            written_files.append(rel_changed)

    for rel_changed in _render_book_summary(ed_dir, book_docsrc, write=do_write):
        diffs.append(rel_changed)
        if do_write:
            written_files.append(rel_changed)

    # 3. Compile all 28 treatise units across 4 synchronized tracks
    units_out: list[dict[str, Any]] = []
    for umeta in smap_units:
        slug = str(umeta["slug"])
        unit_dir = book_docsrc / slug
        order_val = int(umeta.get("order") or 1)
        canon_id = str(umeta.get("canonical_id") or slug)
        crumb = str(umeta.get("breadcrumb_title") or canon_id)
        crumb_de = str(umeta.get("breadcrumb_title_de") or canon_id)
        title_en = str(umeta.get("title_en") or canon_id)
        title_de = str(umeta.get("title_de") or title_en)
        rubric_topic = str(umeta.get("rubric_topic") or "").strip()
        topic_infix = f" — {rubric_topic}" if rubric_topic else ""
        pages_str = str(umeta.get("pages") or "")
        folios: list[str] = [str(f) for f in umeta.get("folios") or []]
        folios_csv = ", ".join(folios)
        folio_label = f"1847 p. {pages_str}" if pages_str else ""
        excerpt = str(umeta.get("excerpt") or "")

        changed_files: list[str] = []

        page_suffix_en = f" (pp. {pages_str})" if pages_str else ""
        page_suffix_de = f" (S. {pages_str})" if pages_str else ""

        # Track 1: English -> index.rst
        rendered_en = _render_wrapped_track(
            src_path=ed_dir / "en" / f"{slug}.rst",
            slug=slug,
            track="en",
            track_type="section",
            canonical_id=canon_id,
            breadcrumb_title=crumb,
            order_val=order_val,
            excerpt=excerpt,
            folios_csv=folios_csv,
            folio_label=folio_label,
            default_title=title_en,
            rubric=(
                f"Karl Georg Christian von Staudt — *Geometrie der Lage* "
                f"(Nürnberg, 1847), {canon_id}{page_suffix_en}"
            ),
            unit_meta=umeta,
            extra_footer=".. toctree::\n   :hidden:\n\n   de\n   summary\n   notes",
            strip_toctree=True,
        )
        if _write_if_changed(unit_dir / "index.rst", rendered_en, write=do_write):
            changed_files.append("index.rst")

        # Track 2: Diplomatic 1847 German compiled straight from folios/<NNNN>.rst -> de.rst
        de_body = compile_unit_de_body(umeta, folios_dir)
        de_anchors = _unit_anchors(slug, "de")
        de_fm = _format_frontmatter(
            [
                ("layout", "book"),
                ("canonical_id", canon_id),
                ("breadcrumb_title", crumb_de),
                ("order", str(order_val)),
                ("type", "section"),
                ("language", "de"),
                ("excerpt", excerpt),
                ("folios", folios_csv),
                ("folio", folio_label),
                ("tracks", UNIT_TRACKS),
            ]
        )
        de_parts = [
            de_fm,
            "\n".join(f".. _{a}:" for a in de_anchors),
            f"{title_de}\n{'=' * len(title_de)}",
            (
                f".. rubric:: Karl Georg Christian von Staudt — *Geometrie der Lage* "
                f"(Nürnberg, 1847), {canon_id}{page_suffix_de}"
            ),
            ".. rst-class:: german-source",
            de_body,
        ]
        rendered_de = "\n\n".join(p for p in de_parts if p).rstrip() + "\n"
        if _write_if_changed(unit_dir / "de.rst", rendered_de, write=do_write):
            changed_files.append("de.rst")

        # Track 3: Analytical Summary -> summary.rst
        rendered_sum = _render_wrapped_track(
            src_path=ed_dir / "summaries" / f"{slug}.rst",
            slug=slug,
            track="summary",
            track_type="summary",
            canonical_id=f"{canon_id} (Summary)",
            breadcrumb_title="Summary",
            order_val=order_val,
            excerpt=excerpt,
            folios_csv=folios_csv,
            folio_label=folio_label,
            default_title=f"Summary: {title_en}",
            rubric=(
                f"Analytical Summary{topic_infix} — *Geometrie der Lage* "
                f"(Nürnberg, 1847), {canon_id}{page_suffix_en}"
            ),
        )
        if _write_if_changed(unit_dir / "summary.rst", rendered_sum, write=do_write):
            changed_files.append("summary.rst")

        # Track 4: Notes + Archival Provenance colophon -> notes.rst
        prov_colophon = _render_provenance_colophon(
            folios,
            folio_map_entries,
            repo_root=root,
            folios_dir=folios_dir,
            unit_rel_docsrc=f"{BOOK_DOCSRC}/{slug}",
        )
        rendered_not = _render_wrapped_track(
            src_path=ed_dir / "notes" / f"{slug}.rst",
            slug=slug,
            track="notes",
            track_type="notes",
            canonical_id=f"{canon_id} (Notes)",
            breadcrumb_title="Notes",
            order_val=order_val,
            excerpt=excerpt,
            folios_csv=folios_csv,
            folio_label=folio_label,
            default_title=f"Critical Notes: {title_en}",
            rubric=(
                f"Scholarly Commentary{topic_infix} — *Geometrie der Lage* "
                f"(Nürnberg, 1847), {canon_id}{page_suffix_en}"
            ),
            extra_footer=prov_colophon,
            strip_provenance=True,
        )
        if _write_if_changed(unit_dir / "notes.rst", rendered_not, write=do_write):
            changed_files.append("notes.rst")

        for cf in changed_files:
            rel_u = f"{slug}/{cf}"
            diffs.append(rel_u)
            if do_write:
                written_files.append(rel_u)

        units_out.append(
            {
                "unit": slug,
                "canonical_id": canon_id,
                "folios": folios,
                "pages": pages_str,
                "changed_files": changed_files,
            }
        )

    # 4. Sync provenance colophons on docsrc/beitraege_1857/*/notes.rst when present
    #    (preserve docsrc/sources/ cleanly without regenerating _stats.rst.inc)
    for rel_changed in _sync_beitraege_provenance(root, write=do_write):
        diffs.append(rel_changed)
        if do_write:
            written_files.append(rel_changed)

    audit_ok = bool(audit.get("ok"))
    return {
        "edition": EDITION_SLUG,
        "audit": audit,
        "audit_ok": audit_ok,
        "ok": audit_ok and (do_write or not diffs),
        "collections": coll_results,
        "collections_count": len(coll_results),
        "units": units_out,
        "units_count": len(units_out),
        "stats": None,
        "diffs": [] if do_write else diffs,
        "written": written_files,
    }


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for ``python -m geometor.staudt.assemble``."""
    parser = argparse.ArgumentParser(
        description="Assemble docsrc/geometrie_der_lage/ deterministically from archival folios.",
    )
    parser.add_argument(
        "--repo",
        default=None,
        help="Path to repository root (default: auto-detected).",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Dry-run audit and check for diffs without writing files.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Emit compact JSON assembly report.",
    )
    args = parser.parse_args(argv)
    res = assemble_edition(args.repo, write=not args.check, check=args.check)
    if args.as_json:
        print(json.dumps(res, indent=2, default=str))
    else:
        mode = "CHECK" if args.check else "ASSEMBLED"
        audit = res["audit"]
        print(
            f"[{mode}] staudt:{EDITION_SLUG}: "
            f"{audit['content_folios']}/{audit['total_scans']} content folios, "
            f"units={res['units_count']}, diffs={len(res['diffs'])}, audit_ok={res['audit_ok']}"
        )
        for d in res["diffs"][:15]:
            print(f"  ! diff -> {d}")
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
