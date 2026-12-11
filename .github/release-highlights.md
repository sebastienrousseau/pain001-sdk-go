<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

* **Tier L3 compliance and supply-chain gates**: adds `.compliance.yml` (`L3`), `GNUmakefile` (`PREFIX`/`DESTDIR` contract), `pkg/` verification guides, reproducible build checks (`make reproducible`), complexity and dependency baselines (`scripts/complexity-baseline.json`, `dependency-baseline.json`), and `docs/MIGRATION.md`.
* **Continuous PR fuzzing with ClusterFuzzLite**: wires `.clusterfuzzlite/` (digest-pinned OSS-Fuzz Go builder) and `.github/workflows/cflite-pr.yml` in `code-change` mode alongside native `go test` seed replay.
* **In lockstep with pain001 0.0.97**: updates the module version and `User-Agent` to `0.0.97` with zero exported API changes from `0.0.96`.
