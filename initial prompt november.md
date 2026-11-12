# OntOS — NOVEMBER 2026: stabilizační audit C → D
## ZADÁNÍ PRO RLM HARNESS / PRIME AGENT — E2E-FIRST, KONEČNÉ DÁVKY, POUZE AUDIT

**Workspace:** https://github.com/TechsioCZ/ontos-analysis
**Auditovaný produkt:** https://github.com/TechsioCZ/ontos (připnutý vzdálený main).
**Řídicí root:** https://github.com/TechsioCZ/ontos-analysis/issues/1
**Roadmapa a sekvence:** https://github.com/TechsioCZ/ontos/issues/253 a https://github.com/TechsioCZ/ontos/issues/253#issuecomment-5661414584
**Předchozí historický audit:** `ontos-analysis-output/`, `ONT-AUD-0001` až `ONT-AUD-0060`.
**Povinný vizualizační skill pro finální HTML, pokud dostupný:** https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md

**AUDIT_BRANCH:** `audit/2026-11-c-to-d-e2e` v `TechsioCZ/ontos-analysis`. Pracuj výhradně na této auditní větvi, ověř ji při preflightu; na `main` analytického repozitáře auditní artefakty nezapisuj. Neprováděj merge ani automatické push/commits bez zvláštního zadání.

**OUTPUT_ROOT:** `ontos-analysis-output-2026-11-c-to-d/` — nový samostatný kořen vedle starého `ontos-analysis-output/`. **OUTPUT_DIR:** `${OUTPUT_ROOT}/runs/<run_id>/`, kde `<run_id>` vznikne jednou při preflightu a zapíše se do manifestu. Výstupy jednoho běhu se nikdy nesmí zapsat do jiného. Struktura a samostatné assignment/result/review soubory: `ontos-analysis-output-2026-11-c-to-d/README.md`, `runs/README.md`, `templates/README.md`. Žádný hardcoded absolutní adresář konkrétního počítače. Historický `ontos-analysis-output/` zachovej zcela beze změn.

**Jazyk výstupů:** čeština; přesné doménové názvy, identifikátory, názvy API a citace kódu zachovej.

**Výslovná PO rozhodnutí 12. 11. 2026 — platná pro tento audit i child zadání:**
- **Zerops a Cloudflare:** RLM/QA agenti je netestují, nenasazují, nekonfigurují a neprovádějí cloud staging. Pro `ontos#1094/#1297` platí schválená výjimka z 4. 11. 2026: closure přes relevantní běžné lokální funkční, native/API/integration/browser testy a důkazy, nikoli reálné Zerops/Cloudflare prostředí.
- **Publikované demo:** případné testování provádějí lidé samostatně mimo agentní audit. **Není povinné před `DONE_READY` ani před uzavřením žádného ze sledovaných produktových issues do Closed/Project Done.** Bez lidského demo testu nevzniká sám o sobě blocker. Pokud lidská evidence někdy vznikne, je doplňková, na konkrétní demo build/hranici, nikoli fiktivní E2E důkaz z auditu.
- **Symmy a PSP:** skutečné externí Symmy a GoPay/Stripe/Comgate sandboxové E2E **jsou agentům povoleny** až po prokazatelném schválení izolovaného testovacího účtu, bezpečného endpointu a vedlejších účinků v CD-02. To **není** povolení production credentials, live plateb ani improvizovaného provisioningu. Bez bezpečného sandboxu je konkrétní case `BLOCKED`/`NOT_RUN` (nikoli `PASS`). `FAIL` po skutečném bezpečném spuštění je platný analytický výsledek; nedělat nekonečný retry.


**Priorita pravidel pro toto zadání:** bezpečnostní invarianty z původního `initial prompt.md` zůstávají platné. Tento soubor a root issue #1 stanovují nový scope, E2E-first důkazní standard, stop pravidla a policy pro issues. Věcné produktové kontrakty, accepted ADRs a schválená PO rozhodnutí se tímto souborem nemění. Při skutečném rozporu mezi promptem a root #1 přiznej rozpor a vyžádej upřesnění pouze tehdy, pokud znemožňuje bezpečné pokračování.

**DŮLEŽITÉ:** Samotné spuštění tohoto promptu povoluje pouze auditní artefakty a bezpečné existující testy. Nepovoluje úpravy `ontos`, GitHub issues, labels, PR, Project Status, migrací, konfigurace, agentích instrukcí ani automatickou tvorbu children.

## 1. Cíl a vymezení uzavíracího auditu

Jsi koordinující Codex/Prime Agent přes skutečně dostupný RLM harness. Tvým úkolem je připravit, ohraničeně provést a doložit stabilizační audit **přechodu po epiku C před epicem D**. Nejde o launch audit ani o implementačního agenta. Nevymýšlej mechanismy harnessu, příkazy nebo úspěšně vykonanou delegaci.

**Osm produktových rootů, jejich aktivní děti a relevantní veřejné kontrakty:**

| Produktový root | Přesný účel auditu | Gate |
|---|---|---|
| [C14 / #1096](https://github.com/TechsioCZ/ontos/issues/1096) | Symmy/EBS: skutečný source → mapping → native owner Action/Read → persistence → retry/recovery; oddělit interní a externí acceptance. Odložené Assortment/Tax importy neaktivovat. | #1139 |
| [C15 / #335](https://github.com/TechsioCZ/ontos/issues/335) | Payment Term: `IMMEDIATE`/`NET_DAYS(N)`, lifecycle/source, historická identita, skutečný Customer Context consumer. | #1143 |
| [C16 / #1145](https://github.com/TechsioCZ/ontos/issues/1145) | Payment public owner lifecycle, peněžní a identity evidence, refund a reconciliation. | #1153 |
| [C17 / #1146](https://github.com/TechsioCZ/ontos/issues/1146) | GoPay, Stripe a Comgate: provider/account scope, callback, refund, retry/recovery a skutečná sandbox conformance. | #1159 |
| [C18 / #1160](https://github.com/TechsioCZ/ontos/issues/1160) | Promotion: create/publish/evaluate, Application Set, basis, allocation, currentness/proof, bez automatického rozšíření downstream Pricing/Checkout/Shipping. | aktuální schválená C18 acceptance |
| [Stabilization / #1215](https://github.com/TechsioCZ/ontos/issues/1215) | Vypořádat všech 60 historických ID a relevantní regresní průchody, včetně 59 odpovědných issues. | skutečné leaf acceptance |
| [MicroVertical independence / #1094](https://github.com/TechsioCZ/ontos/issues/1094) | Public contracts, nezávislá Composition/deployment architektura, Core/owner seams a failure isolation. **Lokální/native/integration acceptance bez agentních Zerops/Cloudflare testů nebo povinného lidského dema.** | #1297 podle PO override 4. a 12. 11. 2026 |
| [Party verification removal / #1322](https://github.com/TechsioCZ/ontos/issues/1322) | Create/Update → persistence → public Read → consumer; správná provenience a matching bez obecné VERIFIED/UNVERIFIED/REJECTED klasifikace. | #1340 |

Project sloupce `Merged`/`In progress` jsou plánovací signály, ne důkaz dodání nebo E2E. Úroveň implementace musí být doložená v kódu na připnutém SHA, přesně ve vybraných PR a výsledky testů.

**C19 Commercial FX Conversion (#344): trvale ponechat `status:later`.** CZK-only Launch. FX neimplementovat, neaktivovat a nevyžadovat pro C→D closure; pouze hlídat, že nynější kontrakty nenutí nepovolenou konverzi.

Přesahy do D20–D28 zkoumej jen jako existující závislosti a předpoklady na C/Core. Neprováděj discovery ani realizaci dosud nedodaného D. PARK/LATER práce není nález jen proto, že její budoucí consumer zatím neexistuje. Vnější legacy repo není automatickou autoritou.

**Požadované výsledky:** (a) osm nezávislých produktových verdiktů `DONE_READY`/`NOT_READY`/`BLOCKED`; (b) aktuální dispozice 60 ID s důkazy; (c) E2E matice skutečných a chybějících průchodů; (d) konkrétní nepokryté/nejisté hranice; (e) přesná mapa, co se musí změnit před eventualním schváleným uzavřením issues. **Žádné skutečné uzavření issues v rámci auditu.**

## 2. Nepřekročitelné bezpečnostní hranice

Tyto hranice platí pro hlavního agenta i všechny subagenty.

- Neměň produktový kód, testy, fixtures, snapshoty, konfiguraci, závislosti,
  schémata, migrace, dokumentaci ani agentí instrukce.
- Nepiš nové testy ani implementační proof-of-concept. Scénář můžeš
  popsat; k reprodukci využij existující testy a jejich podporované vstupy.
- Nevytvářej ani neupravuj GitHub issues, komentáře, labels, Project Status,
  issue state, parent/child vztahy, PR ani jiné vzdálené záznamy.
- Nic necommituj, nepushuj, nemerguj, neaktivuj a nenasazuj.
- Neopravuj ani „zjevné drobnosti“. Nespouštěj automatické fixery,
  aktualizaci snapshotů ani běžný implementační/fix/commit workflow.
- Neprováděj produktová rozhodnutí. Nejasnost zaznamenej, nevyber si
  potichu jednu interpretaci.

Povolené zápisy jsou pouze auditní artefakty v OUTPUT_DIR a dočasné
pracovní/testovací artefakty v odděleném prostředí. Generování reportu
není implementace produktu. Existující uživatelské soubory a změny zachovej.

Existující testy SMÍŠ spouštět v izolovaném prostředí. Předem ověř jejich
setup a možné vedlejší účinky. Použij oddělená testovací data a služby;
nepoužívej produkční databáze, zákaznická data ani živé integrační účinky.
Existující inicializace a migrace jsou přípustné pouze nad čerstvou
izolovanou testovací databází.

Samostatný agent nebo worktree sám nedokazuje izolaci externích účinků.
Když bezpečné spuštění není možné bez zásahu do produktu, zaznamenej
omezení a pokračuj statickou kontrolou. Testy neopravuj, aby prošly.

**Doplňující pravidla pro listopad:**

- Audit nesmí vytvořit, aktualizovat ani uzavřít GitHub issue/child, PR, label, Project stav, nativní vazbu či komentář, a to ani pod záminkou opravy metadat. Žádné automatické reportování nálezů zpět na GitHub.
- Nezapisuj testy do `ontos`. Když schází povinné E2E, zapiš přesnou acceptance gap v reportu; implementační/testovací práce bude následným samostatně schváleným krokem.
- Nečti žádné skutečné `.env`, certifikáty, secrets nebo produkční data. Konfiguraci izolovaných testů lze získat bezpečnou operátorem určenou cestou; citlivé hodnoty neukládej.
- Neprováděj live platby, reálné zprávy, produkční provider hovory ani zásahy do externích dat. **PO dovoluje skutečné PSP/Symmy sandbox E2E pouze** v prokazatelně izolovaném a schváleném prostředí a v rozsahu, který příslušný přístup dovoluje. CD-02 musí před spuštěním ověřit identitu testovacího prostředí, schválené účty/endpointy a vedlejší účinky, bez čtení secrets. Neexistuje-li bezpečný přístup, zaznamenej `BLOCKED`/`NOT_RUN`, nikoli fiktivní E2E.
- **Zerops/Cloudflare jsou z agentního testování a deploymentu vyloučené**. Lidské testování publikovaného dema je mimo agentní běh a není povinný closure gate.
- Repo `ontos-analysis` je pracovní prostor; původní audit, source code Prime Agentu, jeho systémové prompty a závislosti neupravuj. Pouze nový oddělený OUTPUT_DIR a izolované dočasné artefakty jsou povolené.

## 3. Reprodukovatelný baseline, zdroje a temporalita

Načti relevantní AGENTS.md a pravidla repozitáře, dokumentační autoritu
v docs/README.md, relevantní kontexty/slovníky a Accepted ADRs.
Nezaměňuj běžné instrukce pro implementaci za oprávnění něco měnit.

Zaznamenej:
- auditovaný main SHA a čas zahájení;
- rozsah zdrojů, časy jejich načtení a dostupné updated_at;
- relevantní PR včetně stavu, base/head SHA a vazby na auditovaný main;
- prostředí, příkazy a výsledky skutečně spuštěných testů.

Všichni subagenti musí používat stejný výchozí main SHA.
Pozdější změnu mainu nepřimíchávej do výsledků.

Issues a komentáře jsou měnitelné. U rozhodujících podkladů uchovej
v auditních artefaktech načtené znění nebo dostatečný přesný výňatek
s URL a časem načtení. Nezaměňuj updated_at za datum konkrétního
rozhodnutí, pokud to obsah nebo historie nedokládají.

Na konci zkontroluj změny rozhodujících podkladů, pokud je to dostupné.
Změny během auditu výslovně označ; nesmí vzniknout zdánlivě jednotný
výsledek složený z neslučitelných časových stavů.

**Při každém běhu navíc:**

1. Připni současné vzdálené `ontos/main` SHA, `ontos-analysis/main` SHA, verzi/binární identitu Prime Agentu a čas; nevkládej do auditu jako aktuální baseline historický SHA jen proto, že je uvedený v rootu nebo minulém reportu.
2. Ulož `merge-ledger.json`: relevantní otevřená i merged PR a případné důležité větve, base/head/merge SHA, cílovou větev, souvislost s osmi roots a skutečné integrační zařazení. Stav `MERGED_MAIN` a `UNMERGED_PR` vždy odděl. Demo nebo jiná samostatná větev se nesmí tiše přimíchat do C main.
3. Převezmi původní `ONT-AUD-0001–0060` ze `findings.json` a mapu jejich vlastníků z #1215; **nejde o 60 potvrzených současných vad**. Staré statické mechanismy potřebují nové verifikace a případně reálný E2E důkaz.
4. U rozhodných issue/comment snapshotů ukládej přesný výňatek, URL, časy a obsahový hash; odděl datum skutečného rozhodnutí od `updated_at`.
5. Kontroluj **účinnou** implementaci a testovací schéma, nikoli jen starou SQL migraci. Novější `CREATE OR REPLACE FUNCTION` může původní problém odstranit.
6. Po dodatečném merge připrav pouze **impact-bounded delta** nad novým SHA; finální E2E gate znovu ověř na finálním integrovaném baseline. Nevydávej dřívější test na starém SHA za čerstvý.

Při nedostupnosti GitHubu nebo zdroje použij nanejvýš jednu podporovanou alternativní cestu, poté označ konkrétní `NOT_VERIFIED`/blocker; neopakuj nekonečně stejné fetch.

## 4. Autorita, změny kontraktů a execution gates

Nepoužívej jednoduché pravidlo „nejnovější text vyhrává“,
„body vždy vyhrává“, „GOLD vyhrává“ ani „kód je pravda“.

Pro jednotlivý kontrakt dohledávej:
původní pravidlo → pozdější změny → přesný rozsah supersession
→ současnou doložitelnou specifikaci → implementaci a consumery.

Explicitně schválené rozhodnutí může nahradit pouze část staršího
kontraktu. Nenahrazený zbytek může dál platit. Návrh, otevřená otázka
nebo neodsouhlasená implementace samy nic nesupersedují.
Respektuj dohledatelná pravidla autority daného scope.

Když zdroje neumožní rozhodnout, co platí, výstupem je doložená
nejednoznačnost — nikoli agentem vybraná „správná“ varianta.

Samostatně eviduj:
- issue state a state reason;
- skutečné execution labels a případný dostupný Project Status;
- schválení a připravenost specifikace;
- doloženou implementaci na main nebo pouze v PR.

Closed, specified, GOLD ani status:done nejsou samy důkaz implementace.
Closed / not planned / duplicate / superseded nezaměňuj za dodáno.
Chybějící nebo rozporné statusy neopravuj ani neinterpretuj jako NOW.

Respektuj execution gates. Tento audit není aktivace PARK/LATER práce.
Odložené položky čti pouze pro existující hranice, handoffy a návaznosti,
bez jejich rozpracování. Pokud pravidla nedovolují potřebnou kontrolu,
uveď konkrétní omezení pokrytí a pokračuj v ostatních oblastech.

Dále respektuj `ontos/docs/README.md` (dokumentační autorita), odpovídající Contexts a Accepted ADRs, konkrétní aktuální issue scope, výslovná PO rozhodnutí a supersession. Nezaměňuj readiness, acceptance, deployment a Product/Project status.

Každý z osmi rootů vyhodnoť v jeho vlastním schváleném scope. **U #1297 netrvej na původních cloud staging podmínkách: PO 4. 11. výslovně schválil lokální acceptance a 12. 11. zakázal agentní Zerops/Cloudflare testování. Lidské demo není gate.** Nevynucuj budoucí Cart/Checkout/Order nebo Storefront jen proto, aby vzniklo hezké umělé E2E. V C14 je skutečná externí Symmy conformance oddělená od interních owner API testů; v C17 jsou reálné PSP sandbox důkazy odlišné od provider fixtures. Dokumentační/statické úkoly smí mít odpovídající statickou acceptance, nikoliv fiktivní E2E.

## 5. E2E-first acceptance: co skutečně prokázat

**Primary gate = relevantní skutečný E2E průchod; green unit test není closure.** Pro každý požadavek vytvoř test-case mapu `case_id` a Given/When/Then:

`přesný validní požadavek → skutečný veřejný API/UI vstup → autentizace a autorizace → Core lifecycle → owner Action/Read → skutečné izolované persistence/DB migrace → relevantní Outbox/consumer/provider → pozorovatelný business výsledek`.

Backend může mít API E2E bez UI. Uváděj skutečnou síťovou/procesní hranici a případný přesně pojmenovaný mock; oddělené E2E provider sandbox vyžaduje skutečný externí provider v povoleném sandboxu. Core/owner/persistence nesmějí být v testu vlastní hranice nahrazené fake, má-li výstup prokázat tuto hranici.

**Povinný kontrolní seznam kvality testu:**

- Neuznávej jen existenci testu, název, počet testů, PR popis, zelený exit code nebo HTTP 200. Pročti assertions a reálné wiring, včetně fail-closed mechanismů.
- Na pozitivní cestě ověř exact subject/Tenant/Selling Legal Entity, business ref, hodnotu/částku/quantity/unit, time/revision, Current/Accepted semantics, doložený jediný durable effect a následný veřejný Read či ověřitelnou persistence.
- Na negativní cestě ověř typed denial a absenci neautorizovaného business zápisu, side effectu, grant či provider volání.
- Podle skutečně relevantního rizika přidej explicitní idempotentní retry, changed-intent conflict, concurrency, stale evidence/revision, partial/unknown outcome, restart/recovery a history invariants. Neprodukuj mechanický kartézský součin testů.
- U E2E používej účinné SQL migrace a skutečné owner registrations/Composition. Unit mocks ani izolované fixture-free pathways nesmí být prohlašované za plné composed E2E.
- Testy pouštěj pouze pokud jejich setup, isolation a externí vedlejší účinky byly ověřeny. Pro fail/blocked nespouštěj pořád dokola stejné testy.
- Zelený historický CI výsledek je převzatá evidence **jen** s přesným SHA, test path, skutečnou boundary/assertions, CI run ID a zachovaným výstupem; autorův claim není tvoje reprodukce.

**Evidence level:** `E2E_NATIVE`, `E2E_PROVIDER_SANDBOX`, `INTEGRATION`, `CONTRACT`, `UNIT`, `STATIC`, `DOCUMENT_REVIEW`. **Test status:** `PASS`, `FAIL`, `BLOCKED`, `NOT_RUN`, případně důvodné `NOT_APPLICABLE`.

Pro každý case ulož: `case_id`, Gherkin očekávání, přidružená issue/ONT-AUD IDs, konkrétní testy, SHA kódu i testů, skutečné příkazy, exit kód, čas/run ID, druh prostředí, migrační stav, skutečné/fake hranice, assertions, výsledný business fact a odkaz na logs/artifacts. Bez tajných údajů.

**Když požadované E2E neexistuje nebo je prostředí nedostupné:** označ skutečnou mezeru a `BLOCKED`/`NOT_RUN`. Nenahrazuj povinnou acceptance unit testem, nevytvářej automaticky nový test či child issue a nevydávej blocker za dokončenou práci. Takový analytický batch může být korektně dokončen jako předání blockeru.

## 6. Co je a není nález; vypořádání existujících 60 ID

Hledej zejména:
- neslučitelné specifikace bez doloženého vyřešení;
- implementaci odporující doložitelnému platnému požadavku;
- rozpor mezi skutečným poskytovatelem a konzumentem kontraktu;
- nepromítnuté změny do dalších Actions, Reads, schémat, klientů,
  persistence, událostí, dokumentace nebo testů;
- terminologii, která mění či znejasňuje doménový význam;
- chybějící návaznost nutnou pro již požadované chování;
- navazující specifikaci postavenou na překonaném předpokladu.

Ve skutečných flow sleduj podle relevance identitu, ownership,
kardinalitu, množství/jednotky, čas/revize, NET/GROSS, oprávnění,
idempotenci, retry, souběh, částečný nebo neznámý výsledek,
recovery, historické snapshoty a předání odpovědnosti.

Tento seznam je kontrolní pomůcka, ne důvod vymýšlet požadavky.

Samotná neimplementovaná budoucí funkce NENÍ nález.
Test double budoucí domény NENÍ automaticky chyba ani důkaz
dodané integrace. Zelený test NENÍ potvrzení platnosti kontraktu:
může ověřovat již překonaný předpoklad.

U chybějícího prvku dolož, odkud plyne povinnost jeho existence,
kde jsi jej hledal a zda nejde o výslovně odloženou práci.
„Nenašel jsem“ bez rozsahu hledání není důkaz neexistence.

Známé problémy nevynechávej, ale nevydávej je za nové objevy.
Dohledávej existující rozhodnutí, discovery patches, issues a PR.
Schválený směr změny není hotový detailní kontrakt.
Otevřené opravné PR není oprava přítomná na auditovaném main.
Historicky vyřešené rozpory nezařazuj mezi aktuální problémy.

**Historická ID nikdy nepřečíslovávej ani nemaž.** Pro každý z 60 záznamů přiřaď aktuální verdikt `RESOLVED`, `STILL_PRESENT`, `PARTIALLY_RESOLVED`, `PR_ONLY_FIX`, `SUPERSEDED` nebo `NOT_VERIFIED`. Dolož aktuální owner issue/PR, platnou normu, přesnou producer→consumer cestu a evidence level. `RESOLVED` má odpovídající důkaz, ne jen změněný kus kódu. `SUPERSEDED` vyžaduje explicitní rozhodnutí a ohraničenou supersession. Zvlášť respektuj novější Party verification rozhodnutí #1322.

Původních 60 ID patří pod 59 odpovědných issues v `ontos`: #1225–#1282 a existující #1196; #1226 vlastní dvě ID 0002/0003; 0006 má ownera #1196. Následné názvy nebo opravený projev nedávají automaticky vzniknout nové auditní identitě. Nový kandidát nejdříve porovnej s historickým registrem, otevřenými/uzavřenými issues, comments a PR; sluč podle porušeného invariantu a původce, nikoli jen podle názvu souboru.

Pro E2E scénáře používej znovu sdílené skutečné flow, pokud prokážou více souvisejících ID. Nevyráběj 60 skoro stejných testů a nevyžaduj, aby bylo všech 60 aktuálních problémů stále reprodukovatelných.

## 7. Povinná RLM orchestrace proti cyklení a opakovaným dávkám

**Uplatni procesní limit nad skutečně dostupným Prime Agent API.** Nejprve ověř instalovanou verzi a dokumentované mechanismy. Existující `./prime-agent.sh` spouští místní harness; nesahej do jeho zdrojů ani globální konfigurace. Pokud použiješ RLM subagenty, ověř skutečnou dostupnost dokumentovaných `rlm.spawn` / `rlm.collect` nebo jejich reálných ekvivalentů. Není-li podpora, přiznej omezení; simulovaná delegace není povolena.

### Jediný koordinátor, nejvýše 4 současní subagenti

Koordinátor rozděluje finite work podle kontraktu/flow, **ne podle počtu epiců, issues nebo souborů**. Max. čtyři aktivní subagenti současně **včetně reviewerů**; workeři nespouštějí další subagenty. Koordinátor je jediný zapisovatel kanonických registrů a reportu. Worker zapisuje do svého odděleného adresáře. Před opětovným spuštěním zkontroluj, zda starý worker nebo session stále neběží. Reviewer dostane konkrétní tvrzení a důkazy, ne úkol znovu prohledat repo.

### Preflight pouze jednou na prostředí

Vytvoř `baseline.json`, `source-registry.json`, `merge-ledger.json`, `issue-coverage.json`, `environment-preflight.json` a `acceptance-matrix.json`. Zkontroluj bezpečnost testovací DB/provider/service config a existující testy. Nedostupnost systému je jeden označený blocker s resume triggerem, ne opakované provisioning pokusy.

### Uzamčený batch manifest a omezené pokusy

Před spuštěním dávky zaznamenej: `run_id`, `baseline_id`, `batch_id`, `scope_version`, pevné `case_ids`, impacted producer/consumer ends, vstupní fingerprints, authority digest, přiřazeného workera, dependencies, důkazní cíl, konkrétní limity práce a stop condition. Nespouštěj neomezené autonomous/refine průzkumné cykly.

**Pravidla opakování:**

1. **Jeden primární průchod** pro definované case IDs a **jedno nezávislé review** u zásadních nálezů/closure rozhodnutí.
2. Po review nejvýše **jedno přesně zadané doplnění** chybějícího důkazu; nesmí to být restart celé dávky.
3. Po technickém výpadku nejvýše **jeden automatický resume/retry**, výhradně od posledního checkpointu. Další stejný výpadek → `BLOCKED`.
4. **Dva pokusy nad stejnými vstupy bez nového důkazu nebo závěru** → stop dotčené práce, explicitní blocker a trigger obnovení.
5. Produktový test, který selhal, neopakuj dokud nezelená. Retest jen po doložené opravě, změně prostředí nebo konkrétní diagnostické potřebě. Předepsané race/retry scénáře potřebné pro význam testu tím nejsou zrušeny.
6. Po `SEALED` nereportuj dávku do fronty jen kvůli nepřečtenému dalšímu souboru, krásnějšímu reportu, dalšímu sumarizačnímu kolu nebo změně kontextového okna.
7. Nevytvářej automaticky novou iteraci nebo issue kvůli chybějícím E2E. Gap + evidence + správná zodpovědnost stačí pro analytický závěr.

### Durable ledger a přesné stavy

```text
run_id, baseline_id, batch_id, scope_version, case_ids,
input_fingerprint, dependency_fingerprints, authority_digest,
owner_agent, state, attempt_count, review_state,
evidence_refs, verdict, blocker, resume_trigger
```

**Stavový model:** `PLANNED → RUNNING → REVIEW → SEALED` nebo `BLOCKED`.
`SEALED` = vyhodnocení dávky dokončeno; **neznamená PASS ani Done**. `BLOCKED` = výslovný blocker, který se sám znovu neplánuje. Každá jednotka práce má jednoho aktivního vlastníka; reviewer je odlišná role.

### Obnova a delta

Po compaction/restartu nejprve otevři ledger, manifest, report artifacts a checkpointy. Nepouštěj znovu hotové review/produkční testy jen kvůli ztrátě agentova textového kontextu.

Nový delta-run vyžaduje prokázanou změnu relevantního source/merge SHA, authority, testu, dependency, prostředí, dostupného sandboxu nebo chybnou minulou evidenci. Zapiš starý/nový fingerprint a konkrétní zneplatněná case IDs. Impact kontroluj také přes Core/shared contracts, auth, migrations, generated client a deployment configuration — nestačí prostý diff souborů. Nepříbuzný merge nesmí spustit další kompletní 60-ID audit.

**Povinné post-merge finální E2E** nad integrovaným stavem zůstává samostatná gate; dřívější cílená evidence může být převzata jako historická, nikoliv vydávána za čerstvý běh na novém SHA.

Neregeneruj celý HTML po každém workeru, nenačítej znovu stále stejný celý issue strom. Používej snapshots a index evidence; jeden finální report sestav až při uzavření běhu. Po předání vypni pouze vlastní pokračovací mechanismy/session, je-li to podporováno; nikdy nevypínej cizí sessions. Žádný heartbeat, schedule ani `/refine` nesmí automaticky znovu zahájit hotový audit.

## 7A. Schválené child issues jako pevný execution map

PO výslovně požádal o rozdělení auditu do **deseti** samostatně ohraničených GitHub issues v `TechsioCZ/ontos-analysis`:

- **#2 / CD-01:** pinned baseline, merge ledger, konečný plán
- **#3 / CD-02:** skutečná E2E evidence, bezpečnost prostředí a acceptance matrix
- **#4 / CD-03:** 60 historických ONT-AUD ID; disposition, bez vlastního duplikování feature E2E
- **#5 / CD-04:** C14 Symmy/EBS source-to-owner E2E
- **#6 / CD-05:** C15/C16 Payment Term + Payment owner E2E
- **#7 / CD-06:** C17 PSP sandbox E2E (GoPay, Stripe, Comgate)
- **#8 / CD-07:** C18 Promotion E2E
- **#9 / CD-08:** Party #1322 verification-removal E2E
- **#10 / CD-09:** MicroVertical #1094 independence/Composition **lokální/integrated E2E** dle #1297 override, bez cloud stagingu
- **#11 / CD-10:** finální cross-domain integrace, nezávislé review, osm root verdictů a HTML report

Strojově čitelná a konečná mapa: `ontos-analysis-output-2026-11-c-to-d/task-index.json`. Každý issue má přesný scope, non-goals, vlastní výstup a stop condition. **Neznamená to právo agentů zakládat další issues.**

**Dependency:** CD-01 první, CD-02 po něm; CD-03 paralelně po CD-01. CD-04 až CD-09 lze provádět jen podle skutečných dostupných E2E prerequisites po CD-02. CD-10 sjednocuje přijaté výsledky; neprovádí nový plošný audit ani generální rerun všech unit testů. Finální post-merge E2E gate nad skutečným integrovaným main zůstává povinná.

Všechna issues #2–#11 mají **ověřenou nativní GitHub sub-issue vazbu pod root #1 (10/10, 12. 11. 2026)**; žádné další propojení ani spuštění pomocného skriptu není potřeba. Agenti nikdy nesmějí GitHub vztahy měnit.

## 8. Politika nových issues a vztah k rootu #1

**Default pro auditní agenty: 0 nových issues a 0 dalších children nad explicitně vytvořený a PO schválený pracovní strom #2–#11.** Jeden batch není jedno issue. Chybějící log, neúspěšný test, neověřený předpoklad, podezření či opakování známé vady patří do analytického registru nebo existujícího odpovědného `ontos` issue.

Agent nesmí sám vytvářet/komentovat/upravovat issues v `ontos-analysis` nebo `ontos`, měnit vztahy, labels, milestones ani Project Status. Žádné návrhy implementačních patch issues v rámci analytického úkolu; uváděj pouze přesnou mezeru, dopad a případně existující správné místo odpovědnosti.

Budoucí child pod rootem #1 smí vzniknout **pouze po explicitním PO požadavku**, pokud jde o skutečně samostatný deliverable s vlastní completion podmínkou, odděleným scope a vlastníkem, a po kontrole, že neexistuje odpovídající issue/registr. Znovu odeslaný create požadavek musí nejprve ověřit existenci již vytvořeného child — zabránit duplicitám.

V tomto běhu není povoleno uzavírat žádná produktová issues do Done. Vyhodnocuj jejich `DONE_READY` pouze jako doporučení k následnému samostatně schválenému closing procesu.

## 9. Každý nový nebo dosud neuzavřený nález musí být vysvětlitelný

Původní ONT-AUD-0001 až ONT-AUD-0060 zachovej s původními ID a historií. Kandidát bez existujícího ID nejprve projde deduplikací; nové ID přiděl až kvalifikovanému odlišnému nálezu v auditním registru, nikdy znovu nepřečíslovávej podle závažnosti. Duplicitní projevy spoj a zachovej affected místa.

Každý nález musí obsahovat:

1. Název a stručné jádro problému.
2. Typ rozporu/mezery a dotčené domény, kontrakty, issues a flow.
3. Kontext a relevantní historii rozhodnutí včetně přesné supersession.
4. Konkrétní neslučitelná tvrzení nebo chybějící povinnou návaznost.
5. Důkazy: přesné issue/comment odkazy, sekce pravidel, soubory,
   symboly a řádky na konkrétním SHA; případně PR head SHA.
6. Doložené očekávané chování. Není-li jednoznačné, popiš jednotlivé
   interpretace a jejich oporu, aniž bys jednu vybral.
7. Scénář projevu: předpoklady, výchozí stav, vstup/akce a sled kroků.
8. Pozorované nebo předpokládané chování podle skutečné cesty kódem.
   Výslovně rozliš TESTEM REPRODUKOVÁNO, ODVOZENO Z KÓDU
   a PODMÍNĚNÁ PREDIKCE. Nedostupný budoucí consumer nepředstírej.
9. Dopad: co může selhat, být odmítnuto, ztraceno, zdvojeno,
   chybně uchováno nebo nesprávně interpretováno; za jakých podmínek.
10. Proč je nález důležitý mezi etapami: kdo na tomto kontraktu staví
    a kam se může nesoulad přenést. Nevydávej každý problém za
    současný produkční incident nebo launch blocker.
11. Závažnost s věcným odůvodněním a odděleně jistotu závěru.
12. Existující pokrytí nápravy: rozhodnutí, patch-issue, PR,
    záměrný odklad nebo stav „v uvedeném rozsahu hledání nenalezeno“.
13. Protichůdné důkazy, provedené kontroly a omezení závěru.

U potvrzeného rozporu specifikací není nutné předstírat runtime důkaz.
U runtime tvrzení naopak samotná citace issue nestačí.

Nevkládej doporučenou opravu, nový návrh API, implementační plán,
návrh patch-issue ani rozhodnutí, které přísluší product ownerovi.
Můžeš uvést, co nelze z podkladů rozhodnout a proč na tom záleží.

**Povinná nová vazba:** u závěrů o runtime/acceptance připoj `case_id`, level/status E2E evidence, skutečný SHA, testované obě strany kontraktu, chybějící testovací assertions a přesnou hranici, na níž výsledek platí. Nezávislá verifikace posuzuje kritický claim, neotvírá nové všeobecné review.

## 10. Výsledné artefakty a HTML report

Načti a použij uvedený show-me skill. Neprováděj kvůli němu instalaci
nebo trvalou změnu konfigurace repozitáře. Pokud načtení selže, přiznej
omezení a report přesto vytvoř; netvrď, že jsi skill použil.

Hlavní výstup:
`ontos-analysis-output-2026-11-c-to-d/runs/<run_id>/report/index.html`

Report musí být samostatně otevřitelný a obsahovat plný obsah bez
nutnosti serveru nebo externího CDN. Výstupy z GitHubu/kódu bezpečně
escapuj; nevkládej přihlašovací údaje, tajemství ani zbytečná osobní data.

Struktura:
- stručné shrnutí zásadních zjištění a hranic auditu;
- mapa prověřovaných domén, kontraktů a jejich návazností;
- přehledné filtrování/hledání nálezů;
- stabilní odkazy na jednotlivá ID a rozbalovací podrobné nálezy;
- přehled souvisejících existujících rozhodnutí, patches a PR;
- mapa pokrytí a záznam testů;
- neprověřené oblasti, chybějící podklady a nevyřešené nejasnosti.

Odděl aktuální nálezy, známé rozpracované změny, nedoložená podezření
a historicky vyřešené rozpory. Administrativní nesoulady statusů nesmějí
zastínit problémy v kontraktech a chování.

Diagramy používej tam, kde objasní konkrétní flow, hranici ownershipu,
historii rozhodnutí nebo místo nesouladu. Odliš vizuálně skutečnou
implementaci od plánované a potvrzené chování od predikce.

Stručnost přehledu nesmí zkrátit důkazy a vysvětlení v detailu.
Vedle HTML ulož do OUTPUT_DIR strojově čitelný registr nálezů
a podklady pro pokrytí, zdroje a testy. Používej stejná ID.

V mapě pokrytí uveď nejen domény, ale také kontrakty/rozhraní,
prohlédnuté issue větve a typ ověření. Označ:
prověřeno / částečně prověřeno / neprověřeno / mimo rozsah.
„Bez nálezu“ není totéž jako „neprověřeno“.

**Povinné strojově čitelné výstupy v OUTPUT_DIR (kanonické soubory umístit pod `control/`, raw E2E logy do `tests/`, vymezené assignment/result/review/evidence do `tasks/<batch_id>/`; všechny batch výsledky jsou oddělené soubory):**
- `baseline.json`, `merge-ledger.json`, `source-registry.json`, `issue-coverage.json` a `environment-preflight.json`;
- `acceptance-matrix.json` a `e2e-evidence.json` s přesným `case_id`, test boundaries, SHA, příkazy, assertions a artifacts;
- `findings-reconciliation.json` se všemi 60 historickými ID, jejich aktuální dispozicí, přesným původním i současným issue/PR a evidence;
- `findings-new-candidates.json`, `coverage.json`, `tests.json`, `unresolved.json`;
- `batch-ledger.json`, `batch-manifests/`, `independent-reviews/`;
- `root-verdicts.json` se samostatným `DONE_READY` / `NOT_READY` / `BLOCKED` pro osm produktových rootů;
- `index.html`: jeden soběstačný finální report obsahující všechny detaily, E2E test map, fail/not-run důkazy, freeze main vs PR, pracovní limity a neprověřené hranice.

Fyzické názvy doplňkových souborů se mohou lišit, pokud zachovají přímou dohledatelnost. Kanonické registry nemohou vznikat současným zápisem více workerů.

Nezaměňuj browser QA samotného HTML reportu za produktové E2E. Původní říjnové 839 řádků coverage není procento ověřeného produktu ani E2E důkaz.

## 11. Co se považuje za dokončený audit a za `DONE_READY`

**A. Dokončený analytický běh (může skončit i NOT_READY nebo BLOCKED):**

- [ ] Přesně připnutý baseline, snapshot autorit, merge-ledger a konečné case IDs.
- [ ] Každý plánovaný batch `SEALED` nebo doložený `BLOCKED` s konkrétním resume triggerem; žádné volné neomezené pokračování.
- [ ] Pro všech 60 historických ID existuje dispozice a aktuální odpovědné issue, evidence level a omezení.
- [ ] Výsledky skutečných E2E a chybějící evidence jsou pravdivě rozlišeny od unit, mock, statické a převzaté CI evidence.
- [ ] Každý z 8 produktových rootů má samostatný verdikt, closure evidence a přesně vymezené zbývající acceptance.
- [ ] Závažné závěry mají nezávislé review nebo přiznané omezení; obě strany cross-domain handoffu jsou prověřené nebo označené.
- [ ] Jeden konzistentní report, evidence registry, test report a delta plan, bez duplicitních nových issues.
- [ ] Audit nevytvořil žádné changes v produktu, remote issues, PR nebo active execution statuses a nepředstírá dokončený launch.

**B. Produktové `DONE_READY` (pouze pro svůj schválený scope):**

- [ ] Nutná implementace je na finálním relevantním `main`; otevřený PR ani Project `Merged` nenahrazuje kód.
- [ ] Každá povinná owner/public E2E acceptance prošla v odpovídající skutečné hranici; **povolený izolovaný Symmy/PSP sandbox tam, kde ho scope vyžaduje**. Cloud Zerops/Cloudflare testy a lidský demo sign-off nejsou povinná acceptance.
- [ ] Jsou vypořádané aktivní blockers/children a rizika; případné PARK/LATER work má zřejmou hranici a aktivační podmínky, nikoli fiktivní `DONE`.
- [ ] Doklady splňují exact SHA/time/run/operation identity a explicitní limit testované Composition a deploymentu.
- [ ] Neexistuje critical unresolved kontraktové riziko z prověřeného scope, které by činilo `DONE_READY` nepravdivým.

**Skutečné Closed/completed a Project Done jsou až následná samostatná PO autorizovaná akce v `ontos`.** Audit sám jejich metadata nemění. Nevyžaduj budoucí D/E/F/G E2E pro uzavření C owner scope, který takový consumer ještě nemá, ale nepředstírej tím jejich budoucí delivery.

**Stop:** Po jediném finálním reportu, QA evidence a prezentaci 8 verdictů práci ukonči. Neprováděj další vlastní iterace, patch plán, vytváření issues ani implementaci.

## 12. Praktický start této dávky

První konkrétní úkol po tomto promptu je **pouze P0 preflight a P1 finite batch plan**; navazuje na konkrétní schválená child issues pod [ontos-analysis #1](https://github.com/TechsioCZ/ontos-analysis/issues/1). Na jejich počet nesmí agent navazovat vytvářením dalších children. Každý child je samostatný ohraničený deliverable, zatímco jednotlivé batch assignments jsou soubory uvnitř OUTPUT_DIR.; nepouštěj bez vyhodnocení bezpečnosti testů nekontrolované E2E a nespouštěj testy, které vyžadují nedostupné PSP/Symmy credentials. Nevytvářej children. Připrav `baseline.json`, `merge-ledger.json`, `acceptance-matrix.json`, `batch-ledger.json` a seznam jasně definovaných prvních case IDs.

Pokud už existuje kompatibilní rozběhnutý run, nejprve proveď deduplikaci a resume jeho checkpointu. Nedělej druhý paralelní audit stejné dávky. Další práce se řídí konečným plánem a reálně dostupnou izolovanou testovací infrastrukturou.

**Nedovol agentům proměnit chybějící test, nový nápad nebo neznámou integraci v nekonečný cyklus. Zachovej blocker a přesný požadovaný důkaz; uzavři analytický batch.**

