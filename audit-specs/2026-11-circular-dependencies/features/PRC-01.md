<!-- ontos-circular-dependencies:2026-11:PRC-01 -->

# PRC-01 — Import ceníků, Price Groups a zákaznických cen

Textový parent: [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39) · P0 (priorita analýzy) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/PROCESS.md) · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/features/PRC-01.md)

**WORKING / OUTPUT:** `TechsioCZ/ontos-analysis`, `audit/2026-11-circular-dependencies`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, actual remote main pinned CTRL-01; přípravný `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Produktové app/... a docs/... jsou v SOURCE, ne cwd. Žádné Ontos write ani GitHub mutace. Output `ontos-analysis-output-2026-11-circular-dependencies/runs/<run_id>/tasks/PRC-01/`. Demo agenti nemají k dispozici: REPORTED_UNVERIFIED / NOT_RUN / OUT_OF_SCOPE, required_for_dev_closure=false; provedené ani neprovedené demo testy nejsou blockerem uzavření implementovaných Ontos issues. Povinná Ontos acceptance zůstává. NOT_STARTED; cases NOT_RUN.

## Cíl a kvalifikace
První price list/group a price nesmějí čekat na navzájem existující výsledek; package dependency není runtime důkaz. Rozliš STATIC_OBSERVED, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED, EXECUTED_EVIDENCE. Hard prerequisite CTRL-01 baseline; handoffs nejsou wait gates.

## Ownership
Price Group Catalog, Pricing, CCC, Symmy. Každý leaf uvádí canonical/policy/storage owner, facts/lifecycle, public contract/version, consumer, actor/scope/currentness/completeness, failure/revocation, independent release boundary. Žádné foreign private imports/SQL/writes, shared business transaction, second authority ani business engine v Core/Shell/BFF/Symmy. Breach bez SCC je samostatný finding. Zachovat security a business invariants.

## Source navigace a authority
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/services/symmy-catalog-pricing-inventory-adapters.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/price-group-catalog/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/pricing/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/price-group-catalog-contracts/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/pricing-contracts/`
Lokátory ověřit na pinned SHA; ne všechny jsou potvrzené soubory. Related: [ontos#738](https://github.com/TechsioCZ/ontos/issues/738), [ontos#759](https://github.com/TechsioCZ/ontos/issues/759), [ontos#761](https://github.com/TechsioCZ/ontos/issues/761), [ontos#762](https://github.com/TechsioCZ/ontos/issues/762), [ontos#763](https://github.com/TechsioCZ/ontos/issues/763), [ontos#790](https://github.com/TechsioCZ/ontos/issues/790), [ontos#1094](https://github.com/TechsioCZ/ontos/issues/1094), [ontos#1215](https://github.com/TechsioCZ/ontos/issues/1215). Live status, accepted docs/ADRs; PARK/LATER jen boundary.

## Nejnižší auditní úkoly
- [ ] **PRC-01-T01** — Trace priceListsBatchUpsert/priceListPricesBatch, PriceGroupCreateAtCatalogHead/PriceDefineFromGroupEffect, route/source enrollment a actual expected catalog revision. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRC-01-T02** — Rozdělit group definition, assignment, price source, exact Price/Revision a Current pricing result; vypsat canonical issuer, inputs, revision a evidence. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRC-01-T03** — Trace readCatalogHead/requireCreatedGroupDependency/readCreatedPriceGroup/resolveGroupDependency/verifyPriceListDependency; parent group receipt před price child, ne opačně. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRC-01-T04** — Prověřit no-group price branch a assignment absence/completeness; invalid assignment není absence a Pricing computation není prerequisite samotné group assignment. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRC-01-T05** — Trace define-price/revise-price source hash, initial Product/Variant owner evidence, conflict/replay a pricing readiness; nepodmiňovat první cenovou definici existující výslednou cenou. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRC-01-T06** — Rozlišit create group bez prices, standalone price edit, batch mixed outcomes, source correlation mismatch, missing provider vs cycle. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PRC-01-T07** — Navrhnout per-operation owner contract/seam a migration/recovery/acceptance bez přenosu price authority do CCC/Symmy. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.

## Acceptance (návrh; NOT_RUN)
**PRC-01-C01**
- Given Nový ceník bez ceny
- When create group
- Then vznikne group a receipt bez budoucí ceny.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PRC-01-C02**
- Given Group committed, ACK lost
- When price list retry
- Then recover group identity, price effect nejvýše jednou.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PRC-01-C03**
- Given Price bez group selectoru
- When define
- Then nevyžaduje nepoužitelný group owner read.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PRC-01-C04**
- Given Price má neplatný explicit group
- When define
- Then typed reject, ne fallback na no-group.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PRC-01-C05**
- Given Group provider nedostupný
- When group-dependent price
- Then unavailable bez zápisu, nezávislý read nedotčen.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PRC-01-C06**
- Given Cizí source group
- When batch price write
- Then deny bez cross-source efektu.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

## Výstup a analytická DoD
assignment.json; leaf-results.json (všechna T IDs); edges.json (kind, direction, exact condition, owner public/private, evidence, reachability); findings.json (closed path či non-cycle, root cause, impacted operations, severity, accepted/current, counterevidence, duplicates); owner-boundaries.json; acceptance.json + evidence/logs; proposed-fix.md (konkrétní owner file/symbol/API/schema, compatibility, migration/backfill, recovery/rollout, assertions, alternatives/HITL); result.json + review.json. Návrh není schválená implementace. Existující testy pouze v izolované disposable kopii. PASS jen za skutečný důkaz v odpovídající hranici, BLOCKED/NOT_RUN jinak. SEALED nebo přesný BLOCKED s resume trigger; žádné produktové closure ani nativní relations.
