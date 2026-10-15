# Nezávislé QA Assortment — continuation 8

Baseline: `70519ca01b2e725d796a784f6c18ddc1b93ea7ca`. Výsledek: všech osm přidělených balíků zkontrolováno, **54 ohraničených leaf assessments / 65 primary coverage rows; nový nález žádný**. Tento výsledek není whole-leaf ani runtime acceptance.

## Rozsah a důkazy

- Každá přidělená leaf má exact rules, provider→consumer trace, coverage contracts, zdroje/důkazy a residual; `whole_leaf_acceptance=false`, `runtime_acceptance=false`.
- 354 bounded code citations přesně odpovídá řádkům pinned checkout; 118 jednotlivých reverse-search řádků rovněž odpovídá. 323 fyzických code snapshots a 49 embedded management snapshots odpovídá pinned souborům. 152 normativních citací odpovídá uloženým raw issue/comment bodies. Podrobnosti: [validation.json](validation.json).
- Čas retrieval je worker-recorded observation, někdy dokončení souboru/mtime. Není datum rozhodnutí ani `updated_at`. Dvě prázdné failed initial retrieval files jsou nepoužité a nahrazené retry snapshots.

## Opačný důkaz: purpose-selector matice

Počáteční otázka QA, zda claim „before service“ nepřehání payload schema, byla **stažena** po dohledání skutečné registrované cesty. Core [`resolveActionAssortmentPermissionTargets` L765–818](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/actions/runtime.ts#L765-L818) vyžaduje na L788–791 `target.purpose === 'PURCHASE' || !['VARIANT', 'PACKAGE_OPTION'].includes(target.selector.kind)`. Preparation ji skutečně volá na [L1396–1400](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/actions/runtime.ts#L1396-L1400), před owner service. Native SQL CHECK/transaction rollback zůstávají další contraevidence pro přímou service cestu. Management autor zpřesnil formulaci a přidal AM8-E068; outcome balík měl přesnou formulaci již v row. Nejde o product finding.

## Povinné kvalifikace reportu

- Autoritativní positive native Assortment journey není dodaná: skutečná [factory L279–283](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/assortment/src/services/decision-evidence.repository.ts#L279-L283) instaluje `makeUnavailableAssortmentDecisionSource`. Pure helpers, existující fixture/injection testy a owner readers nejsou důkaz úspěšné produkční orchestrace. Default redemption může zastavit HTTP ještě dříve.
- Counterparty→CCC profile/membership mapping, source assembly, historical Accepted Order consumer, autentizace Confirmation a PARK downstream handoffs zůstávají konkrétními residuals, ne novými nálezy z budoucí absence. Viz všech osm primary JSONů a jejich unresolved.
- [#893](https://github.com/TechsioCZ/ontos/issues/893) aktuálně explicitně NOW aktivuje Pricing external route; nerozšiřuje B09 normativní supersession. [PR1210](https://github.com/TechsioCZ/ontos/pull/1210) je merged do pozdějšího `dc58868c`; [PR1211](https://github.com/TechsioCZ/ontos/pull/1211) zůstává open non-draft, head `1e58692ffa3c818f01e60717f9ae16865db69589`. Tyto mutable metadata nejsou kódem na70519. Root fresh snapshots ponechány odděleně.
- Původních 56 findings / 506 coverage rows přečteno, worker je neupravuje. **QA coverage rows neintegrovat kanonicky.**

## Hranice

Žádné product tests, setup, instalace, mise, GH request/mutation, DB/provider/live services či deployment. Žádné `.env` čtení. Žádné změny produktu, primárních balíků nebo kanonických registrů. Konstanty nezměněny. Soubor [evidence-qa-assortment.json](../evidence-qa-assortment.json) obsahuje findings=[] a přesné qualified closure.
