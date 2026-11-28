# D20-CTRL-01 — Baseline, autorita požadavků a směrování existující práce

**Textový parent:** [#104](https://github.com/TechsioCZ/ontos-analysis/issues/104) · **Větev:** [audit/2026-11-d20-documents-ownership](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-d20-documents-ownership) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/PROCESS.md) · [Specifikace](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/features/D20-CTRL-01.md)

## Závazný mandát pro samostatné spuštění tohoto child

**WORKING + OUTPUT:** `TechsioCZ/ontos-analysis`, větev `audit/2026-11-d20-documents-ownership`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, aktuální `main` připnutý v D20-CTRL-01. Přípravný snapshot je `cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc` (28. 11. 2026). Produktové `app/...` a `docs/...` patří do SOURCE; jejich nepřítomnost v analysis cwd není chybějící implementace.

Výstupem je kontrola a detailní návrh změn. Neprovádět product code/config/DB/issue/PR/label/branch zápisy, deploy, live efekt ani spuštění remote provider testu. Bezpečné existující testy pouze po preflightu v oddělené disposable kopii s izolovanými službami. Chybějící test se specifikuje, neimplementuje. Neaktivovat projektové přílohy, odložené funkce ani historical not_planned issues. Tato příprava nových analysis issues je uživatelem autorizovaná; auditní běh sám další issues nevytváří.

**PO: Agenti nemají a nebudou mít přístup k demu. Provedené ani neprovedené testování na demu není blocker pro uzavření implementovaných issues v Ontos.** Demo: `NOT_RUN / NO_AGENT_ACCESS`, `required_for_implementation_closure=false`, `closure_blocker=false`. Není nutný demo login ani čekání na testy člověka. Toto pravidlo nemění skutečnou vadu nebo chybějící povinnou acceptance v aktivním Ontos scope. Audit pouze doporučuje closure, žádné Ontos issue neuzavírá.

**Ownership:** D20 je Core-owned schopnost nad `core.media_assets` a `core.media_links`, nikoli nový MicroVertical/DMS. Každá skutečná mikrovertikála vlastní svoje business data, assignments, význam, pravidla, decisions, accepted historii a lifecycle. Core se nestává vlastníkem těchto faktů. Shell je host/transport; jen kompatibilní veřejné kontrakty, žádné cizí private SQL/import/migration/write ani společná business transakce. Accepted výjimky z implementace vyhodnotit podle konkrétní autority, ne plošným zákazem veřejného Core SDK.

**Deduplikace:** `LOCAL_DELTA` je pouze unikátní D20 assertion nebo změna oproti kompatibilnímu existujícímu důkazu. #34 vlastní společný Media access/runtime/Current, #77 integrity recorder/enrollment usage, #41/#42 globální graph/release/private hranice, #95–#98 platform bootstrap/host/drain. `COVERED_BY` / `EXTERNAL_REFERENCE` znamená kontrolu applicability a převzetí důkazu, nikdy druhé provedení téhož testu/trace/fix/review. Pokud je i lokální assertion totožná s canonical scope, D20-CTRL-01 ji překlasifikuje na external před assignmentem. Chybějící receipt → `PENDING_EXTERNAL`, stale → `STALE_OR_MISSING`, rozpor → `CONFLICT`; žádný automatický takeover nebo hard wait na celý cizí root. Staré routing větve se nemění.

**Výchozí stav:** auditní task `NOT_STARTED`, všechny níže navržené cases `NOT_RUN`. Již existující CI evidence je `INHERITED_EXECUTION`, nikdy nový test vykonaný v této přípravě. `SEALED` znamená dokončenou analýzu, nikoli implementaci PASS. Oddělovat result, evidence level, origin a claim type; žádný PASS ze samotného GOLD, closed, merged, schématu nebo test fixture.


## Cíl a owner

Založit jeden reprodukovatelný auditní běh a úplný registr aktivních požadavků D20. Oddělit skutečně sloučený produkt, historickou specifikaci, schválené odchylky a převzaté důkazy.

**Owner:** Prime-agent / koordinátor analýzy.

**Ontos issues:** [ontos#1428](https://github.com/TechsioCZ/ontos/issues/1428), [ontos#253](https://github.com/TechsioCZ/ontos/issues/253).

## Lokální scope

- Preflight a freeze tohoto programu; mapa všech 20 issues #1428–#1447, aktivních GOLD komentářů a rozhodnutí.
- Požadavky a změny významu mezi původním GOLD, ADR-0031, Recorded decisions a aktuálním main.
- Jednoznačný canonical owner každého leaf/case a delta vůči existujícím auditům; žádné přesouvání jejich scope.

## Canonical handoffy

- [ontos-analysis#34](https://github.com/TechsioCZ/ontos-analysis/issues/34): Společné Media runtime/access/Current a disclosure assertions.
- [ontos-analysis#77](https://github.com/TechsioCZ/ontos-analysis/issues/77): Integrity recorder a použití enrollmentu.
- [ontos-analysis#41](https://github.com/TechsioCZ/ontos-analysis/issues/41): Globální dependency graph.
- [ontos-analysis#42](https://github.com/TechsioCZ/ontos-analysis/issues/42): Globální architektonické/private/release hranice.

## Připnuté source anchors

- [`docs/adr/0031-core-media-launch-single-version-current.md`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/docs/adr/0031-core-media-launch-single-version-current.md)
- [`docs/adr/0030-granular-authorization.md`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/docs/adr/0030-granular-authorization.md)
- [`docs/contexts/ontos/CONTEXT.md`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/docs/contexts/ontos/CONTEXT.md)
- [`app/docs/architecture/CORE_MEDIA.md`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/docs/architecture/CORE_MEDIA.md)

Při vlastním běhu ověřit existenci/symbol i účinné kontrakty na run SHA; source link je přípravná navigace, nikoli automatický runtime důkaz.

## Konečné leaf tasks

### D20-CTRL-01-T01

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Ověřit working remote TechsioCZ/ontos-analysis, přesnou novou branch, source remote TechsioCZ/ontos a oddělený disposable TEST; odhalit cwd záměnu ještě před hledáním app/.

**Povinný výstup:** control/preflight.json: skutečné cesty/remotes/branch, read-only source, výsledek jednotlivých kontrol.

### D20-CTRL-01-T02

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Ověřit skutečný Prime binary --version/--help a isolaci session/state/socket; jen podporovaná bezpečná pre-freeze maintenance, bez guessed flags, starého resume či zásahu do jiného běhu.

**Povinný výstup:** control/harness-maintenance.json: observed version, help digest, update disposition a přesný blocker.

### D20-CTRL-01-T03

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Připnout aktuální remote main, analysis HEAD, relevantní lockfile/contract/test/build hashes, runtime/toolchain a issue/comment updated_at. Přípravný SHA není automaticky run SHA.

**Povinný výstup:** control/baseline.json + source-registry.json; explicitní delta od přípravného snapshotu.

### D20-CTRL-01-T04

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Načíst aktuální #1428–#1447 včetně komentářů, state_reason a labels, roadmap #253 a relevantní ADR. Rozdělit 13 přípravně otevřených a 7 historical not_planned; nepřebírat zastaralé planning patičky.

**Povinný výstup:** requirements.json: stabilní requirement_id, zdrojový permalink a effective/superseded/historical disposition pro každé pravidlo.

### D20-CTRL-01-T05

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Pro každou údajně schválenou odchylku z CORE_MEDIA Recorded decisions zaznamenat přesný text, datum, dostupnou provenance a dopad na konkrétní GOLD BR/AC; při nedoloženém konfliktu AUTHORITY_CONFLICT, nikoli samočinné vrácení implementace.

**Povinný výstup:** decisions.json: old requirement, replacement, scope, recorded authority, counterevidence, verdict.

### D20-CTRL-01-T06

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Ověřit merged_at/merge SHA/base=main a přítomnost kódu pro #1544–#1552 a #1583; #1554/#1555 jsou closed-unmerged a nesmějí samostatně dokazovat dodání.

**Povinný výstup:** merge-ledger.json s evidence_for/does_not_prove a konkrétním souborem či symbolem.

### D20-CTRL-01-T07

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Zkonfrontovat každý lokální leaf/case s aktuálními routing v1/v2 z předchozích auditů a se stejným assertion/fingerprint. Společný průchod neplánovat podruhé.

**Povinný výstup:** scope-routing.json + external-receipts.json s canonical_audit_issue, shared_case_key, LOCAL_DELTA/COVERED_BY/PENDING_EXTERNAL/CONFLICT.

### D20-CTRL-01-T08

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Přiřadit konečnou práci, primárního analytika a nezávislého reviewera. Jen CTRL je startovní hard gate; nedostupný peer receipt nesmí zablokovat všechny nezávislé tasks.

**Povinný výstup:** assignment-ledger.json: jediný aktivní owner/task, outputs, budget, stop conditions, review owner.

### D20-CTRL-01-T09

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Zaznamenat bezpečnost existujících testů: syntetická data, izolované DB/SpiceDB/store; chybějící infrastrukturu neřešit přístupem k demu či live bucketu.

**Povinný výstup:** environment-preflight.json, demo NOT_RUN/NO_AGENT_ACCESS, required_for_implementation_closure=false, closure_blocker=false.

## Akceptační a kontrolní cases

Cases ověřují příslušný analytický kontrakt nebo přesně vymezené produktové assertion. Při převzetí důkazu se nevykonává nový produktový test. Pro negativní produktový case doložit typovaný neúspěch i nepřítomnost neoprávněného write/grantu/side effectu.

### D20-CTRL-01-C01

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Pracovní cwd je ontos-analysis a app/ neexistuje.
When Koordinátor vyhodnotí source routing.
Then Nevznikne finding missing implementation; čte se ontos na připnutém SHA.
```

### D20-CTRL-01-C02

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Issue je closed, ale příslušný PR merged=false.
When Vzniká merge ledger.
Then Closure ani existence PR není důkaz main; hledá se superseding merge a konkrétní code evidence.
```

### D20-CTRL-01-C03

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Starší GOLD a novější zaznamenané schválení si odporují.
When Posuzuje se konkrétní requirement.
Then Obě autority jsou citované a účinný scope nebo AUTHORITY_CONFLICT je explicitní; žádná tichá změna produktu.
```

### D20-CTRL-01-C04

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Sedm historical not_planned potomků obsahuje staré formulace bez Current.
When Vzniká denominator.
Then Nejsou aktivovaná, nepočítají se jako chybějící V2/UI/Privacy implementace a původní vztahy zůstávají nedotčené.
```

### D20-CTRL-01-C05

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Přesné shared assertion má kompatibilní receipt v #34.
When Plánuje se test.
Then Receipt se pouze převezme s INHERITED_EXECUTION/COVERED_BY, nevznikne další lokální provedení.
```

### D20-CTRL-01-C06

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Receipt #77 chybí nebo má jiné actor/scope/config.
When Rozděluje se práce.
Then PENDING_EXTERNAL nebo STALE_OR_MISSING; běží nezávislé lokální části a žádný takeover.
```

### D20-CTRL-01-C07

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Během auditu postoupí main.
When Provádí se finální delta check.
Then Původní verdict zůstane vázán na run SHA; pouze zasažené assertions se invalidují s novým fingerprintem.
```

### D20-CTRL-01-C08

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Demo není agentům dostupné.
When Koordinátor vyhodnotí preflight a closure.
Then Demo není blocker ani PASS; povinné dostupné Ontos acceptance se vyhodnotí samostatně.
```

## Povinné zpracování D20-Q review registru

CTRL ověří mapping všech D20-Q01–D20-Q13 na jeden canonical child a že se nepřevádějí na nové leaf/case ID; zaznamená shared-audit receipts a source authority. `D20-Q08`, `D20-Q09`, `D20-Q11` jsou already-covered review, nikoli další runtime scope.

**Kanonický registr:** [QUESTIONS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/QUESTIONS.md) · [question-register.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/control/question-register.json). Otázkový ID není GitHub issue; `#` jen pro GitHub issues. Žádná nová native issue vazba, žádné automatické aktivační změny; 92 leaf / 81 case IDs zůstává.

## Povinný záznam na nejnižší úrovni

Každý leaf má disposition a source permalink + SHA + path/symbol. Každý contract record uvádí data/policy/storage/lifecycle ownera; public entrypoint a schema/version; pole/povinnost/validaci/tenant/ResourceRef; actor/company scope a permission; currentness a úplnost; typed errors; idempotency/retry/partial failure; DB writer/migraci; compatibility a outage behavior. Každý finding: requirement → code/contract → skutečný projev/evidence → impact → owner → minimální návrh → regression assertions → rollout/rollback či no-change. Nové rozhodnutí je PROPOSED, nikoli schválené.

Každá evidence má `result`, `level`, `origin`, `claim_type`, source/build/test hashes, přesný case/test/command, prostředí a real/substituted boundary. Nepřenášet PASS mezi odlišnými scopes nebo providers.

## Výstupy

**RUN_ROOT:** `ontos-analysis-output-2026-11-d20-documents-ownership/runs/<run_id>/`. **TASK_ROOT:** `RUN_ROOT/tasks/D20-CTRL-01/`. Worker zapisuje jen do TASK_ROOT. Cesty níže začínající `control/`, `report/` nebo `tests/` jsou kanonické relativně k RUN_ROOT a zapisuje je jen koordinátor; worker předá draft ve svém TASK_ROOT. Ostatní názvy jsou task-local podklady. Koordinátor z nich skládá jediné globální registry podle PROCESS.

Společné task-local: `assignment.json`, `leaf-results.json`, `owner-contracts.json`, `acceptance.json`, `result.json`, `review.json`.

- `control/baseline.json`
- `control/requirements.json`
- `control/decisions.json`
- `control/merge-ledger.json`
- `control/scope-routing.json`
- `control/assignment-ledger.json`
- `control/environment-preflight.json`

## Definition of Done

- Všechny aktivní D20 požadavky mají autoritu, ownera a právě jedno přiřazení.
- Žádný historical child ani peer audit nebyl aktivován nebo změněn.
- Preflight závěr odděluje source access, runtime readiness a test environment; run ID je jediné.
- Každý leaf/case má explicitní disposition/result a evidence; žádný silent skip.
- Jeden primární pass + nezávislé kritické review, nejvýše jeden cílený supplement a jeden technický resume. Dva pokusy nad stejnými vstupy bez nového důkazu → STOP/BLOCKED.
- Žádná native issue vazba, product mutation, demo gate ani převzetí cizí canonical práce.
