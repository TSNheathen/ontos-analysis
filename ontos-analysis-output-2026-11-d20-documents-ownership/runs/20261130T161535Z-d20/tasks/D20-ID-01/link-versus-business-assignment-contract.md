# Technical link versus business assignment — e204e62807a2485f962dc83b3a79d1ef7b24a288

D20-Q03: NO_CHANGE (static). Core `media_links` stores tenant, asset FK, technical owner-qualified target, linkSource/linkKind and provenance. Catalog owns assignment-set, assignments and historical revision writes. Upload payload has no business target; reserve/rename do not insert media_links. Search of core-runtime src finds mediaLinks only in schema/export lists, not a D20 link writer.

Catalog's current projection reconstructs A from its persisted ownerTenantId/ownerModuleId/ownerResourceType/ownerResourceId and consumes Core's exact owner answer. Core link absent/stale/B is not consulted by those paths; it neither rewrites A nor grants access. No synchronization or universal link API is required. This is bounded source observation, not an injected stale-link runtime PASS.

Sources: https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/packages/core-runtime/src/db/schema.ts#L1017-L1109; https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/packages/core-runtime/src/media/upload-contract.ts#L31-L93; https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/catalog/src/persistence/catalog-document-reads.ts#L17-L114; https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/catalog/src/persistence/catalog-media-persistence.ts#L295-L357; https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/docs/adr/0031-core-media-launch-single-version-current.md#L25-L64.

General link isolation/disclosure receipt remains PENDING_EXTERNAL #34. Catalog task consumes this contract; no second assignment trace requested.
