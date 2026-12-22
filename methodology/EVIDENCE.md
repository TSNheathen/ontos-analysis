# P5 — Ověření důkazů a E2E

Začni běžným průchodem od veřejného vstupu po očekávaný výsledek. U každého požadavku urči, jaké pozorování by potvrdilo správné chování a co by ho vyvrátilo.
Jeden průchod může prokázat více požadavků. Každý závěr musí být dohledatelný ke konkrétnímu ověření.

## 1. Vymez tvrzení a hranici

- Spoj požadavek s konkrétním krokem toku, kontraktem a integrační vazbou podle [INTEGRATION.md](INTEGRATION.md).
- Popiš výchozí stav, akci a očekávanou hodnotu či účinek. Urči aktéra, oprávnění a relevantní rozsah tenanta, firmy nebo storefrontu.
- Přečti test včetně přípravy dat, registrací, náhrad, přeskakovaných větví a ověřovaných podmínek. Porovnej zapojení s produkční cestou.
- Vyjmenuj skutečné i nahrazené části včetně klienta, poskytovatele, oprávnění, úložiště a případného workeru. Omez tvrzení na pozorovanou část.
- Dva izolované testy s navzájem nahrazenými protistranami mohou ověřit logiku obou modulů. Jejich komunikace zůstává bez přímého důkazu.

## 2. Nejdřív využij dostupné důkazy

Vyhledej relevantní CI, testy a záznamy předchozích běhů pouze při výslovně zadaném opakování nebo společné kampani. Stejnou podmínku ověřuj jednou a odkazuj se na její důkaz z dalších míst.

1. Ověř původ výsledku. Dohledávej přesný commit sestavení a testu, běh, job, testovací případ, jeho výsledek a ověřené podmínky. Úspěch celého workflow nebo počet testů nestačí.
2. Porovnej scénář, účinné zadání, verzi kontraktu, oprávnění, prostředí, režim poskytovatele a skutečné i nahrazené části.
3. Při jiném SHA dolož rozdíly a jejich dopad. Zahrň relevantní změny klienta, registrací, autorizace, závislostí, sestavení, migrací a konfigurace. Shoda souboru testu sama nestačí.
4. Převzatý výsledek zachovej na původním SHA s odkazem a odůvodněním jeho použitelnosti. Bez doložené ekvivalence jej ponech jako historickou informaci.
5. Při rozporu zaznamenej oba důkazy, odlišnosti podmínek a nejmenší potřebné ověření. Nevybírej výsledek podle data nebo úspěšnosti.

## 3. Ověř chybějící část

Pro přípravu závislostí, sestavení, migrace, běžné testy i diagnostiku platí stejná izolace podle bodů 2 a 3 níže. Připrav závislosti z připnutého lockfile bez změny verzí a jen z ověřených zdrojů. Spouštěj jen nezbytné testy. Zjisti skutečný příkaz, selektor a předpoklady z připnuté verze. Sleduj, zda se očekávaný případ opravdu provedl.

- Pro čtení porovnej identitu, hodnotu, úplnost a aktuálnost vrácených údajů. Pro zápis ověř také trvalý výsledek následným veřejným čtením, případně jiným doloženým pozorováním.
- U asynchronního toku odliš přijetí požadavku, dokončení operace a účinek u příjemce. Doklad o zařazení do fronty pokrývá jen přijetí.
- U nezbytného odmítnutí ověř správnou kategorii chyby a absenci neoprávněného účinku. Opakování prověř zejména tam, kde hrozí duplicitní nezvratný účinek.
- HTTP 200 bez ověření výsledku nestačí. API může doložit celý backendový průchod, pokud tvrzení nevyžaduje UI. Emulátor nedokládá chování externího poskytovatele.
- Dodatečné scénáře vybírej podle schváleného rozsahu a konkrétního rizika. Zachovej ochranu oprávnění, izolaci tenantů, integritu dat a finanční správnost.

### Dočasná diagnostika

Pokud existující důkazy nestačí, smíš ověřit konkrétní otázku jednorázovým diagnostickým testem. Platí [hranice oprávnění](../AGENTS.md) pro všechny agenty.

1. Předem zapiš chybějící tvrzení, očekávaný výsledek a důvod, proč stávající testy nestačí.
2. Použij samostatnou zahoditelnou kopii připnutého zdroje výhradně uvnitř `ontos-analysis/output/<run_id>/.private/diagnostics/` mimo produktový checkout. Všechny dočasné soubory, cache, dependencies, lokální testovací databáze, volumes a logy musí zůstat uvnitř povoleného lokálního kořene ontos-analysis; nepiš do systémového /tmp ani jinam. Bez Git metadat, napojení na původní pracovní strom, sdílených zapisovatelných svazků, přístupových údajů k repozitářům a živým službám. Povol jen izolované místní testovací služby se syntetickými daty. Existující důkaz ze sandboxu externího poskytovatele lze pouze číst; nevyvolávej vzdálené mutace. Zablokuj spojení na živé systémy.
3. Ověř technicky vynucenou izolaci filesystemu a read-only vzdálené přístupy před spuštěním. Nelze-li ji doložit, označ dotčený případ jako BLOCKED a pokračuj v nezávislé práci.
4. Přidej pouze dočasný test v kopii. Neměň testovanou implementaci, její ochrany, závislosti ani očekávané výsledky. Žádné zápisy do TechsioCZ/ontos ani jeho checkoutu, žádný commit v kopii.
5. V poli `diagnostic_recipe` ulož očištěný popis dočasného testu včetně vstupů a očekávaných kontrol. V evidenci zachovej reprodukční postup, podmínky, příkaz, pozorování a omezení. Po skončení odstraň jen vlastní dočasné prostředky.
6. Uveď původ DIAGNOSTIC a skutečnou úroveň průchodu. Diagnostika nedokládá existenci trvalého regresního testu ani splnění jiného povinného CI kroku.

## 4. Rozliš výsledek a sílu důkazu

Použij [šablonu důkazu](../templates/evidence.json). Pro každé tvrzení vyplň samostatně následující pole.

| Pole | Přípustné hodnoty |
|---|---|
| `result` | `PASS`, `FAIL`, `BLOCKED`, `NOT_RUN`, `NOT_APPLICABLE` |
| `level` | `DOCUMENT_REVIEW`, `STATIC`, `UNIT`, `CONTRACT`, `INTEGRATION`, `E2E_NATIVE`, `E2E_PROVIDER_SANDBOX` |
| `origin` | `OWN_EXECUTION`, `INHERITED_EXECUTION`, `DIAGNOSTIC`, `STATIC_OBSERVATION`, `AUTHOR_CLAIM`, `PROPOSED_CASE` |
| `claim_type` | `STATIC_OBSERVED`, `EXECUTED_EVIDENCE`, `REPORTED_UNVERIFIED`, `HYPOTHESIS`, `PROPOSED` |

- PASS nebo FAIL vztahuj pouze na skutečně vyhodnocenou podmínku. Statické zjištění může prokázat konkrétní rozpor v kódu. Pro neprovedený runtime scénář ponech NOT_RUN.
- BLOCKED vyžaduje konkrétní překážku a podmínku obnovení. NOT_APPLICABLE zdůvodni rozsahem nebo schváleným rozhodnutím. Přeskočený test eviduj jako NOT_RUN s důvodem.
- Nepřístupné externí demo samo neblokuje dokončení vývojového rozsahu. Povinné důkazy v aktivním rozsahu posuzuj samostatně.
- Chybějící důkaz označ EVIDENCE_GAP. Uveď, co přesně zbývá doložit. Produktovou vadu navrhni k opravě až po prokázání rozporu s platným požadavkem.
- Pokud je potřeba trvalý regresní test, doporuč nejmenší rozšíření konkrétního existujícího testu u vlastníka. Popiš vstup, očekávaný výsledek a podmínku, která by před opravou selhala. V produktu test nevytvářej.
