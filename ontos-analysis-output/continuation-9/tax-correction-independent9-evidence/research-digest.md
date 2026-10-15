# TAX — nezávislé ověření native correction/finalization race

Auditovaný SHA: `70519ca01b2e725d796a784f6c18ddc1b93ea7ca`. Pouze statická read-only kontrola. Nové nálezy: **0**. Kandidát `TAX-FINAL-RULE-CORRECTION-INTERLEAVING`: **REJECT**; žádné ID.

## Rozhodující protidůkaz

Oba příkazy jsou tenant-scoped Action (`finalize-order-tax.action.ts` [L70–78](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/src/actions/finalize-order-tax.action.ts#L70-L78), correction [L78–86](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/src/actions/correct-tax-rule-revision.action.ts#L78-L86)). Core před service factory a handlerem zavolá `moduleStateGate.recheckWrite` ([runtime L1824–1866](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/actions/runtime.ts#L1824-L1866)). Skutečný `ModuleStateGateLive` zamkne stejný `core.tenants` řádek `FOR UPDATE` ([L258–269](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/modules/module-state-gate.ts#L258-L269)); TAX [api/index L72–115](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/api/index.ts#L72-L115) tento gate skutečně injektuje. Lock trvá do native tx settlement ([runtime L1982–2055](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/actions/runtime.ts#L1982-L2055)).

- Vyhraje-li final, correction handler začne až po jeho commit/rollback. Korekce tedy necommitne v navržené mezeře.
- Vyhraje-li correction, následná READ COMMITTED evaluation ji pozoruje a původní revision vyloučí (`tax-rule-selection.ts` [L125–139](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/src/domain/tax-rule-selection.ts#L125-L139)).
- Body/evidence failure rollback není successful final. Unknown commit se netváří jako definite non-commit.

Correction je skutečný normální producer: expected full basis + exact period → nové immutable R2/provenance, rate může změnit při stejné classification/jurisdiction ([governance L629–730](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/src/services/tax-rule-governance.service.ts#L629-L730)). Není však souběžný writer uvnitř native final Action. Přímé `runScoped` service fixtures ([test L75–85](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/tests/integration/order-tax-finalization-postgres.test.ts#L75-L85)) tento Core gate nemají; nejsou důkazem normálního product flow. Testy nebyly spuštěny.

## Autorita a hranice

[#930 F9](https://github.com/TechsioCZ/ontos/issues/930) zakazuje obsolete confirmed-wrong candidate před finalizací. [#942 F17–18](https://github.com/TechsioCZ/ontos/issues/942) a [#944 F9–10](https://github.com/TechsioCZ/ontos/issues/944) dovolují evaluation-local validation a oddělují durable recovery. Nevybírám potichu, zda hypotetický last SELECT s nezávislým writerem stačí jako linearization point: submitted native scenario je už vyloučen skutečným Core lockem. [#927 PO comment](https://github.com/TechsioCZ/ontos/issues/927#issuecomment-6112408392) superseduje pouze F13/F14 interval až do Order acceptance; [ADR27](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/docs/adr/0027-launch-order-tax-fixed-at-commitment-time.md) neobnovuje TTL/cross-owner fence. Seller stronger lock v [#955](https://github.com/TechsioCZ/ontos/issues/955#issuecomment-6112425188) není blanket pravidlo pro všechny Tax Rules.

## Přesný posun a zbývající limity

**6 bounded statických contract cuts** doloženo v JSON. **5 pojmenovaných residual assessments**: 1 native final-validation→commit cut staticky uzavřen; 4 limity zachovány: foreign source/trusted Commerce T producer, pre-Bundle customer/approval consumer, post-final wrong-at-T Order close/resubmit, Billing/later-event scope. Není whole-leaf/runtime acceptance ani procento celého produktu.

TAX foreign evidence je `CALLER_SUPPLIED_UNVERIFIED`; reálný Commerce issuer T není doložen. Default TAX HTTP má samostatný fail-closed redemption stub ([source](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/tax/api/auth/gateway-assertion-redemption.ts)); nepřiřazuji automaticky existující CCC finding0009. Core fallback tax target naopak explicitně povoluje přesně scoped Core Legal Entity. Shared composition advisory lock sám Actions neserializuje; decisive je tenant row lock.

Fresh bodies/comments #930/#942/#944/#927/#955/#907 byly v vlastním start/end intervalu stejné. Fresh PR1210 je merged `dc58868c`, PR1211 merged `bf1b01dc`; jde o pozdější metadata, ne novější auditovaný kód. Existing0054 a0002/0003 se tím v pinned reportu nemažou.

## Artefakty

- `../tax-correction-independent9.json` — bounded coverage, residuals, leaf assessments, source times, exact code excerpts a verdict.
- `normative-excerpts.json`, `core-tenant-lock.json`, `core-recheck-before-handler.json`, `tax-live-gate.json`, `core-native-commit.json` — primary citations.
- `migrations/*/migration.sql` — všech šest pinned TAX migrations; final JSON/FK/trigger absence je staticky pravdivá, ale normal Core serialization kandidáta vyvrací.
- `reverse-native-producers.json` — bounded `app/**/*.ts` reverse references; žádný další normální correction write producer v této prohlédnuté množině.

Žádné product testy, PoC, provisioning, instalace, živé DB/provider/service ani product/GitHub mutace. Změněné konstanty: žádné.
