<!-- ontos-circular-dependencies:2026-11:CAT-02 -->

# CAT-02 — Produktový batch: varianty, kategorie, ceny, sklad a readiness pořadí

Textový parent: [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39) · P0 (priorita analýzy) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/PROCESS.md) · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/features/CAT-02.md)

**WORKING / OUTPUT:** `TechsioCZ/ontos-analysis`, `audit/2026-11-circular-dependencies`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, actual remote main pinned CTRL-01; přípravný `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Produktové app/... a docs/... patří do SOURCE, nikoliv cwd. Žádné změny Ontos kódu, tests, config, issues, PR ani metadat. Output `ontos-analysis-output-2026-11-circular-dependencies/runs/<run_id>/tasks/CAT-02/`. Demo agenti nemají k dispozici: REPORTED_UNVERIFIED / NOT_RUN / OUT_OF_SCOPE; required_for_dev_closure=false. Provedené ani neprovedené demo testy nejsou blockerem uzavření implementovaných Ontos issues. Povinná Ontos acceptance zůstává. NOT_STARTED; cases NOT_RUN.

## Cíl a kvalifikace
Analyzovat effect dependencies konkrétního jobu, ne pouze owner graph. Rozliš STATIC_OBSERVED, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED a EXECUTED_EVIDENCE. Hard prerequisite: CTRL-01 baseline; ostatní handoffs nejsou wait gates.

## Ownership
Catalog, Pricing, Inventory, Symmy. Každý leaf uvádí canonical/policy/storage owner, fact/lifecycle, public contract/version, consumer, actor/scope/currentness/completeness, failure/revocation a independent release boundary. Žádné foreign private imports/SQL/writes, sdílená business transakce, druhý owner ani business engine v Core/Shell/BFF/Symmy. Breach bez SCC je samostatný finding. Zachovat security a business invariants.

## Source navigace a authority
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/services/symmy-catalog-pricing-inventory-adapters.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/persistence/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/ops/symmy-route-enrollment.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/catalog/shared/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/inventory/shared/`
Lokátory jsou vstupy k ověření actual symbols/lines na pinned SHA, ne všechny ověřené soubory. Related: [ontos#1106](https://github.com/TechsioCZ/ontos/issues/1106), [ontos#1121](https://github.com/TechsioCZ/ontos/issues/1121), [ontos#1122](https://github.com/TechsioCZ/ontos/issues/1122), [ontos#1124](https://github.com/TechsioCZ/ontos/issues/1124), [ontos#1196](https://github.com/TechsioCZ/ontos/issues/1196), [ontos#1094](https://github.com/TechsioCZ/ontos/issues/1094). Live state/labels, accepted docs/ADRs a scoped supersession; PARK/LATER pouze boundary.

## Nejnižší auditní úkoly
- [ ] **CAT-02-T01** — Odvodit actual plan builder/route/payload, effect IDs, dependsOn, parent item, owner operation/version, initial resolved values. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CAT-02-T02** — Topologicky ověřit CREATE→variant→AXES/CONFIRM/NAME/ACTIVATE/UNIT/UNTYPED/category dle actual planu, ne vnucená univerzální posloupnost. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CAT-02-T03** — Trace requireCreatedProductParent/requireCreatedVariant/readinessReceipt/productDependentIntent/resolveProductDependency; child proof nesmí být parent admission prerequisite. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CAT-02-T04** — Trace category assignment, price/stock materialization; unrelated failure nezneplatní commitnutý Catalog effect. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CAT-02-T05** — Trace recovery validation persisted resolved effect, original intent hash a provider evidence; lost ACK bez nové identity/efektu. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CAT-02-T06** — Multi-item partial, out-of-order, duplicate source, missing category/unit, non-required price/stock a outage; přesné výsledky. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CAT-02-T07** — Navrhnout bounded DAG validation, per-effect prereqs a public handoff bez global transaction a business logic v Symmy. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.

## Acceptance (návrh; NOT_RUN)
**CAT-02-C01**
- Given První product+variant+price+stock batch
- When job
- Then child použije actual parent receipt v topological order.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

**CAT-02-C02**
- Given Price není v payloadu
- When Catalog batch
- Then Pricing není required pro branch.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

**CAT-02-C03**
- Given Invalid category
- When dependent effect
- Then Product commit retained.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

**CAT-02-C04**
- Given Stock timeout
- When recovery
- Then price/catalog retained, žádný global rollback.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

**CAT-02-C05**
- Given dependsOn uzavírá kruh
- When admission
- Then reject s exact path před effects.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

**CAT-02-C06**
- Given Parent receipt foreign job/tenant
- When dispatch
- Then reject bez cizího efektu.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

## Výstup a analytická DoD
assignment.json; leaf-results.json (všechna T IDs); edges.json (graph kind, direction, exact condition, owner public/private, evidence, reachability); findings.json (closed path či non-cycle, root cause, impacted operations, severity, accepted/current, counterevidence, duplicates); owner-boundaries.json; acceptance.json + evidence/logs; proposed-fix.md (konkrétní owner file/symbol/API/schema, compatibility, migration/backfill, recovery/rollout, assertions, alternatives/HITL); result.json + review.json. Návrh není schválená implementace. Testy pouze existující v izolované disposable kopii. PASS pouze skutečný důkaz ve své hranici, BLOCKED/NOT_RUN jinak. SEALED nebo přesný BLOCKED s resume trigger; žádné produktové closure ani nativní issue relations.
