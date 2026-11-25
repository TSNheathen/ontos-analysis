<!-- ontos-circular-dependencies:2026-11:CORE-03 -->

# CORE-03 — Sdílený Outbox worker host, failure isolation a samostatný start

Textový parent: [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39) · P0 (priorita analýzy) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/PROCESS.md) · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/features/CORE-03.md)

**WORKING / OUTPUT:** `TechsioCZ/ontos-analysis`, `audit/2026-11-circular-dependencies`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, actual remote main pinned CTRL-01; přípravný `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Produktové app/... a docs/... jsou v SOURCE, ne cwd. Žádné Ontos write ani GitHub mutace. Output `ontos-analysis-output-2026-11-circular-dependencies/runs/<run_id>/tasks/CORE-03/`. Demo agenti nemají k dispozici: REPORTED_UNVERIFIED / NOT_RUN / OUT_OF_SCOPE, required_for_dev_closure=false; provedené ani neprovedené demo testy nejsou blockerem uzavření implementovaných Ontos issues. Povinná Ontos acceptance zůstává. NOT_STARTED; cases NOT_RUN.

## Cíl a kvalifikace
Main generated host sdílí process; první failed polling loop přerušuje ostatní. Sdílený blast radius není sám o sobě cyklus. Rozliš STATIC_OBSERVED, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED, EXECUTED_EVIDENCE. Hard prerequisite CTRL-01 baseline; handoffs nejsou wait gates.

## Ownership
Core Outbox + Party/CCC/Inventory/Privacy/Order/Payment/Symmy worker owners. Každý leaf uvádí canonical/policy/storage owner, facts/lifecycle, public contract/version, consumer, actor/scope/currentness/completeness, failure/revocation, independent release boundary. Žádné foreign private imports/SQL/writes, shared business transaction, second authority ani business engine v Core/Shell/BFF/Symmy. Breach bez SCC je samostatný finding. Zachovat security a business invariants.

## Source navigace a authority
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/scripts/outbox-worker-host.generated.mts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/core-runtime/src/outbox/process.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/core-runtime/src/outbox/repository.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/*/src/worker-host/entry.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/docs/architecture/OUTBOX_WORKERS.md`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/topology/`
Lokátory ověřit na pinned SHA; ne všechny jsou potvrzené soubory. Related: [ontos#1094](https://github.com/TechsioCZ/ontos/issues/1094), [ontos#1292](https://github.com/TechsioCZ/ontos/issues/1292), [ontos#1297](https://github.com/TechsioCZ/ontos/issues/1297), [ontos#1215](https://github.com/TechsioCZ/ontos/issues/1215), [ontos#1258](https://github.com/TechsioCZ/ontos/issues/1258). Live status, accepted docs/ADRs; PARK/LATER jen boundary.

## Nejnižší auditní úkoly
- [ ] **CORE-03-T01** — Inventory skutečně hosted vs standalone worker entries, generation inputs, per-owner layer/credential, process/scope/health/readiness a delivery registration. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CORE-03-T02** — Trace runOutboxWorkerHost/Effect.forEach/raceFirst, interrupt/error propagation, layer acquisition and teardown; přesně rozlišit typed delivery failure vs fatal loop failure. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CORE-03-T03** — Trace shared host startup: chybějící owner config/credential/DB role, whether optional absent module prevents all workers; authority from approved composition. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CORE-03-T04** — Trace committed outbox matching/claim/lease/ack/retry/dead letter and worker→public API hops; identify same-event or cross-event feedback loops and idempotency. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CORE-03-T05** — Prověřit owner-local DB writes, restart of single worker, other worker progress, health semantics a bounded recovery; nepřidat broad shared credentials. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CORE-03-T06** — Navrhnout isolation variant (standalone processes or bounded supervision) jako PROPOSED, s deployment/ops tradeoffs, no loss of pending deliveries, no hidden cross-owner private import. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CORE-03-T07** — Acceptance exact kill/fail/restart one owner while others run, duplicate events, incomplete report and preserved pending work; check topology/generator/drain compatibility. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.

## Acceptance (návrh; NOT_RUN)
**CORE-03-C01**
- Given Dva independent workers běží
- When jedna polling loop fatálně selže
- Then doložit skutečný blast radius; target other worker progress.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CORE-03-C02**
- Given Jeden delivery handler vrátí typed failure
- When worker continues
- Then retry bounded, ostatní deliveries nedotčené dle contract.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CORE-03-C03**
- Given Optional absent owner
- When host startup
- Then nevyžaduje jeho credential/DB.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CORE-03-C04**
- Given Worker crash po owner commit
- When restart
- Then original receipt, no duplicate.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CORE-03-C05**
- Given Event zpětně vyvolá stejný event
- When trace
- Then dedup/termination doložena nebo finding.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CORE-03-C06**
- Given Owner A restart
- When B delivery processing
- Then target independent progress bez fake ACK.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

## Výstup a analytická DoD
assignment.json; leaf-results.json (všechna T IDs); edges.json (kind, direction, exact condition, owner public/private, evidence, reachability); findings.json (closed path či non-cycle, root cause, impacted operations, severity, accepted/current, counterevidence, duplicates); owner-boundaries.json; acceptance.json + evidence/logs; proposed-fix.md (konkrétní owner file/symbol/API/schema, compatibility, migration/backfill, recovery/rollout, assertions, alternatives/HITL); result.json + review.json. Návrh není schválená implementace. Existující testy pouze v izolované disposable kopii. PASS jen za skutečný důkaz v odpovídající hranici, BLOCKED/NOT_RUN jinak. SEALED nebo přesný BLOCKED s resume trigger; žádné produktové closure ani nativní relations.
