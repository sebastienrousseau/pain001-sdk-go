#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Verifies the README install snippet and compiles the README Quick Start
# Go program against the local working tree (AGENTS.md section 7.3).
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")/.."
repo_root="$PWD"
version="$(sed -n 's/^const Version = "\([0-9][0-9.]*\)"$/\1/p' version.go)"

grep -qxF "go get github.com/sebastienrousseau/pain001-sdk-go@v${version}" README.md || {
  echo "readme-snippets: missing 'go get ...@v${version}' install snippet in README.md" >&2
  exit 1
}

work="$(mktemp -d "${TMPDIR:-/tmp}/pain001-go-readme.XXXXXX")"
trap 'rm -rf "$work"' EXIT

awk '
  /^```go$/ && !done { inside = 1; next }
  /^```$/ && inside { inside = 0; done = 1; next }
  inside { print }
' README.md > "$work/main.go"

test -s "$work/main.go" || { echo "readme-snippets: failed to extract Quick Start Go block" >&2; exit 1; }

cat > "$work/go.mod" <<GOMOD
module example.com/quickstart

go 1.26

require github.com/sebastienrousseau/pain001-sdk-go v${version}

replace github.com/sebastienrousseau/pain001-sdk-go => ${repo_root}
GOMOD

(cd "$work" && go build -o "$work/quickstart" .)
echo "readme-snippets: install snippet (v${version}) and Quick Start compiled cleanly"
