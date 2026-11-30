# D20-AUTH-01 — Reconciliation autorizačních hranic a transportních výjimek

**Textový parent:** [#104](https://github.com/TechsioCZ/ontos-analysis/issues/104) · **Větev:** [audit/2026-11-d20-documents-ownership](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-d20-documents-ownership) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/PROCESS.md) · [Specifikace](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/features/D20-AUTH-01.md)

## Závazný mandát pro samostatné spuštění tohoto child

**WORKING + OUTPUT:** `TechsioCZ/ontos-analysis`, větev `audit/2026-11-d20-documents-ownership`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, aktuální `main` připnutý v D20-CTRL-01. Přípravný snapshot je `cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc` (28. 11. 2026). Produktové `app/...` a `docs/...` patří do SOURCE; jejich nepřítomnost v analysis cwd není chybějící implementace.

Výstupem je kontrola a detailní návrh změn. Neprovádět product code/config/DB/issue/PR/label/branch zápisy, deploy, live efekt ani spuštění remote provider testu. Bezpečné existující testy pouze po preflightu v oddělené disposable kopii s izolovanými službami. Chybějící test se specifikuje, neimplementuje. Neaktivovat projektové přílohy, odložené funkce ani historical not_planned issues. Tato příprava nových analysis issues je uživatelem autorizovaná; auditní běh sám další issues nevytváří.

**PO: Agenti nemají a nebudou mít přístup k demu. Provedené ani neprovedené testování na demu není blocker pro uzavření implementovaných issues v Ontos.** Demo: `NOT_RUN / NO_AGENT_ACCESS`, `required_for_implementation_closure=false`, `closure_blocker=false`. Není nutný demo login ani čekání na testy člověka. Toto pravidlo nemění skutečnou vadu nebo chybějící povinnou acceptance v aktivním Ontos scope. Audit pouze doporučuje closure, žádné Ontos issue neuzavírá.

**Ownership:** D20 je Core-owned schopnost nad `core.media_assets` a `core.media_links`, nikoli nový MicroVertical/DMS. Každá skutečná mikrovertikála vlastní svoje business data, assignments, význam, pravidla, decisions, accepted historii a lifecycle. Core se nestává vlastníkem těchto faktů. Shell je host/transport; jen kompatibilní veřejné kontrakty, žádné cizí private SQL/import/migration/write ani společná business transakce. Accepted výjimky z implementace vyhodnotit podle konkrétní autority, ne plošným zákazem veřejného Core SDK.

**Deduplikace:** `LOCAL_DELTA` je pouze unikátní D20 assertion nebo změna oproti kompatibilnímu existujícímu důkazu. #34 vlastní společný Media access/runtime/Current, #77 integrity recorder/enrollment usage, #41/#42 globální graph/release/private hranice, #95–#98 platform bootstrap/host/drain. `COVERED_BY` / `EXTERNAL_REFERENCE` znamená kontrolu applicability a převzetí důkazu, nikdy druhé provedení téhož testu/trace/fix/review. Pokud je i lokální assertion totožná s canonical scope, D20-CTRL-01 ji překlasifikuje na external před assignmentem. Chybějící receipt → `PENDING_EXTERNAL`, stale → `STALE_OR_MISSING`, rozpor → `CONFLICT`; žádný automatický takeover nebo hard wait na celý cizí root. Staré routing větve se nemění.

**Výchozí stav:** auditní task `NOT_STARTED`, všechny níže navržené cases `NOT_RUN`. Již existující CI evidence je `INHERITED_EXECUTION`, nikdy nový test vykonaný v této přípravě. `SEALED` znamená dokončenou analýzu, nikoli implementaci PASS. Oddělovat result, evidence level, origin a claim type; žádný PASS ze samotného GOLD, closed, merged, schématu nebo test fixture.


## Předstartovní integrační rozšíření D22 — autentický document-owner caller

**Autorita:** [D22 PO R1/R7](https://github.com/TechsioCZ/ontos/issues/1598#issuecomment-7253679446) · [Ontos #1443 — Core handoff](https://github.com/TechsioCZ/ontos/issues/1443#issuecomment-7253941361) · [Ontos #1446 — conditional E2E](https://github.com/TechsioCZ/ontos/issues/1446#issuecomment-7253942817) · [předstartovní evidence a source delta](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/PRE-RUN-DELTA-2026-11-30.md). Ověřit aktuální body/comments na run freeze, ne předpokládat, že schválený target je již merged/passed.

**Scoped gate:** Toto je přijatá **úzká** delta nad existujícím `status:now` scope #1443/#1446, nikoli nová obecná business doména. V1 Current `revision=1`, původní bytes/ResourceRef/Catalog port beze změny. Povinnost pozitivního document→Core→D21→D22 důkazu se váže na konkrétní schválený dokumentový typ/formu. ATTACHMENT bez samostatného schválení neaktivovat; [Ontos #1668](https://github.com/TechsioCZ/ontos/issues/1668) je `status:later`. Chybějící schválený případ musí mít doloženou applicability, nikdy fake PASS nebo vymyšleného producenta. Core Access/SpiceDB, owner business policy a D21/D22 odpovědnosti nepřevádět mezi moduly. Obecné Media/access assertions patří [ontos-analysis #34](https://github.com/TechsioCZ/ontos-analysis/issues/34), integrity [#77](https://github.com/TechsioCZ/ontos-analysis/issues/77), release boundaries [#42](https://github.com/TechsioCZ/ontos-analysis/issues/42).

**Rozšířit existující local review D20-AUTH-01-T01/T04/T06/T08 a napojit na existující C01/C03/C04/C05 (bez nových leaf/case IDs):**

1. V aktuálním `ontos/main` doložit exact veřejné entrypointy/declared call, **skutečně autentický document-owner workload** a jeho execution context, vlastní Core/SpiceDB Permission, přesný tenant/resource ID/účel a selected scope. Document owner nevolá Media pod person/Catalog credentials ani plošným D22 module grantem. `origin` nebo string workloadu není Permission; pokud legitimní public binding chybí, popsat konkrétní D20 contract gap pouze pro schválenou integraci, nikoli broad machine-agent enablement.
2. Rozlišit metadata-only, Current V1 a nové **byte download** oprávnění. Přijatý `ready` nebo Current = 1 neznamená povolení k read/download. Zpřístupnění linku má vlastní Current auth; každý nový GET/HEAD/reconnect/separate Range je samostatný request, ale již autorizovaný stream může podle platné baseline doběhnout.
3. Negativní situace: impersonace person/Catalog, tenant/Legal Entity mismatch, wrong ResourceRef, stale/absent workload enrollment, permission DENIED/UNAVAILABLE, metadata-only grant, revoke před novým byte přenosem. Doložit přesný expected typed result/zero unauthorized disclosure; neopisovat celou suite #34.
4. Conditional owner type/form: zjistit, jaký **konkrétní** D21/D22 dokumentový typ a forma mají schválení a aktivní execution gate. Není-li, evidovat aplikovatelnost; neudělat blanket claim, že Core podporuje D22, ani neoznačit absence schválení za D20 runtime FAIL.

**Kontrolní scénář pro stávající task/case ledger:**

```gherkin
Given Schválený document owner workload má Core Permission ke konkrétnímu Media Assetu A.
When Pod vlastní autentickou workload identitou zavolá governovaný byte read.
Then Může získat jen povolené přesné bytes A a oprávnění jiné osoby/Catalog calleru se na něj nepřevádí.

Given Caller má metadata Current pro A, ale nemá byte Permission, nebo mu byla Permission odvolána před novým GET.
When Požádá o download či nový reconnect.
Then Nový požadavek je odmítnut bez disclosure, přičemž dříve řádně zahájený stream není automaticky přerušen.
```

**Výstup:** `d22-media-workload-authorization-matrix.md` s authority, current code path/symbol, required capability, typed failures, accepted vs implemented, external receipt applicability, conditional gap a přesným ownerem případné změny. Nikdy nedeklarovat test PASS bez faktického důkazu.

## Cíl a owner

Prověřit, zda specifikace přesně popisuje současný D20 access model a jeho ratifikované transportní výjimky. Zachovat jedinou Core/SpiceDB autoritu i skutečnou separaci upload, confirm, metadata, download, rename a module Current; nepropagovat zavádějící univerzální tvrzení 'každý byte hop má fresh permission decision'. Vlastníkem všech společných auth/privacy runtime testů zůstává #34.

**Owner:** Core authorization pro rozhodování; Core Media pro deklarované operace; Shell pro trusted request a byte transport.

**Ontos issues:** [ontos#1428](https://github.com/TechsioCZ/ontos/issues/1428), [ontos#1435](https://github.com/TechsioCZ/ontos/issues/1435), [ontos#1436](https://github.com/TechsioCZ/ontos/issues/1436), [ontos#1442](https://github.com/TechsioCZ/ontos/issues/1442), [ontos#1443](https://github.com/TechsioCZ/ontos/issues/1443).

## Lokální scope

- Operation-by-operation reconciliation požadované autority, deklarace, actor carrier, target, trusted tenant/company scope, effect boundary a přesného významu verdictu.
- Výslovné zachycení accepted byte-hop reservation authority, dvojice upload/confirm capabilities, origin consistency vs. Permission a pravidla pro nové requesty po revoke.
- Oddělení product policy, implementované enforcement, tenant adoption a skutečného runtime důkazu; není autorizován nový D20 permission engine, broad grant nebo souběžná změna auth platformy.
- Auditový návrh případných upřesnění nebo nevyřešeného decision handoffu; společné proof a review jsou externí receipts.

## Canonical handoffy

- [ontos-analysis#34](https://github.com/TechsioCZ/ontos-analysis/issues/34): Kanonická Media runtime authorization, upload/confirm/read/download/Current access, revoke, cross-tenant, private/raw URL bypass, no second ACL, link/attachment/privacy. Přebírat DOWN-02-T02/T03/T06/T07/T08 a C02/C03/C07/C08.
- [ontos-analysis#77](https://github.com/TechsioCZ/ontos-analysis/issues/77): Least-privilege core.media.integrity recorder a absent/ambiguous enrollment účinky. Bez opakovaného enrollment execution.
- [ontos-analysis#24](https://github.com/TechsioCZ/ontos-analysis/issues/24): Adopce nové capability catalog release do existujících tenantů/prostředí; zde pouze D20 požadované capabilities a evidence potřeby.
- [ontos-analysis#95](https://github.com/TechsioCZ/ontos-analysis/issues/95): Generický system-workload enrollment a jeho lifecycle; zde není oprávnění měnit identity model.

## Připnuté source anchors

- [`app/docs/architecture/CORE_MEDIA.md`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/docs/architecture/CORE_MEDIA.md)
- [`app/packages/core-runtime/src/generated-reads/asset-byte-source.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/generated-reads/asset-byte-source.ts)
- [`app/packages/core-runtime/src/generated-reads/asset-download.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/generated-reads/asset-download.ts)
- [`app/packages/core-runtime/src/generated-reads/asset-metadata.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/generated-reads/asset-metadata.ts)
- [`app/packages/core-runtime/src/generated-reads/asset-current.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/generated-reads/asset-current.ts)
- [`app/packages/core-runtime/src/modules/actions/upload-asset.action.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/modules/actions/upload-asset.action.ts)
- [`app/packages/core-runtime/src/modules/actions/confirm-asset.action.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/modules/actions/confirm-asset.action.ts)
- [`app/packages/core-runtime/src/modules/actions/rename-display-filename.action.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/modules/actions/rename-display-filename.action.ts)
- [`app/packages/core-runtime/src/media/ingest.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/media/ingest.ts)
- [`app/packages/core-runtime/src/media/byte-source-contract.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/media/byte-source-contract.ts)
- [`app/packages/core-runtime/tests/unit/core-media-authorization-declarations.test.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/tests/unit/core-media-authorization-declarations.test.ts)
- [`app/packages/core-runtime/tests/integration/core-media-authorization.test.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/tests/integration/core-media-authorization.test.ts)

Při vlastním běhu ověřit existenci/symbol i účinné kontrakty na run SHA; source link je přípravná navigace, nikoli automatický runtime důkaz.

## Konečné leaf tasks

### D20-AUTH-01-T01

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Vypsat jeden řádek pro upload reserve, byte-source read/PUT, confirm, metadata, download GET/HEAD, rename a Current. Pro každý uvést skutečný public entrypoint, declaration key či explicitní absenci, carrier, access kind/risk/mode, module/resource target, tenant/Legal Entity scope a side effect. Připojit GOLD #1436 a pozdější schválenou interpretaci; nezaměnit generated descriptor za důkaz runtime admission. Zde canonical capability/carrier matice. Catalog consumer a company relay patří D20-CATALOG-01-T01/T06, receiver registration match D20-BOUNDARY-01-T04; přebírat konkrétní artefakty.

**Povinný výstup:** operation-authority-matrix.json s exact path/symbol/source SHA a authority/declaration/effect sloupci.

### D20-AUTH-01-T02

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Doložit přesný přijatý byte boundary v assetByteSourceRead a ingestMediaBytes: authenticated_principal bez declaration; rezervující principal, trusted tenant/ref, selected company a odvozený storage key; uploaded branch zapisuje bytes před fresh confirm, ostatní stavy vyžadují confirm před čtením těla. Zmapovat riziko, jeho schválení a omezení; navrhnout pouze pravdivé wording nebo konkrétní owner decision, nikoli skrytou změnu policy.

**Povinný výstup:** byte-hop-decision-reconciliation.md s accepted-risk envelope, no-oracle invarianty, rozdílem reserve grant vs. fresh confirm a chybějícími rozhodovacími zdroji.

### D20-AUTH-01-T03

**Routing:** `COVERED_BY` · **Canonical:** [ontos-analysis#34](https://github.com/TechsioCZ/ontos-analysis/issues/34).

Převzít kanonickou matici ALLOWED/DENIED/NEEDS_APPROVAL/UNAVAILABLE, metadata-only, revoke, cizí tenant/resource/company a raw URL bypass z #34. Vyžadovat konkrétní operation/carrier/currentness assertions; obecné 'authorization suite green' bez vazby na boundary nestačí. Každý potřebný chybějící assertion předat kanonickému ownerovi, nikoli spustit lokálně.

**Povinný výstup:** external-receipts.json + assertion-coverage.json s fingerprint a jednoznačným mappingem na DOWN-02 cases.

### D20-AUTH-01-T04

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Vyhodnotit dokumentační shodu pro user/system/integration/import. Z kódu rozlišit provenance consistency proti principal kind a actual capability/workload admission. Zapsat, že origin sám není grant; stávající machine ingest workload neimplikuje metadata/download/rename a současná agent refusal se nesmí bez schválení napravovat broad permission. Vyhodnotit dopad na tvrzení původního D20 aktérského scope.

**Povinný výstup:** actor-origin-contract.json s expected behavior, observed declaration, referenced canonical evidence a případným PO/owner handoffem.

### D20-AUTH-01-T05

**Routing:** `COVERED_BY` · **Canonical:** [ontos-analysis#34](https://github.com/TechsioCZ/ontos-analysis/issues/34).

Převzít důkaz absence druhé Documents ACL a owner izolace od #34, včetně technických linků a business assignmentu. Zde pouze přiřadit k jednotlivým D20 normativním větám. Neprovádět nový repo-wide scan privátních importů/SQL ani návrh sdílené policy databáze.

**Povinný výstup:** no-second-authority-receipt.json s canonical refs a D20 authority requirement mapping.

### D20-AUTH-01-T06

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Oddělit jeden nový download/reconnect od již spuštěného transferu: určit, co API dnes dělá s Range/conditional headers, kde se znovu provádí decision a zda HEAD vyžaduje stejnou capability bez dokazování digestu. Detailní auth runtime důkaz převzít z #34; lokálně navrhnout přesnou spotřebitelskou formulaci, aby pokračující autorizovaný přenos nebyl mylně vynucován průběžnými reauthorizations nebo aby staré UI oprávnění nebylo grantem.

**Povinný výstup:** request-currentness-contract.md s mapou podporovaných/ignorovaných headerů a hranic nového požadavku; odkazy na receipts.

### D20-AUTH-01-T07

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Připravit D20 adoption handoff pro #24: nové deklarace vs. již publikovaný pinned authorization release, fresh DB vs. existing environment a skutečná dostupnost capability. Enrollment proof odkázat na #77/#95. Absenci provozní adopce neoznačit za absenci mergnuté definice a neprovádět enrollment, stage install ani změnu tenant rolí.

**Povinný výstup:** adoption-handoff.json s canonical owners 24/77/95, požadovanými D20 assertions a PENDING_EXTERNAL/RECEIVED_COMPATIBLE stavem.

### D20-AUTH-01-T08

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Sepsat omezené contract delta návrhy pro zjištěné nesoulady a jejich closure relevance: přesný owner, existující vs. proposed deklarace/flow, dopad na permission, rollout pouze jako návrh a potřeba rozhodnutí. Schválené výjimky neprezentovat jako bezpečnostní bypass bez kontextu; neověřené riziko také nevydávat za bezpečné. Zachovat samostatný evidence status a žádné demo gating.

**Povinný výstup:** remediation-design.md, closure-input.json a result.json se sealed audit outcome, source-backed riziky a žádnými product writes.

## Akceptační a kontrolní cases

Cases ověřují příslušný analytický kontrakt nebo přesně vymezené produktové assertion. Při převzetí důkazu se nevykonává nový produktový test. Pro negativní produktový case doložit typovaný neúspěch i nepřítomnost neoprávněného write/grantu/side effectu.

### D20-AUTH-01-C01

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Specifikace tvrdí, že každá podporovaná Action/Read je governovaná, zatímco asset-byte-source je authenticated_principal.
When Lokální reconciliation vyhodnotí exact byte-hop semantics a pozdější souhlas se reservation-bound transportem.
Then Ledger zachytí konkrétní schválenou výjimku nebo chybějící autoritu; nevytvoří druhou ACL ani nezapíše všeobecný fresh authorization claim.
```

### D20-AUTH-01-C02

**Mode:** `EXTERNAL_REFERENCE` · canonical [ontos-analysis#34](https://github.com/TechsioCZ/ontos-analysis/issues/34) · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Volající má upload capability, nemá confirm, nebo ji ztratil po reserve.
When Audit převezme DOWN-02 assertion pro aktuální uploaded byte-hop a confirm hranici.
Then Důkaz odliší unsealed bounded byte write od zakázaného ready seal; správný dnešní outcome je vyhodnocen podle přijatého kontraktu. Bez receipt PENDING_EXTERNAL.
```

### D20-AUTH-01-C03

**Mode:** `EXTERNAL_REFERENCE` · canonical [ontos-analysis#34](https://github.com/TechsioCZ/ontos-analysis/issues/34) · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Principal má metadata read, zná ResourceRef nebo Media Link, ale nemá download; případně jde o cizí tenant nebo revoke.
When Audit validuje kanonický operation-specific proof #34.
Then Přejatý důkaz musí doložit žádný nepovolený kompletní download ani raw provider URL fallback; zero-effect assertions se vážou k té konkrétní operaci, ne k obecnému logu.
```

### D20-AUTH-01-C04

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Payload uvádí origin integration/import/system nebo user a caller nese human/agent/machine carrier.
When Auditor porovná origin consistency, workload declaration a aktivní policy s textem D20.
Then Origin se nevyhodnotí jako oprávnění; případná chybějící podpora aktéra je explicitní contract decision, nikoli automatický broad grant nebo impersonace člověka.
```

### D20-AUTH-01-C05

**Mode:** `EXTERNAL_REFERENCE` · canonical [ontos-analysis#34](https://github.com/TechsioCZ/ontos-analysis/issues/34) · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Dříve autorizovaný transfer již běží, ale další GET/HEAD/reconnect vzniká po revoke.
When Audit převezme fresh-request rozhodnutí a dokončení již otevřeného přenosu od #34.
Then Nový požadavek je rozhodnut znovu; povolené doběhnutí stávajícího přenosu není implicitně změněno. Range/conditional ignorování nesmí být popsáno jako podporovaný partial-download kontrakt.
```

### D20-AUTH-01-C06

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Nová deklarace existuje v kódu a fresh DB, ale environment stále používá starý pinned authorization release.
When Lokální audit připraví D20 adoption handoff a čeká na canonical receipt #24.
Then Oddělí SOURCE_PRESENT od ADOPTED/RUNTIME_AVAILABLE, uvede přesný owner a nesnaží se sám publikovat release či změnit práva.
```

### D20-AUTH-01-C07

**Mode:** `EXTERNAL_REFERENCE` · canonical [ontos-analysis#77](https://github.com/TechsioCZ/ontos-analysis/issues/77) · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Integrity system principal má nebo nemá platné enrollment pro core.media.integrity.
When Audit převezme specifický least-privilege a missing-identity receipt #77.
Then Nevytvoří druhý enrollment audit; canonical proof jasně rozliší safe transfer abort a skutečný durable failed write. Neexistující receipt neznamená PASS.
```

## Doplňující doménové review otázky — povinný handoff z umbrella #104

**Povinná doménová review otázka, nikoli nový přijatý produktový requirement.** Všechny výsledky začínají `NOT_REVIEWED`. Doplň jen skutečně nepokrytou D20 delta; jinak `COVERED_BY_EXISTING`, `PENDING_EXTERNAL`, `NO_CHANGE`, `AUTHORITY_CONFLICT`, `DECISION_REQUIRED` nebo `FUTURE_SCOPE` s přesnou evidencí. Nenahrazuje existující leaf/case ID a nemění jejich počet.

**Kanonický registr:** [QUESTIONS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/QUESTIONS.md) · [question-register.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/control/question-register.json). Tento child je jediný owner následujících otázek; jiné tasks smějí dodat pouze evidence nebo consume odpověď. Každou otázku uzavřít vlastní dispozicí + přesnou authority/source/evidence referencí, případný PO blocker explicitně. `#` odkazuje jen na GitHub issue.

### D20-Q07 — Ready / validní hash není důkaz bezpečnosti obsahu (P0; LOCAL_TRUST_BOUNDARY_REVIEW)

**Otázka:** Neinterpretuje Core, Shell nebo consumer state ready, ověřený SHA256 či klientský MIME jako malware-free, sanitizovaný nebo bezpečný k automatickému zobrazení?

**Jediný odpovědný child:** [ontos-analysis#108](https://github.com/TechsioCZ/ontos-analysis/issues/108), task `D20-AUTH-01`; **existující leaf:** `D20-AUTH-01-T01`, `D20-AUTH-01-T08`; **existing cases:** `D20-AUTH-01-C03`.

**Kontrolní scénář (nepřidává nový case ID):** Zabalený či aktivní soubor má integritně správné bytes a Core vrátí ready/Current. Prověřit, že deklarované oprávnění a integrity claim nejsou vynucením neexistujícího malware scanu nebo práva veřejně zobrazit obsah.

**Evidence / očekávaný výstup:** Public response/status wording, Content-Type/Content-Disposition a downstream render/disclosure assumptions s exact code/issue; EXISTING_COVERAGE_REFERENCE pro společné access proofs ontos-analysis#34.

**Scope boundary:** Nezavádět scanner, MIME policy, preview, public CDN ani Content implementation; nepřisuzovat Core neexistující garanci.

**Rozhodovací eskalace:** Potřeba produkčního scanu nebo bezpečného rendereru je owner-specific follow-up dle roadmapy, nikoli automatická Launch chyba.

## Povinný záznam na nejnižší úrovni

Každý leaf má disposition a source permalink + SHA + path/symbol. Každý contract record uvádí data/policy/storage/lifecycle ownera; public entrypoint a schema/version; pole/povinnost/validaci/tenant/ResourceRef; actor/company scope a permission; currentness a úplnost; typed errors; idempotency/retry/partial failure; DB writer/migraci; compatibility a outage behavior. Každý finding: requirement → code/contract → skutečný projev/evidence → impact → owner → minimální návrh → regression assertions → rollout/rollback či no-change. Nové rozhodnutí je PROPOSED, nikoli schválené.

Každá evidence má `result`, `level`, `origin`, `claim_type`, source/build/test hashes, přesný case/test/command, prostředí a real/substituted boundary. Nepřenášet PASS mezi odlišnými scopes nebo providers.

## Výstupy

**RUN_ROOT:** `ontos-analysis-output-2026-11-d20-documents-ownership/runs/<run_id>/`. **TASK_ROOT:** `RUN_ROOT/tasks/D20-AUTH-01/`. Worker zapisuje jen do TASK_ROOT. Cesty níže začínající `control/`, `report/` nebo `tests/` jsou kanonické relativně k RUN_ROOT a zapisuje je jen koordinátor; worker předá draft ve svém TASK_ROOT. Ostatní názvy jsou task-local podklady. Koordinátor z nich skládá jediné globální registry podle PROCESS.

Společné task-local: `assignment.json`, `leaf-results.json`, `owner-contracts.json`, `acceptance.json`, `result.json`, `review.json`.

- `tasks/D20-AUTH-01/operation-authority-matrix.json`
- `tasks/D20-AUTH-01/byte-hop-decision-reconciliation.md`
- `tasks/D20-AUTH-01/external-receipts.json`
- `tasks/D20-AUTH-01/assertion-coverage.json`
- `tasks/D20-AUTH-01/actor-origin-contract.json`
- `tasks/D20-AUTH-01/no-second-authority-receipt.json`
- `tasks/D20-AUTH-01/request-currentness-contract.md`
- `tasks/D20-AUTH-01/adoption-handoff.json`
- `tasks/D20-AUTH-01/remediation-design.md`
- `tasks/D20-AUTH-01/closure-input.json`
- `tasks/D20-AUTH-01/result.json`

## Definition of Done

- Matice přesně zahrnuje i authenticated_principal byte source a neimplikuje neexistující fresh decision.
- Původ souboru, actor carrier, declaration, tenant adoption a actual runtime admission jsou oddělené fakta.
- Common auth/privacy tests a review zůstaly #34, integrity #77, adoption #24 a generic enrollment #95.
- Případné nové produktové nebo permission rozhodnutí je explicitně PROPOSED, žádné implicitní broad grants.
- 8 leaves a 7 cases mají evidence disposition; audit nezasáhl role, enrollment, authorization release, Ontos issues nebo demo.
- Každý leaf/case má explicitní disposition/result a evidence; žádný silent skip.
- Jeden primární pass + nezávislé kritické review, nejvýše jeden cílený supplement a jeden technický resume. Dva pokusy nad stejnými vstupy bez nového důkazu → STOP/BLOCKED.
- Žádná native issue vazba, product mutation, demo gate ani převzetí cizí canonical práce.
