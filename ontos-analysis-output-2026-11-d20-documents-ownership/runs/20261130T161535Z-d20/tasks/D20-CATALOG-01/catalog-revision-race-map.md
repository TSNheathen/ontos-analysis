# Catalog revision/race map

1. Transaction reads target assignments and setRevision N.
2. Core declared call runs with no Catalog transaction open.
3. Second transaction reads same target with owner evidence. Different setRevision => unavailable; no mixed snapshot returned. Missing proof also fails response validation.

Assign/remove/reorder lock the owner-local set and append set/assignment revisions. Purpose is set on assign; no direct purpose-update method exists in the inspected service. A purpose replacement uses explicit remove/assign and therefore changes set revision. A future writer must preserve this invariant.

Existing unit `is unavailable when the assignment set changed while the owner answered` simulates A/N -> B/N+1. It is static test evidence, not an executed race proof. Explicit remove/reorder/purpose concurrent variants are not separately proven. Do not duplicate #34 runtime; any unique regression belongs in this existing Catalog harness. Verify typed unavailable and no business write/grant/Media mutation by readback.

Foreign tenant is rejected before transaction; absent target not-found; empty set returns without owner call. The test named foreign/empty/absent actually asserts foreign and empty only, so its title is not absent-target execution proof.

- [app/verticals/catalog/src/api/catalog-document-current.read.ts:72-142](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/catalog/src/api/catalog-document-current.read.ts#L72-L142) — runCatalogDocumentCurrent; catalogDocumentCurrentRead
- [app/verticals/catalog/src/persistence/catalog-document-reads.ts:69-201](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/catalog/src/persistence/catalog-document-reads.ts#L69-L201) — decodeAssignments; catalogDocumentReadsForScope
- [app/verticals/catalog/src/persistence/catalog-media-persistence.ts:176-424](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/catalog/src/persistence/catalog-media-persistence.ts#L176-L424) — saveRevision; incrementSet; updateRow; assign; reorder; remove
- [app/verticals/catalog/tests/unit/catalog-document-current-read.test.ts:171-381](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/catalog/tests/unit/catalog-document-current-read.test.ts#L171-L381) — Catalog document Current bound to Core Media
