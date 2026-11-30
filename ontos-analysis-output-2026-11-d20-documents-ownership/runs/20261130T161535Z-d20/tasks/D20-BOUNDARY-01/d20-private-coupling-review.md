# Bounded D20 private-edge inspection

Scope: Catalog document read, Core owner adapter, runtime requirement, Catalog document/media persistence, Shell hosted receiver/route, and existing real HTTP handoff test. This is not a global import graph or SCC audit.

Catalog imports published `@app/core-runtime`, `/sdk`, `/sdk/core`, `/sdk/read` and owner-local Catalog contracts/persistence. The package exports these paths. The adapter does not import Core Media repository/generated handler or object store, and request contains refs only. Shell intentionally hosts Core public byte/receiver surfaces; hosting does not transfer ownership. Existing Catalog boundary test checks the named sources, not every module in the repository.

The cross-process integration uses exported `@app/core-runtime/testing/*` and `@app/shell-super-app/testing/api-key-gateway-native` helpers. Public HTTP drives compiled Catalog Actions/Read and Shell. Disposable admin SQL seeds prerequisites and reads back history/Core row; that test oracle is not a production bypass or a private foreign fixture import. No claim that production Catalog can access Core tables.

Global private/release/graph assertions remain PENDING_EXTERNAL #41/#42. No new checker or duplicate review introduced.

- [app/verticals/catalog/src/api/catalog-document-current.read.ts:26-32](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/catalog/src/api/catalog-document-current.read.ts#L26-L32) — catalogDocumentCurrentCalls
- [app/verticals/catalog/src/integrations/core-media-owner.ts:46-121](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/catalog/src/integrations/core-media-owner.ts#L46-L121) — coreMediaOwnerAvailability; answered; answerOf
- [app/verticals/catalog/tests/unit/catalog-core-media-boundary.test.ts:24-105](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/catalog/tests/unit/catalog-core-media-boundary.test.ts#L24-L105) — BOUNDARY_SOURCES; companyNarrowedRelay
- [app/scripts/integration/core-media-catalog-handoff.test.mts:390-508](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/scripts/integration/core-media-catalog-handoff.test.mts#L390-L508) — realCatalogHandoff
