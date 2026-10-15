# Party → Privacy Subject → Controller → right-owner handoff

**Rozsah:** statická cross-domain kontrola na `70519ca01b2e725d796a784f6c18ddc1b93ea7ca`; 6 bounded coverage slices, 6 cross-edge leaf assessments. `whole_leaf_acceptance=false`, `runtime_acceptance=false`. Testy: 0; žádná productive setup autorizace ani provider/DB volání.

## Výsledek

- **Jeden nový candidate bez ID:** existující `ORGANIZATION` nebo `UNRESOLVED` Party lze přes normální `create-privacy-subject` nativně uložit a veřejně vrátit jako `DATA_SUBJECT`. [#513 pravidla1/5/6](https://github.com/TechsioCZ/ontos/issues/513) a [Privacy context L79–97](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/docs/contexts/privacy/CONTEXT.md#L79-L97) rozlišují přirozenou osobu, resolved subjekt a neověřený intake. Producer Party nese autoritativní type/evidence ([insertPartyRecord L160–205](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/services/party-identity-persistence.service.ts#L160-L205)); consumer vezme pouze opaque ref ([Action L25–72](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/src/actions/create-privacy-subject.action.ts#L25-L72), [repository L1904–1939](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/src/persistence/privacy-operation-postgres-repository.ts#L1904-L1939)). Public Read záznam promítá bez uncertainty tagu ([L48–70](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/src/api/privacy-subjects.read.ts#L48-L70)). Nejde o prokázaný export, leak ani dnešní produkční aktivaci. Nezávislé ověření vyžádáno.
- **Dedup:** 0050 zachovává samostatný Party Controller → Legal Entity readiness konflikt; 0038 je jiná subject mismatch při Consent reuse; 0043 owner cardinality a 0049 deadline identity se neobnovují jako nové nálezy.
- **Nativní owner pravdivost:** Party `execute-privacy-measure` ukládá pouze `BUSINESS_REJECTED`, žádný achieved `RECTIFY/DELETE/EXPORT` ([service L52–175](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/services/privacy-measure-execution.service.ts#L52-L175)). Receipt je durable fact o odmítnutí, ne proof požadované mutation. Privacy report posílá jen request identity a authority ověřuje exact subject/content/resource/receipt partition. Default authority unavailable je výslovný delivery cut [PR863](https://github.com/TechsioCZ/ontos/pull/863), ne absence defect.
- **IČO:** [#1197](https://github.com/TechsioCZ/ontos/issues/1197) je scoped future ownership supersession #203, nikoli povolení měnit Party Type, role, Permission, DIČ nebo historical Accepted Facts. Privacy source nyní používá PartyRef, bez přímého OfficialIdentifier lookupu. Receipt reference schema není důkaz deployed minimization/retention pravidel.

## Kontraevidence a otevřené hranice

Standardní module state, explicit Action permission a trusted scope gates stále platí. Native DDL/RLS/Scope chrání vnější owner řádek; nepřidávají Party type resolution do JSONB recordu. Core result schema stejný DATA_SUBJECT tvar přijme; audit/result/SQL error by rollbackoval, samotný organization ref zde takovou chybu nevytváří. [Core transaction L1982–2034](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/actions/runtime.ts#L1982-L2034).

Reálné applicability/verification/owner-outcome authorities jsou fail-closed unconfigured. Identity correction/alias → privacy reconciliation consumer nebyl prokázán; production Merge je gated [ADR0018](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/docs/adr/0018-party-registry-operational-boundaries.md). Historické retained hodnoty nejsou Current přepočet ani licence pro retenci navždy. Skutečné owner bytes, backup recovery a právní konfigurace nejsou auditně ověřeny.

## Dohledatelnost

- Primární balík: `../cross-privacy-party-rights.json` (full13 candidate, coverage, leafs, unresolved, source records).
- Přesný SHA/path/line/quote důkaz: `code-evidence.json`.
- Raw first-party GitHub body/comments/parents/subissues + PR863: zde v JSON snapshots. Parent/subissue endpoint chybějící parent509/1197 vrací HTTP404, ne mezera capabilities.
- `source-recheck.json`: #509/#513/#514/#517/#1197 decisive bodies znovu načteny, žádná body/updated_at změna proti fresh root start. Není tvrzeno, že všech 868 issues ani všechny comments jsou neměnné.
- Later main dc58868c nepřimíchán do code baseline; žádné product constants nezměněny.
