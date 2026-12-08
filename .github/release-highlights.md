<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

* **In lockstep with pain001 0.0.96**: CI runs the client against a live pain001 0.0.96 server, and the vendored conformance kit, unchanged since 0.0.90, matches core's byte for byte.
* **Suite Consistency**: a daily workflow runs the core's ecosystem check and fails when any family publication is missing or disagrees with the suite version.
* **Same API as 0.0.95**: only the version constant, and with it the `User-Agent`, changed in the Go source, so code written against 0.0.95 builds unchanged.
