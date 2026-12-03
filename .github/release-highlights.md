<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

<!--
The hand-written Highlights of the next GitHub release, read by
scripts/release-notes.sh. Two to four bullets, each
"* **<Headline>**: <one or two plain sentences>". No em dashes.
Rewrite it in the release-preparation commit of every version.
-->

* **In lockstep with pain001 0.0.92**: CI runs the client against a live pain001 0.0.92 server, and the vendored conformance kit, unchanged since 0.0.90, matches core's byte for byte.
* **Code scanning on CodeQL action 4.39.5**: `github/codeql-action` moves to 4.39.5 (CodeQL bundle 2.27.6), pinned by commit SHA.
* **Same API as 0.0.91**: only the version constant, and with it the `User-Agent`, changed in the Go source, so code written against 0.0.91 builds unchanged.
