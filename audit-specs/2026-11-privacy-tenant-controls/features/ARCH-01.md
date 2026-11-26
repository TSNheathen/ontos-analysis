<!-- ontos-privacy-tenant-controls:2026-11:ARCH-01 -->

**Závazné PO rozhodnutí DEC-23 — demo není closure gate:** Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.

# [Privacy governance][ARCH-01] Skutečné MicroVertical ownership a federované tenant nastavení

**Umbrella:** [#12](https://github.com/TechsioCZ/ontos-analysis/issues/12) · **Proces:** [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md) · **Pracovní větev:** [audit/2026-11-privacy-tenant-controls](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls)

## 0. Repozitáře, mandát a pravdivý stav

- **WORKING + OUTPUT:** `TechsioCZ/ontos-analysis`, branch `audit/2026-11-privacy-tenant-controls`. Cwd, návrhy, evidence i případné analytické opravy patří sem.
- **SOURCE READ ONLY:** `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33` je přípravná baseline. CTRL-01 připne při skutečném spuštění aktuální main a změny proti této baseline; důkazy různých SHA nemíchat.
- Produktové cesty `app/verticals/...`, `app/packages/...`, `app/apps/...` a produktové `docs/...` v tomto issue patří **SOURCE repozitáři Ontos**, nikoli pracovnímu cwd ontos-analysis. Absence `app/` v working repu není nález chybějící implementace. Nedostupný source je přístupová blokace.
- **Výstup:** `ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/ARCH-01/`. Žádný output ani build/cache artefakt nevznikne v read-only source checkoutu. Žádné zápisy do Ontos souborů, branchí, issues, komentářů, labels, PR ani dependency objektů.
- Autorizovaný rozsah tohoto zadání je analýza, dostupné bezpečné ověření a konkrétní návrh. Vytvoření issue nespouští harness ani implementaci. Audit `NOT_STARTED`, lokální preflight `NOT_RUN`, všechny níže uvedené cases `NOT_RUN`.
- Dev/QA demo v jiném účtu/repu je nedostupné. Hlášení o něm zůstává `REPORTED_UNVERIFIED`; nevymýšlet jeho build, konfiguraci ani příčinu incidentu. Neaktivovat přiložené projektové soubory bez samostatného pokynu.

## 1. Cíl a výchozí evidence

Popsat a ověřit, jak zjednodušení schvalování zachová samostatné doménové ownery, lokální konfiguraci/persistence a nezávislý lifecycle. Jeden tenant setup má skládat skutečné veřejné owner operace; nesmí vytvořit centrální business policy engine v Core, Shell nebo Symmy.

ADR-0016 a architektonické kontrakty popisují independent deployment seams a veřejné module entrypoints. Uživatel tento požadavek výslovně potvrdil. Současný monorepo layout ani samostatný manifest však samy nedokládají izolované DB identity, nezávislý release nebo failure isolation; tyto konkrétní vlastnosti musí doložit audit.

Výsledek musí odlišit doložený kód a kontrakt, runtime důkaz, hypotézu a návrh změny. Stav GitHub issue/PR, GOLD dokument ani test s nahrazenou authority samy neprokazují fungující veřejný E2E průchod.

## 2. MicroVertical ownership — ACCEPTED_BY_USER

Požadavek uživatele na skutečné oddělení ownerů je **ACCEPTED_BY_USER**, není čekajícím návrhem. Každá MicroVertical vlastní canonical data, tenant konfiguraci, business pravidla, rozhodnutí, persistence/migrations, události a lifecycle své domény. Core dodává neutrální identitu, scope, permission, mandate a audit mechanismy; nevlastní univerzální business engine. Symmy vlastní transport/mapping/orchestraci integrační práce; cílový owner vlastní účinek. Jedna tenant obrazovka skládá veřejná owner API a nevytváří druhý policy store.

| Owner | Vlastní autorita a výstup |
|---|---|
| Každá Business MicroVertical | Vlastní canonical doménová fakta, policy/config, rozhodnutí, lokální transakce a lifecycle. |
| Core Access/runtime | Neutrální permission, identity/scope, mandáty a mechanismy veřejného dispatch. |
| Shell/settings UI | Federovaná prezentace a orchestrace výsledků; žádná druhá pravda o business policy. |
| Symmy | Zdrojová transportní/orchestrační práce a receipts; žádné Pricing/Inventory/Privacy rozhodování za ownera. |

U každé dotčené hranice doložit ownera faktu/config/decision, publikovaný kontrakt/verzi, caller a receiver, actor/scope, currentness, effect a failure semantics. Žádné cross-owner private imports, cizí SQL/repository, předávání cizího SQL executoru, shared business transakce nebo zápis do cizího schema. Sdílená platforma není důkaz porušení ownership; samotný samostatný package zase není důkaz nezávislého deploye. Ověřit veřejný průchod, samostatnou kompatibilní změnu ownera a failure isolation. Pokud testovací prostředí chybí, uvést konkrétní omezení, nikoli tvrdit splnění.

## 3. Výchozí source anchors

- [docs/adr/0016-independently-deployable-microverticals.md](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/docs/adr/0016-independently-deployable-microverticals.md) — Přijaté deployment seams.
- [app/docs/architecture/MICROVERTICALS.md](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/docs/architecture/MICROVERTICALS.md) — Ownership domain modelu, schema, migrací, services a BFF.
- [app/docs/architecture/MODULE_MANIFESTS.md](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/docs/architecture/MODULE_MANIFESTS.md) — Manifest je capability contract, ne automatický důkaz skutečného deployment inventory.
- [app/docs/architecture/MODULE_ENTRYPOINTS.md](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/docs/architecture/MODULE_ENTRYPOINTS.md) — Explicitní entrypoint a legal-entity scope; veřejné entrypoints.
- [app/docs/architecture/DATA_ACCESS.md](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/docs/architecture/DATA_ACCESS.md) — Trusted operation context, owner lokální transaction a evidence.

Každý použitý anchor při běhu znovu navázat na přesný SHA a symbol/call-site. Číst producer → kontrakt → consumer i opačně; nevyvozovat celou cestu z názvu souboru. Existující související Ontos issues/PR pouze načíst, zapsat URL, aktualizaci a snapshot/hash; duplikáty nepřidávat. Aktuální explicitní PO požadavek, source kontext a Accepted ADR oddělit od popisu implementace.

## 4. Konečný seznam leaf úkolů

### ARCH-01-T01 — Sepsat canonical owner mapu

Pro každé navržené tenant nastavení, fakt, policy, decision, event a effect určit jediného canonical ownera a jeho veřejnou změnovou operaci. Označit multi-owner journeys a jejich samostatné commits; názvy domén nesmějí zakrýt sdílené soukromé repository.

**Konkrétní výstup:** Owner/config/decision tabulka včetně konkrétních source symbolů a public handoffů.
**Evidence leafu:** řádek `ARCH-01-T01` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### ARCH-01-T02 — Zmapovat skutečné runtime hrany

Z callerů, module registrací, manifestů a adapterů sestavit graph oběma směry. Oddělit sdílený immutable veřejný kontrakt od importu cizí implementace a povinný runtime předpoklad od volitelného consumeru.

**Konkrétní výstup:** Dependency graph s veřejnými verzemi, caller/receiver a přesnými private-access kandidáty.
**Evidence leafu:** řádek `ARCH-01-T02` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### ARCH-01-T03 — Prověřit persistence a migrations

Vyhledat cross-owner SQL/schema access, cizí repositories, sdílené writery a migrace měnící cizí data. U prokázané hrany určit zda jde o doložený veřejný Core mechanismus nebo překročení business ownership; nejde o plošný zákaz sdílené platformy.

**Konkrétní výstup:** Persistence boundary register a minimální návrh nápravy každé skutečné violation.
**Evidence leafu:** řádek `ARCH-01-T03` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### ARCH-01-T04 — Navrhnout federované tenant nastavení

Rozložit společnou obrazovku na owner Actions/Reads s vlastními permissions, revision, idempotency a výsledkem. UI před aktivací ukáže přesný owner scope; neukládá druhou canonical kopii consentu, cenové tolerance ani skladové source policy.

**Konkrétní výstup:** Veřejný setup/readback kontrakt a přehled owner-local nastavovacích operací; bez obecného policy DSL.
**Evidence leafu:** řádek `ARCH-01-T04` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### ARCH-01-T05 — Vyřešit partial setup a recovery

Popsat když Pricing konfigurace uspěje a Inventory konfigurace selže nebo vrátí nejistý outcome. Zachovat potvrzené úspěchy, neprezentovat celou konfiguraci jako hotovou a neslibovat cross-owner rollback.

**Konkrétní výstup:** Stavová tabulka UI/orchestrace, original invocation IDs, recovery receipts a přesná náprava neúspěšné části.
**Evidence leafu:** řádek `ARCH-01-T05` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### ARCH-01-T06 — Definovat kompatibilitu public kontraktů

Pro každou mezidoménovou hranu určit verzi, vstup/výstup/errors, actor/scope a currentness. Consumer nesmí odhadovat owner stav z interního DB ID; unsupported verze neotevře private fallback.

**Konkrétní výstup:** Verzovaná boundary specifikace a positivní/negativní compatibility cases.
**Evidence leafu:** řádek `ARCH-01-T06` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### ARCH-01-T07 — Doložit samostatný release

Prověřit build/start/import closure každého dotčeného ownera a podporovanou nezávislou deployment změnu. Odlišit dnešní topology od návrhu; pokud oddělené runtime/credentials nejsou dostupné, explicitně označit mezeru.

**Konkrétní výstup:** Konkrétní release/isolation evidence s verzemi a rozdílem current versus proposed; ne slogan o samostatném package.
**Evidence leafu:** řádek `ARCH-01-T07` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### ARCH-01-T08 — Prověřit failure isolation

Určit které operace legitimně čekají na povinného ownera a které mají pokračovat. Catalog-only create nemá bez věcné potřeby záviset na Privacy osobních údajů nebo na celém Pricing; chybějící povinný provider však nelze přejmenovat na optional.

**Konkrétní výstup:** Owner-outage matice s veřejnými výsledky a absencí private fallbacku či globálního neodůvodněného stop.
**Evidence leafu:** řádek `ARCH-01-T08` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### ARCH-01-T09 — Předat hranice do všech ostatních children

Porovnat všech ostatních 24 feature zadání se společnou owner mapou a místními proof cases. Spornou hranu evidovat jednou s ownerem; nevytvářet duplikované nálezy a nevyžadovat dokončení celého ARCH před nezávislým čtením.

**Konkrétní výstup:** Reconciliation map feature→boundary→owner a přesné chybějící lokální acceptance důkazy.
**Evidence leafu:** řádek `ARCH-01-T09` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### ARCH-01-T10 — Navrhnout nejmenší konkrétní rozvázání

U každého skutečně prokázaného překročení navrhnout public contract nebo úpravu lokální orchestrace s dopadem na config, migration, rollout a observability. Nevytvářet nový service/engine jen kvůli diagramu; žádnou změnu nevykonat v Ontos.

**Konkrétní výstup:** Reviewovatelný remediation návrh po jednotlivých ownerech včetně migration/recovery rizik a acceptance.
**Evidence leafu:** řádek `ARCH-01-T10` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

## 5. Tenant volby a hranice rozhodování

- **PROPOSED:** Konkrétní podoba federované tenant obrazovky a její pořadí setup kroků. Owner-local policy, neutrální Core a zákaz cross-owner business transakce jsou ACCEPTED_BY_USER, nikoli volby čekající na schválení.
- **PROPOSED:** Nejmenší veřejný contract delta pro prokázané porušení hranic; dnešní deployment ani izolaci nelze prohlásit za hotové bez evidence.

Tyto konkrétní produktové defaulty a nové workflow nejsou automaticky schválené. Popsat dnešní chování, navržený nejmenší rozdíl, alternativu, doménového ownera, dopad a případný skutečný nerozhodnutý PO rozpor. Neptat se znovu na již schválené repo směrování, owner izolaci nebo samotnou přípravu analýzy. Požadavek na vlastní návrh není oprávnění aktivovat jej v produktu.

**Pevné hranice:** tenant isolation; current identity a skutečné permission; příslušné owner business podmínky a relevantní Privacy blockers; přesný původní intent a pravdivá evidence. Tenant volba nefalšuje classification, neudělá z výpadku allow a nenahradí chybějící provider. Lidské schválení, automatický runtime recheck a doménový stav pojmenovat odděleně.

## 6. Konečná acceptance matice

Každý case má samostatné ID a výchozí stav **NOT_RUN**. Při běhu doplnit skutečnou veřejnou route/entrypoint, actor, tenant/LE scope, účinnou konfiguraci a migrace, product/test SHA, příkaz/run ID a substitution hranice. Úspěch vyžaduje skutečný owner effect či autorizovaný read; negativní case také důkaz absence nepovoleného účinku. Statický nález není PASS a test double není produkční gateway E2E.

### ARCH-01-C01 — Owner outage při Catalog-only cestě

```gherkin
Given Catalog má samostatný platný create kontrakt a Pricing je nedostupný
When proběhne Catalog-only import bez požadovaného cenového efektu
Then Catalog vrátí vlastní pravdivý výsledek; outage nevyrobí neopodstatněný globální zákaz
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### ARCH-01-C02 — Zakázaný cizí SQL přístup

```gherkin
Given consumer potřebuje Privacy fakt a běží s oddělenou DB identitou
When projede se produkční call path a negativní private-access kontrola
Then fakt získá veřejným kontraktem; cizí private tabulka není přístupná a žádný fallback ji nečte
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### ARCH-01-C03 — Jedna obrazovka, dva vlastníci

```gherkin
Given tenant připravuje Pricing a Inventory policy ve společném UI
When jeden owner config přijme a druhý odmítne
Then UI zachová oba skutečné výsledky, nerozšíří práva a nepředstírá globální atomicitu
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### ARCH-01-C04 — Nekompatibilní owner verze

```gherkin
Given consumer podporuje zveřejněnou verzi kontraktu
When owner nabízí nekompatibilní změnu
Then vznikne přesná compatibility překážka bez privátního importu nebo best-effort allow
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### ARCH-01-C05 — Tenant scope při federaci

```gherkin
Given dva tenanti mají odlišné owner policies
When BFF skládá nastavení a výsledek pro jednoho z nich
Then cizí config ani decision se nepoužije a veřejná odpověď neodhalí nepovolená data
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### ARCH-01-C06 — Nezávislý restart po commitu

```gherkin
Given owner potvrdil effect a consumer před uložením odpovědi ztratil spojení
When owner se samostatně restartuje a consumer obnoví původní invocation
Then veřejný receipt/idempotency kontrakt doloží původní výsledek bez druhého zápisu a bez sdílené transakce
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

## 7. Dependencies, handoff a canonical výstupy

**Tvrdé upstream dependencies:** `CTRL-01`.
**Handoff references:** `CORE-01`, `INT-01`, `PRIV-01`, `CTRL-02`.

Kromě výslovných hard dependencies jsou odkazy koordinací, nikoli zákazem nezávislé analýzy. Chybějící handoff blokuje pouze konkrétní tvrzení/case, které jej potřebují; netvořit kruhové blokace celých children.

Core dodá neutrální authority/mode hranice; Privacy, Catalog, Pricing, Inventory a ostatní business children dodají vlastní config a decision kontrakty. CTRL-02 konsoliduje pouze zjištění, nikoli business policy do nové centrální autority.

V adresáři `ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/ARCH-01/` odevzdat:
- `assignment.json`: fixní scope, owner, task/case IDs, budget, authority digest, vstupní fingerprint a repo routing.
- `leaf-results.json`: kompletní výstupy všech 10 leafů, dohledatelná fakta, hypotézy a návrhy.
- `owner-contracts.json`: canonical fact/config/decision owner, veřejné hrany/verze, izolace a failure kontrakty.
- `policy-options.json`: podporované tenant možnosti, doporučený default, alternativy, invarianty a oddělená autorita rozhodnutí.
- `acceptance.json`: všech 6 cases, samostatný execution status a evidence level; nevykonané cases zůstávají NOT_RUN/BLOCKED s konkrétním důvodem.
- `result.json` a nezávislé `review.json`: závěr, pokrytí, nálezy, vazby na existující issues a konečný stav. Čitelný `report.md` může přidat syntézu, nenahrazuje povinná data.

## 8. Bounded RLM, review a ukončení

Řídit se společným PROCESS, jedním run_id, aktuální baseline a jedním canonical ledger writerem. Nejvýše čtyři souběžní agents včetně koordinátora/reviewera; worker nevytváří vlastní neomezený podstrom. Pro leaf jeden primary průchod, jeden nezávislý review a nanejvýš jedno cílené doplnění na konkrétní důkazní mezeru; technický resume pouze nad nezměněným fingerprintem. Po dvou stejných pokusech bez nové evidence skončit s přesnou blokací. Žádné nekonečné retry, automatické requeue nebo vytváření dalších issues kvůli neúplnosti.

Existující testy lze spustit jen v bezpečné izolované dočasné kopii mimo source checkout podle PROCESS. Neměnit produkt, jeho testy ani live konfiguraci; žádné live platby, cloud deployment, destrukce či čtení secrets/.env. Pokud povinný Ontos důkaz vyžaduje nepovolenou změnu, case zůstane pravdivě neprovedený s konkrétním blockerem. Demo-only validace je oddělená `NOT_RUN` / `NO_AGENT_ACCESS`, bez closure gate a bez čekání na follow-up.

**Definition of Done analytického child:** všechny stabilní leaf/case IDs mají výsledek nebo konkrétní blokaci; review vypořádá závažné rozpory; evidence nepřisuzuje nepřístupnému demu neověřená fakta; minimum navržené nápravy má doménového ownera a veřejný kontrakt; žádný write do Ontos. `SEALED` znamená uzavřený analytický balík, nikoli automaticky PASS produktu.


## Cross-audit scope routing — 2026-11-26 (závazné)
Tento issue je jediný vykonavatel níže uvedených převzatých požadavků z #38. Větev `audit/2026-11-privacy-tenant-controls`. Původní #38 IDs jsou traceability/coverage requirements **uvnitř existujících** ARCH-01-T04/T05/T09; ARCH-01-C03/C05; nejsou další runnable work items. Přiřaď každý ID k jednomu existujícímu leaf/case, rozšiř jen chybějící assertion. Jeden společný native průchod/trace pro identické assertion a fingerprint, nikoli dva testy/návrhy. Když se skutečný test nedá vykonat, zapiš NOT_RUN/BLOCKED; žádný fake PASS. #39 vlastní globální graph/cycle/technical dependency audit; #38 pouze své unikátní template/consumer delty. Přečti [cross-audit-routing.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing.json). Závazné i při samostatném issue assignmentu. Žádný product write, PARK/LATER activation ani demo gate.
- **Převzato z [#50](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/ARCH-01.md) / `ARCH-01-T05` (leaf)** — Navrhnout federovaný setup/readback (owner-owned policy, typed status, permissions, revision, retry) bez centrálního policy store; připojit překryv TechsioCZ/ontos-analysis#12/#21 jako handoff.

Scope: Globální mapy ownerů/hran/release vlastní #41/#42; #21 federované nastavení; #33 source-to-send handoff. V #38 pouze odkazy, žádný druhý arch audit.. Výstup: cross-audit coverage map source_id → canonical leaf/case + evidence refs + disposition v result.json; review jen v tomto ownerovi.

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

Canonical owner v této větvi: #21. [Závazný v2 manifest](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing-v2.json). #41/#42 canonical global graph, private imports/SQL, release/version and generic outage evidence. #21 T01–03/T06–08/T10 consume these receipts; execute only federated tenant configuration delta (T04/05/09) and its specific assertions. C01/C02/C04/C06 consume global boundary tests unless unique federated-config assertion; do not launch general architecture scan.

