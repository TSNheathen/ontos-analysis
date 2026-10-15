# Inventory Stock Change Impact — nezávislý bounded audit

Auditovaný main: `70519ca01b2e725d796a784f6c18ddc1b93ea7ca`. Výsledek je pouze statický. Produktové testy ani DB/provider volání nebyly spuštěny. Žádné konstanty se nezměnily.

## Závěr

**0 kandidátních nálezů; 1 přesná neuzavřená otázka.** Finding-free balík není potvrzení bezchybnosti ani whole-leaf/runtime acceptance.

- [#831](https://github.com/TechsioCZ/ontos/issues/831) a [potvrzený komentář 5676556715](https://github.com/TechsioCZ/ontos/issues/831#issuecomment-5676556715) explicitně vyjímají established Commitment Protection z unprotected provisional priority poolu. Physical impairment může způsobit protected `AT_RISK`, ale Quantity zůstává fenced. Toto pravidlo souhlasí s [Accepted ADR-0023](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/docs/adr/0023-inventory-reservation-authority-and-commitment-fence.md#L3-L15). GOLD samotné není rozhodovacím pravidlem; zde jde o shodnou potvrzenou scoped normu/body/context/ADR.
- Native [TS loader](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/inventory/src/persistence/reservation-shortage-impact-repository.ts#L249-L316) a [finální SQL replacement](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/inventory/drizzle/20260924213441_inventory-reservation-release-effects/migration.sql#L698-L758) čtou Confirmation, obligation a Release, ne Protection. `poolBoundary` nastavují pouze `COMMITTED_OBLIGATION` nebo `NONE`.
- Pure [evaluator](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/inventory/shared/domain/reservation-shortage-impact.ts#L144-L153) umí `COMMITMENT_PROTECTED`. [Existující unit fixture](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/inventory/tests/unit/reservation-shortage-impact.test.ts#L316-L340) hodnotu přímo vkládá. Nebyla spuštěna a neprokazuje native producer.

## Proč není přijat runtime nález

Normální first-success Reservation/Confirmation/Protection precursor není doložen v bounded source search. [Create adapter](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/inventory/src/services/inventory-reservation-create.service.ts#L59-L80) je explicitně fail-closed; [authority default](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/inventory/src/services/commitment-protection-authority.ts#L9-L26) vrací `UNAVAILABLE`; [worker service](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/inventory/src/services/commitment-protection.service.ts#L528-L537) z toho odvodí `PENDING`, nikoli persisted Protection. Skutečný [first-success finalizer](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/inventory/src/services/commitment-protection.service.ts#L603-L637) vyžaduje authoritative `CONFIRMED` evidence. Positive future port nebyl nahrazen mockem. Chybějící budoucí adapter sám není vada.

## Skutečné cesty a protidůkazy

- Correction je **synchronní Action**, ne Outbox consumer: [factory](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/inventory/src/actions/correct-stock-position.action.ts#L195-L209) → accepted Current external Source Assertion nebo private WMS evidence → [apply + impact](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/inventory/src/services/stock-correction.service.ts#L523-L542) → TS loader/evaluator/application. Autoritativní WMS `appendTrusted` má v bounded non-test search pouze definici, nikoli doloženého volajícího.
- Receipt/Issue: committed Outbox request → [native worker](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/inventory/src/workers/execute-stock-issue.worker.ts#L54-L83) → [selected backend effect + impact](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/inventory/src/services/physical-stock-effects.service.ts#L332-L360) → scoped SQL. [Core scope transaction](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/outbox/legal-entity-scope-fanout.ts#L193-L242) zahrnuje callback; chyba může rollbackovat owner změny. SQL application znovu načítá context, ověřuje fenced amount a exact rozhodnutí. Durable chybný zápis nebyl runtime prokázán.
- Queue/rank/health není Release ani reusable Quantity: [Current successful allocation projection](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/inventory/src/persistence/current-stock-evidence-for-availability-repository.ts#L151-L204) dál započítává unreleased provisional allocations. Oversell nebo uvolnění stocku není tvrzeno.
- Alternate binding correction skutečně [zapisuje Protection AT_RISK](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/inventory/src/services/binding-correction-impact.service.ts#L143-L157); nejde o tento shortage classifier a nezajišťuje chybějící ordinary first Protection producer.

## Dedup a časové hranice

Stávající `ONT-AUD-0013`, `0015`, `0033`, `0042` jsou zachovány, ne přijaté znovu. `0015` se týká retry pod novou Action identity, nikoli důkazu, že první establishment nikdy nemůže uspět. `0042` je terminal recovery Current revision, ne nový shortage incident.

[#889](https://github.com/TechsioCZ/ontos/pull/889) je merged ancestor pinned main (ověřeno read-only `git merge-base --is-ancestor`); deklarované audit fixes nejsou autorita rušící #831. Fresh selected issue bodies/updated_at odpovídají root-start snapshotu; fresh #831/#804/#846 comment JSON je shodný i při end rechecku. Z toho se nevyvozuje neměnnost ostatních zdrojů. Novější main/PR1210/PR1211 nejsou tento code baseline.

## Auditní podklady

- `../inventory-impact-independent.json`: 4 bounded coverage rows, 1 leaf assessment, 1 unresolved, 0 findings.
- `code-evidence.json`: přesný SHA/path/[lo,hi]/quote a source snapshots.
- `normative-evidence.json`, `issue-*.json`, `comments-*.json`, `comments-*-end.json`: fresh authority snapshots; URL/retrieval/updated_at v package source registry.
- `producer-search.json`: bounded searches (8326 app TS/SQL; 911 dalších programových souborů), žádné `.env` čtení.
- `dedup-known-records.json`: explicitní existující kontrakty a omezení.
