# D20-CATALOG-01 — Catalog Current binding, přesné owner odpovědi a zachování assignment historie

**Textový parent:** [#104](https://github.com/TechsioCZ/ontos-analysis/issues/104) · **Větev:** [audit/2026-11-d20-documents-ownership](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-d20-documents-ownership) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/PROCESS.md) · [Specifikace](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/features/D20-CATALOG-01.md)

## Závazný mandát pro samostatné spuštění tohoto child

**WORKING + OUTPUT:** `TechsioCZ/ontos-analysis`, větev `audit/2026-11-d20-documents-ownership`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, aktuální `main` připnutý v D20-CTRL-01. Přípravný snapshot je `cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc` (28. 11. 2026). Produktové `app/...` a `docs/...` patří do SOURCE; jejich nepřítomnost v analysis cwd není chybějící implementace.

Výstupem je kontrola a detailní návrh změn. Neprovádět product code/config/DB/issue/PR/label/branch zápisy, deploy, live efekt ani spuštění remote provider testu. Bezpečné existující testy pouze po preflightu v oddělené disposable kopii s izolovanými službami. Chybějící test se specifikuje, neimplementuje. Neaktivovat projektové přílohy, odložené funkce ani historical not_planned issues. Tato příprava nových analysis issues je uživatelem autorizovaná; auditní běh sám další issues nevytváří.

**PO: Agenti nemají a nebudou mít přístup k demu. Provedené ani neprovedené testování na demu není blocker pro uzavření implementovaných issues v Ontos.** Demo: `NOT_RUN / NO_AGENT_ACCESS`, `required_for_implementation_closure=false`, `closure_blocker=false`. Není nutný demo login ani čekání na testy člověka. Toto pravidlo nemění skutečnou vadu nebo chybějící povinnou acceptance v aktivním Ontos scope. Audit pouze doporučuje closure, žádné Ontos issue neuzavírá.

**Ownership:** D20 je Core-owned schopnost nad `core.media_assets` a `core.media_links`, nikoli nový MicroVertical/DMS. Každá skutečná mikrovertikála vlastní svoje business data, assignments, význam, pravidla, decisions, accepted historii a lifecycle. Core se nestává vlastníkem těchto faktů. Shell je host/transport; jen kompatibilní veřejné kontrakty, žádné cizí private SQL/import/migration/write ani společná business transakce. Accepted výjimky z implementace vyhodnotit podle konkrétní autority, ne plošným zákazem veřejného Core SDK.

**Deduplikace:** `LOCAL_DELTA` je pouze unikátní D20 assertion nebo změna oproti kompatibilnímu existujícímu důkazu. #34 vlastní společný Media access/runtime/Current, #77 integrity recorder/enrollment usage, #41/#42 globální graph/release/private hranice, #95–#98 platform bootstrap/host/drain. `COVERED_BY` / `EXTERNAL_REFERENCE` znamená kontrolu applicability a převzetí důkazu, nikdy druhé provedení téhož testu/trace/fix/review. Pokud je i lokální assertion totožná s canonical scope, D20-CTRL-01 ji překlasifikuje na external před assignmentem. Chybějící receipt → `PENDING_EXTERNAL`, stale → `STALE_OR_MISSING`, rozpor → `CONFLICT`; žádný automatický takeover nebo hard wait na celý cizí root. Staré routing větve se nemění.

**Výchozí stav:** auditní task `NOT_STARTED`, všechny níže navržené cases `NOT_RUN`. Již existující CI evidence je `INHERITED_EXECUTION`, nikdy nový test vykonaný v této přípravě. `SEALED` znamená dokončenou analýzu, nikoli implementaci PASS. Oddělovat result, evidence level, origin a claim type; žádný PASS ze samotného GOLD, closed, merged, schématu nebo test fixture.


## Předstartovní integrační rozšíření D22 — ochrana stávajícího Catalog kontraktu

**Autorita:** [D22 PO R1/R7](https://github.com/TechsioCZ/ontos/issues/1598#issuecomment-7253679446) · [Ontos #1443 — Core handoff](https://github.com/TechsioCZ/ontos/issues/1443#issuecomment-7253941361) · [Ontos #1446 — conditional E2E](https://github.com/TechsioCZ/ontos/issues/1446#issuecomment-7253942817) · [předstartovní evidence a source delta](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/PRE-RUN-DELTA-2026-11-30.md). Ověřit aktuální body/comments na run freeze, ne předpokládat, že schválený target je již merged/passed.

**Scoped gate:** Toto je přijatá **úzká** delta nad existujícím `status:now` scope #1443/#1446, nikoli nová obecná business doména. V1 Current `revision=1`, původní bytes/ResourceRef/Catalog port beze změny. Povinnost pozitivního document→Core→D21→D22 důkazu se váže na konkrétní schválený dokumentový typ/formu. ATTACHMENT bez samostatného schválení neaktivovat; [Ontos #1668](https://github.com/TechsioCZ/ontos/issues/1668) je `status:later`. Chybějící schválený případ musí mít doloženou applicability, nikdy fake PASS nebo vymyšleného producenta. Core Access/SpiceDB, owner business policy a D21/D22 odpovědnosti nepřevádět mezi moduly. Obecné Media/access assertions patří [ontos-analysis #34](https://github.com/TechsioCZ/ontos-analysis/issues/34), integrity [#77](https://github.com/TechsioCZ/ontos-analysis/issues/77), release boundaries [#42](https://github.com/TechsioCZ/ontos-analysis/issues/42).

**Připojit k D20-CATALOG-01-T01/T06/T07 a jejich existujícím scénářům:**

- Nový autentický document-owner workload **nenahrazuje** existující produkční Catalog Current binding ani neznamená, že Catalog musí získat D21/D22 credentials, vlastnit bytes nebo provádět jinou mikrovertikální policy. Audit má prokázat stávající genuine person/Catalog request, selected company a three-phase revision safety po příslušných změnách na aktuálním `main`.
- Zkontrolovat, že D21/D22 nepoužije Catalog caller jako zástupnou identitu document ownera; řešení případného chybějícího public workload bindingu patří Core/konkrétnímu ownerovi, nikoli Catalog fake/proxy.
- Původní Catalog Current/assignment/history acceptance má i po dodatku #1443 vlastní nezměněný důkaz. Není-li Catalog code dotčen novou relevantní změnou, zdokumentovat `NO_CHANGE` s přesným diff/authority zdůvodněním; nepsat další test/protokol kvůli D22.

**Review scénář:** Catalog assignment k A je stále dostupný přes veřejný owner Current V1; nezávislý document owner požaduje bytes pro schválenou D21 přípravu. Z toho neplyne sdílení identity, permission ani Catalog business assignmentu mezi těmito dvěma cestami. Předat jen přesně zjištěný rozpor do #108/#111.

## Cíl a owner

Zrevidovat skutečný produkční Catalog→Core handoff po odstranění starého portu, zejména přesnou korelaci více referencí, bezpečnou projekci nedostupnosti a závod mezi změnou Catalog assignmentů a owner odpovědí.

**Owner:** Catalog — vlastník assignmentů a consumer projekce; Core Media — vydavatel Current.

**Ontos issues:** [ontos#1428](https://github.com/TechsioCZ/ontos/issues/1428), [ontos#1443](https://github.com/TechsioCZ/ontos/issues/1443), [ontos#1446](https://github.com/TechsioCZ/ontos/issues/1446), [ontos#473](https://github.com/TechsioCZ/ontos/issues/473), [ontos#474](https://github.com/TechsioCZ/ontos/issues/474), [ontos#475](https://github.com/TechsioCZ/ontos/issues/475).

## Lokální scope

- Aktuální produkční cesta je declaredCall(coreOperations.assetCurrent,'commerce.catalog.requirement.core-media-current') a coreMediaOwnerAvailability; unavailableOwner byl odstraněn.
- Původní CatalogDocumentOwnerAvailabilityPort/service tag se odstranil, target se Core neposílá. Audit musí reconciliovat tuto zdokumentovanou schválenou odchylku proti #1443, nikoli port bez důvodu obnovovat.
- Catalog nadále vlastní Product/Variant target, purpose, order, assignmentRevision, setRevision a historii. Core vrací jen facts k přesným MediaAssetRef.
- Batch je deduplikován plnou identitou a každá odpověď se hodnotí na pozici svého requestu; zakázáno opravovat swapped odpovědi přepárováním.
- Tři fáze read: transaction assignment snapshot → owner call mimo transakci → transaction re-read/evaluate evidence; změna setRevision brání úspěšnému návratu kombinace nesourodých skutečností.
- Catalog Document Current a Catalog MEDIA galerie jsou různé public reads; PASS dokumentového handoffu nezmění ownerAvailability:UNVERIFIED galerie na ověřené bytes.
- Práva a obecný business disclosure zůstávají canonical #34; graf/deployment pravidla canonical #41/#42. Zde ověřit D20-specific binding a receipt provenance.

## Canonical handoffy

- [ontos-analysis#34](https://github.com/TechsioCZ/ontos-analysis/issues/34): TechsioCZ/ontos-analysis#34: obecný Media access/business disclosure kontrakt a invariant, že obchodní assignment neposkytuje download grant.
- [ontos-analysis#41](https://github.com/TechsioCZ/ontos-analysis/issues/41): TechsioCZ/ontos-analysis#41: globální dependency graph a porušení modulových závislostí; zde pouze D20 hranice konkrétního declaredCall.
- [ontos-analysis#42](https://github.com/TechsioCZ/ontos-analysis/issues/42): TechsioCZ/ontos-analysis#42: globální release/manifest/deployment konzistence; zde porovnat přesný Catalog requirement s publikovaným D20 providerem.
- [ontos#1456](https://github.com/TechsioCZ/ontos/issues/1456): TechsioCZ/ontos#1456: Content nemá právo dědit Catalog Current proof či jeho caller identitu; případný handoff zapsat sem bez nového Content adapteru.

## Připnuté source anchors

- [`app/verticals/catalog/src/api/catalog-document-current.read.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/verticals/catalog/src/api/catalog-document-current.read.ts)
- [`app/verticals/catalog/src/integrations/core-media-owner.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/verticals/catalog/src/integrations/core-media-owner.ts)
- [`app/verticals/catalog/src/persistence/catalog-document-reads.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/verticals/catalog/src/persistence/catalog-document-reads.ts)
- [`app/verticals/catalog/shared/domain/catalog-media-assignment.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/verticals/catalog/shared/domain/catalog-media-assignment.ts)
- [`app/verticals/catalog/shared/apis/catalog-document-current.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/verticals/catalog/shared/apis/catalog-document-current.ts)
- [`app/verticals/catalog/shared/apis/catalog-media-current.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/verticals/catalog/shared/apis/catalog-media-current.ts)
- [`app/verticals/catalog/vertical.runtime-declaration.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/verticals/catalog/vertical.runtime-declaration.ts)
- [`app/verticals/catalog/tests/unit/catalog-document-current-read.test.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/verticals/catalog/tests/unit/catalog-document-current-read.test.ts)
- [`app/verticals/catalog/tests/unit/catalog-core-media-boundary.test.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/verticals/catalog/tests/unit/catalog-core-media-boundary.test.ts)
- [`app/scripts/integration/core-media-catalog-handoff.test.mts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/scripts/integration/core-media-catalog-handoff.test.mts)
- [`app/docs/architecture/CORE_MEDIA.md`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/docs/architecture/CORE_MEDIA.md)

Při vlastním běhu ověřit existenci/symbol i účinné kontrakty na run SHA; source link je přípravná navigace, nikoli automatický runtime důkaz.

## Konečné leaf tasks

### D20-CATALOG-01-T01

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Zmapovat veřejný read, deklarovaný call, adapter, source schemas, provider operation key/schemaVersion a produkční runtime registration. Doložit odstranění hardcoded unavailable a nepřítomnost implicitního fake provideru. Zde canonical consumer binding. Capability/carrier matice z D20-AUTH-01-T01, receiver registration proof z D20-BOUNDARY-01-T04; společné assertions znovu neprovádět.

**Povinný výstup:** catalog-current-call-chain.json s exact path/symbol/owner a request/response schematem.

### D20-CATALOG-01-T02

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Zapsat po jednotlivých polích target/request/assignment/owner answer/response: plný ResourceRef, assignmentId, assignmentRevision, order, purpose, setRevision; určit co smí vydat pouze Core a co pouze Catalog.

**Povinný výstup:** catalog-current-field-ownership.md včetně absence target v Core requestu.

### D20-CATALOG-01-T03

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Prověřit filtrování cizích ownerů a dedupe čtyřpolovou identitou. Pro každý požadovaný asset ověřit pozici odpovědi; vyhodnotit wrong tenant/id/type/owner, swapped, missing, duplicate a unsolicited entry bez identity-based repair.

**Povinný výstup:** catalog-batch-correlation-table.json s mapováním na existující unit test a nepokryté delty.

### D20-CATALOG-01-T04

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Prověřit state mapping: Core AVAILABLE se stejným ref/revision 1; non-AVAILABLE zachován; whole CallForbidden→FORBIDDEN per ref; NotFound/Rejected/Unavailable→whole unavailable; wrong ref→RESOURCE_MISMATCH; missing proof→interní OWNER_CHECK_REQUIRED→veřejné 503.

**Povinný výstup:** catalog-owner-result-truth-table.md, žádný nový veřejný enum bez owner rozhodnutí.

### D20-CATALOG-01-T05

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Doložit transaction/call/transaction pořadí, žádný otevřený DB transaction při owner callu, re-read stejného assignment setu a kontrolu setRevision. Prověřit závod remove/assign/reorder/purpose change a absent/foreign/empty target.

**Povinný výstup:** catalog-revision-race-map.md s již existujícím testem a pouze konkrétním nepokrytým případem.

### D20-CATALOG-01-T06

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Zkontrolovat atomickou dvojici Catalog legalEntityScope optional + requirement caller subject; Core optional scope musí obdržet vybranou company. Zmapovat scope drop/mismatch na autoritu AUTH-01 bez převzetí obecné suite. Zde canonical consumer selected-company + three-phase/revision invariant. Obecnou autoritu capability přebírat z AUTH, receiver registration z BOUNDARY.

**Povinný výstup:** catalog-scope-propagation-contract.json a odkaz na boundary guard.

### D20-CATALOG-01-T07

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Prověřit explicitní Catalog A→B remove-and-assign, neměnnost původního Media Assetu a historické reference, a přesně oddělit potvrzení historických facts od aktuálního oprávnění číst bytes.

**Povinný výstup:** catalog-history-preservation.md s důkazem reálné HTTP chain a rozlišením fixture/unit/integration.

### D20-CATALOG-01-T08

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

**Samostatné převzaté assertions / receipts:** [ontos-analysis#34](https://github.com/TechsioCZ/ontos-analysis/issues/34), [ontos-analysis#41](https://github.com/TechsioCZ/ontos-analysis/issues/41), [ontos-analysis#42](https://github.com/TechsioCZ/ontos-analysis/issues/42). Každý owner má vlastní receipt, shared_case_key a status.

Převzít canonical #34 access/disclosure receipts a #41/#42 graph/release receipts; neduplikovat scénáře, nepřevzít ownership při nedodaném výsledku. Tento leaf lokálně agreguje registry a unikátní delta; převzaté assertions mají jednotlivé canonical owner/receipt položky. Neprovádí žádný opakovaný produktový trace/test/fix/review.

**Povinný výstup:** catalog-external-receipts.json; každý chybějící receipt PENDING_EXTERNAL.

### D20-CATALOG-01-T09

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Reconciliovat zdokumentované odstranění portu a stále přítomné historické komentáře s výsledným behavior contractem; oddělit Document Current od media galerie UNVERIFIED a routovat pouze jedinečné vady do FIX-01.

**Povinný výstup:** catalog-contract-deltas.json s klasifikací SPEC_DRIFT/ACCEPTED_LIMITATION/IMPLEMENTATION_DEFECT; claim_type=HYPOTHESIS vést odděleně a dopadem.

## Akceptační a kontrolní cases

Cases ověřují příslušný analytický kontrakt nebo přesně vymezené produktové assertion. Při převzetí důkazu se nevykonává nový produktový test. Pro negativní produktový case doložit typovaný neúspěch i nepřítomnost neoprávněného write/grantu/side effectu.

### D20-CATALOG-01-C01

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Dvě assignments odkazují na tentýž exact ResourceRef A.
When Catalog sestaví owner request.
Then Core je požádán jednou o A; jeden pravdivý owner výsledek posoudí obě assignments, ale jejich purpose/order/identita zůstávají Catalog facts.
```

### D20-CATALOG-01-C02

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Catalog požádal v pořadí A,B a Core odpověděl B,A nebo místo B jiným tenantem/assetem.
When Adapter vyhodnotí batch.
Then Odpovědi se nepřepárují podle ID; nesouhlasná assignment je RESOURCE_MISMATCH, nic cizího se nepropaguje jako AVAILABLE ani do public fields.
```

### D20-CATALOG-01-C03

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Owner odpověď pro požadovanou assignment chybí nebo odpověď obsahuje nevyžádaný prvek.
When Catalog připraví veřejný výsledek.
Then Chybějící evidence zůstane interně OWNER_CHECK_REQUIRED a celé čtení 503; nevyžádané prvky selžou celé volání; žádné falešné ABSENT/AVAILABLE a žádný nový public enum.
```

### D20-CATALOG-01-C04

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given První transaction čte setRevision N a během Core callu vznikne Catalog změna na N+1.
When Druhá transaction revaliduje assignment set.
Then Read nevrátí směs staré Current evidence a nových assignments; skončí unavailable a nevytvoří nový business účinek.
```

### D20-CATALOG-01-C05

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Principal vybral company A a Catalog relays subject scope; asset náleží company B.
When Current proběhne celou deklarovanou cestou.
Then Core scope se nezmění na tenant-wide: výsledkem pro B je podle aktuálního Core kontraktu ABSENT. Zdokumentovat, zda důkaz běžel přes compiled Catalog nebo pouze consumer stand-in; chybějící D20 delta nereportovat jako PASS.
```

### D20-CATALOG-01-C06

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Byl nahrán nový asset B, zatímco Catalog a historická assignment míří na A.
When Nejprve proběhne Current read a následně explicitní remove-and-assign na B.
Then Samotný upload assignment nepohne; teprve Catalog Action změní živé použití; původní history a asset A se nepřepíší a B není V2 A.
```

### D20-CATALOG-01-C07

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Je doložen PASS Document Current pro Product/Variant, ale gallery read publikuje ownerAvailability UNVERIFIED.
When Auditor rozhoduje o media/gallery či Content readiness.
Then PASS se nerozšíří na galerie, stažení ani Content; handoff vede na stávající #1456/příslušné owner issues s přesně omezeným důkazem.
```

### D20-CATALOG-01-C08

**Mode:** `EXTERNAL_REFERENCE` · canonical [ontos-analysis#34](https://github.com/TechsioCZ/ontos-analysis/issues/34) · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Catalog assignment je visible a Current AVAILABLE.
When Požadujeme obecný důkaz oprávnění ke stažení/disclosure.
Then Z assignmentu ani Current se neodvodí grant; použije se canonical #34 receipt, jinak PENDING_EXTERNAL bez duplicitního testu.
```

## Doplňující doménové review otázky — povinný handoff z umbrella #104

**Povinná doménová review otázka, nikoli nový přijatý produktový requirement.** Všechny výsledky začínají `NOT_REVIEWED`. Doplň jen skutečně nepokrytou D20 delta; jinak `COVERED_BY_EXISTING`, `PENDING_EXTERNAL`, `NO_CHANGE`, `AUTHORITY_CONFLICT`, `DECISION_REQUIRED` nebo `FUTURE_SCOPE` s přesnou evidencí. Nenahrazuje existující leaf/case ID a nemění jejich počet.

**Kanonický registr:** [QUESTIONS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/QUESTIONS.md) · [question-register.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/control/question-register.json). Tento child je jediný owner následujících otázek; jiné tasks smějí dodat pouze evidence nebo consume odpověď. Každou otázku uzavřít vlastní dispozicí + přesnou authority/source/evidence referencí, případný PO blocker explicitně. `#` odkazuje jen na GitHub issue.

### D20-Q01 — Historický Accepted Fact versus trvalá dostupnost bytes (P0; LOCAL_CONTRACT_REVIEW)

**Otázka:** Garantuje historický Accepted Fact jen neměnnou identitu původního Media Assetu, nebo také trvalou možnost získat jeho bytes? Nepředpokládá některý konzument silnější závazek než publikovaný Core kontrakt?

**Jediný odpovědný child:** [ontos-analysis#110](https://github.com/TechsioCZ/ontos-analysis/issues/110), task `D20-CATALOG-01`; **existující leaf:** `D20-CATALOG-01-T07`; **existing cases:** `D20-CATALOG-01-C06`.

**Kontrolní scénář (nepřidává nový case ID):** Catalog committuje Accepted Fact k Media Assetu A; následně může být aktuální přístup odvolán nebo objekt nedostupný. Prověřit, že historie stále ukazuje na A, ale nový download závisí na aktuální autorizaci a skutečně dostupných bytes.

**Evidence / očekávaný výstup:** Exact Catalog history write/read, Core Current/download schema, podmínky dostupnosti a schválené owner/retention odpovědnosti; popsat nevyřčený silnější závazek jako rozhodovací otázku, nikoli jako automatický Launch requirement.

**Scope boundary:** Žádná implicitní nekonečná retention garance, nový DMS, automatické mazání ani nový retention engine.

**Rozhodovací eskalace:** Je-li skutečný aktivní business use-case vyžadující garantované uchování, eskalovat PO/ownerovi; jinak explicitní NO_CHANGE s garantovaným rozsahem.


### D20-Q05 — Company / Legal Entity změny v čase (P0; LOCAL_CONTRACT_REVIEW)

**Otázka:** Co nastane při změně selected company či business příslušnosti, jestliže Core asset nese původní scope? Může se business přiřazení automaticky stát grantem ke stejným bytes v jiné company?

**Jediný odpovědný child:** [ontos-analysis#110](https://github.com/TechsioCZ/ontos-analysis/issues/110), task `D20-CATALOG-01`; **existující leaf:** `D20-CATALOG-01-T06`; **existing cases:** `D20-CATALOG-01-C05`.

**Kontrolní scénář (nepřidává nový case ID):** Asset A je potvrzen v company A; Catalog user následně operuje v company B nebo přesune business assignment. Prověřit přesný selected-company/subject flow a zákaz implicitního tenant-wide rozšíření či změny immutable owner identity.

**Evidence / očekávaný výstup:** Exact company/Legal Entity fields a předání v Catalog three-phase→Core declared call; identify whether cross-company change is supported, forbidden or UNKNOWN, and use existing D20-CATALOG-01-C05 evidence only.

**Scope boundary:** Žádný automatický asset transfer, company-less inference ani cross-company grant.

**Rozhodovací eskalace:** Zjištěný real cross-company use-case bez schváleného kontraktu = HITL; neimplementovat přenos.


### D20-Q10 — Výpadek jedné položky v Catalog Current batchi (P1; VERIFY_CONTRACT_CONSEQUENCE)

**Otázka:** Je vědomě akceptován current fail-closed důsledek, že jediná nedoložená owner odpověď způsobí unavailable celého čtení? Není business konzument v rozporu s tímto kontraktem?

**Jediný odpovědný child:** [ontos-analysis#110](https://github.com/TechsioCZ/ontos-analysis/issues/110), task `D20-CATALOG-01`; **existující leaf:** `D20-CATALOG-01-T04`; **existing cases:** `D20-CATALOG-01-C03`.

**Kontrolní scénář (nepřidává nový case ID):** Catalog požaduje A,B; Core nedoloží B nebo vrátí unsolicited entry. Audit potvrdí existující whole-read 503/OWNER_CHECK_REQUIRED a zjistí, zda nějaký reálný consumer předpokládá částečný validní výsledek.

**Evidence / očekávaný výstup:** Existing Catalog truth table T04/C03, exact public response and affected real consumer; new partial response enum/protocol only after explicit decision.

**Scope boundary:** Zachovat současný fail-closed kontrakt; žádná implicitní partial success ani nový public enum.

**Rozhodovací eskalace:** Jen doložená business potřeba může otevřít PO volbu chování; absence potřeby = NO_CHANGE.

## Povinný záznam na nejnižší úrovni

Každý leaf má disposition a source permalink + SHA + path/symbol. Každý contract record uvádí data/policy/storage/lifecycle ownera; public entrypoint a schema/version; pole/povinnost/validaci/tenant/ResourceRef; actor/company scope a permission; currentness a úplnost; typed errors; idempotency/retry/partial failure; DB writer/migraci; compatibility a outage behavior. Každý finding: requirement → code/contract → skutečný projev/evidence → impact → owner → minimální návrh → regression assertions → rollout/rollback či no-change. Nové rozhodnutí je PROPOSED, nikoli schválené.

Každá evidence má `result`, `level`, `origin`, `claim_type`, source/build/test hashes, přesný case/test/command, prostředí a real/substituted boundary. Nepřenášet PASS mezi odlišnými scopes nebo providers.

## Výstupy

**RUN_ROOT:** `ontos-analysis-output-2026-11-d20-documents-ownership/runs/<run_id>/`. **TASK_ROOT:** `RUN_ROOT/tasks/D20-CATALOG-01/`. Worker zapisuje jen do TASK_ROOT. Cesty níže začínající `control/`, `report/` nebo `tests/` jsou kanonické relativně k RUN_ROOT a zapisuje je jen koordinátor; worker předá draft ve svém TASK_ROOT. Ostatní názvy jsou task-local podklady. Koordinátor z nich skládá jediné globální registry podle PROCESS.

Společné task-local: `assignment.json`, `leaf-results.json`, `owner-contracts.json`, `acceptance.json`, `result.json`, `review.json`.

- `evidence/d20-catalog-call-chain.json`
- `reports/d20-catalog-contract.md`
- `evidence/d20-catalog-external-receipts.json`
- `findings/d20-catalog-deltas.json`

## Definition of Done

- Produkční binding je doložen po celé cestě až k Core operation, včetně přesné smlouvy a absence jiného datového/provider obchvatu.
- Každý batch a outcome případ má přesný očekávaný výsledek a přiřazenou existující evidenci nebo konkrétní D20 deltu.
- Three-phase recheck a zachování historických assignmentů jsou doloženy bez open transaction přes owner call.
- Veřejný Catalog contract není rozšířen o OWNER_CHECK_REQUIRED, novou V2 nebo vymyšlený revisionId.
- Výsledek rozlišuje runtime proof, compiled Catalog proof, fixture/unit evidence, common external receipts a downstream readiness.
- Odchylka odstraněného portu je reconciliována s owner autoritou; neprovádí se mechanická obnova starého rozhraní.
- Každý leaf/case má explicitní disposition/result a evidence; žádný silent skip.
- Jeden primární pass + nezávislé kritické review, nejvýše jeden cílený supplement a jeden technický resume. Dva pokusy nad stejnými vstupy bez nového důkazu → STOP/BLOCKED.
- Žádná native issue vazba, product mutation, demo gate ani převzetí cizí canonical práce.
