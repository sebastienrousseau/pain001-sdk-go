<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Migration guide

How to move existing Go callers onto `pain001-sdk-go` and how to upgrade
across `0.0.x` releases.

## Migrating from raw `net/http` calls

Services calling `pain001 serve` directly with `net/http` and ad-hoc
`map[string]any` payloads typically duplicate URL construction, bearer
header handling, timeout plumbing, and `422` body decoding.

| Raw HTTP pattern | `pain001-sdk-go` replacement |
| :--- | :--- |
| `http.Post(base+"/api/v1/ui/generate", ...)` | `client.Generate(ctx, csv, "payments.csv", pain001.Pain00100109, "")` |
| `http.Post(base+"/api/v1/ui/validate", ...)` | `client.Validate(ctx, csv, "payments.csv", pain001.Pain00100109, "sepa-sct")` |
| `http.Post(base+"/api/v1/check", ...)` | `client.Check(ctx, xmlDoc, "sepa-sct", "sepa")` |
| `req.Header.Set("Authorization", "Bearer "+key)` | `pain001.NewClient(baseURL, pain001.WithAPIKey(key))` |
| Manual `422` refusal parsing | `var refusal *pain001.RefusalError; errors.As(err, &refusal)` |
| Custom GET retry loop with `Retry-After` | `pain001.WithRetry(pain001.RetryPolicy{MaxAttempts: 3})` |
| Unwrapped endpoint (such as async jobs) | `client.Request(ctx, "POST", "/api/v1/generate/async", payload)` |

### Before (raw `net/http`)

```go
body, _ := json.Marshal(map[string]string{
    "content":      csv,
    "filename":     "payments.csv",
    "message_type": "pain.001.001.09",
})
req, _ := http.NewRequestWithContext(ctx, http.MethodPost, baseURL+"/api/v1/ui/generate", bytes.NewReader(body))
req.Header.Set("Content-Type", "application/json")
resp, err := http.DefaultClient.Do(req)
```

### After (`pain001-sdk-go`)

```go
client, err := pain001.NewClient(baseURL, pain001.WithAPIKey(apiKey))
if err != nil {
    return err
}
res, err := client.Generate(ctx, csv, "payments.csv", pain001.Pain00100109, "")
```

`pain001-sdk-go` caps response bodies at 64 MiB, keeps rejected payment
values out of `.Error()` strings so error logs never leak account data,
and enforces a 30-second per-call timeout by default.

## Migrating from OpenAPI-generated Go clients

Generated OpenAPI clients treat a `422` refusal from
`POST /api/v1/ui/generate` identically to a malformed-request `422`,
leaving callers to inspect raw response bytes to distinguish row
findings from schema errors.

With `pain001-sdk-go`:

1. Replace the generated package import with
   `pain001 "github.com/sebastienrousseau/pain001-sdk-go"`.
2. Catch `*pain001.RefusalError` with `errors.As(err, &refusal)` to read
   `refusal.Response.ValidationErrors` and
   `refusal.Response.SchemeViolations`.
3. Catch `*pain001.APIError` with `errors.As(err, &apiErr)` for all other
   non-2xx responses (`apiErr.Status`, `apiErr.DetailText()`,
   `apiErr.Issues()`).

## Server 0.0.86 and earlier vs 0.0.87 and newer

Before `pain001` 0.0.87, `POST /api/v1/ui/generate` returned HTTP `200`
with `{"success": false, "xml": null}` when rows failed validation. From
0.0.87 onwards, the server returns HTTP `422`, which `Generate` maps to
`*pain001.RefusalError`. Against an older 0.0.85 or 0.0.86 server, a
refusal returns an error wrapping `pain001.ErrNoDocument`; upgrade the
server to at least 0.0.87 to inspect structured refusal findings.

## Upgrading between `0.0.x` releases

- Versions move in `0.0.1` lockstep with the `pain001` suite.
- Update with `go get github.com/sebastienrousseau/pain001-sdk-go@v0.0.98`.
- While pre-`1.0`, any breaking change to exported Go identifiers is
  marked with a `Breaking:` entry in [`CHANGELOG.md`](https://github.com/sebastienrousseau/pain001-sdk-go/blob/main/CHANGELOG.md)
  and checked in CI by `gorelease` (`scripts/api-check.sh`).
