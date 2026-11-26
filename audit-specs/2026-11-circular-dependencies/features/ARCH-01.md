<!-- ontos-circular-dependencies:2026-11:ARCH-01 -->

# ARCH-01 — Úplný vícevrstvý dependency graph, SCC a reprodukce

Textový parent: [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39) · P0 (priorita analýzy) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/PROCESS.md) · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/features/ARCH-01.md)

**WORKING / OUTPUT:** `TechsioCZ/ontos-analysis`, `audit/2026-11-circular-dependencies`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, actual remote main pinned CTRL-01; přípravný `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Produktové app/... a docs/... patří do SOURCE, nikoliv cwd. Žádné změny Ontos kódu, tests, config, issues, PR ani metadat. Output `ontos-analysis-output-2026-11-circular-dependencies/runs/<run_id>/tasks/ARCH-01/`. Demo agenti nemají k dispozici: REPORTED_UNVERIFIED / NOT_RUN / OUT_OF_SCOPE; required_for_dev_closure=false. Provedené ani neprovedené demo testy nejsou blockerem uzavření implementovaných Ontos issues. Povinná Ontos acceptance zůstává. NOT_STARTED; cases NOT_RUN.

## Cíl a kvalifikace
Manifest hrany Privacy↔Party/CCC/Symmy a CCC↔Cart jsou staticky pozorované; přepočítat SCC na skutečném SHA. Reciproční public calls nejsou automaticky runtime cyklus. Rozliš STATIC_OBSERVED, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED a EXECUTED_EVIDENCE. Hard prerequisite: CTRL-01 baseline; ostatní handoffs nejsou wait gates.

## Ownership
Core Architecture + všichni source owners. Každý leaf uvádí canonical/policy/storage owner, fact/lifecycle, public contract/version, consumer, actor/scope/currentness/completeness, failure/revocation a independent release boundary. Žádné foreign private imports/SQL/writes, sdílená business transakce, druhý owner ani business engine v Core/Shell/BFF/Symmy. Breach bez SCC je samostatný finding. Zachovat security a business invariants.

## Source navigace a authority
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/pnpm-workspace.yaml`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/pnpm-lock.yaml`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/tsconfig.json`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/tsconfig.base.json`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/*/package.json`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/*/package.json`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/apps/*/package.json`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/topology/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/scripts/`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/packages/core-runtime/src/modules/module-dependency-contracts.ts`
Lokátory jsou vstupy k ověření actual symbols/lines na pinned SHA, ne všechny ověřené soubory. Related: [ontos#1094](https://github.com/TechsioCZ/ontos/issues/1094), [ontos#1283](https://github.com/TechsioCZ/ontos/issues/1283), [ontos#1287](https://github.com/TechsioCZ/ontos/issues/1287), [ontos#1289](https://github.com/TechsioCZ/ontos/issues/1289), [ontos#1292](https://github.com/TechsioCZ/ontos/issues/1292), [ontos#1297](https://github.com/TechsioCZ/ontos/issues/1297). Live state/labels, accepted docs/ADRs a scoped supersession; PARK/LATER pouze boundary.

## Nejnižší auditní úkoly
- [ ] **ARCH-01-T01** — Odvodit workspace package edges z manifestů/lockfile: prod, dev, peer, optional, test-only; resolve alias, barrel, re-export, dynamic import a conditional exports Node/workerd/browser. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ARCH-01-T02** — File graph ze skutečných TS imports: runtime value vs type-only, owner schema/client vs private src/registration/table; line/symbol/consumer/provider/contract. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ARCH-01-T03** — Samostatně vytvořit package, TS reference, build/task, intrinsic deployment, Effect Layer init, sync operation, outbox causality, state prerequisite a SQL lock graf; žádný union jako důkaz. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ARCH-01-T04** — Pro každý graf SCC a self-loops, minimální reprezentativní closed paths, edge inventory a affected feature IDs; cross-check native tooling. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ARCH-01-T05** — Pro každý významný SCC doložit reachability z entrypointu a hranu způsobující build/start/redeploy/wait; public contract package není totéž jako private runtime. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ARCH-01-T06** — Porovnat intrinsic/conditional manifest declarations s actual callsites, default layers, topology, contract versions a affected-entrypoint closure. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ARCH-01-T07** — Existující minimální repro pro cyclic build/init/deadlock a acyclic control; pokud není, přesný návrh testu. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ARCH-01-T08** — Navrhnout per-edge REMOVE_UNUSED/SPLIT_OWNER_CONTRACT/INVERT_PORT/STAGE_PROTOCOL/KEEP_LEGITIMATE; nepoužít lazy import jako zakrytí owner breach ani common business package. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **ARCH-01-T09** — Machine-readable graph nodes/edges/SCC/cycles, HTML, downstream impact a fix mapping; reconcile #1283 a existující findings bez duplicit. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.

## Acceptance (návrh; NOT_RUN)
**ARCH-01-C01**
- Given A a B navzájem volají různá public API
- When operation graph
- Then bez uzavřeného call chain žádný runtime recursion finding.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

**ARCH-01-C02**
- Given A→B a B→A v prod manifestu
- When SCC
- Then obě doložené hrany v SCC.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

**ARCH-01-C03**
- Given Type-only import
- When runtime graph
- Then type-only není runtime load.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

**ARCH-01-C04**
- Given Dev fixture importuje Shell
- When release graph
- Then fixture oddělená; build/test impact evidován.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

**ARCH-01-C05**
- Given Intrinsic A→B→A
- When composition validation
- Then reject před activation.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

**ARCH-01-C06**
- Given Provider chybí bez zpětné hrany
- When triage
- Then UNAVAILABLE, ne cycle.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

**ARCH-01-C07**
- Given Navržený contract split
- When samostatný build/contract test
- Then bez private runtime, zachovaná kompatibilita.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

## Výstup a analytická DoD
assignment.json; leaf-results.json (všechna T IDs); edges.json (graph kind, direction, exact condition, owner public/private, evidence, reachability); findings.json (closed path či non-cycle, root cause, impacted operations, severity, accepted/current, counterevidence, duplicates); owner-boundaries.json; acceptance.json + evidence/logs; proposed-fix.md (konkrétní owner file/symbol/API/schema, compatibility, migration/backfill, recovery/rollout, assertions, alternatives/HITL); result.json + review.json. Návrh není schválená implementace. Testy pouze existující v izolované disposable kopii. PASS pouze skutečný důkaz ve své hranici, BLOCKED/NOT_RUN jinak. SEALED nebo přesný BLOCKED s resume trigger; žádné produktové closure ani nativní issue relations.

## Cross-audit scope routing — 2026-11-26 (závazné)
Tento issue je jediný vykonavatel níže uvedených převzatých požadavků z #38. Větev `audit/2026-11-circular-dependencies`. Původní #38 IDs jsou traceability/coverage requirements **uvnitř existujících** ARCH-01-T01–T09; ARCH-01-C01–C07; nejsou další runnable work items. Přiřaď každý ID k jednomu existujícímu leaf/case, rozšiř jen chybějící assertion. Jeden společný native průchod/trace pro identické assertion a fingerprint, nikoli dva testy/návrhy. Když se skutečný test nedá vykonat, zapiš NOT_RUN/BLOCKED; žádný fake PASS. #12 vlastní obecnou policy/Privacy/permission/actor attribution/tenant governance; #38 pouze unikátní template/consumer delty. Přečti [cross-audit-routing.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/control/cross-audit-routing.json). Závazné i při samostatném issue assignmentu. Žádný product write, PARK/LATER activation ani demo gate.
- **Převzato z [#50](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/ARCH-01.md) / `ARCH-01-T02` (leaf)** — Zmapovat import graph, package refs, runtime calls, migrations/SQL a shared mutable state; doložit přímé i transitive hrany, direction, contract version, scope a případný cyklus. Handoff graph není runtime graph.

Scope: Globální mapy ownerů/hran/release vlastní #41/#42; #21 federované nastavení; #33 source-to-send handoff. V #38 pouze odkazy, žádný druhý arch audit.. Výstup: cross-audit coverage map source_id → canonical leaf/case + evidence refs + disposition v result.json; review jen v tomto ownerovi.

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

Global graph and SCC only; import/Privacy closed paths collected from #12 as immutable owner edge facts, no second journey trace or test. If handoff missing mark gap.
[Routing v2](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/control/cross-audit-routing-v2.json). 
