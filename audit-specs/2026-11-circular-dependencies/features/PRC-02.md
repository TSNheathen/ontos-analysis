<!-- ontos-circular-dependencies:2026-11:PRC-02 -->

# PRC-02 — Currency Support, Price Group resolution a Pricing purchase context

Textový parent: [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39) · P0 (priorita analýzy) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/PROCESS.md) · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/features/PRC-02.md)

**WORKING / OUTPUT:** `TechsioCZ/ontos-analysis`, `audit/2026-11-circular-dependencies`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, actual remote main pinned CTRL-01; přípravný `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Produktové app/... a docs/... jsou v SOURCE, ne cwd. Žádné Ontos write ani GitHub mutace. Output `ontos-analysis-output-2026-11-circular-dependencies/runs/<run_id>/tasks/PRC-02/`. Demo agenti nemají k dispozici: REPORTED_UNVERIFIED / NOT_RUN / OUT_OF_SCOPE, required_for_dev_closure=false; provedené ani neprovedené demo testy nejsou blockerem uzavření implementovaných Ontos issues. Povinná Ontos acceptance zůstává. NOT_STARTED; cases NOT_RUN.

## Cíl a kvalifikace
Main CCC production wiring má explicit unavailable authority; chybějící provider není důkaz cyklu. Rozliš STATIC_OBSERVED, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED, EXECUTED_EVIDENCE. Hard prerequisite CTRL-01 baseline; handoffs nejsou wait gates.

## Ownership
Pricing, CCC, Catalog, Market; Cart pro vlastní prospective context. Každý leaf uvádí canonical/policy/storage owner, facts/lifecycle, public contract/version, consumer, actor/scope/currentness/completeness, failure/revocation, independent release boundary. Žádné foreign private imports/SQL/writes, shared business transaction, second authority ani business engine v Core/Shell/BFF/Symmy. Breach bez SCC je samostatný finding. Zachovat security a business invariants.

## Source navigace a authority
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/api/commerce-customer-context-production-layers.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/src/services/pricing-purchase-context-owner-authority.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/shared/domain/purchase-currency-context-port.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/pricing-contracts/src/domain/price-group-interpretation.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/pricing-contracts/src/domain/material-evidence.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/pricing/`
Lokátory ověřit na pinned SHA; ne všechny jsou potvrzené soubory. Related: [ontos#282](https://github.com/TechsioCZ/ontos/issues/282), [ontos#333](https://github.com/TechsioCZ/ontos/issues/333), [ontos#738](https://github.com/TechsioCZ/ontos/issues/738), [ontos#748](https://github.com/TechsioCZ/ontos/issues/748), [ontos#759](https://github.com/TechsioCZ/ontos/issues/759), [ontos#761](https://github.com/TechsioCZ/ontos/issues/761), [ontos#762](https://github.com/TechsioCZ/ontos/issues/762), [ontos#786](https://github.com/TechsioCZ/ontos/issues/786), [ontos#787](https://github.com/TechsioCZ/ontos/issues/787), [ontos#790](https://github.com/TechsioCZ/ontos/issues/790), [ontos#791](https://github.com/TechsioCZ/ontos/issues/791), [ontos#1287](https://github.com/TechsioCZ/ontos/issues/1287). Live status, accepted docs/ADRs; PARK/LATER jen boundary.

## Nejnižší auditní úkoly
- [ ] **PRC-02-T01** — Trace current-supported-currencies tenant-only request/result, auth/currentness/complete set proof; nesmí vyžadovat Cart, variant ani resolved currency. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRC-02-T02** — Trace Purchase Currency Resolution context/policy/default and support read; CCC unavailablePurchaseCurrencyPurchasingContextPortLive označit skutečný stav, nikoli fake. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRC-02-T03** — Trace exact Pricing context verification, pricingPurchaseContextOwnerAuthorityUnavailableLive a actual consumer; oddělit allowed operation scope od missing provider. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRC-02-T04** — Trace customer group assignment resolution a exact group catalog compatibility, complete NONE vs invalid/unavailable; nevyžadovat computed price pro group decision. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRC-02-T05** — Trace Catalog selection/normalized Quantity, Market, subject/guest a whole candidate Price/Revision; požadovaný proof má správný stage. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRC-02-T06** — Prověřit lossless structural schema images v pricing-contracts proti issuer contractům a package SCC; navrhnout producer-owned minimal seam bez semantic drift. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRC-02-T07** — Trace actual observedAt vs evaluation time, revision invalidation, bounded retry a no false stale; current vs quote/accepted. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRC-02-T08** — Navrhnout versioned owner contract migration a producer/consumer rollout bez EUR/FX aktivace nebo fake authority. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.

## Acceptance (návrh; NOT_RUN)
**PRC-02-C01**
- Given Tenant valid, žádný Cart ani currency
- When support read
- Then vrací CZK capability/evidence dle kontraktu.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PRC-02-C02**
- Given Explicit unsupported EUR
- When resolve
- Then reject bez fallback.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PRC-02-C03**
- Given No current group assignment, complete set
- When group resolution
- Then NONE bez nepotřebného provideru.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PRC-02-C04**
- Given Broken explicit assignment
- When resolution
- Then typed failure, ne NONE.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PRC-02-C05**
- Given Missing CCC context authority
- When Pricing decision
- Then unavailable classified separately, ne cycle PASS.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PRC-02-C06**
- Given Owner latency bez material change
- When final validation
- Then není sama důvod false STALE.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PRC-02-C07**
- Given Valid exact candidate
- When Pricing read
- Then pre-Tax whole-candidate result bez finální Order.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

## Výstup a analytická DoD
assignment.json; leaf-results.json (všechna T IDs); edges.json (kind, direction, exact condition, owner public/private, evidence, reachability); findings.json (closed path či non-cycle, root cause, impacted operations, severity, accepted/current, counterevidence, duplicates); owner-boundaries.json; acceptance.json + evidence/logs; proposed-fix.md (konkrétní owner file/symbol/API/schema, compatibility, migration/backfill, recovery/rollout, assertions, alternatives/HITL); result.json + review.json. Návrh není schválená implementace. Existující testy pouze v izolované disposable kopii. PASS jen za skutečný důkaz v odpovídající hranici, BLOCKED/NOT_RUN jinak. SEALED nebo přesný BLOCKED s resume trigger; žádné produktové closure ani nativní relations.
