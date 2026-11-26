<!-- ontos-analysis:template-bootstrap-ownership:AUTH-04:2026-11-25 -->
# AUTH-04 — Counterparty pozvánka, první přístup, resend/revoke/claim

## ZÁVAZNÉ směrování scope po deduplikaci — 26. 11. 2026
**LOCAL_DELTA** — Invitation message template/protected rendering, valid owner proof and pre-verification disclosure only. T04 pouze message handoff, nikoli vlastní claim/revoke lifecycle. Enrollment/grants/claim/ACK a source validity proofs #102; Privacy #32/#33.
Autoritativní [cross-audit-routing.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/control/cross-audit-routing.json). Toto pravidlo superseduje širší historické zadání, nadřazené texty i původní case seznam. Only local IDs may be assigned; přesunutý scope se nikdy znovu neanalyzuje, netestuje, nenavrhuje ani nereviewuje v #38. Handoff není hard wait; vyžaduj kompatibilní fingerprint a konkrétní assertion; PENDING_EXTERNAL / RECEIVED_COMPATIBLE / STALE_OR_MISSING / CONFLICT, nikoli PASS. Žádné zápisy do jiné branch při runu ani autoaktivace PARK/LATER. Demo inaccessible, non-gating. Zachovat skutečné MicroVertical ownership.

**Převzaté IDs:**
- [#102 — root #39](https://github.com/TechsioCZ/ontos-analysis/issues/102) · [`audit/2026-11-circular-dependencies`](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-circular-dependencies) : `AUTH-04-T02`, `AUTH-04-T05`, `AUTH-04-E03`

**Handoff reference (ne další work):** [#102](https://github.com/TechsioCZ/ontos-analysis/issues/102) / root #39 / `audit/2026-11-circular-dependencies`; [#32](https://github.com/TechsioCZ/ontos-analysis/issues/32) / root #12 / `audit/2026-11-privacy-tenant-controls`; [#33](https://github.com/TechsioCZ/ontos-analysis/issues/33) / root #12 / `audit/2026-11-privacy-tenant-controls`

Původní podrobný brief je zachován [v immutable source commitu](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/AUTH-04.md); není samostatně spustitelný.


**Umbrella:** [#38](https://github.com/TechsioCZ/ontos-analysis/issues/38) · **Pracovní větev:** [audit/2026-11-template-bootstrap-ownership](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-template-bootstrap-ownership) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/PROCESS.md)

## 0. Mandát / source routing
**WORKING + OUTPUT** `TechsioCZ/ontos-analysis` na `audit/2026-11-template-bootstrap-ownership`. **SOURCE / READ ONLY** `TechsioCZ/ontos` (přípravná reference [252697d0](https://github.com/TechsioCZ/ontos/commit/252697d09f4182e38005a2d9d6d722ae3f2e4c33); CTRL-01 připne skutečný aktuální main). Produktové `app/verticals`, `app/packages`, `app/apps`, produktové `docs` patří do Ontos source, nikoli analysis cwd. Absence app/ v analysis není nález. Neprovádět žádné zápisy do Ontos souborů, GitHub issues/PR/labels/status/branches, žádný deploy, live efekt, auto-fix nebo destruktivní operace. Bezpečné existující testy pouze v oddělené dočasné kopii; chybějící test popsat, ne implementovat. Neaktivovat projektové přílohy bez souhlasu. 
**PO: agenti nemají a nebudou mít přístup k demu; demo test (provedený/neprovedený) není podmínka uzavření implementovaných Ontos issues, DEV DONE_READY ani Closed/Done.** Demo NOT_RUN/REPORTED_UNVERIFIED, required_for_implementation_closure=false, closure_blocker=false. Žádné čekání na demo. Skutečný FAIL nebo chybějící povinná native acceptance dle aktuálního scope se nezamlčuje. Agent doporučuje, neuzavírá Ontos issues. Audit NOT_STARTED, všechny cases NOT_RUN. 
**ACCEPTED_BY_USER: MicroVertical ownership.** Každý owner drží vlastní data/config, business policy, rozhodnutí, persistence/migrations, events, lifecycle a release boundary; jen versioned public contracts. Žádné cross-owner private import/SQL/migrations/shared business transaction/centrální policy store; Core neutrální identity/authorization/outbox. Oddělit author, approver, initiator, target, executor, tenant adoption. Tenant options PROPOSED v rámci ownera, žádné falešné osoby/approvals nebo bypass práv/privacy. Prověřit blast radius včetně výpadku a upgrade; legitimní dependency nezrušit naslepo. Respektovat TechsioCZ/ontos#253 + aktuální status; PARK/LATER pouze existing boundary a activation handoff, ne future implementation. 
Evidence STATIC_OBSERVED / DESIGN_ONLY / REPORTED_UNVERIFIED / HYPOTHESIS / PROPOSED / EXECUTED_EVIDENCE a test PASS/FAIL/BLOCKED/NOT_RUN/N/A odděleně. Nezaměňovat issue status/PR/fixture za skutečné runtime. Crossref TechsioCZ/ontos-analysis#12 a TechsioCZ/ontos-analysis#1; neduplikovat root causes ani staré evidence bez ověření fingerprintu.

**Task ID:** AUTH-04 · **Závislost:** CTRL-01 (ostatní odkazy jen handoff) · **Output:** `ontos-analysis-output-2026-11-template-bootstrap-ownership/runs/<run_id>/tasks/AUTH-04/` · [branch spec](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/features/AUTH-04.md)

## 1. Cíl, owner a výchozí autorita
**Owner:** Commerce Counterparty invitation/Enrollment; Communications. **Přípravná klasifikace:** DESIGN_ONLY + CURRENT CHECK. Oddělit vydání pozvánky, doručení proofu, account enrollment a skutečné grants.
Source anchors (ověřit skutečný SHA/path/symbol a živý issue status; pokud jde jen o design, označit): TechsioCZ/ontos#326/TechsioCZ/ontos#338/TechsioCZ/ontos#1405/TechsioCZ/ontos#1407/TechsioCZ/ontos#300/TechsioCZ/ontos#1420; TechsioCZ/ontos#253. Všechny odkazy typu app/ jsou Ontos source. Ověřit ADR-0016, aktuální doménové CONTEXT.md a TechsioCZ/ontos#253; při rozporu návrh/HITL, nikoli změna přijaté autority. 

## 2. Konečné leaf tasks
### AUTH-04-T01 — Znovu ověřit aktuální activation status TechsioCZ/ontos#326/TechsioCZ/ontos#1420 a D21 producer; analyzovat pouze již schválenou boundary; žádná aktivace future flow.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

### AUTH-04-T03 — Prověřit template setup a recipient binding před vznikem účtu; nepředpokládat login k odeslání pozvánky ani fake actor; evidence case dle aktuálního scope.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

### AUTH-04-T04 — Zmapovat owner-controlled proof rendering, revoke/expiry/claim, resend eligibility, minimal pre-verification disclosure dle PO TechsioCZ/ontos#1405; žádné intended permissions v textu bez autority.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

### AUTH-04-T06 — Pro future/PARK uvést contract-only test handoff, ne implementační návrh nového invitation lifecycle.
**Výstup leafu:** konkrétní řádek v leaf-results.json (exact refs, owner, current gate/actor, source evidence, impact, disposition, proposed minimum change/no-change, test IDs). Pokud neplatí, doložit proč; žádný silent skip.

## 3. Akceptační cases (proposed, všechny NOT_RUN)
### AUTH-04-E01
Given Recipient bez účtu
When je provedena odpovídající veřejná owner operace/ověření v přesném scope
Then invitation request může být kvalifikován podle owner kontraktu; žádný implicitní grant.
**Evidence:** zjistit skutečnou entrypoint/test path/filter/command a assertions; real/substituted boundary, SHA, environment, result. Pro negativní case ověřit nulový neoprávněný write/grant/provider effect. Pro control case ověřit artifact/ledger, nikoli produktový E2E. Pro odložené flow pouze contract example / activation handoff, NOT_RUN a scope rationale.

### AUTH-04-E02
Given Revoked invitation před send/claim
When je provedena odpovídající veřejná owner operace/ověření v přesném scope
Then stop; template availability není authority.
**Evidence:** zjistit skutečnou entrypoint/test path/filter/command a assertions; real/substituted boundary, SHA, environment, result. Pro negativní case ověřit nulový neoprávněný write/grant/provider effect. Pro control case ověřit artifact/ledger, nikoli produktový E2E. Pro odložené flow pouze contract example / activation handoff, NOT_RUN a scope rationale.

### AUTH-04-E04
Given PARK producer
When je provedena odpovídající veřejná owner operace/ověření v přesném scope
Then žádná runtime aktivace pouhou dostupností šablony.
**Evidence:** zjistit skutečnou entrypoint/test path/filter/command a assertions; real/substituted boundary, SHA, environment, result. Pro negativní case ověřit nulový neoprávněný write/grant/provider effect. Pro control case ověřit artifact/ledger, nikoli produktový E2E. Pro odložené flow pouze contract example / activation handoff, NOT_RUN a scope rationale.

## 4. Nejnižší úroveň návrhu a Definition of Done
Dodávka: invitation ownership and activation map, proof/handoff scenarios. Vedle toho assignment.json, leaf-results.json, owner-contracts.json, policy-options.json, acceptance.json, result.json, review.json. Pro každou skutečnou změnu: affected owner/module, exact files/symbols a public API/event schema/version + caller/receiver/actor/scope/currentness/failure, DB constraints and migration/backfill ownership (nebo no-change rationale), existing vs proposed flow, rollout/rollback, idempotency/recovery and regression cases. Ke každé hypotéze důkaz/kontraevidence nebo přesný blocker. Každou policy alternativu označit PROPOSED s owner, default, permissions, effective revision, in-flight behavior a HITL pokud mění business. Nevyžadovat návrh kódu pro neaktivovaný PARK/LATER scope; pouze handoff. Všechny leaves mají disposition, cases pravdivý result/evidence level a per-product closure relevance bez dema. Jeden primary pass + nezávislé critical review, max jedno cílené doplnění a jeden technický resume; dva pokusy bez nové evidence STOP. Task SEALED (analýza dokončena) nebo konkrétní BLOCKED, nikoli implicitní implementace PASS.

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

V2 má pro explicitně přesměrované IDs/scope přednost před v1. Před assignmentem načti [routing v2](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/control/cross-audit-routing-v2.json) a v1; v2 musí být identický ve všech třech branches. Při mismatch pozastav dotčené duplicity, nikoliv nezávislou práci. #63 přebírá jediný leaf CRT-02-T02 a case CRT-02-C02 z #102 (#39) — invitation-specific binding/readiness a po commitu dostupnost doručení; nejsou nové runnable work items. #63 ověřuje unavailableCounterpartyInvitationProofDeliveryLive, skutečnou alternativní vazbu, owner/operation scope, zachování pending invitation při nedostupném doručení, v jednom template/protected-message journey. Exact požadavky jsou v rows[].routes[].requirement. Mapuj do existujícího local leaf/case, unique assertion pouze jednou, duplicate COVERED_BY s immutable receipt. #102 nadále vlastní enrollment/claim/grant/ACK state a no-future-login; #33 common send/recipient/Privacy/retry. Dřívější v1 transfer z #63 do #102 zůstává. #79 import handoff nyní přímo #14–#18/#22/#23 v branch audit/2026-11-privacy-tenant-controls (ne #39 duplicate import traces). #38 vlastní jen template/protected-message/consumer bootstrap delta. #90 seal 23 local tasks + handoffs, žádná cizí exekuce, PENDING_EXTERNAL není hard wait/PASS. Demo non-gating; Ontos READ ONLY. Žádné nativní relations.
