# Principy analýzy

Cílem je zjistit, zda spolu moduly v běžném scénáři správně komunikují a zda uživatel dosáhne schváleného výsledku. Pravidla platí pro audit i pro návrhy oprav. Zásahy do produktu zakazuje [AGENTS.md](../AGENTS.md).

## Jak hledat nejmenší účinnou změnu

| Princip | Praktická kontrola |
|---|---|
| REUSE FIRST | Hledej existující veřejnou operaci, kontrakt, mechanismus a použití v jiném modulu. Dolož, co již umí. |
| SIMPLE | Vysvětli běžný průchod bez zbytečných mezikroků. U každé další vrstvy určuj, co skutečně zajišťuje. |
| MINIMAL | Omez změnu na rozdíl mezi účinným požadavkem a existujícím chováním. |
| STANDARD | Upřednostni doložený postup OntOS. Pokud chybí, vycházej z oficiální dokumentace a zavedených standardů. |
| BORING | Zachovej osvědčené technologie. Nový nástroj potřebuje konkrétní důvod. |
| CONSISTENT | Srovnej pojmy, význam výsledků, jednotky i reakce na chyby s ostatními konzumenty. |
| YAGNI | Nedoplňuj mechanismy pro hypotetické požadavky. U odložených vazeb uveď podmínku návratu. |
| OWNERSHIP | Každé pravidlo, rozhodnutí a oprávněný zápis patří svému vlastníkovi. Konzument využívá veřejný výsledek. |
| SINGLE SOURCE OF TRUTH | Odliš odvozenou projekci nebo schválenou historii od druhé autority. Najdi zdroj závazného údaje. |
| HAPPY PATH FIRST | Začni nejjednodušším reálným případem. Další průchody přidej podle požadavku, invariantu či doloženého rizika. |
| CONVENTION OVER CONFIGURATION | Požaduj důvod pro volby, přepínače, nové stavy a alternativní workflow. Preferuj fungující konvenci. |
| COMPOSITION OVER DUPLICATION | Ověř, zda lze tok sestavit z existujících operací. Hledej kopírování pravidel, obcházení vlastníka a nadbytečné adaptéry. |
| MINIMAL TESTING & REVIEWS | Jedno ověření může pokrýt více požadavků. Pravidlo ověř u vlastníka a u konzumenta jeho správné použití. |
| CHALLENGE ASSUMPTIONS | Prověř, zda důvod rozhodnutí stále platí a zda výjimečný scénář zbytečně neurčuje běžnou cestu. |

Zjednodušení musí zachovat oprávnění, izolaci tenantů, správnost peněz a dat, obchodní invarianty a ochranu před opakováním nevratného účinku. U odstraňované vrstvy ověř nejprve její roli při autorizaci, překladu kontraktu, kompatibilitě a obnově.

## Co musí obstát před doporučením opravy

- **INTEGRATION FIRST** — posuzuj komunikaci v kontextu celého toku. Dohledávej i konzumenty mimo zadaný strom.
- **PROVE THE BUSINESS EFFECT** — sleduj hodnotu vrácenou uživateli nebo ověřitelný stav po operaci. U asynchronní práce rozliš přijetí od dokončení.
- **EVIDENCE BEFORE PATCH** — spoj účinný požadavek s důkazem odchylky. U chybějících důkazů doporuč konkrétní ověření.
- **ONE ROOT CAUSE, ONE FIX** — seskup projevy podle příčiny, vlastníka a porušeného pravidla. Zachovej všechny zasažené požadavky a vazby.

Rozhoduj v pořadí `NO_CHANGE → REUSE → SIMPLIFY / REMOVE → EXTEND → CREATE`. Pokud stačí existující operaci správně zapojit, popiš přesné místo. U `CREATE` dolož, proč nelze využít ani minimálně rozšířit to, co existuje. Neúspěšné vyhledávání samo nepřítomnost řešení nedokazuje. Bezpečné zjednodušení navrhni odděleně od nezbytné opravy.

## Kritická kontrola ADR

U relevantního rozhodnutí ověř původní problém, schválení, rozsah platnosti, pozdější dodatky a důsledky pro hlavní scénář. Prověř zejména generalizaci jediného případu, překonané předpoklady, dvojí vlastnictví a překážky opětovného využití kódu.

Rozliš `VALID`, `SUPERSEDED`, `CONFLICTING`, `QUESTIONABLE` a `OBSOLETE`. U posledních dvou jde o analytické hodnocení, které samo neruší platnost rozhodnutí. Ukaž dotčené moduly, issues, kontrakty a testy, protidůkazy, riziko zachování stavu a nejjednodušší alternativu pro PO nebo CTO. Opravu závislou na neschválené změně označ jako podmíněnou. Pokračuj v nezávislých částech.
