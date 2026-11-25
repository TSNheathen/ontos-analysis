<!-- ontos-circular-dependencies:2026-11:INV-01 -->

# INV-01 — První Stock Item, binding a první import zásob

Textový parent: [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39) · P0 (priorita analýzy) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/PROCESS.md) · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/features/INV-01.md)

**WORKING / OUTPUT:** `TechsioCZ/ontos-analysis`, `audit/2026-11-circular-dependencies`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, actual remote main pinned CTRL-01; přípravný `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Produktové app/... a docs/... jsou v SOURCE, ne cwd. Žádné Ontos write ani GitHub mutace. Output `ontos-analysis-output-2026-11-circular-dependencies/runs/<run_id>/tasks/INV-01/`. Demo agenti nemají k dispozici: REPORTED_UNVERIFIED / NOT_RUN / OUT_OF_SCOPE, required_for_dev_closure=false; provedené ani neprovedené demo testy nejsou blockerem uzavření implementovaných Ontos issues. Povinná Ontos acceptance zůstává. NOT_STARTED; cases NOT_RUN.

## Cíl a kvalifikace
Source stock provisioning a import mohou mít oddělené vlastněné fáze; netvrdit, že stock vyžaduje finální purchase. Rozliš STATIC_OBSERVED, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED, EXECUTED_EVIDENCE. Hard prerequisite CTRL-01 baseline; handoffs nejsou wait gates.

## Ownership
Inventory, Catalog, Symmy. Každý leaf uvádí canonical/policy/storage owner, facts/lifecycle, public contract/version, consumer, actor/scope/currentness/completeness, failure/revocation, independent release boundary. Žádné foreign private imports/SQL/writes, shared business transaction, second authority ani business engine v Core/Shell/BFF/Symmy. Breach bez SCC je samostatný finding. Zachovat security a business invariants.

## Source navigace a authority
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/inventory/shared/domain/source-provisioning.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/inventory/shared/domain/inventory-source-assertion.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/inventory/shared/apis/source-stock-item-provisioning-receipt.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/services/symmy-catalog-pricing-inventory-adapters.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:docs/contexts/inventory/CONTEXT.md`
Lokátory ověřit na pinned SHA; ne všechny jsou potvrzené soubory. Related: [ontos#1038](https://github.com/TechsioCZ/ontos/issues/1038), [ontos#1144](https://github.com/TechsioCZ/ontos/issues/1144), [ontos#1286](https://github.com/TechsioCZ/ontos/issues/1286), [ontos#877](https://github.com/TechsioCZ/ontos/issues/877), [ontos#1094](https://github.com/TechsioCZ/ontos/issues/1094). Live status, accepted docs/ADRs; PARK/LATER jen boundary.

## Nejnižší auditní úkoly
- [ ] **INV-01-T01** — Mapovat StockItem, StockLocation, Position, Catalog-to-stock binding, source correlation a backend config; Inventory vlastní identity, Catalog selection oddělená. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **INV-01-T02** — Trace valid Product/Variant receipt→ProvisionSourceStockItem→actual position/binding receipt→ImportSourceAssertion; zda vstup vyžaduje finální stock evidence, kterou create teprve vytvoří. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **INV-01-T03** — Trace SourceProvisioning policy/expected version a location enrollment, tenant/SLE/source scope; žádný fake StockItem/position nebo implicit backend. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **INV-01-T04** — Prověřit že first stock ingestion nevyžaduje Cart/Order/Availability/Reservation context; jejich required proofs patří do konkrétních reservation operations. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **INV-01-T05** — Rozlišit no selected backend/unknown SKU/unsupported binding/zero stock/typed unavailable a legitimní first state. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **INV-01-T06** — Trace idempotency, duplicate/stale source revision, receipt recovery, out-of-order job effects a race provisioning; žádné dvojité stock movements. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **INV-01-T07** — Navrhnout explicitní owner stages, contract and migration/backfill, rollback bez mazání history, standalone provider outage cases. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.

## Acceptance (návrh; NOT_RUN)
**INV-01-C01**
- Given Product exists, žádný StockItem
- When provision valid source
- Then Inventory vytvoří binding/position identity bez reservation.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**INV-01-C02**
- Given Zero stock assertion
- When first stock import
- Then explicit zero není missing.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**INV-01-C03**
- Given Unknown SKU/invalid binding
- When stock import
- Then typed outcome bez invented stock.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**INV-01-C04**
- Given Stock provisioning ACK lost
- When replay
- Then stejné owner refs, žádný duplicate.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**INV-01-C05**
- Given CCC/Cart offline
- When standalone import
- Then funguje pokud accepted branch nepotřebuje purchasing facts.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**INV-01-C06**
- Given Foreign tenant source
- When import
- Then deny bez stock movement.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

## Výstup a analytická DoD
assignment.json; leaf-results.json (všechna T IDs); edges.json (kind, direction, exact condition, owner public/private, evidence, reachability); findings.json (closed path či non-cycle, root cause, impacted operations, severity, accepted/current, counterevidence, duplicates); owner-boundaries.json; acceptance.json + evidence/logs; proposed-fix.md (konkrétní owner file/symbol/API/schema, compatibility, migration/backfill, recovery/rollout, assertions, alternatives/HITL); result.json + review.json. Návrh není schválená implementace. Existující testy pouze v izolované disposable kopii. PASS jen za skutečný důkaz v odpovídající hranici, BLOCKED/NOT_RUN jinak. SEALED nebo přesný BLOCKED s resume trigger; žádné produktové closure ani nativní relations.
