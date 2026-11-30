# Upload state contract — e204e62807a2485f962dc83b3a79d1ef7b24a288

Canonical field definitions are consumed from ../D20-ID-01/identity-field-schema-map.json. This task owns provenance in ingest-provenance-state-map.json, not another schema or read-guarantee audit.

Reserve writes one uploaded asset under its Action invocation ID with required declared size/hash. No bytes move inside reserve. Byte hop streams outside a Core DB transaction. Only host-produced read-back evidence feeds confirm. A full, framing-consistent, unchanged read agreeing with the reservation may cause conditional uploaded→ready; actual size/hash, sealedAt and optional pin are recorded. A proven different object causes failed and commit-then-reject422. Unverifiable outcomes remain retryable503, never time-based failed. A later confirmer follows ready/failed row instead of flipping it. Scanning has no producer.

Metadata before ready/after failed never publishes size/hash as verified. Confirm success is exactly ready+ref+actual size/hash; reservation is not success. No filename/hash deduplication, link/assignment write, scanner, cleanup/deletion or product size cap is introduced. Provider maximum check is technical; configured part-size limits belong OPS. No constant changed.

Evidence: https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/packages/core-runtime/src/media/repository.ts#L171-L229; https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/packages/core-runtime/src/modules/actions/confirm-asset.action.ts#L82-L155; https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/packages/core-runtime/src/media/verification.ts#L94-L134; https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/packages/core-runtime/src/media/public-contract.ts#L8-L112.

Exact CI-TEST-166/168/169/182/184 supports stated tested recovery outcomes; it does not prove every negative no-effect property or restart/expiry SLA. See inherited-ci-assertions.json. #34/#77 canonical audit review remains pending, independently of direct product CI evidence.
