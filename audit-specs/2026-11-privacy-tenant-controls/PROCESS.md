# Prime Agent RLM — 2026-11-privacy-tenant-controls

## Povinné směrování repozitářů

| Role | Repo a větev | Účel |
|---|---|---|
| **WORKING / OUTPUT** | **TechsioCZ/ontos-analysis / audit/2026-11-privacy-tenant-controls** | Zadání, analýza, návrhy, registry, evidence a HTML. |
| **SOURCE / READ ONLY** | **TechsioCZ/ontos / run-specific pinned main SHA** | Čtení produktu, docs, issues a PR. Žádné změny. |

Produktové `app/verticals/...`, `app/packages/...`, `app/apps/...` a produktové `docs/...` ve feature zadáních patří do **Ontos source**, nikoli do cwd pracovního `ontos-analysis`. Nepřítomnost `app/` v analysis repu není chybějící implementace. Source snapshot, working checkout a izolované testovací prostředí mají jasně oddělené role a umístění.

Vlastní output: `ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/` v ontos-analysis. Přípravný source SHA `252697d09f4182e38005a2d9d6d722ae3f2e4c33` je reference při sestavení zadání. Skutečný běh znovu načte main, připne aktuální SHA a vyhodnotí delta. Při přípravě: `actual_run_id=null`, execution `NOT_STARTED`, local preflight `NOT_RUN`.

## Závazné MicroVertical ownership

Jednotlivé MicroVerticals jsou **skuteční vlastníci svých domén**: canonical facts/data, tenant config, business policy, rozhodnutí, persistence, events a lifecycle. Jde o aktuální výslovný požadavek uživatele, nikoli o nové nerozhodnuté PROPOSED pravidlo. Konkrétní implementace a tenant defaults zůstávají návrhy, dokud nemají platnou produktovou autoritu.

Každý leaf uvádí `canonical_owner`, `policy_owner`, `storage_owner`, verzované `public_contracts`, consumers, actor/scope/currentness, revocation, failure behavior a release/deployment boundary. Ověřit konkrétní samostatnou změnu/verzi/restart/výpadek. Samostatný package sám neprokazuje samostatnost.

Zakázané zkratky: cross-owner private imports, přímé cizí SQL/tabulky, cizí migrations, sdílený mutable business state, společná business transakce, druhý canonical policy store nebo business engine v Core/BFF/Symmy. Společné nastavení tenantů skládá samostatné owner Actions s jejich výsledky a verzemi; neslibuje globální rollback ani společný redeploy nesouvisejících domén.

Core poskytuje neutrální identitu, capabilities, scopes, mandáty a audit. Privacy vlastní své applicability/eligibility, nikoli všechna customer data. Party a Customer Context mají rozdílná fakta a kontrakty. Catalog/Pricing/Inventory jsou samostatné domény. Symmy vlastní source transport/provenance/orchestraci a používá veřejné owner receipts.

## 1. Autorita a adaptace předchozích větví

Proces vychází z `audit/2026-10-a-b-to-c-e2e` a `audit/2026-11-c-to-d-e2e`, zejména listopadového promptu, `audit-reference/initial-prompt-2026-11-12.md`, root #1 a PO dodatku 17. 11. 2026. Přesné odkazy a scoped supersession jsou v [process-provenance.md](sources/process-provenance.md).

Převzít E2E-first, immutable baseline, bezpečnou lokální přípravu, bounded RLM, evidence taxonomy, owner boundaries a stop pravidla. **Nepřebírat** historický business scope osmi rootů/60 findings, staré task results/session IDs, C17 scoped DEV exception ani starý přípravný pokyn pouze CD-01/CD-02 a STOP. Starý obecný zákaz návrhů oprav je pro tento nový scope nahrazen aktuální výslovnou objednávkou podrobných feature specifikací; stále nejde o autorizaci implementovat do Ontos.

Účinnou autoritu určit z explicitního aktuálního PO rozhodnutí a konkrétní scoped supersession, relevantního issue/roadmap, product docs indexu a Accepted ADR. Kód dokládá implementaci; GOLD/Closed/Merged ani nejnovější datum samo neznamená acceptance. Open PR není main. Kód přítomný v main nemusí mít aktivovaný roadmap scope. Nepřenášet staré PARK plošně, ale ani z aktivace jedné owner dependency neodvozovat aktivaci jiného feature.

## 2. Aktivace a skutečný lokální preflight

Vytvoření této větve/issues/reportu je příprava, **nikoli provedený audit**. Při následném výslovném spuštění vstupního promptu operátorem je koordinátor pověřen zpracovat konečný analytický strom: CTRL-01 a poté všechny přidělené features podle závislostí. Historický STOP po preflightu se na tento program nepřenáší. Není nutné znovu žádat o již objednanou analýzu nebo její working-repo výstupy.

1. Ověřit actual cwd/remote/branch a pracovní změny. Chránit nesouvisející změny. Zdrojový checkout nesmí obsahovat žádný output root.
2. Zjistit skutečný projektový `./prime-agent.sh`, installed binary/version/help, channel/pin, konfiguraci/store a běžící sessions. Lokální dostupnost není prokázána přítomností launcheru v repu.
3. Před freeze vytvořit obnovitelnou **soukromou** zálohu a ověřit zachování model/provider/auth/MCP/profilů/custom skills/prompts/wrapper/cest/proxy/CA. Do veřejné evidence pouze bezpečná ID/hash/verze a výsledek preservation, nikdy obsah credentials nebo skutečné .env.
4. Podporovaná maintenance je launcher/supervisor fáze před workery, jen pokud ověřené lokální help/release dokládají updater a jeho side effects. Žádný slepý curl-pipe-shell, force install, globální reset/uninstall, libovolný dependency upgrade ani zastavení cizích sessions. Nelze-li maintenance provést bezpečně, zapsat konkrétní UPDATE_BLOCKED; žádná reinstalační smyčka.
5. Nová session/run identity. Nepokračovat v říjnovém/listopadovém cíli, nepoužít starý resume/refine/heartbeat. Zachovat staré výstupy i nesouvisející memories/sessions.
6. Připnout aktuální vzdálený Ontos main a **skutečný analysis branch HEAD**, prompt/spec/authority hashes, harness binary/version, toolchain/lockfile/environment IDs. Po freeze neměnit harness; změna vytváří explicitní delta.
7. Načíst živá issue/PR metadata a source snapshots. Přípravně byl #1541 merged, #1542/#1536 open; při běhu ověřit znovu. Zastaralá věta v PR body nepřebije metadata.
8. Ověřit DB/SpiceDB/owner služby a existující testy v izolovaném prostředí; rozlišit SOURCE_READY, LOCAL_PREFLIGHT a TEST_ENVIRONMENT. Chybějící povinné Ontos prostředí může blokovat konkrétní case, ne všechny nezávislé analýzy; externí demo je vždy oddělená non-blocking validace.
9. Z přiložených manifestů vytvořit konečné assignmenty s explicitními case/leaf IDs, scope, ownerem, vstupními fingerprinty a budgetem. Upřesnění scope verzovat a ponechat traceability původních IDs.

## 3. Konečné dávky a RLM pravidla

- Jeden koordinátor a canonical ledger. Nejvýše **4 současní subagenti včetně reviewerů**, nebo nižší skutečný limit prostředí. Žádná worker→worker delegace.
- Jeden aktivní vlastník batch. Worker zapisuje pouze `tasks/<task_id>/`; koordinátor sjednocuje control registry a HTML. Worker skutečně dostane repo routing a owner invariants, ne pouze odkaz na nepřečtený umbrella.
- Hard prerequisite běžných feature tasks je CTRL-01. Handoff refs nejsou kruhové dependency gates. CTRL-02 konsoliduje celý strom; může připravovat schema dříve, finální seal až po dispozici ostatních.
- Stav dávky: PLANNED → RUNNING → REVIEW → SEALED, nebo BLOCKED. Přípravný program je NOT_STARTED. **SEALED = hotové analytické vyhodnocení**, včetně produktových FAIL či neprovedených cases; ne product PASS.
- Jeden primární průchod, jedno nezávislé review rozhodujících claims, nejvýše jedno přesně cílené doplnění a jeden technický resume z checkpointu.
- **Dva pokusy se stejnými vstupy bez nového důkazu/závěru → stop** a konkrétní blocker/resume trigger. Před retry ověřit, že předchozí worker neběží. BLOCKED se samo nerequeueuje.
- FAIL neopakovat, dokud nezelená. Retest až po relevantní opravě, změně prostředí nebo konkrétní diagnostické potřebě. Záměrný idempotency/concurrency case je samostatný test, nikoli zakázané opakování.
- Po compaction/restart načíst manifest, ledger a checkpoints; neregenerovat hotovou práci z textové paměti. Žádné review reviewera, nový full-repo sweep ani auto-refine dokončeného cíle.
- Delta-run má starý/nový fingerprint, relevantní změnu/kontraevidenci a explicitně invalidované case IDs. Core/shared-contract/auth/migration dopad neomezit na prostý file diff.
- GitHub read failure: nejvýše jedna podporovaná alternativní cesta, potom přesný NOT_VERIFIED/blocker. Nikdy neprohlašovat neúspěšný fetch za nepřítomný kód.

## 4. Testovací hranice a pravdivá evidence

Primární runtime důkaz: platný public API/UI vstup → skutečný actor/auth/Core → owning Action/Read → izolovaná native persistence a migrace → relevantní outbox/consumer/provider → pozorovatelný business effect a následný public read. API E2E může být bez UI. Hranici, kterou tvrzení ověřuje, nelze nahradit fake a vydávat ji za plné E2E.

Evidence level a výsledek jsou samostatné:

| Dimenze | Povolené hodnoty |
|---|---|
| Evidence level | E2E_NATIVE, E2E_PROVIDER_SANDBOX, INTEGRATION, CONTRACT, UNIT, STATIC, DOCUMENT_REVIEW |
| Result | PASS, FAIL, BLOCKED, NOT_RUN, odůvodněné NOT_APPLICABLE |
| Execution origin | OWN_EXECUTION, INHERITED_EXECUTION, AUTHOR_CLAIM, STATIC_OBSERVATION, PROPOSED_CASE |
| Claim classification | STATIC_OBSERVED, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED, EXECUTED_EVIDENCE |

Case obsahuje stable ID, requirement/source refs, actor/Tenant/Legal Entity/business scope, GWT, public entrypoint, existující test path/name/filter a skutečný podporovaný command, assertion refs, real/substituted boundaries, baseline/test/build SHA, env ID, bezpečné logs/artifacts a blocker/resume trigger. Pozitivní test ověří správný durable business value/effect; negativní typed outcome a **nulový neoprávněný write/grant/provider effect**. HTTP 200, jméno/počet testů, zelený exit code a autorova věta nejsou samy dostačující.

Ontos je read-only včetně source/tests/fixtures/snapshots/config/lockfiles/dependencies a GH objektů. Existující test lze spustit pouze v ověřeně izolované dočasné kopii **mimo skutečný produktový checkout**; dependency/build/cache/runtime/DB artefakty patří do izolovaného prostoru. Není-li to možné, BLOCKED/NOT_RUN; žádné obcházení ani autofix produktu. Chybějící test má detailní návrh v ontos-analysis, ne nově dopsaný produktový test.

Žádný cloud deployment/provisioning, agentní Zerops/Cloudflare testování, live customer import, zpráva, platba/refund ani test nepřístupného dema. Cizí demo zůstává REPORTED_UNVERIFIED; jeho validace není blocker pro closure implementovaných Ontos issues (DEC-23). Nepřenášet historickou C17 DEV výjimku na Privacy.

## Závazné PO rozhodnutí DEC-23 — demo není closure gate

Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.

## 5. Co každý feature výsledek musí obsahovat

Každý leaf dodá dohledatelný current contract/call-site, owner check, konkrétní důkaz nebo mezeru a přesný návrh změny. Implementation handoff zahrnuje owner soubory/symboly, veřejné API/event/schema, owner-local persistence/migration/backfill, kompatibilitu, rollout/recovery a acceptance assertions. Žádný obecný pokyn „uvolnit Privacy“.

| Klasifikace gate | Co znamená |
|---|---|
| HUMAN_APPROVAL | Skutečný lidský decision krok |
| AUTOMATIC_PERMISSION_CHECK | Core oprávnění aktéra a scope |
| AUTOMATIC_DOMAIN_POLICY | Doménové podmínky a pravidla |
| PRIVACY_ELIGIBILITY | Relevantní current Privacy rozhodnutí |
| PREREQUISITE_READINESS | Chybějící vlastněný prerequisite/lifecycle stav |
| RUNTIME_AVAILABILITY | Technicky dostupná autorita/služba |
| UNKNOWN_EFFECT_RECOVERY | Ověření již možná commitnutého efektu |

Disposition: KEEP / SIMPLIFY / TENANT_OPTION / FIX / INVESTIGATE. Dva automatické checks nejsou dvojité lidské schválení. SpiceDB permission není business/Privacy verdict. Direct run neodstraní owner business podmínky; approval je jiná dimenze.

Tenant option má domain ownera; Tenant/Legal Entity/source/capability scope; podporované varianty; current behavior; default označený PROPOSED; change authority; audit; revizi/effective time; revoke/expiry; in-flight behavior a cases. Tenant isolation, aktuální identity/authority, relevantní Privacy omezení a původní intent zůstávají invarianty. Žádné globální disablePrivacy/disableSpiceDB/allowOnUnavailable.

## 6. Výstupy a ukončení

`ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/control/`: baseline, harness-maintenance, local-preflight, environment-preflight, merge-ledger, source-registry, issue-coverage, acceptance-matrix/gaps, decision-register, owner-boundaries, batch-ledger, findings reconciliation, tests, unresolved a verdicts.

`tasks/<id>/`: assignment, leaf-results, owner-contracts, policy-options, acceptance, result, review a evidence. `tests/`: e2e-evidence a test-log-index. `sources/`: safe pinned snapshots. `report/index.html` a `report/validation.json`: jeden úplný offline report dle show-me. Přípravné soubory v audit-specs jsou template/specification, nikoli skutečný run.

Koordinátor zachová všechny task/leaf/case IDs a přidělí pravdivou disposition. Reviewer ověří kritická claims a kontraevidence, ne nový neomezený audit. Výsledek oddělí analysis completion, proposed change, implementation status, Ontos issue closure readiness a externí demo validation; demo status nesmí být closure gate (DEC-23).

Finální HTML obsahuje úplné detaily, source/issue odkazy, owner mapu, filtry, decisions, evidence a neověřené oblasti. Desktop/mobil/print a bezpečné escapování ověřit, pokud prostředí dovolí; neprovedené render QA přiznat. HTML QA není produktový E2E.

Všechny tasks skončí SEALED nebo konkrétně BLOCKED; každý case má truthfully result. Jeden handoff a stop. Žádné další GitHub issues nebo neobjednané metadata writes, nové root goals, autonomní requeue či implementace produktu.


## ZÁVAZNÉ cross-audit routing — 2026-11-26-cross-audit-routing-v1
Přečti [control/cross-audit-routing.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing.json) před assignmentem; platí před staršími širšími texty. **#12 přebírá 52 leaf a 31 acceptance IDs ze #38 jako coverage uvnitř existujících 25 issues, nikoli 83 nových runnable work items.** #38 je nepřiřazuje. Viz canonical map a exact source→owner routing. Každý pracovní assignment obsahuje canonical audit owner, místní scope, imported coverage IDs, shared case key, fingerprint a externí receipts; product MicroVertical ownership se nemění. #12 je canonical pro tenant policies, permissions/attribution, Privacy, integration source/effect, Content/Media access, common Communications. #39 (`audit/2026-11-circular-dependencies`) je canonical pro global graph/SCC, private imports/SQL/release violations, Composition/init/technical dependency cycles, workload bootstrap a staged enrollment. #38 (`audit/2026-11-template-bootstrap-ownership`) vlastní jen specifický template/protected-message/consumer initialization delta. **#21 globální graf/release/SCC pouze přebírá od #41/#42; vlastní federovanou tenant konfiguraci a její business policy. #27 vlastní human-only attribution schema a actual actor modes; #95/#102 vlastní staged bootstrap/enrollment reachability.** #13–#18 vlastní integrace, source/effect/provenance/policy; #39 #43/#44/#47/#48/#57/#58/#62 jen cycle/ordering/lock assertions nad stejným trace. #29–#32 vlastní Privacy policy/authority; #92/#93 jen self-prerequisite/dispatch cycle. #19 vlastní human review, #68/#91 commitment staging. #33 common retry/eligibility/history; #34 access/links; #36 Content. **Nespouštět stejný test/trace/fix proposal podruhé:** stejná assertion a kompatibilní fingerprint = jediná execution u canonical ownera; ostatní použijí immutable evidence. Každý existující leaf/case zůstává vlastní ID, ale v překryvu jeho disposition je external reference/consume a jen jedinečná lokální assertion je executable. Převzaté #38 IDs mapuj do existujících local leaf/case IDs, ne nový batch; doplň pouze skutečně chybějící assertion. Dolož owner issue, product SHA, source/contract/test/build hash, authority, scope/actor, environment, real/substitute, command/assertions, origin a result. Handoff PENDING_EXTERNAL / RECEIVED_COMPATIBLE / STALE_OR_MISSING / CONFLICT; není hard wait. Pokud chybí výsledek jiného rootu, nezopakuj jeho scope, seal místní analýzu s gap; neoznač PASS. Pouze canonical owner dělá delta/retest při změně. #20 koordinuje společnou maintenance/snapshot/stejné native evidence, pokud běží všechny tři; jinak první autorizovaný koordinátor se shared lease. Každý root ověřuje vlastní HEAD/run/environment, ne přebírá lokální preflight PASS. #35 konsoliduje své 25 tasks a imported coverage map, ne cizí review; export cross-audit refs. Žádné zápisy do Ontos, žádná autoaktivace jiné branche či PARK/LATER, demo non-gating.

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

**V2 má pro explicitně přesměrované IDs a scope přednost před v1 a starším širším zadáním.** Před assignmentem načti celý [routing v2](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing-v2.json) i v1. V2 musí být identický ve všech třech auditních větvích; při chybě/mismatch pozastav jen dotčené duplicity, ne nezávislou práci. #12 přebírá **77 leaf a 70 case coverage IDs** z #39, nikoli 147 nových runnable work items. Každá route má přesné původní znění, qualified ID a jediný canonical issue. Integruj do existujícího owner tasku, mapuj na vlastní leaf/case a existující trace; nový unikátní assertion pouze jednou u canonical ownera, exact duplicate = COVERED_BY s immutable receipt. #39 již nesmí znovu provádět import/Privacy/recovery journeys. Exportuj pro #41/#42 exact edges, closed path nebo protipříklad a owner-specific fix; #39 agreguje, nereprodukuje. #38 původní v1 transfer zachován. Nepřebírej ani neduplikuj globální graph/release #41/#42, generic bootstrap #95/#96 a drain #98; #21 federovaná konfigurace, #32 Privacy-specific wiring, #13 integration route, #19 business approval policy. Chybějící external receipt = PENDING_EXTERNAL, nikoli druhá analýza, fake PASS nebo hard wait. Demo non-gating, Ontos READ ONLY, žádné native relations. #35 seal vlastní scope + incoming coverage dispositions; nesčítat referenční IDs jako lokální testy. Původní 25 issues/223 leaf/233 cases jsou baseline, ne nový počet prací.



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

**Povinné před spawnem a součást všech assignmentů:** [PARALLEL-EXECUTION.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PARALLEL-EXECUTION.md), [control/parallel-exchange.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/parallel-exchange.json), [campaign template](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/campaign.template.json), [exchange envelope](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/exchange-envelope.template.json). Všechny tři branches mají totožný protokol; mismatch pozastaví jen dotčené shared claims, nikoli nezávislou práci. Skutečné transport smoke, runtime launch a produktové testy zatím NOT_RUN.

**Administrativní uzavření:** 21 external-only issues z #38/#39 jsou CLOSED / NOT_PLANNED — TRANSFERRED_SCOPE, ne implemented. #12 zůstává 25 aktivních issues, #38 23, #39 20. Nativní vztahy/labels ani scope v1/v2 se nemění.
