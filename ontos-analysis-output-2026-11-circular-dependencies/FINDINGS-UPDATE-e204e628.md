# Aktualizace nálezů #39 – `e204e628`

**Aktuální pin:** `e204e62807a2485f962dc83b3a79d1ef7b24a288`. **Původní statický audit a všech 49 původních testů:** `a6378d3a6ae6fe4cb6a555304a23b54c9c3bab65`. Starší výsledek není přenesen jako test na nový pin.

[Strojový registr](findings.json) · [Přehled show-me](../ontos-analysis-show-me-2026-11-circular-dependencies/index.html) · [Testy](runs/root39-delta-e204e628/tests.json) · [Historický audit](runs/root39-20261126T162205Z-e8fe77fd/report/index.html) · [Historické ověření před opravou](runs/root39-pre-fix-20261126T165144Z-f0026e/report/summary.md)

## Závěr

- **#41:** 41 manifestů, 207 produkčních hran (dříve 215), 19 vývojových. Členská množina produkční SCC zůstala stejná (8); po zahrnutí vývojových hran 12. Dev-only graf je acyklický. Není to důkaz běhového cyklu.
- **#99:** čistá migrace PostgreSQL 18.6 a read-only katalog potvrdily nesoulad 10/11: pozorovací a uzavírací rutina stále požadují 11, otevření vkládá vyřazenou kategorii, CHECK ji nepovoluje. Neověřený je celý Party→CCC průchod i dopad na nasazenou DB.
- **#97/#98:** testy potvrdily fail-fast host, pokračování po typované chybě, oddělené claimy a blokování seal nevyřízenou prací. Neukazují samostatné pokračování po fatálním pádu workera ani kompletní Privacy/SpiceDB dráhu.
- **#42/#96:** přibyla explicitní podmínka kompatibility UI-kit singletonu při ověřování úplného release kandidáta; není to běhový cyklus. **#95:** vybrané Core system workloads už neprocházejí stage parserem a mají oddělené enrollment. **#68:** změněná cesta uzavření a záznamu Cart kandidáta zůstává otevřená pro test settlementu. Žádný historický nález nebyl prohlášen za opravený.

## Diff, pravidla a hranice

- Porovnány přesné stromy baseline → pin: 1 813 záznamů (`M` 1 504, `A` 275, `D` 32, `R` 2). [Úplný seznam cest](runs/root39-delta-e204e628/source-delta.json), [graf](runs/root39-delta-e204e628/graph-delta.json), [aktuální issue metadata](runs/root39-delta-e204e628/authority.json). Dvě přesunuté položky: Pricing test fixture do Commerce Cart finalization contracts a Shell Tailwind konfigurace do negativní lint fixture. Nezaměňovat přesunutí testu/config za novou běhovou hranu.
- Aktuální issue #39 a všech 20 dětí je OPEN; task-index publikované větve se shoduje s místním. Shodný v2 blob ve třech větvích, v1/v2 vlastníci zachováni. Ontos #253 aktualizováno, bez změny stavu. Nové [ADR-0032](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/docs/adr/0032-one-coresdk-for-platform-and-tenant-modules.md) je `proposed`, nikoli implementovaná autorita. 11 externích úloh se neopakovalo; peer evidence `PENDING_EXTERNAL`.
- Ověření je omezený rozdílový průchod: všechny aktivní úlohy, 39 historických nálezů, cílené nové kotvy a testy; ne nový úplný runtime/import/SQL graf ani plná produktová akceptace. Nezměněné přímé kotvy zachovávají starý statický důkaz, nikoli nový runtime výsledek.

## Všech 20 aktivních úloh

### [CORE-01 / #95](https://github.com/TechsioCZ/ontos-analysis/issues/95)

**REOPENED_STATIC_DELTA** — Bounded e204e628 source-only recheck, not native activation. Shell bootstrapStageAccounts → reconcileStageContextBootstraps → reconcileTenantIdentity → bootstrapTenantAccess: first-stage identity still precedes access intent/projection, no self-prerequisite on the traced path. SecureRandom layer is explicit in the Shell script; the workload branch now separates bootstrap account binding from a dedicated Core enrollment path. No live catalog, workload or SpiceDB receipt.

Kotvy na novém pinu: [bootstrap-stage-accounts.mts:57](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/apps/shell-super-app/scripts/bootstrap-stage-accounts.mts#L57), [bootstrap-stage-accounts.mts:187](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/apps/shell-super-app/scripts/bootstrap-stage-accounts.mts#L187), [stage-accounts-bootstrap-runtime-infrastructure.ts:312](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/apps/shell-super-app/api/auth/stage-accounts-bootstrap-runtime-infrastructure.ts#L312), [stage-context-bootstrap.ts:583](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/packages/core-runtime/src/install/stage-context-bootstrap.ts#L583), [stage-context-bootstrap.ts:595](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/packages/core-runtime/src/install/stage-context-bootstrap.ts#L595), [stage-context-bootstrap.ts:606](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/packages/core-runtime/src/install/stage-context-bootstrap.ts#L606).

- `39:95:NO-FIRST-GRANT-CYCLE` — **RETAINED_STATIC_COUNTEREVIDENCE**: Current reconcileTenant runs identity before bootstrapTenantAccess (583–599), then workload binding (604–623); script crypto layer changed, not this order. Exact stage route only.
- `39:95:WORKLOAD-PROVISION` — **REOPENED_STATIC_DELTA**: Bootstrap itself is still a binding writer, not general module credential issuance. Removed core.media.integrity from STAGE_DECLARED_WORKLOAD_KEYS; parseStageAccountsFile now rejects all declared Core system keys and names the separate enrollment action. New system-workload-enrollment.ts creates/binds Core system principals through that action. resolveEnrolled now rejects a recorded system key for another workload; the previous registerSystemWorkload export implementation moved to system-workload-registration.ts:27. Narrow the historical missing-provider claim to within this bootstrap path; do not claim missing feature or verified enrollment.
- `39:95:CATALOG-PARITY` — **RETAINED_UNVERIFIED**: stageAccessModules still loads shipped authorization artifact; separate live Composition parity and first projection are not established.
- `39:95:WORKLOAD-DOC-LIST` — **REOPENED_STATIC_DELTA**: DEPLOYMENT.md:304 still enumerates five keys, versus expanded stage schema (e.g. GTIN calls and source-profile-proof) and explicit Core system-key exclusion. Existing mismatch persists but the actual accepted set changed; no statement about active bindings.

### [CORE-02 / #96](https://github.com/TechsioCZ/ontos-analysis/issues/96)

**REOPENED_STATIC_DELTA** — Bounded Composition validator/publisher/Gateway witnesses. Intrinsic compatibility and SCC guard retained, delegated revision/build/audience pins unchanged, and complete-observation lease still applies. New UI-kit strict-singleton version/fallback verification adds an explicit Shell/remote compatibility prerequisite to complete candidate observation, including refresh, rather than a new runtime call or closed cycle. New tenantThemeRead registration in module-operation-execution.ts is not proof of a new intrinsic dependency.

Kotvy na novém pinu: [application-composition.ts:241](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/packages/core-runtime/src/modules/application-composition.ts#L241), [application-composition.ts:640](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/packages/core-runtime/src/modules/application-composition.ts#L640), [application-composition.ts:651](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/packages/core-runtime/src/modules/application-composition.ts#L651), [module-dependency-contracts.ts:334](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/packages/core-runtime/src/modules/module-dependency-contracts.ts#L334), [module-operation-execution.ts:324](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/packages/core-runtime/src/modules/module-operation-execution.ts#L324), [gateway-delegation-issuer.ts:625](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/apps/shell-super-app/api/auth/gateway-delegation-issuer.ts#L625).

- `39:96:NO-DECLARED-CYCLE` — **RETAINED_STATIC_COUNTEREVIDENCE**: validateApplicationCompositionCandidate still checks exact intrinsic operations and then assertAcyclicDependencies; version regex edit equivalent for these digits. Tenant operation, registered workload and Shell federation requirements are not automatically reciprocal intrinsic cycles.
- `39:96:REBIND` — **RETAINED_UNCHANGED_ANCHORS**: issueDelegatedGatewayContextAssertion:625–634 current-build/revision and destination admission unchanged (byte-identical); documentation still requires operator rebind on change, not on a successful same-revision refresh. No stale live credentials observed.
- `39:96:LEASE` — **REOPENED_STATIC_DELTA**: refreshApplicationComposition:1359–1399 still re-observes complete approved release and rejects a different revision; same lease consumer cut-off. governedVersion/governedSingletons now group UI-kit subpaths and require no remote fallback, and candidate validation compares the singleton against Shell. New observation-level shared prerequisite; deployment docs still say operator-only 24h refresh. No reported renewal failure or proof that all unrelated paths stop.

### [CORE-03 / #97](https://github.com/TechsioCZ/ontos-analysis/issues/97)

**RETAINED_STATIC_WITH_DEPLOYMENT_QUALIFICATION** — Eight-entry generated host and fail-fast supervisor both byte-identical; separate scoped layers do not isolate errors that escape an owner loop. Poller handles typed tick failures and repeats; runtime now preserves OutboxWorkerDescriptorError detail, not independent supervision. Generated Zerops YAML defines eight dedicated setups as well as a shared host (selected mode is a deployment decision); three-owner host description in DEPLOYMENT.md:351 is narrower than current host source and is not deployment evidence. Zerops pnpm bump and generator Map population rewrite do not select actual topology.

Kotvy na novém pinu: [outbox-worker-host.generated.mts:12](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/scripts/outbox-worker-host.generated.mts#L12), [outbox-worker-host.generated.mts:19](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/scripts/outbox-worker-host.generated.mts#L19), [process.ts:213](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/packages/core-runtime/src/outbox/process.ts#L213), [process.ts:276](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/packages/core-runtime/src/outbox/process.ts#L276), [process.ts:311](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/packages/core-runtime/src/outbox/process.ts#L311), [process.ts:326](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/packages/core-runtime/src/outbox/process.ts#L326).

Důkaz na novém pinu: `host`, `poll`, `host-db`.

- `CD-39-CORE-03-001` — **RETAINED_UNCHANGED_SUPERVISOR**: runOutboxWorkerHost Effect.forEach (311–324) raced against shutdown (326) puts co-hosted loops in one failure domain if an error escapes. Dedicated topology is static counterevidence to generalizing it to every deployment; actual hosting/partial restart remains unknown. No SCC or production incident established.

### [CORE-04 / #98](https://github.com/TechsioCZ/ontos-analysis/issues/98)

**RETAINED_STATIC_COUNTEREVIDENCE** — Generic #98 drain only; imported Privacy producer witnesses not replayed. runApplicationCompositionMigration now tests schema initialization with === true; relevant authority SQL/helpers and ordering are unchanged apart from line movement. prepareApplicationCompositionDrain closes durable admission and waits exact-revision tracked work while active, checks legacy quiescence, enters draining, then waits broader Outbox work. Seal and incompatible DDL are later. Native DB lock timing, legacy inventory and rollout not verified.

Kotvy na novém pinu: [application-composition-authority-publication.mts:304](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/scripts/application-composition-authority-publication.mts#L304), [application-composition-authority-publication.mts:322](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/scripts/application-composition-authority-publication.mts#L322), [application-composition-authority-publication.mts:327](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/scripts/application-composition-authority-publication.mts#L327), [application-composition-authority-publication.mts:337](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/scripts/application-composition-authority-publication.mts#L337), [application-composition-authority-publication.mts:344](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/scripts/application-composition-authority-publication.mts#L344), [application-composition-authority-publication.mts:352](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/scripts/application-composition-authority-publication.mts#L352).

Důkaz na novém pinu: `seal-db-serial`.

- `39:98:1258-REBASELINE` — **RETAINED_STATIC_COUNTEREVIDENCE**: Current sequencing still weakens historical self-prerequisite hypothesis (#1258; #1325/#1511 history remains immutable); do not mark FIXED_VERIFIED. Legacy re-observation and transactional transition fences are explicit source conditions, not rollout evidence.

### [ARCH-02 / #42](https://github.com/TechsioCZ/ontos-analysis/issues/42)

**REOPENED_STATIC_DELTA** — Scope #42 structural seams/release only; consume owner receipts, no generic #96 duplication or #41 global graph rescan. CCC→Party executable public helper and Pricing owner-proof images have unchanged key source. Selective immutable release still retains exact unchanged receipts, but complete fresh/retained browser candidate now has explicit UI-kit version/no-fallback coupling to Shell. Deleted shared-design-tokens package and Shell/remote style entries; Shell Tailwind config rename is into an invalid lint fixture, not a retained production config. No private SQL/import regression or product-wide independence verdict inferred from these samples.

Kotvy na novém pinu: [customer-profile-ico-persistence.ts:8](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-customer-context/src/persistence/customer-profile-ico-persistence.ts#L8), [customer-profile-ico-persistence.ts:128](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-customer-context/src/persistence/customer-profile-ico-persistence.ts#L128), [organization-profile-ico.service.ts:79](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-customer-context/src/services/organization-profile-ico.service.ts#L79), [material-evidence.ts:116](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/packages/pricing-contracts/src/domain/material-evidence.ts#L116), [price-group-interpretation.ts:59](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/packages/pricing-contracts/src/domain/price-group-interpretation.ts#L59), [price-group-interpretation.ts:111](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/packages/pricing-contracts/src/domain/price-group-interpretation.ts#L111).

- `A42-01` — **RETAINED_UNCHANGED_ANCHORS**: CCC calls Party public identifier-contracts normalizeOfficialIdentifier for non-END work; byte-identical implementation/use anchors. Pure/public semantic dependency, not private import, foreign write, or proof of a cycle.
- `A42-02` — **RETAINED_UNVERIFIED_UNCHANGED_ANCHORS**: PricingDiscountSubjectEvidenceSchema and PriceGroupAssignmentResolutionRequestSchema still carry structural images; owner remains CCC, no mismatched accepted version shown.
- `A42-03` — **REOPENED_STATIC_DELTA**: makeImmutableApplicationReleasePublicationCandidate still consumes exact fresh/retained receipts and checks the full candidate later. New governedVersion is relevant to supported skew: a changed Shell kit must remain compatible with retained browser manifests. This is candidate admission coupling, not blanket redeploy or stop of existing active workers/routes. Consume #96 fixture observation result; independently assess receipt compatibility/release behavior only.

### [CAT-03 / #69](https://github.com/TechsioCZ/ontos-analysis/issues/69)

**REOPENED_STATIC_DELTA** — Exact Catalog changeVariant material revalidation branch, not all Catalog lifecycle. Catalog delegates to immutable Composition-approved Cart V1 read; readPopulation assembles root/head/entry within one MVCC statement and has no Catalog call on this returned witness. Extracted Catalog verifyCartPopulation and bounded shared WebCrypto SHA-256 now used on both sides; this continues to bind one observed generation and its material, not a cross-owner fence. Catalog local Product→Variant lock order remains; generation interleaving still unproven. #41 can consume edge fact without replay.

Kotvy na novém pinu: [change-variant.action.ts:96](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/catalog/src/actions/change-variant.action.ts#L96), [change-variant.action.ts:107](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/catalog/src/actions/change-variant.action.ts#L107), [catalog-open-selection-impact.ts:32](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/catalog/src/persistence/catalog-open-selection-impact.ts#L32), [cart-open-selection-population.ts:34](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/catalog/api/cart-open-selection-population.ts#L34), [cart-open-selection-population.ts:48](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/catalog/api/cart-open-selection-population.ts#L48), [cart-open-selection-population.ts:113](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/catalog/api/cart-open-selection-population.ts#L113).

- `39:69:POPULATION-READ-NONCYCLE` — **RECHECKED_RETAINED_STATIC_COUNTEREVIDENCE**: Inline digest/token validation moved to verifyCartPopulation:34–65; Cart hash helper replaced with bounded sha256Bytes. No new Cart→Catalog return within openSelectionPopulationRead → readPopulation; separate Cart stage dependencies are not refuted. NOT_REPRODUCED remains from static exact witness only.
- `39:69:GENERATION-INTERLEAVING` — **REOPENED_UNVERIFIED**: Both implementations changed hash service, not generation/locking protocol. readPopulation returns observed generation until the statement ends; VariantPersistence.change later guards local expected revision. Reopen test confidence, not severity; no stale material commit demonstrated or closed lock path proved.

### [ID-05 / #99](https://github.com/TechsioCZ/ontos-analysis/issues/99)

**RETAINED_STATIC_CONTRACT_MISMATCH** — Bounded static e204e628 check against the 1,813-path delta. RECONCILIATION_REQUIRED_OWNERS (profile-contracts.ts:306) has 10; reconcile-party-merge worker initialOwnerOutcomes at :177 and submission at :276 use that catalog. Active tracked forward SQL still uses 11. No migration replay or database claim. #14 owns candidate matching/review; #45 T04 is inherited coverage within #99, not evidence of native alias resolution or no grant union.

Kotvy na novém pinu: [profile-contracts.ts:306](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-customer-context/shared/domain/profile-contracts.ts#L306), [reconcile-party-merge.worker.ts:177](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-customer-context/src/workers/reconcile-party-merge.worker.ts#L177), [reconcile-party-merge.worker.ts:276](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-customer-context/src/workers/reconcile-party-merge.worker.ts#L276), [profile-persistence.ts:622](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-customer-context/src/persistence/profile-persistence.ts#L622), [migration.sql:323](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-customer-context/drizzle/20260909112229_profile-routines/migration.sql#L323), [migration.sql:511](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-customer-context/drizzle/20260909112229_profile-routines/migration.sql#L511).

Důkaz na novém pinu: `ccc-catalog-readonly`.

- `I99-01` — **CONFIRMED_PERSISTING_IN_MIGRATED_POSTGRES**: observe_party_merge_reconciliation rejects a 10-element initial array (:323) and its old allowlist includes CURRENCY_PREFERENCE (:328); open_profile_reconciliation seeds 11 (:511); resolve_profile_reconciliation requires 11 submitted, distinct, durable bound and stored outcomes (:798–824). record_profile_reconciliation_owner_outcome still names the retired owner (:655); it is not a way to satisfy the 11 because retirement narrows the receipt constraint to 10 (:38). Historical 20260909134514 :694–709 dynamically reinstalls the observer and recorder via pg_get_functiondef without editing their bodies. The 20260910095127 retirement refuses existing CURRENCY settings or append-only CURRENCY_PREFERENCE receipts, drops the old verifier and table, and does not rewrite these four routines or show migration of open-case JSON. Exact routine references in tracked CCC migrations show no later replacement of these bodies. Added 20261127210000 read_source_profile_subject and 20261128063000 apply_customer_group_membership_source are not replacements. No retained closure on a live catalog asserted. Čistá migrace na e204e628 a read-only katalog potvrdily guard 11 a neslučitelné CHECK; žádná end-to-end operace nebyla spuštěna.
- `I99-02` — **RETAINED_UNVERIFIED**: reconcile_profile_reconciliation_owner still checks ARCHIVED losers in PROFILE_LIFECYCLE and losing bindings in RETAIL_PORTAL_BINDING; resolve_profile_reconciliation requires READY_TO_COMPLETE and receipts before its archive. No independently permissible case-local precursor established for two active profiles; already archived losers are counterevidence to a universal cycle. 10/11 separately blocks interpretation of a complete runtime chain.
- `I99-03` — **RETAINED_UNCHANGED_STATIC**: APPROVAL and CONNECTOR_CORRELATION still dispatch to externalOwnerVerifier.verify; pinned default API layers still install ProfileReconciliationOwnerVerifierUnavailableLive. Required unseen receipts are unavailable, not authority-proven NOT_APPLICABLE; custom compositions and terminal receipts are not covered.

### [CRT-02 / #102](https://github.com/TechsioCZ/ontos-analysis/issues/102)

**RETAINED_STATIC_WITH_CHANGED_LOCAL_DEPENDENCY** — Default RepeatCart still has an unavailable owner, not a history↔Cart cycle. Invite creation and claim remain separate stages. Portal enrollment claim now injects CommerceAuthSha256 rather than generic Crypto for redemption; reopen only that local composition dependency, not the established source-stage relationship. #63 delivery, #33 common send and #37 public Guest are receipt-only.

Kotvy na novém pinu: [commerce-customer-context-production-layers.ts:63](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-customer-context/api/commerce-customer-context-production-layers.ts#L63), [commerce-customer-context-production-layers.ts:72](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-customer-context/api/commerce-customer-context-production-layers.ts#L72), [history-action-support.ts:175](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-customer-context/src/actions/history-action-support.ts#L175), [history-action-support.ts:211](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-customer-context/src/actions/history-action-support.ts#L211), [history-action-support.ts:232](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-customer-context/src/actions/history-action-support.ts#L232), [create-counterparty-access-invitation.action.ts:111](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-customer-context/src/actions/create-counterparty-access-invitation.action.ts#L111).

- `C102-01` — **RETAINED_UNCHANGED_STATIC**: unavailableRepeatCartOwnerLive remains the default in the CCC production History layer. HistoryActionContext type narrowing moved the handler lines but createRepeatCart still follows intent read and only then calls the Cart owner. Not evidence of every deployment or circular recursion.
- `C102-02` — **RETAINED_STATIC_NON_CYCLE**: createCounterpartyAccessInvitationAction still starts from the grantor, separately from the claimant’s later governed claim. claimInvitationEffect retains an existing proof redemption stage. New digest dependency only changes its local implementation seam, so deployed layer availability remains outside the retained non-cycle conclusion.

### [CRT-01 / #68](https://github.com/TechsioCZ/ontos-analysis/issues/68)

**REOPENED_DELTA_WITH_RETAINED_FINDINGS** — Mixed manifest link and staging remain. Reopened local close/hash/record material step: FinalizeCartCandidate now calls closeAndRecordFinalCartCandidate (:358 → :88); the helper still uses a single scoped transaction, but uses SecureRandom and WebCrypto with a five-second bounded SHA-256 before insert. Lock ordering is not proved by the added outage fixture. #19 policy/material change/ACK and #102 repeat/Guest are receipt-only.

Kotvy na novém pinu: [package.json:45](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-cart/package.json#L45), [package.json:288](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-customer-context/package.json#L288), [package.json:293](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-customer-context/package.json#L293), [preapproval-cart-observation.service.ts:32](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-cart/src/services/preapproval-cart-observation.service.ts#L32), [purchase-proposal-basis.service.ts:329](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-customer-context/src/services/purchase-proposal-basis.service.ts#L329), [final-cart-candidate.service.ts:88](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-cart/src/services/final-cart-candidate.service.ts#L88).

- `39:68:DIRECT-MIXED-PACKAGE-CYCLE` — **RETAINED_UNCHANGED_STATIC**: Cart production→CCC implementation and CCC dev→Cart are unchanged; CCC production uses contract packages. Same induced direct mixed projection, not a direct production-only SCC or a global maximal SCC.
- `39:68:STAGED-RECIPROCITY` — **RETAINED_STATIC_STAGE_REOPENED_SETTLEMENT**: CCC basis observeCart still reads buyer-owned open Cart before approval; final Cart still consumes already-approved identity, then validates Catalog quantity. Extracted closeAndRecordFinalCartCandidate consequently does not turn the preapproval Read into a recursive final-candidate dependency. New scoped material/hash settlement needs its own verification.
- `39:68:CART-LOCK-IO` — **RETAINED_UNVERIFIED**: Cart for(update) is still before loadApproved and prepareQuantity. Digest is also after close inside the caller transaction. New local outage witness checks issued SQL and rollback control, not real locks, contention length or reverse acquisition.

### [ORD-01 / #91](https://github.com/TechsioCZ/ontos-analysis/issues/91)

**RETAINED_STATIC_STAGES_WITH_PROVIDER_DELTA** — Order Bundle/Attempt → proof → commit is retained for the sampled branches; changed OrderFinalizationWorkerLive and production owner clients substitute SecureRandom for earlier Crypto. This moves host-service dependency anchors, not proof-stage ownership. #19 approval policy/consumption, #68 final Cart candidate, #83 message and #76 payment setup remain separate receipts.

Kotvy na novém pinu: [order-finalization-worker.service.ts:119](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-order/src/services/order-finalization-worker.service.ts#L119), [order-finalization-worker.service.ts:275](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-order/src/services/order-finalization-worker.service.ts#L275), [order-finalization-worker.service.ts:285](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-order/src/services/order-finalization-worker.service.ts#L285), [order-finalization-owner-gateways.ts:109](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/pricing/src/integrations/order-finalization-owner-gateways.ts#L109), [order-finalization-owner-gateways.ts:113](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/pricing/src/integrations/order-finalization-owner-gateways.ts#L113), [prepared-order-pricing-binding.read.ts:34](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-order/src/api/prepared-order-pricing-binding.read.ts#L34).

- `39:91:STAGED-RECIPROCITY` — **RETAINED_UNCHANGED_STATIC**: Proof worker still issues Pricing against a prepared Attempt; Pricing verifyPermanentBinding calls Prepared Order Pricing Read, not an Order commit or a proof that issuance is creating. SecureRandom provider migration is not native retest evidence.
- `39:91:ATTEMPT-LOCK-IO` — **RETAINED_UNVERIFIED**: OrderCommitment.loadForBuyer still has for(update) when requested; commit verifies existing exact owner evidence while holding the Attempt lock. Prepared Pricing verification remains a distinct read. No reverse lock wait or native contention was established.
- `39:91:DOWNSTREAM-PROOF-BOUNDARY` — **RETAINED_DEFERRED**: The sampled worker proof dispatch did not add Inventory or Payment acceptance. Payment Attempt evidence contract is not proof of enabled acceptance. No PARK state was activated.

### [MKT-02 / #94](https://github.com/TechsioCZ/ontos-analysis/issues/94)

**RETAINED_STATIC_STAGES** — Market retirement still checks exact reserved affected-use evidence before local commit and preserves settlement debt. MarketRetirementImpactAuthority changed to SecureRandom and refactored its exact-status comparison. The post-attempt pending constructor was simplified without changing settlement semantics. Deleted Market UI stylesheet/tailwind config are not historical retirement-chain anchors.

Kotvy na novém pinu: [retire-market.action.ts:143](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-market-catalog/src/actions/retire-market.action.ts#L143), [retire-market.action.ts:205](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-market-catalog/src/actions/retire-market.action.ts#L205), [retire-market.action.ts:294](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-market-catalog/src/actions/retire-market.action.ts#L294), [market-retirement-impact.ts:142](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-market-catalog/src/integrations/market-retirement-impact.ts#L142), [market-retirement-impact.ts:370](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-market-catalog/src/integrations/market-retirement-impact.ts#L370), [market-retirement-post-attempt.ts:95](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-market-catalog/src/services/market-retirement-post-attempt.ts#L95).

- `M94-01` — **RETAINED_STATIC_NON_CYCLE**: Retire action and affected-use authority still distinguish accepted proposal from durable owner reservation and match exact terminal settlement. finalizeCommitted still uses original owner evidence after local commit; missing evidence remains pending. The CCC scoped advisory gate is unchanged. No cleanup→RETIRED prerequisite found in these witnesses; full native cleanup reachability across owners remains unproven.

### [PAY-01 / #100](https://github.com/TechsioCZ/ontos-analysis/issues/100)

**RETAINED_UNVERIFIED_SETTLEMENT** — No behavioral retirement change at the sampled Catalog/CCC seam. Retire Action still attempts an owner release on abort and can hide release failure; CCC DDL continues to distinguish new/extended references from bounded shortening. The changed persistence helper only reformats retailDefinitionRequests and does not change settlement.

Kotvy na novém pinu: [create-payment-term.action.ts:46](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/payment-term-catalog/src/actions/create-payment-term.action.ts#L46), [change-customer-payment-terms.action.ts:270](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-customer-context/src/actions/change-customer-payment-terms.action.ts#L270), [retire-payment-term.action.ts:223](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/payment-term-catalog/src/actions/retire-payment-term.action.ts#L223), [retire-payment-term.action.ts:285](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/payment-term-catalog/src/actions/retire-payment-term.action.ts#L285), [retire-payment-term.action.ts:297](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/payment-term-catalog/src/actions/retire-payment-term.action.ts#L297), [retire-payment-term.action.ts:314](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/payment-term-catalog/src/actions/retire-payment-term.action.ts#L314).

- `P100-01` — **RETAINED_UNVERIFIED**: handleRetirePaymentTerm releaseReservation uses Effect.ignore; an aborted caller result does not prove the CCC reservation was released. Reservation SQL still provides scoped idempotent operations and bounded shortening. No proven circular wait, integrated recovery path or live debt.

### [CTRL-01 / #40](https://github.com/TechsioCZ/ontos-analysis/issues/40)

**ZMĚNĚNO** — Společný pin potvrzen jako remote main při vstupu. Aktuální task-index je shodný s publikovanou větví. Toolchain Node 26.13.1 / pnpm 12.21.0; čistá migrace PostgreSQL doběhla.

Kotvy na novém pinu: [.mise.toml:3](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/.mise.toml#L3).

### [ARCH-01 / #41](https://github.com/TechsioCZ/ontos-analysis/issues/41)

**PŘETRVÁVÁ · hrany změněny** — 207 produkčních + 19 vývojových hran, 41 manifestů. Stejné SCC 8 a 12, vývojový graf samostatně bez SCC. Nejde o runtime graf; úplný import/SQL/activation graf znovu nepočítán.

Kotvy na novém pinu: [package.json:1](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/privacy/package.json#L1).

- `A41-01` — **CONFIRMED_PERSISTING**: Stejná osmičlenná produkční SCC; 215 → 207 hran.
- `A41-02` — **CONFIRMED_PERSISTING**: Stejná dvanáctičlenná SCC v prod+dev; 234 → 226 hran.
- `A41-03` — **CHANGED_REVALIDATED**: Extract verifyCartPopulation; delegace Cart V1 až uvnitř operace. #69 kanonický detail, žádný důkaz runtime návratové hrany.
- `A41-04` — **CONFIRMED_PERSISTING**: Výchozí nedostupné CCC porty zachovány; #66 detail.

### [ASR-01 / #60](https://github.com/TechsioCZ/ontos-analysis/issues/60)

**PŘETRVÁVÁ** — Změněný decision-set-reader vrací dekódovanou úplnou množinu přímo; nevznikla zpětná hrana z vytvoření bindingu do vyhodnocení členství. Prošel úzký test nedostupných owner portů.

Kotvy na novém pinu: [decision-set-reader.ts:566](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/assortment/src/services/decision-set-reader.ts#L566).

Důkaz na novém pinu: `assoc`.

- `A60-01` — **CONFIRMED_PERSISTING**: Úprava přímého návratu dekódované množiny nemění stage boundary.

### [MKT-01 / #64](https://github.com/TechsioCZ/ontos-analysis/issues/64)

**PŘETRVÁVÁ** — Market nadále čte scope restrikce, nikoli Bootstrap Resolution; změněná persistence stále poskytuje lokální readRestrictionProfile. Test jednoho kompletního přesného setu prošel.

Kotvy na novém pinu: [profile-persistence.ts:2476](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-customer-context/src/persistence/profile-persistence.ts#L2476), [eligible-market-tuples.read.ts:107](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-market-catalog/src/api/eligible-market-tuples.read.ts#L107).

Důkaz na novém pinu: `market`.

- `M64-01` — **CONFIRMED_PERSISTING**: Scope restrikce nejsou znovuvstup do bootstrapu.

### [PRC-02 / #66](https://github.com/TechsioCZ/ontos-analysis/issues/66)

**PŘETRVÁVÁ · integrace změněna** — CCC dál poskytuje výchozí nedostupný port pro purchasing context i pro owner authority; typ Crypto se změnil na SecureRandom, nikoli na nového poskytovatele. Structurální obraz CCC kontraktu nebyl v kontrolovaných codec souborech změněn. Test authority prošel.

Kotvy na novém pinu: [commerce-customer-context-production-layers.ts:58](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-customer-context/api/commerce-customer-context-production-layers.ts#L58), [commerce-customer-context-production-layers.ts:72](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/commerce-customer-context/api/commerce-customer-context-production-layers.ts#L72).

Důkaz na novém pinu: `price-port`.

- `39:66:CCC-PORTS` — **CONFIRMED_PERSISTING**: Výchozí nedostupné porty, ne cyklus. Test authority prošel.
- `39:66:OWNER-CODEC-PARITY` — **UNCHANGED_UNVERIFIED**: Konkrétní codec soubory jsou byte-shodné, změny závislostí nejsou dokladem parity.

### [AVL-01 / #71](https://github.com/TechsioCZ/ontos-analysis/issues/71)

**ČÁSTEČNĚ NEDOTČENO** — Definice a zveřejnění Availability Read i výchozí Inventory context port beze změny. Inventory Action a create service se změnily; test položek rezervace prošel v izolované fixture, neověřuje živé propojení veřejného Read ani replay.

Kotvy na novém pinu: [index.ts:69](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/availability/api/index.ts#L69), [inventory-reservation-commerce-context.ts:26](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/inventory/src/services/inventory-reservation-commerce-context.ts#L26).

Důkaz na novém pinu: `reserve`.

- `39:71:UNPUBLISHED-READ` — **UNCHANGED_STATIC**: Definice a production mounting beze změny; starý důkaz ponechán.
- `39:71:RESERVATION-CONTEXT` — **CHANGED_PARTIAL**: Změny Action/create; default context stále typed unavailable. Test rozdělené rezervace nepokrývá live provider.

### [PRM-01 / #101](https://github.com/TechsioCZ/ontos-analysis/issues/101)

**PŘETRVÁVÁ · alokace upravena** — Promotion replay adapter a absence fence beze změny. Změna monetary.service.ts se týká formátování alokace; beze změny selection.service.ts a Tax kontraktu pro hranici Shipping. Cílený test pořadí efektů prošel; plná payable cesta neověřena.

Kotvy na novém pinu: [monetary.service.ts:273](https://github.com/TechsioCZ/ontos/blob/e204e62807a2485f962dc83b3a79d1ef7b24a288/app/verticals/promotion/src/services/monetary.service.ts#L273).

Důkaz na novém pinu: `promo-stage`.

- `39:101:PROMOTION-REPLAY` — **UNCHANGED_STATIC**: Obě rozhodující kotvy byte-shodné, nepřipsán nový test replay.
- `39:101:SHIPPING-BASIS` — **CHANGED_PARTIAL**: Formátování částky upraveno; stage selection a Tax kontrakt zůstaly. Test pairing nepokrývá plnou payable cestu.

### [CTRL-02 / #103](https://github.com/TechsioCZ/ontos-analysis/issues/103)

**ZMĚNĚNO** — Delta mapuje všech 20 lokálních tasks a historické findings; žádné přebírání 11 externích úloh. Aktuální peer evidence nedoložena, PENDING_EXTERNAL, bez hard wait.

## Spuštěné testy a zbývající mezery

9 cílených selektorů má platný PASS (7 unit/contract, 2 PostgreSQL integration). První pokus o seal se překryl s host fixture na stejné DB; nezapočítán. Tatáž aserce sériově prošla. První bootstrap před připraveností PostgreSQL nedoběhl, po `pg_isready` plná migrace prošla. Čtení CCC katalogu je samostatný důkaz, nikoli desátý test.

Přesné příkazy, verze, logy a hashe: [tests.json](runs/root39-delta-e204e628/tests.json). Plné E2E, SpiceDB, demo, peer receipts a nepokryté případy zůstávají mimo provedené ověření. Žádný zápis do Ontosu ani na GitHub.
