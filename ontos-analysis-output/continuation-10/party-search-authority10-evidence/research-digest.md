# Party Search — autorita Tenant vs result Resource

Auditovaný main: [`70519ca01b2e725d796a784f6c18ddc1b93ea7ca`](https://github.com/TechsioCZ/ontos/tree/70519ca01b2e725d796a784f6c18ddc1b93ea7ca). Pouze statická kontrola. Testů: **0**. Nových kandidátů: **0**. Změněných konstant: **0**.

## Výsledek ohraničeného řezu

Prověřeno **6 konkrétních pravidlových řezů**; zbývá **1 normativní otázka**. Nejde o akceptaci celé capability ani runtime.

- **Explicitní Tenant permission pro Party Search je doložená.** Accepted [ADR-0018 §Party and Counterparty authorization](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/docs/adr/0018-party-registry-operational-boundaries.md#L48-L64) a [aktuální scope matrix](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/docs/architecture/PARTY_REGISTRY.md#L61-L79) vymezují Tenant Party Read/Search oproti Legal-Entity/Counterparty authority. Samotný přístup k jedné Legal Entity neautorizuje tenant-wide identity registry.
- [PR313](https://github.com/TechsioCZ/ontos/pull/313) tyto dva texty skutečně přidalo; uložený PR files snapshot obsahuje přesné historické patche. [#179 Implementation fix](https://github.com/TechsioCZ/ontos/issues/179) odkazuje realizaci na ADR18/current Party guide. [#189](https://github.com/TechsioCZ/ontos/issues/189) a [#247](https://github.com/TechsioCZ/ontos/issues/247) opakují explicitní Tenant authority. To není pravidlo „novější/body/GOLD vyhrává“.
- **Nativní branch není generický allow.** [partiesRead](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/search/parties.provider.ts#L204-L241) deklaruje optional Legal Entity, Tenant target a `read_party_identity`; výsledky předává jako refs. [Manifest](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/vertical.manifest.ts#L190-L206) rozlišuje Party `tenant_scope` od Counterparty `resource_permission`. [Current coding guardrail](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/README.md#L120-L124) dovoluje `tenant_scope` jen s explicitní `tenantPermission`.
- [Core result branch](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/reads/runtime.ts#L992-L1104) pro Tenant opět volá Tenant permission. [Native adapter](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/permissions/context-access.ts#L955-L974) předává exact permission do objektu `tenant`; [SpiceDB schema](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/permissions/schema.ts#L1-L20) definuje `read_party_identity = party_identity_reader & access`. Denied/unavailable se nepřevádí na allow. Generic `resources()` je jiná branch.
- **Skutečný public producer a consumer jsou propojené staticky.** [Owner root](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/api/index.ts#L128-L140) poskytuje governed runtime + production projection gateway generated [BFF handleru](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/api/parties-search-server.ts#L31-L41). [Production layers](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/api/party-registry-production-layers.ts#L62-L68) vážou CoreSearchQueryRuntime/ProjectionStore/CorePersistence, nikoli budoucí test double. [Normalization](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/shared/domain/search-semantics.ts#L35-L79) hlídá tenant refs. [Result schema](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/shared/domain/search-result.ts#L21-L27) vrací title/ref/archived/alias flag, ne raw EMAIL/PHONE; title ale může být osobní údaj, takže tento rozdíl sám neprokazuje privacy acceptance.
- Historický implementation commit `9eca23cf84fca4383b806d18c8852429ff130624` z [PR387](https://github.com/TechsioCZ/ontos/pull/387) již obsahoval Tenant result recheck (uloženo `original-result-runtime.txt`, řádky 684–711). Kód není autorita pro normu; tato historie pouze vyvrací domněnku nově přidaného obecného bypassu. Obě merged PR jsou ancestor pinned main (read-only `git merge-base --is-ancestor`, exit 0).

## Neuzavřená otázka — bez nového nálezu

[#247](https://github.com/TechsioCZ/ontos/issues/247) ve stejném Implementation-fix bloku říká:

> Party Search je tenant-scoped a vyžaduje tenant-level `party.read/search`; legal-entity-only caller nesmí volně enumerovat tenant-wide Parties.

ale také:

> Projection lag/failure nesmí blokovat canonical Party write ani rozhodovat uniqueness. Výsledek musí projít resource authorization před zveřejněním PII.

[DATA_ACCESS](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/docs/architecture/DATA_ACCESS.md#L34-L54) obecně uvádí bulk-check každé vrácené resource reference. Explicitní rozhodnutí, zda jde o povinný **další individuální generic resource.read**, nebo o standardní autorizaci Party Resources skrze **Tenant identity permission**, v uvedeném rozsahu nalezeno nebylo. ADR18 určuje Tenant authority, ale neříká výslovně, jak tato jednotlivá věta je nahrazena či interpretována. Komentáře #247/#189/#179 jsou prázdné; prověřeny PR313 comments/reviews/inline reviews a PR387 body/comments/inline reviews. Nelze vybrat nový cílový kontrakt ani dovodit současný PII leak z názvu branch.

**Disposition:** explicitní Tenant authority staticky uzavřena; přesný rozsah result-resource věty zůstává evidovanou normativní nejednoznačností. Bez nového kandidáta. Bez whole-leaf/runtime acceptance. Již známé **ONT-AUD-0045** (noLE `module.access` maska) není znovu vydáno za nový problém.

## Reprodukovatelnost a limity

Primární raw JSON start/end je v této složce. Všech 15 znovu načtených rozhodujících endpointů bylo raw-equal; jejich `updated_at`, URL a časy načtení jsou v `source-records.json` (časy jsou poctivě interval pozorování, ne vymyšlený přesný okamžik každé odpovědi). PR313 files jsou historický PR-head diff, ne novější main. Current #247 `updated_at`: `2026-10-01T08:15:33Z`; PR313 `2026-09-05T16:29:51Z`; PR387 `2026-09-05T16:29:52Z`.

Přesné pinned `path/sha/[lo,hi]/quote` jsou v `code-evidence.json`, úplné znění čtených souborů v `pinned-source-snapshots.json`. Bounded coverage a residual assessment jsou v [`../party-search-authority10.json`](../party-search-authority10.json).

Žádné produktové testy, provisioning, instalace, DB/provider/live volání, `.env`, změny produktu/GitHubu nebo registry prefixu. Historická tvrzení PR o live acceptance nebyla v auditu zopakována a nejsou zde důkazem testového výsledku. Skutečné permission grants/provisioning a nasazení nebyly ověřeny. Neexistuje zde runtime reprodukce kombinace Tenant allow a Party resource deny. Bez nových produktových předpokladů či změn konstant.
