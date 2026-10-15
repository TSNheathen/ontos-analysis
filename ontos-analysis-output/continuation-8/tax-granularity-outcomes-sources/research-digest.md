# TAX: granularita, Set a význam nulového výsledku

- Auditovaný kód: [`70519ca01b2e725d796a784f6c18ddc1b93ea7ca`](https://github.com/TechsioCZ/ontos/tree/70519ca01b2e725d796a784f6c18ddc1b93ea7ca); checkout při závěrečné read-only kontrole čistý.
- Rozsah: #934 / #939 / #920. Osm konkrétních statických provider→consumer chains, tři `leaf_assessments`. Žádný nový kandidát. `whole_leaf_acceptance=false`, `runtime_acceptance=false`.
- Testy: **0 běhů**. Existující tests jsou pouze čtené protidůkazy; provisioning a produktové testy nejsou v tomto pokračování povoleny.

## Set a jednotky

[#934 F11/F13](https://github.com/TechsioCZ/ontos/issues/934) odděluje legally valid whole-treatment Set a nepodporovaný multi-supply rozklad. [Scoped PO patch](https://github.com/TechsioCZ/ontos/issues/934#issuecomment-6112394628) zachovává tuto hranici i pro neplátce. [Request gate](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/src/domain/tax-evaluation-request.ts#L78-L104) odmítá Set bez deklarovaného meaningu. [Map](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/src/domain/taxable-supply-unit.ts#L26-L69) nevytváří component ceny ani fallback; MULTI_SUPPLY_SET dává `TAX_CASE_UNSUPPORTED`.

[#920 F13–16](https://github.com/TechsioCZ/ontos/issues/920) požaduje zachovat dvě equal occurrences jako dvě jednotky. [Decision partition](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/shared/domain/tax-kernel/tax-decision.ts#L146-L162), [Result binding](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/shared/domain/tax-kernel/tax-outcome.ts#L9-L43) a [safe join](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/src/domain/customer-safe-tax-projection.ts#L25-L55) je drží podle identity, ne rate bucketu nebo array position. [Shipping](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/src/domain/tax-evaluation.ts#L205-L273) je component odpovídající jednotky, nikoli nová supply unit.

**Omezení:** [#926 Q13.4](https://github.com/TechsioCZ/ontos/issues/926#issuecomment-6112391918) schvaluje Catalog handoff, netvrdí existenci jeho runtime produceru. [Native TAX service](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/src/services/tax-evaluation.service.ts#L26-L31) označuje foreign facts `CALLER_SUPPLIED_UNVERIFIED`. Receiving declaration / TAX_CATEGORY není důkaz skutečné právní kvalifikace §47(7) z komponent. Absenci gated produceru nevydávám za nový defect.

## Nula není Tax meaning

[#939](https://github.com/TechsioCZ/ontos/issues/939) a [Q02/Q03 supersession](https://github.com/TechsioCZ/ontos/issues/939#issuecomment-6112385759) odlišují taxable zero, deklarovaného `SELLER_NOT_VAT_PAYER`, special meanings a non-success. [Treatment schema](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/shared/domain/tax-kernel/tax-treatment.ts#L5-L37) nepřevádí amount na rate. [Výpočet](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/src/domain/tax-rounding.ts#L50-L77) bere treatment jako vstup.

[Safe output](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/src/domain/customer-safe-tax-projection.ts#L58-L98): taxable zero je `TAX_AMOUNT`; deklarovaný neplátce je `SELLER_NOT_VAT_PAYER` bez VAT line/0 %; non-success je `TAX_NOT_DETERMINED` bez amount. Raw public outcome zachovává přesné failure tags; safe display je záměrně hrubší. Native own-state DB chyba je [typed ReadHandlerUnavailable](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/src/api/tax-evaluation.read.ts#L29-L54) / [503 schema](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/shared/apis/tax-evaluation.ts#L14-L49), nikoli numerická nula.

ZERO_RATE/EXEMPTION/NOT_APPLICABLE zůstávají explicitní neaktivované meanings. Standalone [gate](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/src/domain/tax-treatment.ts#L13-L37) vydává odlišné unsupported requirements, **ale skutečný public kernel je na baseline hardcoduje na TAXABLE/ORDINARY_DOMESTIC**. Toto je již ONT-AUD-0002, ne nový kandidát. Povinná rate-classification obálka pro NON_PAYER je již ONT-AUD-0003.

## Skutečný consumer a historie

Přítomní consumery: owner-local governed evaluation Read/HTTP, generated typed client, native finalization/stored-final recovery, receiving AcceptedTaxTerms/originalUnitBaseline. [Finalization](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/src/services/order-tax-finalization.service.ts#L221-L248) ukládá jen success; [storedFinal](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/src/services/order-tax-finalization.service.ts#L95-L119) vrací original outcome a safe projection bez Current přepočtu. [Accepted contract](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/shared/domain/tax-kernel/accepted-tax-terms.ts#L29-L51) zachovává final Decision/Result a T.

Repo-wide TS/TSX reverse search kontrolovaných public symbolů nenašel production caller mimo TAX. To není přijetí ani absence všech možných nepřímých konzumentů; reálný Checkout/Order/Billing E2E zůstává gated/neprokázaný.

## Časové stavy a artefakty

Fresh [PR1210](https://github.com/TechsioCZ/ontos/pull/1210) je merged 2026-10-14T11:08:17Z (`dc58868c42c4ba47fd523aaba3d69817b1f1f704`), **mimo pinned kód**. [PR1211](https://github.com/TechsioCZ/ontos/pull/1211) je open/not-draft, head `1e58692ffa3c818f01e60717f9ae16865db69589`; nic z něj nebylo přimícháno do implementation tvrzení. Na vlastním start/end rechecku #920/#934/#939/#907/#926/#940 nezměněná bodies/comments. Neimplikuje to jednotný historický stav všech původních snapshots.

- `../tax-granularity-outcomes.json`: package, osm coverage rows, leaf assessments, unresolved a source timestamps.
- `code-evidence.json`: přesné path/SHA/[lo,hi]/quote pro každý chain.
- `normative-evidence.json`: přesné normativní citace a snapshot references.
- `consumer-search.json`: rozsah a úplné reverse-search výsledky.
- `source-recheck.json`, `issue-*.json`, `pr-*.json`: raw read-only zdroje.

Bez nového nálezu **není** potvrzení správnosti celého leafu nebo produktu. Žádné produktové konstanty nebyly změněny; žádné opravy či návrhy API.
