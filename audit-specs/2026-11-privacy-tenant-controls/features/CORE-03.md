<!-- ontos-privacy-tenant-controls:2026-11:CORE-03 -->

**Závazné PO rozhodnutí DEC-23 — demo není closure gate:** Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.

# [Privacy governance][CORE-03] Použitelné field permissions a konzistentní list/detail/search

**Umbrella:** [#12](https://github.com/TechsioCZ/ontos-analysis/issues/12) · **Proces:** [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md) · **Pracovní větev:** [audit/2026-11-privacy-tenant-controls](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls)

## 0. Repozitáře, mandát a pravdivý stav

- **WORKING + OUTPUT:** `TechsioCZ/ontos-analysis`, branch `audit/2026-11-privacy-tenant-controls`. Cwd, návrhy, evidence i případné analytické opravy patří sem.
- **SOURCE READ ONLY:** `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33` je přípravná baseline. CTRL-01 připne při skutečném spuštění aktuální main a změny proti této baseline; důkazy různých SHA nemíchat.
- Produktové cesty `app/verticals/...`, `app/packages/...`, `app/apps/...` a produktové `docs/...` v tomto issue patří **SOURCE repozitáři Ontos**, nikoli pracovnímu cwd ontos-analysis. Absence `app/` v working repu není nález chybějící implementace. Nedostupný source je přístupová blokace.
- **Výstup:** `ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/CORE-03/`. Žádný output ani build/cache artefakt nevznikne v read-only source checkoutu. Žádné zápisy do Ontos souborů, branchí, issues, komentářů, labels, PR ani dependency objektů.
- Autorizovaný rozsah tohoto zadání je analýza, dostupné bezpečné ověření a konkrétní návrh. Vytvoření issue nespouští harness ani implementaci. Audit `NOT_STARTED`, lokální preflight `NOT_RUN`, všechny níže uvedené cases `NOT_RUN`.
- Dev/QA demo v jiném účtu/repu je nedostupné. Hlášení o něm zůstává `REPORTED_UNVERIFIED`; nevymýšlet jeho build, konfiguraci ani příčinu incidentu. Neaktivovat přiložené projektové soubory bez samostatného pokynu.

## 1. Cíl a výchozí evidence

Prověřit skutečný dopad field permissions na legitimní práci, importy a výběry záznamů. Navrhnout použitelné role presety a minimální relevantní vyhodnocení, zachovat redakci a owner query enforcement bez falešných prázdných výsledků či datových úniků.

`field-write-authorization.ts` rozlišuje skutečně zapisované field paths: DENIED pro zapsané pole odmítne, nezapisovaná DENIED pole lze přeskočit. V připnuté implementaci se však UNAVAILABLE deklarované field decision vyhodnocuje před filtrováním na skutečné writes, a proto je kandidátem širšího blokování. Je nutné doložit konkrétní route; nejde o potvrzený demo incident. Read field redakce a technická unavailable nejsou stejný výsledek.

Výsledek musí odlišit doložený kód a kontrakt, runtime důkaz, hypotézu a návrh změny. Stav GitHub issue/PR, GOLD dokument ani test s nahrazenou authority samy neprokazují fungující veřejný E2E průchod.

## 2. MicroVertical ownership — ACCEPTED_BY_USER

Požadavek uživatele na skutečné oddělení ownerů je **ACCEPTED_BY_USER**, není čekajícím návrhem. Každá MicroVertical vlastní canonical data, tenant konfiguraci, business pravidla, rozhodnutí, persistence/migrations, události a lifecycle své domény. Core dodává neutrální identitu, scope, permission, mandate a audit mechanismy; nevlastní univerzální business engine. Symmy vlastní transport/mapping/orchestraci integrační práce; cílový owner vlastní účinek. Jedna tenant obrazovka skládá veřejná owner API a nevytváří druhý policy store.

| Owner | Vlastní autorita a výstup |
|---|---|
| Core Access | Permission rozhodnutí, field groups a bezpečné rozpoznání skutečných write paths. |
| Party/Customer Context/Order/Assortment/Projects | Canonical doménová pole, read/query predicate, write semantics a vlastní veřejné kontrakty. |
| Shell/UI | Srozumitelná redakce a diagnostika; nesmí znovu centralizovat soukromá data. |
| Tenant správce | Podporované role presety a pokročilá omezení polí v konkrétním scope. |

U každé dotčené hranice doložit ownera faktu/config/decision, publikovaný kontrakt/verzi, caller a receiver, actor/scope, currentness, effect a failure semantics. Žádné cross-owner private imports, cizí SQL/repository, předávání cizího SQL executoru, shared business transakce nebo zápis do cizího schema. Sdílená platforma není důkaz porušení ownership; samotný samostatný package zase není důkaz nezávislého deploye. Ověřit veřejný průchod, samostatnou kompatibilní změnu ownera a failure isolation. Pokud testovací prostředí chybí, uvést konkrétní omezení, nikoli tvrdit splnění.

## 3. Výchozí source anchors

- [app/packages/core-runtime/src/actions/field-write-authorization.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/packages/core-runtime/src/actions/field-write-authorization.ts) — Pořadí unavailable a writtenFieldPaths; skutečně zapisovaná pole.
- [app/topology/authorization-catalog.json](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/topology/authorization-catalog.json) — Field capabilities a parent record access ve skutečném katalogu.
- [app/verticals/party-registry/src/api/party-correction.read.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/party-registry/src/api/party-correction.read.ts) — Party correction a související field/read/Privacy cesta.
- [app/verticals/commerce-customer-context/src/api/saved-address-list.read.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/commerce-customer-context/src/api/saved-address-list.read.ts) — List osobních adres a field redakce.
- [app/verticals/commerce-order/src/actions/prepare-order-commitment.action.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/commerce-order/src/actions/prepare-order-commitment.action.ts) — Finanční write fields a konkrétní owner Action.

Každý použitý anchor při běhu znovu navázat na přesný SHA a symbol/call-site. Číst producer → kontrakt → consumer i opačně; nevyvozovat celou cestu z názvu souboru. Existující související Ontos issues/PR pouze načíst, zapsat URL, aktualizaci a snapshot/hash; duplikáty nepřidávat. Aktuální explicitní PO požadavek, source kontext a Accepted ADR oddělit od popisu implementace.

## 4. Konečný seznam leaf úkolů

### CORE-03-T01 — Inventarizovat dotčená pole

Vypsat Party jména, kontakty, identifikátory/match/correction evidence; CCC address label a postalAddress; Assortment audience/policy; Order financial amounts; Core identity metadata a Projects owner/candidate labels. U každého uvést descriptor, payload path, owner a konkrétní legitimní journey.

**Konkrétní výstup:** Field inventory s capability, scope, read/write použitím a parent read předpokladem.
**Evidence leafu:** řádek `CORE-03-T01` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-03-T02 — Srovnat record read a field access

Pro list/detail/search určit parent read, record selector a dostupná pole. Prověřit counts, sort a filter jako možné odvození chráněných hodnot. Záznam nepřístupný jako celek nezaměnit za redigované jednotlivé pole.

**Konkrétní výstup:** Journey matice record visibility versus field visibility, safe query a UI expected output.
**Evidence leafu:** řádek `CORE-03-T02` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-03-T03 — Prověřit skutečné nested writes

Zkontrolovat writtenFieldPaths na nested objektech, arrays, null, prázdných hodnotách a omitted paths. Rozlišit absence pole od explicitního odstranění; bez grantu skutečně zapisované pole nepropustit. Nepřítomný field nemá vyžadovat grant jen kvůli deklaraci.

**Konkrétní výstup:** Přesné payload examples a owner write výsledky; code path/codec proof pro změny a omission.
**Evidence leafu:** řádek `CORE-03-T03` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-03-T04 — Změřit rozsah field unavailable

Ověřit konkrétní request, v němž unavailable deklarovaná, ale nezapisovaná field group blokuje jinak oprávněnou změnu. Vedle current chování připravit minimální relevantní vyhodnocení, aniž by se neznámý skutečný write stal allow.

**Konkrétní výstup:** Doložený current ordering, scoped návrh a case s nezapisovaným i skutečně zapisovaným unavailable polem.
**Evidence leafu:** řádek `CORE-03-T04` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-03-T05 — Navrhnout role presety polí

Pro obchod, support a administraci navrhnout použitelné přesné skupiny fields; zaměstnanec nepotřebuje jednotlivě klikat každý technický grant. Pokročilé zúžení tenantem zůstává možné; nepřidat implicitní bulk export.

**Konkrétní výstup:** Preset field matrix, preview rozdílů a legitimní/zakázané journey po aplikaci návrhu.
**Evidence leafu:** řádek `CORE-03-T05` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-03-T06 — Zachovat owner query enforcement

Doložit predicate uvnitř skutečného owner read/query a propojení s permission výsledkem. Žádný centrální filtr nad předem načtenými všemi osobními údaji, cizí DB reader nebo odhad existence podle prázdného názvu.

**Konkrétní výstup:** Call-chain, public query contract, minimální data flow a negativní isolation proof.
**Evidence leafu:** řádek `CORE-03-T06` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-03-T07 — Navrhnout pravdivé veřejné výsledky

Oddělit redacted, absent, not found a unavailable jen v mezích bezpečného kontraktu. Prázdné jméno v select boxu nesmí tvrdit neexistujícího uživatele; současně explain nesmí prozradit cizí record. Navázat CORE-05.

**Konkrétní výstup:** Read/UI schema návrh, safe labels/reasons a konkrétní příklady list/detail/search.
**Evidence leafu:** řádek `CORE-03-T07` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-03-T08 — Prověřit změnu práv během session

Po revokaci field read nebo role ověřit další read/export/link a cache currentness. Historický plný payload se nesmí stát novou autoritou. Owner outage nesmí vyvolat private-data fallback ani blokovat nezávislý owner read.

**Konkrétní výstup:** Revocation/cache/outage test návrh a contract handoff na dotčené ownery.
**Evidence leafu:** řádek `CORE-03-T08` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

## 5. Tenant volby a hranice rozhodování

- **PROPOSED:** Použitelné role presety s field groups místo povinné konfigurace každého technického pole; pokročilé zúžení zůstává tenant možnost.
- **PROPOSED:** Omezení vyhodnocování field write na skutečně relevantní payload paths, pouze po důkazu bezpečného codec/path enforcement.
- **PROPOSED:** Srozumitelné redaction/availability výsledky v podporovaných veřejných kontraktech bez úniku cizích record facts.

Tyto konkrétní produktové defaulty a nové workflow nejsou automaticky schválené. Popsat dnešní chování, navržený nejmenší rozdíl, alternativu, doménového ownera, dopad a případný skutečný nerozhodnutý PO rozpor. Neptat se znovu na již schválené repo směrování, owner izolaci nebo samotnou přípravu analýzy. Požadavek na vlastní návrh není oprávnění aktivovat jej v produktu.

**Pevné hranice:** tenant isolation; current identity a skutečné permission; příslušné owner business podmínky a relevantní Privacy blockers; přesný původní intent a pravdivá evidence. Tenant volba nefalšuje classification, neudělá z výpadku allow a nenahradí chybějící provider. Lidské schválení, automatický runtime recheck a doménový stav pojmenovat odděleně.

## 6. Konečná acceptance matice

Každý case má samostatné ID a výchozí stav **NOT_RUN**. Při běhu doplnit skutečnou veřejnou route/entrypoint, actor, tenant/LE scope, účinnou konfiguraci a migrace, product/test SHA, příkaz/run ID a substitution hranice. Úspěch vyžaduje skutečný owner effect či autorizovaný read; negativní case také důkaz absence nepovoleného účinku. Statický nález není PASS a test double není produkční gateway E2E.

### CORE-03-C01 — Redakce oprávněně čteného recordu

```gherkin
Given uživatel smí číst adresní record, ale nemá postalAddress field read
When načte detail
Then dostane bezpečně redigovaný výsledek podle kontraktu, nikoli tvrzení že record neexistuje
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-03-C02 — Omitted field bez grantu

```gherkin
Given payload neobsahuje chráněný field a ostatní writes jsou oprávněné
When spustí se konkrétní owner Action
Then chybějící grant nezapisovaného pole nezablokuje nesouvisející změnu; null a explicitní delete se nepletou s omission
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-03-C03 — Skutečně zakázaný write

```gherkin
Given payload skutečně obsahuje nepovolený field včetně nested/array cesty
When Action projde do field gate
Then handler jej nezapíše a vrátí přesné safe odmítnutí bez nepovoleného vedlejšího účinku
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-03-C04 — Search bez inference úniku

```gherkin
Given chráněný field by ovlivnil sort/filter/count
When uživatel vyhledává bez jeho oprávnění
Then z pořadí či počtů neodvodí nepovolenou hodnotu; enforcement proběhne u ownera
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-03-C05 — Revokace při existující session

```gherkin
Given uživatel dříve měl field read a cache obsahuje plný payload
When grant zanikne a klient znovu načítá nebo exportuje
Then nový přístup nepoužije starou cache jako authority a odebraná pole nevydá
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-03-C06 — Nezávislý owner read při outage

```gherkin
Given CCC je nedostupné a samostatný Party read má všechny své předpoklady
When uživatel načítá tento Party read
Then funguje v oprávněném vlastním scope bez CCC private query a bez zbytečné globální blokace
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-03-C07 — Unavailable skutečné versus nezapisované pole

```gherkin
Given declared field decision je UNAVAILABLE, jednou je field omitted a podruhé skutečně zapisovaný
When porovná se současná implementace a navržená relevantní evaluace
Then evidence přizná current širší blokování; návrh nesmí propustit neověřený skutečný write ani označit technický outage za chybějící grant
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

## 7. Dependencies, handoff a canonical výstupy

**Tvrdé upstream dependencies:** `CTRL-01`.
**Handoff references:** `CORE-01`, `CORE-05`, `INT-02`, `DOWN-04`.

Kromě výslovných hard dependencies jsou odkazy koordinací, nikoli zákazem nezávislé analýzy. Chybějící handoff blokuje pouze konkrétní tvrzení/case, které jej potřebují; netvořit kruhové blokace celých children.

CORE-01 převezme potřebné preset fields, INT-02 konkrétní customer payload semantics, DOWN-04 list/search a CORE-05 bezpečné rozlišení redakce/availability. Změna query nebo datového kontraktu patří příslušnému ownerovi.

V adresáři `ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/CORE-03/` odevzdat:
- `assignment.json`: fixní scope, owner, task/case IDs, budget, authority digest, vstupní fingerprint a repo routing.
- `leaf-results.json`: kompletní výstupy všech 8 leafů, dohledatelná fakta, hypotézy a návrhy.
- `owner-contracts.json`: canonical fact/config/decision owner, veřejné hrany/verze, izolace a failure kontrakty.
- `policy-options.json`: podporované tenant možnosti, doporučený default, alternativy, invarianty a oddělená autorita rozhodnutí.
- `acceptance.json`: všech 7 cases, samostatný execution status a evidence level; nevykonané cases zůstávají NOT_RUN/BLOCKED s konkrétním důvodem.
- `result.json` a nezávislé `review.json`: závěr, pokrytí, nálezy, vazby na existující issues a konečný stav. Čitelný `report.md` může přidat syntézu, nenahrazuje povinná data.

## 8. Bounded RLM, review a ukončení

Řídit se společným PROCESS, jedním run_id, aktuální baseline a jedním canonical ledger writerem. Nejvýše čtyři souběžní agents včetně koordinátora/reviewera; worker nevytváří vlastní neomezený podstrom. Pro leaf jeden primary průchod, jeden nezávislý review a nanejvýš jedno cílené doplnění na konkrétní důkazní mezeru; technický resume pouze nad nezměněným fingerprintem. Po dvou stejných pokusech bez nové evidence skončit s přesnou blokací. Žádné nekonečné retry, automatické requeue nebo vytváření dalších issues kvůli neúplnosti.

Existující testy lze spustit jen v bezpečné izolované dočasné kopii mimo source checkout podle PROCESS. Neměnit produkt, jeho testy ani live konfiguraci; žádné live platby, cloud deployment, destrukce či čtení secrets/.env. Pokud povinný Ontos důkaz vyžaduje nepovolenou změnu, case zůstane pravdivě neprovedený s konkrétním blockerem. Demo-only validace je oddělená `NOT_RUN` / `NO_AGENT_ACCESS`, bez closure gate a bez čekání na follow-up.

**Definition of Done analytického child:** všechny stabilní leaf/case IDs mají výsledek nebo konkrétní blokaci; review vypořádá závažné rozpory; evidence nepřisuzuje nepřístupnému demu neověřená fakta; minimum navržené nápravy má doménového ownera a veřejný kontrakt; žádný write do Ontos. `SEALED` znamená uzavřený analytický balík, nikoli automaticky PASS produktu.
