<!-- ontos-circular-dependencies:2026-11:ARCH-02 -->

# ARCH-02 — Skutečné MicroVertical ownership, public seams a nezávislý release

Textový parent: [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39) · P0 (priorita analýzy) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/PROCESS.md) · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/features/ARCH-02.md)

**WORKING / OUTPUT:** `TechsioCZ/ontos-analysis`, `audit/2026-11-circular-dependencies`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, actual remote main pinned CTRL-01; přípravný `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Produktové app/... a docs/... patří do SOURCE, nikoliv cwd. Žádné změny Ontos kódu, tests, config, issues, PR ani metadat. Output `ontos-analysis-output-2026-11-circular-dependencies/runs/<run_id>/tasks/ARCH-02/`. Demo agenti nemají k dispozici: REPORTED_UNVERIFIED / NOT_RUN / OUT_OF_SCOPE; required_for_dev_closure=false. Provedené ani neprovedené demo testy nejsou blockerem uzavření implementovaných Ontos issues. Povinná Ontos acceptance zůstává. NOT_STARTED; cases NOT_RUN.

## Cíl a kvalifikace
Ownership je samostatný gate i bez SCC; neměnit architekturu tak, že se business přesune do společného runtime. Rozliš STATIC_OBSERVED, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED a EXECUTED_EVIDENCE. Hard prerequisite: CTRL-01 baseline; ostatní handoffs nejsou wait gates.

## Ownership
Každý MicroVertical owner; Core business-neutral. Každý leaf uvádí canonical/policy/storage owner, fact/lifecycle, public contract/version, consumer, actor/scope/currentness/completeness, failure/revocation a independent release boundary. Žádné foreign private imports/SQL/writes, sdílená business transakce, druhý owner ani business engine v Core/Shell/BFF/Symmy. Breach bez SCC je samostatný finding. Zachovat security a business invariants.

## Source navigace a authority
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:docs/adr/0016-independently-deployable-microverticals.md`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:docs/README.md`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/docs/architecture/MICROVERTICALS.md`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/docs/architecture/DATA_ACCESS.md`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/docs/architecture/DATABASE.md`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/docs/architecture/MODULE_ENTRYPOINTS.md`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/docs/architecture/MODULE_MANIFESTS.md`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/core-runtime/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/shared-contracts/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/topology/`
Lokátory jsou vstupy k ověření actual symbols/lines na pinned SHA, ne všechny ověřené soubory. Related: [ontos#92](https://github.com/TechsioCZ/ontos/issues/92), [ontos#1094](https://github.com/TechsioCZ/ontos/issues/1094), [ontos#1283](https://github.com/TechsioCZ/ontos/issues/1283), [ontos#1287](https://github.com/TechsioCZ/ontos/issues/1287), [ontos#1289](https://github.com/TechsioCZ/ontos/issues/1289), [ontos#1292](https://github.com/TechsioCZ/ontos/issues/1292), [ontos#1297](https://github.com/TechsioCZ/ontos/issues/1297), [ontos#174](https://github.com/TechsioCZ/ontos/issues/174). Live state/labels, accepted docs/ADRs a scoped supersession; PARK/LATER pouze boundary.

## Nejnižší auditní úkoly
- [ ] **ARCH-02-T01** — Inventář actual moduleId/appId, capability, canonical fact, policy/config, storage, lifecycle, decision, event, consumer a public version; issue není deployable unit. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ARCH-02-T02** — Prohledat private imports, barrel exports, registration/handler/persistence/test v prod; boundary breach versus legitimní public schema-only. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ARCH-02-T03** — Prohledat Drizzle, raw SQL, functions/triggers/views, FK, DB roles/grants/RLS, worker executory; neutral Core facilities odlišit od foreign business zápisu. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ARCH-02-T04** — Prověřit structural schema images/duplicate schemas Pricing/CCC/Cart/Order a semantic drift, navrhnout owner-published minimal schema/port a proof, ne common business engine. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ARCH-02-T05** — Prověřit Core/Shell/BFF/Symmy/shared-contracts na foreign policy/calculation/authoritative cache; orchestrace transport/retry neznamená business ownership. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ARCH-02-T06** — Ověřit samostatný build, restart, version skew, partial composition a outage; required jen pro konkrétní operation branch, ne blanket module disable. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ARCH-02-T07** — Navrhnout owner-local migrations/forward contract compatibility, generated client/scaffold, producer-first transition/rollback; zachovat resource identity, auth, history. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ARCH-02-T08** — Definovat preventivní import allowlist/SCC/owner SQL/build/contract compatibility/negative writes/operation outage checks; nepovolovat lint bypass. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ARCH-02-T09** — Evidovat i ownership breaches bez cyklů; koordinace s privacy/template audity pouze traceability, ne přebírání jejich scope. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.

## Acceptance (návrh; NOT_RUN)
**ARCH-02-C01**
- Given Consumer potřebuje public schema
- When provider impl není instalovaná
- Then consumer contract lze načíst bez private runtime.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

**ARCH-02-C02**
- Given B offline
- When A nezávislý read a B-dependent action
- Then první funguje, druhý typed fail-closed.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

**ARCH-02-C03**
- Given Foreign tenant write
- When owner endpoint
- Then deny, nulový foreign write.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

**ARCH-02-C04**
- Given B změní privátní implementaci kompatibilně
- When A na podporované starší verzi
- Then bez nuceného redeploy A.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

**ARCH-02-C05**
- Given Orchestrátor získá receipt
- When navazující effect
- Then nemění cizí owner data/policy.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

**ARCH-02-C06**
- Given Owner proof unknown
- When consumer rozhoduje
- Then není empty/allow.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

**ARCH-02-C07**
- Given Breach bez SCC
- When review
- Then samostatný finding.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

## Výstup a analytická DoD
assignment.json; leaf-results.json (všechna T IDs); edges.json (graph kind, direction, exact condition, owner public/private, evidence, reachability); findings.json (closed path či non-cycle, root cause, impacted operations, severity, accepted/current, counterevidence, duplicates); owner-boundaries.json; acceptance.json + evidence/logs; proposed-fix.md (konkrétní owner file/symbol/API/schema, compatibility, migration/backfill, recovery/rollout, assertions, alternatives/HITL); result.json + review.json. Návrh není schválená implementace. Testy pouze existující v izolované disposable kopii. PASS pouze skutečný důkaz ve své hranici, BLOCKED/NOT_RUN jinak. SEALED nebo přesný BLOCKED s resume trigger; žádné produktové closure ani nativní issue relations.
