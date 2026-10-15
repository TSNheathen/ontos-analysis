# Privacy minimal evidence — continuation9

Pinned main `70519ca01b2e725d796a784f6c18ddc1b93ea7ca`. Pouze statická analýza; 0 produktových testů, 0 nových kandidátů, 0 přidělených ID.

## Přesný výsledek

Prověřeny **4 ohraničené native řetězce**, nikoli celé #526/#559 nebo všechny partial leaves:

1. **UNRESOLVED/CONFLICT evidence**: exact receipt se kontroluje proti uloženému rozhodnutí. Mapper pak u non-APPLICABLE vynechá explicitní policy/reference seznam. Zachová ale receiptRef a outcome revision v currentness. Přímé schválené normal producer chování není dostupné: default Action i Read authority vrací error před resolverem a uložením. Proto residual `masked_provider_limit`, ne nález. [Norm #559](https://github.com/TechsioCZ/ontos/issues/559); [native mapper](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/src/persistence/privacy-operation-postgres-repository.ts#L3097-L3110), [reference/policy mapping](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/src/persistence/privacy-operation-postgres-repository.ts#L3202-L3262).
2. **Activity reference**: ActivityRef a ProcessingScopeRef jsou jiné typy. Přímá Activity reference do evidence nevstupuje; relevanci konkrétní Activity pro každý intended use nedokládá actual authority producent. Exact Scope/Purpose Version zůstávají. [Activity schema](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/shared/domain/processing-activity.ts#L43-L63), [scope schema](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/shared/domain/privacy-responsibility-assignment.ts#L21-L25).
3. **Legal Basis operation**: Writer a pure resolver operation ověřují. Native Eligibility matchingBasis ji neporovnává a input scope nahradí intendedScope. Purpose/version přesně filtruje; při více assignments nenastává first/latest fallback. Starší suspicion tedy staticky trvá, normal producer admission ale brání stejný authority mask. [Norm #526 pravidlo3](https://github.com/TechsioCZ/ontos/issues/526), [#524](https://github.com/TechsioCZ/ontos/issues/524), [mapper](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/src/persistence/privacy-operation-postgres-repository.ts#L3112-L3137), [pure resolver](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/shared/domain/privacy-legal-basis.ts#L192-L226).
4. **Minimization/diagnostics**: producer→builder→schema encode→evidence_record obsahuje bounded scope/reference/revision metadata, ne owner payload. Action audit má operationKind+recordId. Vnitřní Read error používá String(cause), standard HTTP map ale vrací generic unavailable detail; tuto cestu nelze označit za public raw-cause leak. Fresh Read nedělá grant ze stored evidence. [Norm #526 pravidlo7](https://github.com/TechsioCZ/ontos/issues/526), [builder](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/shared/domain/privacy-processing-eligibility.ts#L372-L418), [persistence](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/src/persistence/privacy-operation-postgres-repository.ts#L2659-L2677), [Read HTTP map](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/http/governed-read.ts#L154-L174).

## Autorita a limity

[#559 scoped authority comment](https://github.com/TechsioCZ/ontos/issues/559#issuecomment-5603958939) a [#526 scoped authority comment](https://github.com/TechsioCZ/ontos/issues/526#issuecomment-5601747054) výslovně označují body/canonical context pro tento scope a komentáře jako provenance; nejde o obecné „body/latest wins“. [PR863](https://github.com/TechsioCZ/ontos/pull/863) odkládá real Applicability/Activity/intervention authorities a retention governance. Jeho merge commit je ancestor pinned main; jeho test claims nejsou zde provedené testy. [Default unavailable](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/privacy/src/actions/privacy-applicability-business-fact-authority-service.ts#L33-L53).

Výsledkem je 6 residual assessments: **1 static_checked, 3 masked_provider_limit, 1 future_written_boundary, 1 unexamined_with_exact_nextstep**. Limity se částečně překrývají; žádné whole-leaf/runtime acceptance. Ostatní evidence families, owner collection/export a sensitive DSR efekty tím nejsou přijaty. Explicit Eligibility retention není prokázána samotnou evidence table.

Fresh vlastní bodies/comments #509/#518/#524/#526/#555/#559 + PR863 na začátku a konci: 14 přesných JSON porovnání stejné. URL, retrieval timestamps, updated_at, metadata parent/subissues a raw snapshots jsou v `source-observations.json`; relevantní root start bodies jsou shodné s vlastními snapshots.

## Artefakty

- `../privacy-minimal-evidence.json` — 4 coverage rows, 6 residuals, 2 bounded leaf assessments.
- `code-evidence.json` — exact SHA/path/[lo,hi]/quote + normalized quote.
- `normative-evidence.json` — exact primary normative quotes.
- `source-observations.json` + raw `*-start.json`/`*-end.json`.

Žádná změna konstant, produktu či GitHubu. Finding-free balík není clean bill.
