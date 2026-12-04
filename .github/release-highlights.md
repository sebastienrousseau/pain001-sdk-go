<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

<!--
The hand-written Highlights of the next GitHub release, read by
scripts/release-notes.sh. Two to four bullets, each
"* **<Headline>**: <one or two plain sentences>". No em dashes.
Rewrite it in the release-preparation commit of every version.
-->

* **0.0.93 is the next published version**: 0.0.92 has no GitHub release because its Release run stopped at tag verification, since the key that signed the v0.0.92 tag was not yet in `KEYS.asc`. `KEYS.asc` now trusts that key, so the v0.0.93 tag verifies and 0.0.93 is the next version on GitHub Releases.
* **In lockstep with pain001 0.0.93**: CI runs the client against a live pain001 0.0.93 server, and the vendored conformance kit, unchanged since 0.0.90, matches core's byte for byte.
* **API check compares with the released tag**: `scripts/api-check.sh` compares HEAD with the current version's own tag once it is released, so the API-breakage check no longer fails between a release and the next version bump.
* **Same API as 0.0.92**: only the version constant, and with it the `User-Agent`, changed in the Go source, so code written against 0.0.92 builds unchanged.
