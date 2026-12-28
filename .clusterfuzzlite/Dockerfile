# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# ClusterFuzzLite build image for Go (AGENTS.md section 6.1), pinned by
# SHA-256 digest for OpenSSF Scorecard Pinned-Dependencies compliance.
FROM gcr.io/oss-fuzz-base/base-builder-go@sha256:8c2efe0626c46a094ff31a9f2764e535dd0e46c7c7e1243ec120ed1cd62b235a

COPY . $SRC/pain001-sdk-go
WORKDIR $SRC/pain001-sdk-go
COPY .clusterfuzzlite/build.sh $SRC/
