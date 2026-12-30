#!/usr/bin/env python3
"""Offline structural smoke check for FIB's repository documentation.

Checks inline Markdown/HTML references, common Markdown heading fragments,
reciprocal language links, SVG XML and visible draft markers. No URL fetches,
rendering, device inspection, or claim of accessibility/translation correctness.
"""
from __future__ import annotations

import os
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
MD_LINK = re.compile(r"\]\(\s*(?:<([^>]+)>|([^\s)]+))")
MD_REFERENCE = re.compile(r"^\s*\[[^]\n]+\]:\s*(?:<([^>]+)>|([^\s]+))", re.M)
HTML_ATTR = re.compile(r"""\b(src|href|srcset)\s*=\s*["']([^"']+)["']""", re.I)
HEADING = re.compile(r"^\s{0,3}#{1,6}\s+(.+?)\s*#*\s*$", re.M)
EXPLICIT_ID = re.compile(r"""\b(?:id|name)\s*=\s*["']([^"']+)["']""")
DRAFT = re.compile(r"\b(?:TODO|FIXME|TBD)\b|(?i:\[(?:insert|placeholder)[^]\n]*\]|<\s*placeholder\s*>)")
SVG_NS = "{http://www.w3.org/2000/svg}"


def prose(markdown: str) -> str:
    """Skip fenced code/diagrams so examples do not generate false links."""
    lines: list[str] = []
    fence: str | None = None
    for line in markdown.splitlines():
        marker = re.match(r"^\s{0,3}(`{3,}|~{3,})", line)
        if marker:
            token = marker.group(1)
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence):
                fence = None
            lines.append("")
        else:
            lines.append(line if fence is None else "")
    return "\n".join(lines)


def references(markdown: str) -> list[str]:
    md = prose(markdown)
    links = [a or b for pattern in (MD_LINK, MD_REFERENCE) for a, b in pattern.findall(md)]
    # FIB uses single URL srcset attributes, plus the optional density/width
    # token; support comma-separated candidates too.
    for kind, attr in HTML_ATTR.findall(md):
        if kind.lower() == "srcset":
            links.extend(part.strip().split()[0] for part in attr.split(",") if part.strip())
        else:
            links.append(attr)
    return links


def heading_ids(markdown: str) -> set[str]:
    md = prose(markdown)
    used = set(EXPLICIT_ID.findall(md))
    for heading in HEADING.findall(md):
        base = re.sub(r"[^\w\s-]", "", heading.lower(), flags=re.UNICODE)
        base = base.replace(" ", "-")
        slug, suffix = base, 1
        while slug in used:
            slug = f"{base}-{suffix}"
            suffix += 1
        used.add(slug)
    return used


def counterpart(path: Path) -> Path | None:
    name = path.name
    if name == "README.md":
        return path.with_name("README.es.md")
    if name == "README.es.md":
        return path.with_name("README.md")
    if name.endswith(".en.md"):
        return path.with_name(name[:-6] + ".es.md")
    if name.endswith(".es.md"):
        return path.with_name(name[:-6] + ".en.md")
    return None


def exact_case_path(path: Path, root: Path) -> bool:
    """Reject case mismatches even on case-insensitive Windows filesystems."""
    cursor = root
    for part in path.relative_to(root).parts:
        if not cursor.is_dir() or part not in {child.name for child in cursor.iterdir()}:
            return False
        cursor /= part
    return True


def audit(root: Path = ROOT) -> tuple[dict[str, int], list[str]]:
    root = root.resolve()
    docs = sorted(set(root.glob("*.md")) |
                  set((root / "guides").rglob("*.md")) |
                  set((root / "experiments").rglob("*.md")))
    svgs = sorted((root / "media").rglob("*.svg"))
    errors: list[str] = []
    stats = {"Markdown files": len(docs), "local references": 0,
             "reciprocal language pairs": 0, "SVG files": len(svgs)}
    for page in docs:
        label = page.relative_to(root).as_posix()
        body = page.read_text(encoding="utf-8")
        links: set[Path] = set()
        for ref in references(body):
            url = urlsplit(ref)
            if url.scheme or url.netloc:
                continue  # External sources are not reachable in this offline check.
            stats["local references"] += 1
            # Keep lexical case for the exact-case check; resolve separately
            # to ensure a symlink cannot lead us outside the repository.
            target = Path(os.path.abspath((page.parent / unquote(url.path)) if url.path else page))
            if not target.is_relative_to(root) or not target.resolve().is_relative_to(root):
                errors.append(f"{label}: outside repository: {ref}")
                continue
            if not exact_case_path(target, root):
                errors.append(f"{label}: missing or case-mismatched: {ref}")
                continue
            # Outside the new lab's own reciprocal language switch, explicit
            # links into its README must land in the reader's language.
            lab_dir = root / "experiments" / "practical-cases"
            if (target.parent == lab_dir and target.name in {"README.md", "README.es.md"}
                    and page.parent != lab_dir):
                expected_name = "README.es.md" if page.name.endswith(".es.md") else "README.md"
                if target.name != expected_name:
                    errors.append(f"{label}: wrong-language practical lab link: {ref}")
            links.add(target.resolve())
            if url.fragment and target.suffix == ".md":
                if unquote(url.fragment) not in heading_ids(target.read_text(encoding="utf-8")):
                    errors.append(f"{label}: missing Markdown anchor: {ref}")
        pair = counterpart(page)
        if pair is not None:
            if pair.resolve() not in links:
                errors.append(f"{label}: missing reciprocal language link to {pair.name}")
            elif page.name == "README.md" or page.name.endswith(".en.md"):
                stats["reciprocal language pairs"] += 1
        if "practical-cases" in label:
            # Standalone Spanish 'todo' is ordinary prose, not a TODO marker.
            draft = DRAFT.search(prose(body))
            if draft:
                errors.append(f"{label}: unresolved draft marker {draft.group()!r}")
    for svg in svgs:
        label = svg.relative_to(root).as_posix()
        try:
            node = ET.fromstring(svg.read_text(encoding="utf-8"))
        except ET.ParseError as exc:
            errors.append(f"{label}: invalid SVG XML: {exc}")
            continue
        if node.tag != SVG_NS + "svg":
            errors.append(f"{label}: missing SVG root")
        for tag in ("title", "desc"):
            child = node.find(SVG_NS + tag)
            if child is None or not "".join(child.itertext()).strip():
                errors.append(f"{label}: SVG missing nonempty {tag}")
        if svg.name.endswith((".en.svg", ".es.svg")):
            other = svg.with_name(svg.name[:-7] + (".es.svg" if svg.name.endswith(".en.svg") else ".en.svg"))
            if not exact_case_path(other, root):
                errors.append(f"{label}: missing language SVG {other.name}")
    return stats, errors


def main() -> int:
    stats, errors = audit()
    for key, value in stats.items():
        print(f"{key}: {value}")
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print("PASS: offline structural smoke check (not visual, semantic, external-link or device verification)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
