# NextAPI
Public API catalog for the Human-Centered Computing / NextLife ecosystem.

Start with the [module catalog](docs/catalog.md) or [NextAI quickstart](docs/nextai.md). The [NextAI gateway OpenAPI document](openapi/nextai-gateway.json) is machine-readable. The [NextShield integration draft](docs/nextshield.md) is not a released contract.

**Published documentation does not mean anonymous access or production availability.** Each installation must authorize callers and independently verify its deployment, route, roles and transport. Examples use a reserved sample hostname and synthetic data. No credentials, real records, infrastructure addresses, or admin-only procedures belong here.

## Contract status
- **Source verified:** Checked against published source; not a deployment or availability claim.
- **Draft:** Not an integration commitment; do not depend on it in production.
- **Catalogued:** Module indexed; public-facing API and permissions still need review. Some modules may ultimately have no direct consumer API.

## Add a module contract
Record the owning module, interface version, exact public source revision, paths and request/response schemas, caller roles, errors, example.invalid fixtures, and evidence of compatibility tests. Verify authentication and network transport separately. Prefer importing an OpenAPI file from the owning module rather than maintaining two independent copies.

[Türkçe başlangıç](README.tr.md)
