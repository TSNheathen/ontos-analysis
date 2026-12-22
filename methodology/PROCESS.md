# Postup koordinátora Prime Agent RLM

Po výslovném spuštění zpracuj jedno zadání až po závěrečný report. Vytvoření větve ani příprava šablony audit nespouští. Přečti [hranice oprávnění](../AGENTS.md) a [principy](PRINCIPLES.md). Výhradně čtecí režim všech vzdálených repozitářů včetně `TechsioCZ/ontos` a `TSNheathen/ontos-analysis` platí po celý běh pro všechny účastníky. Není-li výslovně uveden celý prefix output/, cesty k souborům běhu jsou relativní k `ONTOS_AUDIT_DIR` = `ontos-analysis/output/<run_id>/`.

## P0 — Příprava a připnutí zdrojů

1. Ověř kanonickou identitu pracovního repozitáře `TSNheathen/ontos-analysis`, vlastní novou lokální větev `audit/<run_id>` a lokální HEAD na aktuálním analytickém main. Ověř, že `ONTOS_AUDIT_DIR` označuje skutečný nový adresář `output/<run_id>/` uvnitř tohoto klonu, odpovídá větvi a obsahuje `audit-spec.md`, připravený izolovaný stav a žádné výsledky cizího běhu. Ověř čistý verzovaný pracovní strom a index; změny jiné práce nepřebírej, nic neresetuj ani necommituj. Ověř, že proti výchozí metodice nebyla podstrčena změna pokynů nebo spouštěče.
2. Ověř technické omezení všech zápisů na skutečný lokální kořen ontos-analysis, bez symlinků/mountů mimo něj, a nepřítomnost oprávnění k zápisu do jakéhokoli vzdáleného repozitáře u všech účastníků i podprocesů. Ověř lokální umístění runtime, cache, dočasných souborů a diagnostiky podle AGENTS.md. Při nejasném cíli nebo neověřené izolaci pozastav dotčenou operaci. Zkontroluj, že `AUDIT_ROOT` je právě jedno kladné číslo s volitelným úvodním `#` nebo úplná URL issue repozitáře `TechsioCZ/ontos`. Ověř objekt, záměnu za PR či přesun do jiného repozitáře neřeš tichým přesměrováním.
3. Zkontroluj skutečný launcher, verzi a nápovědu lokální binárky, přístup k RLM a samostatný stav i socket. Ověř přeskočení Prime onboardingu (`onboardingShown: true`), bezpečný nový profil a OAuth autorizaci poskytovatele `openai-codex`. Pokud OAuth vyžaduje zásah uživatele, pozastav spuštění s `AUTH_REQUIRED`; neprováděj Prime login. Ověř skutečný model **GPT 6.2 SOL (očekávaný selektor openai-codex/gpt-6.2-sol)** a efektivní thinking high v aktuálním autentizovaném Codex katalogu podle [README](../README.md); používej stejné výchozí nastavení pro RLM potomky a pomocné úlohy. Prime Inference ani jiný poskytovatel nejsou povoleni ani jako fallback. Pokud model nebo high nelze ověřit, zastav s `MODEL_UNAVAILABLE` nebo `THINKING_UNSUPPORTED`; bez výslovného rozhodnutí uživatele nepoužij jiný model nebo nižší úroveň; poskytovatel vždy zůstává openai-codex. Při kompatibilní instalaci nic neaktualizuj. Je-li změna nutná, smí ji provést pouze oddělený startovací proces před během, po ověření podporovaného postupu, dopadů a obnovitelné soukromé zálohy uvnitř ontos-analysis. Respektuj pin a cizí relace. Běžící agent sám sebe neaktualizuje. Při překážce uveď `UPDATE_BLOCKED` a konkrétní dopad.
4. Ověř čistou relaci a již vytvořený unikátní `run_id` bez oddělovačů cest (název lokálního výstupního adresáře). Nikdy nepřepisuj existující běh. Do `control/baseline.json` ulož UTC zahájení, identitu větve, skutečný analytický HEAD, SHA vzdáleného produktového main, otisk vstupu a pravidel, verzi runtime, skutečný model a efektivní thinking a bezpečné identifikátory prostředí. Ověř příslušnost cílového commitu k main. Čti produktové soubory přes připnutý SHA.
5. Odděleně zaznamenej dostupnost zdrojů, RLM a testovacího prostředí. Všechny testy a příprava jejich závislostí včetně migrací patří pouze do izolace podle [P5](EVIDENCE.md). Chybějící služba blokuje konkrétní důkaz. Ostatní práci dokonči.

## P1 — Kontext celého zadání

- Začni od umbrella issue. Rekurzivně projdi všechny stránky seznamů sub-issues, popisy, komentáře a výslovně deklarovaná textová rodičovství. Udržuj množinu navštívených dvojic repozitář/číslo. Chraň se před cykly a vícenásobným připojením. Ulož všechny vazby na rodiče. Běžný odkaz, závislost nebo PR eviduj samostatně. U nejasného zařazení zachovej zdroj a nejistotu.
- Do `control/coverage.json` zapiš každý uzel včetně kořene, vlastní požadavky rodiče, stav, důvod uzavření, známé štítky a návaznosti. Zahrň i hotové položky pro kontrolu integrace. Rozliš aktivní práci, koordinaci, dodaný rozsah, schválený odklad, duplikáty a zrušené požadavky. `PARK/LATER` ponech odložené. Ze statusu, GOLD ani merge neodvozuj funkčnost. Při neúplném načtení uveď mezeru a neoznač strom za kompletní.
- Ověř platná PO rozhodnutí a roadmapu, relevantní přijatá ADR, CONTEXT, slovníky, veřejné kontrakty a testy. Dohledávej související issues, otevřená i dokončená PR, merge do připnutého main a důkazy CI. Pokračuj mimo strom podle návazností až ke skutečnému výsledku. Zadané starší běhy ber jako podklady pro nové ověření.
- V `control/requirements.json` přiřaď stabilní ID každému ověřitelnému požadavku, vlastníka, rozsah, akceptační podmínku, zdroj, příslušné issue a rozhodnutí. Zaznamenej i povinnosti mezi dětmi. Doplňující otázky přiřaď k existujícím tvrzením. Samy nerozšiřují požadavky.

### Autorita, čas a rozpory

Produktový main dokládá skutečný kód. Požadované chování určují platná schválená rozhodnutí a účinná specifikace v příslušném rozsahu. Terminologii kontroluj proti platným kontraktům a slovníkům. Otevřené PR zachyť jen jako rozpracovanou práci. Rozliš stav v kódu, provedení testu i nasazení.

U zdrojů eviduj permalink, čas načtení a dostupné údaje o vytvoření, aktualizaci, schválení, účinnosti, merge a provedení testu v UTC. U měnitelných podkladů připoj verzi či otisk. Přednost má nejnovější prokazatelně účinná změna stejného požadavku. Nahrazuje jen dotčenou část. Editace formátování, čas vytvoření reportu ani novější neodsouhlasený návrh nic neruší.

Porovnej root, rodiče, děti a navazující moduly. Hledej překryvy, chybějící odpovědnosti, nejednoznačná rozhraní, odlišný význam pojmů, chybná očekávání o kódu a nesoulad s akceptací. Prověř výchozí předpoklady i ADR. Pro `control/decisions.json` použij [šablonu rozhodnutí](../templates/authority.json). U skutečného rozporu zaznamenej obě varianty, zdroje, důsledky a jednu konkrétní otázku. Nerozhoduj produktový spor za vlastníka.

## P2 — Očekávaný průchod

Podle [INTEGRATION](INTEGRATION.md) sestav očekávanou mapu z účinných požadavků. Začni běžným scénářem až po jeho výsledek. Každý požadavek přiřaď ke scénáři, vazbě nebo samostatné místní kontrole. Urči hranici dokončení nyní a podmínku ověření odložených integrací.

## P3 — Rozdělení práce a analýza implementace

- Koordinátor vede jediný registr `control/assignments.json` podle [šablony](../templates/assignment.json). Úkol rozděl podle průchodu, kontraktu nebo společné příčiny. Stejné tvrzení má jednoho aktivního zpracovatele. Identické kontroly odkazuj pod společným klíčem. Záznamy issue a otázek zachovej i při sloučení práce.
- Každému agentovi předej přímo zákaz zápisu do produktu, povolené zdroje, kontext umbrella a rodičů, relevantní rozhodnutí, vlastníka, očekávaný výsledek, sousední rozhraní, ID a SHA, cílové důkazy, omezení, rozpočet, cestu úlohy a podmínku ukončení. Nedělej z odkazu náhradu za kontext.
- **Souběžnost stanov dynamicky.** Zohledni dostupné RLM sloty, nezávislé práce, čas, tokeny, paměť, izolované DB a služby, limity API a ostatní běhy. Započítej koordinátora i reviewery. Před každou dávkou zaznamenej skutečný limit, jeho důvod a konečný rozpočet úloh podle času, tahů či tokenů. Prázdné pole není souhlas s neomezeným během. Při nedostatku kapacity pracuj postupně. Žádné pevné čtyři sloty ani vnořená delegace.
- Ověř podporované rozhraní instalace. Při použití `rlm.spawn` a `rlm.collect` ulož identitu potomka. Timeout může vrátit průběžný stav. Před převzetím ověř `settled`, úspěšný stav, úplnost odpovědi a její důkazy. Bez RLM proveď dostupnou práci sériově, omezení přiznej a nezávislé review nepředstírej.
- Úloha prochází `PLANNED → RUNNING → REVIEW → SEALED` nebo `BLOCKED`. Zapiš stav, přidělení, skutečné pokusy, důkazy a podmínku obnovení. Každá úloha zapisuje jen do `tasks/<task_id>/`. Změny společných souborů sjednocuje koordinátor.
- Dohledávej skutečné operace a alternativy. Posuď opětovné využití, jednoduchost i zbytečnou konfiguraci. U každého podezření aktivně hledej protidůkaz a jiného možného vlastníka. Neúspěšné načtení souboru je mezera v pokrytí.

### Více souvisejících auditů

Pouze při výslovném společném zadání dohodni identifikátor kampaně, společný aktuální produktový SHA, izolované větve, session, prostředí a jednoho vlastníka každého sdíleného tvrzení. Každý běh ověří shodu SHA při zahájení. Při rozdílu označ konkrétní dopady a neslučuj podklady potichu.

Před přidělením zkontroluj existující důkazy. Sdílej pouze očištěné neměnné záznamy ve vyhrazeném soukromém lokálním prostoru kampaně uvnitř `ontos-analysis/output/`, každý zapisuje jen vlastní část. Případně čti historicky dostupnou větev na konkrétním commitu, pokud ji uživatel výslovně určil, nikdy ji neupravuj. Ověř původ, kompatibilitu a odkaz. Shodu označ `COVERED_BY`, chybějící podklad `PENDING_EXTERNAL`, zastaralý podklad `STALE`. Bez bezpečné výměny pokračuj s místními závěry. Nečekej na celou cizí větev, nepřebírej duplicitní práci a nikdy nevytvářej commity ani pushe.

## P4 a P5 — Skutečná komunikace a ověření

Sleduj volání a účinek oběma směry podle [P4](INTEGRATION.md). Sestav skutečnou mapu nezávisle na očekávané. Poté [ověř důkazy](EVIDENCE.md) a pokryj jen nezbytné mezery. Po prvním přerušení toku ověř dostupné další kroky samostatně. Uveď, kde se integrovaná cesta dosud neprovedla.

## P6 — Konsolidace příčin

Propoj každý požadavek, vazbu a dřívější relevantní nález s konečným výsledkem včetně později získaných důkazů. Ověř, zda už práci nepokrývá existující issue nebo PR. Sluč projevy stejné příčiny, zachovej všechny dopady a připrav [návrhy oprav](REPORT.md). Nezvyšuj počet nálezů kvůli počtu konzumentů.

## P7 — Kritické review a omezení opakování

Závěry s vysokým dopadem, spory autorit a doporučení k uzavření ověří jiný agent než autor. Předlož konkrétní tvrzení, protidůkaz, zdroj a dopad. Ostatní přezkoumej podle rizika. Při nedostupnosti nezávislého ověření označ jeho stav a sniž jistotu dotčeného doporučení.

Jeden primární průchod, jedno kritické review, nejvýše jedno cílené doplnění a jedno automatické technické obnovení z kontrolního bodu. Dva pokusy nad stejnými vstupy bez nového důkazu znamenají STOP dotčené práce s důvodem. Neopakuj FAIL do zelené. Bez automatického návratu BLOCKED do fronty. Při obnově zkontroluj totožnost běhu, stav pracovníků a registr. Neopakuj hotovou práci.

## P8 — Kontrola změn, report a konec

Znovu ověř vzdálený produktový main, aktuálnost rozhodnutí a úplnost pokrytí. Zapiš původní a nové revize, dopad i konkrétní dotčená ID. Zahrň změny sdílených kontraktů, registrace, oprávnění, konfigurace, migrací a testů i mimo přímý diff modulu. Nepřepínej během běhu základní SHA. Při relevantní změně označ zastaralé závěry a popiš přesnou potřebu cíleného ověření. U nového zadání s předchozím během přepočítej jen ovlivněné závěry a ověř použitelnost ostatních.

Dokonči [lokální report a kontrolu](REPORT.md). `SEALED` znamená dokončené vyhodnocení včetně přiznaných mezer. Nevytvářej následný úkol, plánovač, heartbeat ani automatické pokračování.
