# D20-CURRENT-01 — Pravdivost Current V1, technické piny a dokončení ověřeného downloadu

**Textový parent:** [#104](https://github.com/TechsioCZ/ontos-analysis/issues/104) · **Větev:** [audit/2026-11-d20-documents-ownership](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-d20-documents-ownership) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/PROCESS.md) · [Specifikace](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/features/D20-CURRENT-01.md)

## Závazný mandát pro samostatné spuštění tohoto child

**WORKING + OUTPUT:** `TechsioCZ/ontos-analysis`, větev `audit/2026-11-d20-documents-ownership`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, aktuální `main` připnutý v D20-CTRL-01. Přípravný snapshot je `cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc` (28. 11. 2026). Produktové `app/...` a `docs/...` patří do SOURCE; jejich nepřítomnost v analysis cwd není chybějící implementace.

Výstupem je kontrola a detailní návrh změn. Neprovádět product code/config/DB/issue/PR/label/branch zápisy, deploy, live efekt ani spuštění remote provider testu. Bezpečné existující testy pouze po preflightu v oddělené disposable kopii s izolovanými službami. Chybějící test se specifikuje, neimplementuje. Neaktivovat projektové přílohy, odložené funkce ani historical not_planned issues. Tato příprava nových analysis issues je uživatelem autorizovaná; auditní běh sám další issues nevytváří.

**PO: Agenti nemají a nebudou mít přístup k demu. Provedené ani neprovedené testování na demu není blocker pro uzavření implementovaných issues v Ontos.** Demo: `NOT_RUN / NO_AGENT_ACCESS`, `required_for_implementation_closure=false`, `closure_blocker=false`. Není nutný demo login ani čekání na testy člověka. Toto pravidlo nemění skutečnou vadu nebo chybějící povinnou acceptance v aktivním Ontos scope. Audit pouze doporučuje closure, žádné Ontos issue neuzavírá.

**Ownership:** D20 je Core-owned schopnost nad `core.media_assets` a `core.media_links`, nikoli nový MicroVertical/DMS. Každá skutečná mikrovertikála vlastní svoje business data, assignments, význam, pravidla, decisions, accepted historii a lifecycle. Core se nestává vlastníkem těchto faktů. Shell je host/transport; jen kompatibilní veřejné kontrakty, žádné cizí private SQL/import/migration/write ani společná business transakce. Accepted výjimky z implementace vyhodnotit podle konkrétní autority, ne plošným zákazem veřejného Core SDK.

**Deduplikace:** `LOCAL_DELTA` je pouze unikátní D20 assertion nebo změna oproti kompatibilnímu existujícímu důkazu. #34 vlastní společný Media access/runtime/Current, #77 integrity recorder/enrollment usage, #41/#42 globální graph/release/private hranice, #95–#98 platform bootstrap/host/drain. `COVERED_BY` / `EXTERNAL_REFERENCE` znamená kontrolu applicability a převzetí důkazu, nikdy druhé provedení téhož testu/trace/fix/review. Pokud je i lokální assertion totožná s canonical scope, D20-CTRL-01 ji překlasifikuje na external před assignmentem. Chybějící receipt → `PENDING_EXTERNAL`, stale → `STALE_OR_MISSING`, rozpor → `CONFLICT`; žádný automatický takeover nebo hard wait na celý cizí root. Staré routing větve se nemění.

**Výchozí stav:** auditní task `NOT_STARTED`, všechny níže navržené cases `NOT_RUN`. Již existující CI evidence je `INHERITED_EXECUTION`, nikdy nový test vykonaný v této přípravě. `SEALED` znamená dokončenou analýzu, nikoli implementaci PASS. Oddělovat result, evidence level, origin a claim type; žádný PASS ze samotného GOLD, closed, merged, schématu nebo test fixture.


## Předstartovní integrační rozšíření D22 — Current/bytes pravdivost

**Autorita:** [D22 PO R1/R7](https://github.com/TechsioCZ/ontos/issues/1598#issuecomment-7253679446) · [Ontos #1443 — Core handoff](https://github.com/TechsioCZ/ontos/issues/1443#issuecomment-7253941361) · [Ontos #1446 — conditional E2E](https://github.com/TechsioCZ/ontos/issues/1446#issuecomment-7253942817) · [předstartovní evidence a source delta](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/PRE-RUN-DELTA-2026-11-30.md). Ověřit aktuální body/comments na run freeze, ne předpokládat, že schválený target je již merged/passed.

**Scoped gate:** Toto je přijatá **úzká** delta nad existujícím `status:now` scope #1443/#1446, nikoli nová obecná business doména. V1 Current `revision=1`, původní bytes/ResourceRef/Catalog port beze změny. Povinnost pozitivního document→Core→D21→D22 důkazu se váže na konkrétní schválený dokumentový typ/formu. ATTACHMENT bez samostatného schválení neaktivovat; [Ontos #1668](https://github.com/TechsioCZ/ontos/issues/1668) je `status:later`. Chybějící schválený případ musí mít doloženou applicability, nikdy fake PASS nebo vymyšleného producenta. Core Access/SpiceDB, owner business policy a D21/D22 odpovědnosti nepřevádět mezi moduly. Obecné Media/access assertions patří [ontos-analysis #34](https://github.com/TechsioCZ/ontos-analysis/issues/34), integrity [#77](https://github.com/TechsioCZ/ontos-analysis/issues/77), release boundaries [#42](https://github.com/TechsioCZ/ontos-analysis/issues/42).

**Rozšířit existující D20-CURRENT-01-T01/T02/T06/T08, C01/C02/C06 (nepřidávat nové IDs):**

1. Srovnat přesně dostupné Core Current/metadata vs. nový download pro autentického document ownera. Current V1 `revision=1` ověřuje použitelný source fact v určeném okamžiku, neuděluje Permission pro bytes a není trvalým příslibem absence pozdější revoke/corruption.
2. Pro autorizovaný LINK doložit, že samotné otevření linku znovu posuzuje Current permission; pro chráněné bytes/download potvrdit exact owner-qualified asset/pin/hash. Po revoke se nově iniciovaný read/reconnect/Range musí zastavit; již zahájený správně autorizovaný transfer **smí doběhnout**. U streaming integrovaného downloadu zachovat skutečné limity verified body (nepožadovat falešné zero-byte promise při pozdním digest mismatch).
3. Z původního D20 receipt ani pozitivního Catalog Current nedělat důkaz document-owner byte path, nového workloadu, D21 disclosure či provider transportu. Existující pin/integrity/common runtime případy pouze převzít #34/#77 při kompatibilním SHA. Nové izolované delty identifikovat bez druhého obecného testu.

```gherkin
Given Current V1 pro A byl v T1 AVAILABLE a v T2 je oprávnění k bytes odvoláno.
When V T3 document owner iniciuje nový read nebo LINK open.
Then Dřívější Current neumožní nový nepovolený disclosure; výsledek odpovídá čerstvé autentizaci a přesné Core evidenci.

Given A je stále identický Media Asset s původním pinem/hash a existuje skutečně schválený typ dokumentu.
When Je owner-mediated chráněný download použit pro přípravu zprávy.
Then Přesná byte identity/Current V1 jsou doloženy bez V2, přepisu A nebo záměny za nový dokument.
```

**Output:** `d22-owner-current-download-compatibility.md`: exact guarantees, auth moment, source/contract sha, potential true gap vs. #34/#77 receipt a applicability. Nehodnotit přípravu zprávy jako Core byte integrity PASS.

## Cíl a owner

Přesně vymezit, co současná implementace dokazuje výrazem AVAILABLE Current V1, HEAD 200 a úspěšně dokončeným GET, a srovnat tyto garance s aktivní D20 specifikací a ratifikovaným streaming rozhodnutím. Technický storage pin není business verze, stat není SHA256 proof a nekompletní přenos není validní celý soubor. Společné access/Current runtime proof vlastní #34, corruption/recorder/pin behavior proof #77.

**Owner:** Core Media pro byte identity a Current fakt; Catalog pro vyhodnocení vlastní reference; integrity recorder kanonicky #77.

**Ontos issues:** [ontos#1428](https://github.com/TechsioCZ/ontos/issues/1428), [ontos#1434](https://github.com/TechsioCZ/ontos/issues/1434), [ontos#1443](https://github.com/TechsioCZ/ontos/issues/1443), [ontos#1445](https://github.com/TechsioCZ/ontos/issues/1445), [ontos#1446](https://github.com/TechsioCZ/ontos/issues/1446).

## Lokální scope

- D20 normativní guarantee matrix pro ready/sealed metadata, Current stat+pin, HEAD stat, streaming GET a full read-back.
- Rozlišení schváleného streamingu s withheld-last-chunk od nepravdivého slibu, že žádný neověřený chunk neopustí službu.
- Rozlišení technické verze/ETag, potvrzené byte identity, logické Current V1 a historické business reference; pouze lokální reconciliation tvrzení, ne nové verzování.
- Neověřené či omezené pin předpoklady a identické bytes obnovené pod novým pinem jako explicitní owner decision handoff, bez implementace repair/re-pin/destrukce.
- Pouze unikátní delta nad receipts #34/#77; runtime se neduplikuje, stávající Catalog adapter a business assignments vlastní jiný task.

## Canonical handoffy

- [ontos-analysis#34](https://github.com/TechsioCZ/ontos-analysis/issues/34): Společný Current V1/access/download/ResourceRef a history/link proof; zejména DOWN-02-C02/C03/C06/C07/C08.
- [ontos-analysis#77](https://github.com/TechsioCZ/ontos-analysis/issues/77): Kanonický verify-read classification, proven corruption versus timeout, same-length replacement/ETag limits, recorder enrollment a durable failed. Přebírat MEDIA-01-T01/T02/T03/T05/T06 a E01–E04, neprovádět znovu.

## Připnuté source anchors

- [`app/docs/architecture/CORE_MEDIA.md`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/docs/architecture/CORE_MEDIA.md)
- [`app/packages/core-runtime/src/media/verified-read.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/media/verified-read.ts)
- [`app/packages/core-runtime/src/media/verification.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/media/verification.ts)
- [`app/packages/core-runtime/src/media/download.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/media/download.ts)
- [`app/packages/core-runtime/src/media/current-contract.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/media/current-contract.ts)
- [`app/packages/core-runtime/src/media/download-contract.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/media/download-contract.ts)
- [`app/packages/core-runtime/src/media/s3-object-storage.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/media/s3-object-storage.ts)
- [`app/packages/core-runtime/src/generated-reads/asset-current.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/src/generated-reads/asset-current.ts)
- [`app/packages/core-runtime/tests/unit/core-media-current-stat.test.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/tests/unit/core-media-current-stat.test.ts)
- [`app/packages/core-runtime/tests/unit/core-media-verified-read.test.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/packages/core-runtime/tests/unit/core-media-verified-read.test.ts)
- [`app/apps/shell-super-app/tests/integration/core-media-e2e-recovery-faults.test.ts`](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/apps/shell-super-app/tests/integration/core-media-e2e-recovery-faults.test.ts)

Při vlastním běhu ověřit existenci/symbol i účinné kontrakty na run SHA; source link je přípravná navigace, nikoli automatický runtime důkaz.

## Konečné leaf tasks

### D20-CURRENT-01-T01

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Vytvořit guarantee matrix pro owner Current, metadata, HEAD, GET a full verification. Každému public výsledku přiřadit přesně provedené checks, data načtená od providera, platnost v čase, permission předpoklad a to, co výsledek nedokazuje. Uvést, že stat nenahrazuje digest, ready row nenahrazuje dostupnost a revision=1 neuděluje práva. Schema přebírat z D20-ID-01-T02 a seal/provenance z D20-INGEST-01-T03. Zde je canonical pouze matice read/HEAD/GET guarantees.

**Povinný výstup:** guarantee-matrix.json s exact symbol ref pro statReadyMediaAsset, statRecordedObject, openVerifiedMediaStream, verifyReadyMediaAsset a Current handler.

### D20-CURRENT-01-T02

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Zpracovat reconciliation původního 'nevydat poškozené bytes' s ratifikovaným streaming downloadem. Doložit verifiedBody withholding posledního neprázdného chunku, clean completion až po verdictOf, možné dřívější unverified chunks a klientskou povinnost nepřijmout nekompletní tělo. Nezaměnit HTTP 200 response headers s dokončeným validním obsahem. Navrhnout přesnou akceptační formulaci bez automatického buffering redesignu.

**Povinný výstup:** streaming-acceptance-reconciliation.md s confirmed decision source, observed semantics, client completion boundary a případným unresolved authority.

### D20-CURRENT-01-T03

**Routing:** `COVERED_BY` · **Canonical:** [ontos-analysis#77](https://github.com/TechsioCZ/ontos-analysis/issues/77).

Převzít z #77 konkrétní evidence pro framing, provider outage/404, complete digest/size mismatch, changed object při read-back a durable failure. Odkázat canonical assertions na každou D20 klasifikaci; neprohlásit chybějící integrity enrollment za neexistenci safe download abort ani za úspěšný recorder.

**Povinný výstup:** integrity-receipts.json s assertion-level mappingem MEDIA-01, kompatibilitou fingerprintu a odlišením transfer/durable-state výsledku.

### D20-CURRENT-01-T04

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Vypracovat rozhodovací ledger technických pinů: x-amz-version-id vs. etag fallback, pinless staré řádky, chybějící/unstabilní/non-content-derived ETag, same-length replacement, výměna po Current a stejné bytes s jiným pinem po copy/restore. Každou položku přiřadit existujícímu assertion #77 nebo skutečně nové D20 guarantee otázce. Neoznačit MD5 ETag za SHA256 proof ani storage object pin za revisionId.

**Povinný výstup:** pin-assumption-ledger.json s assumption, code branch, supplier/operations owner, evidence_ref, guarantee impact, routing a required decision; žádná druhá exekuce pin testů.

### D20-CURRENT-01-T05

**Routing:** `COVERED_BY` · **Canonical:** [ontos-analysis#34](https://github.com/TechsioCZ/ontos-analysis/issues/34).

Převzít společný owner Current/access proof z #34, včetně precise ResourceRef, unready/failed statusů, absence/forbidden/unavailable/unverified taxonomy a zachování historické reference po novém uploadu. Rozlišit coverage převzatou z unit testu, jednoho procesu a skutečného Catalog serveru; konkrétní Catalog business chain řeší odpovídající owner task.

**Povinný výstup:** current-receipts.json s přesnými requirement/assertion IDs a bez druhého generic Current testu.

### D20-CURRENT-01-T06

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Vymezit specifikační rozdíl HEAD vs. GET: HEAD může potvrdit dostupnost správné velikosti, ale neodhalí same-size corruption; Current navíc posuzuje existující pin, GET posuzuje bytes. Zaznamenat očekávané odlišné výsledky pro stejný objekt jako možné správné chování a určit, které původní akceptační věty potřebují upřesnit. Nové security/product rozhodnutí nevydávat za automatickou technickou opravu.

**Povinný výstup:** head-current-download-contract.md s konkrétní truth table a odkazy na přejatou runtime evidence.

### D20-CURRENT-01-T07

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Navrhnout nejmenší owner handoff pro healthy bytes pod změněným pinem a legacy pinless row, pokud je vyžadována silnější garance. Popsat možnosti beze změny, potvrzená provozní precondition nebo zvlášť schvalovaný owner repair, dopad na Current/digest/historii a zákaz automatického přepisu ready identity. Neimplementovat re-pin, V2, restore job ani physical DELETE.

**Povinný výstup:** remediation-design.md s rozhodovacími alternativami, defaultem zachovat current scope a přesným ownerem nevyřešené garance.

### D20-CURRENT-01-T08

**Routing:** `LOCAL_DELTA` · **Canonical:** tento D20 task; po dedup preflightu.

Zpracovat per-product closure relevance tak, aby připravenost implementace, Current guarantee, real-provider qualification, neprovedené nové delta testy a demo byly samostatné osy. Test classification a receipt disposition nelze sloučit do jednoho zeleného statusu. Přetrvávající defect zůstává skutečný blocker relevantního scope, absence demo nikoli.

**Povinný výstup:** closure-input.json a result.json včetně coverage všech leaf/case IDs a jasného no-change/clarification/gap závěru.

## Akceptační a kontrolní cases

Cases ověřují příslušný analytický kontrakt nebo přesně vymezené produktové assertion. Při převzetí důkazu se nevykonává nový produktový test. Pro negativní produktový case doložit typovaný neúspěch i nepřítomnost neoprávněného write/grantu/side effectu.

### D20-CURRENT-01-C01

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Ready asset má potvrzený digest, ale Current provádí pouze stat a porovnání případného pinu.
When Auditor srovná veřejné tvrzení AVAILABLE s přesnými podmínkami statReadyMediaAsset.
Then Specifikace nepřipíše Current nové hashování bytes; označí assumptions o pinu a permission, zachová Current V1 revision=1 bez nového version store.
```

### D20-CURRENT-01-C02

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Série chunků obsahuje později prokázanou korupci a transport již poslal prefix.
When Audit vyhodnotí ratifikované streamování a withheld-last-chunk pravidlo z code/decision ledgeru.
Then Akceptace vyžaduje nemožnost čistě dokončit chybný soubor, ne nepravdivé zero-byte tvrzení; runtime výsledek musí být převzat od kanonického ownera.
```

### D20-CURRENT-01-C03

**Mode:** `EXTERNAL_REFERENCE` · canonical [ontos-analysis#77](https://github.com/TechsioCZ/ontos-analysis/issues/77) · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Provider timeout, 404, předčasný konec, changing stat nebo kompletně prokázaný hash/size mismatch.
When Audit validuje klasifikační a durable-state receipt #77.
Then Timeout není failed ani canonical ABSENT, kompletní prokázaná korupce se nepřijme; safe abort a případný failed write jsou oddělené assertions, chybějící receipt PENDING_EXTERNAL.
```

### D20-CURRENT-01-C04

**Mode:** `EXTERNAL_REFERENCE` · canonical [ontos-analysis#77](https://github.com/TechsioCZ/ontos-analysis/issues/77) · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Asset nemá zaznamenaný pin nebo provider nedává stabilní content-derived identitu a bytes se změní při stejné délce.
When Audit přiřadí canonical pin behavior #77 k původní D20 guarantee.
Then Není dovoleno tvrdit univerzální detekci Current; evidence popíše aktuální slabší garanci a případný rozhodovací handoff. Nevykoná se druhý same-length swap test.
```

### D20-CURRENT-01-C05

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Stejné korektní bytes byly provozně obnoveny pod novým ETag nebo object version pinem.
When Lokální contract reconciliation porovná Current pin mismatch a GET digest equality.
Then CURRENT_UNVERIFIED a úspěšně ověřený GET se neoznačí automaticky jako logický rozpor; re-pin/restore authority chybí a případný návrh zůstává explicitně PROPOSED.
```

### D20-CURRENT-01-C06

**Mode:** `LOCAL_DELTA` · **Výchozí result:** `NOT_RUN`.

```gherkin
Given HEAD vrací 200 pro objekt správné délky, jehož bytes mají jiný digest.
When Auditor sestaví HEAD/GET/Current truth table a mapuje evidence.
Then HEAD není vydáváno za content-integrity PASS; GET může abortovat a Current závisí na pin evidence. Žádné falešné globální 'všechny reads ověřují SHA256'.
```

### D20-CURRENT-01-C07

**Mode:** `EXTERNAL_REFERENCE` · canonical [ontos-analysis#34](https://github.com/TechsioCZ/ontos-analysis/issues/34) · **Výchozí result:** `NOT_RUN`.

```gherkin
Given Kanonický #34 doložil Current V1 exact reference a historický asset, případně jeho receipt pochází z jiného SHA/provideru/scope.
When Audit vyhodnotí compatibility pro své konkrétní D20 assertions.
Then Pouze kompatibilní evidence se přijme; neslučit unit, single-process a real-Catalog chain úrovně ani vydat starý proof za nový provider PASS.
```

## Doplňující doménové review otázky — povinný handoff z umbrella #104

**Povinná doménová review otázka, nikoli nový přijatý produktový requirement.** Všechny výsledky začínají `NOT_REVIEWED`. Doplň jen skutečně nepokrytou D20 delta; jinak `COVERED_BY_EXISTING`, `PENDING_EXTERNAL`, `NO_CHANGE`, `AUTHORITY_CONFLICT`, `DECISION_REQUIRED` nebo `FUTURE_SCOPE` s přesnou evidencí. Nenahrazuje existující leaf/case ID a nemění jejich počet.

**Kanonický registr:** [QUESTIONS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/QUESTIONS.md) · [question-register.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/control/question-register.json). Tento child je jediný owner následujících otázek; jiné tasks smějí dodat pouze evidence nebo consume odpověď. Každou otázku uzavřít vlastní dispozicí + přesnou authority/source/evidence referencí, případný PO blocker explicitně. `#` odkazuje jen na GitHub issue.

### D20-Q04 — Časová platnost Current V1 a nové stažení (P0; LOCAL_CONTRACT_REVIEW)

**Otázka:** Je owner-issued AVAILABLE Current okamžitý fact, nebo jej konzumenti mylně používají jako trvalý download grant? Kdy je potřeba nová autorizace a nové ověření bytes?

**Jediný odpovědný child:** [ontos-analysis#109](https://github.com/TechsioCZ/ontos-analysis/issues/109), task `D20-CURRENT-01`; **existující leaf:** `D20-CURRENT-01-T01`; **existing cases:** `D20-CURRENT-01-C01`.

**Kontrolní scénář (nepřidává nový case ID):** V T1 Current vrátí AVAILABLE; v T2 se změní oprávnění nebo dostupnost objektu; v T3 vznikne nový GET/HEAD. Prověřit, že starý Current není permanentní oprávnění ani nový důkaz integrity a že se správně vyhodnotí čerstvý request.

**Evidence / očekávaný výstup:** Guarantee matrix currentness/permission vs. HEAD/GET, revocation claim z ontos-analysis#34 a explicitní distinction již probíhajícího autorizovaného streamu; nepřevzít cizí runtime test.

**Scope boundary:** Žádný požadavek neustále reautorizovat již spuštěný stream; žádná nová revize nebo persistent Current pointer.

**Rozhodovací eskalace:** Pokud public contract slibuje delší platnost, označit AUTHORITY_CONFLICT/decision, nikoli domyslet TTL.


### D20-Q08 — Legacy pinless Media Asset po změně schématu (P1; VERIFY_EXISTING)

**Otázka:** Je kompatibilita starších rows bez technického pinu a dodatečných metadat již správně explicitně vyhodnocena? Nevyžaduje se nový paralelní audit?

**Jediný odpovědný child:** [ontos-analysis#109](https://github.com/TechsioCZ/ontos-analysis/issues/109), task `D20-CURRENT-01`; **existující leaf:** `D20-CURRENT-01-T04`; **existing cases:** `D20-CURRENT-01-C04`.

**Kontrolní scénář (nepřidává nový case ID):** Historický ready row nemá stabilní pin; Current a GET mohou legitimně poskytovat různé úrovně garance. Ověřit již naplánovaný D20-CURRENT-01-C04 proti canonical ontos-analysis#77.

**Evidence / očekávaný výstup:** Existing T04/C04 proof a canonical receipt #77, source SHA; pouze označit coverage nebo gap.

**Scope boundary:** Již pokryto v issue #109; žádný nový leaf/case, migrace ani nové testování bez prokázané unikátní delty.

**Rozhodovací eskalace:** Pokud canonical proof chybí, PENDING_EXTERNAL, ne takeover.


### D20-Q09 — Restore / přesun stejných bytes pod nový technický pin (P1; VERIFY_EXISTING)

**Otázka:** Je již v existing pin truth-table vyřešena situace, kdy zůstane SHA256 bytes stejný, ale ETag/versionId se změní po provozní obnově?

**Jediný odpovědný child:** [ontos-analysis#109](https://github.com/TechsioCZ/ontos-analysis/issues/109), task `D20-CURRENT-01`; **existující leaf:** `D20-CURRENT-01-T04`, `D20-CURRENT-01-T07`; **existing cases:** `D20-CURRENT-01-C05`.

**Kontrolní scénář (nepřidává nový case ID):** Stejné bytes jsou na jiném provider key nebo mají nový object version pin. Current může být unverifiable, ačkoli verified GET uspěje. Nepovažovat za automatický invariant violation nebo povolit tichý re-pin.

**Evidence / očekávaný výstup:** Existing T04/T07/C05 and canonical ontos-analysis#77; zaznamenat přesnou provider a identity úroveň.

**Scope boundary:** Již pokryto v issue #109; bez nového restore jobu, re-pinu, migration či fyzického delete.

**Rozhodovací eskalace:** Případná silnější garance zůstává návrhem PO/owner decision.

## Povinný záznam na nejnižší úrovni

Každý leaf má disposition a source permalink + SHA + path/symbol. Každý contract record uvádí data/policy/storage/lifecycle ownera; public entrypoint a schema/version; pole/povinnost/validaci/tenant/ResourceRef; actor/company scope a permission; currentness a úplnost; typed errors; idempotency/retry/partial failure; DB writer/migraci; compatibility a outage behavior. Každý finding: requirement → code/contract → skutečný projev/evidence → impact → owner → minimální návrh → regression assertions → rollout/rollback či no-change. Nové rozhodnutí je PROPOSED, nikoli schválené.

Každá evidence má `result`, `level`, `origin`, `claim_type`, source/build/test hashes, přesný case/test/command, prostředí a real/substituted boundary. Nepřenášet PASS mezi odlišnými scopes nebo providers.

## Výstupy

**RUN_ROOT:** `ontos-analysis-output-2026-11-d20-documents-ownership/runs/<run_id>/`. **TASK_ROOT:** `RUN_ROOT/tasks/D20-CURRENT-01/`. Worker zapisuje jen do TASK_ROOT. Cesty níže začínající `control/`, `report/` nebo `tests/` jsou kanonické relativně k RUN_ROOT a zapisuje je jen koordinátor; worker předá draft ve svém TASK_ROOT. Ostatní názvy jsou task-local podklady. Koordinátor z nich skládá jediné globální registry podle PROCESS.

Společné task-local: `assignment.json`, `leaf-results.json`, `owner-contracts.json`, `acceptance.json`, `result.json`, `review.json`.

- `tasks/D20-CURRENT-01/guarantee-matrix.json`
- `tasks/D20-CURRENT-01/streaming-acceptance-reconciliation.md`
- `tasks/D20-CURRENT-01/integrity-receipts.json`
- `tasks/D20-CURRENT-01/pin-assumption-ledger.json`
- `tasks/D20-CURRENT-01/current-receipts.json`
- `tasks/D20-CURRENT-01/head-current-download-contract.md`
- `tasks/D20-CURRENT-01/remediation-design.md`
- `tasks/D20-CURRENT-01/closure-input.json`
- `tasks/D20-CURRENT-01/result.json`

## Definition of Done

- Garance Current, metadata, HEAD a dokončeného GET jsou přesně oddělené a doložené kódem i rozhodnutím.
- Stat/ETag není prezentován jako SHA256, storage pin není business revision a nové bytes nejsou V2 pod starým ID.
- Common Current proof #34 a integrity/pin/recorder proof #77 se pouze přebírají, případné nové assertions mají explicitního kanonického ownera.
- Žádný automatický re-pin, restore, failed→ready, delete nebo nový Documents aggregate není součástí provedené práce.
- 8 leaves a 7 cases mají poctivou klasifikaci; production qualification a demo jsou odděleny od per-issue implementation closure.
- Každý leaf/case má explicitní disposition/result a evidence; žádný silent skip.
- Jeden primární pass + nezávislé kritické review, nejvýše jeden cílený supplement a jeden technický resume. Dva pokusy nad stejnými vstupy bez nového důkazu → STOP/BLOCKED.
- Žádná native issue vazba, product mutation, demo gate ani převzetí cizí canonical práce.
