<!-- ontos-circular-dependencies:2026-11:CORE-02 -->

# CORE-02 — Composition, activation, operation requirements, Shell/BFF routing

Textový parent: [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39) · P0 (priorita analýzy) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/PROCESS.md) · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/features/CORE-02.md)

**WORKING / OUTPUT:** `TechsioCZ/ontos-analysis`, `audit/2026-11-circular-dependencies`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, actual remote main pinned CTRL-01; přípravný `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Produktové app/... a docs/... jsou v SOURCE, ne cwd. Žádné Ontos write ani GitHub mutace. Output `ontos-analysis-output-2026-11-circular-dependencies/runs/<run_id>/tasks/CORE-02/`. Demo agenti nemají k dispozici: REPORTED_UNVERIFIED / NOT_RUN / OUT_OF_SCOPE, required_for_dev_closure=false; provedené ani neprovedené demo testy nejsou blockerem uzavření implementovaných Ontos issues. Povinná Ontos acceptance zůstává. NOT_STARTED; cases NOT_RUN.

## Cíl a kvalifikace
Accepted #1287 operation-specific gates; intrinsic dependency DAG samostatný. Hledat blanket activation a false absence. Rozliš STATIC_OBSERVED, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED, EXECUTED_EVIDENCE. Hard prerequisite CTRL-01 baseline; handoffs nejsou wait gates.

## Ownership
Core Composition/Auth; Shell/BFF transport; jednotliví module owners. Každý leaf uvádí canonical/policy/storage owner, facts/lifecycle, public contract/version, consumer, actor/scope/currentness/completeness, failure/revocation, independent release boundary. Žádné foreign private imports/SQL/writes, shared business transaction, second authority ani business engine v Core/Shell/BFF/Symmy. Breach bez SCC je samostatný finding. Zachovat security a business invariants.

## Source navigace a authority
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/core-runtime/src/modules/application-composition.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/core-runtime/src/modules/module-dependency-contracts.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/core-runtime/src/modules/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/*/vertical.manifest.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/topology/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/apps/shell-super-app/`
Lokátory ověřit na pinned SHA; ne všechny jsou potvrzené soubory. Related: [ontos#92](https://github.com/TechsioCZ/ontos/issues/92), [ontos#368](https://github.com/TechsioCZ/ontos/issues/368), [ontos#374](https://github.com/TechsioCZ/ontos/issues/374), [ontos#1094](https://github.com/TechsioCZ/ontos/issues/1094), [ontos#1283](https://github.com/TechsioCZ/ontos/issues/1283), [ontos#1287](https://github.com/TechsioCZ/ontos/issues/1287), [ontos#1289](https://github.com/TechsioCZ/ontos/issues/1289), [ontos#1292](https://github.com/TechsioCZ/ontos/issues/1292), [ontos#1297](https://github.com/TechsioCZ/ontos/issues/1297). Live status, accepted docs/ADRs; PARK/LATER jen boundary.

## Nejnižší auditní úkoly
- [ ] **CORE-02-T01** — Trace actual manifest requirements intrinsic/operation conditional, derived dependencies, requiredCoreCapabilities, providesRequiredOperationContracts a tenantModuleIntrinsicDependencyClosure. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CORE-02-T02** — Prověřit application composition publication/validation a source selection: deklarovaný DAG vs observed runtime call graph; missing/incompatible intrinsic reject před activation. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CORE-02-T03** — Zmapovat entrypoint admission v Core a Shell gateway/receiving; versioned public operation contract, audience, scope, actor, revision, permission a required dependency branch. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CORE-02-T04** — Najít unconditional eager Effect Layer, endpoint list/read/search/report/nav readiness, která přitáhne unrelated owner; samotný manifest dependency není dost. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CORE-02-T05** — Prověřit tenant module state vs deployment presence, suspended/unavailable/absent, affected closure a state cascade; absence z authoritative composition není zánik historie. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CORE-02-T06** — Trace own module startup, minimal Composition, provider outage a healthy independent branch; compare actual route fallback and typed errors. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CORE-02-T07** — Navrhnout required-per-operation declaration, public contract package split, late acquisition pokud správný scope, test coverage a rollout; žádné blanket gate disable. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CORE-02-T08** — Reconcile #1094/#1283/#1287/#1289/#1292/#1297, source/status/PR delta; nevytvářet duplicate product scope. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.

## Acceptance (návrh; NOT_RUN)
**CORE-02-C01**
- Given Intrinsic A→B→A
- When candidate publish
- Then reject cycle.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CORE-02-C02**
- Given Reciproční odlišné operation reads
- When composition validation
- Then neinventuje intrinsic cycle.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CORE-02-C03**
- Given B absent z authoritative composition
- When A independent read
- Then funguje dle accepted branch.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CORE-02-C04**
- Given B installed but suspended
- When A B-dependent operation
- Then typed unavailable; ne absence.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CORE-02-C05**
- Given B outage
- When A route/list vs B-specific read
- Then nezávislá cesta dostupná bez persisted state cascade.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CORE-02-C06**
- Given Contract version incompatible
- When dependent invocation
- Then reject before side effects.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CORE-02-C07**
- Given Foreign assertion/tenant
- When gateway
- Then deny, no data leakage.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

## Výstup a analytická DoD
assignment.json; leaf-results.json (všechna T IDs); edges.json (kind, direction, exact condition, owner public/private, evidence, reachability); findings.json (closed path či non-cycle, root cause, impacted operations, severity, accepted/current, counterevidence, duplicates); owner-boundaries.json; acceptance.json + evidence/logs; proposed-fix.md (konkrétní owner file/symbol/API/schema, compatibility, migration/backfill, recovery/rollout, assertions, alternatives/HITL); result.json + review.json. Návrh není schválená implementace. Existující testy pouze v izolované disposable kopii. PASS jen za skutečný důkaz v odpovídající hranici, BLOCKED/NOT_RUN jinak. SEALED nebo přesný BLOCKED s resume trigger; žádné produktové closure ani nativní relations.

## Cross-audit scope routing — 2026-11-26 (závazné)
Tento issue je jediný vykonavatel níže uvedených převzatých požadavků z #38. Větev `audit/2026-11-circular-dependencies`. Původní #38 IDs jsou traceability/coverage requirements **uvnitř existujících** CORE-02-T01/T02/T03/T05/T06/T07; CORE-02-C01–C07; #98 for drain and #42 release seams; nejsou další runnable work items. Přiřaď každý ID k jednomu existujícímu leaf/case, rozšiř jen chybějící assertion. Jeden společný native průchod/trace pro identické assertion a fingerprint, nikoli dva testy/návrhy. Když se skutečný test nedá vykonat, zapiš NOT_RUN/BLOCKED; žádný fake PASS. #12 vlastní obecnou policy/Privacy/permission/actor attribution/tenant governance; #38 pouze unikátní template/consumer delty. Přečti [cross-audit-routing.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/control/cross-audit-routing.json). Závazné i při samostatném issue assignmentu. Žádný product write, PARK/LATER activation ani demo gate.
- **Převzato z [#75](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/OPS-01.md) / `OPS-01-T01` (leaf)** — Trace topology/manifest registeredWorkloadCalls, module API key issuance/binding, exact release/build pins, Shell delegation, receiver access checks and caller credentials.
- **Převzato z [#75](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/OPS-01.md) / `OPS-01-T02` (leaf)** — Map manual operator steps, stage bootstrap omissions, local bindings=[]; inventory per deployment and required/optional call; never read secret values.
- **Převzato z [#75](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/OPS-01.md) / `OPS-01-T03` (leaf)** — Prověřit compositionRevision/buildMarker refresh, credential rotation, partial rollout, unavailable/malformed bindings and expiration; observe actual scope failure.
- **Převzato z [#75](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/OPS-01.md) / `OPS-01-T04` (leaf)** — Navrhnout safe preflight and owner-scoped automated reconciliation under explicit authorized intent; no broad credentials, no cross-owner secret exposure or fake human.
- **Převzato z [#75](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/OPS-01.md) / `OPS-01-T05` (leaf)** — Vyhodnotit deployment graph, selective upgrades, N/N-1 compatibility, readiness probes, isolated failure vs shared composition fence; identify genuine architectural constraints not remove blindly.
- **Převzato z [#75](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/OPS-01.md) / `OPS-01-T06` (leaf)** — Test supported local harness only: correct/incorrect audience, stale binding, missing optional integration, revoked key, unrelated healthy capability; no cloud action.
- **Převzato z [#75](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/OPS-01.md) / `OPS-01-E01` (case)** — OPS-01-E01 Given Valid exact release binding When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then owner call passes relevant receiver policy.
- **Převzato z [#75](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/OPS-01.md) / `OPS-01-E02` (case)** — OPS-01-E02 Given Stale/missing binding When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then typed failure, affected call only (or document actual global fence).
- **Převzato z [#75](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/OPS-01.md) / `OPS-01-E03` (case)** — OPS-01-E03 Given Key for module A cannot invoke B as B. When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then získat pravdivý výsledek podle uvedeného pravidla
- **Převzato z [#75](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/OPS-01.md) / `OPS-01-E04` (case)** — OPS-01-E04 Given Upgrade one owner When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then validated compatibility and required binding update; no secret leakage.

Scope: Module API credentials, release/build pins, gateway audience, composition activation/availability #96. Drain/accepted-work fence #98, release seams #42. No live/cloud deployment; #38 používá jejich setup receipts.. Výstup: cross-audit coverage map source_id → canonical leaf/case + evidence refs + disposition v result.json; review jen v tomto ownerovi.