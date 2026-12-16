# NextAPI module catalog

This is an interface inventory, not a deployment registry. “Catalogued” means endpoint-level public contracts still need review. It does not imply the module exposes a public integration API. Index additions and owning repositories are maintained independently of any institution.

| Module | Public contract status | Entry |
|---|---|---|
| NextAgora | Catalogued | Contract review pending |
| NextAI | Source verified: gateway v1 | [Guide](nextai.md) · [OpenAPI](../openapi/nextai-gateway.json) |
| NextApproval | Catalogued | Contract review pending |
| NextCatalog | Catalogued | Contract review pending |
| NextCode | Catalogued | Contract review pending |
| NextCollect | Catalogued | Contract review pending |
| NextConfig | Catalogued | Contract review pending |
| NextContribution | Catalogued | [Owning source](https://github.com/human-centered-computing/nextcontribution) |
| NextDesign | Catalogued | Contract review pending |
| NextDeveloper | Catalogued | [Owning source](https://github.com/human-centered-computing/nextdeveloper) |
| NextDocs | Catalogued | Contract review pending |
| NextEthics | Catalogued | Contract review pending |
| NextEvidence | Catalogued | Contract review pending |
| NextFlow | Catalogued | Contract review pending |
| NextForm | Catalogued | Contract review pending |
| NextHuman | Catalogued | [Owning source](https://github.com/human-centered-computing/nexthuman) |
| NextID | Catalogued | [Owning source](https://github.com/human-centered-computing/nextid) |
| NextLedger | Catalogued | [Owning source](https://github.com/human-centered-computing/nextledger) |
| NextLife | Catalogued | Contract review pending |
| NextLog | Catalogued | [Owning source](https://github.com/human-centered-computing/nextlog) |
| NextMessage | Catalogued | Contract review pending |
| NextMonitor | Catalogued | [Owning source](https://github.com/human-centered-computing/nextmonitor) |
| NextNotify | Catalogued | [Owning source](https://github.com/human-centered-computing/nextnotify) |
| NextOrg | Catalogued | [Owning source](https://github.com/human-centered-computing/nextorg) |
| NextPerson | Catalogued | Contract review pending |
| NextProject | Catalogued | [Owning source](https://github.com/human-centered-computing/nextproject) |
| NextResult | Catalogued | [Owning source](https://github.com/human-centered-computing/nextresult) |
| NextRoadmap | Catalogued | Contract review pending |
| NextRole | Catalogued | [Owning source](https://github.com/human-centered-computing/nextrole) |
| NextSearch | Catalogued | Contract review pending |
| NextSetup | Catalogued | Contract review pending |
| NextShield | Java integration draft | [Draft](nextshield.md) |
| NextStorage | Catalogued | [Owning source](https://github.com/human-centered-computing/nextstorage) |
| NextSupport | Catalogued | [Owning source](https://github.com/human-centered-computing/nextsupport) |
| NextTask | Catalogued | Contract review pending |
| NextVision | Catalogued | Contract review pending |
| NextVoice | Catalogued | [Owning source](https://github.com/human-centered-computing/nextvoice) |
| NextVote | Catalogued | Contract review pending |

Local module pages use `http://nextlife.localhost/nextapi/<module-id>` (lowercase, e.g. [NextShield](http://nextlife.localhost/nextapi/nextshield)). [Local operation samples](local-test-catalog.json) distinguish observed route checks, documented examples and isolated Java tests. Modules without a verified contract appear in the index without invented endpoints. Editing a documentation example does not send a request. The dedicated NextShield localhost synthetic test is separate and explicitly runs its authorized test operation.
