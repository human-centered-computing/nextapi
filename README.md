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

## Local developer pretest

The NextLife portal entry is [NextAPI](http://nextlife.localhost/nextapi). The separate, loopback-only tool below is for developer pretests, not part of the portal.

Run `./playground/start-local.command` and open [127.0.0.1:8794](http://127.0.0.1:8794/).
NextAI and NextShield documentation sits beside editable, prefilled synthetic JSON.
Editing and validating these examples runs entirely in the browser and makes no
provider call. The separately labeled live buttons run unauthenticated, fixed
read-only GET probes against `nextlife.localhost` and report status metadata only.
A 401/403 does not prove provider operation; a NextShield 503 does not prove masking
operation or implement the proposed response contract. No authenticated writes,
custom upstreams, response bodies or secrets are supported. Use synthetic input only.

An operator can optionally attach a completed, normalized receipt from the
separate disposable Java NextShield mTLS runner with
`./playground/start-local.command --shield-evidence /path/to/evidence.json`.
The UI shows only allowlisted test results, labelled as a recorded isolated API
exercise, never as a portal response. It does not run Docker from the browser.
