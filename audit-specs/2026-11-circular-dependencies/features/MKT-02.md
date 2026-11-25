<!-- ontos-circular-dependencies:2026-11:MKT-02 -->

# MKT-02 — Market retirement, reference cleanup a recovery

Textový parent: [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39) · P1 (priorita analýzy) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/PROCESS.md) · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/features/MKT-02.md)

**WORKING / OUTPUT:** `TechsioCZ/ontos-analysis`, `audit/2026-11-circular-dependencies`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, actual remote main pinned CTRL-01; přípravný `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Produktové app/... a docs/... jsou v SOURCE, ne cwd. Žádné Ontos write ani GitHub mutace. Output `ontos-analysis-output-2026-11-circular-dependencies/runs/<run_id>/tasks/MKT-02/`. Demo agenti nemají k dispozici: REPORTED_UNVERIFIED / NOT_RUN / OUT_OF_SCOPE, required_for_dev_closure=false; provedené ani neprovedené demo testy nejsou blockerem uzavření implementovaných Ontos issues. Povinná Ontos acceptance zůstává. NOT_STARTED; cases NOT_RUN.

## Cíl a kvalifikace
Legitimní affected-use guard nesmí zablokovat cestu odstranění referencí nebo abort; neinstalace není outage. Rozliš STATIC_OBSERVED, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED, EXECUTED_EVIDENCE. Hard prerequisite CTRL-01 baseline; handoffs nejsou wait gates.

## Ownership
Market Catalog, CCC, Storefront, Cart/Order a relevant reference owners. Každý leaf uvádí canonical/policy/storage owner, facts/lifecycle, public contract/version, consumer, actor/scope/currentness/completeness, failure/revocation, independent release boundary. Žádné foreign private imports/SQL/writes, shared business transaction, second authority ani business engine v Core/Shell/BFF/Symmy. Breach bez SCC je samostatný finding. Zachovat security a business invariants.

## Source navigace a authority
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/customer-market-retirement-contracts/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-market-catalog/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/api/application-composition-market-reference-owner-authority.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/core-runtime/src/modules/active-application-composition.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/`
Lokátory ověřit na pinned SHA; ne všechny jsou potvrzené soubory. Related: [ontos#346](https://github.com/TechsioCZ/ontos/issues/346), [ontos#333](https://github.com/TechsioCZ/ontos/issues/333), [ontos#1283](https://github.com/TechsioCZ/ontos/issues/1283), [ontos#1285](https://github.com/TechsioCZ/ontos/issues/1285), [ontos#1287](https://github.com/TechsioCZ/ontos/issues/1287), [ontos#1094](https://github.com/TechsioCZ/ontos/issues/1094). Live status, accepted docs/ADRs; PARK/LATER jen boundary.

## Nejnižší auditní úkoly
- [ ] **MKT-02-T01** — Trace lifecycle ACTIVE/SUSPENDED/RETIRED a retirement reservation, affected-use assessment, owner inventory; rozlišit current references a immutable history. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **MKT-02-T02** — Trace Market retirement→CCC market affected-use/reserve/recovery a CCC→Market validation; zjistit zda cleanup reference vyžaduje stejný Market ACTIVE nebo čeká na completion. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **MKT-02-T03** — Mapovat authoritative installed Composition, actual tenant state, provider suspended/unavailable/deferred/noninstalled a complete usage evidence; absence nelze vyvodit z prázdné response. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **MKT-02-T04** — Prověřit pending retirement state, owner-local remove/migrate reference a blocked new reference race; explicit authorized in-case cleanup bez blanket bypass. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **MKT-02-T05** — Trace reserve/abort/recover, cross-owner receipt reconciliation, timeout/expiry, stale version a concurrent usage; každý committed owner effect retained. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **MKT-02-T06** — Prověřit independent market read/admin a historical order po retirement; no historical rewrite. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **MKT-02-T07** — Navrhnout bounded retirement protocol, purpose-specific public evidence contract, versioned migration/rollout/test assertions; preserve lifecycle and reference owner. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.

## Acceptance (návrh; NOT_RUN)
**MKT-02-C01**
- Given Market má platné current reference
- When retire
- Then blocked s exact affected-use proof.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**MKT-02-C02**
- Given Retirement pending
- When oprávněný reference owner remove
- Then může provést bounded cleanup bez nového use.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**MKT-02-C03**
- Given Všechny current references odstraněny
- When retirement completion
- Then valid owner receipts umožní dokončení.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**MKT-02-C04**
- Given Installed provider offline
- When retire
- Then unavailable, ne zero references.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**MKT-02-C05**
- Given Race new use
- When retirement reserve
- Then conflict nebo safe fence.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**MKT-02-C06**
- Given Retirement aborted
- When recovery
- Then stav/revision konzistentní bez ztráty historie.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

## Výstup a analytická DoD
assignment.json; leaf-results.json (všechna T IDs); edges.json (kind, direction, exact condition, owner public/private, evidence, reachability); findings.json (closed path či non-cycle, root cause, impacted operations, severity, accepted/current, counterevidence, duplicates); owner-boundaries.json; acceptance.json + evidence/logs; proposed-fix.md (konkrétní owner file/symbol/API/schema, compatibility, migration/backfill, recovery/rollout, assertions, alternatives/HITL); result.json + review.json. Návrh není schválená implementace. Existující testy pouze v izolované disposable kopii. PASS jen za skutečný důkaz v odpovídající hranici, BLOCKED/NOT_RUN jinak. SEALED nebo přesný BLOCKED s resume trigger; žádné produktové closure ani nativní relations.
