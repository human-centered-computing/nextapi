# NextAI gateway v1

**Status:** Source-verified consumer route contract. Availability depends on the installation. See the [public implementation](https://github.com/human-centered-computing/nextai/blob/main/backend/src/main/java/org/hcc/nextai/ConsumerRoutes.java).

| Method | Path | NextAI permission |
|---|---|---|
| GET | `/api/nextai/gateway/v1/providers` | view |
| POST | `/api/nextai/gateway/v1/providers/{id}/generate` | create |

Use your installation’s authorized bearer token. Discover an enabled route; its `id` is not necessarily a vendor or model identifier. Submit only data authorized for that route and installation. A client-provided classification is not permission to expose institutional data. This specification does not assert that the proposed three-mode shielding is deployed.

Example request body (synthetic; choose a route ID discovered from the catalog):
```json
{"module":"NextAI","purpose":"Synthetic connectivity example","dataClassification":"PUBLIC","text":"What is 2 + 3?","maxOutputTokens":16}
```

Validation or policy may reject requests. Authentication and role failures are distinct from provider unavailability. Treat a model result as a draft requiring human review.

The proposed standalone contract (text, authorized model route and data class), distinct `SHIELD_UNAVAILABLE` error and draft retention are not part of this published v1 contract. See [draft](nextshield.md).
