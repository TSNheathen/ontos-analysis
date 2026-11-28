# D20-PROOF-01 — Native evidence, CI coverage a uzavíratelnost jednotlivých Ontos issues

**Textový parent:** [#104](https://github.com/TechsioCZ/ontos-analysis/issues/104) · **Větev:** [audit/2026-11-d20-documents-ownership](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-d20-documents-ownership) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/PROCESS.md) · [Specifikace](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/features/D20-PROOF-01.md)

## Závazný mandát pro samostatné spuštění tohoto child

**WORKING + OUTPUT:** `TechsioCZ/ontos-analysis`, větev `audit/2026-11-d20-documents-ownership`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, aktuální `main` připnutý v D20-CTRL-01. Přípravný snapshot je `cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc` (28. 11. 2026). Produktové `app/...` a `docs/...` patří do SOURCE; jejich nepřítomnost v analysis cwd není chybějící implementace.

Výstupem je kontrola a detailní návrh změn. Neprovádět product code/config/DB/issue/PR/label/branch zápisy, deploy, live efekt ani spuštění remote provider testu. Bezpečné existující testy pouze po preflightu v oddělené disposable kopii s izolovanými službami. Chybějící test se specifikuje, neimplementuje. Neaktivovat projektové přílohy, odložené funkce ani historical not_planned issues. Tato příprava nových analysis issues je uživatelem autorizovaná; auditní běh sám další issues nevytváří.

**PO: Agenti nemají a nebudou mít přístup k demu. Provedené ani neprovedené testování na demu není blocker pro uzavření implementovaných issues v Ontos.** Demo: `NOT_RUN / NO_AGENT_ACCESS`, `required_for_implementation_closure=false`, `closure_blocker=false`. Není nutný demo login ani čekání na testy člověka. Toto pravidlo nemění skutečnou vadu nebo chybějící povinnou acceptance v aktivním Ontos scope. Audit pouze doporučuje closure, žádné Ontos issue neuzavírá.

**Ownership:** D20 je Core-owned schopnost nad `core.media_assets` a `core.media_links`, nikoli nový MicroVertical/DMS. Každá skutečná mikrovertikála vlastní svoje business data, assignments, význam, pravidla, decisions, accepted historii a lifecycle. Core se nestává vlastníkem těchto faktů. Shell je host/transport; jen kompatibilní veřejné kontrakty, žádné cizí private SQL/import/migration/write ani společná business transakce. Accepted výjimky z implementace vyhodnotit podle konkrétní autority, ne plošným zákazem veřejného Core SDK.

**Deduplikace:** `LOCAL_DELTA` je pouze unikátní D20 assertion nebo změna oproti kompatibilnímu existujícímu důkazu. #34 vlastní společný Media access/runtime/Current, #77 integrity recorder/enrollment usage, #41/#42 globální graph/release/private hranice, #95–#98 platform bootstrap/host/drain. `COVERED_BY` / `EXTERNAL_REFERENCE` znamená kontrolu applicability a převzetí důkazu, nikdy druhé provedení téhož testu/trace/fix/review. Pokud je i lokální assertion totožná s canonical scope, D20-CTRL-01 ji překlasifikuje na external před assignmentem. Chybějící receipt → `PENDING_EXTERNAL`, stale → `STALE_OR_MISSING`, rozpor → `CONFLICT`; žádný automatický takeover nebo hard wait na celý cizí root. Staré routing větve se nemění.

**Výchozí stav:** auditní task `NOT_STARTED`, všechny níže navržené cases `NOT_RUN`. Již existující CI evidence je `INHERITED_EXECUTION`, nikdy nový test vykonaný v této přípravě. `SEALED` znamená dokončenou analýzu, nikoli implementaci PASS. Oddělovat result, evidence level, origin a claim type; žádný PASS ze samotného GOLD, closed, merged, schématu nebo test fixture.


## Cíl a owner

Doložit pro každý aktivní D20 leaf, co je implementováno na main a které acceptance jsou opravdu prokázané. Nepřevádět zelené test counts na plošné closure.

**Owner:** QA/evidence analytik; produktové rozhodnutí zůstává vlastníkům Ontos.

**Ontos issues:** [ontos#1428](https://github.com/TechsioCZ/ontos/issues/1428), [ontos#1429](https://github.com/TechsioCZ/ontos/issues/1429), [ontos#1430](https://github.com/TechsioCZ/ontos/issues/1430), [ontos#1432](https://github.com/TechsioCZ/ontos/issues/1432), [ontos#1433](https://github.com/TechsioCZ/ontos/issues/1433), [ontos#1434](https://github.com/TechsioCZ/ontos/issues/1434), [ontos#1435](https://github.com/TechsioCZ/ontos/issues/1435), [ontos#1436](https://github.com/TechsioCZ/ontos/issues/1436), [ontos#1442](https://github.com/TechsioCZ/ontos/issues/1442), [ontos#1443](https://github.com/TechsioCZ/ontos/issues/1443), [ontos#1445](https://github.com/TechsioCZ/ontos/issues/1445), [ontos#1446](https://github.com/TechsioCZ/ontos/issues/1446), [ontos#1447](https://github.com/TechsioCZ/ontos/issues/1447).

## Lokální scope

- Traceability konkrétní GOLD/účinné AC → soubor/symbol → merge → přesná assertion → evidence → per-issue verdict.
- Ověření autenticity, úplnosti a applicability existujícího CI artefaktu a přesné hranice native Catalog chain.
- Doporučení closure všech aktivních D20 issues; žádná změna jejich stavu.

## Canonical handoffy

- [ontos-analysis#34](https://github.com/TechsioCZ/ontos-analysis/issues/34): Sdílená native Media assertions: převzít již existující receipt, nevytvořit nový průchod.
- [ontos-analysis#77](https://github.com/TechsioCZ/ontos-analysis/issues/77): Integrity recorder/enrollment native assertion a review.

## Připnuté source anchors

- [`app/scripts/ci/run-core-media-proof.sh`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/scripts/ci/run-core-media-proof.sh)
- [`app/scripts/ci/core-media-evidence.mts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/scripts/ci/core-media-evidence.mts)
- [`app/scripts/integration/core-media-catalog-handoff.test.mts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/scripts/integration/core-media-catalog-handoff.test.mts)
- [`app/docs/architecture/CORE_MEDIA.md`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/docs/architecture/CORE_MEDIA.md)

Při vlastním běhu ověřit existenci/symbol i účinné kontrakty na run SHA; source link je přípravná navigace, nikoli automatický runtime důkaz.

## Konečné leaf tasks

### D20-PROOF-01-T01

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Přečíst převzatý artefakt core-media-evidence.json, GitHub metadata run 46136470853/job 140953540961/artifact 15260630260, origin.commit a digest origin ZIP. Při novém run SHA znovu posoudit applicability.

**Povinný výstup:** ci-receipts.json: source URL, SHA, attempt, digest, retrieved_at, evidence origin a kompatibilita.

### D20-PROOF-01-T02

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Oddělit whole-workflow failure od úspěšného Core Media owner integration jobu; nezamlčet celkovou CI failure, ale nepřeklopit ji na D20 failure bez související assertion.

**Povinný výstup:** ci-scope.json: relevant job vs jiné shards, required checks v účinném scope a vysvětlení dopadu.

### D20-PROOF-01-T03

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Spočítat všechny files/test names, PASS/FAIL/skipped, detekovat nepřítomný report, ztracenou suite a vypnuté D20_E2E_REQUIRED. Přípravně 184/0/0 ve 13 souborech není konečný acceptance denominator.

**Povinný výstup:** test-index.json: jeden řádek na skutečný test a jeho přesné assertion IDs, nikoli jen suite count.

### D20-PROOF-01-T04

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Pro každou aktivní AC #1430/#1433/#1434/#1436/#1443/#1446/#1447 vytvořit mapu na skutečnou assertion nebo NOT_PROVEN. Explicitně odlišit Core Current, Catalog document Current a jinou Catalog media galerii.

**Povinný výstup:** acceptance-matrix.json s active_scope, evidence_level, origin, result, coverage, gap a closure relevance.

### D20-PROOF-01-T05

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

U Catalog chain zjistit skutečný deployed/compiled public transport, DB, SpiceDB, MinIO, seeded requester a covered states; Current company/deny/outage/corrupt cases z jiných suites nepřejmenovat na plný Catalog-server E2E.

**Povinný výstup:** boundary-coverage.json: real/substituted boundary per test a přesně chybějící assertions.

### D20-PROOF-01-T06

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Rozlišit MinIO, R2 behavior mock, lokální workerd a reálný provider. Zelený emulator neprokazuje R2/Wasabi/deployed Worker; naopak absence reálného provideru není automaticky blocker, pokud byl výslovně odložen.

**Povinný výstup:** provider-coverage.json s aktuální autoritou případného required gate, accepted follow-up a neověřenými claims.

### D20-PROOF-01-T07

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

**Samostatné převzaté assertions / receipts:** [ontos-analysis#34](https://github.com/TechsioCZ/ontos-analysis/issues/34), [ontos-analysis#77](https://github.com/TechsioCZ/ontos-analysis/issues/77). Každý owner má vlastní receipt, shared_case_key a status.

Společné runtime cases z #34 a #77 připojit přes compatibility receipt; unikátní chybějící D20 assertion navrhnout s exact existing test/filter a předpoklady, neimplementovat test v produktu. Tento leaf lokálně agreguje registry a unikátní delta; převzaté assertions mají jednotlivé canonical owner/receipt položky. Neprovádí žádný opakovaný produktový trace/test/fix/review.

**Povinný výstup:** external-coverage.json a missing-test-design.md; žádná implicitní druhá exekuce.

### D20-PROOF-01-T08

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Vydat samostatný verdict pro každé aktivní issue i parent: DONE_READY, IMPLEMENTED_WITH_ACCEPTED_FOLLOWUP, NOT_READY nebo INSUFFICIENT_EVIDENCE. Accepted-followup status sám o sobě neautorizuje close: pole close_recommended je true jen při splněném aktivním scope/acceptance, merge a bez aktivního blockeru.

**Povinný výstup:** product-verdicts.json včetně concrete blocker/next action, source evidence a closure_recommendation_reason.

### D20-PROOF-01-T09

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Pro každý parent agregovat aktivní děti i vlastní cross-child invarianty. Historical not_planned vyloučit z implementačního denominatoru s důvodem; demo vždy non-gating.

**Povinný výstup:** parent-rollup.json bez automatického close při zeleném jediném suite/PR a bez demo blockeru.

## Akceptační a kontrolní cases

Cases ověřují příslušný analytický kontrakt nebo přesně vymezené produktové assertion. Při převzetí důkazu se nevykonává nový produktový test. Pro negativní produktový case doložit typovaný neúspěch i nepřítomnost neoprávněného write/grantu/side effectu.

### D20-PROOF-01-C01

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Core Media job PASS a jiné workflow shard FAIL.
When Vyhodnocuje se D20 evidence.
Then Uchová se obojí a D20 claim je omezený na relevantní job/assertions; žádný celý-workflow PASS.
```

### D20-PROOF-01-C02

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Artefakt na připnutém SHA obsahuje 184 PASS, nula FAIL/skips.
When Mapují se aktivní AC.
Then PASS se udělí jen doloženým assertions; nepokryté company/deny/outage/corrupt Catalog-server větve nejsou domyšleny.
```

### D20-PROOF-01-C03

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Zdrojový test existuje, ale CI ho nespustil nebo report chybí.
When Kontroluje se evidence.
Then STATIC / NOT_RUN či NOT_PROVEN, ne EXECUTED_EVIDENCE/PASS.
```

### D20-PROOF-01-C04

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given MinIO nebo R2 behavior mock prošel.
When Posuzuje se reálný provider.
Then R2/Wasabi zůstává NOT_RUN; výsledek má uvedenou náhradu i legitimní rozsah.
```

### D20-PROOF-01-C05

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given CI receipt je ze staršího SHA, ale diff se dotkl authorization nebo migrace.
When Ověřuje se compatibility.
Then Dotčené assertions jsou STALE_OR_MISSING i bez změny samotného test souboru.
```

### D20-PROOF-01-C06

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Implementace i všechny aktivní povinné AC jsou doložené a jedinou chybějící věcí je demo.
When Vzniká product verdict.
Then close_recommended=true je možné; demo required_for_implementation_closure=false a closure_blocker=false.
```

### D20-PROOF-01-C07

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Stejný případ má skutečný aktivní defect nebo povinnou nedoloženou acceptance.
When Vzniká product verdict.
Then close_recommended=false s přesným důvodem; pravidlo o demu vadu neskrývá.
```

### D20-PROOF-01-C08

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given #1553 existuje jako samostatný rollout follow-up a oddělení jeho scope od aktivních D20 acceptance je doloženo účinnou autoritou.
When Rozlišuje se feature closure a provozní připravenost existujícího tenanta.
Then Nevznikne kopie #1553 ani automatické granty; každý verdict uvádí svůj scope a předpoklady.
```

## Povinné zpracování D20-Q review registru

PROOF u každé z 13 otázek vyhodnotí actual authority/code/evidence a coverage bez automatického PASS či rozšíření aktivních Ontos acceptance. Rozlišit `NOT_REVIEWED`, `COVERED_BY_EXISTING`, `PENDING_EXTERNAL`, skutečný defect a `DECISION_REQUIRED`.

**Kanonický registr:** [QUESTIONS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/QUESTIONS.md) · [question-register.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/control/question-register.json). Otázkový ID není GitHub issue; `#` jen pro GitHub issues. Žádná nová native issue vazba, žádné automatické aktivační změny; 92 leaf / 81 case IDs zůstává.

## Povinný záznam na nejnižší úrovni

Každý leaf má disposition a source permalink + SHA + path/symbol. Každý contract record uvádí data/policy/storage/lifecycle ownera; public entrypoint a schema/version; pole/povinnost/validaci/tenant/ResourceRef; actor/company scope a permission; currentness a úplnost; typed errors; idempotency/retry/partial failure; DB writer/migraci; compatibility a outage behavior. Každý finding: requirement → code/contract → skutečný projev/evidence → impact → owner → minimální návrh → regression assertions → rollout/rollback či no-change. Nové rozhodnutí je PROPOSED, nikoli schválené.

Každá evidence má `result`, `level`, `origin`, `claim_type`, source/build/test hashes, přesný case/test/command, prostředí a real/substituted boundary. Nepřenášet PASS mezi odlišnými scopes nebo providers.

## Výstupy

**RUN_ROOT:** `ontos-analysis-output-2026-11-d20-documents-ownership/runs/<run_id>/`. **TASK_ROOT:** `RUN_ROOT/tasks/D20-PROOF-01/`. Worker zapisuje jen do TASK_ROOT. Cesty níže začínající `control/`, `report/` nebo `tests/` jsou kanonické relativně k RUN_ROOT a zapisuje je jen koordinátor; worker předá draft ve svém TASK_ROOT. Ostatní názvy jsou task-local podklady. Koordinátor z nich skládá jediné globální registry podle PROCESS.

Společné task-local: `assignment.json`, `leaf-results.json`, `owner-contracts.json`, `acceptance.json`, `result.json`, `review.json`.

- `ci-receipts.json`
- `acceptance-matrix.json`
- `test-index.json`
- `boundary-coverage.json`
- `provider-coverage.json`
- `product-verdicts.json`
- `parent-rollup.json`

## Definition of Done

- Každé aktivní issue má dohledatelný verdict a žádné nebylo uzavřeno tímto auditem.
- Všechny inherited proofs mají exact SHA, test/case a skutečný environment; zdrojový test není runtime evidence.
- Demo absence se nikdy nepřenese do closure blockeru; reálná chybějící povinná evidence se nezamlčí.
- Každý leaf/case má explicitní disposition/result a evidence; žádný silent skip.
- Jeden primární pass + nezávislé kritické review, nejvýše jeden cílený supplement a jeden technický resume. Dva pokusy nad stejnými vstupy bez nového důkazu → STOP/BLOCKED.
- Žádná native issue vazba, product mutation, demo gate ani převzetí cizí canonical práce.
