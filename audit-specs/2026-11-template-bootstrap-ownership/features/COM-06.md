<!-- ontos-analysis:template-bootstrap-ownership:COM-06:2026-11-25 -->
# COM-06 — Privacy eligibility před ověřením adresy a vznikem Party

**Umbrella:** [#38](https://github.com/TechsioCZ/ontos-analysis/issues/38) · **Pracovní větev:** [audit/2026-11-template-bootstrap-ownership](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-template-bootstrap-ownership) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/PROCESS.md)

## 0. Mandát / source routing
**WORKING + OUTPUT** `TechsioCZ/ontos-analysis` na `audit/2026-11-template-bootstrap-ownership`. **SOURCE / READ ONLY** `TechsioCZ/ontos` (přípravná reference [252697d0](https://github.com/TechsioCZ/ontos/commit/252697d09f4182e38005a2d9d6d722ae3f2e4c33); CTRL-01 připne skutečný aktuální main). Produktové `app/verticals`, `app/packages`, `app/apps`, produktové `docs` patří do Ontos source, nikoli analysis cwd. Absence app/ v analysis není nález. Neprovádět žádné zápisy do Ontos souborů, GitHub issues/PR/labels/status/branches, žádný deploy, live efekt, auto-fix nebo destruktivní operace. Bezpečné existující testy pouze v oddělené dočasné kopii; chybějící test popsat, ne implementovat. Neaktivovat projektové přílohy bez souhlasu. 
**PO: agenti nemají a nebudou mít přístup k demu; demo test (provedený/neprovedený) není podmínka uzavření implementovaných Ontos issues, DEV DONE_READY ani Closed/Done.** Demo NOT_RUN/REPORTED_UNVERIFIED, required_for_implementation_closure=false, closure_blocker=false. Žádné čekání na demo. Skutečný FAIL nebo chybějící povinná native acceptance dle aktuálního scope se nezamlčuje. Agent doporučuje, neuzavírá Ontos issues. Audit NOT_STARTED, všechny cases NOT_RUN. 
**ACCEPTED_BY_USER: MicroVertical ownership.** Každý owner drží vlastní data/config, business policy, rozhodnutí, persistence/migrations, events, lifecycle a release boundary; jen versioned public contracts. Žádné cross-owner private import/SQL/migrations/shared business transaction/centrální policy store; Core neutrální identity/authorization/outbox. Oddělit author, approver, initiator, target, executor, tenant adoption. Tenant options PROPOSED v rámci ownera, žádné falešné osoby/approvals nebo bypass práv/privacy. Prověřit blast radius včetně výpadku a upgrade; legitimní dependency nezrušit naslepo. Respektovat TechsioCZ/ontos#253 + aktuální status; PARK/LATER pouze existing boundary a activation handoff, ne future implementation. 
Evidence STATIC_OBSERVED / DESIGN_ONLY / REPORTED_UNVERIFIED / HYPOTHESIS / PROPOSED / EXECUTED_EVIDENCE a test PASS/FAIL/BLOCKED/NOT_RUN/N/A odděleně. Nezaměňovat issue status/PR/fixture za skutečné runtime. Crossref TechsioCZ/ontos-analysis#12 a TechsioCZ/ontos-analysis#1; neduplikovat root causes ani staré evidence bez ověření fingerprintu.

**Task ID:** COM-06 · **Závislost:** CTRL-01 (ostatní odkazy jen handoff) · **Output:** `ontos-analysis-output-2026-11-template-bootstrap-ownership/runs/<run_id>/tasks/COM-06/` · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/features/COM-06.md)

## 1. Cíl, owner a výchozí autorita
**Owner:** Privacy; Auth/recipient source owner; Communications. **Přípravná klasifikace:** DESIGN_ONLY + STATIC anchor. Doložit relevantní scope bez umělé identity a bez konstantního ALLOWED.
Source anchors (ověřit skutečný SHA/path/symbol a živý issue status; pokud jde jen o design, označit): TechsioCZ/ontos#1396/TechsioCZ/ontos#1406/TechsioCZ/ontos#555–TechsioCZ/ontos#563/TechsioCZ/ontos#1322/TechsioCZ/ontos#1336; TechsioCZ/ontos-analysis#22/TechsioCZ/ontos-analysis#32/TechsioCZ/ontos-analysis#33. Všechny odkazy typu app/ jsou Ontos source. Ověřit ADR-0016, aktuální doménové CONTEXT.md a TechsioCZ/ontos#253; při rozporu návrh/HITL, nikoli změna přijaté autority. 

## 2. Konečné leaf tasks
### COM-06-T01 — Trace generic/source Processing Eligibility Reads, runtime authority wiring a supported consumers; znovu zkontrolovat TechsioCZ/ontos#1396's historical AUTHORITY_UNAVAILABLE and DENIED mapping proti actual SHA.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

### COM-06-T02 — Rozliš Auth identifier control vs canonical Party Contact Point; source asserted locator jen kvalifikovaný evidence reference, ne identita či právní základ.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

### COM-06-T03 — Map Tenant/Controller/Purpose Version/Activity/subject/channel data; přesné owner-provided facts a currentness/last stoppable boundary; žádný universal consent prerequisite.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

### COM-06-T04 — Prověřit three-way ALLOWED/NOT_ALLOWED/INDETERMINATE a oddělené permission denial/unavailable; false deny při chybějící konfiguraci neukrývat.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

### COM-06-T05 — Navrhnout veřejný versioned cross-owner contract a minimální source onboarding metadata; změna Privacy právního modelu pouze HITL, reuse TechsioCZ/ontos-analysis#12 findings.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

### COM-06-T06 — Test design: pre-Party, shared email, marketing withdrawal unrelated purpose, relevant restriction, authority outage, permission revoke a queued recheck.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

## 3. Akceptační cases (proposed, všechny NOT_RUN)
### COM-06-E01
Given Source-bound pre-Party recipient s doloženým přesným scope
When je provedena odpovídající veřejná owner operace/ověření v přesném scope
Then skutečné owner eligibility, žádná fake Party.
**Evidence:** zjistit skutečnou entrypoint/test path/filter/command a assertions; real/substituted boundary, SHA, environment, result. Pro negativní case ověřit nulový neoprávněný write/grant/provider effect. Pro control case ověřit artifact/ledger, nikoli produktový E2E. Pro odložené flow pouze contract example / activation handoff, NOT_RUN a scope rationale.

### COM-06-E02
Given Stejný e-mail druhé identity
When je provedena odpovídající veřejná owner operace/ověření v přesném scope
Then nepřevzít cizí ALLOWED.
**Evidence:** zjistit skutečnou entrypoint/test path/filter/command a assertions; real/substituted boundary, SHA, environment, result. Pro negativní case ověřit nulový neoprávněný write/grant/provider effect. Pro control case ověřit artifact/ledger, nikoli produktový E2E. Pro odložené flow pouze contract example / activation handoff, NOT_RUN a scope rationale.

### COM-06-E03
Given Privacy UNAVAILABLE
When je provedena odpovídající veřejná owner operace/ověření v přesném scope
Then no handoff s indeterminate/typed unavailable, ne fabricated deny.
**Evidence:** zjistit skutečnou entrypoint/test path/filter/command a assertions; real/substituted boundary, SHA, environment, result. Pro negativní case ověřit nulový neoprávněný write/grant/provider effect. Pro control case ověřit artifact/ledger, nikoli produktový E2E. Pro odložené flow pouze contract example / activation handoff, NOT_RUN a scope rationale.

### COM-06-E04
Given Relevantní revoke před handoffem
When je provedena odpovídající veřejná owner operace/ověření v přesném scope
Then stop; již provedený handoff se nepřepíše.
**Evidence:** zjistit skutečnou entrypoint/test path/filter/command a assertions; real/substituted boundary, SHA, environment, result. Pro negativní case ověřit nulový neoprávněný write/grant/provider effect. Pro control case ověřit artifact/ledger, nikoli produktový E2E. Pro odložené flow pouze contract example / activation handoff, NOT_RUN a scope rationale.

## 4. Nejnižší úroveň návrhu a Definition of Done
Dodávka: eligibility scope matrix, runtime call path, typed result contract proposal. Vedle toho assignment.json, leaf-results.json, owner-contracts.json, policy-options.json, acceptance.json, result.json, review.json. Pro každou skutečnou změnu: affected owner/module, exact files/symbols a public API/event schema/version + caller/receiver/actor/scope/currentness/failure, DB constraints and migration/backfill ownership (nebo no-change rationale), existing vs proposed flow, rollout/rollback, idempotency/recovery and regression cases. Ke každé hypotéze důkaz/kontraevidence nebo přesný blocker. Každou policy alternativu označit PROPOSED s owner, default, permissions, effective revision, in-flight behavior a HITL pokud mění business. Nevyžadovat návrh kódu pro neaktivovaný PARK/LATER scope; pouze handoff. Všechny leaves mají disposition, cases pravdivý result/evidence level a per-product closure relevance bez dema. Jeden primary pass + nezávislé critical review, max jedno cílené doplnění a jeden technický resume; dva pokusy bez nové evidence STOP. Task SEALED (analýza dokončena) nebo konkrétní BLOCKED, nikoli implicitní implementace PASS.
