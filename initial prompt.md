# OntOS — stabilizační audit mezi etapami
# POUZE ANALÝZA, DŮKAZY A REPORT. ŽÁDNÁ IMPLEMENTACE ANI OPRAVY.

## Vstupy

Repozitář: https://github.com/TechsioCZ/ontos
Výchozí větev: aktuální vzdálený main, při zahájení připnout konkrétní commit SHA.

Roadmapa: https://github.com/TechsioCZ/ontos/issues/253
Výchozí roadmapový komentář:
https://github.com/TechsioCZ/ontos/issues/253#issuecomment-5661414584
Načti také ostatní komentáře a ověř případné explicitní nahrazení tohoto pořadí.

OUTPUT_DIR: /home/lost-the-game-fml/Techsio/ontos-analysis/ontos-analysis-output

Jazyk reportu: čeština.
Kanonické doménové názvy, identifikátory a citované části kódu zachovej.

Povinný skill pro výsledný HTML report:
https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md


## 1. Úloha a účel

Jsi Codex pracující prostřednictvím prime-agent. Použij jeho dostupné
orchestrační a subagentní mechanismy podle skutečných instrukcí prostředí.
Nevymýšlej nepodporované příkazy ani nepředstírej delegaci.

Proveď důkladný stabilizační audit existujícího kódu a specifikací OntOSu
mezi vývojovými etapami.

Neděláme kontrolu před dokončením produktu ani kompletní launch audit.
Máme implementované části, uzavřená issues, rozpracované další části
a novější rozhodnutí, která mohla změnit dřívější kontrakty.
Potřebujeme vidět, kde se rozhodnutí, specifikace a implementace rozcházejí
a kde by na chybném nebo nejasném základu mohl stavět další vývoj.

Tvým úkolem je problémy NAJÍT, DOLOŽIT a PODROBNĚ VYSVĚTLIT:
co je v rozporu nebo chybí, za jakých okolností se to může projevit,
jaké chování lze očekávat a proč je nález důležitý pro další etapy.

Nenavrhuj opravy, nový cílový kontrakt ani sjednocující architekturu.
Report nejprve projde product owner. Teprve následně budou případně
vznikat samostatná patch-issues. Jejich příprava není součástí tohoto úkolu.


## 2. Nepřekročitelné hranice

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


## 3. Nejprve vytvoř reprodukovatelný základ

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


## 4. Rozsah určuj podle roadmapy a skutečných návazností

Roadmapu použij jako mapu pořadí a schopností, nikoli jako předpoklad,
že všechna související issues jsou potomky #253 nebo že každé číslo
označuje samostatný modul.

Nejdříve vytvoř mapu relevantních capability roots, skutečných issue
stromů, křížových odkazů, sdílených kontraktů a navazujícího kódu.

Zahrň:
- již implementovaný základ a jeho specifikace;
- rozpracované části a již napsané navazující specifikace;
- pozdější rozhodnutí, která mění dřívější kontrakty;
- dotčené Core/shared kontrakty a veřejná rozhraní mezi doménami.

Kontroluj konzistenci uvnitř existujících částí i mezi nimi. Neomezuj
audit na poslední epic ani jen na otevřená issues.

Postupuj oběma směry:
SPECIFIKACE → IMPLEMENTACE a IMPLEMENTACE → SPECIFIKACE.
Kód, skutečný consumer nebo chování bez přímého odkazu z issue nesmí
automaticky vypadnout z kontroly.

Budoucí části čti v rozsahu již stanovených předpokladů a návazností.
Nedělej jejich nové discovery, detailní návrh ani kontrolu úplnosti
celého dosud nedodaného produktu.

Pro každou rozšířenou oblast dolož vazbu na auditovaný základ.
Nerozšiřuj úkol na nesouvisející repozitáře a neomezený legacy audit.
Externí repo použij jen jako konkrétně potřebný podklad, nikdy jako
automatickou autoritu nad OntOS kontraktem.


## 5. Odděluj autoritu, schválení, execution status a implementaci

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


## 6. Co je a co není nález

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


## 7. Orchestrace přes prime-agent

Nejprve sestav společnou mapu zdrojů a rozsahu. Potom deleguj
ohraničené auditní balíky podle domén a kontraktů.

Každému subagentovi předej:
stejný main SHA, konkrétní rozsah, společná pravidla autority,
zákaz změn, požadovaný formát nálezu a známá omezení.

Neděl práci pouze jako „jeden agent = jeden epic“.
Samostatně zajisti kontrolu rozhraní a celých flow napříč epiky.
Každá prověřovaná vazba musí mít kontrolované oba konce.

Hlavní agent odpovídá za sjednocení důkazů, deduplikaci a mapu pokrytí,
nikoli jen za spojení shrnutí subagentů.

Zásadní kandidátní nálezy dej nezávisle ověřit jinému agentovi:
hledej novější supersession, záměrné odložení, opačný důkaz,
alternativní cestu kódem a již existující opravu.
Není-li skutečné nezávislé ověření dostupné, přiznej to.

Nerozhodnuté produktové otázky shromáždi do reportu.
Nepřerušuj audit dotazováním na každé doménové rozhodnutí.
Průběžně ukládej dohledatelné auditní podklady, aby se při předávání
kontextu neztratily zdroje, ID ani neprověřené oblasti.


## 8. Povinná struktura každého nálezu

Použij stabilní ID ONT-AUD-0001, ONT-AUD-0002 atd.
ID po přidělení nepřečíslovávej podle řazení nebo závažnosti.
Duplicitní projevy společného problému sluč a zachovej affected místa.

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


## 9. Výsledný HTML report pomocí show-me

Načti a použij uvedený show-me skill. Neprováděj kvůli němu instalaci
nebo trvalou změnu konfigurace repozitáře. Pokud načtení selže, přiznej
omezení a report přesto vytvoř; netvrď, že jsi skill použil.

Hlavní výstup:
OUTPUT_DIR/index.html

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


## 10. Dokončení

Před odevzdáním zkontroluj, že:
- každý nález má konkrétní oporu a nepřehání jistotu ani dopad;
- známé supersession a existující opravy byly zohledněny;
- main a nemergnuté změny jsou důsledně oddělené;
- záměrně budoucí práce není vydávána za chybu;
- zásadní vazby mají prověřené oba konce nebo uvedené omezení;
- testové výsledky mají příkazy, SHA a rozlišený skutečný rozsah;
- HTML obsahuje všechny detaily, funkční navigaci a odkazy;
- nezměnil jsi produktové soubory ani vzdálené záznamy.

Netvrď, že je celý produkt konzistentní, bezchybný nebo připravený
na launch. Závěr musí odpovídat skutečně prověřenému rozsahu.

Pokud dostupné zdroje nebo rozpočet nestačí na celý rozsah,
odevzdej použitelný report dosavadních výsledků a přesný seznam
zbývajícího pokrytí. Nedoplňuj chybějící práci domněnkami.

Na konci stručně oznam umístění HTML a podpůrných artefaktů,
rozsah dokončeného auditu a zásadní omezení.
Tím práce končí. Nepokračuj do oprav ani vytváření patch-issues.
