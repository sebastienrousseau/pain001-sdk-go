<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Roadmap

What is planned, in the order it is expected, and what is deliberately
out of scope. Versions move in `0.0.1` steps in lockstep with the
pain001 suite; the maintainer opens each release, so nothing here is a
date.

## 0.0.96 (released 2026-12-08)

- In lockstep with pain001 0.0.96: CI tests against it, and the
  vendored conformance kit matches its `conformance/`.
- Suite Consistency runs the core's ecosystem check daily.

## 0.0.95 (released 2026-12-06)

- In lockstep with pain001 0.0.95: CI tests against it, and the
  vendored conformance kit matches its `conformance/`. No other change.

## 0.0.94 (released 2026-12-05)

- In lockstep with pain001 0.0.94: CI tests against it, and the
  vendored conformance kit matches its `conformance/`. No other change.

## 0.0.93 (released 2026-12-04)

- In lockstep with pain001 0.0.93: CI tests against it, and the
  vendored conformance kit matches its `conformance/`.
- `KEYS.asc` trusts the key that signed the v0.0.92 tag, so the
  release workflow's tag check passes again.

## 0.0.92 (released 2026-12-03)

- In lockstep with pain001 0.0.92: CI tests against it, and the
  vendored conformance kit matches its `conformance/`.
- CodeQL runs with `github/codeql-action` 4.39.5.

## 0.0.91 (released 2026-11-25)

- In lockstep with pain001 0.0.91: CI tests against it, and the
  vendored conformance kit matches its `conformance/`.
- The manual builds with mkdocs-material 9.8.2 (GHSA-wxw8-4jgj-q85j).

## 0.0.90 (released 2026-11-16)

- In lockstep with pain001 0.0.90: CI tests against it, a server
  that no longer answers its first parallel requests with HTTP 500.

## 0.0.89 (released 2026-11-16)

- In lockstep with pain001 0.0.89: CI tests against it, and the
  vendored conformance kit matches its `conformance/`.
- The release notes' Checksums block lists `SHA256SUMS` itself.

## 0.0.88 (released 2026-11-14)

- First tagged release and the first one on proxy.golang.org.
- Opt-in retries for idempotent calls (`WithRetry`, ADR 0004).
- `User-Agent: pain001-sdk-go/<version>` on every request.
- One example per method, run against a live server in CI.
- Benchmarks for every method, a 100% statement-coverage gate, a
  Halstead gate, an API-breakage check, the user manual, and a
  tag-triggered release workflow with a dry run.

## Next

- **Typed async jobs.** `/api/v1/generate/async`, `/status`,
  `/download` and `/jobs` are reachable only through `Request` today.
  Typed methods follow once the suite agrees one surface for them, so
  all five SDKs add them together.
- **Kit updates.** Each core release that changes the conformance kit
  is vendored here in the same suite release, and the client changes
  with it.
- **Go floor.** Moves to 1.27 when Go 1.26 leaves support (on the
  release of Go 1.28), in its own release with a changelog line.

## Not planned

- **Building XML in the client.** The server is the one engine
  (ADR 0001).
- **Third-party dependencies** (ADR 0002).
- **Retrying POST calls.** A lost response to `Generate` must not
  resubmit a payment file (ADR 0004).
- **Logging.** Request bodies hold payment data.
