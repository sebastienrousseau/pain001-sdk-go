# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# ClusterFuzzLite build image for Go (AGENTS.md section 6.1), pinned by
# SHA-256 digest for OpenSSF Scorecard Pinned-Dependencies compliance.
FROM gcr.io/oss-fuzz-base/base-builder-go@sha256:5e5fd566fafbe569462e0d325e521bd090a339eb29550e7ad33b9667a80414d1

COPY . $SRC/pain001-sdk-go
WORKDIR $SRC/pain001-sdk-go
COPY .clusterfuzzlite/build.sh $SRC/
