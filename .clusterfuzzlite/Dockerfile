# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# ClusterFuzzLite build image for Go (AGENTS.md section 6.1), pinned by
# SHA-256 digest for OpenSSF Scorecard Pinned-Dependencies compliance.
FROM gcr.io/oss-fuzz-base/base-builder-go@sha256:4b2678ce8b54d4a44f341b067ee3efe52ea67f924d15026913ac965bd16177a0

COPY . $SRC/pain001-sdk-go
WORKDIR $SRC/pain001-sdk-go
COPY .clusterfuzzlite/build.sh $SRC/
