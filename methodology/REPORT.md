# Výsledek auditu a bezpečná publikace

Výstup slouží člověku k rozhodnutí, jakou práci zadat v produktu. Dodrž [AGENTS.md](../AGENTS.md). `TechsioCZ/ontos` zůstává pro všechny agenty výhradně ke čtení. V žádném repozitáři nezakládej issues, PR ani komentáře.

## Jediný zdroj výsledků

Cesty v tabulce jsou relativní k `runs/<run_id>/` ve vlastní analytické větvi. Pracuj s platným JSON v UTF-8. Objekty šablon zkopíruj do konkrétních záznamů, odstraň `template_only` a prázdné ukázkové položky. Chybějící údaje nevymýšlej. Časy zapisuj v ISO 8601 UTC. Ve výstupech používej stabilní ID a odkazy, nikoli kopie stejného nálezu.

| Soubor | Minimální obsah |
|---|---|
| `control/baseline.json` | Jeden objekt s run_id, časem, oběma výchozími SHA, větví, vstupem, verzemi a stavem přípravy. |
| `control/coverage.json` | Seznam uzlů stromu a jejich rodičů, zdroj, stav, rozsah, ID požadavků, pokrytí, omezení a otázky. |
| `control/requirements.json` | Seznam požadavků s requirement_id, zdrojem, vlastníkem, účinným zněním, akceptací a vazbami na ověření. |
| `control/decisions.json`, `control/assignments.json` | Seznamy rozhodnutí a práce podle šablon [authority](../templates/authority.json) a [assignment](../templates/assignment.json). |
| `control/contracts.json` | Seznam sdílených [kontraktů](../templates/owner-contract.json) s odkazy na obě strany. |
| `integrations/expected.json`, `integrations/actual.json` | Každá [mapa](../templates/integration-map.json) je jeden objekt s kind EXPECTED nebo ACTUAL. Porovnání je u skutečné vazby. Pro chybějící vazbu ponech její ID, prázdnou cestu a odůvodněný závěr. |
| `tasks/<task_id>/result.json` | Očištěný dílčí výsledek, odkazy na ověření a případné protidůkazy. Pracovní poznámky a surová data zůstanou mimo publikovaný strom. |
| `evidence/index.json` | Seznam [důkazů](../templates/evidence.json) včetně původu, nahrazených částí, výsledku a omezení. |
| `findings.json` | Seznam konsolidovaných [nálezů](../templates/finding.json). Bez nálezů použij prázdné pole. |
| `unresolved.json` | Seznam rozhodnutí, odkladů, blokovaných nebo neověřených částí včetně vlastníka, dopadu a podmínky návratu. |
| `control/summary.json` | Konečné pokrytí, změny zdrojů, stav analýzy, výsledky po modulech, vazbách a scénářích s ID důkazů, review a omezení. |
| `report/index.html` | Jeden offline report v češtině odvozený z konečných záznamů. |

## P6 — Nálezy, které lze předat k rozhodnutí

U každého nálezu uveď závažnost podle skutečného dopadu, dotčené moduly a issues, vlastníka, platný požadavek, konkrétní vstup, očekávaný a skutečný výsledek. Najdi první doloženou odchylku, její příčinu, cestu a symboly na připnutém SHA. Připoj důkazy i omezení, protidůkazy a související práci.

| Klasifikace | Co s ní |
|---|---|
| `IMPLEMENTATION_DEFECT`, `MISSING_INTEGRATION`, `CONTRACT_MISMATCH`, `OWNERSHIP_BREACH` | Při prokázaném porušení aktivního požadavku navrhni jedinou minimální opravu u vlastníka. Ověř existující práci a PR. |
| `SPEC_DRIFT`, `AUTHORITY_CONFLICT`, `QUESTIONABLE_ASSUMPTION` | Popiš rozpor, relevantní časovou posloupnost, dotčený rozsah a návrh změny či otázku k rozhodnutí. Specifikace ani ADR neupravuj. |
| `UNNECESSARY_COMPLEXITY` | Ukaž zbytečný krok, jednodušší kompozici a zachování invariantů. |
| `MISSING_COUNTERPART`, `FUTURE_SCOPE` | Dolož, co lze dokončit samostatně, podmínku návratu a dopad. Chybí-li povinná část aktivního rozsahu, označ ji výslovně za překážku. |
| `EVIDENCE_GAP`, `ENVIRONMENT_PREREQUISITE` | Pojmenuj nejmenší chybějící ověření nebo předpoklad. Nevydávej mezeru za závadu produktu. |

Uveď doporučení podle [principů](PRINCIPLES.md), co využít, co lze vypustit, nejmenší změnu, dopad na tok a minimální regresní kontrolu. Migraci, kompatibilitu nebo obnovu popiš jen při skutečném dopadu. Položky bez potřebné práce označ `NO_CHANGE` v pokrytí. Historické nálezy vypořádej s odkazy na nové důkazy. Nezakládej kvůli nim znovu stejný nález.

## P8 — Kontrola a čtení výsledku

1. Vyhodnoť modul, každou vazbu a E2E samostatně. Použij `VERIFIED`, `DEFECT`, `PARTIAL`, `INSUFFICIENT_EVIDENCE`, `BLOCKED`, `DEFERRED` nebo zdůvodněné `NOT_APPLICABLE`. U každé položky uveď přesný rozsah, zdroj, omezení a ID důkazů. Ověřená integrace vyžaduje doloženou komunikaci obou skutečných stran. Ověřený E2E vyžaduje provedení daného průchodu až k výsledku.
2. Zkontroluj všechny uzly včetně samostatných povinností rodičů, požadavky, otázky, obě mapy a všechny přidělené úlohy. Započti později získané důkazy. Vysvětli nesrovnalosti, odklady a případnou neúplnost stromu. Součty odvozuj z unikátních ID v uvedeném rozsahu. Žádné tvrzení o celkovém úspěchu jen z počtu testů nebo stavu úloh.
3. V úvodu HTML ukaž hlavní scénář, závěr, první překážku, skutečně ověřený rozsah a nejdůležitější dopady. Dále zobraz strom a pokrytí, mapu očekávaných a skutečných vazeb, vlastníky, porušení, možnosti reuse, sporná ADR, návrhy oprav, odklady, otázky a evidenci testů. Uveď skutečné revize a finální kontrolu změn. Nevyžaduj vyplňování prázdných sekcí.
4. Zkontroluj odkazy mezi ID, JSON, soulad reportu se zdroji, čitelnost na počítači, mobilu a při tisku v dostupném rozsahu. HTML musí fungovat bez sítě, externích skriptů, CDN a sledování. Všechna převzatá data bezpečně escapuj. Uveď skutečně provedené kontroly a jejich omezení.

## Automatický commit a push po dokončení

Publikaci provádí pouze koordinátor po dokončení všech kontrol. Vlastní analytický běh lze dokončit i s přiznanými mezerami. Bezpečnost publikace se posuzuje samostatně.

1. Porovnej počáteční a aktuální lokální HEAD i větev. Ověř úplnou identitu cíle včetně efektivních fetch a push URL, případných přepisů URL a vícenásobných cílů. Jediný povolený cíl je GitHub repozitář `TSNheathen/ontos-analysis` a přesný ref `refs/heads/audit/<název>` zaznamenaný při startu. Vyluč zrcadlení, jiné refs, automatické tagy a neověřené vedlejší účinky hooků. Žádný zápis do produktu ani ověřovací push.
2. Pro novou vzdálenou větev ověř její dosavadní neexistenci a původ z analytického main. Pro existující vlastní větev ověř shodu jejího HEAD se zahájením. Zkontroluj všechny odchozí commity i celý rozdíl proti základu. Pokud se větev mezitím pohnula nebo obsahuje cizí práci, zastav publikaci bez přepisování změn.
3. Povol jen `audit-spec.md` a konkrétní soubory vlastního `runs/<run_id>/` uvedené výše. Zkontroluj bezpečné cesty a běžné soubory bez symlinků. Vyluč cizí změny, session, raw logy, exporty produktu, testovací data, soukromé podklady, osobní údaje, credentials a spustitelná diagnostická data. Ověř, že je vše vhodné pro veřejný repozitář. Při pochybnosti nepublikuj.
4. Použij explicitní seznam cest, nikdy plošné přidání. Znovu zkontroluj celý připravený diff a index. Vytvoř jeden commit a automaticky jej odešli výhradně na plně určený vlastní ref běžným pushem bez force. Povol jen založení nové větve nebo fast-forward. Žádné průběžné pushování, slučování či úpravy jiné větve.
5. Ověř, že vzdálený ref ukazuje na vytvořený commit. Teprve poté oznam `PUBLISHED`, přesné SHA a odkazy na výsledky. Při chybě rozliš neprovedenou publikaci od neověřeného výsledku odeslání, zachovej lokální stav, sděl cestu a důvod. Neprováděj slepý druhý push ani druhý commit pro zápis potvrzení. Skonči.
