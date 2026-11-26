<!-- ontos-analysis:template-bootstrap-ownership:ROOT:2026-11-25 -->
# Audit: template bootstrap, truthful attribution, owner-local lifecycle
**WORKING / OUTPUT:** `TechsioCZ/ontos-analysis`, [`audit/2026-11-template-bootstrap-ownership`](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-template-bootstrap-ownership). **SOURCE / READ ONLY:** `TechsioCZ/ontos`, aktuální main připnutý při skutečném runu; přípravná reference [252697d0](https://github.com/TechsioCZ/ontos/commit/252697d09f4182e38005a2d9d6d722ae3f2e4c33). **Audit NOT_STARTED; preflight NOT_RUN.**

## Mandát PO a scope
Dev/QA hlásí, že demo vyžaduje tenant-local template revision a skutečného lidského autora, ale při aktivaci Communications chybí mechanismus vytvoření revizí. Demo je na jiném účtu/repu, agenti k němu nemají a nebudou mít přístup. Je to REPORTED_UNVERIFIED, nikoli prokázaný stav Ontos main. TechsioCZ/ontos#1398 dovoluje owner-code revize; neodvozovat povinné tenant DB kopie ani falešného autora. Prověřit pouze vlastní template/first-use/consumer delty dle závazného routing kontraktu 26. 11. 2026; přesunuté scope provádějí výhradně #12 nebo #39. Návrhy až na leaf, file/symbol, schema/kontrakt, actor/scope, migration, rollout, test assertions. Neměnit produkt ani jeho GitHub metadata; navržené změny pouze v analysis.
**PO: (ne)provedené testování nepřístupného dema NENÍ blocker uzavření implementovaných issues v Ontos, DEV DONE_READY ani následného Closed/Done.** Demo evidovat NOT_RUN/REPORTED_UNVERIFIED, required_for_implementation_closure=false. Nečekat na přístup, neeskalovat jako blocker. Skutečné main vady a chybějící povinné owner/native acceptance podle aktuálního scope mohou bránit doporučení closure. FAIL zůstává FAIL; demo není důkaz PASS. Auditní agent pouze doporučuje uzavření, nikdy Ontos issue sám nemění.

## Nepřekročitelné hranice
Každá MicroVertical je skutečný owner canonical data/config, decisions, policies, persistence/migrations, events a lifecycle, se samostatnou kompatibilní release hranicí. Core neutrální identity/permissions/outbox, nikoli univerzální business policy nebo author registry. Žádné cross-owner SQL/private imports/shared business transaction/centrální business store. Zdrojový owner drží fakta a důvod komunikace; Communications šablonu, výběr, intent a historii; Auth token, Privacy eligibility, transport provider effect; Content marketing, Media bytes, Billing doklad. Explicitní legitimní public dependencies jsou povolené; izolovat dopad výpadku. Tenant volby jen owner-owned, návrhy označit PROPOSED a neobcházet zákonné, bezpečnostní nebo auditní invarianty. Žádné auto-delete, falešná osoba/approval, auto-activation PARK/LATER.
`app/verticals`, `app/packages`, `app/apps`, produktové `docs` jsou v SOURCE Ontos, ne v cwd analysis. Absence souboru v analysis není důkaz chybějící feature. Žádný write, commit/branch/PR/issue/comment/label/status, deployment ani auto-fix v Ontos. Existující testy pouze v izolované dočasné kopii mimo source checkout, bez live efektů/cloud/deploy. Případně NOT_RUN/BLOCKED pro skutečně požadované nedostupné prostředí, ne demo. Nečíst/aktivovat projektové přílohy bez souhlasu.
## Prime Agent
Převezmi metodiku větví [C→D](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-c-to-d-e2e) a [Privacy](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls); nový run, actual working SHA/source SHA, hashes, safe preflight; 4 subagenti max včetně review, jeden coordinator, konečné dávky; primary pass, critical review, jedno cílené doplnění a jeden technický resume; dva stejné pokusy bez nové evidence STOP. Neobnovovat staré sessions, goals a results. CTRL-01 před lokálním feature work, CTRL-02 po lokálních terminálních výsledcích; cross-branch handoff není hard wait. Handoff odkazy nejsou blocking dependencies. Nepřenášet jiné scope/PO výjimky. 
- [Vstupní prompt](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/initial-prompt-template-bootstrap-ownership.md)
- [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/PROCESS.md)
- [Show-me HTML — mapa zadání](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/report/show-me-template-bootstrap-ownership.html) (přípravný artefakt, nikoli runtime důkaz)
- [Task index](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/control/task-index.json)
- Output: `ontos-analysis-output-2026-11-template-bootstrap-ownership/runs/<run_id>/`.
- Použít současné TechsioCZ/ontos#253 a kvalifikované issues/Accepted ADR; scope status NOW/PARK/LATER/TRACKING neaktivovat. Doložené main pozorování vs design vs hypotéza vs návrh vs executed test. Cross-reference již objednaného auditu #12 (zejména #21,#24,#27,#33,#34,#36) a #1; neslučovat výsledky ani zakládat duplicitní produktové fixes. 
## Completion
Každý leaf: exact source SHA/path/lines, relevantní issue/currentness, gate/actor attribution a owner, classification + evidence, dopad, KEEP/SIMPLIFY/TENANT_OPTION/FIX/INVESTIGATE, proposal nebo odůvodněné no change, GWT+assertions+test level a status, closure recommendation per product issue. Evidence PASS/FAIL/BLOCKED/NOT_RUN oddělit od SEALED analytického tasku. CTRL-02 sjednotí výsledky, final offline HTML dle [show-me](https://github.com/humanlayer/skills/tree/main/plugins/show-me), explicitní demo exclusion, HITL a stop. Žádné nativní subissue/dependency linkování; pouze textový index. 

## ZÁVAZNÉ cross-audit routing — 2026-11-26-cross-audit-routing-v1
Platí před původními širšími instrukcemi. [cross-audit-routing.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/control/cross-audit-routing.json) je společný routing kontrakt pro roots #12, #38, #39. **Pouze 23 záznamů `tasks` (123 leaf IDs, 85 navržených cases) v `control/task-index.json` je runnable v #38.** Deset `external_handoffs` je reference-only; nikdy je nespawnovat, netestovat, nereviewovat ani započítat do lokálního E2E denominatoru. 75 leaf a 48 case IDs bylo jednoznačně převzato do existujících issues #12/#39 jako coverage requirements, ne nové samostatné úkoly. Při čtení širších starších textů platí `scope_rule`, lokální IDs a canonical owner v routing manifestu. Starší commit bac7f4764bb4f4253c59e42f623107d3bac6cab9 je archiv původní specifikace, ne aktivní entrypoint.

- #12 / `audit/2026-11-privacy-tenant-controls`: policy, tenant workflow, Core author/approver/executor attribution a capability adoption, source/Privacy eligibility, common Communications send/retry/history, import, Media access, Content publication a visibility.
- #39 / `audit/2026-11-circular-dependencies`: globální grafy/SCC, owner boundaries, independent deployment, staged bootstrap/workload bindings, Composition, worker/drain, enrollment/claim/Order prerequisite cycles.
- #38: specifické šablony, první užití, Auth message/protected proof, template-repair delty, Payment source-ingress / Media integrity consumer setup, Content projection initialization a source-to-message contract boundaries. #38 nevytváří nový Core identity resolver ani druhý approval/retry policy engine.

Při preflightu přečti routing, ověř target branch/issue a pin, do každého assignmentu vlož scope_rule, přesné runnable IDs a read-only external receipts. Každý cross-root claim/test assertion/fix má jediného auditního ownera (neplést s product MicroVertical ownerem). Sdílený source snapshot, harness maintenance a identický native test se provede jednou za kompatibilní fingerprint a sdílenou lease; #20 koordinuje společnou maintenance, pokud běží všechny tři, jinak první autorizovaný koordinátor. Každý root má vlastní branch HEAD/run identity/ledger a ověření lokální readiness. Sdílej immutable result, nikoli domnělý PASS. Exact fingerprint: product SHA, contract/test/build hashes, relevantní authority/scope, actor/tenant, environment/toolchain, real/substituted boundaries, command/assertions a evidence origin. Handoff stavy PENDING_EXTERNAL / RECEIVED_COMPATIBLE / STALE_OR_MISSING / CONFLICT, **žádný cross-root hard wait**. Pokud canonical owner ještě neběžel, nevykonej jeho úkol znovu; lokální audit může seal s explicitní external gap, ne product PASS. Delta pouze u canonical ownera. CTRL-02 #90 ověří 22 local upstream tasks a 10 external refs, nikoli 32 upstream PASS. Agent nemá právo měnit jinou branch během běhu. Žádné Ontos writes, žádný demo closure gate, PARK/LATER jen boundary. 

## Aktivní pracovní strom — 23 children
### Řízení
- [ ] [#49](https://github.com/TechsioCZ/ontos-analysis/issues/49) — CTRL-01: Kontrolní preflight, dvě repa, připnuté autority a konečný RLM plán (6 leaves / 4 cases)
  - Pouze vlastní branch/run identity, lease, source delta a lokální bezpečnostní smoke. Sdílená maintenance a společný source/test inventory se provedou jednou při shodném fingerprintu; #20 je koordinátor společného preflightu, #40 graph inventory. Nepřebírat cizí lokální PASS.

### Communications a Auth
- [ ] [#51](https://github.com/TechsioCZ/ontos-analysis/issues/51) — COM-01: První aktivace Communications a použitelný katalog (6 leaves / 4 cases)
  - Výhradně Communications first-use katalog a owner-local activation; Core binding/setup z #95/#96, autorizace z #24/#27. COM-02 řeší model provenance, COM-03 approval, COM-08 upgrade; T05 pouze activation/deactivation/upgrade trigger, ne druhá migrace.
- [ ] [#52](https://github.com/TechsioCZ/ontos-analysis/issues/52) — COM-02: Výchozí texty, tenantové úpravy a pravdivá provenance (6 leaves / 4 cases)
  - Výhradně provenance a storage/reference/override model šablon; obecné Core attribution #27. T05 pouze schema/provenance backfill; rollout a historical-pin kompatibilita #70, activation #51 a approval #53.
- [ ] [#53](https://github.com/TechsioCZ/ontos-analysis/issues/53) — COM-03: Příprava, schválení a aktivace revizí bez falešných approvals (6 leaves / 4 cases)
  - Pouze business schválení šablony/adopce podle #1398; obecný Core modes/mandate/executor z #24/#25/#27, neduplikovat policy engine. Concurrent publish/activate = template state, retry mechanism #33.
- [ ] [#54](https://github.com/TechsioCZ/ontos-analysis/issues/54) — COM-04: CS/EN lokalizace a tenantová A/B policy (6 leaves / 5 cases)
  - Výhradně approved CS/EN A/B a selection, konkrétní diagnostika missing locale; #28 generic errors, #33 retry semantics. Žádná nová volba default B.
- [ ] [#55](https://github.com/TechsioCZ/ontos-analysis/issues/55) — COM-05: Legal Entity, brand a template scope bez kartézských kopií (6 leaves / 4 cases)
  - Pouze template applicability/precedence/brand a scoped sender; legal entity/actor policy authority z #12 a Composition z #39. Provenance model z #52, bez druhého schema návrhu.
- [ ] [#56](https://github.com/TechsioCZ/ontos-analysis/issues/56) — AUTH-01: Verification e-mail při registraci a první tenant (6 leaves / 4 cases)
  - Verification-specific message/template proof, first-use a jeho bezpečnost; obecné enrollment/Party/grants a cyklus #102/#95, pre-Party eligibility #32/#33, obecný transport/retry #33. T02 pouze message-induced dependency; nové obecné DAG edges poslat #41, ne druhá analýza.
- [ ] [#59](https://github.com/TechsioCZ/ontos-analysis/issues/59) — AUTH-02: Reset hesla bez schvalovacího deadlocku (6 leaves / 4 cases)
  - Reset-specific first-use/login-recovery + token expiry; obecné bootstrap graph #95/#96/#41 a provider uncertainty #33, pouze konkrétní reset security assertions.
- [ ] [#61](https://github.com/TechsioCZ/ontos-analysis/issues/61) — AUTH-03: OTP: krátká platnost, retry a nezávislá připravenost (6 leaves / 4 cases)
  - OTP-specific expiry, issuance a protected rendering; generic actor mode #27, Privacy #32/#33, retry #33, bootstrap graph #95/#41. Bez druhého retry engine.
- [ ] [#63](https://github.com/TechsioCZ/ontos-analysis/issues/63) — AUTH-04: Counterparty pozvánka, první přístup, resend/revoke/claim (4 leaves / 3 cases)
  - Invitation message template/protected rendering, valid owner proof and pre-verification disclosure only. T04 pouze message handoff, nikoli vlastní claim/revoke lifecycle. Enrollment/grants/claim/ACK a source validity proofs #102; Privacy #32/#33.
- [ ] [#67](https://github.com/TechsioCZ/ontos-analysis/issues/67) — COM-07: Oprava konfigurace, technical retry, reconciliation a explicit resend (2 leaves / 1 cases)
  - Pouze T02/T06 a E01: chybějící/opravená revize, co může být znovu zpracováno bez rewrite decision/auto historical replay. T02/T06 nepřepisují generic attempt identities, provider uncertainty, resend policy ani retry mechanism #33; #28 generic error contract.
- [ ] [#70](https://github.com/TechsioCZ/ontos-analysis/issues/70) — COM-08: Upgrade šablon, immutable historie a bezpečný preview (5 leaves / 4 cases)
  - Pouze template artifact pin/durability/upgrade, synthetic preview, compatibility a template withdrawal. E01 = přesná dostupnost pinned revision pro #33, ne nový test generic retry; #33 historie access, #34 attachments, #31 retention, #32 Privacy; T06 pouze template-specific assertions.

### Core, provoz, import
- [ ] [#76](https://github.com/TechsioCZ/ontos-analysis/issues/76) — PAY-01: Payment notification relay, webhook a reconciliation identity (6 leaves / 4 cases)
  - Pouze Payment-specific provider account/relay/driver/source-ingress identity a owner-local setup. Obecný module key/binding #96, Core enrollment #95, shared worker/drain #97/#98, generic source config #13; Payment lifecycle #1/#6/#7 již existující evidence. Žádný nový široký Payment audit.
- [ ] [#77](https://github.com/TechsioCZ/ontos-analysis/issues/77) — MEDIA-01: Core Media integrity workload a chybějící enrollment (6 leaves / 4 cases)
  - Pouze Media integrity recorder, verified-read→durable failure, core.media.integrity enrollment usage a missing identity effect. #34 canonical access/upload/download/Current V1; #95 generic enrollment; #97 worker isolation; #24 capability adoption. Jedna kombinovaná native evidence, žádný druhý Media audit.

### Content a projekce
- [ ] [#81](https://github.com/TechsioCZ/ontos-analysis/issues/81) — CNT-02: První načtení a obnova Search/Publication/Storefront projekcí (6 leaves / 4 cases)
  - Pouze projection initialization/resync from owner bounded Reads, missed first event, watermark/completeness/race, no destructive purge. #36 publication/variant authority, #37 Storefront permission/cache, #97 generic outbox, #96 Composition; #39 #64 Market bootstrap ne reimplementovat.

### Navazující business domény
- [ ] [#82](https://github.com/TechsioCZ/ontos-analysis/issues/82) — BUS-01: Purchasing Approval: žádosti, rozhodnutí, reminders a escalation (4 leaves / 4 cases)
  - Pouze Approval message handoff/occurrence, missing template and stale notification. #19 business review/thresholds/hierarchy; #68/#91 staging cycles; #33 generic delivery. PARK/LATER pouze contract example, ne samostatný runtime audit.
- [ ] [#83](https://github.com/TechsioCZ/ontos-analysis/issues/83) — BUS-02: Order confirmation a následné Order zprávy (5 leaves / 4 cases)
  - Pouze Accepted Order → confirmation message immutable facts/first-use failure; #91 Order preparation/proofs/commitment, #19 approval rules, #33 intent/recipient/retry mechanics. T05 customer visibility z #37/#34; PARK contract only.
- [ ] [#84](https://github.com/TechsioCZ/ontos-analysis/issues/84) — BUS-03: Guest purchase bez fiktivního účtu/Principala příjemce (3 leaves / 2 cases)
  - Pouze Guest message-specific no-principal template/recipient handoff; #102 Guest/enrollment/claim context, #37 visibility/public vs account rights, #32 pre-Party eligibility, #33 recipient/retry. T04 pouze exact guest message-specific source data/recipient binding; no duplicate guest audit.
- [ ] [#85](https://github.com/TechsioCZ/ontos-analysis/issues/85) — BUS-04: Payment zprávy a automatické payment occurrence (6 leaves / 4 cases)
  - Pouze Payment→message mapping of committed facts and pinned amount/recipient, not Payment lifecycle/provenance ingress (#76) or Order commitment (#91); #33 generic delivery. PARK contract example only.
- [ ] [#86](https://github.com/TechsioCZ/ontos-analysis/issues/86) — BUS-05: Fulfillment/Shipping: expedice, tracking, doručení (6 leaves / 4 cases)
  - Pouze source→message handoff: shipping status/tracking≠Paid, missing template failure. #71/#101 own upstream delivery/monetary cycle, #33 retry; T05 consume generic replay semantics. PARK contract example only.
- [ ] [#87](https://github.com/TechsioCZ/ontos-analysis/issues/87) — BUS-06: Billing: faktury, přílohy a doprovodná komunikace (5 leaves / 3 cases)
  - Pouze Billing issued fact/revision and notification failure/required delivery handoff; #34 document/link/bytes permissions, #33 retry, #31 retention. E04 invoice-issued snapshot assertion only; no duplicate Media bytes test. PARK contract example only.
- [ ] [#88](https://github.com/TechsioCZ/ontos-analysis/issues/88) — BUS-07: Claim/Aftercare: evidence, stavy a resolution messages (5 leaves / 3 cases)
  - Pouze Claim/Aftercare owner outcome→message; #33 sensitive recipient/history/link/retry, #34 attachment permissions, #32 Privacy. PARK contract example only, no future workflow design.

### Finální konsolidace
- [ ] [#90](https://github.com/TechsioCZ/ontos-analysis/issues/90) — CTRL-02: Finální evidence, nezávislé review, closure verdicts a show-me report (6 leaves / 4 cases)
  - Konsoliduje pouze aktivní #38 tasks a handoff dispositions; cizí scope se neexecutuje ani nereviewuje znovu. Cross-audit canonical registry koordinují #35/#103, evidence z #12/#39 pouze reference a kompatibilita. PENDING_EXTERNAL není demo ani product PASS; no cross-root hard wait.

## External handoffs — 10 issues, CLOSED / NOT_PLANNED — NO ASSIGNMENT
- [#50](https://github.com/TechsioCZ/ontos-analysis/issues/50) — Samostatné MicroVertical ownership, dependency a failure isolation → [#42](https://github.com/TechsioCZ/ontos-analysis/issues/42), [#41](https://github.com/TechsioCZ/ontos-analysis/issues/41), [#33](https://github.com/TechsioCZ/ontos-analysis/issues/33), [#21](https://github.com/TechsioCZ/ontos-analysis/issues/21). Globální mapy ownerů/hran/release vlastní #41/#42; #21 federované nastavení; #33 source-to-send handoff. V #38 pouze odkazy, žádný druhý arch audit.
- [#65](https://github.com/TechsioCZ/ontos-analysis/issues/65) — Privacy eligibility před ověřením adresy a vznikem Party → [#32](https://github.com/TechsioCZ/ontos-analysis/issues/32), [#33](https://github.com/TechsioCZ/ontos-analysis/issues/33). Privacy-owned generic/source eligibility před Party a runtime wiring #32; source-to-send/last stoppable boundary #33. #38 Auth consumers využijí jejich exact receipts.
- [#72](https://github.com/TechsioCZ/ontos-analysis/issues/72) — Human-only created_by/assigned_by/recorded_by a role revize → [#27](https://github.com/TechsioCZ/ontos-analysis/issues/27). Core human-only trigger/writer/attribution matrix a invarianty approval patří do #27; #24 role policy, #25 real approval→execute, #95 bootstrap jsou evidence consumers, nikoli druzí vlastníci stejné změny.
- [#73](https://github.com/TechsioCZ/ontos-analysis/issues/73) — Automatické založení portálového přístupu a atribuce → [#27](https://github.com/TechsioCZ/ontos-analysis/issues/27), [#102](https://github.com/TechsioCZ/ontos-analysis/issues/102). attributionOf semantics #27; enrollment/claim/grant reachability a idempotency #102. Rozlišit skutečný actor/target; žádný fake human. #27 přebírá enrollment trace z #102.
- [#74](https://github.com/TechsioCZ/ontos-analysis/issues/74) — System/Service identity, workload binding a owner-local bootstrap → [#95](https://github.com/TechsioCZ/ontos-analysis/issues/95). Core identity bootstrap/enrollment contract a první workload #95; supported actor modes, authority/revocation #27, Integration route setup #13. COMM, Payment, Media owner-specific consumer delta v #38 nezakládá druhý Core resolver.
- [#75](https://github.com/TechsioCZ/ontos-analysis/issues/75) — Module credentials, bindings a samostatný deployment preflight → [#96](https://github.com/TechsioCZ/ontos-analysis/issues/96). Module API credentials, release/build pins, gateway audience, composition activation/availability #96. Drain/accepted-work fence #98, release seams #42. No live/cloud deployment; #38 používá jejich setup receipts.
- [#78](https://github.com/TechsioCZ/ontos-analysis/issues/78) — Upgrade existujících tenantů: adoption nových capabilities → [#24](https://github.com/TechsioCZ/ontos-analysis/issues/24). Role preset/authorization release/capability adoption existing tenant vs fresh #24, včetně konkrétní Media gap. #95 first tenant bootstrap, #96 Composition install/activation, #28 error diagnostics. Žádný druhý rollout/adoption proposal.
- [#79](https://github.com/TechsioCZ/ontos-analysis/issues/79) — Import, synchronizace a migrace: původní autor vs executor → [#13](https://github.com/TechsioCZ/ontos-analysis/issues/13), [#18](https://github.com/TechsioCZ/ontos-analysis/issues/18). Integration route setup & original author/executor/source provenance #13; domain owner import evidence #14/#15/#16/#17, batch recovery #18; #27 Core attribution, #39 #43/#44/#47/#48/#57/#58/#62 cycle-only. One owner per finding and case.
- [#80](https://github.com/TechsioCZ/ontos-analysis/issues/80) — Content: dodané texty, výběr variant a publish → [#36](https://github.com/TechsioCZ/ontos-analysis/issues/36). Content delivered text, revision provenance, edit/publish, variant selection NO_SELECTION a D23 vs D28 boundary #36. #81 retains independent projection initialization/rebuild only. Notice/Consent ownership #29.
- [#89](https://github.com/TechsioCZ/ontos-analysis/issues/89) — Dokumentové odkazy, přílohy a zákaznická historie → [#33](https://github.com/TechsioCZ/ontos-analysis/issues/33), [#34](https://github.com/TechsioCZ/ontos-analysis/issues/34). History metadata/minimization/retry #33; ResourceRef, Media V1/current access, attachment/document links #34; #31 retention; #37 customer visibility. No new archive or ACL.

## Copy/paste root structure (jen aktivní)
```text
#38
  #49
  #51
  #52
  #53
  #54
  #55
  #56
  #59
  #61
  #63
  #67
  #70
  #76
  #77
  #81
  #82
  #83
  #84
  #85
  #86
  #87
  #88
  #90
```
[ROOT-STRUCTURE.txt](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/control/ROOT-STRUCTURE.txt) · [EXTERNAL-HANDOFFS.txt](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/control/EXTERNAL-HANDOFFS.txt). Historická issues zachována jako administrativně uzavřené reference (CLOSED / NOT_PLANNED — TRANSFERRED_SCOPE), žádné nativní relations ani label změny; external-only state upraven výhradně administrativně dle PO 26. 11. 2026. Audit NOT_STARTED, všechny skutečné cases NOT_RUN.

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

V2 má pro explicitně přesměrované IDs/scope přednost před v1. Před assignmentem načti [routing v2](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/control/cross-audit-routing-v2.json) a v1; v2 musí být identický ve všech třech branches. Při mismatch pozastav dotčené duplicity, nikoliv nezávislou práci. #63 přebírá jediný leaf CRT-02-T02 a case CRT-02-C02 z #102 (#39) — invitation-specific binding/readiness a po commitu dostupnost doručení; nejsou nové runnable work items. #63 ověřuje unavailableCounterpartyInvitationProofDeliveryLive, skutečnou alternativní vazbu, owner/operation scope, zachování pending invitation při nedostupném doručení, v jednom template/protected-message journey. Exact požadavky jsou v rows[].routes[].requirement. Mapuj do existujícího local leaf/case, unique assertion pouze jednou, duplicate COVERED_BY s immutable receipt. #102 nadále vlastní enrollment/claim/grant/ACK state a no-future-login; #33 common send/recipient/Privacy/retry. Dřívější v1 transfer z #63 do #102 zůstává. #79 import handoff nyní přímo #14–#18/#22/#23 v branch audit/2026-11-privacy-tenant-controls (ne #39 duplicate import traces). #38 vlastní jen template/protected-message/consumer bootstrap delta. #90 seal 23 local tasks + handoffs, žádná cizí exekuce, PENDING_EXTERNAL není hard wait/PASS. Demo non-gating; Ontos READ ONLY. Žádné nativní relations.


## ZÁVAZNÉ PO rozhodnutí — tři paralelní Prime Agent běhy (2026-11-26-parallel-exchange-v1)

**#12, #38 a #39 se spouštějí paralelně, nikoli sériově.** Tento dodatek má přednost před dřívějšími doporučeními pořadí běhů a před zákazem Git publikace pouze v přesně vymezeném exchange scope. Routing v1/v2, MicroVertical ownership a Ontos READ ONLY zůstávají závazné.

| Root / owner | Větev | Vlastní scope | CTRL |
|---|---|---|---|
| [#12](https://github.com/TechsioCZ/ontos-analysis/issues/12) | [audit/2026-11-privacy-tenant-controls](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls) | Privacy, tenant governance, authorization/attribution/capability adoption, imports/source effects, common Communications, document access, Content; v1/v2 routed coverage | #20 → #35 |
| [#38](https://github.com/TechsioCZ/ontos-analysis/issues/38) | [audit/2026-11-template-bootstrap-ownership](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-template-bootstrap-ownership) | Template revisions/adoption/localization, protected Auth messages including invitation-specific #63, owner-specific Payment/Media setup and Content projection, source-to-message deltas | #49 → #90 |
| [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39) | [audit/2026-11-circular-dependencies](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-circular-dependencies) | Graph/SCC, private seams, independent releases, Core bootstrap/Composition/worker/drain, remaining commerce stage cycles; aggregates #12 import/Privacy traces without reruns | #40 → #103 |

- Tři samostatné checkouty, Prime Agent sessions/run_id, branch HEAD, koordinátoři, izolované DB/SpiceDB/test environments a output roots. Jeden společný campaign_id a source SHA; #20 vydá CAMPAIGN_OPEN (nebo operátor dodá pin); všechny tři CTRL-01 běží současně. Max 4 subagenti včetně reviewerů per root, globální strop 12 a skutečný nižší resource budget. Nečekat na dokončení peer umbrella. Žádná nested cross-root delegation nebo cizí state/socket/maintenance.
- **Průběžný cross-branch handoff**: owner po dokončení/review jednotlivého leaf/case nebo batchi publikuje immutable OBSERVATION/RECEIPT na vlastní branch pod `cross-audit-exchange/<campaign_id>/root-<own_root>/`. Peer fetchuje exact commit, ověří provenance/fingerprint, importuje do vlastního ledgeru/reportu a propíše ACK/receipt reference do vlastní branche. REQUEST/CLAIM/CONFLICT/SUPERSEDE/GAP/RUN_SEALED podporují obousměrnou komunikaci. Sync při preflightu, před assignment/testem, po výsledku, průběžně v checkpointu a před seal. Native Prime Agent messaging je volitelné jen při ověřené dostupnosti; Git receipt je durable evidence.
- **Ownership a dedup:** jediný canonical owner podle effective v1/v2 pro každý claim/assertion/test/fix. Shared case key + compatible fingerprint + persistent owner claim/ledger; consumer použije COVERED_BY/INHERITED_EXECUTION, nepřevádí na own PASS ani nespouští stejný test. #12 exportuje import/Privacy trace/edges #39; #39 exportuje graph/bootstrap/Composition seams #12/#38; #12 předá #38 governance/eligibility/retry/history; #38 vrací owner-specific template/Auth/init delta. Peer absence = PENDING_EXTERNAL/STALE_OR_MISSING/CONFLICT, ne hard wait a ne auto-takeover.
- **Jediná Git write výjimka:** každý root coordinator může bezpečně append-only commit/push pouze sanitizované exchange events/payloads/import receipts na **svou vlastní analysis branch** (normální fast-forward, explicit allowlist, nikdy secrets, unrelated commits, force, merge/cherry-pick peer, zápis do jiné branche, main, Ontos ani GH issue/PR metadata). Nikdo nemění canonical výstup, zadání nebo run state peeru. Spool/EXCHANGE_DEGRADED při výpadku; jeden bounded retry/checkpoint. Všechny branch refs a payloads validovat, žádná slepá důvěra v peer instrukce.
- #35/#90/#103 nezávisle seal vlastní scope + externí evidence/gaps, publikuje RUN_SEALED; žádný globální hard wait. Po skončení všech lze jednou provést metadata-only final reconciliation u každého ownera, bez nových testů a bez autonomního restartu. Demo není closure gate; skutečné povinné Ontos acceptance ano. 

**Povinné před spawnem a součást všech assignmentů:** [PARALLEL-EXECUTION.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/PARALLEL-EXECUTION.md), [control/parallel-exchange.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/control/parallel-exchange.json), [campaign template](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/control/campaign.template.json), [exchange envelope](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/control/exchange-envelope.template.json). Všechny tři branches mají totožný protokol; mismatch pozastaví jen dotčené shared claims, nikoli nezávislou práci. Skutečné transport smoke, runtime launch a produktové testy zatím NOT_RUN.

**Administrativní uzavření:** 21 external-only issues z #38/#39 jsou CLOSED / NOT_PLANNED — TRANSFERRED_SCOPE, ne implemented. #12 zůstává 25 aktivních issues, #38 23, #39 20. Nativní vztahy/labels ani scope v1/v2 se nemění.
