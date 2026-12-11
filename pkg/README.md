<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# pkg/

Distribution channels for `pain001-sdk-go`, one row per format. This
directory records what ships today and why library-inapplicable formats
are omitted, so packagers and auditors do not have to guess.

| Format | Status | Where |
| :--- | :--- | :--- |
| Go module (`proxy.golang.org`, `sum.golang.org`) | Shipped on every signed tag `v<version>` | `.github/workflows/release.yml` |
| GitHub release source archive, CycloneDX SBOM, `SHA256SUMS`, SLSA Build Level 2 provenance | Shipped on every signed tag `v<version>` | `scripts/release-artifacts.sh`, `.github/workflows/release.yml` |
| Static binaries (`CGO_ENABLED=0`, `musl`, `scratch`) | Pure Go (`no cgo`): links into static binaries when compiled by consumers; no standalone binary is shipped because this repository is a library | `go.mod` |
| Container image | Not published: this repository is a Go library, not a daemon; `.devcontainer/` and `.clusterfuzzlite/` are development and fuzzing containers only | [docs/packaging.md](../docs/packaging.md) |
| deb, rpm, Homebrew, AUR, Nix, Repology | Not packaged standalone: distributions vendor Go libraries from `proxy.golang.org` into downstream binaries, so Repology does not track a standalone package | [docs/packaging.md](../docs/packaging.md) |
| Shell completions and manpage | Not applicable: no CLI executable exists in this module | `GNUmakefile` |

- [VERIFY.md](VERIFY.md): how to verify a signed tag, release archive, CycloneDX SBOM, SLSA provenance attestation, and commit.
- [docs/packaging.md](../docs/packaging.md): notes for distribution maintainers (licence grant, Go toolchain floor, empty dependency set, reproducible build verification).
