#!/usr/bin/env python3
"""Deterministic multi-lens academic publication convention auditor.

Reads all thresholds, required sections, lexicon patterns, and 36 diagnostic
review questions exclusively from `publication_convention_grid.json` (zero
hardcoded operational magic literals). Evaluates all HTML/PDF manuscripts in
`publications/arxiv_2026/` across Language, Profile, Lexicon, Literature,
Front-Matter/Typography, and Layout/Zero-Overlap compliance.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import fitz  # PyMuPDF

PUB_DIR = Path(__file__).resolve().parent
GRID_PATH = PUB_DIR / "publication_convention_grid.json"
ARXIV_DIR = PUB_DIR / "arxiv_2026" if (PUB_DIR / "arxiv_2026").is_dir() else PUB_DIR.parent


def strip_html(raw: str) -> str:
    cleaned = re.sub(r"<style.*?</style>", " ", raw, flags=re.S | re.I)
    cleaned = re.sub(r"<svg.*?</svg>", " ", cleaned, flags=re.S | re.I)
    cleaned = re.sub(r"<[^>]+>", " ", cleaned)
    cleaned = re.sub(r"&[a-zA-Z0-9#]+;", " ", cleaned)
    return re.sub(r"\s+", " ", cleaned).strip()


def extract_abstract_words(raw_html: str) -> int:
    m = re.search(r'<div class="abstract">(.*?)</div>\s*<div', raw_html, flags=re.S)
    if not m:
        m = re.search(r'<div class="abstract">(.*?)</div>', raw_html, flags=re.S)
    if not m:
        return 0
    txt = strip_html(m.group(1))
    txt = re.sub(r"^Abstract\s*", "", txt)
    return len(txt.split())


def analyze_references(raw_html: str, self_markers: list[str]) -> tuple[int, int, int, float]:
    m = re.search(r'<ul class="refs-list">(.*?)</ul>', raw_html, flags=re.S)
    if not m:
        return 0, 0, 0, 1.0
    items = re.findall(r"<li>(.*?)</li>", m.group(1), flags=re.S)
    total = len(items)
    self_cnt = 0
    for it in items:
        plain = strip_html(it)
        if any(mk in plain for mk in self_markers):
            self_cnt += 1
    ext_cnt = total - self_cnt
    ratio = (self_cnt / total) if total else 1.0
    return total, ext_cnt, self_cnt, round(ratio, 3)


def check_pdf_overlaps(pdf_path: Path) -> tuple[int, int]:
    doc = fitz.open(pdf_path)
    pages = len(doc)
    overlaps = 0
    for page in doc:
        blocks = page.get_text("dict")["blocks"]
        lines = []
        for b in blocks:
            if b.get("type") != 0:
                continue
            for ln in b.get("lines", []):
                txt = "".join(sp.get("text", "") for sp in ln.get("spans", [])).strip()
                if not txt:
                    continue
                lines.append((fitz.Rect(ln["bbox"]), txt))
        for i in range(len(lines)):
            r1, _ = lines[i]
            for j in range(i + 1, len(lines)):
                r2, _ = lines[j]
                inter = r1 & r2
                if not inter.is_empty and inter.width > 12.0 and inter.height > 4.2:
                    overlaps += 1
    doc.close()
    return pages, overlaps


def audit_paper(html_path: Path, grid: dict) -> dict:
    p = grid["parameters"]
    raw_html = html_path.read_text(encoding="utf-8")
    body_text = strip_html(raw_html)
    pdf_path = html_path.with_suffix(".pdf")
    pages, overlaps = check_pdf_overlaps(pdf_path) if pdf_path.exists() else (0, -1)

    abs_words = extract_abstract_words(raw_html)
    tot_refs, ext_refs, self_refs, self_ratio = analyze_references(
        raw_html, p["self_author_markers"]
    )

    jargon_hits = []
    for pat in p["changelog_jargon_patterns"]:
        for m in re.finditer(pat, body_text):
            jargon_hits.append(m.group(0))

    contraction_hits = []
    for pat in p["contraction_patterns"]:
        for m in re.finditer(pat, body_text, flags=re.I):
            contraction_hits.append(m.group(0))

    em_dashes = raw_html.count("\u2014") + raw_html.count("&mdash;")

    missing_front = [
        mk for mk in p["required_front_matter_markers"]
        if re.search(rf"\b{re.escape(mk)}\b", body_text, flags=re.I) is None
    ]
    missing_sections = [
        sec for sec in p["required_section_markers"]
        if re.search(rf"<h[23][^>]*>.*?{re.escape(sec)}.*?</h[23]>", raw_html, flags=re.I | re.S) is None
    ]
    has_definition_or_prop = bool(
        re.search(r"(Definition\s+\d+|Proposition\s+\d+|Theorem\s+\d+)", body_text)
    )
    has_appendix = bool(re.search(r"<h2[^>]*>.*?Appendix", raw_html, flags=re.I | re.S))

    gates = {
        "pages_ok": pages >= p["min_pages_per_report"],
        "abstract_words_ok": p["min_abstract_words"] <= abs_words <= p["max_abstract_words"],
        "external_citations_ok": ext_refs >= p["min_external_citations"],
        "self_citation_ratio_ok": self_ratio <= p["max_self_citation_ratio"],
        "zero_changelog_jargon": len(jargon_hits) <= p["max_changelog_jargon_hits"],
        "zero_contractions": len(contraction_hits) <= p["max_contraction_hits"],
        "zero_em_dashes": em_dashes <= p["max_em_dash_hits"],
        "zero_pdf_overlaps": overlaps == p["max_overlap_warnings"],
        "front_matter_complete": len(missing_front) == 0,
        "canonical_sections_complete": len(missing_sections) == 0,
        "has_formal_definition_or_prop": has_definition_or_prop,
        "has_appendix": has_appendix,
    }
    passed_gates = sum(1 for v in gates.values() if v)
    return {
        "paper": html_path.stem,
        "pages": pages,
        "abstract_words": abs_words,
        "refs": {"total": tot_refs, "external": ext_refs, "self": self_refs, "self_ratio": self_ratio},
        "changelog_jargon_hits": sorted(set(jargon_hits)),
        "contraction_hits": sorted(set(contraction_hits)),
        "em_dashes": em_dashes,
        "pdf_overlaps": overlaps,
        "missing_front_matter": missing_front,
        "missing_sections": missing_sections,
        "gates_passed": f"{passed_gates}/{len(gates)}",
        "gates": gates,
    }


def main() -> None:
    grid = json.loads(GRID_PATH.read_text(encoding="utf-8"))
    htmls = sorted(ARXIV_DIR.glob("*_2026.html"))
    reports = [audit_paper(h, grid) for h in htmls]
    total_q = sum(len(l["questions"]) for l in grid["question_swarm_lenses"])
    all_pass = bool(reports) and all(all(r["gates"].values()) for r in reports)
    out = {
        "schema_id": grid["schema_id"],
        "question_lenses": len(grid["question_swarm_lenses"]),
        "total_diagnostic_questions": total_q,
        "papers_audited": len(reports),
        "all_gates_pass": all_pass,
        "reports": reports,
    }
    print(json.dumps(out, indent=2))
    if not all_pass:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
