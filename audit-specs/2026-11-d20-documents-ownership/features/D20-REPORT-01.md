# D20-REPORT-01 — Nezávislé review, show-me HTML a uzavření analytického běhu

**Textový parent:** [#104](https://github.com/TechsioCZ/ontos-analysis/issues/104) · **Větev:** [audit/2026-11-d20-documents-ownership](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-d20-documents-ownership) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/PROCESS.md) · [Specifikace](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/features/D20-REPORT-01.md)

## Závazný mandát pro samostatné spuštění tohoto child

**WORKING + OUTPUT:** `TechsioCZ/ontos-analysis`, větev `audit/2026-11-d20-documents-ownership`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, aktuální `main` připnutý v D20-CTRL-01. Přípravný snapshot je `cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc` (28. 11. 2026). Produktové `app/...` a `docs/...` patří do SOURCE; jejich nepřítomnost v analysis cwd není chybějící implementace.

Výstupem je kontrola a detailní návrh změn. Neprovádět product code/config/DB/issue/PR/label/branch zápisy, deploy, live efekt ani spuštění remote provider testu. Bezpečné existující testy pouze po preflightu v oddělené disposable kopii s izolovanými službami. Chybějící test se specifikuje, neimplementuje. Neaktivovat projektové přílohy, odložené funkce ani historical not_planned issues. Tato příprava nových analysis issues je uživatelem autorizovaná; auditní běh sám další issues nevytváří.

**PO: Agenti nemají a nebudou mít přístup k demu. Provedené ani neprovedené testování na demu není blocker pro uzavření implementovaných issues v Ontos.** Demo: `NOT_RUN / NO_AGENT_ACCESS`, `required_for_implementation_closure=false`, `closure_blocker=false`. Není nutný demo login ani čekání na testy člověka. Toto pravidlo nemění skutečnou vadu nebo chybějící povinnou acceptance v aktivním Ontos scope. Audit pouze doporučuje closure, žádné Ontos issue neuzavírá.

**Ownership:** D20 je Core-owned schopnost nad `core.media_assets` a `core.media_links`, nikoli nový MicroVertical/DMS. Každá skutečná mikrovertikála vlastní svoje business data, assignments, význam, pravidla, decisions, accepted historii a lifecycle. Core se nestává vlastníkem těchto faktů. Shell je host/transport; jen kompatibilní veřejné kontrakty, žádné cizí private SQL/import/migration/write ani společná business transakce. Accepted výjimky z implementace vyhodnotit podle konkrétní autority, ne plošným zákazem veřejného Core SDK.

**Deduplikace:** `LOCAL_DELTA` je pouze unikátní D20 assertion nebo změna oproti kompatibilnímu existujícímu důkazu. #34 vlastní společný Media access/runtime/Current, #77 integrity recorder/enrollment usage, #41/#42 globální graph/release/private hranice, #95–#98 platform bootstrap/host/drain. `COVERED_BY` / `EXTERNAL_REFERENCE` znamená kontrolu applicability a převzetí důkazu, nikdy druhé provedení téhož testu/trace/fix/review. Pokud je i lokální assertion totožná s canonical scope, D20-CTRL-01 ji překlasifikuje na external před assignmentem. Chybějící receipt → `PENDING_EXTERNAL`, stale → `STALE_OR_MISSING`, rozpor → `CONFLICT`; žádný automatický takeover nebo hard wait na celý cizí root. Staré routing větve se nemění.

**Výchozí stav:** auditní task `NOT_STARTED`, všechny níže navržené cases `NOT_RUN`. Již existující CI evidence je `INHERITED_EXECUTION`, nikdy nový test vykonaný v této přípravě. `SEALED` znamená dokončenou analýzu, nikoli implementaci PASS. Oddělovat result, evidence level, origin a claim type; žádný PASS ze samotného GOLD, closed, merged, schématu nebo test fixture.


## Předstartovní integrační rozšíření D22 — závěrečné nezávislé review

**Autorita:** [D22 PO R1/R7](https://github.com/TechsioCZ/ontos/issues/1598#issuecomment-7253679446) · [Ontos #1443 — Core handoff](https://github.com/TechsioCZ/ontos/issues/1443#issuecomment-7253941361) · [Ontos #1446 — conditional E2E](https://github.com/TechsioCZ/ontos/issues/1446#issuecomment-7253942817) · [předstartovní evidence a source delta](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/PRE-RUN-DELTA-2026-11-30.md). Ověřit aktuální body/comments na run freeze, ne předpokládat, že schválený target je již merged/passed.

**Scoped gate:** Toto je přijatá **úzká** delta nad existujícím `status:now` scope #1443/#1446, nikoli nová obecná business doména. V1 Current `revision=1`, původní bytes/ResourceRef/Catalog port beze změny. Povinnost pozitivního document→Core→D21→D22 důkazu se váže na konkrétní schválený dokumentový typ/formu. ATTACHMENT bez samostatného schválení neaktivovat; [Ontos #1668](https://github.com/TechsioCZ/ontos/issues/1668) je `status:later`. Chybějící schválený případ musí mít doloženou applicability, nikdy fake PASS nebo vymyšleného producenta. Core Access/SpiceDB, owner business policy a D21/D22 odpovědnosti nepřevádět mezi moduly. Obecné Media/access assertions patří [ontos-analysis #34](https://github.com/TechsioCZ/ontos-analysis/issues/34), integrity [#77](https://github.com/TechsioCZ/ontos-analysis/issues/77), release boundaries [#42](https://github.com/TechsioCZ/ontos-analysis/issues/42).

**Doplnit do D20-REPORT-01-T01/T02/T03/T04/T05/T07/T08:**

1. Reviewer **samostatně** revaliduje P0 source SHA/authority freeze, aktualizované komentáře GOLD/supersession a materialitu výchozího source diffu (pozn. k 30. 11. pozorováno 63 commitů/157 změněných souborů oproti `cb5fb21f`, nejde o vlastní run freeze). Každý `close_recommended=true` u #1443 a #1446 musí mít explicitní verdict pro jejich schválenou podmíněnou D22 deltu.
2. Závěrečný HTML report musí odlišit: původní D20 Core Media/Catalog V1 PASS evidence, nový **APPROVED_TARGET** owner-mediated handoff, jeho skutečný `IMPLEMENTED_ON_MAIN/E2E_NATIVE/NOT_PROVEN` status a conditional applicability pro LINK/ATTACHMENT a schválený type/form. Bez schválení nesmí pozitivní důkaz vymyslet ani automaticky počítat neschválený ATTACHMENT jako blocker. Provider delivery/Privacy outcome není D20 E2E.
3. Report zachová úplnost 11 children, 92 leaf tasks, 81 cases a 13 D20-Q questions (každý má disposition nebo unresolved); žádné přidávání case ID nebo fake PASS. Původní Ontos #1443/#1446 a zdroje D22 R1/R7 mají přesné permalinky; historický snapshot a současný run mají odlišné SHA. Demo zůstává non-gating; žádné mutace v Ontos, žádné native sub-issues.
4. Nezávislé review porovná accepted target vs. observed code, případné PROPOSED fixy vs. existing owners, a specificky kontroluje, že nejde o nový DMS, blanket ACL, D22 Media bypass ani LATER #1668 aktivaci. Konkrétní authority konflikt vrátí na HITL; po bounded pass STOP.

**Output:** `report/authority-delta.json`, `report/document-owner-handoff.html-section`, `review/d22-addendum-closure-checks.json` jako **plánované** artefakty finálního běhu, ne již existující PASS.

## Cíl a owner

Vydat jeden srozumitelný, důkazně pravdivý výsledek kontroly D20, s ownership mapou, coverage a closure doporučeními. Přehled musí fungovat offline a rozlišovat specifikaci od vykonaného auditu.

**Owner:** Nezávislý reviewer + koordinátor.

**Ontos issues:** [ontos#1428](https://github.com/TechsioCZ/ontos/issues/1428).

## Lokální scope

- Nezávislé kritické review nových findings a close_recommended verdiktů.
- Finální report z kanonických dat, úplná coverage všech IDs a konečný STOP.
- HTML podle humanlayer show-me: kompaktní hranice, skutečné názvy, desktop/mobile/print, lokální data.

## Canonical handoffy

- [ontos-analysis#34](https://github.com/TechsioCZ/ontos-analysis/issues/34): Převzaté canonical review se neopakuje; hodnotí se jen jeho applicability.
- [ontos-analysis#77](https://github.com/TechsioCZ/ontos-analysis/issues/77): Převzatý integrity verdict/review zůstává správně atribuovaný.

## Připnuté source anchors

- [`app/docs/architecture/CORE_MEDIA.md`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/docs/architecture/CORE_MEDIA.md)

Při vlastním běhu ověřit existenci/symbol i účinné kontrakty na run SHA; source link je přípravná navigace, nikoli automatický runtime důkaz.

## Konečné leaf tasks

### D20-REPORT-01-T01

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Nezávislý reviewer zkontroluje všechny critical/high findings, authority conflicts a všechny close_recommended=true proti přesné aktivní acceptance a merge evidence.

**Povinný výstup:** review.json s reviewer identity, evidence refs, ACCEPT/CHANGES_REQUIRED/BLOCKED; žádné self-review.

### D20-REPORT-01-T02

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Přezkoumat contract registry na společných rozhraních: ResourceRef, Current semantics, actor/company scope, batch completeness, errors a owner of write. Vyžádat pouze chybějící konkrétní assertion, ne nový plošný audit.

**Povinný výstup:** contract-review.json a nejvýše jeden cílený supplement s jasným delta ID.

### D20-REPORT-01-T03

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Ověřit všechny task/leaf/case IDs, external receipts, required artifacts a per-issue verdicts; žádné silent skip, double count nebo vlastní PASS z cizího testu.

**Povinný výstup:** coverage-validation.json: úplné množiny, duplicity, nesoulady a dispositions.

### D20-REPORT-01-T04

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Vytvořit report/index.html z ledgeru. Vedle každého claimu source/evidence, owner a status; mapa Core→Shell→Catalog a vyznačené downstream handoffy, tabulka issues a findings.

**Povinný výstup:** Self-contained HTML bez CDN/analytics/network fetch, filtrování, přístupné tabulky, odkazy a print styl.

### D20-REPORT-01-T05

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Zobrazit demo non-gating, provider limity a konkrétní nezodpovězené body; preparation HTML a audit report mít jiný titulek/status, žádné statické zelené badge pro NOT_RUN.

**Povinný výstup:** report-model.json oddělující snapshot, inherited evidence, own execution a proposal.

### D20-REPORT-01-T06

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Ověřit HTML na desktopu i mobilu, bez horizontal overflow, čitelná keyboard focus a contrast, funkční filtry/copy a escaped source text; kontrola reportu není produktový E2E.

**Povinný výstup:** report/validation.json a lokální screenshoty s přesnou viewport velikostí.

### D20-REPORT-01-T07

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Znovu ověřit source/authority delta od freeze, vyhodnotit materialitu a označit affected IDs. Uzavřít lokální work jako SEALED nebo konkrétní BLOCKED; peer pending neznamená automatickou další smyčku.

**Povinný výstup:** final-delta.json, unresolved.json, run-summary.json a explicitní STOP.

### D20-REPORT-01-T08

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Připravit finální copy/paste textový root structure a per-product next action. Nevytvářet native vztahy, neuzavírat Ontos issues a neoznačovat analýzu za implementaci.

**Povinný výstup:** root-structure.txt a concise summary s odkazy na jediný kanonický report.

## Akceptační a kontrolní cases

Cases ověřují příslušný analytický kontrakt nebo přesně vymezené produktové assertion. Při převzetí důkazu se nevykonává nový produktový test. Pro negativní produktový case doložit typovaný neúspěch i nepřítomnost neoprávněného write/grantu/side effectu.

### D20-REPORT-01-C01

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Task má pouze statický code trace.
When Report ukazuje výsledky.
Then Zobrazuje STATIC, nikoli E2E PASS nebo inherited execution.
```

### D20-REPORT-01-C02

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Peer receipt chybí, všechny lokální části mají výsledek.
When Končí bounded run.
Then Report ukáže PENDING_EXTERNAL s konkrétním next step; běh STOP a žádné automatické opakování.
```

### D20-REPORT-01-C03

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given close_recommended=true nemá přesnou evidence pro aktivní AC.
When Nezávislý reviewer kontroluje verdict.
Then CHANGES_REQUIRED/INSUFFICIENT_EVIDENCE; jeden cílený supplement, ne close.
```

### D20-REPORT-01-C04

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Claim obsahuje HTML znak nebo cizí source text.
When Renderuje se report.
Then Text je escaped, nedojde ke script injection ani načtení externího resource.
```

### D20-REPORT-01-C05

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Viewport 390 px nebo tisk do PDF.
When Čte se owner mapa a issue tabulka.
Then Hlavní vztahy a stavy jsou dostupné bez rozbitého layoutu; neobětují se source odkazy.
```

### D20-REPORT-01-C06

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Audit skončil SEALED a část evidence zůstala NOT_RUN.
When Čte se finální zpráva.
Then SEALED je stav dokončení analýzy, ne plošný runtime PASS; produktové verdikty zůstávají jednotlivé.
```

### D20-REPORT-01-C07

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Zadání požaduje pouze textový strom.
When Publikuje se root structure.
Then Umbrella a child odkazy jsou textové; nevznikne native parent/sub-issue ani dependency mutation.
```

## Povinné zpracování D20-Q review registru

REPORT ověří 13/13 disposition a zobrazí je samostatně v offline HTML: owner, mode, evidence, závěr, potřebné HITL; neumí je vydávat za nový green test. Formální baseline 92 leaf / 81 cases se nemění.

**Kanonický registr:** [QUESTIONS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/QUESTIONS.md) · [question-register.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/control/question-register.json). Otázkový ID není GitHub issue; `#` jen pro GitHub issues. Žádná nová native issue vazba, žádné automatické aktivační změny; 92 leaf / 81 case IDs zůstává.

## Povinný záznam na nejnižší úrovni

Každý leaf má disposition a source permalink + SHA + path/symbol. Každý contract record uvádí data/policy/storage/lifecycle ownera; public entrypoint a schema/version; pole/povinnost/validaci/tenant/ResourceRef; actor/company scope a permission; currentness a úplnost; typed errors; idempotency/retry/partial failure; DB writer/migraci; compatibility a outage behavior. Každý finding: requirement → code/contract → skutečný projev/evidence → impact → owner → minimální návrh → regression assertions → rollout/rollback či no-change. Nové rozhodnutí je PROPOSED, nikoli schválené.

Každá evidence má `result`, `level`, `origin`, `claim_type`, source/build/test hashes, přesný case/test/command, prostředí a real/substituted boundary. Nepřenášet PASS mezi odlišnými scopes nebo providers.

## Výstupy

**RUN_ROOT:** `ontos-analysis-output-2026-11-d20-documents-ownership/runs/<run_id>/`. **TASK_ROOT:** `RUN_ROOT/tasks/D20-REPORT-01/`. Worker zapisuje jen do TASK_ROOT. Cesty níže začínající `control/`, `report/` nebo `tests/` jsou kanonické relativně k RUN_ROOT a zapisuje je jen koordinátor; worker předá draft ve svém TASK_ROOT. Ostatní názvy jsou task-local podklady. Koordinátor z nich skládá jediné globální registry podle PROCESS.

Společné task-local: `assignment.json`, `leaf-results.json`, `owner-contracts.json`, `acceptance.json`, `result.json`, `review.json`.

- `review.json`
- `coverage-validation.json`
- `report/index.html`
- `report/validation.json`
- `final-delta.json`
- `run-summary.json`
- `root-structure.txt`

## Definition of Done

- Report je vizuálně ověřen a obsahově odpovídá ledgeru.
- Každé issue i každý leaf/case má explicitní výsledek/disposition.
- Běh je ukončen a Ontos ani peer branches/issues nebyly změněny.
- Každý leaf/case má explicitní disposition/result a evidence; žádný silent skip.
- Jeden primární pass + nezávislé kritické review, nejvýše jeden cílený supplement a jeden technický resume. Dva pokusy nad stejnými vstupy bez nového důkazu → STOP/BLOCKED.
- Žádná native issue vazba, product mutation, demo gate ani převzetí cizí canonical práce.
