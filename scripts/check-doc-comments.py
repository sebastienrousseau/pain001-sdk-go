#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Verify 100% of exported Go declarations carry doc comments (zero warnings)."""

from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DECL = re.compile(r"^(?:func\s+(?:\([^)]+\)\s+)?|type\s+|const\s+|var\s+)([A-Z]\w*)\b")
BLOCK_OPEN = re.compile(r"^(?:const|var|type)\s*\(\s*$")
BLOCK_ITEM = re.compile(r"^\t([A-Z]\w*)\b")


def check_file(path: pathlib.Path) -> list[str]:
    lines = path.read_text(encoding="utf-8").splitlines()
    warnings: list[str] = []
    has_package_doc = any(line.startswith("//") for line in lines[:20])
    if path.name == "doc.go" and not has_package_doc:
        warnings.append(f"{path.name}: missing package doc comment")

    in_block = False
    block_documented = False
    for idx, line in enumerate(lines):
        prev = lines[idx - 1].strip() if idx > 0 else ""
        if BLOCK_OPEN.match(line):
            in_block = True
            block_documented = prev.startswith("//")
            continue
        if in_block and line.strip() == ")":
            in_block = False
            block_documented = False
            continue
        if in_block:
            m = BLOCK_ITEM.match(line)
            if m and not (block_documented or prev.startswith("//")):
                warnings.append(f"{path.name}:{idx + 1}: exported symbol {m.group(1)} lacks a doc comment")
            continue
        m = DECL.match(line)
        if m:
            name = m.group(1)
            if not prev.startswith(f"// {name}") and not prev.startswith("//"):
                warnings.append(f"{path.name}:{idx + 1}: exported symbol {name} lacks a doc comment")
    return warnings


def main() -> int:
    go_files = sorted(
        p for p in ROOT.glob("*.go") if not p.name.endswith("_test.go")
    )
    warnings: list[str] = []
    for path in go_files:
        warnings.extend(check_file(path))
    for w in warnings:
        print(f"doc warning: {w}", file=sys.stderr)
    if warnings:
        return 1
    print(f"check-doc-comments: {len(go_files)} public Go files checked, 0 doc warnings")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
