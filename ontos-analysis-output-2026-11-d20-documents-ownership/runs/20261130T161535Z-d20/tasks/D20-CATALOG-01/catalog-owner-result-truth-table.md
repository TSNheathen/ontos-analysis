# Catalog owner outcome table

| Core result | Catalog result |
|---|---|
| AVAILABLE exact ref/revision1 | AVAILABLE with same owner current |
| ABSENT / CURRENT_UNVERIFIED / UNAVAILABLE exact ref | same per-assignment kind |
| Whole-call Forbidden | FORBIDDEN for every requested ref, not absent |
| Whole-call NotFound / Rejected / Unavailable | ReadHandlerUnavailable / public503 |
| Entry at requested position names wrong ref | RESOURCE_MISMATCH; foreign fields not exposed |
| Missing entry or foreign-owner assignment | internal OWNER_CHECK_REQUIRED; whole public503 |
| Surplus entries | whole-call unavailable |
| Duplicate requested A | one owner request; separate Catalog facts preserved |
| Response A duplicated for requested A,B | second assignment RESOURCE_MISMATCH |

This is source-level behavior. Unit test source is present; execution of these exact adapter tests not established here. No negative/no-effect runtime claim follows. Whole-read503 acceptance is REPORTED_APPROVED in Recorded decisions, not independently verified session provenance. No partial-success public enum is proposed.

- [app/verticals/catalog/src/integrations/core-media-owner.ts:46-121](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/catalog/src/integrations/core-media-owner.ts#L46-L121) — coreMediaOwnerAvailability; answered; answerOf
- [app/verticals/catalog/shared/domain/catalog-media-assignment.ts:128-156](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/catalog/shared/domain/catalog-media-assignment.ts#L128-L156) — sameCatalogDocumentResourceRef; evaluateCatalogCurrentUse
- [app/verticals/catalog/shared/apis/catalog-document-current.ts:13-35](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/catalog/shared/apis/catalog-document-current.ts#L13-L35) — CatalogDocumentCurrentRequestSchema; CatalogDocumentCurrentResponseSchema
- [app/verticals/catalog/src/api/catalog-document-current.read.ts:72-142](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/catalog/src/api/catalog-document-current.read.ts#L72-L142) — runCatalogDocumentCurrent; catalogDocumentCurrentRead
- [app/verticals/catalog/tests/unit/catalog-document-current-read.test.ts:171-381](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/catalog/tests/unit/catalog-document-current-read.test.ts#L171-L381) — Catalog document Current bound to Core Media
- [app/docs/architecture/CORE_MEDIA.md:155-166](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/docs/architecture/CORE_MEDIA.md#L155-L166) — Recorded decisions
