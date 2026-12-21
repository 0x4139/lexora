# Fixture: Go API (Go)

| Signal | Where |
|---|---|
| `accounts.password_hashing` | `main.go` (bcrypt) |
| `ai.openai` | `go.mod` |
| `api.graphql` | `go.mod` (gqlgen), `graph/schema.graphqls` |
| `api.openapi` | `openapi.yaml` |
| `email.aws_ses` | `go.mod` |
| `embeds.hcaptcha` | `web/index.html` |
| `embeds.mapbox` | `web/index.html` |
| `embeds.youtube` | `web/index.html` |
| `error_tracking.sentry` | `go.mod` |
| `hosting.aws` | `deploy/main.tf` |
| `payments.payu` | `main.go` |
| `payments.stripe` | `go.mod`, `main.go` (the hard-coded test key is redacted in the excerpt) |
| `shipping.cargus` | `main.go` |
| `uploads.go` | `main.go` (`FormFile`) |
