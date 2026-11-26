# Prime Agent RLM — 2026-11-template-bootstrap-ownership

## Povinné směrování repozitářů

| Role | Repo a větev | Účel |
|---|---|---|
| **WORKING / OUTPUT** | **TechsioCZ/ontos-analysis / audit/2026-11-template-bootstrap-ownership** | Zadání, analýza, návrhy, registry, evidence a HTML. |
| **SOURCE / READ ONLY** | **TechsioCZ/ontos / run-specific pinned main SHA** | Čtení produktu, docs, issues a PR. Žádné změny. |

Produktové `app/verticals/...`, `app/packages/...`, `app/apps/...` a produktové `docs/...` ve feature zadáních patří do **Ontos source**, nikoli do cwd pracovního `ontos-analysis`. Nepřítomnost `app/` v analysis repu není chybějící implementace. Source snapshot, working checkout a izolované testovací prostředí mají jasně oddělené role a umístění.

Vlastní output: `ontos-analysis-output-2026-11-template-bootstrap-ownership/runs/<run_id>/` v ontos-analysis. Přípravný source SHA `252697d09f4182e38005a2d9d6d722ae3f2e4c33` je reference při sestavení zadání. Skutečný běh znovu načte main, připne aktuální SHA a vyhodnotí delta. Při přípravě: `actual_run_id=null`, execution `NOT_STARTED`, local preflight `NOT_RUN`.

## Závazné MicroVertical ownership

Jednotlivé MicroVerticals jsou **skuteční vlastníci svých domén**: canonical facts/data, tenant config, business policy, rozhodnutí, persistence, events a lifecycle. Jde o aktuální výslovný požadavek uživatele, nikoli o nové nerozhodnuté PROPOSED pravidlo. Konkrétní implementace a tenant defaults zůstávají návrhy, dokud nemají platnou produktovou autoritu.

Každý leaf uvádí `canonical_owner`, `policy_owner`, `storage_owner`, verzované `public_contracts`, consumers, actor/scope/currentness, revocation, failure behavior a release/deployment boundary. Ověřit konkrétní samostatnou změnu/verzi/restart/výpadek. Samostatný package sám neprokazuje samostatnost.

Zakázané zkratky: cross-owner private imports, přímé cizí SQL/tabulky, cizí migrations, sdílený mutable business state, společná business transakce, druhý canonical policy store nebo business engine v Core/BFF/Symmy. Společné nastavení tenantů skládá samostatné owner Actions s jejich výsledky a verzemi; neslibuje globální rollback ani společný redeploy nesouvisejících domén.

Core poskytuje neutrální identitu, capabilities, scopes, mandáty a audit. Privacy vlastní své applicability/eligibility, nikoli všechna customer data. Party a Customer Context mají rozdílná fakta a kontrakty. Catalog/Pricing/Inventory jsou samostatné domény. Symmy vlastní source transport/provenance/orchestraci a používá veřejné owner receipts.

## 1. Autorita a adaptace předchozích větví

Proces je adaptován z přesného PROCESS.md privacy větve (661c5dc85e730d72b8fed7ca6f0fdcc0e7ed48d1), jež vychází z `audit/2026-10-a-b-to-c-e2e` a `audit/2026-11-c-to-d-e2e`, zejména listopadového promptu, `audit-reference/initial-prompt-2026-11-12.md`, root #1 a PO dodatku 17. 11. 2026. Přesné odkazy a scoped supersession jsou v [process-provenance.md](sources/process-provenance.md).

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
7. Načíst živá issue/PR metadata a source snapshots. Relevantní PR identifikovat při běhu z konkrétních source call-sites a issue refs; nezaměnit je s main. Zastaralá věta v PR body nepřebije metadata.
8. Ověřit DB/SpiceDB/owner služby a existující testy v izolovaném prostředí; rozlišit SOURCE_READY, LOCAL_PREFLIGHT a TEST_ENVIRONMENT. Chybějící prostředí blokuje konkrétní case, ne všechny nezávislé analýzy.
9. Z přiložených manifestů vytvořit konečné assignmenty s explicitními case/leaf IDs, scope, ownerem, vstupními fingerprinty a budgetem. Upřesnění scope verzovat a ponechat traceability původních IDs.

## 3. Konečné dávky a RLM pravidla

- Jeden koordinátor a canonical ledger. Nejvýše **4 současní subagenti včetně reviewerů**, nebo nižší skutečný limit prostředí. Žádná worker→worker delegace.
- Jeden aktivní vlastník batch. Worker zapisuje pouze `tasks/<task_id>/`; koordinátor sjednocuje control registry a HTML. Worker skutečně dostane repo routing a owner invariants, ne pouze odkaz na nepřečtený umbrella.
- Hard prerequisite běžných feature tasks je CTRL-01. Handoff refs nejsou kruhové dependency gates. CTRL-02 konsoliduje pouze lokální runnable tasks; může připravovat schema dříve, finální seal po lokálních dispositions a evidenci external handoff stavů.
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
| Claim classification | STATIC_OBSERVED, DESIGN_ONLY, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED, EXECUTED_EVIDENCE |

Case obsahuje stable ID, requirement/source refs, actor/Tenant/Legal Entity/business scope, GWT, public entrypoint, existující test path/name/filter a skutečný podporovaný command, assertion refs, real/substituted boundaries, baseline/test/build SHA, env ID, bezpečné logs/artifacts a blocker/resume trigger. Pozitivní test ověří správný durable business value/effect; negativní typed outcome a **nulový neoprávněný write/grant/provider effect**. HTTP 200, jméno/počet testů, zelený exit code a autorova věta nejsou samy dostačující.

Ontos je read-only včetně source/tests/fixtures/snapshots/config/lockfiles/dependencies a GH objektů. Existující test lze spustit pouze v ověřeně izolované dočasné kopii **mimo skutečný produktový checkout**; dependency/build/cache/runtime/DB artefakty patří do izolovaného prostoru. Není-li to možné, BLOCKED/NOT_RUN; žádné obcházení ani autofix produktu. Chybějící test má detailní návrh v ontos-analysis, ne nově dopsaný produktový test.

Žádný cloud deployment/provisioning, agentní Zerops/Cloudflare testování, live customer import, zpráva, platba/refund ani test nepřístupného dema. Nedostupné cizí demo zůstává REPORTED_UNVERIFIED, nikoli potvrzená příčina nebo blanket blocker. Nepřenášet historické výjimky z jiných produktových scope. PO v tomto auditu výslovně vyloučil nepřístupné demo jako closure gate.

## 5. Co každý feature výsledek musí obsahovat

Každý leaf dodá dohledatelný current contract/call-site, owner check, konkrétní důkaz nebo mezeru a přesný návrh změny. Implementation handoff zahrnuje owner soubory/symboly, veřejné API/event/schema, owner-local persistence/migration/backfill, kompatibilitu, rollout/recovery a acceptance assertions. Žádný obecný pokyn „uvolnit Privacy“ nebo „udělat seed“.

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

`ontos-analysis-output-2026-11-template-bootstrap-ownership/runs/<run_id>/control/`: baseline, harness-maintenance, local-preflight, environment-preflight, merge-ledger, source-registry, issue-coverage, acceptance-matrix/gaps, decision-register, owner-boundaries, batch-ledger, findings reconciliation, tests, unresolved a verdicts.

`tasks/<id>/`: assignment, leaf-results, owner-contracts, policy-options, acceptance, result, review a evidence. `tests/`: e2e-evidence a test-log-index. `sources/`: safe pinned snapshots. `report/index.html` a `report/validation.json`: jeden úplný offline report dle show-me. Přípravné soubory v audit-specs jsou template/specification, nikoli skutečný run.

Koordinátor zachová všechny task/leaf/case IDs a přidělí pravdivou disposition. Reviewer ověří kritická claims a kontraevidence, ne nový neomezený audit. Výsledek oddělí analysis completion, proposed change, implementation status a product readiness.

Finální HTML obsahuje úplné detaily, source/issue odkazy, owner mapu, filtry, decisions, evidence a neověřené oblasti. Desktop/mobil/print a bezpečné escapování ověřit, pokud prostředí dovolí; neprovedené render QA přiznat. HTML QA není produktový E2E.

Všechny lokální runnable tasks skončí SEALED nebo konkrétně BLOCKED; external_handoffs mají oddělenou disposition; každý case má truthfully result. Jeden handoff a stop. Žádné další GitHub issues nebo neobjednané metadata writes, nové root goals, autonomní requeue či implementace produktu.


## 7. Specifický kontrakt tohoto auditu (PO, 25. 11. 2026)
Umbrella [#38](https://github.com/TechsioCZ/ontos-analysis/issues/38). Aktivní scope podle závazné deduplikace níže: 21 feature tasks + CTRL-01/02; globální ARCH-01 je external handoff. Auditní scope NEAKTIVUJE žádné product issue; PARK/LATER číst pouze pro existující boundary/handoff, nikoli detailní budoucí implementaci. Všechny tasks jsou analytické. Záznam demo: `access: NONE`, `classification: REPORTED_UNVERIFIED`, `test_result: NOT_RUN`, `required_for_implementation_closure: false`, `closure_blocker: false`. Agenti k demu **nebudou mít přístup**; nepokoušet se získat účet, creds ani kopii, nečekat na něj. Výslovný PO požadavek: provedení/neprovedení demo testu není gate uzavření implementovaných Ontos issues, DEV DONE_READY nebo Closed/Done. Absence dema se nikdy nezapočítá do povinné acceptance denominátoru. Opravdový FAIL nebo chybějící povinný Ontos-native důkaz zůstává pravdivý; výjimka neznamená PASS, produktovou implementaci ani production readiness. Produktový issue closure hodnotit dle vlastního scope (DONE_READY/NOT_READY/BLOCKED/N/A), uvést required non-demo cases a přesný důvod. Agenti nesmějí uzavírat žádný Ontos issue, pouze doporučit.

Rozliš původní artifact author/provenance, human decision/approval, source business initiator, target subject, technical executor a effective tenant adoption; žádné fingované person IDs, system-as-human, fake approval ani povinný nový human author pro nezměněný artifact bez doloženého důvodu. Skutečná non-human identity je možný vykonavatel, nikdy automaticky schvalovatel. Při návrhu zvaž owner-code default/reference, skutečný tenant override, idempotentní owner bootstrap/recovery; nejsou přijaté implementační volby. Rozliš absenci override, nedostupnost authority, explicitní zákaz, incomplete configuration a konflikt. Pro každou změnu doporučení, alternativa a impact; zachovat historická fakta a explicitní approval. Zamezit plošnému bootstrapu do cizích tabulek, novým mandatory Core services, mezitenantovému fallbacku a automatickým destruktivním akcím.

Souběh s audit #12: reuse evidence pouze s kompatibilním fingerprintem, oddělený run a claim ID; existující CTRL/ARCH/Privacy governance findings linkovat jako handoff, nikdy převzít jejich closure jako vlastní PASS. Žádný globální re-audit navíc. Finální report má přehled human/technical roles, first-use/upgrade matrix, release/owner boundaries, data/config/source ownership, explicitní demo exclusion, root closure map a decision register. Přípravný show-me HTML je plán, ne výsledek.

## ZÁVAZNÉ cross-audit routing — 2026-11-26-cross-audit-routing-v1
Platí před původními širšími instrukcemi. [cross-audit-routing.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-template-bootstrap-ownership/audit-specs/2026-11-template-bootstrap-ownership/control/cross-audit-routing.json) je společný routing kontrakt pro roots #12, #38, #39. **Pouze 23 záznamů `tasks` (123 leaf IDs, 85 navržených cases) v `control/task-index.json` je runnable v #38.** Deset `external_handoffs` je reference-only; nikdy je nespawnovat, netestovat, nereviewovat ani započítat do lokálního E2E denominatoru. 75 leaf a 48 case IDs bylo jednoznačně převzato do existujících issues #12/#39 jako coverage requirements, ne nové samostatné úkoly. Při čtení širších starších textů platí `scope_rule`, lokální IDs a canonical owner v routing manifestu. Starší commit bac7f4764bb4f4253c59e42f623107d3bac6cab9 je archiv původní specifikace, ne aktivní entrypoint.

- #12 / `audit/2026-11-privacy-tenant-controls`: policy, tenant workflow, Core author/approver/executor attribution a capability adoption, source/Privacy eligibility, common Communications send/retry/history, import, Media access, Content publication a visibility.
- #39 / `audit/2026-11-circular-dependencies`: globální grafy/SCC, owner boundaries, independent deployment, staged bootstrap/workload bindings, Composition, worker/drain, enrollment/claim/Order prerequisite cycles.
- #38: specifické šablony, první užití, Auth message/protected proof, template-repair delty, Payment source-ingress / Media integrity consumer setup, Content projection initialization a source-to-message contract boundaries. #38 nevytváří nový Core identity resolver ani druhý approval/retry policy engine.

Při preflightu přečti routing, ověř target branch/issue a pin, do každého assignmentu vlož scope_rule, přesné runnable IDs a read-only external receipts. Každý cross-root claim/test assertion/fix má jediného auditního ownera (neplést s product MicroVertical ownerem). Sdílený source snapshot, harness maintenance a identický native test se provede jednou za kompatibilní fingerprint a sdílenou lease; #20 koordinuje společnou maintenance, pokud běží všechny tři, jinak první autorizovaný koordinátor. Každý root má vlastní branch HEAD/run identity/ledger a ověření lokální readiness. Sdílej immutable result, nikoli domnělý PASS. Exact fingerprint: product SHA, contract/test/build hashes, relevantní authority/scope, actor/tenant, environment/toolchain, real/substituted boundaries, command/assertions a evidence origin. Handoff stavy PENDING_EXTERNAL / RECEIVED_COMPATIBLE / STALE_OR_MISSING / CONFLICT, **žádný cross-root hard wait**. Pokud canonical owner ještě neběžel, nevykonej jeho úkol znovu; lokální audit může seal s explicitní external gap, ne product PASS. Delta pouze u canonical ownera. CTRL-02 #90 ověří 22 local upstream tasks a 10 external refs, nikoli 32 upstream PASS. Agent nemá právo měnit jinou branch během běhu. Žádné Ontos writes, žádný demo closure gate, PARK/LATER jen boundary.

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
