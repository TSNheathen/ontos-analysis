# Ověření komunikace mezi moduly

Cílem je doložit, že požadavek dorazí ke správnému vlastníkovi, jeho odpověď si zachová význam a uživatel získá očekávaný výsledek.
Při analýze dodržuj [pravidla auditu](../AGENTS.md). Zdrojový repozitář i všechny jeho objekty jsou pro každého agenta výhradně ke čtení.

## P2 — Od požadavku k očekávaným vazbám

1. Z účinného zadání celého stromu odvoď nejjednodušší běžný scénář. Urči aktéra, výchozí stav, podnět a pozorovatelný výsledek.
2. Popiš posloupnost rozhodnutí nutných k výsledku. U každého uveď vlastníka a informace, které musí získat nebo poskytnout.
3. Projdi i návaznosti mimo strom až k výsledku procesu. Zahrň povinnosti rodičů, které žádné dítě nepokrývá samo.
4. Odliš aktivní požadavky, podmíněné kroky a schválené odklady. Podmínku dolož zdrojem. Nejasný rozsah předej k rozhodnutí.
5. Alternativní a chybové průchody přidej jen pro schválené chování, podstatný invariant nebo konkrétní zjištěné riziko.

Koordinátor sestaví `output/<run_id>/integrations/expected.json` podle [šablony mapy](../templates/integration-map.json).
Očekávání odvoď ze schválených zdrojů. Pokud zadání předepisuje jen výsledek, ponech technickou cestu otevřenou.
Nevynucuj přímé volání mezi dvěma moduly, pokud totéž zajišťuje schválená kompozice.

### Pravidla obou map

- `flow_id` označuje konkrétní scénář. `requirement_ids` odkazují na povinnosti a jejich zdroje včetně relevantních komentářů.
- `edge_id` označuje konkrétní předání v dané fázi scénáře. Udrž stejné ID v obou mapách i při změně interního adaptéru.
- Směr volání je konzument → poskytovatel. U události je to producent → konzument. U každé vazby zachyť i využití výsledku.
- Rozliš různá použití téže operace podle účelu a podmínek. Sdílený kontrakt a stejný důkaz odkazuj z více míst bez opakování práce.
- Pokud očekávanou vazbu realizuje více kroků, zachovej její ID a připoj celou skutečnou cestu. Nově objevené vazbě přiděl vlastní ID.
- Každá očekávaná vazba musí mít v porovnání závěr, včetně neověřených a odložených. Chybějící údaje nevymýšlej.

## P4 — Od skutečného volání k výsledku a zpět

Z implementace na připnutém SHA nezávisle sestav skutečnou cestu. Zahrň i kroky, které očekávaná mapa nepředpověděla.
Koordinátor sloučí doložené cesty do `output/<run_id>/integrations/actual.json` podle stejné šablony. Původní očekávání zachovej.
Pro společné rozhraní použij jednou [záznam kontraktu](../templates/owner-contract.json). Vyplň pouze relevantní části.

### 1. Průchod od vstupu k účinku

- Začni veřejným vstupem, který daný aktér skutečně používá. Dohledávej podmínky, za nichž se příslušná větev kódu provede.
- Sleduj volajícího, sestavení požadavku, klienta, přesměrování či delegaci, registraci operace a skutečný handler.
- Ověř produkční sestavení, aktivaci a výběr poskytovatele. Rozliš výchozí nedostupný port, jeho případné přepsání a testovací náhradu.
- Zkontroluj, zda se správná operace volá ve správné fázi. Uveď cesty a symboly na obou koncích i rozhodující místo jejich propojení.
- Sleduj dekódování odpovědi a rozhodnutí konzumenta. U čtení dolož, jakou hodnotu uživatel získá. U zápisu ověř zamýšlený trvalý účinek následným čtením.
- Pokud se tok přeruší, označ první doložený bod přerušení. Navazující kroky můžeš ověřit samostatně a zaznamenat jejich skutečný rozsah.

### 2. Zpětná kontrola původu

Od pozorovaného výsledku postupuj přes jeho projekci, zápis nebo výpočet až ke zdrojovým faktům a rozhodnutí vlastníka.
Spáruj obě cesty pomocí identity operace, zdroje a jeho revize nebo jiného doloženého vztahu.
Prověř, zda výsledek nemohl pocházet ze starého stavu, výchozí hodnoty, jiné operace nebo simulované odpovědi.
U nedosaženého výsledku dohledávej očekávaného zapisovatele a jeho předpoklady. Odhad příčiny výslovně označ.

### 3. Kritická kontrola vlastnictví a významu dat

| Oblast | Co musí analýza doložit |
|---|---|
| Odpovědnost | Kdo vlastní data, pravidlo, rozhodnutí, oprávněný zápis, historii a nápravu. Umístění služby samo o sobě neurčuje business vlastníka. |
| Veřejná hranice | Konzument používá schválenou Action, Read, API či událost. Prověř privátní importy, cizí SQL, sdílený měnitelný stav a souběžné zdroje pravdy. |
| Význam | Ověř verzi schématu, identitu objektu, povinná a volitelná pole, význam absence, přesnost, množství, jednotku, měnu a úplnost sady podle scénáře. |
| Kontext | Sleduj původ identity, zastupování, oprávnění a relevantní Tenant, Company, Storefront či jiný rozsah po celé cestě. |
| Platnost | Prověř čas a revizi, rozdíl mezi aktuálním stavem a přijatým historickým výsledkem a požadovanou kontrolu před účinkem. |
| Selhání | Rozliš zamítnutí, absenci, nedostupnost a neznámý výsledek zápisu. Ověř následné chování konzumenta a ochranu před neoprávněným či duplicitním účinkem. |

U každé odchylky vyhledej i důkaz, který by ji vyvrátil. Preferuj využití existující operace u vlastníka.
Chybějící protistranu nenahrazuj duplikací jejích pravidel. Odlišení technické dostupnosti, oprávnění a doménového rozhodnutí musí přežít i převod mezi moduly.

### 4. Asynchronní účinky a závislosti

U asynchronního kroku sleduj přijetí operace, commit, uložení a doručení události, aktivaci workeru, zpracování a cílový stav.
Ověř korelaci se stejnou operací. Pokud může dojít k opakování, prověř, jak se pozná již dokončený účinek a jak se řeší nejistý výsledek.
Potvrzení zařazení do fronty dokládá pouze přijetí. Zjisti, co proces podle zadání ještě potřebuje k dokončení.

Při podezření na cyklus odděl závislosti balíčků, inicializaci, synchronní volání, události, čekání na business stav a databázové zámky.
Uveď uzavřenou cestu, fázi a současně splnitelné podmínky. Obousměrná volání v různých fázích sama o sobě cyklus za běhu nedokládají.
Rozšiř graf jen tam, kde to vyžaduje scénář, zjištěná příčina nebo výslovné zadání.

## Porovnání a předání do P5

Porovnej význam a účinek každé vazby. U neočekávané cesty nejdřív prověř legitimní alternativu a případný rozpor specifikací.
Odliš chybu modulu, nesoulad kontraktu, nedostupnou protistranu, chybějící propojení, nejasné rozhodnutí a chybějící důkaz.
Při odkladu připoj vlastníka, podmínku návratu a dopad na tok. U každého závěru odkaž na [důkazy a jejich hranice](EVIDENCE.md).

Vyhodnoť samostatně tři otázky.

1. **Modul** — dokončil vlastník svou odpovědnost až po veřejný kontrakt?
2. **Integrace** — předaly si skutečné strany správná data a využil konzument výsledek?
3. **E2E** — dosáhl aktér přes daný vstup očekávaného výsledku v celém schváleném scénáři?

Dva úspěšné testy s navzájem nahrazenými protistranami samy nedokládají jejich propojení.
Statická kontrola může prokázat konkrétní chybu. Úspěšný běh vyžaduje odpovídající důkaz provedení.
