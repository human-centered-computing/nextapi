# NextAPI module catalog

This is an interface inventory, not a deployment registry. “Catalogued” means endpoint-level public contracts still need review. It does not imply the module exposes a public integration API. Index additions and owning repositories are maintained independently of any institution.

| Module | Public contract status | Entry |
|---|---|---|
| NextAgora | Catalogued | Contract review pending |
| NextAgro | API documentation not yet provided | No runnable operation listed. |
| NextAI | Source verified: gateway v1 | [Guide](nextai.md) · [OpenAPI](../openapi/nextai-gateway.json) |
| NextAPI | API documentation not yet provided | No runnable operation listed. |
| NextApproval | Catalogued | Contract review pending |
| NextArchitecture | API documentation not yet provided | No runnable operation listed. |
| NextArchive | API documentation not yet provided | No runnable operation listed. |
| NextArticle | API documentation not yet provided | No runnable operation listed. |
| NextAudit | API documentation not yet provided | No runnable operation listed. |
| NextCatalog | Catalogued | Contract review pending |
| NextCity | API documentation not yet provided | No runnable operation listed. |
| NextCode | Catalogued | Contract review pending |
| NextCollect | Catalogued | Contract review pending |
| NextConfig | Catalogued | Contract review pending |
| NextContribution | Catalogued | [Owning source](https://github.com/human-centered-computing/nextcontribution) |
| NextCouncil | API documentation not yet provided | No runnable operation listed. |
| NextData | API documentation not yet provided | No runnable operation listed. |
| NextDesign | Catalogued | Contract review pending |
| NextDeveloper | Catalogued | [Owning source](https://github.com/human-centered-computing/nextdeveloper) |
| NextDevOps | API documentation not yet provided | No runnable operation listed. |
| NextDocs | Catalogued | Contract review pending |
| NextEnergy | API documentation not yet provided | No runnable operation listed. |
| NextEthics | Catalogued | Contract review pending |
| NextEvidence | Catalogued | Contract review pending |
| nextevidence-public | API documentation not yet provided | No runnable operation listed. |
| NextFlow | Catalogued | Contract review pending |
| NextForm | Catalogued | Contract review pending |
| NextGeo | API documentation not yet provided | No runnable operation listed. |
| NextHealthy | API documentation not yet provided | No runnable operation listed. |
| NextHome | API documentation not yet provided | No runnable operation listed. |
| NextHuman | Catalogued | [Owning source](https://github.com/human-centered-computing/nexthuman) |
| NextHumanAI | API documentation not yet provided | No runnable operation listed. |
| NextHumanCenteredTransformationArchitect | API documentation not yet provided | No runnable operation listed. |
| NextID | Catalogued | [Owning source](https://github.com/human-centered-computing/nextid) |
| NextIntegration | API documentation not yet provided | No runnable operation listed. |
| NextIoT | API documentation not yet provided | No runnable operation listed. |
| NextKnowledge | API documentation not yet provided | No runnable operation listed. |
| NextLawyer | API documentation not yet provided | No runnable operation listed. |
| NextLedger | Catalogued | [Owning source](https://github.com/human-centered-computing/nextledger) |
| NextLife | Catalogued | Contract review pending |
| NextLife-Framework | API documentation not yet provided | No runnable operation listed. |
| NextLifeCoin | API documentation not yet provided | No runnable operation listed. |
| NextLog | Catalogued | [Owning source](https://github.com/human-centered-computing/nextlog) |
| NextMessage | Catalogued | Contract review pending |
| NextMonitor | Catalogued | [Owning source](https://github.com/human-centered-computing/nextmonitor) |
| NextNotify | Catalogued | [Owning source](https://github.com/human-centered-computing/nextnotify) |
| NextOpenSource | API documentation not yet provided | No runnable operation listed. |
| NextOrg | Catalogued | [Owning source](https://github.com/human-centered-computing/nextorg) |
| NextPerson | Catalogued | Contract review pending |
| NextProject | Catalogued | [Owning source](https://github.com/human-centered-computing/nextproject) |
| NextReport | API documentation not yet provided | No runnable operation listed. |
| NextResult | Catalogued | [Owning source](https://github.com/human-centered-computing/nextresult) |
| NextRoadmap | Catalogued | Contract review pending |
| NextRole | Catalogued | [Owning source](https://github.com/human-centered-computing/nextrole) |
| NextSearch | Catalogued | Contract review pending |
| NextSecurity | API documentation not yet provided | No runnable operation listed. |
| NextSetup | Catalogued | Contract review pending |
| NextShield | Java integration draft | [Draft](nextshield.md) |
| NextStorage | Catalogued | [Owning source](https://github.com/human-centered-computing/nextstorage) |
| NextSupport | Catalogued | [Owning source](https://github.com/human-centered-computing/nextsupport) |
| NextTask | Catalogued | Contract review pending |
| NextTeach | API documentation not yet provided | No runnable operation listed. |
| NextView | API documentation not yet provided | No runnable operation listed. |
| NextVision | Catalogued | Contract review pending |
| NextVoice | Catalogued | [Owning source](https://github.com/human-centered-computing/nextvoice) |
| NextVoiceCenter | API documentation not yet provided | No runnable operation listed. |
| NextVoiceResponse | API documentation not yet provided | No runnable operation listed. |
| NextVote | Catalogued | Contract review pending |
| NextWater | API documentation not yet provided | No runnable operation listed. |

Separate internal service: **NextGithub**. The localhost health contract is documented only; operational status is verified in NextSetup.

The 69 module identities follow the pinned [NextCatalog directory](https://github.com/human-centered-computing/NextCatalog/blob/8fd040083a17bc373dd6404ae3a56c3e143a83da/module-catalog.json).


Local module pages use `http://nextlife.localhost/nextapi/<module-id>` (lowercase, e.g. [NextShield](http://nextlife.localhost/nextapi/nextshield)). [Local operation samples](local-test-catalog.json) distinguish observed route checks, documented examples and isolated Java tests. Modules without a verified contract appear in the index without invented endpoints. Editing a sample in the portal does not send the edited request.

### Directory and diagnostic boundaries

- NextVoice's `GET /api/nextvoice/units` supports the form and QR destination picker and requires a session. NextOrg owns the institution-scoped directory; NextVoice consumes only eligible active destinations. An anonymous 401 or 403 from these catalog probes does not verify the unit picker.
- NextVoice → NextOrg operational failures use allowlisted technical codes in access-controlled NextLog application logs. No raw text, personal data, request bodies, or headers enter that diagnostic contract. The NextLog audit route is a separate capability. NextAPI does not submit diagnostics or GitHub issues and does not establish integration coverage for other modules.
