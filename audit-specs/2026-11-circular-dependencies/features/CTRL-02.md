<!-- ontos-circular-dependencies:2026-11:CTRL-02 -->

# CTRL-02 — Konsolidace nálezů, fix handoff, nezávislé review a show-me report

Textový parent: [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39) · P0 (priorita analýzy) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/PROCESS.md) · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/features/CTRL-02.md)

**WORKING / OUTPUT:** `TechsioCZ/ontos-analysis`, `audit/2026-11-circular-dependencies`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, actual remote main pinned CTRL-01; přípravný `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Produktové app/... a docs/... jsou v SOURCE, ne cwd. Žádné Ontos write ani GitHub mutace. Output `ontos-analysis-output-2026-11-circular-dependencies/runs/<run_id>/tasks/CTRL-02/`. Demo agenti nemají k dispozici: REPORTED_UNVERIFIED / NOT_RUN / OUT_OF_SCOPE, required_for_dev_closure=false; provedené ani neprovedené demo testy nejsou blockerem uzavření implementovaných Ontos issues. Povinná Ontos acceptance zůstává. NOT_STARTED; cases NOT_RUN.

## Cíl a kvalifikace
Konečný auditní výstup, ne produktová implementace nebo closure. Demo non-gating. Rozliš STATIC_OBSERVED, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED, EXECUTED_EVIDENCE. Hard prerequisite CTRL-01 baseline; handoffs nejsou wait gates. Seal po disposition všech ostatních tasks, nikoli po product PASS všech cases.

## Ownership
Audit koordinátor + independent reviewers/owner representatives. Každý leaf uvádí canonical/policy/storage owner, facts/lifecycle, public contract/version, consumer, actor/scope/currentness/completeness, failure/revocation, independent release boundary. Žádné foreign private imports/SQL/writes, shared business transaction, second authority ani business engine v Core/Shell/BFF/Symmy. Breach bez SCC je samostatný finding. Zachovat security a business invariants.

## Source navigace a authority
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:docs/README.md`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:CONTEXT-MAP.md`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/docs/architecture/MICROVERTICALS.md`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/core-runtime/src/modules/module-dependency-contracts.ts`
Lokátory ověřit na pinned SHA; ne všechny jsou potvrzené soubory. Related: [ontos#1094](https://github.com/TechsioCZ/ontos/issues/1094), [ontos#1283](https://github.com/TechsioCZ/ontos/issues/1283), [ontos#1287](https://github.com/TechsioCZ/ontos/issues/1287), [ontos#1297](https://github.com/TechsioCZ/ontos/issues/1297), [ontos#1215](https://github.com/TechsioCZ/ontos/issues/1215), [ontos#327](https://github.com/TechsioCZ/ontos/issues/327), [ontos#253](https://github.com/TechsioCZ/ontos/issues/253). Live status, accepted docs/ADRs; PARK/LATER jen boundary.

## Nejnižší auditní úkoly
- [ ] **CTRL-02-T01** — Zkontrolovat manifest completeness: každý task/leaf/case ID má disposition, owner, scope, pinned SHA, evidence origin/level/result; no missing silent task. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CTRL-02-T02** — Sloučit edge registries podle graph kind a operation; dedup root cause a preserve feature impacts; verify každý asserted cycle má uzavřenou path a exact evidence. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CTRL-02-T03** — Samostatný owner-boundary register: canonical/policy/storage/lifecycle, public contract version, consumer, isolation test, violations i bez SCC. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CTRL-02-T04** — Reconcile existing issues/PR fixes #1094/#1215/#327 + parallel audits; classify existing/new/fixed/regression/deferred, current vs accepted; nevytvářet produktová issues. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CTRL-02-T05** — Nezávislé review critical findings s counterevidence/negative controls, jeden bounded supplement; dva no-progress attempts stop, ne reviewer recursion. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CTRL-02-T06** — Per-finding fix handoff: explicit owner, exact file/symbol/schema/migration, version/rollout/recovery, tests, dependencies, product status; unresolved real business decision HITL options. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CTRL-02-T07** — Vyhodnotit product DONE_READY/NOT_READY/BLOCKED pouze pro schválený scope; analysis completion odděleně; demo inaccessible NOT_RUN non-gating, no fake pass ani požadavek demo testu pro closure. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CTRL-02-T08** — Vytvořit self-contained offline report/index.html dle show-me s grafy po vrstvách, owner mapou, findings, case results, issue links, filters a decision/register; escapování, desktop/mobile/print QA. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CTRL-02-T09** — Finální validation.json ověří coverage, IDs, links, SHA consistency, evidence references, closure rule a no writes in source; jeden report a stop, no auto-new goal. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.

## Acceptance (návrh; NOT_RUN)
**CTRL-02-C01**
- Given Každý task má disposition
- When seal
- Then žádný tichý missing ID.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CTRL-02-C02**
- Given Více features sdílí root cause
- When merge findings
- Then jedno finding + mnoho impacts.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CTRL-02-C03**
- Given Reciproční owner reads bez reentry
- When review
- Then not runtime cycle, evidence retained.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CTRL-02-C04**
- Given Runtime test chybí
- When closure evaluation
- Then NOT_RUN, žádný PASS.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CTRL-02-C05**
- Given Demo nepřístupné
- When implemented Ontos issue má vlastní acceptance PASS
- Then demo absence není blocker uzavření.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CTRL-02-C06**
- Given Native Ontos required case FAIL
- When closure evaluation
- Then NOT_READY/BLOCKED bez ohledu na demo.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CTRL-02-C07**
- Given HTML offline
- When desktop/mobile/print
- Then readable, source links, no fake results.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CTRL-02-C08**
- Given Audit dokončen
- When ledger seal
- Then stop bez dalších mutací či runu.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

## Výstup a analytická DoD
assignment.json; leaf-results.json (všechna T IDs); edges.json (kind, direction, exact condition, owner public/private, evidence, reachability); findings.json (closed path či non-cycle, root cause, impacted operations, severity, accepted/current, counterevidence, duplicates); owner-boundaries.json; acceptance.json + evidence/logs; proposed-fix.md (konkrétní owner file/symbol/API/schema, compatibility, migration/backfill, recovery/rollout, assertions, alternatives/HITL); result.json + review.json. Návrh není schválená implementace. Existující testy pouze v izolované disposable kopii. PASS jen za skutečný důkaz v odpovídající hranici, BLOCKED/NOT_RUN jinak. SEALED nebo přesný BLOCKED s resume trigger; žádné produktové closure ani nativní relations.

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

Seal only local 20 tasks (19 upstream) plus external disposition table and imported v1/v2 coverage. External rows never spawn or count as local cases; no repeat review.
[Routing v2](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/control/cross-audit-routing-v2.json). 
