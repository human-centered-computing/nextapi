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
