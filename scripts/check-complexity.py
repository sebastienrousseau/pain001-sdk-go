#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Enforce per-function complexity ceilings against scripts/complexity-baseline.json.

Runs gocyclo (cyclomatic ceiling 10) and gocognit (cognitive ceiling 15) across
all Go files in the repository. size_test.go and halstead_test.go hold the
60-line, 500-line and Halstead-difficulty (30) ceilings during `go test`.
Any offender must appear in scripts/complexity-baseline.json without getting
worse, and any baseline entry now within its ceiling fails the check so the
baseline can only shrink (AGENTS.md section 0.4).
"""

from __future__ import annotations

import argparse
import json
import pathlib
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parent.parent
BASELINE = REPO / "scripts" / "complexity-baseline.json"
CEILINGS = {"cyclomatic": 10, "cognitive": 15}


def run_tool(go_bin: str, pkg: str, metric: str, ceiling: int) -> list[tuple[str, str, str, int]]:
    proc = subprocess.run(
        [go_bin, "run", pkg, "-over", str(ceiling), "."],
        cwd=REPO,
        check=False,
        capture_output=True,
        text=True,
    )
    # gocyclo / gocognit exit 0 when clean, 1 when findings are printed to
    # stdout ("<score> <pkg> <func> <file>:<line>:<col>"), and >=2 on error.
    if proc.returncode not in (0, 1):
        sys.stderr.write(proc.stderr or proc.stdout)
        raise SystemExit(proc.returncode or 1)
    findings: list[tuple[str, str, str, int]] = []
    for raw in proc.stdout.splitlines():
        parts = raw.strip().split()
        if len(parts) < 4 or not parts[0].isdigit():
            continue
        score = int(parts[0])
        func = parts[2]
        file_path = parts[3].split(":", 1)[0].lstrip("./")
        findings.append((file_path, func, metric, score))
    return findings


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--go", default="go")
    parser.add_argument("--gocyclo", default="github.com/fzipp/gocyclo/cmd/gocyclo@v0.6.0")
    parser.add_argument("--gocognit", default="github.com/uudashr/gocognit/cmd/gocognit@v1.3.0")
    args = parser.parse_args()

    baseline = {
        (e["file"], e["function"], e["metric"]): int(e["value"])
        for e in json.loads(BASELINE.read_text(encoding="utf-8"))
    }
    found = run_tool(args.go, args.gocyclo, "cyclomatic", CEILINGS["cyclomatic"])
    found += run_tool(args.go, args.gocognit, "cognitive", CEILINGS["cognitive"])

    seen: set[tuple[str, str, str]] = set()
    failures: list[str] = []
    for file_path, func, metric, value in found:
        key = (file_path, func, metric)
        seen.add(key)
        allowed = baseline.get(key)
        if allowed is None or value > allowed:
            limit = allowed if allowed is not None else CEILINGS[metric]
            failures.append(f"{file_path}: {func} {metric} {value} > {limit}")

    for file_path, func, metric in sorted(set(baseline) - seen):
        failures.append(f"{file_path}: {func} {metric} is within ceiling; remove from complexity-baseline.json")

    for line in failures:
        print(line, file=sys.stderr)
    if failures:
        return 1
    print(f"check-complexity: 0 findings above ceilings (baseline entries: {len(baseline)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
