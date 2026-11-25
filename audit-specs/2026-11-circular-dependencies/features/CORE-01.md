<!-- ontos-circular-dependencies:2026-11:CORE-01 -->

# CORE-01 — První Tenant, administrátor, workload a SpiceDB bootstrap

Textový parent: [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39) · P0 (priorita analýzy) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/PROCESS.md) · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/features/CORE-01.md)

**WORKING / OUTPUT:** `TechsioCZ/ontos-analysis`, `audit/2026-11-circular-dependencies`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, actual remote main pinned CTRL-01; přípravný `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Produktové app/... a docs/... jsou v SOURCE, ne cwd. Žádné Ontos write ani GitHub mutace. Output `ontos-analysis-output-2026-11-circular-dependencies/runs/<run_id>/tasks/CORE-01/`. Demo agenti nemají k dispozici: REPORTED_UNVERIFIED / NOT_RUN / OUT_OF_SCOPE, required_for_dev_closure=false; provedené ani neprovedené demo testy nejsou blockerem uzavření implementovaných Ontos issues. Povinná Ontos acceptance zůstává. NOT_STARTED; cases NOT_RUN.

## Cíl a kvalifikace
Bootstrap nesmí vyžadovat permission/projekci, kterou sám teprve vytváří; žádné blanket superuser zkratky. Rozliš STATIC_OBSERVED, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED, EXECUTED_EVIDENCE. Hard prerequisite CTRL-01 baseline; handoffs nejsou wait gates.

## Ownership
Core identity/access, Shell; owners svých capability declarations. Každý leaf uvádí canonical/policy/storage owner, facts/lifecycle, public contract/version, consumer, actor/scope/currentness/completeness, failure/revocation, independent release boundary. Žádné foreign private imports/SQL/writes, shared business transaction, second authority ani business engine v Core/Shell/BFF/Symmy. Breach bez SCC je samostatný finding. Zachovat security a business invariants.

## Source navigace a authority
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/core-runtime/src/install/stage-context-bootstrap.ts`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/core-runtime/src/install/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/core-runtime/src/access/bootstrap/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/core-runtime/src/access/intent/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/apps/shell-super-app/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/docs/architecture/AUTHORIZATION.md`
Lokátory ověřit na pinned SHA; ne všechny jsou potvrzené soubory. Related: [ontos#92](https://github.com/TechsioCZ/ontos/issues/92), [ontos#174](https://github.com/TechsioCZ/ontos/issues/174), [ontos#1094](https://github.com/TechsioCZ/ontos/issues/1094), [ontos#1215](https://github.com/TechsioCZ/ontos/issues/1215), [ontos#1287](https://github.com/TechsioCZ/ontos/issues/1287). Live status, accepted docs/ADRs; PARK/LATER jen boundary.

## Nejnižší auditní úkoly
- [ ] **CORE-01-T01** — Trace fresh DB migration order a identity rows (Tenant/LegalEntity/Principal/Auth Binding/Module State), tenant owner intent/role membership, compiler/projection SpiceDB. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CORE-01-T02** — Mapovat bootstrap authority vs regular user action, actor provenance a secret isolation; explicit scope-level init bez fiktivního člověka. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CORE-01-T03** — Trace installed module catalog/requirements, first role release, AccessDecisionService, workload binding and gateway enrollment; hledat first grant vyžadující budoucí access decision. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CORE-01-T04** — Prověřit bootstrap s minimální Composition a chybějící optional modules; owner module declarations se nevymýšlejí ani nemají business policy v Core. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CORE-01-T05** — Crash windows mezi intent commit a graph projection, duplicate bootstrap/reconcile, revoke/retired tenant; žádný default global grant. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CORE-01-T06** — Trace initial workload API key→delegation/receiving, source route enrollment a recovery; first enrollment musí mít vlastní authorized input. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CORE-01-T07** — Navrhnout explicit staged bootstrap/repair/checklist s owner-local effects a rollback; preserve least privilege, no secrets, tests v fresh disposable DB/SpiceDB. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.

## Acceptance (návrh; NOT_RUN)
**CORE-01-C01**
- Given Fresh tenant bez roles
- When authorized installer bootstrap
- Then vytvoří identity→intent→projection bez budoucího grantu.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CORE-01-C02**
- Given Projection failure po intent
- When reconcile
- Then obnoví stejný intent, žádná druhá authority.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CORE-01-C03**
- Given Optional owner není installed
- When bootstrap
- Then nezávislý tenant init funguje.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CORE-01-C04**
- Given Untrusted caller
- When bootstrap
- Then deny bez grant/write.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CORE-01-C05**
- Given Repeat bootstrap
- When retry
- Then idempotent identity/role assignments.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

**CORE-01-C06**
- Given Revoked workload
- When delegated call
- Then deny, bez přidělení náhradního privilege.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; pokud chybí, návrh bez produktového zápisu.

## Výstup a analytická DoD
assignment.json; leaf-results.json (všechna T IDs); edges.json (kind, direction, exact condition, owner public/private, evidence, reachability); findings.json (closed path či non-cycle, root cause, impacted operations, severity, accepted/current, counterevidence, duplicates); owner-boundaries.json; acceptance.json + evidence/logs; proposed-fix.md (konkrétní owner file/symbol/API/schema, compatibility, migration/backfill, recovery/rollout, assertions, alternatives/HITL); result.json + review.json. Návrh není schválená implementace. Existující testy pouze v izolované disposable kopii. PASS jen za skutečný důkaz v odpovídající hranici, BLOCKED/NOT_RUN jinak. SEALED nebo přesný BLOCKED s resume trigger; žádné produktové closure ani nativní relations.
