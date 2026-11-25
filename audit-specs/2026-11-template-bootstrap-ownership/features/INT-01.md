<!-- ontos-analysis:template-bootstrap-ownership:INT-01:2026-11-25 -->
# INT-01 — Import, synchronizace a migrace: původní autor vs executor

**Umbrella:** [#38](https://github.com/TechsioCZ/ontos-analysis/issues/38) · **Pracovní větev:** [audit/2026-11-template-bootstrap-ownership](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-template-bootstrap-ownership) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/PROCESS.md)

## 0. Mandát / source routing
**WORKING + OUTPUT** `TechsioCZ/ontos-analysis` na `audit/2026-11-template-bootstrap-ownership`. **SOURCE / READ ONLY** `TechsioCZ/ontos` (přípravná reference [252697d0](https://github.com/TechsioCZ/ontos/commit/252697d09f4182e38005a2d9d6d722ae3f2e4c33); CTRL-01 připne skutečný aktuální main). Produktové `app/verticals`, `app/packages`, `app/apps`, produktové `docs` patří do Ontos source, nikoli analysis cwd. Absence app/ v analysis není nález. Neprovádět žádné zápisy do Ontos souborů, GitHub issues/PR/labels/status/branches, žádný deploy, live efekt, auto-fix nebo destruktivní operace. Bezpečné existující testy pouze v oddělené dočasné kopii; chybějící test popsat, ne implementovat. Neaktivovat projektové přílohy bez souhlasu. 
**PO: agenti nemají a nebudou mít přístup k demu; demo test (provedený/neprovedený) není podmínka uzavření implementovaných Ontos issues, DEV DONE_READY ani Closed/Done.** Demo NOT_RUN/REPORTED_UNVERIFIED, required_for_implementation_closure=false, closure_blocker=false. Žádné čekání na demo. Skutečný FAIL nebo chybějící povinná native acceptance dle aktuálního scope se nezamlčuje. Agent doporučuje, neuzavírá Ontos issues. Audit NOT_STARTED, všechny cases NOT_RUN. 
**ACCEPTED_BY_USER: MicroVertical ownership.** Každý owner drží vlastní data/config, business policy, rozhodnutí, persistence/migrations, events, lifecycle a release boundary; jen versioned public contracts. Žádné cross-owner private import/SQL/migrations/shared business transaction/centrální policy store; Core neutrální identity/authorization/outbox. Oddělit author, approver, initiator, target, executor, tenant adoption. Tenant options PROPOSED v rámci ownera, žádné falešné osoby/approvals nebo bypass práv/privacy. Prověřit blast radius včetně výpadku a upgrade; legitimní dependency nezrušit naslepo. Respektovat TechsioCZ/ontos#253 + aktuální status; PARK/LATER pouze existing boundary a activation handoff, ne future implementation. 
Evidence STATIC_OBSERVED / DESIGN_ONLY / REPORTED_UNVERIFIED / HYPOTHESIS / PROPOSED / EXECUTED_EVIDENCE a test PASS/FAIL/BLOCKED/NOT_RUN/N/A odděleně. Nezaměňovat issue status/PR/fixture za skutečné runtime. Crossref TechsioCZ/ontos-analysis#12 a TechsioCZ/ontos-analysis#1; neduplikovat root causes ani staré evidence bez ověření fingerprintu.

**Task ID:** INT-01 · **Závislost:** CTRL-01 (ostatní odkazy jen handoff) · **Output:** `ontos-analysis-output-2026-11-template-bootstrap-ownership/runs/<run_id>/tasks/INT-01/` · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/features/INT-01.md)

## 1. Cíl, owner a výchozí autorita
**Owner:** Integration/Symmy transport + each target owner. **Přípravná klasifikace:** HYPOTHESIS. Prověřit machine-authored data a setup bez cizího zápisu nebo smyšleného authora.
Source anchors (ověřit skutečný SHA/path/symbol a živý issue status; pokud jde jen o design, označit): TechsioCZ/ontos#1096/TechsioCZ/ontos#1139; TechsioCZ/ontos#1322; TechsioCZ/ontos-analysis#13–TechsioCZ/ontos-analysis#18/TechsioCZ/ontos-analysis#22/TechsioCZ/ontos-analysis#27. Všechny odkazy typu app/ jsou Ontos source. Ověřit ADR-0016, aktuální doménové CONTEXT.md a TechsioCZ/ontos#253; při rozporu návrh/HITL, nikoli změna přijaté autority. 

## 2. Konečné leaf tasks
### INT-01-T01 — Inventory source mappings and import Actions for Party/customer, Catalog, Pricing, Inventory; actual owner schema/writers/attribution, provenance and source scope.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

### INT-01-T02 — Trace import/migration inputs, original record author (if known), operator approved source, integration workload executor, target owner decisions; unknown origin retained truthfully.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

### INT-01-T03 — Check first-use dependencies: tenant source policy, workload binding, SKU/customer identity mapping, default rules; distinguish missing prerequisite vs invalid business evidence.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

### INT-01-T04 — Check owner-local idempotency, dedupe, concurrency, partial batch, unknown ACK, recovery; no cross-owner SQL or rollback of committed facts.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

### INT-01-T05 — Propose owner-specific minimal field/contract changes only where proven, safe migration and version compatibility; avoid duplicate TechsioCZ/ontos-analysis#12 patch, reference exact shared evidence.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

### INT-01-T06 — Native fixture cases: clean and existing tenant import, unknown author, duplicate, wrong scope, revoke source, partial failure; not live customer import.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

## 3. Akceptační cases (proposed, všechny NOT_RUN)
### INT-01-E01
Given Authorized machine import with original provenance
When je provedena odpovídající veřejná owner operace/ověření v přesném scope
Then correct owner effect and truthful executor.
**Evidence:** zjistit skutečnou entrypoint/test path/filter/command a assertions; real/substituted boundary, SHA, environment, result. Pro negativní case ověřit nulový neoprávněný write/grant/provider effect. Pro control case ověřit artifact/ledger, nikoli produktový E2E. Pro odložené flow pouze contract example / activation handoff, NOT_RUN a scope rationale.

### INT-01-E02
Given Unknown author
When je provedena odpovídající veřejná owner operace/ověření v přesném scope
Then no fake human; preserve uncertainty where allowed.
**Evidence:** zjistit skutečnou entrypoint/test path/filter/command a assertions; real/substituted boundary, SHA, environment, result. Pro negativní case ověřit nulový neoprávněný write/grant/provider effect. Pro control case ověřit artifact/ledger, nikoli produktový E2E. Pro odložené flow pouze contract example / activation handoff, NOT_RUN a scope rationale.

### INT-01-E03
Given Duplicate batch/lost ACK
When je provedena odpovídající veřejná owner operace/ověření v přesném scope
Then same effects, typed reconciliation.
**Evidence:** zjistit skutečnou entrypoint/test path/filter/command a assertions; real/substituted boundary, SHA, environment, result. Pro negativní case ověřit nulový neoprávněný write/grant/provider effect. Pro control case ověřit artifact/ledger, nikoli produktový E2E. Pro odložené flow pouze contract example / activation handoff, NOT_RUN a scope rationale.

### INT-01-E04
Given Invalid foreign tenant mapping
When je provedena odpovídající veřejná owner operace/ověření v přesném scope
Then no unauthorized target effect.
**Evidence:** zjistit skutečnou entrypoint/test path/filter/command a assertions; real/substituted boundary, SHA, environment, result. Pro negativní case ověřit nulový neoprávněný write/grant/provider effect. Pro control case ověřit artifact/ledger, nikoli produktový E2E. Pro odložené flow pouze contract example / activation handoff, NOT_RUN a scope rationale.

## 4. Nejnižší úroveň návrhu a Definition of Done
Dodávka: source/actor/owner mapping matrix, import readiness and recovery handoff. Vedle toho assignment.json, leaf-results.json, owner-contracts.json, policy-options.json, acceptance.json, result.json, review.json. Pro každou skutečnou změnu: affected owner/module, exact files/symbols a public API/event schema/version + caller/receiver/actor/scope/currentness/failure, DB constraints and migration/backfill ownership (nebo no-change rationale), existing vs proposed flow, rollout/rollback, idempotency/recovery and regression cases. Ke každé hypotéze důkaz/kontraevidence nebo přesný blocker. Každou policy alternativu označit PROPOSED s owner, default, permissions, effective revision, in-flight behavior a HITL pokud mění business. Nevyžadovat návrh kódu pro neaktivovaný PARK/LATER scope; pouze handoff. Všechny leaves mají disposition, cases pravdivý result/evidence level a per-product closure relevance bez dema. Jeden primary pass + nezávislé critical review, max jedno cílené doplnění a jeden technický resume; dva pokusy bez nové evidence STOP. Task SEALED (analýza dokončena) nebo konkrétní BLOCKED, nikoli implicitní implementace PASS.
