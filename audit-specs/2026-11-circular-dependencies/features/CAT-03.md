<!-- ontos-circular-dependencies:2026-11:CAT-03 -->

# CAT-03 — Catalog lifecycle, Variant/Package změny a otevřené Carts

Textový parent: [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39) · P1 (priorita analýzy) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/PROCESS.md) · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/features/CAT-03.md)

**WORKING / OUTPUT:** `TechsioCZ/ontos-analysis`, `audit/2026-11-circular-dependencies`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, actual remote main pinned CTRL-01; přípravný `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Produktové app/... a docs/... jsou v SOURCE, ne cwd. Žádné Ontos write ani GitHub mutace. Output `ontos-analysis-output-2026-11-circular-dependencies/runs/<run_id>/tasks/CAT-03/`. Demo agenti nemají k dispozici: REPORTED_UNVERIFIED / NOT_RUN / OUT_OF_SCOPE, required_for_dev_closure=false; provedené ani neprovedené demo testy nejsou blockerem uzavření implementovaných Ontos issues. Povinná Ontos acceptance zůstává. NOT_STARTED; cases NOT_RUN.

## Cíl a kvalifikace
Production bridge lazy load pro open selection population; ověřit skutečnou granularitu, ne rušit legitimate impact guard. Rozliš STATIC_OBSERVED, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED, EXECUTED_EVIDENCE. Hard prerequisite CTRL-01 baseline; handoffs nejsou wait gates.

## Ownership
Catalog; Cart vlastní prospective population. Každý leaf uvádí canonical/policy/storage owner, facts/lifecycle, public contract/version, consumer, actor/scope/currentness/completeness, failure/revocation, independent release boundary. Žádné foreign private imports/SQL/writes, shared business transaction, second authority ani business engine v Core/Shell/BFF/Symmy. Breach bez SCC je samostatný finding. Zachovat security a business invariants.

## Source navigace a authority
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/catalog/api/cart-open-selection-population.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/catalog/shared/domain/catalog-open-selection-population.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/catalog/src/actions/create-product.action.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/catalog/src/actions/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/commerce-cart-contracts/src/apis/open-selection-population.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-cart/`
Lokátory ověřit na pinned SHA; ne všechny jsou potvrzené soubory. Related: [ontos#1094](https://github.com/TechsioCZ/ontos/issues/1094), [ontos#1287](https://github.com/TechsioCZ/ontos/issues/1287), [ontos#1288](https://github.com/TechsioCZ/ontos/issues/1288), [ontos#1289](https://github.com/TechsioCZ/ontos/issues/1289), [ontos#253](https://github.com/TechsioCZ/ontos/issues/253). Live status, accepted docs/ADRs; PARK/LATER jen boundary.

## Nejnižší auditní úkoly
- [ ] **CAT-03-T01** — Zmapovat create, descriptive change, variant axis/unit/package/set semantic change, retirement a odlišné change classification. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CAT-03-T02** — Trace CartOpenSelectionPopulationService layer, loadActiveApplicationComposition, delegated gateway a actual invocation sites; lazy build není proof no runtime call. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CAT-03-T03** — Trace Cart open-selection-population owner read a schema complete/generation/digest; zjistit zda selection read znovu volá Catalog pro stejný lifecycle change. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CAT-03-T04** — Rozlišit zero existing carts s complete proof, authoritative absent owner vs outage vs uninitialized; žádný fabricated empty population. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CAT-03-T05** — Prověřit concurrent cart insertion/update proti catalog change, lock order, revalidation a accepted history; žádný silent rekey. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CAT-03-T06** — Test nezávislého create/descriptive edit během Cart outage a material change s open cart; zachovat tenant scope a exact actor auth. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CAT-03-T07** — Navrhnout narrow affected-use read a staged change/impact protocol, contract split versioning a rollout s konkrétními assertions. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.

## Acceptance (návrh; NOT_RUN)
**CAT-03-C01**
- Given Cart nedostupný
- When běžný Catalog create
- Then bez unrelated population dependency.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CAT-03-C02**
- Given Cart nedostupný
- When material change vyžadující proof
- Then typed block.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CAT-03-C03**
- Given Proven complete empty population
- When material change
- Then dle accepted owner pravidel neblokuje.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CAT-03-C04**
- Given Nový cart přibude mezi read/write
- When material change
- Then revalidate nebo conflict.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CAT-03-C05**
- Given Cart read vyžaduje stejný Catalog change
- When trace
- Then uzavřená wait path doložena nebo vyvrácena.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CAT-03-C06**
- Given Historical accepted selection
- When catalog change
- Then retained meaning bez přepisu.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

## Výstup a analytická DoD
assignment.json; leaf-results.json (všechna T IDs); edges.json (kind, direction, exact condition, owner public/private, evidence, reachability); findings.json (closed path či non-cycle, root cause, impacted operations, severity, accepted/current, counterevidence, duplicates); owner-boundaries.json; acceptance.json + evidence/logs; proposed-fix.md (konkrétní owner file/symbol/API/schema, compatibility, migration/backfill, recovery/rollout, assertions, alternatives/HITL); result.json + review.json. Návrh není schválená implementace. Existující testy pouze v izolované disposable kopii. PASS jen za skutečný důkaz v odpovídající hranici, BLOCKED/NOT_RUN jinak. SEALED nebo přesný BLOCKED s resume trigger; žádné produktové closure ani nativní relations.
