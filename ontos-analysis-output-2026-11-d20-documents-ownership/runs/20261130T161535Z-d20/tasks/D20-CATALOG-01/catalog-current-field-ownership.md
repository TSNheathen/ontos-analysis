# Catalog field ownership

Catalog owns `target` (Product/Variant), `assignmentId`, `assignmentRevision`, `order`, `purpose`, `setRevision`, and assignment history. `resourceRef` is an opaque owner-qualified identity, not bytes, a URL, or a grant. Assignment and target tenants must match. `moduleId`, `resourceType`, `resourceId`, `tenantId` all participate in identity equality.

Core owns the Media Asset and Current answer. The supported request is `{mediaAssetRefs: nonempty[]}`; it contains no Catalog target/purpose/order/history. Core `AVAILABLE` carries exact same ref and literal `revision=1`; Catalog does not invent a version or `revisionId`. Catalog's generic owner-revision schema has optional revisionId, but this Core adapter never supplies it. Company is transport scope, not an assignment field or asset transfer.

Media field-schema details remain owned by D20-ID-01-T02 (`identity-field-schema-map.json`), consumed at primary-pass completion (same frozen SHA); this artifact only maps consumer fields. The identity map confirms Core legalEntityId is internal/nullable, not a field copied into Catalog assignment.

- [app/verticals/catalog/shared/domain/catalog-media-assignment.ts:16-67](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/catalog/shared/domain/catalog-media-assignment.ts#L16-L67) — CatalogDocumentResourceRefSchema; CatalogMediaAssignmentSchema
- [app/verticals/catalog/shared/apis/catalog-document-current.ts:13-35](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/catalog/shared/apis/catalog-document-current.ts#L13-L35) — CatalogDocumentCurrentRequestSchema; CatalogDocumentCurrentResponseSchema
- [app/packages/core-runtime/src/media/current-contract.ts:27-60](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/packages/core-runtime/src/media/current-contract.ts#L27-L60) — AssetCurrentRequestSchema; AssetCurrentResponseSchema
- [app/verticals/catalog/src/integrations/core-media-owner.ts:46-121](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/catalog/src/integrations/core-media-owner.ts#L46-L121) — coreMediaOwnerAvailability; answered; answerOf
