#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Offline intra-repository Markdown link and heading-anchor checker."""

from __future__ import annotations

import pathlib
import re
import subprocess
import sys
from urllib.parse import unquote

ROOT = pathlib.Path(__file__).resolve().parent.parent
FENCED = re.compile(r"(?ms)^[ \t]*(```|~~~).*?^[ \t]*\1[ \t]*$")
INLINE = re.compile(r"`[^`\n]*`")
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
REF_DEF = re.compile(r"(?m)^\[([^\]]+)\]:\s*(\S+)")
HEADING = re.compile(r"(?m)^#{1,6}\s+(.+?)\s*$")
ANCHOR_ATTR = re.compile(r'\bid=["\']([^"\']+)["\']')


def slugify(heading: str) -> str:
    clean = re.sub(r"`([^`]*)`", r"\1", heading)
    clean = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", clean)
    clean = re.sub(r"<[^>]+>", "", clean).strip().lower()
    clean = re.sub(r"[^\w\s-]", "", clean)
    return re.sub(r"\s+", "-", clean)


def anchors_for(path: pathlib.Path, cache: dict[pathlib.Path, set[str]]) -> set[str]:
    if path not in cache:
        raw = path.read_text(encoding="utf-8", errors="replace")
        stripped = FENCED.sub("", raw)
        slugs: set[str] = set(ANCHOR_ATTR.findall(raw))
        counts: dict[str, int] = {}
        for h in HEADING.findall(stripped):
            base = slugify(h)
            if not base:
                continue
            n = counts.get(base, 0)
            counts[base] = n + 1
            slugs.add(base if n == 0 else f"{base}-{n}")
        cache[path] = slugs
    return cache[path]


def tracked_markdown() -> list[pathlib.Path]:
    out = subprocess.run(
        ["git", "-C", str(ROOT), "ls-files", "*.md"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.splitlines()
    return [
        ROOT / rel
        for rel in out
        if not rel.startswith("conformance/") and rel != ".github/pull_request_template.md"
    ]


def check_target(source: pathlib.Path, target: str, cache: dict[pathlib.Path, set[str]]) -> str | None:
    if target.startswith(("http://", "https://", "mailto:", "tel:")):
        return None
    if "{{" in target:
        return None
    path_part, _, frag = target.partition("#")
    path_part = unquote(path_part)
    frag = unquote(frag)
    if path_part:
        resolved = (ROOT / path_part.lstrip("/")) if path_part.startswith("/") else (source.parent / path_part)
        resolved = resolved.resolve()
        if not resolved.exists():
            return f"{source.relative_to(ROOT)}: broken link '{target}'"
    else:
        resolved = source.resolve()
    if frag and resolved.is_file() and resolved.suffix.lower() == ".md":
        if frag.lower() not in anchors_for(resolved, cache):
            return f"{source.relative_to(ROOT)}: missing anchor '#{frag}' in {resolved.relative_to(ROOT)}"
    return None


def main() -> int:
    cache: dict[pathlib.Path, set[str]] = {}
    errors: list[str] = []
    files = tracked_markdown()
    for md in files:
        text = INLINE.sub("", FENCED.sub("", md.read_text(encoding="utf-8")))
        targets = [m.group(1) for m in LINK.finditer(text)]
        targets += [m.group(2) for m in REF_DEF.finditer(text)]
        for t in targets:
            err = check_target(md, t.strip("<>"), cache)
            if err:
                errors.append(err)
    for err in errors:
        print(err, file=sys.stderr)
    if errors:
        return 1
    print(f"check-links: verified {len(files)} Markdown files with 0 broken links")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
