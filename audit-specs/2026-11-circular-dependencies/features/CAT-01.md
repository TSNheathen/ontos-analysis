<!-- ontos-circular-dependencies:2026-11:CAT-01 -->

# CAT-01 — První Product a explicitní Variant bez readiness cyklu

Textový parent: [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39) · P0 (priorita analýzy) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/PROCESS.md) · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/features/CAT-01.md)

**WORKING / OUTPUT:** `TechsioCZ/ontos-analysis`, `audit/2026-11-circular-dependencies`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, actual remote main pinned CTRL-01; přípravný `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Produktové app/... a docs/... patří do SOURCE, nikoliv cwd. Žádné změny Ontos kódu, tests, config, issues, PR ani metadat. Output `ontos-analysis-output-2026-11-circular-dependencies/runs/<run_id>/tasks/CAT-01/`. Demo agenti nemají k dispozici: REPORTED_UNVERIFIED / NOT_RUN / OUT_OF_SCOPE; required_for_dev_closure=false. Provedené ani neprovedené demo testy nejsou blockerem uzavření implementovaných Ontos issues. Povinná Ontos acceptance zůstává. NOT_STARTED; cases NOT_RUN.

## Cíl a kvalifikace
Main create-product nevyžaduje purchase readiness; kontrolní protipříklad, nikoliv prokázaná vada. Rozliš STATIC_OBSERVED, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED a EXECUTED_EVIDENCE. Hard prerequisite: CTRL-01 baseline; ostatní handoffs nejsou wait gates.

## Ownership
Catalog, Symmy. Každý leaf uvádí canonical/policy/storage owner, fact/lifecycle, public contract/version, consumer, actor/scope/currentness/completeness, failure/revocation a independent release boundary. Žádné foreign private imports/SQL/writes, sdílená business transakce, druhý owner ani business engine v Core/Shell/BFF/Symmy. Breach bez SCC je samostatný finding. Zachovat security a business invariants.

## Source navigace a authority
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/catalog/src/actions/create-product.action.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/catalog/shared/actions/create-product.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/services/symmy-catalog-pricing-inventory-adapters.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/ops/symmy-route-enrollment.ts`
Lokátory jsou vstupy k ověření actual symbols/lines na pinned SHA, ne všechny ověřené soubory. Related: [ontos#1106](https://github.com/TechsioCZ/ontos/issues/1106), [ontos#1121](https://github.com/TechsioCZ/ontos/issues/1121), [ontos#1122](https://github.com/TechsioCZ/ontos/issues/1122), [ontos#1124](https://github.com/TechsioCZ/ontos/issues/1124), [ontos#1196](https://github.com/TechsioCZ/ontos/issues/1196), [ontos#1094](https://github.com/TechsioCZ/ontos/issues/1094). Live state/labels, accepted docs/ADRs a scoped supersession; PARK/LATER pouze boundary.

## Nejnižší auditní úkoly
- [ ] **CAT-01-T01** — Exact create payload, stable product/variant refs, initial WIP; business required data vs readiness/publication. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CAT-01-T02** — Trace catalogPersistenceForScope, source correlation recovery, CreateProduct receipt; first CREATE bez existujícího source mapping. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CAT-01-T03** — Trace Symmy CatalogCreateProduct target-validation, route grant/request hash; scope-level create nesmí chtít grant na budoucí record. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CAT-01-T04** — Mapovat variant axes, explicit Variant, Unit/divisibility, type decision, localized facts, activation a každý owner prerequisite. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CAT-01-T05** — CREATE vs UPDATE/NEW_PRODUCT successor; hledat neoprávněnou Cart/Price/Stock prerequisite v CREATE. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CAT-01-T06** — Cold-start Catalog bez Cart/Pricing/Inventory, invalid/valid source, lost ACK; source and receipt assertions. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CAT-01-T07** — Navrhnout minimální owner fix při potvrzeném cyklu; zachovat identity/readiness/security; žádná deferred activation. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.

## Acceptance (návrh; NOT_RUN)
**CAT-01-C01**
- Given Prázdný Catalog, validní source
- When první SKU
- Then Product a explicit Variant bez cizí ceny/skladu.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

**CAT-01-C02**
- Given SKU není purchase-ready
- When create
- Then přípustný owner state bez tvrzení sellable.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

**CAT-01-C03**
- Given Cart offline
- When běžný create
- Then unrelated population neblokuje.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

**CAT-01-C04**
- Given Invalid successor
- When create
- Then typed rejection bez fake predecessor.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

**CAT-01-C05**
- Given Lost ACK
- When recovery
- Then původní refs.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

**CAT-01-C06**
- Given Další varianta stejného source
- When create/update
- Then bez duplicate Product/implicit replacement.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

## Výstup a analytická DoD
assignment.json; leaf-results.json (všechna T IDs); edges.json (graph kind, direction, exact condition, owner public/private, evidence, reachability); findings.json (closed path či non-cycle, root cause, impacted operations, severity, accepted/current, counterevidence, duplicates); owner-boundaries.json; acceptance.json + evidence/logs; proposed-fix.md (konkrétní owner file/symbol/API/schema, compatibility, migration/backfill, recovery/rollout, assertions, alternatives/HITL); result.json + review.json. Návrh není schválená implementace. Testy pouze existující v izolované disposable kopii. PASS pouze skutečný důkaz ve své hranici, BLOCKED/NOT_RUN jinak. SEALED nebo přesný BLOCKED s resume trigger; žádné produktové closure ani nativní issue relations.
