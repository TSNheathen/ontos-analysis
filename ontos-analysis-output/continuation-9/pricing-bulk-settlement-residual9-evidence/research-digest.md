# Pricing bulk: nezávislé položky a native settlement — C9

Auditovaný main: `70519ca01b2e725d796a784f6c18ddc1b93ea7ca`. Pouze statická kontrola. Produktové testy ani služby nebyly spuštěny. Žádné změny konstant.

## Konkrétní pokrok

Prověřeny **4 ohraničené řetězce**: (1) Price target authority a scope, (2) Fee snapshot a target command, (3) lokální business rejection, (4) uniklá SQL chyba a Core settlement. Tři řezy mají `static_checked`; jeden `masked_provider_limit`. **2 přesné hranice zůstávají otevřené. Nových kandidátů: 0.** Nejde o 4 celé leaves ani procento produktu.

## Primární pravidla

- [#797 Product bulk](https://github.com/TechsioCZ/ontos/issues/797), řádky 64–68 uloženého body: „per-Variant outcomes/retry/reconciliation“, nikoli whole-Product all-or-nothing; jednotlivý write atomický/autorizovaný/idempotentní.
- [#802](https://github.com/TechsioCZ/ontos/issues/802), řádky 62–66: „Partial se uchová jako partial“; successful targets se neopakují, unknown se nejprve reconcileují.
- [#799](https://github.com/TechsioCZ/ontos/issues/799), řádek 40: každá mutation respektuje oprávnění cíle. Týž issue výslovně varuje, že membership provisioning či inventory samy nedokazují exploitable bypass.
- [Core Actions, SHA lines49–88](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/docs/architecture/ACTIONS.md#L49-L88): failure/required evidence znamená celý business rollback; úspěch atomicky spojí business writes a evidence.
- [Accepted ADR-0019](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/docs/adr/0019-explicit-action-authorization.md#L8-L27): konkrétní Action explicitně grantována, chybějící konfigurace deny. Nezaměňuji tento gate s plošným implicitním allow.

## Skutečné producenty a consumery

1. **Price:** [registrovaná bulk Action](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/pricing/src/actions/manage-product-prices-bulk.action.ts#L71-L134) → [běžný scoped factory](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/pricing/src/services/product-price-bulk.service.ts#L490-L539) → [Define helper](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/pricing/src/services/product-price-bulk.service.ts#L369-L405)/[Revise target verifier a helper](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/pricing/src/services/product-price-bulk.service.ts#L407-L488) → [native persistence](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/pricing/src/services/price-persistence.service.ts#L450-L501). Core ověřuje outer bulk Action permission; helper znovu nepouští public single-target Action runtime. Trusted Tenant/SLE/Principal, source/Catalog/Market/currency/schedule guards jsou skutečné. Absence vnitřního runtime není sama důkaz nepovoleného zápisu: explicitní bulk grant může zahrnovat exact mutation. Konkrétní binding takového grant versus odmítnutý target zůstává nedoložen.
2. **Fee:** [outer current Catalog snapshot gate](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/pricing/src/actions/manage-product-commercial-fees-bulk.action.ts#L87-L175) → [scoped native factory](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/pricing/src/services/product-commercial-fee-bulk.service.ts#L564-L610) → [sequential per-item result](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/pricing/src/services/product-commercial-fee-bulk.service.ts#L210-L266) → [apply owner commands](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/pricing/src/services/product-commercial-fee-bulk.service.ts#L473-L562) → [Fee native v2](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/pricing/drizzle/20260928110009_pricing_price_fee_result_lookup_v1/migration.sql#L373-L394). Default [Catalog credential issuer](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/pricing/src/integrations/product-commercial-fee-bulk-catalog-snapshot.ts#L149-L165) může fail-closed skončit již před loopem. Dodaný provider ani živý oprávněný operátor se nepředstírají.
3. **Normální rejection:** [P7601](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/pricing/drizzle/20260927190759_pricing-price-source-runtime-v2/migration.sql#L355-L435) lokálně rollbackne Price/provenance stage; [P7603](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/pricing/drizzle/20260928110009_pricing_price_fee_result_lookup_v1/migration.sql#L236-L319) lokálně rollbackne claim a owner command a vrátí typed rejection. Latest [Price terminal wrapper](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/pricing/drizzle/20261001192424_pricing-price-terminal-conflict-receipts-runtime-v1/migration.sql#L1-L109) uchovává terminal conflict, nikoli samostatný commit. Jiný accepted target tak může být součástí partial outer commit. Shared transaction sama není defect.
4. **Uniklá SQL chyba:** [scoped invoke](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/db/scoped-routine.ts#L375-L425) nepřidává savepoint. Catches v Effect mohou vytvořit provisional `INDETERMINATE`, nikoli uzdravit PostgreSQL transaction. [Core flushSuccess a transaction classification](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/actions/runtime.ts#L1982-L2073) musí úspěšně dokončit evidence a commit; aborted tx může následnou persistence odmítnout `25P02`, takže customer-visible committed `APPLIED` nelze vyvodit z dřívějšího lokálního výsledku. Běžný canonical input vedoucí k escaping SQL guardu nebyl doložen. Infrastrukturní rollback není automaticky porušení per-item partial norm.

## Co zbývá

- Přesný target Current-permission grant binding a uložená authz/gateway acceptance evidence běžného operátora; bez provisioning/live calls.
- Exhaustivní schema → normal command producer → finální SQL guard/constraint reachability. Dosud není konkrétní normální uniklá SQL chyba a nelze ji nahrazovat budoucím injected mockem.
- Runtime, concurrency, skutečné provider/deployment/data a celá leaf acceptance zůstávají nepotvrzené.

`ONT-AUD-0056` zůstává známý reconciliation finding; nic z něj není novým kandidátem. `0055`/`0057` neotevírám znovu. Fresh issue bodies/comments byly načteny a na konci znovu porovnány: změna v této krátké kontrole nezjištěna. [PR#1072](https://github.com/TechsioCZ/ontos/pull/1072) je merged a jeho merge commit ancestor pinned SHA; jeho popsané zelené testy jsou tvrzení PR, ne zde spuštěné testy. #893 má explicitní NOW route activation, ne starý PARK z #807; actual route execution není předmětem tohoto řezu.

## Reprodukovatelné podklady

- `../pricing-bulk-settlement-residual9.json`: coverage, residual_assessments, přesné quotes/lines/sha, unresolved a source observations.
- `issue-*-start.json` / `issue-*-end.json` a comments: raw čerstvé GitHub snapshots.
- `pr-1072-*.json`: PR detail/comments/reviews; reviews array prázdné.
- `code/`: přesné pinned code/docs a pouze čtené původní testy.
- `native-routine-definition-search.json`: vyhledané definice/renames a omezená owner-permission production search.

Žádný whole-leaf clean bill; `whole_leaf_acceptance=false`, `runtime_acceptance=false`.
