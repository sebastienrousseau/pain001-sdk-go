# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# ClusterFuzzLite build image for Go (AGENTS.md section 6.1), pinned by
# SHA-256 digest for OpenSSF Scorecard Pinned-Dependencies compliance.
FROM gcr.io/oss-fuzz-base/base-builder-go@sha256:7c0be462fbbc00d0ae42c413b263b489b335d05972181328ac1f7e4ccdf30403

COPY . $SRC/pain001-sdk-go
WORKDIR $SRC/pain001-sdk-go
COPY .clusterfuzzlite/build.sh $SRC/
