<!-- ontos-circular-dependencies:2026-11:CORE-04 -->

# CORE-04 — Composition drain, admission, seal, migrations a dokončení accepted work

Textový parent: [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39) · P0 (priorita analýzy) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/PROCESS.md) · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/features/CORE-04.md)

**WORKING / OUTPUT:** `TechsioCZ/ontos-analysis`, `audit/2026-11-circular-dependencies`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, actual remote main pinned CTRL-01; přípravný `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Produktové app/... a docs/... jsou v SOURCE, ne cwd. Žádné Ontos write ani GitHub mutace. Output `ontos-analysis-output-2026-11-circular-dependencies/runs/<run_id>/tasks/CORE-04/`. Demo agenti nemají k dispozici: REPORTED_UNVERIFIED / NOT_RUN / OUT_OF_SCOPE, required_for_dev_closure=false; provedené ani neprovedené demo testy nejsou blockerem uzavření implementovaných Ontos issues. Povinná Ontos acceptance zůstává. NOT_STARTED; cases NOT_RUN.

## Cíl a kvalifikace
#1258 historický statický deadlock; pozdější PR/test evidence existuje, rebaseline nepředstírá stále aktivní vadu. Rozliš STATIC_OBSERVED, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED, EXECUTED_EVIDENCE. Hard prerequisite CTRL-01 baseline; handoffs nejsou wait gates.

## Ownership
Core Composition/Outbox; owner každého accepted work protocol. Každý leaf uvádí canonical/policy/storage owner, facts/lifecycle, public contract/version, consumer, actor/scope/currentness/completeness, failure/revocation, independent release boundary. Žádné foreign private imports/SQL/writes, shared business transaction, second authority ani business engine v Core/Shell/BFF/Symmy. Breach bez SCC je samostatný finding. Zachovat security a business invariants.

## Source navigace a authority
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/scripts/application-composition-authority-publication.mts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/core-runtime/src/modules/application-composition-authority.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/core-runtime/src/outbox/repository.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/privacy/src/actions/dispatch-privacy-measure.action.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/party-registry/src/workers/execute-privacy-measure.worker.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/privacy/tests/integration/privacy-composition-drain.test.ts`
Lokátory ověřit na pinned SHA; ne všechny jsou potvrzené soubory. Related: [ontos#368](https://github.com/TechsioCZ/ontos/issues/368), [ontos#374](https://github.com/TechsioCZ/ontos/issues/374), [ontos#1094](https://github.com/TechsioCZ/ontos/issues/1094), [ontos#1292](https://github.com/TechsioCZ/ontos/issues/1292), [ontos#1293](https://github.com/TechsioCZ/ontos/issues/1293), [ontos#1297](https://github.com/TechsioCZ/ontos/issues/1297), [ontos#1215](https://github.com/TechsioCZ/ontos/issues/1215), [ontos#1258](https://github.com/TechsioCZ/ontos/issues/1258), [ontos#1261](https://github.com/TechsioCZ/ontos/issues/1261). Live status, accepted docs/ADRs; PARK/LATER jen boundary.

## Nejnižší auditní úkoly
- [ ] **CORE-04-T01** — Reconcile historické #1258 a PR #1325/#1511 evidence proti pinned main; uvést co bylo skutečně testováno vs claims; nezdvojovat opravené finding. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CORE-04-T02** — Trace close new durable admission→tracked work drain→draining→broader work drain→seal/migrate/replace; exact phase/revision/gates a wait conditions. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CORE-04-T03** — Trace privacy dispatch transaction/owner outbox + central durable-work tracker; atomická admission/tracker vazba, state recovery a untracked delivery inventory. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CORE-04-T04** — Trace targeted worker claim→public receipt Read→execute→report→ACK; verified revision/gateway credentials a phase checks; no blanket drain bypass. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CORE-04-T05** — Prověřit enrollment, Order, Payment, Inventory, Symmy accepted work jen tam, kde actual callsites podporují obdobnou kolizi; no extrapolation from worker existence. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CORE-04-T06** — Trace pending/dead/unmatched deliveries, terminal errors, explicit recovery, locks a timeouts; unresolved debt nesmí být smazán/fake done. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CORE-04-T07** — Native existing test/log mapping, active/closed/draining/sealed states, lost ACK + partial success, no new admission, independent operator recovery. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CORE-04-T08** — Navrhnout smallest tracked-admission/completion fix a exact owner/revision/work-scoped completion contract, rollout/rollback, native assertions; žádný cloud deployment. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.

## Acceptance (návrh; NOT_RUN)
**CORE-04-C01**
- Given Accepted dispatch tracked
- When new admission closes
- Then nový dispatch deny, existing completion available.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CORE-04-C02**
- Given Pending delivery s receipt
- When worker retry před seal
- Then receipt/report/ACK dokončí bez druhého effect.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CORE-04-C03**
- Given Unresolved debt
- When seal
- Then blocked pravdivě, žádný fake done.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CORE-04-C04**
- Given Foreign revision/scope
- When completion call
- Then deny.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CORE-04-C05**
- Given Všechny commitments vypořádány
- When seal/migrate
- Then povolen dle contract, history retained.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CORE-04-C06**
- Given Historický fix má aktuální native proof
- When reconcile
- Then FIXED evidence, ne nový duplicate issue.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CORE-04-C07**
- Given Staging demo není dostupné
- When dev closure
- Then NOT_RUN non-gating; skutečné local acceptance posoudit.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

## Výstup a analytická DoD
assignment.json; leaf-results.json (všechna T IDs); edges.json (kind, direction, exact condition, owner public/private, evidence, reachability); findings.json (closed path či non-cycle, root cause, impacted operations, severity, accepted/current, counterevidence, duplicates); owner-boundaries.json; acceptance.json + evidence/logs; proposed-fix.md (konkrétní owner file/symbol/API/schema, compatibility, migration/backfill, recovery/rollout, assertions, alternatives/HITL); result.json + review.json. Návrh není schválená implementace. Existující testy pouze v izolované disposable kopii. PASS jen za skutečný důkaz v odpovídající hranici, BLOCKED/NOT_RUN jinak. SEALED nebo přesný BLOCKED s resume trigger; žádné produktové closure ani nativní relations.
