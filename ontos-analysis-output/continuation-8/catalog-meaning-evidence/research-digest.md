# Catalog meaning — pokračování 8

Auditovaný kód: `70519ca01b2e725d796a784f6c18ddc1b93ea7ca`. Jen statická kontrola; žádné testy, DB, provider nebo provisioning.

## Výsledek

8 přesných bounded vazeb, 4 leaf assessments (#412/#413/#425/#427), žádný nový kandidát. To není potvrzení celých leaves ani runtime acceptance. Stávající 0006/0025/0030–32/0041/0047–48 zůstávají v kanonickém registru.

- [#412](https://github.com/TechsioCZ/ontos/issues/412): Create/Update udržují Tenant-scoped Product ID; rename přidává revizi, nemění identitu. [Native producer](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/catalog/src/persistence/catalog-persistence.ts#L539-L689), [historie](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/catalog/src/persistence/catalog-persistence.ts#L945-L1014).
- [#413](https://github.com/TechsioCZ/ontos/issues/413): Variant je explicitní, SKU je target code, Package Option mění roli stejné Definition. Configuration je inline hodnota s oddělenou Definition revision. Set zapisuje pevné komponenty nové revize, nepřepisuje původní. [Exact Selection schema](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/catalog/shared/domain/catalog-selection-evidence.ts#L76-L144), [Set producer/current/history](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/catalog/src/persistence/set-composition-persistence.ts#L459-L585).
- [#425](https://github.com/TechsioCZ/ontos/issues/425): Type assignment a Category assignment zapisují oddělené native vztahy/ledgers; samostatné Current consumers nepředstírají synonymii. [Type write](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/catalog/src/persistence/product-type-assignment-persistence.ts#L182-L250), [Category write](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/catalog/src/persistence/category-persistence.ts#L526-L594).
- [#427](https://github.com/TechsioCZ/ontos/issues/427): Definition a konkrétní hodnoty mají oddělené ledgers. SET override má přednost; REMOVED obnoví přípustné dědění; effective result ukazuje zdrojovou úroveň a revizi. [Native values](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/catalog/src/persistence/attribute-values-persistence.ts#L578-L634), [effective consumer](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/catalog/shared/domain/effective-attribute-values.ts#L129-L169).

## Omezení a opačné důkazy

SetProductType/value/configuration mutation pozitivní path vyžaduje skutečný Cart completeness producer. V přesném production symbol search jsou jen declaration/read; nativní Action failuje closed před zápisem, ne „úspěšně testovaný“ arbitrary injected mock. [Type gate](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/catalog/src/persistence/product-type-assignment-persistence.ts#L61-L103). [Core native transaction](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/actions/runtime.ts#L2006-L2035) brání tvrzení o částečně uloženém zápisu po failed body; runtime nebyl spuštěn.

[PR992](https://github.com/TechsioCZ/ontos/pull/992) dokládá známé F1/F4/G1/G2, nikoli čisté owner acceptance. Inventory opaque meaning issuer a Accepted Order consumer zůstávají neuzavřeny, nejsou z absence vydávány za nové vady. #1196 nahrazuje jen create classification/reason, ne Type/Category. #893 NOW platí pro route activation, ne product ontology.

## Artefakty

`../catalog-meaning.json` obsahuje plné rows a leaf assessments. `code-evidence.json` uchovává přesné SHA/path/[lo,hi]/quote pro 63 code/normative citací. Raw issue/comments/parents/subissues a PR992 jsou zde; `source-recheck.json` zaznamenává skutečný start/final GET, updated_at a porovnání (beze změny ve vlastním okně).
