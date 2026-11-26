<!-- ontos-analysis:template-bootstrap-ownership:COM-01:2026-11-25 -->
# COM-01 — První aktivace Communications a použitelný katalog

## ZÁVAZNÉ směrování scope po deduplikaci — 26. 11. 2026
**LOCAL** — Výhradně Communications first-use katalog a owner-local activation; Core binding/setup z #95/#96, autorizace z #24/#27. COM-02 řeší model provenance, COM-03 approval, COM-08 upgrade; T05 pouze activation/deactivation/upgrade trigger, ne druhá migrace.
Autoritativní [cross-audit-routing.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/control/cross-audit-routing.json). Toto pravidlo superseduje širší historické zadání, nadřazené texty i původní case seznam. Only local IDs may be assigned; přesunutý scope se nikdy znovu neanalyzuje, netestuje, nenavrhuje ani nereviewuje v #38. Handoff není hard wait; vyžaduj kompatibilní fingerprint a konkrétní assertion; PENDING_EXTERNAL / RECEIVED_COMPATIBLE / STALE_OR_MISSING / CONFLICT, nikoli PASS. Žádné zápisy do jiné branch při runu ani autoaktivace PARK/LATER. Demo inaccessible, non-gating. Zachovat skutečné MicroVertical ownership.

**Handoff reference (ne další work):** [#95](https://github.com/TechsioCZ/ontos-analysis/issues/95) / root #39 / `audit/2026-11-circular-dependencies`; [#96](https://github.com/TechsioCZ/ontos-analysis/issues/96) / root #39 / `audit/2026-11-circular-dependencies`; [#24](https://github.com/TechsioCZ/ontos-analysis/issues/24) / root #12 / `audit/2026-11-privacy-tenant-controls`; [#27](https://github.com/TechsioCZ/ontos-analysis/issues/27) / root #12 / `audit/2026-11-privacy-tenant-controls`; [#52](https://github.com/TechsioCZ/ontos-analysis/issues/52) / root #38 / `audit/2026-11-template-bootstrap-ownership`; [#53](https://github.com/TechsioCZ/ontos-analysis/issues/53) / root #38 / `audit/2026-11-template-bootstrap-ownership`; [#70](https://github.com/TechsioCZ/ontos-analysis/issues/70) / root #38 / `audit/2026-11-template-bootstrap-ownership`

Původní podrobný brief je zachován [v immutable source commitu](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/COM-01.md); není samostatně spustitelný.


**Umbrella:** [#38](https://github.com/TechsioCZ/ontos-analysis/issues/38) · **Pracovní větev:** [audit/2026-11-template-bootstrap-ownership](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-template-bootstrap-ownership) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/PROCESS.md)

## 0. Mandát / source routing
**WORKING + OUTPUT** `TechsioCZ/ontos-analysis` na `audit/2026-11-template-bootstrap-ownership`. **SOURCE / READ ONLY** `TechsioCZ/ontos` (přípravná reference [252697d0](https://github.com/TechsioCZ/ontos/commit/252697d09f4182e38005a2d9d6d722ae3f2e4c33); CTRL-01 připne skutečný aktuální main). Produktové `app/verticals`, `app/packages`, `app/apps`, produktové `docs` patří do Ontos source, nikoli analysis cwd. Absence app/ v analysis není nález. Neprovádět žádné zápisy do Ontos souborů, GitHub issues/PR/labels/status/branches, žádný deploy, live efekt, auto-fix nebo destruktivní operace. Bezpečné existující testy pouze v oddělené dočasné kopii; chybějící test popsat, ne implementovat. Neaktivovat projektové přílohy bez souhlasu. 
**PO: agenti nemají a nebudou mít přístup k demu; demo test (provedený/neprovedený) není podmínka uzavření implementovaných Ontos issues, DEV DONE_READY ani Closed/Done.** Demo NOT_RUN/REPORTED_UNVERIFIED, required_for_implementation_closure=false, closure_blocker=false. Žádné čekání na demo. Skutečný FAIL nebo chybějící povinná native acceptance dle aktuálního scope se nezamlčuje. Agent doporučuje, neuzavírá Ontos issues. Audit NOT_STARTED, všechny cases NOT_RUN. 
**ACCEPTED_BY_USER: MicroVertical ownership.** Každý owner drží vlastní data/config, business policy, rozhodnutí, persistence/migrations, events, lifecycle a release boundary; jen versioned public contracts. Žádné cross-owner private import/SQL/migrations/shared business transaction/centrální policy store; Core neutrální identity/authorization/outbox. Oddělit author, approver, initiator, target, executor, tenant adoption. Tenant options PROPOSED v rámci ownera, žádné falešné osoby/approvals nebo bypass práv/privacy. Prověřit blast radius včetně výpadku a upgrade; legitimní dependency nezrušit naslepo. Respektovat TechsioCZ/ontos#253 + aktuální status; PARK/LATER pouze existing boundary a activation handoff, ne future implementation. 
Evidence STATIC_OBSERVED / DESIGN_ONLY / REPORTED_UNVERIFIED / HYPOTHESIS / PROPOSED / EXECUTED_EVIDENCE a test PASS/FAIL/BLOCKED/NOT_RUN/N/A odděleně. Nezaměňovat issue status/PR/fixture za skutečné runtime. Crossref TechsioCZ/ontos-analysis#12 a TechsioCZ/ontos-analysis#1; neduplikovat root causes ani staré evidence bez ověření fingerprintu.

**Task ID:** COM-01 · **Závislost:** CTRL-01 (ostatní odkazy jen handoff) · **Output:** `ontos-analysis-output-2026-11-template-bootstrap-ownership/runs/<run_id>/tasks/COM-01/` · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/features/COM-01.md)

## 1. Cíl, owner a výchozí autorita
**Owner:** Communications; Core module lifecycle. **Přípravná klasifikace:** REPORTED_UNVERIFIED + DESIGN_ONLY. Nový tenant má před prvním oprávněným použitím pravdivě připravený schválený obsah nebo přesnou readiness mezeru.
Source anchors (ověřit skutečný SHA/path/symbol a živý issue status; pokud jde jen o design, označit): TechsioCZ/ontos#1392/TechsioCZ/ontos#1393/TechsioCZ/ontos#1394/TechsioCZ/ontos#1397/TechsioCZ/ontos#1398/TechsioCZ/ontos#1411. Všechny odkazy typu app/ jsou Ontos source. Ověřit ADR-0016, aktuální doménové CONTEXT.md a TechsioCZ/ontos#253; při rozporu návrh/HITL, nikoli změna přijaté autority. 

## 2. Konečné leaf tasks
### COM-01-T01 — Najít skutečný module install/activation path, tenant config read a catalog resolution; určit, co existuje v main a co jen v D21 designu. Demo constraint je nepotvrzený.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

### COM-01-T02 — Trace create tenant→install→activate→first request, DB rows/constraints/permissions/workload setup a default catalog/template revisions; identifikovat přesné pořadí a missing trigger.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

### COM-01-T03 — Rozliš platform-published default a tenant override, permitted scope, author/approver/adoption provenance; porovnat owner-code reference vs owner-local materialization, nikoli automatickou tenant SQL kopii.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

### COM-01-T04 — Navrhnout owner-local idempotentní readiness/init operation, concurrency/CAS, exact default version, partial failure/reconcile/readback; nezavádět fake human autora ani generický Core seeder.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

### COM-01-T05 — Vyhodnotit čistý vs existující tenant, deactivate/reactivate, upgrade bez override loss; route výpadek jen dotčené capability; no automatic historical sends.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

### COM-01-T06 — Navrhnout acceptance map pro skutečně aktivované typy, povinná příprava při onboarding vs volitelná konfigurace; žádné požadavky na neaktivované typy.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

## 3. Akceptační cases (proposed, všechny NOT_RUN)
### COM-01-E01
Given Tenant T1 bez ručně vytvořených template rows + schválený platform default
When je provedena odpovídající veřejná owner operace/ověření v přesném scope
Then deterministická přípustná revize; žádný smyšlený author.
**Evidence:** zjistit skutečnou entrypoint/test path/filter/command a assertions; real/substituted boundary, SHA, environment, result. Pro negativní case ověřit nulový neoprávněný write/grant/provider effect. Pro control case ověřit artifact/ledger, nikoli produktový E2E. Pro odložené flow pouze contract example / activation handoff, NOT_RUN a scope rationale.

### COM-01-E02
Given Dvojí současná aktivace
When je provedena odpovídající veřejná owner operace/ověření v přesném scope
Then stejný readiness výsledek bez duplicit.
**Evidence:** zjistit skutečnou entrypoint/test path/filter/command a assertions; real/substituted boundary, SHA, environment, result. Pro negativní case ověřit nulový neoprávněný write/grant/provider effect. Pro control case ověřit artifact/ledger, nikoli produktový E2E. Pro odložené flow pouze contract example / activation handoff, NOT_RUN a scope rationale.

### COM-01-E03
Given Init po částečném timeoutu
When je provedena odpovídající veřejná owner operace/ověření v přesném scope
Then bezpečný readback/retry; no duplicate sends.
**Evidence:** zjistit skutečnou entrypoint/test path/filter/command a assertions; real/substituted boundary, SHA, environment, result. Pro negativní case ověřit nulový neoprávněný write/grant/provider effect. Pro control case ověřit artifact/ledger, nikoli produktový E2E. Pro odložené flow pouze contract example / activation handoff, NOT_RUN a scope rationale.

### COM-01-E04
Given T2 nemá vlastní override
When je provedena odpovídající veřejná owner operace/ověření v přesném scope
Then nesmí použít T1 privátní obsah.
**Evidence:** zjistit skutečnou entrypoint/test path/filter/command a assertions; real/substituted boundary, SHA, environment, result. Pro negativní case ověřit nulový neoprávněný write/grant/provider effect. Pro control case ověřit artifact/ledger, nikoli produktový E2E. Pro odložené flow pouze contract example / activation handoff, NOT_RUN a scope rationale.

## 4. Nejnižší úroveň návrhu a Definition of Done
Dodávka: activation-state matrix, bootstrap contract proposal, template readiness/readback cases. Vedle toho assignment.json, leaf-results.json, owner-contracts.json, policy-options.json, acceptance.json, result.json, review.json. Pro každou skutečnou změnu: affected owner/module, exact files/symbols a public API/event schema/version + caller/receiver/actor/scope/currentness/failure, DB constraints and migration/backfill ownership (nebo no-change rationale), existing vs proposed flow, rollout/rollback, idempotency/recovery and regression cases. Ke každé hypotéze důkaz/kontraevidence nebo přesný blocker. Každou policy alternativu označit PROPOSED s owner, default, permissions, effective revision, in-flight behavior a HITL pokud mění business. Nevyžadovat návrh kódu pro neaktivovaný PARK/LATER scope; pouze handoff. Všechny leaves mají disposition, cases pravdivý result/evidence level a per-product closure relevance bez dema. Jeden primary pass + nezávislé critical review, max jedno cílené doplnění a jeden technický resume; dva pokusy bez nové evidence STOP. Task SEALED (analýza dokončena) nebo konkrétní BLOCKED, nikoli implicitní implementace PASS.
