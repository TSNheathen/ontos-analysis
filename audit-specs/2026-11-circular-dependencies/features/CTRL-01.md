<!-- ontos-circular-dependencies:2026-11:CTRL-01 -->

# CTRL-01 — Preflight, source authority, baseline a RLM matice

Textový parent: [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39) · P0 (priorita analýzy) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/PROCESS.md) · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/features/CTRL-01.md)

**WORKING / OUTPUT:** `TechsioCZ/ontos-analysis`, `audit/2026-11-circular-dependencies`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, actual remote main pinned CTRL-01; přípravný `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Produktové app/... a docs/... patří do SOURCE, nikoliv cwd. Žádné změny Ontos kódu, tests, config, issues, PR ani metadat. Output `ontos-analysis-output-2026-11-circular-dependencies/runs/<run_id>/tasks/CTRL-01/`. Demo agenti nemají k dispozici: REPORTED_UNVERIFIED / NOT_RUN / OUT_OF_SCOPE; required_for_dev_closure=false. Provedené ani neprovedené demo testy nejsou blockerem uzavření implementovaných Ontos issues. Povinná Ontos acceptance zůstává. NOT_STARTED; cases NOT_RUN.

## Cíl a kvalifikace
Příprava není preflight; všechny skutečné vstupy připnout a izolovat. Rozliš STATIC_OBSERVED, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED a EXECUTED_EVIDENCE. Hard prerequisite: žádný; ostatní handoffs nejsou wait gates.

## Ownership
Audit koordinátor + Core/Architecture. Každý leaf uvádí canonical/policy/storage owner, fact/lifecycle, public contract/version, consumer, actor/scope/currentness/completeness, failure/revocation a independent release boundary. Žádné foreign private imports/SQL/writes, sdílená business transakce, druhý owner ani business engine v Core/Shell/BFF/Symmy. Breach bez SCC je samostatný finding. Zachovat security a business invariants.

## Source navigace a authority
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:AGENTS.md`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/AGENTS.md`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:docs/README.md`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:CONTEXT-MAP.md`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/package.json`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/.mise.toml`
- `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/pnpm-lock.yaml`
Lokátory jsou vstupy k ověření actual symbols/lines na pinned SHA, ne všechny ověřené soubory. Related: [ontos#253](https://github.com/TechsioCZ/ontos/issues/253), [ontos#1094](https://github.com/TechsioCZ/ontos/issues/1094), [ontos#1283](https://github.com/TechsioCZ/ontos/issues/1283), [ontos#1287](https://github.com/TechsioCZ/ontos/issues/1287), [ontos#1215](https://github.com/TechsioCZ/ontos/issues/1215). Live state/labels, accepted docs/ADRs a scoped supersession; PARK/LATER pouze boundary.

## Nejnižší auditní úkoly
- [ ] **CTRL-01-T01** — Ověřit git remote/cwd/branch obou checkoutů, absolutní mapování WORKING/SOURCE/TEST a čistý tracked source; žádný write do produktu. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CTRL-01-T02** — Ověřit skutečný ./prime-agent.sh, binary/version/help, release channel/pin, store; obnovitelná soukromá záloha config/auth/MCP/profilů; supported pre-freeze updater pouze pokud bezpečný pro cizí sessions. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CTRL-01-T03** — Nová session/run identity; neattachovat staré goal/resume/heartbeat; změřit actual working HEAD, product remote main SHA, freeze prompt/harness/toolchain/lockfile hashes. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CTRL-01-T04** — Načíst živou #253 roadmap, #1094/#1283/#1287, #1215 a relevantní children/PR, zaznamenat URL/SHA/updated_at, scoped supersession a open PR odděleně. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CTRL-01-T05** — Odvodit inventory veřejných operací, manifestů, runtime topology; source existence, Composition membership, tenant activation a operation availability odděleně. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CTRL-01-T06** — Bezpečný preflight DB/PostgreSQL role/RLS/migrations, SpiceDB, Shell a owner služby; frozen install v disposable kopii, žádné .env ani live/cloud effects. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CTRL-01-T07** — Rozdělit leaf/case IDs na konečné assignments s ownerem, budgetem, test path/filter/command/assertions, source fingerprints a blocker/resume trigger; chybějící test jen návrh. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.
- [ ] **CTRL-01-T08** — Založit canonical ledger; hard prerequisite pro další tasks je pouze CTRL-01; ostatní handoffs nejsou wait gates; max 4 workers včetně reviewerů; demo non-gating. Výstup: file/symbol/line, exact condition, owner/edge classification, evidence a disposition; gap explicitně.

## Acceptance (návrh; NOT_RUN)
**CTRL-01-C01**
- Given Pracovní cwd nemá app/
- When worker otevírá product path
- Then čte z pinned Ontos snapshot, absence v cwd není finding.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

**CTRL-01-C02**
- Given Main se změní po freeze
- When další worker čte zdroj
- Then použije frozen SHA, delta zvlášť.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

**CTRL-01-C03**
- Given Updater ohrozí cizí session
- When preflight
- Then UPDATE_BLOCKED bez zásahu.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

**CTRL-01-C04**
- Given DB není bezpečně izolovaná
- When test
- Then BLOCKED/NOT_RUN; statická práce pokračuje.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

**CTRL-01-C05**
- Given Demo není dostupné
- When closure review
- Then NOT_RUN, required_for_dev_closure=false.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

**CTRL-01-C06**
- Given Dva pokusy bez nové evidence
- When retry review
- Then stop bez auto-requeue.
- Evidence: exact existing test path/name/filter/command, actor/Tenant/SLE, real/substituted boundaries, assertions, SHA/env/log; chybí-li test, návrh bez produktového zápisu.

## Výstup a analytická DoD
assignment.json; leaf-results.json (všechna T IDs); edges.json (graph kind, direction, exact condition, owner public/private, evidence, reachability); findings.json (closed path či non-cycle, root cause, impacted operations, severity, accepted/current, counterevidence, duplicates); owner-boundaries.json; acceptance.json + evidence/logs; proposed-fix.md (konkrétní owner file/symbol/API/schema, compatibility, migration/backfill, recovery/rollout, assertions, alternatives/HITL); result.json + review.json. Návrh není schválená implementace. Testy pouze existující v izolované disposable kopii. PASS pouze skutečný důkaz ve své hranici, BLOCKED/NOT_RUN jinak. SEALED nebo přesný BLOCKED s resume trigger; žádné produktové closure ani nativní issue relations.

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

Před ANY assignmentem načti v1 + v2, zkontroluj identický v2 blob ve všech 3 branches. Assignments výhradně z aktuálního control/task-index.json.tasks (20 issues, 149 local leaves, 123 local cases); 11 EXTERNAL_ONLY a moved IDs z #68/#102 nejsou assignmenty. #20 shared maintenance lease; actual local branch/run/environment samostatně. Missing/mismatch routing pozastaví jen affected overlap, ne nezávislý scope. Missing external evidence = gap, nikoli nový audit.
[Manifest v2](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/control/cross-audit-routing-v2.json). Ontos READ ONLY; demo non-gating.
