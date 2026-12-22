# NextShield and NextAI: integration draft

**Status: Draft.** The Java version and the three-class gateway integration are being verified in an isolated synthetic test environment. This page is not a promise of production deployment or provider authorization.

| Effective class | Behavior |
|---|---|
| Independently verified public | Shield is not required. Use an authorized model route. |
| Internal | NextShield normal masking before a policy-permitted model request. |
| Confidential | NextShield deep masking; institution-controlled verified local model only, no external fallback. |

Protected traffic must stop before model dispatch when Shield is unreachable or has not performed the required operation. Proposed HTTP 503 code: `SHIELD_UNAVAILABLE`. Default English: “NextShield is unavailable. Your request was not sent.” Retain the caller’s draft. Restoration failure after model dispatch is a distinct error; never claim that a sent request was not sent.

Stateless restoration is separately authorized: the caller resubmits the original, initial masked text, and processed masked result with the verification receipt. The intended service does not retain text, mappings or transaction history. Only approved masked text goes to the model. Masking is not a guarantee of anonymization.

[Public module source](https://github.com/human-centered-computing/nextshield)

## Private Java API: mask, edit and restore

This is the Java pilot contract, not a public browser API. Authenticate the calling service with its authorized mTLS client certificate. Use `application/x-www-form-urlencoded` and UTF-8 for both POSTs.

| Step | Endpoint | Form values and response |
| --- | --- | --- |
| Read readiness | `GET /v1/health` | With the authorized client certificate, returns HTTP 200 and `OK`. |
| Mask | `POST /v1/mask` | `text`, `mode=normal\|strict`. Retain the masked UTF-8 body and the `X-NextShield-Receipt` header in the calling context. |
| Restore after editing | `POST /v1/restore` | `original`, exact initial `masked` output, edited `processed` masked text, the same `mode`, and the receipt. Returns the edited UTF-8 result with the original values restored if token checks pass. |

Synthetic example: mask `E-posta: fixture@example.invalid`, preserve the emitted mask token unchanged while adding a synthetic report heading, then restore with the original and exact first masked result. A mismatched or missing token or receipt must fail, not guess. The isolated Java mTLS suite verifies masking, edited restoration, certificate rejection, invalid requests and an empty service log.

## Localhost synthetic test API

The [NextShield workspace](http://nextlife.localhost/nextshield) and [NextAPI module page](http://nextlife.localhost/nextapi/nextshield) use the same localhost-only adapter. The browser uses its existing authorized NextID session. Both fixed test POSTs require same-origin JSON and a signed local administrator token. Do not paste real data, session tokens, or service credentials into examples.

| Method and path | Example request | Successful response |
| --- | --- | --- |
| `GET /api/nextshield/health` | No body | HTTP 200 from the Java readiness check |
| `POST /api/nextshield/test/mask` | `{"fixtureId":"contact","mode":"strict","text":"E-posta: test-42@demo.invalid\nKurum üyeliği: Demo Team"}` (omit `text` to use the default fixture; accepts `"normal"` or `"strict"`) | `original`, `masked`, `mode`, `receipt` |
| `POST /api/nextshield/test/restore` | Copy the masking result's `original`, `masked`, `mode` and `receipt`. Add `processed` with the exact current mask tokens once each. Example in strict mode: `Kullanıcının e-posta adresi <email token> olup <organization token> kurumuna üyeliği bulunmaktadır.` The fixed `"Rapor: "` transformation is also accepted. | `restored` contains the edited heading plus the original values |

This adapter accepts only the synthetic fixture and bounded test wording; raw identifiers, unknown or duplicated mask tokens and unrelated wording are rejected. Generic mask and restore endpoints are not exposed through the portal. Local health alone is not proof that masking worked. The complete normal/strict browser test is separate from any institutional release.

## Private Java API: typed one-way sanitization

`POST /v1/sanitize` is not a portal operation. The authorized internal workload uses mTLS and UTF-8 form fields `text`, `mode=strict`, `profile`, and `format`.

| Profile | Format | Output |
| --- | --- | --- |
| `nextvoice-feedback-text-v1` | `TEXT` | Plain text with recognized sensitive patterns redacted; unknown personal details may remain. |
| `nextvoice-feedback-json-v1` | `JSON` | Allowlisted JSON; eligible kind values remain, title and description become fixed placeholders, and unknown fields are dropped. |

For JSON, serialize the input object into the form's `text` field (synthetic example: `{"title":"Test Heading"}` returns `{"title":"[NS_REDACTED]"}`). The server binds profiles to the authenticated workload; unknown profiles or malformed input are rejected. This operation returns no restoration receipt or mapping and does not authorize publication. Block on failure; never use the unprocessed input as a fallback.
