# Pricing source route a provenance — bounded audit

Pinned main: `70519ca01b2e725d796a784f6c18ddc1b93ea7ca`. **0 nových kandidátů, 8 omezených statických coverage řetězců.** To není acceptance celých listů #760/#893 ani potvrzení funkční source integrace. Testy nebyly spuštěny, produkt/GitHub nezměněn, konstanty nezměněny.

## Autorita a execution hranice

- [#893 NOW](https://github.com/TechsioCZ/ontos/issues/893) aktivuje owner route boundary; staré PARK v [#807](https://github.com/TechsioCZ/ontos/issues/807) nepřebíjí toto explicitní rozhodnutí. Business pravidla #760/#803/#805 tím nejsou nahrazena.
- [#1096](https://github.com/TechsioCZ/ontos/issues/1096) schvaluje oddělené placement M0, ne celé source mapování. [#1101](https://github.com/TechsioCZ/ontos/issues/1101), [#1130](https://github.com/TechsioCZ/ontos/issues/1130), [#1131](https://github.com/TechsioCZ/ontos/issues/1131), [#1132](https://github.com/TechsioCZ/ontos/issues/1132) ponechávají M0 identity/M5/M7 PENDING HITL. Neznámé business mapování není provider-absence defect.

## Implementovaný řetězec

`DefinePrice HTTP → Core Action → scoped native authority grant → source evidence → canonical Price + immutable provenance → original owner-result recovery`. Konkrétní Symmy REST source producer na pinned SHA nebyl v bounded code search prokázán. Žádný donor/new-engine nebo provider nebyl volán.

- [Mandatory exact key](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/pricing-contracts/src/domain/price-definition.ts#L43-L78) včetně Variant, SLE/Channel/Market, currency/Unit a Group/no-group vede do [native grant lookup](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/pricing/drizzle/20261001164414_external-price-source-authority-runtime-v1/migration.sql#L246-L270): exact versioned match, count=1; absence/ambiguity held.
- [Provenance preparation](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/pricing/src/services/price-source-provenance.service.ts#L81-L152) odděluje gross held bez normalization, authority/currency/Unit mismatch a trusted recordedAt. Neprovádí reverse VAT.
- [Current lineage binder](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/pricing/drizzle/20261001180435_pricing-price-source-cross-identity-lineage-runtime-v1/migration.sql#L133-L178) zachovává predecessor a Actor při nové Price identity. [Native P7601 rollback](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/pricing/drizzle/20260927190759_pricing-price-source-runtime-v2/migration.sql#L355-L434) je contraevidence pro hypotézu canonical orphan write při odmítnutém provenance bindingu.
- [Original result reader](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/pricing/src/api/price-result-lookup.read.ts#L41-L105) porovná Core commit resolution s native owner receipt; disagreement je unavailable, ne fabricated success. Dosavadní ONT-AUD-0056 bulk intent mismatch nebyl nově přidělen ani odstraněn.
- [Used-price consumer](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/pricing/src/integrations/current-pricing-decision-whole-evaluation-adapters.ts#L1800-L1905) vyžaduje matching receipt/revision a samostatný G absence fence; provenance není currentness/completeness shortcut.

## Zůstává otevřené

Actual selected source/import/recovery/normalization, source-specific ordering a grant provisioning, customer GET round-trip allowlist a celý qualified legacy support history audit nejsou touto dávkou uzavřeny. Žádná live route či další currency nebyla aktivována. Default provider gates mohou owner cestu zastavit před handlerem.

Fresh rozhodující issue bodies a comments byly po čtení znovu načteny; mezi vlastními start/end snapshots beze změny. PR #1072 je pouze delivery provenance; kód se hodnotí na pinned SHA, nikoli podle PR state. Pozdější main/PR #1210/#1211 z parent metadat se do kódu nemíchají.

Strojový výstup: `../pricing-source-route.json`; přesné citace a SHA/path/[lo,hi]/quotes: `evidence.json`; raw GitHub snapshots, code copies a scope search leží zde.
