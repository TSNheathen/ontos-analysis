<!-- ontos-circular-dependencies:2026-11:PAY-01 -->

# PAY-01 — Payment Term Catalog, CCC entitlement a retirement

Textový parent: [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39) · P1 (priorita analýzy) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/PROCESS.md) · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/features/PAY-01.md)

**WORKING / OUTPUT:** `TechsioCZ/ontos-analysis`, `audit/2026-11-circular-dependencies`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, actual remote main pinned CTRL-01; přípravný `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Produktové app/... a docs/... jsou v SOURCE, ne cwd. Žádné Ontos write ani GitHub mutace. Output `ontos-analysis-output-2026-11-circular-dependencies/runs/<run_id>/tasks/PAY-01/`. Demo agenti nemají k dispozici: REPORTED_UNVERIFIED / NOT_RUN / OUT_OF_SCOPE, required_for_dev_closure=false; provedené ani neprovedené demo testy nejsou blockerem uzavření implementovaných Ontos issues. Povinná Ontos acceptance zůstává. NOT_STARTED; cases NOT_RUN.

## Cíl a kvalifikace
Reciproční affected-use kontrakt může být správný; first definition, assignment a removal nesmí čekat na vlastní výsledek. Rozliš STATIC_OBSERVED, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED, EXECUTED_EVIDENCE. Hard prerequisite CTRL-01 baseline; handoffs nejsou wait gates.

## Ownership
Payment Term Catalog, CCC, Payment. Každý leaf uvádí canonical/policy/storage owner, facts/lifecycle, public contract/version, consumer, actor/scope/currentness/completeness, failure/revocation, independent release boundary. Žádné foreign private imports/SQL/writes, shared business transaction, second authority ani business engine v Core/Shell/BFF/Symmy. Breach bez SCC je samostatný finding. Zachovat security a business invariants.

## Source navigace a authority
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/payment-term-catalog-contracts/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/customer-payment-term-contracts/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/payment-term-catalog/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/shared/apis/payment-terms-resolution.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/payment/`
Lokátory ověřit na pinned SHA; ne všechny jsou potvrzené soubory. Related: [ontos#259](https://github.com/TechsioCZ/ontos/issues/259), [ontos#283](https://github.com/TechsioCZ/ontos/issues/283), [ontos#284](https://github.com/TechsioCZ/ontos/issues/284), [ontos#285](https://github.com/TechsioCZ/ontos/issues/285), [ontos#286](https://github.com/TechsioCZ/ontos/issues/286), [ontos#333](https://github.com/TechsioCZ/ontos/issues/333), [ontos#335](https://github.com/TechsioCZ/ontos/issues/335), [ontos#1140](https://github.com/TechsioCZ/ontos/issues/1140), [ontos#1143](https://github.com/TechsioCZ/ontos/issues/1143), [ontos#1287](https://github.com/TechsioCZ/ontos/issues/1287). Live status, accepted docs/ADRs; PARK/LATER jen boundary.

## Nejnižší auditní úkoly
- [ ] **PAY-01-T01** — Mapovat Payment Term definition/revision, CCC entitlement/preference, policy fallback, resolved term a Payment transaction; owner každé skutečnosti. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PAY-01-T02** — Trace first catalog create a CCC assignment; definition nepotřebuje existující entitlement/transaction, assignment ověřuje definition bez výsledného payment. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PAY-01-T03** — Trace guest/customer term resolution, complete candidate set, fallback choice a broken explicit assignment; nefallbackovat na outage. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PAY-01-T04** — Trace retirement→affected-use assessment/reserve→CCC cleanup→receipt; valid removal/replace nesmí čekat na již retired term. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PAY-01-T05** — Prověřit affected-use completeness, pending retirement fence, concurrent assignment, abort/recovery a historical orders; no rewrite. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PAY-01-T06** — Rozlišit absent/noninstalled provider podle actual authority vs unavailable; independent catalog admin/read branch. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **PAY-01-T07** — Navrhnout minimal contracts/compatibility/migration/test assertions bez Payment ownership přenosu do CCC. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.

## Acceptance (návrh; NOT_RUN)
**PAY-01-C01**
- Given První term definition
- When create
- Then bez entitlement/Payment transaction.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PAY-01-C02**
- Given Valid term + profile
- When assign
- Then bez hotového resolved payment.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PAY-01-C03**
- Given Broken explicit entitlement
- When resolve
- Then typed failure, ne fallback.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PAY-01-C04**
- Given Pending retirement
- When authorized reference removal
- Then umožní bounded cleanup.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PAY-01-C05**
- Given Reference owner unavailable
- When retirement
- Then blocked, ne zero.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**PAY-01-C06**
- Given Accepted historical term
- When retire
- Then history retained.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

## Výstup a analytická DoD
assignment.json; leaf-results.json (všechna T IDs); edges.json (kind, direction, exact condition, owner public/private, evidence, reachability); findings.json (closed path či non-cycle, root cause, impacted operations, severity, accepted/current, counterevidence, duplicates); owner-boundaries.json; acceptance.json + evidence/logs; proposed-fix.md (konkrétní owner file/symbol/API/schema, compatibility, migration/backfill, recovery/rollout, assertions, alternatives/HITL); result.json + review.json. Návrh není schválená implementace. Existující testy pouze v izolované disposable kopii. PASS jen za skutečný důkaz v odpovídající hranici, BLOCKED/NOT_RUN jinak. SEALED nebo přesný BLOCKED s resume trigger; žádné produktové closure ani nativní relations.
