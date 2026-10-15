# Consent + Privacy — applicability / anonymous context / Eligibility Evidence

Auditovaný main: `70519ca01b2e725d796a784f6c18ddc1b93ea7ca`. Statická kontrola, žádný produktový test ani DB/provider volání.

## Výsledek

- Žádný nový přijatelný kandidát. Kanonický ONT-AUD-0038 (Consent jiného Subjectu) zůstává oddělený existující nález; není tímto balíkem uzavřen.
- Osm bounded provider→consumer řetězců a exact rule attribution pro #512, #515, #559. `whole_leaf_acceptance=false`, `runtime_acceptance=false` u všech tří.
- Body a komentáře těchto tří leafů ověřeny fresh GitHub start/end; beze změny v tomto intervalu i vůči c7 body. To není tvrzení o celém GitHub stromu.

## Primární důkazy

1. [#512](https://github.com/TechsioCZ/ontos/issues/512): trusted facts, proposed applicability bez ALLOWED prerequisite, missing mandatory není wildcard. [Native Action L97–173](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/src/actions/record-privacy-applicability.action.ts#L97-L173) ověřuje přesnou authority, stored Purpose Version a Controller assignment, nikoli odhad z deploymentu. [Policy resolver L299–357](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/shared/domain/privacy-applicability.ts#L299-L357) zachovává explicit precedence/conflict/missing predicates; nižší policy není implicit fallback.
2. [#515](https://github.com/TechsioCZ/ontos/issues/515): Anonymous Privacy Context není Party/Principal/account; login nevytváří nový grant. [Typed schema L35–50](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/shared/domain/privacy-subject.ts#L35-L50) a [native createSubject L1904–1939](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/src/persistence/privacy-operation-postgres-repository.ts#L1904-L1939) zachovávají původní tag a konfliktní změnu identity odmítají. [Technology helper L69–113](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/shared/domain/privacy-technology-consent.ts#L69-L113) vrací ABSENT/UNKNOWN při ztrátě/expiry, ale neprokazuje integraci browseru nebo Measurementu.
3. [#559](https://github.com/TechsioCZ/ontos/issues/559): minimal historical explainability a žádný authorization token. [Native adapter L3202–3262](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/src/persistence/privacy-operation-postgres-repository.ts#L3202-L3262) skládá safe refs/policy versions. [Action L41–83](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/src/actions/evaluate-processing-eligibility.action.ts#L41-L83), [evidence builder L372–418](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/shared/domain/privacy-processing-eligibility.ts#L372-L418) a [persistence L2659–2676](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/src/persistence/privacy-operation-postgres-repository.ts#L2659-L2676) tvoří skutečný owner-local řetězec. [Fresh governed Read L51–93](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/src/api/processing-eligibility.read.ts#L51-L93) znovu získává autoritu/vstupy; nevybere staré stored ALLOWED jako nový allow.
4. [PR863](https://github.com/TechsioCZ/ontos/pull/863) explicitně odkládá real applicability/processing-intervention providers, browser/self-service integration a retention/owner acceptance. [BFF L161–203](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/api/index.ts#L161-L203) skutečně zapojuje unavailable authorities. Nelze z libovolného future mocku prohlašovat aktuální native successful evaluation.

## Limity a unresolved

- Direct Processing Activity reference a policy versions pro authority-confirmed UNRESOLVED/CONFLICT v evidence mapping nejsou dokázány jako complete. Authority producer je deferred; nejde o nový admitted finding.
- C6 operation-matching a independent-overlap restrictions zůstávají unadmitted static concerns; absent normal authority producer není zaměněn za runtime důkaz.
- Expiry/retention/anti-resurrection a downstream boundary enforcement nejsou whole-leaf accepted; helper/test není live consumer.
- Existing tests pouze přečteny. PR test claims nejsou náš běh. Žádné constants změněny.

## Artefakty

- `../privacy-applicability.json`: package, 8 coverage řetězců, 3 leaf assessments, unresolved a source metadata.
- `evidence.json`: přesné SHA/path/lines/quotes; každý coverage row odkazuje na konkrétní key.
- `issue-*.json`, `issue-*-comments*.json`, parent/subissue snapshots a `pr-863*.json`: raw read-only primární zdroje s metadata v package.
