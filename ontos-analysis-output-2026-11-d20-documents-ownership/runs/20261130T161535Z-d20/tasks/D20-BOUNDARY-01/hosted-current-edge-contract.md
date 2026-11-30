# Exact hosted receiver contract

Shell serves `core.media.api.asset-current`, `moduleId=core.media`, `schemaVersion=1` from `assetCurrentRead` registration. `servedHostedOperationOf` derives that triple from registration, never request JSON. After gateway verification/redemption, `readVerifiedGatewayActor` must exist. The installed catalog lookup matches actor `appId` AND `buildMarker`. Its operation requirement must declare a person caller and match the full served triple.

An operation-family name or valid signature alone is insufficient. Refusal maps to authentication401; unavailable installed catalog maps to retryable503. The principal then reaches Core Current's own rights decision. Actor/carrier internals are owned by AUTH-T01; selected-company subject and three phases by CATALOG-T01/T06. This task does not repeat those traces.

Unit source has wrong schema version and different served-operation cases. Full mixed-version runtime receipt is NOT_RUN/PENDING_EXTERNAL #42. Exact frozen hosted-current integration proves signature/replay/requester behavior only, not a second deployment or arbitrary version rollout. No silent fallback is authorized.

- [app/apps/shell-super-app/api/core-hosted-operations.ts:59-113](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/apps/shell-super-app/api/core-hosted-operations.ts#L59-L113) — servedHostedOperationOf; callingModuleDeclaresHostedOperation; authenticateHostedOperationPrincipal
- [app/apps/shell-super-app/api/index.ts:3134-3149](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/apps/shell-super-app/api/index.ts#L3134-L3149) — coreHostedOperationsGroupLive
- [app/verticals/catalog/vertical.runtime-declaration.ts:764-774](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/catalog/vertical.runtime-declaration.ts#L764-L774) — commerce.catalog.requirement.core-media-current
- [app/packages/core-runtime/src/generated-reads/asset-current.ts:55-125](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/packages/core-runtime/src/generated-reads/asset-current.ts#L55-L125) — assetCurrentRead
- [app/apps/shell-super-app/tests/unit/core-hosted-operations.test.ts:169-262](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/apps/shell-super-app/tests/unit/core-hosted-operations.test.ts#L169-L262) — hosted-operation receiver tests
