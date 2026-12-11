#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Hold third-party dependencies to dependency-baseline.json (AGENTS.md section 11).

Counts four dependency surfaces:
- gomod:   third-party modules required in go.mod (must remain empty)
- actions: GitHub Actions referenced via `uses:` under .github/
- images:  container base images in Dockerfiles and .devcontainer/devcontainer.json
- tools:   pinned tools invoked via `go run`, `npx`, or pre-commit hook repos
"""

from __future__ import annotations

import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASELINE = ROOT / "dependency-baseline.json"

USES = re.compile(r"^\s*(?:-\s*)?uses:\s*([^@\s#]+)", re.M)
FROM = re.compile(r"^\s*FROM\s+(?:--\S+\s+)*([^\s@:]+)", re.M)
IMAGE = re.compile(r'"image"\s*:\s*"([^"@:]+)')
GO_RUN_VAR = re.compile(r"^\s*[A-Z0-9_]+\s*:=\s*([^\s@]+)@\S+", re.M)
NPX = re.compile(r"npx\s+(?:--yes\s+|-y\s+)?(@?[A-Za-z0-9_./-]+)")
HOOK_REPO = re.compile(r"^\s*-\s*repo:\s*(\S+)", re.M)


def read(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def unversioned(name: str) -> str:
    at = name.find("@", 1)
    return name[:at] if at > 0 else name


def gomod_packages() -> set[str]:
    text = read(ROOT / "go.mod")
    pkgs: set[str] = set()
    in_block = False
    for raw in text.splitlines():
        line = raw.split("//", 1)[0].strip()
        if not line:
            continue
        if line.startswith("require ("):
            in_block = True
        elif in_block and line == ")":
            in_block = False
        elif in_block:
            pkgs.add(line.split()[0])
        elif line.startswith("require "):
            pkgs.add(line.split()[1])
    return pkgs


def current() -> dict[str, set[str]]:
    ci_paths = sorted((ROOT / ".github").rglob("*.y*ml"))
    actions = {
        m
        for path in ci_paths
        for m in USES.findall(read(path))
        if not m.startswith("./")
    }
    images = set(IMAGE.findall(read(ROOT / ".devcontainer" / "devcontainer.json")))
    for dockerfile in ROOT.rglob("Dockerfile*"):
        if ".git" not in dockerfile.parts:
            images.update(FROM.findall(read(dockerfile)))

    tools: set[str] = set()
    for name in ("Makefile", "GNUmakefile"):
        tools.update(GO_RUN_VAR.findall(read(ROOT / name)))
    for script in (ROOT / "scripts").glob("*.sh"):
        for match in re.findall(r'="([^"\s@]+@v[0-9][^"\s]*)"', read(script)):
            tools.add(unversioned(match))
    for path in ci_paths:
        tools.update(unversioned(m) for m in NPX.findall(read(path)))
    tools.update(HOOK_REPO.findall(read(ROOT / ".pre-commit-config.yaml")))
    return {
        "gomod": gomod_packages(),
        "actions": actions,
        "images": images,
        "tools": {t for t in tools if t},
    }


def main(argv: list[str]) -> int:
    now = current()
    if "--update" in argv:
        data = {k: sorted(v) for k, v in sorted(now.items())}
        BASELINE.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        print("dependency-gate: wrote dependency-baseline.json")
        return 0

    base = json.loads(read(BASELINE) or "{}")
    added = [
        f"{k}: {n}"
        for k in sorted(now)
        for n in sorted(now[k] - set(base.get(k, [])))
    ]
    if now["gomod"]:
        added.append(f"gomod must stay empty (ADR 0002), found: {sorted(now['gomod'])}")
    if added:
        for item in added:
            print(f"dependency-gate: unapproved addition -> {item}", file=sys.stderr)
        return 1
    shrunk = sum(len(set(base.get(k, [])) - now[k]) for k in now)
    counts = ", ".join(f"{k}={len(v)}" for k, v in sorted(now.items()))
    note = f" ({shrunk} fewer than baseline; run --update)" if shrunk else ""
    print(f"dependency-gate: within baseline ({counts}){note}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
