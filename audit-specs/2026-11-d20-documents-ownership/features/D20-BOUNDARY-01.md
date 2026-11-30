# D20-BOUNDARY-01 — Core/Shell/Catalog hranice a oddělené ownership handoffy Content, Communications a Privacy

**Textový parent:** [#104](https://github.com/TechsioCZ/ontos-analysis/issues/104) · **Větev:** [audit/2026-11-d20-documents-ownership](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-d20-documents-ownership) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/PROCESS.md) · [Specifikace](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/features/D20-BOUNDARY-01.md)

## Závazný mandát pro samostatné spuštění tohoto child

**WORKING + OUTPUT:** `TechsioCZ/ontos-analysis`, větev `audit/2026-11-d20-documents-ownership`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, aktuální `main` připnutý v D20-CTRL-01. Přípravný snapshot je `cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc` (28. 11. 2026). Produktové `app/...` a `docs/...` patří do SOURCE; jejich nepřítomnost v analysis cwd není chybějící implementace.

Výstupem je kontrola a detailní návrh změn. Neprovádět product code/config/DB/issue/PR/label/branch zápisy, deploy, live efekt ani spuštění remote provider testu. Bezpečné existující testy pouze po preflightu v oddělené disposable kopii s izolovanými službami. Chybějící test se specifikuje, neimplementuje. Neaktivovat projektové přílohy, odložené funkce ani historical not_planned issues. Tato příprava nových analysis issues je uživatelem autorizovaná; auditní běh sám další issues nevytváří.

**PO: Agenti nemají a nebudou mít přístup k demu. Provedené ani neprovedené testování na demu není blocker pro uzavření implementovaných issues v Ontos.** Demo: `NOT_RUN / NO_AGENT_ACCESS`, `required_for_implementation_closure=false`, `closure_blocker=false`. Není nutný demo login ani čekání na testy člověka. Toto pravidlo nemění skutečnou vadu nebo chybějící povinnou acceptance v aktivním Ontos scope. Audit pouze doporučuje closure, žádné Ontos issue neuzavírá.

**Ownership:** D20 je Core-owned schopnost nad `core.media_assets` a `core.media_links`, nikoli nový MicroVertical/DMS. Každá skutečná mikrovertikála vlastní svoje business data, assignments, význam, pravidla, decisions, accepted historii a lifecycle. Core se nestává vlastníkem těchto faktů. Shell je host/transport; jen kompatibilní veřejné kontrakty, žádné cizí private SQL/import/migration/write ani společná business transakce. Accepted výjimky z implementace vyhodnotit podle konkrétní autority, ne plošným zákazem veřejného Core SDK.

**Deduplikace:** `LOCAL_DELTA` je pouze unikátní D20 assertion nebo změna oproti kompatibilnímu existujícímu důkazu. #34 vlastní společný Media access/runtime/Current, #77 integrity recorder/enrollment usage, #41/#42 globální graph/release/private hranice, #95–#98 platform bootstrap/host/drain. `COVERED_BY` / `EXTERNAL_REFERENCE` znamená kontrolu applicability a převzetí důkazu, nikdy druhé provedení téhož testu/trace/fix/review. Pokud je i lokální assertion totožná s canonical scope, D20-CTRL-01 ji překlasifikuje na external před assignmentem. Chybějící receipt → `PENDING_EXTERNAL`, stale → `STALE_OR_MISSING`, rozpor → `CONFLICT`; žádný automatický takeover nebo hard wait na celý cizí root. Staré routing větve se nemění.

**Výchozí stav:** auditní task `NOT_STARTED`, všechny níže navržené cases `NOT_RUN`. Již existující CI evidence je `INHERITED_EXECUTION`, nikdy nový test vykonaný v této přípravě. `SEALED` znamená dokončenou analýzu, nikoli implementaci PASS. Oddělovat result, evidence level, origin a claim type; žádný PASS ze samotného GOLD, closed, merged, schématu nebo test fixture.


## Předstartovní integrační rozšíření D22 — producer/consumer hranice

**Autorita:** [D22 PO R1/R7](https://github.com/TechsioCZ/ontos/issues/1598#issuecomment-7253679446) · [Ontos #1443 — Core handoff](https://github.com/TechsioCZ/ontos/issues/1443#issuecomment-7253941361) · [Ontos #1446 — conditional E2E](https://github.com/TechsioCZ/ontos/issues/1446#issuecomment-7253942817) · [předstartovní evidence a source delta](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/PRE-RUN-DELTA-2026-11-30.md). Ověřit aktuální body/comments na run freeze, ne předpokládat, že schválený target je již merged/passed.

**Scoped gate:** Toto je přijatá **úzká** delta nad existujícím `status:now` scope #1443/#1446, nikoli nová obecná business doména. V1 Current `revision=1`, původní bytes/ResourceRef/Catalog port beze změny. Povinnost pozitivního document→Core→D21→D22 důkazu se váže na konkrétní schválený dokumentový typ/formu. ATTACHMENT bez samostatného schválení neaktivovat; [Ontos #1668](https://github.com/TechsioCZ/ontos/issues/1668) je `status:later`. Chybějící schválený případ musí mít doloženou applicability, nikdy fake PASS nebo vymyšleného producenta. Core Access/SpiceDB, owner business policy a D21/D22 odpovědnosti nepřevádět mezi moduly. Obecné Media/access assertions patří [ontos-analysis #34](https://github.com/TechsioCZ/ontos-analysis/issues/34), integrity [#77](https://github.com/TechsioCZ/ontos-analysis/issues/77), release boundaries [#42](https://github.com/TechsioCZ/ontos-analysis/issues/42).

**Doplnit do D20-BOUNDARY-01-T01/T02/T04/T06/T07/T08 a případů C01/C04/C05:**

1. **Core Media** vlastní tenkou veřejnou governovanou byte/Current hranici, skutečný execution context, workload binding a Core Permission; **document owner** vlastní dokumentový business účel, recipient/disclosure decision a schválenou formu; **D21 Communications** koordinuje protected preparation a Current release; **D22 Messaging Adapter** dostává hotovou schválenou zprávu a provádí transport/provider evidence — nevytváří druhé document ACL ani přímo nečte Media pod person/Catalog credential.
2. Zmapovat veřejné a privátní hrany exact SDK/Action/Read, workerd/Shell composition, protected preparation and transport boundary: kdo má přístup k asset reference, pin/content, bytes/link, credentials, tenant/workload scope, provider response. Chybějící přístup dokumentového ownera je skutečný contract gap jen pro schválenou integraci; žádný globální D22 access grant ani cross-owner DB transaction.
3. **LINK**: příjemce/otevření linku má vlastní Current authorization, není automaticky public CDN. **ATTACHMENT**: jen při schváleném document type/form a owner policy; [Ontos #1668](https://github.com/TechsioCZ/ontos/issues/1668) zůstává LATER, žádný nový producer/attachment engine. Bez schválení zaznamenat přesnou neaplikovatelnost, nikoliv vytvářet nový use-case.
4. Revocation/Privacy Currentness před finálním external disclosure vlastní příslušný document/D21/Privacy owner; původní Core authorization na bytes není automatické právo D22 odeslat obsah. Generic inter-module release graph patří #41/#42; zde řešit jen lokální D20 handoff a případnou konkrétní soukromou hranu.

```gherkin
Given Document owner pro skutečně schválený typ připravil přesný povolený link nebo chráněné bytes.
When D21 sestaví povolenou zprávu a D22 přijme hotový transportní vstup.
Then Žádná vrstva D22 nesupluje Media ACL, nepoužije cizí Catalog identitu a nezmění původní pin/ResourceRef.

Given Konkrétní document type ani ATTACHMENT není schválen.
When Auditor kontroluje D22 integration handoff.
Then Nesmí založit hypotetický producer, aktivovat Ontos #1668 nebo označit neexistující E2E důkaz za PASS.
```

**Output:** `d22-media-owner-boundary-handoff.json` s `owner, producer, consumer, public_contract, workload, exact scope, allowed_form, source+authority, effective_activation, missing_binding, resulting_evidence`, plus stávající #1409 a D23 handoff bez převzetí jejich implementace.

## Cíl a owner

Doložit pro implementovaný D20 jeden owner na každé canonical fact a povolený veřejný přechod mezi ownery; zachovat samostatnost mikrovertikál a výslovně směrovat nehotové downstream smlouvy jejich vlastníkům. Core Documents zůstává Core capability.

**Owner:** Prime-agent architektury D20; samostatní domain owners Core Media, Shell, Catalog, Content, Communications, Privacy.

**Ontos issues:** [ontos#1428](https://github.com/TechsioCZ/ontos/issues/1428), [ontos#1443](https://github.com/TechsioCZ/ontos/issues/1443), [ontos#1409](https://github.com/TechsioCZ/ontos/issues/1409), [ontos#1456](https://github.com/TechsioCZ/ontos/issues/1456), [ontos#1553](https://github.com/TechsioCZ/ontos/issues/1553), [ontos#1572](https://github.com/TechsioCZ/ontos/issues/1572), [ontos#1574](https://github.com/TechsioCZ/ontos/issues/1574), [ontos#1576](https://github.com/TechsioCZ/ontos/issues/1576), [ontos#1577](https://github.com/TechsioCZ/ontos/issues/1577).

## Lokální scope

- Core Media vlastní MediaAsset bytes, metadata/status, Current V1 a storage adapter; Shell hostuje HTTP streaming/hosted operation a drží provider wiring; Catalog vlastní své business assignments a adapter; fyzické hostování nepřenáší domain ownership.
- Business mikrovertikála nesmí importovat privátní cizí handlers/repositories/schema/routes/migrations/fixtures ani číst/zapisovat core.media_assets/media_links nebo držet provider credential. Rozlišit publikovaný Core SDK od privátní runtime cesty.
- D20-specific cesta Shell hosted Current používá ověřený module actor, single-use gateway assertion a přesný requirement moduleId/entrypointKey/schemaVersion z served registration. Obecná gateway/release suite zůstává canonical #42.
- Core Current accessActor nyní pouze callers=['catalog'], subject=rights; Content či Communications nesmějí převzít Catalog identitu nebo dostat novou allowlist položku jako skrytý výsledek auditu.
- Content #1456 řeší vlastní editorial media reference a oprávněnou consumer cestu; D25 #1574/#1577 render/media use a #1572/#1576 lifecycle/cache. Core attachment/private-no-store download není veřejný CDN/image kontrakt.
- Communications #1409 potřebuje owner business-document→exact asset/disclosure kontrakt; unavailableDocumentLinkOwnerLayer je aktuální fail-closed produkční stav, nikoli chybějící Core storage feature. Communications nesmí vyrábět vlastní Media/ACL ownera.
- Privacy/retention/backup/erasure zůstávají oddělené owner závazky; audit nepřidává auto-delete, purge, anonymizaci ani reaktivaci #1438–1441.
- Authorization catalog adoption existujících prostředí má již #1553. Stale tvrzení 'follow-up not filed' napravit jako odkazový delta nález; neotevřít druhý rollout mechanismus.

## Canonical handoffy

- [ontos-analysis#34](https://github.com/TechsioCZ/ontos-analysis/issues/34): TechsioCZ/ontos-analysis#34: common Media access, identity links a business disclosure invarianty; D20 pouze spotřebuje receipts.
- [ontos-analysis#41](https://github.com/TechsioCZ/ontos-analysis/issues/41): TechsioCZ/ontos-analysis#41: globální dependency graph, cross-MV cykly a statické boundary guardy; D20 vymezí konkrétní podgraf a předá unikátní nové hrany.
- [ontos-analysis#42](https://github.com/TechsioCZ/ontos-analysis/issues/42): TechsioCZ/ontos-analysis#42: globální release/manifest/hosting/runtime contract důkazy; D20 převezme přesné receipts pro svůj operation edge, bez druhého systému.
- [ontos#1456](https://github.com/TechsioCZ/ontos/issues/1456): TechsioCZ/ontos#1456: Content authorized consumer path, editorial use/historické reference; neprovádět změny Content ani replikovat jeho zadání.
- [ontos#1409](https://github.com/TechsioCZ/ontos/issues/1409): TechsioCZ/ontos#1409: Communications dokumentový disclosure, link-open authorization, per-type přílohy a historie.
- [ontos#1553](https://github.com/TechsioCZ/ontos/issues/1553): TechsioCZ/ontos#1553: publication/adoption nové capability release do existujících prostředí; nevytvářet duplicitní rollout feature.

## Připnuté source anchors

- [`docs/adr/0031-core-media-launch-single-version-current.md`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/docs/adr/0031-core-media-launch-single-version-current.md)
- [`app/README.md`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/README.md)
- [`app/packages/core-runtime/src/media/edge.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/media/edge.ts)
- [`app/packages/core-runtime/src/modules/core-system-workloads.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/modules/core-system-workloads.ts)
- [`app/packages/core-runtime/src/generated-reads/asset-current.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/generated-reads/asset-current.ts)
- [`app/apps/shell-super-app/api/core-hosted-operations.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/apps/shell-super-app/api/core-hosted-operations.ts)
- [`app/apps/shell-super-app/api/index.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/apps/shell-super-app/api/index.ts)
- [`app/verticals/catalog/src/integrations/core-media-owner.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/verticals/catalog/src/integrations/core-media-owner.ts)
- [`app/verticals/catalog/vertical.runtime-declaration.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/verticals/catalog/vertical.runtime-declaration.ts)
- [`app/verticals/catalog/tests/unit/catalog-core-media-boundary.test.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/verticals/catalog/tests/unit/catalog-core-media-boundary.test.ts)
- [`app/verticals/communications/src/domain/documents/document-owner.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/verticals/communications/src/domain/documents/document-owner.ts)
- [`app/verticals/communications/src/domain/documents/disclosure.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/verticals/communications/src/domain/documents/disclosure.ts)
- [`app/docs/architecture/CORE_MEDIA.md`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/docs/architecture/CORE_MEDIA.md)

Při vlastním běhu ověřit existenci/symbol i účinné kontrakty na run SHA; source link je přípravná navigace, nikoli automatický runtime důkaz.

## Konečné leaf tasks

### D20-BOUNDARY-01-T01

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Vytvořit D20 inventory facts/tables/public operations/hosts/consumers/credentials s jedním canonical ownerem na řádek. Vyznačit Core capability oproti skutečným MicroVerticals a zakázat nový Documents deployment.

**Povinný výstup:** d20-owner-ledger.json: fact,owner,writer,read_contract,host,consumer,source,scope.

### D20-BOUNDARY-01-T02

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Vymezit D20 dependency subgraph (Core SDK→Shell hosting→Catalog declared consumer), lokalizovat konkrétní importy/SQL/grant/provider secret cesty. Nálezy klasifikovat jako povolený public contract, owner-local implementation nebo zakázaná private coupling.

**Povinný výstup:** d20-boundary-edge-register.json s exact source/target/symbol a odkazem na common graph receipt.

### D20-BOUNDARY-01-T03

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

**Samostatné převzaté assertions / receipts:** [ontos-analysis#41](https://github.com/TechsioCZ/ontos-analysis/issues/41), [ontos-analysis#42](https://github.com/TechsioCZ/ontos-analysis/issues/42). Každý owner má vlastní receipt, shared_case_key a status.

Převzít od #41 globální graph/static scan a od #42 release/manifest proof; doplnit pouze nové/nezachycené D20 hrany, nikdy nevytvářet druhý globální checker nebo převzít common ownera. Tento leaf lokálně agreguje registry a unikátní delta; převzaté assertions mají jednotlivé canonical owner/receipt položky. Neprovádí žádný opakovaný produktový trace/test/fix/review.

**Povinný výstup:** boundary-external-receipts.json; scope/fingerprint/commit/scenario, chybějící=PENDING_EXTERNAL.

### D20-BOUNDARY-01-T04

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Prověřit konkrétní hosted Current registration vůči Catalog requirement: provider core.media, entrypoint core.media.api.asset-current, version 1, installed appId/buildMarker, person caller, requester rights, scope subject. Doložit že served identity pochází z registrace a ne payloadu. Zde canonical hosted receiver exact registration match a private D20 edges. Capability/carrier převzít z D20-AUTH-01-T01, consumer company/three-phase z D20-CATALOG-01-T01/T06.

**Povinný výstup:** hosted-current-edge-contract.md s delta mapou oproti canonical #42.

### D20-BOUNDARY-01-T05

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Zkontrolovat source/tests imports konkrétní Catalog adapter/read a Shell hostu; Catalog nesmí mít ObjectStorage/provider credentials/Core table. Reálná mezi-procesová integration komunikuje veřejným HTTP, ne importem privátních cizích fixtures.

**Povinný výstup:** d20-private-coupling-review.md; doložený rozsah scanů a případné jedině D20 vady.

### D20-BOUNDARY-01-T06

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Zapsat Content #1456 handoff: chybějící oprávněná Content→Core cesta, žádné vydávání se za Catalog, Content alt/caption/revision jen owner fakta; render/cache doručení odkázat na existující D25 issues.

**Povinný výstup:** handoffs/content-media.json: producer,consumer,missing_contract,evidence,existing_issue,activation,forbidden_shortcuts.

### D20-BOUNDARY-01-T07

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Zapsat Communications #1409 handoff: vlastník business dokumentu musí vyřešit asset a disclosure pro konkrétního příjemce/type; unavailable adapter zůstává pravdivým stopem. Nepovolit module access, link minting, attachment nebo ACL by stealth.

**Povinný výstup:** handoffs/communications-documents.json s přesným unavailable bodem a owner podmínkou aktivace.

### D20-BOUNDARY-01-T08

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Oddělit lifecycle/retention/Privacy/backup owner povinnosti od Core implementation completion a existující authorization adoption #1553. Zmapovat známá issue místo vytváření duplicity; žádná automatická destruktivní akce.

**Povinný výstup:** handoffs/operations-privacy-rollout.json + SPEC_DRIFT 'not filed'→#1553.

### D20-BOUNDARY-01-T09

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

**Samostatné převzaté assertions / receipts:** [ontos-analysis#34](https://github.com/TechsioCZ/ontos-analysis/issues/34). Každý owner má vlastní receipt, shared_case_key a status.

Převzít common #34 access/link/disclosure invariants; zpracovat pouze rozpor D20 owner mapa versus konkrétní main kontrakt. Finalizovat matrix s VERIFIED/PENDING_EXTERNAL/NOT_IMPLEMENTED_DOWNSTREAM/OUT_OF_SCOPE a routovat unique fixes. Tento leaf lokálně agreguje registry a unikátní delta; převzaté assertions mají jednotlivé canonical owner/receipt položky. Neprovádí žádný opakovaný produktový trace/test/fix/review.

**Povinný výstup:** d20-boundary-verdict-matrix.md a jedinečné finding IDs pro FIX-01. VERIFIED/PENDING_EXTERNAL/NOT_IMPLEMENTED_DOWNSTREAM/OUT_OF_SCOPE jsou coverage_state, nikoli task status, finding disposition nebo product verdict.

## Akceptační a kontrolní cases

Cases ověřují příslušný analytický kontrakt nebo přesně vymezené produktové assertion. Při převzetí důkazu se nevykonává nový produktový test. Pro negativní produktový case doložit typovaný neúspěch i nepřítomnost neoprávněného write/grantu/side effectu.

### D20-BOUNDARY-01-C01

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given D20 je fyzicky hostován Shellem a Catalog používá public SDK.
When Audit určuje vlastníka dat a nasazení.
Then Core zůstává jediným vlastníkem Media factů; Shell hosting není Documents MicroVertical a Catalog adapter nevlastní bytes/Current.
```

### D20-BOUNDARY-01-C02

**Mode:** `EXTERNAL_REFERENCE` · canonical [ontos-analysis#41](https://github.com/TechsioCZ/ontos-analysis/issues/41) · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Spotřebitel nebo jeho test importuje core media privátní repository/table/provider, případně cizí MV fixture.
When D20 boundary inventory najde hranu.
Then Hrana má přesný source/target a klasifikaci; globální guard řeší #41, jedinečný D20 problém dostane lokální delta bez nového checkeru.
```

### D20-BOUNDARY-01-C03

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Installed calling module deklaruje jinou hosted operaci nebo schemaVersion, i když má validní podepsanou assertion.
When Požádá o Shell-hosted asset-current.
Then Konkrétní receiver porovná přesnou served registraci; operation-family podobnost nestačí. Doložit D20 delta a receipt #42 pro obecnou assertion/release ochranu.
```

### D20-BOUNDARY-01-C04

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Content chce vyhodnotit vlastní mediální referenci, avšak Core allowlist obsahuje jen catalog.
When Vzniká handoff plán.
Then Práce se směruje na #1456 a příslušný Core owner kontrakt; žádné používání Catalog credential/app identity ani tichá změna allowlistu.
```

### D20-BOUNDARY-01-C05

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Communications má exact business document ref, ale owner nepublikuje resolution/disclosure API.
When Produkční DocumentLinkOwner.resolve je vyvolán.
Then Zůstane OWNER_UNAVAILABLE bez disclosure; audit to označí downstream contract gap #1409, nikoli splněný dokument nebo důvod vytvořit Documents/ACL kopii.
```

### D20-BOUNDARY-01-C06

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Core Current V1 má PASS, standardní download je attachment/private no-store.
When Storefront požaduje veřejný obrázek, cache nebo CDN URL.
Then Nevznikne automatický veřejný media grant. Rendering/media use patří #1574/#1577 a lifecycle/cache #1572/#1576; neimplementovat v D20 auditním scope.
```

### D20-BOUNDARY-01-C07

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Existující tenant neadoptoval nové capabilities a dokumentace tvrdí, že follow-up není založen.
When Auditor vyhledá existující zadání.
Then Použije se otevřené #1553 a zaznamená stale dokumentace; nezaloží se druhý rollout ani se neudělí práva automaticky.
```

### D20-BOUNDARY-01-C08

**Mode:** `EXTERNAL_REFERENCE` · canonical [ontos-analysis#34](https://github.com/TechsioCZ/ontos-analysis/issues/34) · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Byla změněna reference, uplynula retence nebo byl odvolán přístup.
When Požadujeme obecný důkaz link/disclosure a nedestruktivního chování.
Then Převzít canonical #34 receipt; žádné automatické DELETE/PURGE/ANONYMIZE ani reaktivace #1438–1441; chybějící důkaz PENDING_EXTERNAL.
```

## Doplňující doménové review otázky — povinný handoff z umbrella #104

**Povinná doménová review otázka, nikoli nový přijatý produktový requirement.** Všechny výsledky začínají `NOT_REVIEWED`. Doplň jen skutečně nepokrytou D20 delta; jinak `COVERED_BY_EXISTING`, `PENDING_EXTERNAL`, `NO_CHANGE`, `AUTHORITY_CONFLICT`, `DECISION_REQUIRED` nebo `FUTURE_SCOPE` s přesnou evidencí. Nenahrazuje existující leaf/case ID a nemění jejich počet.

**Kanonický registr:** [QUESTIONS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/QUESTIONS.md) · [question-register.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/control/question-register.json). Tento child je jediný owner následujících otázek; jiné tasks smějí dodat pouze evidence nebo consume odpověď. Každou otázku uzavřít vlastní dispozicí + přesnou authority/source/evidence referencí, případný PO blocker explicitně. `#` odkazuje jen na GitHub issue.

### D20-Q02 — Jeden Media Asset sdílený více business ownery (P0; LOCAL_OWNER_REVIEW)

**Otázka:** Co přesně se stane, když stejný asset využívá více nezávislých mikrovertikál? Může změna business reference jednoho ownermodulu ovlivnit jinou historickou vazbu, oprávnění nebo povinnosti uchování?

**Jediný odpovědný child:** [ontos-analysis#111](https://github.com/TechsioCZ/ontos-analysis/issues/111), task `D20-BOUNDARY-01`; **existující leaf:** `D20-BOUNDARY-01-T01`, `D20-BOUNDARY-01-T07`, `D20-BOUNDARY-01-T08`; **existing cases:** `D20-BOUNDARY-01-C01`, `D20-BOUNDARY-01-C08`.

**Kontrolní scénář (nepřidává nový case ID):** Catalog má assignment k A a Communications má na A nezávislý historický odkaz. Catalog explicitně přepne živé přiřazení na B. Prověřit, že se bez zvláštního owner rozhodnutí nezmění Communications fakt ani Core bytes/Current a nevznikne sdílený business lifecycle.

**Evidence / očekávaný výstup:** Owner fact/writer matrix a skutečné public link/disclosure handoffy; rozlišit podporovaný scénář od pouze hypotetického consumeru a neoznačit budoucí workflow za implementované.

**Scope boundary:** Žádné nové cross-owner business transakce, společný retention coordinator ani automatické DELETE. Shared access/disclosure důkazy převzít z ontos-analysis#34.

**Rozhodovací eskalace:** Pokud existující owner povinnosti pro shared asset kolidují, explicitní DOMAIN_DECISION_REQUIRED s affected mikrovertikálami.


### D20-Q11 — Rolling upgrade / různé verze Core a consumer kontraktu (P1; VERIFY_EXTERNAL)

**Otázka:** Je D20 consumer správně omezen na publikovanou exact operation/schemaVersion/served registration při mixed-version rollout a je obecná release kompatibilita kryta existujícím canonical auditem?

**Jediný odpovědný child:** [ontos-analysis#111](https://github.com/TechsioCZ/ontos-analysis/issues/111), task `D20-BOUNDARY-01`; **existující leaf:** `D20-BOUNDARY-01-T03`, `D20-BOUNDARY-01-T04`; **existing cases:** `D20-BOUNDARY-01-C03`.

**Kontrolní scénář (nepřidává nový case ID):** Catalog a Core během rolling deploy nabízí odlišnou schemaVersion/buildMarker. Projít již naplánovanou receiver mismatch C03 a převzít kompatibilní release/graph receipt ontos-analysis#42; bez výjimky silent version fallback.

**Evidence / očekávaný výstup:** Exact hosted receiver proof plus canonical release receipt #42; pokud chybí external receipt, PENDING_EXTERNAL.

**Scope boundary:** Již pokryto v issue #111 se společným auditním ownerem #42; nespouštět nový globální release audit.

**Rozhodovací eskalace:** Chybějící canonical approval řeší #42, nikoli nová D20 architektura.

## Povinný záznam na nejnižší úrovni

Každý leaf má disposition a source permalink + SHA + path/symbol. Každý contract record uvádí data/policy/storage/lifecycle ownera; public entrypoint a schema/version; pole/povinnost/validaci/tenant/ResourceRef; actor/company scope a permission; currentness a úplnost; typed errors; idempotency/retry/partial failure; DB writer/migraci; compatibility a outage behavior. Každý finding: requirement → code/contract → skutečný projev/evidence → impact → owner → minimální návrh → regression assertions → rollout/rollback či no-change. Nové rozhodnutí je PROPOSED, nikoli schválené.

Každá evidence má `result`, `level`, `origin`, `claim_type`, source/build/test hashes, přesný case/test/command, prostředí a real/substituted boundary. Nepřenášet PASS mezi odlišnými scopes nebo providers.

## Výstupy

**RUN_ROOT:** `ontos-analysis-output-2026-11-d20-documents-ownership/runs/<run_id>/`. **TASK_ROOT:** `RUN_ROOT/tasks/D20-BOUNDARY-01/`. Worker zapisuje jen do TASK_ROOT. Cesty níže začínající `control/`, `report/` nebo `tests/` jsou kanonické relativně k RUN_ROOT a zapisuje je jen koordinátor; worker předá draft ve svém TASK_ROOT. Ostatní názvy jsou task-local podklady. Koordinátor z nich skládá jediné globální registry podle PROCESS.

Společné task-local: `assignment.json`, `leaf-results.json`, `owner-contracts.json`, `acceptance.json`, `result.json`, `review.json`.

- `evidence/d20-owner-ledger.json`
- `evidence/d20-boundary-edge-register.json`
- `evidence/d20-boundary-external-receipts.json`
- `reports/d20-boundaries-and-handoffs.md`
- `handoffs/d20-downstream-ownership.json`

## Definition of Done

- Každý canonical fact má jediného ownera a žádný business konzument nepřebírá Core data nebo provider odpovědnost.
- Je rozlišeno použití public Core SDK, Shell hosting a zakázaná privátní cross-MV coupling; globální kontrola zůstává u #41/#42.
- Content/Communications/Privacy/Storefront/rollout handoffy mají existující issue, ownera, konkrétní chybějící kontrakt a aktivační podmínku.
- Nedodané common receipts jsou PENDING_EXTERNAL a nemění se na lokální implementaci nebo falešný PASS.
- Žádné nové DMS/DocumentVersion/ACL, tichá změna Current allowlistu, automatické mazání, kopie #1553 ani povýšení MinIO důkazu na hosted provider/demo readiness.
- Každý leaf/case má explicitní disposition/result a evidence; žádný silent skip.
- Jeden primární pass + nezávislé kritické review, nejvýše jeden cílený supplement a jeden technický resume. Dva pokusy nad stejnými vstupy bez nového důkazu → STOP/BLOCKED.
- Žádná native issue vazba, product mutation, demo gate ani převzetí cizí canonical práce.
