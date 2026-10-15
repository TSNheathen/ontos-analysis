# TAX — history a safe projection: bounded residual research

- Auditovaný kód: `70519ca01b2e725d796a784f6c18ddc1b93ea7ca`. **0 nových kandidátů**; bez produktových testů.
- Lokálně zkontrolováno **5 konkrétních řezů pravidel**, klasifikováno **8 pojmenovaných residuals**: 2 `static_checked`, 1 `knownfinding`, 2 `masked_provider_limit`, 2 `future_written_boundary`, 1 `unexamined_with_exact_nextstep`. Kategorie nejsou součtem vad ani percentem produktu.

## Zjištěné hranice

1. #919 lokální [Q04 patch](https://github.com/TechsioCZ/ontos/issues/919#issuecomment-6112370254) mění pouze seller režim. Catalog/Pricing/Delivery/buyer fact ownership zůstává. Pinned [normal TAX consumer](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/src/services/tax-evaluation.service.ts#L27-L33) výslovně označuje cizí vstupy `CALLER_SUPPLIED_UNVERIFIED`; není doložen skutečný owner verifier. #892 má při vlastním čtení `status:park`.
2. [Stored final](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/src/services/order-tax-finalization.service.ts#L95-L122) a [same-submission recovery](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/src/services/order-tax-finalization.service.ts#L250-L290) používají uložený původní outcome/T; nepřepočítávají jej z pozdější Current deklarace. Native `finalOrderTax` čte immutable final a zvlášť correction evidence; read handler/schema/HTTP/generated client byly sledovány. Core native Action a read transaction/factory chain je citován v evidence.json; žádný DB rollback/commit nebyl experimentálně ověřen.
3. [#940 F22–24](https://github.com/TechsioCZ/ontos/issues/940) úmyslně povoluje coarse projection podle view need. [Identity join](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/src/domain/customer-safe-tax-projection.ts#L26-L55) používá exact unit ID, ne array position/rate bucket. Neexistuje zde doložená mislabeling chyba povinného customer result.
4. [#939 patch](https://github.com/TechsioCZ/ontos/issues/939#issuecomment-6112385759) a [#940 patch](https://github.com/TechsioCZ/ontos/issues/940#issuecomment-6112387582) zachovávají odlišné významy taxable-zero / non-payer / undeclared. [Projection](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/src/domain/customer-safe-tax-projection.ts#L68-L98) vrací `TAX_AMOUNT`, `SELLER_NOT_VAT_PAYER` nebo `TAX_NOT_DETERMINED` bez fabricated failure-zero. Generic ZERO_RATE/EXEMPTION/NOT_APPLICABLE nejsou aktivované. Pinned public reachability a NET Shipping zůstávají známé ONT-AUD-0002/0003; bez duplicit a bez prohlášení opravy na tomto SHA.
5. [AcceptedTaxTerms receiving contract](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/shared/domain/tax-kernel/accepted-tax-terms.ts#L29-L51) a originalUnitBaseline zachovávají original treatment, mapping a T. Native Order/Billing Accepted issuer není tímto doložen; [#944 downstream patch](https://github.com/TechsioCZ/ontos/issues/944#issuecomment-6112403969) odděluje nynější TAX final od budoucího commit/history ownera. Consumer search je uloženo v `consumer-search.json`.

## Časová konzistence

Vlastní rozhodující GitHub sources byly čteny od `2026-10-14T15:18:40.754885+00:00` a znovu od `2026-10-14T15:21:33.855406+00:00`. Body/labels/state/comments rozhodujících issues a PR state/head/merge fields se mezi těmito vlastními snapshoty nezměnily. Oproti c8 pozorování **PR1211 již MERGED**: merged_at `2026-10-14T14:27:13Z`, merge SHA `bf1b01dc299cef594be2596d2c98f5d6b94d0379`, head `1e58692ffa3c818f01e60717f9ae16865db69589`. PR1210 merged dc588 i PR1211 bf1b jsou pouze metadata pozdější než pinned70519; novější kód nebyl čten ani přimíchán.

## Neuzavřené části

Actual foreign-owner authority; real source import dataset/onboarding/cutover; general per-fact cutover/shadow authority; actual Commerce occurrence/Set/Shipping producer; actual Accepted Order/Billing issuer a customer rendering. Přesné další kroky a execution/runtime omezení jsou v JSON `residual_assessments`. Žádná aktivace PARK/LATER, žádné setup/provisioning/install/test/live služby. `whole_leaf_acceptance=false`, `runtime_acceptance=false`; finding-free není clean bill. Konstanty ani produktové soubory změněny nebyly.

## Artefakty

- `../tax-history-safe-projection.json`
- `evidence.json` — přesná SHA/path/lines/quote evidence a normative citace
- `issue-*.json`, `issue-*-comments.json`, `end-*` — raw first-party zdroje
- `source-comparison.json` — mutable-source start/end + prior temporal delta
- `consumer-search.json` — přesný bounded consumer search
