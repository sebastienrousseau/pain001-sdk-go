#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Verifies reproducible builds (C5.L3): builds the release source archive
# and compiles a pure-Go static binary (`CGO_ENABLED=0 -trimpath`) twice in
# independent temporary directories under a fixed SOURCE_DATE_EPOCH, and
# fails if any SHA-256 digest differs.
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")/.."

export SOURCE_DATE_EPOCH="${SOURCE_DATE_EPOCH:-$(git log -1 --format=%ct HEAD)}"
export TZ=UTC
export LC_ALL=C

sha256_of() {
  if command -v sha256sum >/dev/null 2>&1; then
    sha256sum "$1" | awk '{print $1}'
  else
    shasum -a 256 "$1" | awk '{print $1}'
  fi
}

version="$(sed -n 's/^const Version = "\([0-9][0-9.]*\)"$/\1/p' version.go)"
work="$(mktemp -d "${TMPDIR:-/tmp}/pain001-go-repro.XXXXXX")"
trap 'rm -rf "$work"' EXIT
mkdir -p "$work/a" "$work/b"

git archive --format=tar.gz --prefix="pain001-sdk-go-${version}/" -o "$work/a/src.tar.gz" HEAD
git archive --format=tar.gz --prefix="pain001-sdk-go-${version}/" -o "$work/b/src.tar.gz" HEAD

CGO_ENABLED=0 go build -trimpath -buildvcs=false -ldflags="-s -w -buildid=" -o "$work/a/basic" ./examples/basic
CGO_ENABLED=0 go build -trimpath -buildvcs=false -ldflags="-s -w -buildid=" -o "$work/b/basic" ./examples/basic

src_a="$(sha256_of "$work/a/src.tar.gz")"
src_b="$(sha256_of "$work/b/src.tar.gz")"
bin_a="$(sha256_of "$work/a/basic")"
bin_b="$(sha256_of "$work/b/basic")"

[ "$src_a" = "$src_b" ] || { echo "reproducible: source archive hash mismatch ($src_a vs $src_b)" >&2; exit 1; }
[ "$bin_a" = "$bin_b" ] || { echo "reproducible: static binary hash mismatch ($bin_a vs $bin_b)" >&2; exit 1; }

echo "reproducible: identical SHA-256 across two builds (SOURCE_DATE_EPOCH=$SOURCE_DATE_EPOCH)"
echo "  archive: $src_a"
echo "  binary:  $bin_a"
