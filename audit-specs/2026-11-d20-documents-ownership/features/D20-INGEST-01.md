# D20-INGEST-01 — Upload intent, potvrzení bytes a reconciliation schválené implementace

**Textový parent:** [#104](https://github.com/TechsioCZ/ontos-analysis/issues/104) · **Větev:** [audit/2026-11-d20-documents-ownership](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-d20-documents-ownership) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/PROCESS.md) · [Specifikace](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/features/D20-INGEST-01.md)

## Závazný mandát pro samostatné spuštění tohoto child

**WORKING + OUTPUT:** `TechsioCZ/ontos-analysis`, větev `audit/2026-11-d20-documents-ownership`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, aktuální `main` připnutý v D20-CTRL-01. Přípravný snapshot je `cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc` (28. 11. 2026). Produktové `app/...` a `docs/...` patří do SOURCE; jejich nepřítomnost v analysis cwd není chybějící implementace.

Výstupem je kontrola a detailní návrh změn. Neprovádět product code/config/DB/issue/PR/label/branch zápisy, deploy, live efekt ani spuštění remote provider testu. Bezpečné existující testy pouze po preflightu v oddělené disposable kopii s izolovanými službami. Chybějící test se specifikuje, neimplementuje. Neaktivovat projektové přílohy, odložené funkce ani historical not_planned issues. Tato příprava nových analysis issues je uživatelem autorizovaná; auditní běh sám další issues nevytváří.

**PO: Agenti nemají a nebudou mít přístup k demu. Provedené ani neprovedené testování na demu není blocker pro uzavření implementovaných issues v Ontos.** Demo: `NOT_RUN / NO_AGENT_ACCESS`, `required_for_implementation_closure=false`, `closure_blocker=false`. Není nutný demo login ani čekání na testy člověka. Toto pravidlo nemění skutečnou vadu nebo chybějící povinnou acceptance v aktivním Ontos scope. Audit pouze doporučuje closure, žádné Ontos issue neuzavírá.

**Ownership:** D20 je Core-owned schopnost nad `core.media_assets` a `core.media_links`, nikoli nový MicroVertical/DMS. Každá skutečná mikrovertikála vlastní svoje business data, assignments, význam, pravidla, decisions, accepted historii a lifecycle. Core se nestává vlastníkem těchto faktů. Shell je host/transport; jen kompatibilní veřejné kontrakty, žádné cizí private SQL/import/migration/write ani společná business transakce. Accepted výjimky z implementace vyhodnotit podle konkrétní autority, ne plošným zákazem veřejného Core SDK.

**Deduplikace:** `LOCAL_DELTA` je pouze unikátní D20 assertion nebo změna oproti kompatibilnímu existujícímu důkazu. #34 vlastní společný Media access/runtime/Current, #77 integrity recorder/enrollment usage, #41/#42 globální graph/release/private hranice, #95–#98 platform bootstrap/host/drain. `COVERED_BY` / `EXTERNAL_REFERENCE` znamená kontrolu applicability a převzetí důkazu, nikdy druhé provedení téhož testu/trace/fix/review. Pokud je i lokální assertion totožná s canonical scope, D20-CTRL-01 ji překlasifikuje na external před assignmentem. Chybějící receipt → `PENDING_EXTERNAL`, stale → `STALE_OR_MISSING`, rozpor → `CONFLICT`; žádný automatický takeover nebo hard wait na celý cizí root. Staré routing větve se nemění.

**Výchozí stav:** auditní task `NOT_STARTED`, všechny níže navržené cases `NOT_RUN`. Již existující CI evidence je `INHERITED_EXECUTION`, nikdy nový test vykonaný v této přípravě. `SEALED` znamená dokončenou analýzu, nikoli implementaci PASS. Oddělovat result, evidence level, origin a claim type; žádný PASS ze samotného GOLD, closed, merged, schématu nebo test fixture.


## Cíl a owner

Srovnat detailní D20 business invarianty se skutečně mergnutým reserve → stream → confirm modelem a pozdějšími zaznamenanými rozhodnutími. Rozlišit původní upload intent, jednotlivý HTTP pokus a jednotlivou Core Action Invocation; nezaměnit nové confirm key s novým Media Assetem. Výstupem je nejmenší návrh upřesnění specifikace nebo skutečně chybějícího chování u správného ownera. Nejde o opakovaný implementační ani privacy audit.

**Owner:** Core Media; Core Action runtime pouze pro vlastní idempotency kontrakt, Shell pouze pro transport.

**Ontos issues:** [ontos#1428](https://github.com/TechsioCZ/ontos/issues/1428), [ontos#1430](https://github.com/TechsioCZ/ontos/issues/1430), [ontos#1432](https://github.com/TechsioCZ/ontos/issues/1432), [ontos#1433](https://github.com/TechsioCZ/ontos/issues/1433), [ontos#1434](https://github.com/TechsioCZ/ontos/issues/1434), [ontos#1443](https://github.com/TechsioCZ/ontos/issues/1443).

## Lokální scope

- Normativní reconciliation: GOLD #1433/#1434, ADR-0031, Recorded decisions 19.–26. listopadu a pinned implementace; každý rozpor vyhodnotit jako ratifikovanou odchylku, skutečný defect, neověřený předpoklad nebo chybějící evidence.
- Durable identita upload intentu oproti per-attempt confirm key, committed reply a prokazatelnému outcome. Samostatný upload po potvrzeném neúspěchu se nesmí zaměnit s opakováním confirm stejného assetu.
- Závazný význam odpovědí uploaded/ready, potvrzených vs. deklarovaných size/SHA256, hranice DB transakce a provider IO; neprůkazné mezistavy nesmějí získat fake success.
- Pouze rozdíl, který není již pokryt kompatibilním receipt #34; všechny společné runtime assertions a jejich review zůstávají #34. Nové fyzické mazání, product limit, skener či workflow není schválený delta scope.

## Canonical handoffy

- [ontos-analysis#34](https://github.com/TechsioCZ/ontos-analysis/issues/34): Kanonický vykonavatel společného upload/confirm/read/download flow, idempotence, revoke, cross-tenant a partial-failure assertions; přebírat DOWN-02-T01/T02/T06/T08 a DOWN-02-C01/C03/C06/C07. Kompatibilní receipt znamená reuse, ne druhý test.
- [ontos-analysis#77](https://github.com/TechsioCZ/ontos-analysis/issues/77): Proven integrity failure a durable recorder/enrollment; tento task může popsat moment předání evidence, nikoli znovu auditovat nebo testovat samotný recorder.

## Připnuté source anchors

- [`app/docs/architecture/CORE_MEDIA.md`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/docs/architecture/CORE_MEDIA.md)
- [`app/packages/core-runtime/src/media/ingest.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/media/ingest.ts)
- [`app/packages/core-runtime/src/media/byte-stream.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/media/byte-stream.ts)
- [`app/packages/core-runtime/src/media/confirm-upload.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/media/confirm-upload.ts)
- [`app/packages/core-runtime/src/media/reconciliation.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/media/reconciliation.ts)
- [`app/packages/core-runtime/src/media/verification.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/media/verification.ts)
- [`app/packages/core-runtime/src/media/repository.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/media/repository.ts)
- [`app/packages/core-runtime/src/media/upload-contract.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/media/upload-contract.ts)
- [`app/packages/core-runtime/src/modules/actions/upload-asset.action.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/modules/actions/upload-asset.action.ts)
- [`app/packages/core-runtime/src/modules/actions/confirm-asset.action.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/modules/actions/confirm-asset.action.ts)
- [`app/packages/core-runtime/tests/integration/core-media-upload-edge.test.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/tests/integration/core-media-upload-edge.test.ts)
- [`app/apps/shell-super-app/tests/integration/core-media-e2e-recovery-faults.test.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/apps/shell-super-app/tests/integration/core-media-e2e-recovery-faults.test.ts)

Při vlastním běhu ověřit existenci/symbol i účinné kontrakty na run SHA; source link je přípravná navigace, nikoli automatický runtime důkaz.

## Konečné leaf tasks

### D20-INGEST-01-T01

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Vytvořit mapu každého aktivního D20 tvrzení o přijetí souboru: přesný GOLD comment/BR/case, pozdější Recorded decision, kód na připnutém SHA a důkaz. Zvlášť vyřešit vrácení Media Asset ID již v uploaded, povinný klientský size/SHA256 a provider-protocol odmítnutí příliš velkého objektu. Pozdější dokumentovaný souhlas označit REPORTED_APPROVED, dokud není doložen přesný rozhodovací podklad; návrh opravy nesmí automaticky vracet dřívější variantu.

**Povinný výstup:** requirements-reconciliation.json s authority_ref, decision_ref, code_ref, disposition, closure_effect a proposed_owner_delta pro každé tvrzení.

### D20-INGEST-01-T02

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Na symbolech uploadAssetAction, confirmAssetRequest, confirmReservedUpload a reconcileUncertainUpload popsat durable intent ID, reserve Action Invocation ID, mediaAssetId, HTTP Idempotency-Key, confirm attempt key a correlation. Doložit, která identita se při retry zachovává a která se úmyslně mění; stejný asset neznamená automaticky totožný HTTP response, nový confirm attempt neznamená nový nezávislý upload.

**Povinný výstup:** intent-attempt-map.json a stavová tabulka request → durable effect → replay/refusal → recovery; žádný návrh druhého idempotency store.

### D20-INGEST-01-T03

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Rozebrat konkrétní persistované sloupce před a po seal v mediaAssetRepositoryFromTransaction.reserve/transition a confirmAssetAction. Označit unsealed caller claim, skutečně načtenou délku/digest, sealedAt a technický pin. Prověřit pravdivost názvů veřejných polí a statusů: uploaded ID je rezervace, pouze ready je usable success. Název, MIME ani stejný hash nejsou deduplikační identita. Vlastníkem schema/field definic je D20-ID-01-T02. Zde pouze provenance hodnot a přechody reserve→seal; CURRENT-T01 vlastní read guarantees. Žádné duplicitní assertions.

**Povinný výstup:** upload-state-contract.md se vstupy, výstupy, podmíněnými writes, invariants a přesnými citations; případné změny jsou návrhy pouze v analysis.

### D20-INGEST-01-T04

**Routing:** `COVERED_BY` · **Canonical:** [ontos-analysis#34](https://github.com/TechsioCZ/ontos-analysis/issues/34).

Převzít společný native důkaz o dvou nezávislých uploadech, stejném intent retry, odlišném payloadu, timeoutu po provider zápisu, DB confirm selhání a konkurenci. Mapovat existující assertion #34 na tento audit bez nové exekuce a bez nové review stejné root cause. Receipt musí uvádět source/contract/provider/scope fingerprint; chybějící nebo nekompatibilní receipt označit PENDING_EXTERNAL či STALE_OR_MISSING.

**Povinný výstup:** external-receipts.json s canonical_issue=34, canonical_leaf/case, exact assertion, kompatibilitou a evidence_ref.

### D20-INGEST-01-T05

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Vyjádřit provider/DB mezistavy a nejistotu jako důkazní tabulku: reserve committed/bytes absent, bytes committed/answer lost, verified bytes/confirm write rejected, ready/response lost, failed/retry. Rozlišit Content-Length refusal před providerem, payload conflict, unprovable read-back a konečnou proven mismatch. Prověřit, že dokumentace neslibuje atomický commit provideru s PostgreSQL a že nový upload není automatická náhrada nejistého původního intentu.

**Povinný výstup:** recovery-reconciliation.json s evidence_needed, current_behavior, authority_alignment, recovery_owner a no-change nebo minimální specifikační delta.

### D20-INGEST-01-T06

**Routing:** `COVERED_BY` · **Canonical:** [ontos-analysis#34](https://github.com/TechsioCZ/ontos-analysis/issues/34).

Převzít common permission a tenant/principal/Legal Entity guard assertions pro byte hop a confirm z #34. Zde pouze připojit tvrzení z authority ledgeru, včetně accepted risk zápisu bytes před fresh confirm decision pro uploaded row; neobjednat druhou obecnou auth suite.

**Povinný výstup:** coverage-map.json od D20 requirement ID na DOWN-02 canonical assertion a rozhodnutí přijmout/nepřijmout receipt.

### D20-INGEST-01-T07

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Zpracovat unikátní D20 mezeru mezi komentářem 'reconcile původní Core Action' a implementací 'nový confirm key, původní asset'. Určit, zda všechny scope/currentness, request-hash conflict, committed-reply a no-second-effect invarianty nadále platí. Pokud je odchylka pouze slovní, navrhnout přesnou změnu specifikace. Pokud důkaz chybí, zapsat hypotézu a cílený delta assertion k ownerovi; neupravovat globální Core runtime ani nevytvářet alternativní upload orchestrátor.

**Povinný výstup:** remediation-design.md s exact affected owner/files/symbols, before/after contract, no-change rationale nebo malým delta plánem a odkazem na externí evidence.

### D20-INGEST-01-T08

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Uzavřít traceability všech původních D20 acceptance bodů v této oblasti a předat rootu per-product closure relevance. Oddělit implementaci mergnutou na main, neprovedený auditový delta case, explicitně schválenou odchylku a nutné product doplnění. Demo vždy NO_AGENT_ACCESS/closure_blocker=false; reálný chybějící důkaz nesmí být překryt tímto pravidlem.

**Povinný výstup:** result.json + closure-input.json s pokrytím všech leaf/case IDs, výsledkem analýzy a konkrétním unresolved reason; žádné změny Ontos issue states.

## Akceptační a kontrolní cases

Cases ověřují příslušný analytický kontrakt nebo přesně vymezené produktové assertion. Při převzetí důkazu se nevykonává nový produktový test. Pro negativní produktový case doložit typovaný neúspěch i nepřítomnost neoprávněného write/grantu/side effectu.

### D20-INGEST-01-C01

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given GOLD popisuje úspěch po potvrzení bytes, implementace vrací reserve ID ve stavu uploaded a pozdější rozhodnutí tento tvar schvaluje.
When Auditor srovná přesné tvrzení, potvrzené rozhodnutí, upload response schema a confirm response na stejném SHA.
Then Reserve se neoznačí jako hotový upload ani automaticky jako defect; tabulka oddělí rezervaci a usable ready. Chybějící rozhodovací zdroj zůstane nejistotou autority.
```

### D20-INGEST-01-C02

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Původní bytes již mohou být u providera, confirm attempt A skončil 503 a klient použije key B pro tentýž mediaAssetId.
When Reconciliation mapa porovná identity, aktuální confirm gate a podmíněný transition; společný runtime průchod je referencován z #34.
Then Nový confirm key se nevyhodnotí jako nový business upload; požadovaný invariant je jeden původní asset a žádný druhý seal/nezávislý účinek. Bez kompatibilního důkazu není runtime PASS.
```

### D20-INGEST-01-C03

**Mode:** `EXTERNAL_REFERENCE` · canonical [ontos-analysis#34](https://github.com/TechsioCZ/ontos-analysis/issues/34) · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Kanonický #34 má nebo dosud nemá důkaz dvou shodných nezávislých souborů, stejného intent retry a konfliktu jiných bytes.
When Audit ověří receipt fingerprint a konkrétní assertions DOWN-02-C01/C06.
Then Kompatibilní evidence se použije jednou; absence je PENDING_EXTERNAL, mismatch STALE_OR_MISSING, konflikt CONFLICT; stejný test se zde nespustí.
```

### D20-INGEST-01-C04

**Mode:** `EXTERNAL_REFERENCE` · canonical [ontos-analysis#34](https://github.com/TechsioCZ/ontos-analysis/issues/34) · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Provider commit mohl uspět a DB confirm byl odmítnut nebo jeho odpověď nedošla.
When Auditor přiřadí existující native recovery důkaz #34 k odpovídajícímu mezistavu a intentu.
Then Žádná automatická náhradní kopie, žádný fake ready/failed bez důkazu a žádné tvrzení o atomické provider+DB transakci; bez receipt pravdivá neověřenost.
```

### D20-INGEST-01-C05

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Upload nese chybějící nebo nesouhlasící Content-Length, nesprávný SHA256, krátké tělo nebo přerušený read-back.
When Auditový kontrakt porovná mapování těchto odlišných situací na refusal/conflict/uncertain/proven failure.
Then Návrh zachová konkrétní rozdíly 411/409/retryable 503/proven failure a nepožaduje failed jen z timeoutu. Runtime ověření zůstává kanonickému ownerovi.
```

### D20-INGEST-01-C06

**Mode:** `EXTERNAL_REFERENCE` · canonical [ontos-analysis#34](https://github.com/TechsioCZ/ontos-analysis/issues/34) · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Byte hop u uploaded row zapisuje nejvýše rezervované bytes před rozhodnutím confirm a dokumentuje accepted risk.
When Audit přijímá scope/permission a zero-unauthorized-effect assertions od #34.
Then Receipt musí rozlišit přípustný unsealed byte side effect od zakázaného ready seal; nesmí předstírat nulové provider writes po revoke, pokud je dnešní schválený kontrakt připouští.
```

### D20-INGEST-01-C07

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Společný případ není doložen, demo je nepřístupné a existuje návrh úpravy pouze slovní specifikace.
When Root posuzuje ukončení analýzy a doporučení product closure.
Then Dokončená analýza může být SEALED s PENDING_EXTERNAL; chybějící demo není blocker, chybějící povinný native důkaz se však nepřepíše na PASS ani na implemented.
```

## Doplňující doménové review otázky — povinný handoff z umbrella #104

**Povinná doménová review otázka, nikoli nový přijatý produktový requirement.** Všechny výsledky začínají `NOT_REVIEWED`. Doplň jen skutečně nepokrytou D20 delta; jinak `COVERED_BY_EXISTING`, `PENDING_EXTERNAL`, `NO_CHANGE`, `AUTHORITY_CONFLICT`, `DECISION_REQUIRED` nebo `FUTURE_SCOPE` s přesnou evidencí. Nenahrazuje existující leaf/case ID a nemění jejich počet.

**Kanonický registr:** [QUESTIONS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/QUESTIONS.md) · [question-register.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/control/question-register.json). Tento child je jediný owner následujících otázek; jiné tasks smějí dodat pouze evidence nebo consume odpověď. Každou otázku uzavřít vlastní dispozicí + přesnou authority/source/evidence referencí, případný PO blocker explicitně. `#` odkazuje jen na GitHub issue.

### D20-Q06 — Životnost upload intentu a pozdní retry (P0; LOCAL_CONTRACT_REVIEW)

**Otázka:** Jaký přesný časový/identitní závazek má idempotence po timeoutu, restartu, ztrátě HTTP odpovědi nebo expiraci klíče? Co garantuje Core původnímu intentu a co musí uchovat klient?

**Jediný odpovědný child:** [ontos-analysis#107](https://github.com/TechsioCZ/ontos-analysis/issues/107), task `D20-INGEST-01`; **existující leaf:** `D20-INGEST-01-T02`, `D20-INGEST-01-T07`; **existing cases:** `D20-INGEST-01-C02`.

**Kontrolní scénář (nepřidává nový case ID):** Provider commit je nejistý, klient se vrací s původním mediaAssetId po ztrátě odpovědi, ale nový confirm attempt používá jiný key. Ověřit podmínky reconcile původního účinku, durabilitu IDs a co se stane po expiraci evidence bez dalšího falešného ready či druhého seal.

**Evidence / očekávaný výstup:** Durable action/confirm identities, request-hash conflict, storage read-back, skutečné expiration/cleanup code path a canonical ontos-analysis#34 retry receipt; UNKNOWN nedomýšlet jako neomezené časové SLA.

**Scope boundary:** Žádný nový idempotency datastore, skrytá záruka neomezeného replay nebo druhý upload jako náhradní fix.

**Rozhodovací eskalace:** Pokud je expiry business contract nezakotvený a může měnit efekt, specifikovat minimální PO otázku.

## Povinný záznam na nejnižší úrovni

Každý leaf má disposition a source permalink + SHA + path/symbol. Každý contract record uvádí data/policy/storage/lifecycle ownera; public entrypoint a schema/version; pole/povinnost/validaci/tenant/ResourceRef; actor/company scope a permission; currentness a úplnost; typed errors; idempotency/retry/partial failure; DB writer/migraci; compatibility a outage behavior. Každý finding: requirement → code/contract → skutečný projev/evidence → impact → owner → minimální návrh → regression assertions → rollout/rollback či no-change. Nové rozhodnutí je PROPOSED, nikoli schválené.

Každá evidence má `result`, `level`, `origin`, `claim_type`, source/build/test hashes, přesný case/test/command, prostředí a real/substituted boundary. Nepřenášet PASS mezi odlišnými scopes nebo providers.

## Výstupy

**RUN_ROOT:** `ontos-analysis-output-2026-11-d20-documents-ownership/runs/<run_id>/`. **TASK_ROOT:** `RUN_ROOT/tasks/D20-INGEST-01/`. Worker zapisuje jen do TASK_ROOT. Cesty níže začínající `control/`, `report/` nebo `tests/` jsou kanonické relativně k RUN_ROOT a zapisuje je jen koordinátor; worker předá draft ve svém TASK_ROOT. Ostatní názvy jsou task-local podklady. Koordinátor z nich skládá jediné globální registry podle PROCESS.

Společné task-local: `assignment.json`, `leaf-results.json`, `owner-contracts.json`, `acceptance.json`, `result.json`, `review.json`.

- `tasks/D20-INGEST-01/requirements-reconciliation.json`
- `tasks/D20-INGEST-01/intent-attempt-map.json`
- `tasks/D20-INGEST-01/upload-state-contract.md`
- `tasks/D20-INGEST-01/recovery-reconciliation.json`
- `tasks/D20-INGEST-01/external-receipts.json`
- `tasks/D20-INGEST-01/coverage-map.json`
- `tasks/D20-INGEST-01/remediation-design.md`
- `tasks/D20-INGEST-01/closure-input.json`
- `tasks/D20-INGEST-01/result.json`

## Definition of Done

- Každý rozdíl mezi GOLD a aktuální implementací má rozhodovací zdroj nebo výslovně označenou chybějící autoritu; přijaté změny se nevydávají za defect.
- Identita intentu, assetu a potvrzovacího pokusu je přesně oddělena, včetně konfliktu requestu a reakce na nejistotu.
- Společné runtime assertions mají pouze jednoho vykonavatele #34; recorder proof pouze #77. Receipt není nový test result.
- Všech 8 leaves a 7 cases má disposition a pravdivý evidence/test status; žádný test není označen spuštěný v této přípravě.
- Návrh neopravuje produkt, nevytváří druhý storage/ACL/idempotency model a nepřidává DMS/DELETE/policy limit.
- Každý leaf/case má explicitní disposition/result a evidence; žádný silent skip.
- Jeden primární pass + nezávislé kritické review, nejvýše jeden cílený supplement a jeden technický resume. Dva pokusy nad stejnými vstupy bez nového důkazu → STOP/BLOCKED.
- Žádná native issue vazba, product mutation, demo gate ani převzetí cizí canonical práce.
