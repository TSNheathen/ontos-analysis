<!-- ontos-analysis:template-bootstrap-ownership:CTRL-02:2026-11-25 -->
# CTRL-02 — Finální evidence, nezávislé review, closure verdicts a show-me report

## ZÁVAZNÉ směrování scope po deduplikaci — 26. 11. 2026
**LOCAL_CONTROL** — Konsoliduje pouze aktivní #38 tasks a handoff dispositions; cizí scope se neexecutuje ani nereviewuje znovu. Cross-audit canonical registry koordinují #35/#103, evidence z #12/#39 pouze reference a kompatibilita. PENDING_EXTERNAL není demo ani product PASS; no cross-root hard wait.
Autoritativní [cross-audit-routing.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/control/cross-audit-routing.json). Toto pravidlo superseduje širší historické zadání, nadřazené texty i původní case seznam. Only local IDs may be assigned; přesunutý scope se nikdy znovu neanalyzuje, netestuje, nenavrhuje ani nereviewuje v #38. Handoff není hard wait; vyžaduj kompatibilní fingerprint a konkrétní assertion; PENDING_EXTERNAL / RECEIVED_COMPATIBLE / STALE_OR_MISSING / CONFLICT, nikoli PASS. Žádné zápisy do jiné branch při runu ani autoaktivace PARK/LATER. Demo inaccessible, non-gating. Zachovat skutečné MicroVertical ownership.

**Handoff reference (ne další work):** [#35](https://github.com/TechsioCZ/ontos-analysis/issues/35) / root #12 / `audit/2026-11-privacy-tenant-controls`; [#103](https://github.com/TechsioCZ/ontos-analysis/issues/103) / root #39 / `audit/2026-11-circular-dependencies`

Původní podrobný brief je zachován [v immutable source commitu](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CTRL-02.md); není samostatně spustitelný.


**Umbrella:** [#38](https://github.com/TechsioCZ/ontos-analysis/issues/38) · **Pracovní větev:** [audit/2026-11-template-bootstrap-ownership](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-template-bootstrap-ownership) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/PROCESS.md)

## 0. Mandát / source routing
**WORKING + OUTPUT** `TechsioCZ/ontos-analysis` na `audit/2026-11-template-bootstrap-ownership`. **SOURCE / READ ONLY** `TechsioCZ/ontos` (přípravná reference [252697d0](https://github.com/TechsioCZ/ontos/commit/252697d09f4182e38005a2d9d6d722ae3f2e4c33); CTRL-01 připne skutečný aktuální main). Produktové `app/verticals`, `app/packages`, `app/apps`, produktové `docs` patří do Ontos source, nikoli analysis cwd. Absence app/ v analysis není nález. Neprovádět žádné zápisy do Ontos souborů, GitHub issues/PR/labels/status/branches, žádný deploy, live efekt, auto-fix nebo destruktivní operace. Bezpečné existující testy pouze v oddělené dočasné kopii; chybějící test popsat, ne implementovat. Neaktivovat projektové přílohy bez souhlasu. 
**PO: agenti nemají a nebudou mít přístup k demu; demo test (provedený/neprovedený) není podmínka uzavření implementovaných Ontos issues, DEV DONE_READY ani Closed/Done.** Demo NOT_RUN/REPORTED_UNVERIFIED, required_for_implementation_closure=false, closure_blocker=false. Žádné čekání na demo. Skutečný FAIL nebo chybějící povinná native acceptance dle aktuálního scope se nezamlčuje. Agent doporučuje, neuzavírá Ontos issues. Audit NOT_STARTED, všechny cases NOT_RUN. 
**ACCEPTED_BY_USER: MicroVertical ownership.** Každý owner drží vlastní data/config, business policy, rozhodnutí, persistence/migrations, events, lifecycle a release boundary; jen versioned public contracts. Žádné cross-owner private import/SQL/migrations/shared business transaction/centrální policy store; Core neutrální identity/authorization/outbox. Oddělit author, approver, initiator, target, executor, tenant adoption. Tenant options PROPOSED v rámci ownera, žádné falešné osoby/approvals nebo bypass práv/privacy. Prověřit blast radius včetně výpadku a upgrade; legitimní dependency nezrušit naslepo. Respektovat TechsioCZ/ontos#253 + aktuální status; PARK/LATER pouze existing boundary a activation handoff, ne future implementation. 
Evidence STATIC_OBSERVED / DESIGN_ONLY / REPORTED_UNVERIFIED / HYPOTHESIS / PROPOSED / EXECUTED_EVIDENCE a test PASS/FAIL/BLOCKED/NOT_RUN/N/A odděleně. Nezaměňovat issue status/PR/fixture za skutečné runtime. Crossref TechsioCZ/ontos-analysis#12 a TechsioCZ/ontos-analysis#1; neduplikovat root causes ani staré evidence bez ověření fingerprintu.

**Task ID:** CTRL-02 · **Závislost:** všechny upstream tasks jako terminální dispositions (ne povinné PASS) · **Output:** `ontos-analysis-output-2026-11-template-bootstrap-ownership/runs/<run_id>/tasks/CTRL-02/` · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/features/CTRL-02.md)

## 1. Cíl, owner a výchozí autorita
**Owner:** Koordinátor + nezávislý reviewer. **Přípravná klasifikace:** CONTROL. Uzavřít analytický run bez přepisování evidence nebo čekání na demo.
Source anchors (ověřit skutečný SHA/path/symbol a živý issue status; pokud jde jen o design, označit): TechsioCZ/ontos-analysis#38; all 32 upstream tasks; previous TechsioCZ/ontos-analysis#11/TechsioCZ/ontos-analysis#35. Všechny odkazy typu app/ jsou Ontos source. Ověřit ADR-0016, aktuální doménové CONTEXT.md a TechsioCZ/ontos#253; při rozporu návrh/HITL, nikoli změna přijaté autority. 

## 2. Konečné leaf tasks
### CTRL-02-T01 — Reconcile exactly 22 local upstream task IDs + 10 external handoff issue references, leaf/case IDs, source/analysis fingerprints, terminal status, missing/duplicate/stale artifacts; no fabricated SEALED.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

### CTRL-02-T02 — Merge owner boundary/attribution/gate/tenant readiness tables; deduplicate root causes, preserve each feature impact and existing issue handoff; classify KEEP/SIMPLIFY/TENANT_OPTION/FIX/INVESTIGATE.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

### CTRL-02-T03 — Review critical claims with counterevidence and one bounded correction; differentiate STATIC_OBSERVED/DESIGN_ONLY/HYPOTHESIS/PROPOSED/EXECUTED_EVIDENCE; no review recursion.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

### CTRL-02-T04 — Build per-product issue closure matrix with actual current scope, required non-demo acceptance, evidence levels/result, DONE_READY/NOT_READY/BLOCKED/N/A, precise reason and independent manual follow-up. Demo always NOT_RUN, required=false, blocker=false.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

### CTRL-02-T05 — Write complete report/index.html offline responsive/print, owner diagram, first-use/upgrade comparison, gate matrix, findings/actions/HITL, root coverage/evidence links; escape data, validate references; rendering QA separate from product E2E.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

### CTRL-02-T06 — Seal ledger, issue coverage, test gap/resume triggers and implementation handoff by owner, end run. No GitHub writes to Ontos, no additional issues, auto-requeue or new scope.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

## 3. Akceptační cases (proposed, všechny NOT_RUN)
### CTRL-02-E01
Given All upstream terminal incl documented blocked
When je provedena odpovídající veřejná owner operace/ověření v přesném scope
Then consolidated report can seal, not all product PASS.
**Evidence:** zjistit skutečnou entrypoint/test path/filter/command a assertions; real/substituted boundary, SHA, environment, result. Pro negativní case ověřit nulový neoprávněný write/grant/provider effect. Pro control case ověřit artifact/ledger, nikoli produktový E2E. Pro odložené flow pouze contract example / activation handoff, NOT_RUN a scope rationale.

### CTRL-02-E02
Given Demo inaccessible while required native evidence passes
When je provedena odpovídající veřejná owner operace/ověření v přesném scope
Then no closure blocker; actual FAIL remains FAIL.
**Evidence:** zjistit skutečnou entrypoint/test path/filter/command a assertions; real/substituted boundary, SHA, environment, result. Pro negativní case ověřit nulový neoprávněný write/grant/provider effect. Pro control case ověřit artifact/ledger, nikoli produktový E2E. Pro odložené flow pouze contract example / activation handoff, NOT_RUN a scope rationale.

### CTRL-02-E03
Given Conflicting SHA or substituted authority
When je provedena odpovídající veřejná owner operace/ověření v přesném scope
Then separate evidence, no merged PASS.
**Evidence:** zjistit skutečnou entrypoint/test path/filter/command a assertions; real/substituted boundary, SHA, environment, result. Pro negativní case ověřit nulový neoprávněný write/grant/provider effect. Pro control case ověřit artifact/ledger, nikoli produktový E2E. Pro odložené flow pouze contract example / activation handoff, NOT_RUN a scope rationale.

### CTRL-02-E04
Given All IDs mapped and critical review complete
When je provedena odpovídající veřejná owner operace/ověření v přesném scope
Then finite STOP, no new run.
**Evidence:** zjistit skutečnou entrypoint/test path/filter/command a assertions; real/substituted boundary, SHA, environment, result. Pro negativní case ověřit nulový neoprávněný write/grant/provider effect. Pro control case ověřit artifact/ledger, nikoli produktový E2E. Pro odložené flow pouze contract example / activation handoff, NOT_RUN a scope rationale.

## 4. Nejnižší úroveň návrhu a Definition of Done
Dodávka: control/verdicts.json, acceptance-matrix.json, findings.json, owner-boundaries.json, decisions.json, report/index.html, validation.json. Vedle toho assignment.json, leaf-results.json, owner-contracts.json, policy-options.json, acceptance.json, result.json, review.json. Pro každou skutečnou změnu: affected owner/module, exact files/symbols a public API/event schema/version + caller/receiver/actor/scope/currentness/failure, DB constraints and migration/backfill ownership (nebo no-change rationale), existing vs proposed flow, rollout/rollback, idempotency/recovery and regression cases. Ke každé hypotéze důkaz/kontraevidence nebo přesný blocker. Každou policy alternativu označit PROPOSED s owner, default, permissions, effective revision, in-flight behavior a HITL pokud mění business. Nevyžadovat návrh kódu pro neaktivovaný PARK/LATER scope; pouze handoff. Všechny leaves mají disposition, cases pravdivý result/evidence level a per-product closure relevance bez dema. Jeden primary pass + nezávislé critical review, max jedno cílené doplnění a jeden technický resume; dva pokusy bez nové evidence STOP. Task SEALED (analýza dokončena) nebo konkrétní BLOCKED, nikoli implicitní implementace PASS.

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

Seal pouze 23 local tasks a external handoff dispositions; #63 v2 incoming coverage včetně mapping COVERED_BY nebo unique assertion; exportuj kompatibilní receipt pro #102. Nepřebírej #39 enrollment/claim ani #12 generic send/Privacy/retry. PENDING_EXTERNAL není hard wait/PASS.
[Manifest v2](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/control/cross-audit-routing-v2.json). Ontos READ ONLY; demo non-gating.
