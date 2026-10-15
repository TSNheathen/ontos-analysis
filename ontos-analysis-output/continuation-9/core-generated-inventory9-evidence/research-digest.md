# Core: konečný inventář generated Action/Read surface (continuation9)

**Main:** `70519ca01b2e725d796a784f6c18ddc1b93ea7ca`. Vše staticky; žádné testy, DB, provisioning ani provider calls. **Nové kandidáty: 0.** Canonical58/715 nezměněny. Bez nálezu není clean bill.

## Konkrétní posun
- Klasifikováno všech **552 existing generated registration files**:295Actions +257Reads. Jde o soubory/registrace, ne atomická business pravidla.
- **494 owner HTTP server files**:238Action adapters +256Read adapters; **524 literal `.handle` bindings** zahrnují commit recovery. Všech494 má owner root import. Root lokální import graf dosahuje523owner registrací;18others není z tohoto rootu dosažitelných,11CoreActions se vedou zvlášť. Import reachability není runtime delivery.
- U každé registrace uloženy4inventory-fieldcuts (target/result/policy/factory+publication classification):**2208 klasifikací**, nikoli correctness procento.
- Přesné bounded material cuts:16resource descriptors,6conditional endpoints ve4shared branch families,12explicit result resolvers,7nonempty policy bindings,5empty/default factory cases. Tyto cases se překrývají.

## Co bylo doloženo
- Čtyři resource→module rozpory odpovídají známému **0040**, address third resource známému **0046**. Any_of Counterparty alternatives nejsou kind mismatch. [Resource evidence](code-evidence.json), [Core resolver](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/reads/runtime.ts#L418-L500).
- Extra result resolvers mapují profile/group refs,relationship source/target,SKU/GTIN target a2search refs. Explicitní Group verification resolver vrací[]protože endpoint vrací proof/count,negroup refs. Core result decode/gate stojí před durable evidence a návratem nativní transaction. [Read runtime](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/reads/runtime.ts#L1389-L1540).
- Sedm Action policy arrays obsahuje jediný immutable owner-local purchasingApprovalPolicy;4lifecycle descriptors dědí[]a explicit resourcePermission. Kontrola pouze binding ownership/immutability/order. **PARK#317 se neaktivuje.** [Policy constructor](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/actions/policy.ts), [#317 own snapshot](issue-317-start.json).
- Ordinary Group producer→factory→native transaction chain je uložen:Core installs/verifies scope→Group owner factory(transaction,scope)→transaction.invoke. Empty factories neznamenají chybějící persistence:pure TAX interpretation,disabled merge readiness,queued rebuild intent a unpublished Availability boundary. [Scope](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/db/scoped-transaction.ts), [Group factory](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/commerce-customer-context/src/actions/customer-group-action-support.ts).
- Dva existing search providers mají native producer layer,žádný generated report registration v product scope neexistuje. To není missing-future-report finding. [Native projection binding](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/api/party-registry-production-layers.ts#L62-L68).

## Co zůstává přesně otevřené
- **547nonempty factory expressions** nebylo každé následováno až do všechSQL/provider semantics;per-file exact expression/imports jsou v registration-inventory.json.
- **245Reads bez extra result resolveru** nejsou tímto prohlášeny za privacy-safe ani vadné.
- Party Search tenant result branch rechecks tenant permission,ne generic resources. Blanket#247 resource sentence/current Core prose proti scoped Party tenant authority vyžaduje exact approved supersession;no bypass claim. [#247](issue-247-start.json), [Party scoped guide](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/docs/architecture/PARTY_REGISTRY.md#L65-L79), [Core result branch](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/reads/runtime.ts#L1020-L1118).
- Cart purchasing context factories/ports explicit fail-closed/unavailable;native Current producer není potvrzen. Future mock není defect evidence. Default CCC0009 může překrývat další větve.
-18not-owner-root-reachable definitions zůstává written/unpublished boundary bez missing-delivery finding. Availability root výslovně čeká owner integration#874.
-Žádná whole-leaf ani runtime acceptance.

## Primární autorita a freshness
[DATA_ACCESS](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/docs/architecture/DATA_ACCESS.md#L34-L54) governs scope/native lifecycle. [ACTIONS](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/docs/architecture/ACTIONS.md#L9-L16) governs immutable owner Policy references. [MODULE_ENTRYPOINTS](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/docs/architecture/MODULE_ENTRYPOINTS.md#L64-L78) governs search/report seams;[#353](issue-353-start.json)thin adapters is scoped historical delivery specification,not blanket runtime acceptance. Accepted ADR3/16/19 read and snapshot quoted.

Vlastní fresh7issue bodies +7comment lists porovnány znovu na konci:relevant body/updated_at/state/labels/comments shodné. PR495/482/313 fresh metadata a end comparison shodné;merged commit ancestor pinned SHA proved přes read-only git.404parent endpoints pro#353/#317 uchovány jako HTTP observation,nikoli inference parent absence. Shared initial snapshot observation oddělena v source-comparison.json.

**Artifacts:** `../core-generated-inventory9.json`, registration-inventory.json,server-inventory.json,code-evidence.json,source-comparison.json a raw GitHub JSONs v tomto adresáři. Pouze auditOUTPUT writes. Předpoklad counting unit výslovně file/registration;konstanty změněny:žádné.
