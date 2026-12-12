<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Verifying a pain001-sdk-go release

Every release is built in GitHub Actions from an SSH-signed annotated tag
and carries checksums, a CycloneDX SBOM, and SLSA Build Level 2
provenance attestations.

## 1. Verify the signed tag

```sh
git clone https://github.com/sebastienrousseau/pain001-sdk-go
cd pain001-sdk-go
git config gpg.ssh.allowedSignersFile KEYS.asc
git verify-tag v0.0.98
```

`KEYS.asc` is in OpenSSH `allowed-signers` format; its git history is the
trust log.

## 2. Verify the release archive and CycloneDX SBOM checksums

```sh
gh release download v0.0.98 --repo sebastienrousseau/pain001-sdk-go
sha256sum -c SHA256SUMS
```

## 3. Verify SLSA build provenance

```sh
gh attestation verify pain001-sdk-go-0.0.98.tar.gz \
  --repo sebastienrousseau/pain001-sdk-go
gh attestation verify pain001-sdk-go-0.0.98.cdx.json \
  --repo sebastienrousseau/pain001-sdk-go
```

## 4. Verify the Go module checksum database entry

```sh
curl -fsS https://sum.golang.org/lookup/github.com/sebastienrousseau/pain001-sdk-go@v0.0.98
```

## 5. Verify a commit

```sh
git config gpg.ssh.allowedSignersFile KEYS.asc
git verify-commit HEAD
```

Every commit also carries a `Signed-off-by` trailer (Developer
Certificate of Origin), enforced on pull requests by `dco.yml`.
