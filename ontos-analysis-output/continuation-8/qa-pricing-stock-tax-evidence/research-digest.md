# Nezávislá QA důkazů Pricing / Inventory / Tax — continuation 8

SHA kódu: `70519ca01b2e725d796a784f6c18ddc1b93ea7ca`. Osm primary balíků, 27 přidělených leaves a 63 bounded primary rows. `findings=[]`; QA rows **nepatří do canonical coverage**. Původních 56 records / 506 rows nebylo měněno.

## Výsledek
- 972 bounded code references: SHA správné, quote je uvnitř bounds; 961 přesně odpovídá celému intervalu. Čtyři unikátní intervaly navíc obsahují koncový prázdný řádek, nikoli jiný kód.
- 249 normative quotations ověřeno vůči uloženému skutečnému body/comment i přes indirect evidence refs. 146 full-file code snapshots je byte-identical s checkoutem. 1513 artifact refs a index/key/pointer/reference selektorů se řeší.
- Všech 27 leaves má konkrétní rules, provider/consumer, coverage contracts, sources/code evidence, residual a `whole_leaf_acceptance=false` / `runtime_acceptance=false`.
- Vlastní file hash manifest obsahuje 626 souborů. Tři pricing-facts soubory autor mezitím doplnil o přesnější retrieval timestamp qualification; targeted diff a code reinspection neodhalily změnu product tvrzení. Oba hash stavy zachovány.

## Podstatné hranice
- [#893 NOW](https://github.com/TechsioCZ/ontos/issues/893) aktivuje Pricing route conformance; ne pending M0/M5/M7 mapping HITL ani Order/Commerce PARK. Znění ověřeno v `pricing-source-route-evidence/issue-893.json`, `updated_at=2026-10-07T08:44:37Z`; čas načtení je oddělený source-record údaj.
- [CCC native composition](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/api/commerce-customer-context-production-layers.ts#L47-L89) instaluje unavailable purchasing context ports. Downstream Pricing engine není důkaz successful ordinary native producer. Namespace candidate má již samostatně přidělený review; QA jej nezdvojuje.
- [Pricing native rejected source rollback](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/pricing/drizzle/20260927190759_pricing-price-source-runtime-v2/migration.sql#L355-L434) a [terminal result wrapper](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/pricing/drizzle/20260928110009_pricing_price_fee_result_lookup_v1/migration.sql#L266-L319) nepodporují tvrzení partial committed Price po binding failure.
- [Inventory native unavailable authority](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/inventory/src/services/inventory-reservation-create.service.ts#L60-L80) maskuje downstream Protection/shortage residual; fake fixture není normální producer. Local lock/uniqueness není runtime external-stock race proof.
- [Tax seller declare](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/src/services/seller-vat-regime-declaration.service.ts#L482-L522), [import](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/src/services/seller-vat-regime-declaration.service.ts#L589-L631) a [finalization/recovery](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/src/services/order-tax-finalization.service.ts#L250-L289) skutečně tvoří owner-local native chain. Foreign `CALLER_SUPPLIED_UNVERIFIED` input ale nedokazuje foreign owner authority.
- [Core domain failure](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/actions/runtime.ts#L1885-L1903) a [native tx settlement](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/actions/runtime.ts#L1982-L2055): domain error propaguje selhání; úspěch vyžaduje flush a commit klasifikaci. Není tím prokázáno každé SQL interleaving.
- [PR1210](https://github.com/TechsioCZ/ontos/pull/1210) je již merged `dc58868c`, [PR1211](https://github.com/TechsioCZ/ontos/pull/1211) open/non-draft `1e58692ff` na newer base. Jen metadata; žádný kód z nich není smíchán s `70519`.

## Omezení
Žádný produktový test, setup/install/miseexec, DB/provider/live service/GitHub request nebyl proveden QA. Jen read-only git HEAD/status a statické čtení. `issue-900-comments-end.json` je timeout/empty, nikoli platný JSON snapshot; primary to výslovně přiznává. Finding-free není clean bill ani whole-leaf/runtime acceptance. Žádné constants změněny.

Strojový výstup: `../evidence-qa-pricing-stock-tax.json`; podrobné validace a přesné citované code slices jsou v tomto adresáři.
