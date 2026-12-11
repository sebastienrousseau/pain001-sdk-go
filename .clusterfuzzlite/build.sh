#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Builds the native Go fuzz targets in fuzz_test.go for ClusterFuzzLite
# (AGENTS.md section 6.1). fuzz_test.go is self-contained so
# compile_native_go_fuzzer can compile it without sibling *_test.go files.
set -euo pipefail

cd "${SRC:?}/pain001-sdk-go"
: "${OUT:?}"

go get github.com/AdamKorcz/go-118-fuzz-build/testing@v0.0.0-20250520111509-a70c2aa677fa

targets=(
  "FuzzRequest:fuzz_request"
  "FuzzTypedMethods:fuzz_typed_methods"
  "FuzzAPIError:fuzz_api_error"
  "FuzzErrorOmitsRejectedInput:fuzz_error_omits_rejected_input"
  "FuzzRefusalOmitsFindings:fuzz_refusal_omits_findings"
)

for pair in "${targets[@]}"; do
  func="${pair%%:*}"
  bin="${pair##*:}"
  compile_native_go_fuzzer github.com/sebastienrousseau/pain001-sdk-go "$func" "$bin"
  if [[ -d "testdata/fuzz/${func}" ]]; then
    (cd "testdata/fuzz/${func}" && zip -q "${OUT}/${bin}_seed_corpus.zip" ./*)
  fi
done

cp -R conformance "${OUT}/conformance"
