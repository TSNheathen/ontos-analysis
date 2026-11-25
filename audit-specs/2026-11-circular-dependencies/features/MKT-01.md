<!-- ontos-circular-dependencies:2026-11:MKT-01 -->

# MKT-01 — Market bootstrap, Storefront a purchasing context

Textový parent: [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39) · P0 (priorita analýzy) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/PROCESS.md) · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/features/MKT-01.md)

**WORKING / OUTPUT:** `TechsioCZ/ontos-analysis`, `audit/2026-11-circular-dependencies`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, actual remote main pinned CTRL-01; přípravný `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Produktové app/... a docs/... jsou v SOURCE, ne cwd. Žádné Ontos write ani GitHub mutace. Output `ontos-analysis-output-2026-11-circular-dependencies/runs/<run_id>/tasks/MKT-01/`. Demo agenti nemají k dispozici: REPORTED_UNVERIFIED / NOT_RUN / OUT_OF_SCOPE, required_for_dev_closure=false; provedené ani neprovedené demo testy nejsou blockerem uzavření implementovaných Ontos issues. Povinná Ontos acceptance zůstává. NOT_STARTED; cases NOT_RUN.

## Cíl a kvalifikace
Spec #333/#346 již požaduje Market-free bootstrap; ověřit runtime contract místo domněnky. Rozliš STATIC_OBSERVED, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED, EXECUTED_EVIDENCE. Hard prerequisite CTRL-01 baseline; handoffs nejsou wait gates.

## Ownership
Market Catalog, CCC, Storefront Registry. Každý leaf uvádí canonical/policy/storage owner, facts/lifecycle, public contract/version, consumer, actor/scope/currentness/completeness, failure/revocation, independent release boundary. Žádné foreign private imports/SQL/writes, shared business transaction, second authority ani business engine v Core/Shell/BFF/Symmy. Breach bez SCC je samostatný finding. Zachovat security a business invariants.

## Source navigace a authority
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-market-catalog/shared/apis/eligible-market-tuples.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-market-catalog/shared/apis/resolve-commerce-market.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/shared/apis/market-subject-restrictions-current.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/customer-market-retirement-contracts/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/storefront-registry-contracts/`
Lokátory ověřit na pinned SHA; ne všechny jsou potvrzené soubory. Related: [ontos#333](https://github.com/TechsioCZ/ontos/issues/333), [ontos#346](https://github.com/TechsioCZ/ontos/issues/346), [ontos#1285](https://github.com/TechsioCZ/ontos/issues/1285), [ontos#1287](https://github.com/TechsioCZ/ontos/issues/1287), [ontos#1412](https://github.com/TechsioCZ/ontos/issues/1412), [ontos#1419](https://github.com/TechsioCZ/ontos/issues/1419). Live status, accepted docs/ADRs; PARK/LATER jen boundary.

## Nejnižší auditní úkoly
- [ ] **MKT-01-T01** — Trace trusted tenant/storefront/channel/guest/principal před Market; seller restrictions pro existující B2B/retail profile bez market-dependent read. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **MKT-01-T02** — Mapovat eligible tuple discovery a complete set evidence, explicit choice vs #333 Market-free default; validace pouze owner #346. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **MKT-01-T03** — Trace CCC bootstrap→Market eligible tuples→CCC subject restrictions; hledat zpětné Market-dependent policy nebo Current Purchasing Context prerequisite v restrictions. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **MKT-01-T04** — Rozlišit Guest/unknown subject/retail/B2B, zero/one/many tuples, invalid explicit/default, absent/unsupported; žádný first-row fallback. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **MKT-01-T05** — Prověřit Storefront association owner validation a normal read; Storefront Registry není pricing selector. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **MKT-01-T06** — Trace revalidation after market change, SLE switch, session recovery/historical reads po retirement; nepodmiňovat unrelated identity current Marketem. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **MKT-01-T07** — Navrhnout narrow bootstrap/restrictions contracts, versioning, owner local migration, compatibility a acceptance; současný accepted meaning zachovat. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.

## Acceptance (návrh; NOT_RUN)
**MKT-01-C01**
- Given Guest a jeden complete eligible tuple
- When bootstrap
- Then resolve bez profilu/Cart.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**MKT-01-C02**
- Given Více eligible tuples a žádný default
- When bootstrap
- Then MARKET_SELECTION_REQUIRED.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**MKT-01-C03**
- Given Neplatný explicit/default
- When resolve
- Then typed rejection, žádný silent fallback.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**MKT-01-C04**
- Given B2B seller mismatch
- When market choice
- Then deny, bez seller rewrite.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**MKT-01-C05**
- Given CCC restrictions needed
- When Market calls CCC
- Then read nepotřebuje hotový Market-dependent context.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**MKT-01-C06**
- Given Retired Market
- When account recovery/authorized history
- Then nezávislá operace nevyžaduje current purchasable Market.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

## Výstup a analytická DoD
assignment.json; leaf-results.json (všechna T IDs); edges.json (kind, direction, exact condition, owner public/private, evidence, reachability); findings.json (closed path či non-cycle, root cause, impacted operations, severity, accepted/current, counterevidence, duplicates); owner-boundaries.json; acceptance.json + evidence/logs; proposed-fix.md (konkrétní owner file/symbol/API/schema, compatibility, migration/backfill, recovery/rollout, assertions, alternatives/HITL); result.json + review.json. Návrh není schválená implementace. Existující testy pouze v izolované disposable kopii. PASS jen za skutečný důkaz v odpovídající hranici, BLOCKED/NOT_RUN jinak. SEALED nebo přesný BLOCKED s resume trigger; žádné produktové closure ani nativní relations.
