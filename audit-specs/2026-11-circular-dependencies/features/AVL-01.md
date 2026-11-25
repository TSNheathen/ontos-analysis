<!-- ontos-circular-dependencies:2026-11:AVL-01 -->

# AVL-01 — Availability, Stock evidence, reservation a Delivery context

Textový parent: [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39) · P0 (priorita analýzy) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/PROCESS.md) · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/features/AVL-01.md)

**WORKING / OUTPUT:** `TechsioCZ/ontos-analysis`, `audit/2026-11-circular-dependencies`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, actual remote main pinned CTRL-01; přípravný `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Produktové app/... a docs/... jsou v SOURCE, ne cwd. Žádné Ontos write ani GitHub mutace. Output `ontos-analysis-output-2026-11-circular-dependencies/runs/<run_id>/tasks/AVL-01/`. Demo agenti nemají k dispozici: REPORTED_UNVERIFIED / NOT_RUN / OUT_OF_SCOPE, required_for_dev_closure=false; provedené ani neprovedené demo testy nejsou blockerem uzavření implementovaných Ontos issues. Povinná Ontos acceptance zůstává. NOT_STARTED; cases NOT_RUN.

## Cíl a kvalifikace
Availability má předběžný a commitment handoff; exact Delivery Destination nesmí být kruhovým prerequisite. Rozliš STATIC_OBSERVED, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED, EXECUTED_EVIDENCE. Hard prerequisite CTRL-01 baseline; handoffs nejsou wait gates.

## Ownership
Availability, Inventory, CCC/Cart, Delivery downstream. Každý leaf uvádí canonical/policy/storage owner, facts/lifecycle, public contract/version, consumer, actor/scope/currentness/completeness, failure/revocation, independent release boundary. Žádné foreign private imports/SQL/writes, shared business transaction, second authority ani business engine v Core/Shell/BFF/Symmy. Breach bez SCC je samostatný finding. Zachovat security a business invariants.

## Source navigace a authority
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:docs/contexts/availability/CONTEXT.md`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:docs/contexts/inventory/CONTEXT.md`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/availability/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/inventory/shared/apis/current-stock-evidence-for-availability.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/inventory/shared/apis/current-relevant-stock-position-set.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/inventory/shared/domain/inventory-reservation-evidence-handoff.ts`
Lokátory ověřit na pinned SHA; ne všechny jsou potvrzené soubory. Related: [ontos#1038](https://github.com/TechsioCZ/ontos/issues/1038), [ontos#1286](https://github.com/TechsioCZ/ontos/issues/1286), [ontos#874](https://github.com/TechsioCZ/ontos/issues/874), [ontos#877](https://github.com/TechsioCZ/ontos/issues/877), [ontos#1094](https://github.com/TechsioCZ/ontos/issues/1094), [ontos#253](https://github.com/TechsioCZ/ontos/issues/253). Live status, accepted docs/ADRs; PARK/LATER jen boundary.

## Nejnižší auditní úkoly
- [ ] **AVL-01-T01** — Rozlišit Stock fact/position set, Catalog demand, Availability promise, Reservation/Commitment Protection a Delivery Offer; canonical owner každého. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **AVL-01-T02** — Trace current availability input, trusted subject/market/quantity a inventory current stock evidence; zkontrolovat required vs optional exact context. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **AVL-01-T03** — Trace new reservation intent a Inventory-qualified purchasing context, CCC/Cart provider vs future scope; #1286 owner-port není E2E. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **AVL-01-T04** — Prověřit pre-destination read vs delivery-specific suitability; availability nesmí čekat na finální address, pokud jí delivery selection teprve potřebuje. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **AVL-01-T05** — Trace reserve/protect/confirm/release, order attempt, stock movement and async receipts; hledat circular status prerequisites a lock/retry chains. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **AVL-01-T06** — Prověřit source inventory outage, zero stock, partial position set, backorder policy, expiry a concurrency; absence není unknown. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **AVL-01-T07** — Navrhnout owner-specific demand/evidence/read/commit boundaries a BDD, preserve stock authority/fences; neaktivovat Shipping/Order PARK. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.

## Acceptance (návrh; NOT_RUN)
**AVL-01-C01**
- Given Catalog selection bez Delivery Destination
- When preliminary Availability read
- Then vrací bounded result dle accepted contract.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**AVL-01-C02**
- Given Zero stock authoritative
- When availability
- Then known outcome ne unavailable.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**AVL-01-C03**
- Given Stock evidence partial
- When availability
- Then typed inability, ne zero.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**AVL-01-C04**
- Given Reservation request bez required context
- When commitment branch
- Then fail-closed, žádný stock write.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**AVL-01-C05**
- Given Valid new reservation
- When owner flow
- Then nevyžaduje final Order jako vlastní prerequisite, pokud scope dovoluje.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**AVL-01-C06**
- Given Expired confirmation
- When final acceptance
- Then reject/recover dle owner contract.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

## Výstup a analytická DoD
assignment.json; leaf-results.json (všechna T IDs); edges.json (kind, direction, exact condition, owner public/private, evidence, reachability); findings.json (closed path či non-cycle, root cause, impacted operations, severity, accepted/current, counterevidence, duplicates); owner-boundaries.json; acceptance.json + evidence/logs; proposed-fix.md (konkrétní owner file/symbol/API/schema, compatibility, migration/backfill, recovery/rollout, assertions, alternatives/HITL); result.json + review.json. Návrh není schválená implementace. Existující testy pouze v izolované disposable kopii. PASS jen za skutečný důkaz v odpovídající hranici, BLOCKED/NOT_RUN jinak. SEALED nebo přesný BLOCKED s resume trigger; žádné produktové closure ani nativní relations.
