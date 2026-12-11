<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Changelog

All notable changes to this project are documented in this file. The
format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and versions advance in `0.0.1` steps in lockstep with the pain001 suite.

## [0.0.98] - 2026-12-11

Release 0.0.98 in lockstep with the pain001 suite. The exported Go API
is unchanged beyond `Version` (`0.0.98`). The vendored conformance kit
is unchanged from `0.0.97`. CI runs against the latest published
`pain001` 0.0.97 server (`ci/server-requirements.in`).

### Changed

- Version moves to `0.0.98` across `version.go`, `CITATION.cff`,
  `SECURITY.md`, `SUPPORT.md`, `README.md`, `docs/index.md`,
  `docs/MIGRATION.md`, `docs/packaging.md`, `pkg/VERIFY.md`, `KEYS.asc`,
  `.github/ISSUE_TEMPLATE/bug_report.yml`, and `releases/v0.0.98.md`.
- CI's conformance server pin moves from `pain001[api]==0.0.96` to
  `pain001[api]==0.0.97` in `ci/server-requirements.in` and hash-locked
  `ci/server-requirements.txt`.
- `README.md` and `scripts/readme-check.sh` enforce the project-specific
  `cloudcdn.pro/pain001-sdk-go` logo and `demo-0.0.98.gif`, list all 14
  ecosystem components, point the user manual to
  `https://sebastienrousseau.com/pain001-sdk-go/`, and include the
  canonical author copyright line.
- `.clusterfuzzlite/Dockerfile` updates `oss-fuzz-base/base-builder-go`
  to digest `09aa2a0` (Dependabot #26).

## [0.0.97] - 2026-12-11

Release 0.0.97 in lockstep with the pain001 suite. The exported Go API
is unchanged beyond `Version` (`0.0.97`). CI runs against the latest
published `pain001` 0.0.96 server (`ci/server-requirements.in`).

### Added

- Tier L3 compliance manifest (`.compliance.yml`), Unix `PREFIX`/`DESTDIR`
  install contract (`GNUmakefile`), `pkg/` distribution and SLSA
  verification guides (`pkg/README.md`, `pkg/VERIFY.md`), and
  [`docs/MIGRATION.md`](https://github.com/sebastienrousseau/pain001-sdk-go/blob/main/docs/MIGRATION.md).
- ClusterFuzzLite PR fuzzing (`.clusterfuzzlite/` and
  `.github/workflows/cflite-pr.yml`) in `code-change` mode over all five
  Go fuzz targets.
- Reproducible build verification (`make reproducible` and
  `scripts/check-reproducible.sh`), committed complexity and dependency
  baselines (`scripts/complexity-baseline.json`,
  `dependency-baseline.json`), README template and Quick Start snippet
  checks (`scripts/readme-check.sh`, `scripts/readme-snippets.sh`),
  exported doc-comment check (`scripts/check-doc-comments.py`), and
  intra-repository link checking (`scripts/check-links.py`).

### Changed

- `README.md` serves the visual demo GIF from `cloudcdn.pro`, adds the
  minimum-toolchain policy matrix in `## Requirements`, and links the
  family implementation plan and migration guide.
- `KEYS.asc` trusts the maintainer's second Secretive key on
  rousseau-mbp-m1 (SHA256:E8VFg7zU...), as pain001.com's
  `.github/allowed_signers` does. It signed the first v0.0.96 tag,
  which the release workflow's tag check refused with "No principal
  matched"; v0.0.96 was re-signed on the same commit with a key the
  tagged `KEYS.asc` lists.
- The release workflow can backfill an existing tag: run it by hand
  with `tag` set and `dry_run` off. It checks out the tag's tree, runs
  the tag check, tests and artifacts, and replaces the API check with a
  check that proxy.golang.org recorded exactly the tag's commit.
  v0.0.96 needed it: the proxy cached the version before its release
  run, and gorelease then refused it as "already exists".
  `scripts/api-check.sh` makes the same check first, so a tag run
  repeated after the proxy caches the version passes.

## [0.0.96] - 2026-12-08

Release 0.0.96 in lockstep with the pain001 suite. The Go source is
unchanged beyond the version. The vendored conformance kit is
unchanged: core's `conformance/` is identical between 0.0.95 and
0.0.96. CI runs against the pain001 0.0.96 server, pinned in
`ci/server-requirements.in`; its lock also moves uvicorn 0.54.0 to
0.56.0, since core 0.0.96's `api` extra requires `uvicorn >= 0.55.0`.

### Added

- Suite Consistency (`.github/workflows/suite-consistency.yml`), the
  workflow every other pain001 family repository already carries. It
  runs the core's ecosystem check, pinned at `54a865e` (the pain001
  0.0.96 release), daily and on dispatch, and fails when a family
  publication (signed release, checksums, registry package, image or
  website) is missing or disagrees with the suite version. Rendered by
  pain001's `scripts/render_ecosystem_workflows.py`, not edited here.

### Changed

- The docs-lint workflow takes actions/setup-node 7.2.0 (Dependabot
  #22).

## [0.0.95] - 2026-12-06

Release 0.0.95 in lockstep with the pain001 suite. Nothing changed in
this module beyond the version. The vendored conformance kit is
unchanged: core's `conformance/` is identical between 0.0.94 and
0.0.95. CI runs against the pain001 0.0.95 server, pinned in
`ci/server-requirements.in`.

## [0.0.94] - 2026-12-05

Release 0.0.94 in lockstep with the pain001 suite. Nothing changed in
this module beyond the version. The vendored conformance kit is unchanged: core's
`conformance/` is identical between 0.0.93 and 0.0.94. CI runs against
the pain001 0.0.94 server, pinned in `ci/server-requirements.in`.

## [0.0.93] - 2026-12-04

Release 0.0.93 in lockstep with the pain001 suite. The vendored
conformance kit is unchanged: core's `conformance/` is identical between
0.0.92 and 0.0.93. CI runs against the pain001 0.0.93 server, pinned in
`ci/server-requirements.in`.

### Changed

- `KEYS.asc` trusts a third maintainer signing key,
  `SHA256:YW6A305mrqvkDIkp1SY4E3K3kUlgnQx3vm3pSoYfu/0`
  (ECDSA P-256, held in Secretive on rousseau-mb-neo). It signed the
  v0.0.92 tag but was not in the key list at that commit, so
  `git verify-tag v0.0.92` fails against the `KEYS.asc` the tag points
  at and succeeds against this one.
  The v0.0.92 Release run stopped at that check, so 0.0.92 has no
  GitHub release; this release is the next to publish.

### Fixed

- `scripts/api-check.sh` compares HEAD with this version's own tag once
  that version is released and HEAD has moved past it. Between a
  release and the next version bump it compared with the tag before,
  which gorelease refuses ("Cannot suggest a release version") since
  that is no longer the latest, so the API-breakage check failed on
  every change.

## [0.0.92] - 2026-12-03

Release 0.0.92 in lockstep with the pain001 suite. The vendored
conformance kit is unchanged: core's `conformance/` is identical between
0.0.91 and 0.0.92. CI runs against the pain001 0.0.92 server, pinned in
`ci/server-requirements.in`.

### Changed

- CI actions: `github/codeql-action` 4.39.5, pinned by commit SHA.

## [0.0.91] - 2026-11-25

In lockstep with pain001 0.0.91. The vendored conformance kit is
unchanged: core's `conformance/` is identical between 0.0.90 and
0.0.91. CI runs against the pain001 0.0.91 server, pinned in
`ci/server-requirements.in`.

### Changed

- CI actions: `actions/setup-go` 7.1.0, `github/codeql-action` 4.39.4
  and `ossf/scorecard-action` 2.6.0, each pinned by commit SHA.

### Security

- The user manual builds with mkdocs-material 9.8.2, which fixes
  GHSA-wxw8-4jgj-q85j in its privacy plugin, and
  `ci/docs-requirements.in` now requires `>=9.8.2`.

## [0.0.90] - 2026-11-16

In lockstep with pain001 0.0.90.

### Changed

- CI tests against pain001 0.0.90 (`ci/server-requirements.in`),
  which fixes a race in core's `lazy_module` that made a freshly
  started `pain001 serve` answer its first parallel requests with
  HTTP 500. The vendored conformance kit is unchanged: core's
  `conformance/` is identical between 0.0.88 and 0.0.90.

## [0.0.89] - 2026-11-16

In lockstep with pain001 0.0.89.

### Changed

- CI tests against pain001 0.0.89, the release this SDK ships with
  (`ci/server-requirements.in`). The vendored conformance kit is
  unchanged: core's 0.0.89 kit is byte-identical to 0.0.88's.

### Fixed

- The release notes' Checksums block lists `SHA256SUMS` itself, as
  it is an attached asset; the 0.0.88 notes left it out, and the
  family's ecosystem audit requires every asset to be listed.
- The SECURITY.md and SUPPORT.md support tables still described
  0.0.88 as unreleased, and the README said the module was not yet
  published; both now reflect the released versions.

## [0.0.88] - 2026-11-14

The first release, in lockstep with the pain001 suite.
CI tests against pain001 0.0.88, the server released alongside it.

### Added

- `Version`, the module's release, and a `User-Agent:
  pain001-sdk-go/<Version>` header on every request, so a server's
  access log shows which SDK and release sent a call.
- `WithRetry(RetryPolicy{...})`: opt-in retries for idempotent calls
  only (`Health`, `Faces`, and `Request` with GET). It retries a failed
  connection and a `429` or `503`, waits with exponential backoff and
  jitter or for the response's `Retry-After`, and never retries a POST.
  Off by default, so a client without it behaves as before.
- `pain001.NewClient` with `WithAPIKey`, `WithHTTPClient` and
  `WithTimeout`; typed `Health`, `Validate`, `Generate`, `Check`,
  `Faces` and `ProjectFace` methods, each taking a `context.Context`;
  and `Request` for any endpoint.
- `*APIError` for non-2xx responses, carrying the status and the
  server's `detail`, with `DetailText` and `Issues` accessors.
- `MessageType` constants for the 13 message types pain001 0.0.85
  serves.
- The conformance kit (kit 2, from pain001 0.0.87: 14 cases, including
  the `422` generate refusals, a bad LEI and a CHAPS purpose code),
  vendored from core with `SHA256SUMS`, a runner for its cases, and
  typed tests against a live server.
- `*RefusalError`, returned by `Generate` when the server refuses the
  data with `422` and `success: false` (pain001 0.0.87 and later). It
  wraps the `*APIError`, so `Status` stays 422 and `errors.As` finds
  either type, and its `Response` carries the decoded
  `ValidationErrors` and `SchemeViolations`. A nil error from
  `Generate` now always comes with the XML.
- `examples/basic`, which generates pain.001.001.09 from the kit's
  credit-transfer fixture and prints each finding of a refusal.
- One runnable program per method under `examples/`: `health`,
  `validate`, `basic` (generate), `check`, `faces`, `projectface`,
  `request`, `errors` (`*APIError`, `*RefusalError`, `ErrNoDocument`),
  `timeout`, `apikey` and `retry`. `make examples` builds them all and
  runs each against `PAIN001_BASE_URL`; each exits non-zero when the
  server does not answer as it expects. `make conformance` runs them.
- Benchmarks for every public method (`bench_test.go`, `make bench`):
  `BenchmarkClient` measures the client's own request building and
  response decoding against responses recorded from pain001 0.0.87
  (`testdata/bench`, `scripts/record-bench-responses.sh`), with no
  network; `BenchmarkLive` measures one loopback round trip to
  `PAIN001_BASE_URL`. CI smoke-runs both on every pull request.
- `make regression` (`scripts/regression.sh`): installs the pinned
  server into a temporary venv unless `PAIN001_SERVER` is set, starts
  it on a free loopback port with a random API key, runs `make check`
  (with the conformance kit, the live tests and every example) and the
  benchmark smoke against it, and stops it even on failure. CI's
  conformance job runs the same script. `VULNDB` points `make
  vulncheck` at a local copy of the Go vulnerability database.
- Fuzz targets for the client's handling of untrusted responses:
  `FuzzRequest`, `FuzzTypedMethods`, `FuzzAPIError`,
  `FuzzErrorOmitsRejectedInput` and `FuzzRefusalOmitsFindings`, seeded
  from the conformance kit's responses. `go test` runs their seeds,
  `make fuzz` fuzzes each for a minute, and a CI job fuzzes each for 30
  seconds on every push and pull request.
- `ErrNoDocument`: `Generate` now returns an error wrapping it when a
  `2xx` response carries no XML (`success: false` or an empty `xml`),
  as a server older than pain001 0.0.87 sends for a refusal. It used to
  return that body with a nil error, against its documented promise
  that a nil error always comes with the XML. Found by
  `FuzzTypedMethods`.
- CI: gofmt, vet, staticcheck, gocyclo, gocognit, race-enabled tests on
  Go 1.26 and 1.27, and the conformance job against `pain001 serve`
  0.0.87 installed from hash-pinned requirements.
- CI: an API-breakage job (`scripts/api-check.sh`, gorelease against
  the last tag, a no-op until the first tag exists), and the
  conformance job now runs `make regression`, adding every example and
  the benchmark smoke against a server started with an API key.
- A tag-triggered release workflow (`.github/workflows/release.yml`)
  with a `workflow_dispatch` dry run: it verifies the signed annotated
  tag and every version restatement, runs the tests and the API check,
  builds the source archive, a CycloneDX SBOM and `SHA256SUMS`
  (`scripts/release-artifacts.sh`), attests their provenance, writes
  the GitHub release in the suite's format (`scripts/release-notes.sh`,
  Highlights from `.github/release-highlights.md`), audits it, and
  publishes the module by warming proxy.golang.org. Safe to re-run.
- REUSE compliance (`REUSE.toml`, `LICENSES/`) and codespell
  (`.codespellrc`) in the Docs lint workflow, next to markdownlint;
  `make docs-lint` runs all three. `.editorconfig`,
  `.pre-commit-config.yaml` (hooks that call the same make targets) and
  a `.devcontainer/` that boots to a working `make check`. Dependabot
  now watches the Python tool locks in `ci/` (not the server pin) and
  the devcontainer features.
- The user manual: MkDocs Material from `docs/` (`mkdocs.yml`), built
  with `--strict` in CI and deployed to GitHub Pages by
  `.github/workflows/docs.yml` once Pages is switched on, with the
  author link on every page (`scripts/check-site-footer.sh`). New pages:
  a usage guide, the example index, `ARCHITECTURE.md`, `COMPARISON.md`
  (the suite's shared table with evidence links), `BENCHMARKS.md`
  (method, environment and measured numbers), `POLICIES.md`,
  `ROADMAP.md`, `packaging.md`, and ADRs 0001 to 0004 (thin client,
  standard library only, error model, opt-in retries). Root
  `DEVELOPMENT.md` (every CI gate reproduced locally, test layout,
  release model, settings the maintainer creates) and `GOVERNANCE.md`
  (roles, decisions, continuity plan).
- The README follows the workspace template in full: the suite's
  ecosystem comparison table, measured benchmark numbers, an example
  table covering every method, the five SDKs in the family map, and a
  registry badge that tracks the latest tag.
- `scripts/verify-release-versions`, run by `make check` and CI: fails
  when `version.go`, `CITATION.cff`, the `SECURITY.md` and `SUPPORT.md`
  support tables, a Markdown install snippet or the `CHANGELOG.md`
  heading disagree, or when the server pin and its lock name different
  pain001 releases. `--release` also requires the dated release heading.
- A 100.0% statement-coverage floor: `make test` runs
  `scripts/coverage.sh`, which fails below it, on both Go versions in
  CI. `halstead_test.go` holds every function to a Halstead difficulty
  of 30, the last of the workspace's complexity ceilings without a gate.
- `SUPPORT.md`: where to ask, what to include, and which versions get
  fixes.
- The README demo, `.github/demo.gif`, rendered by `make demo` from
  `.github/demo.tape` with vhs: the typed live tests and
  `examples/basic` against a `pain001 serve` the tape starts on
  loopback. CONTRIBUTING.md shows how to install the pinned server for
  it.

### Fixed

- `Request` reported a body with data after its first JSON value (`000`,
  `{"a":1} trailing`, `0` followed by a form feed) as that value with no
  error, so a garbled response passed the conformance runner while the
  typed methods rejected it. It now returns an error for anything but
  JSON whitespace after the value. Found by `FuzzRequest`.

### Changed

- CI tests against pain001 0.0.88, the release this SDK ships with
  (`ci/server-requirements.in`).
