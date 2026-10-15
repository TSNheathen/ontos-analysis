# PersonEngagement — doplnění přesného rezidua c10

Auditovaný SHA: `70519ca01b2e725d796a784f6c18ddc1b93ea7ca`. **0 kandidátů, 3 bounded coverage řádky, 0 spuštěných testů.** Nejde o přijetí celého leaf ani runtime acceptance.

## Co je doloženo

1. **UNRESOLVED není odvozeno ze jména profilu.** Exact replacement clause [#250, Implementační oprava](https://github.com/TechsioCZ/ontos/issues/250) říká: „CRM bude referencovat canonical `PERSON`/`UNRESOLVED Party` a držet pouze svůj engagement context.“ Generic [#195 F24–26](https://github.com/TechsioCZ/ontos/issues/195) je podmíněno flow vyžadujícím resolved type; [#198 F21](https://github.com/TechsioCZ/ontos/issues/198) dovoluje type-agnostic flow podle jeho pravidel. Reference-only profil nemění canonical PartyType.
2. Provenance není jen symbol search: [PR #313](https://github.com/TechsioCZ/ontos/pull/313) oddělil repository replacement od live migration; [PR #387](https://github.com/TechsioCZ/ontos/pull/387) dodal engagement profile s explicitní UNRESOLVED výjimkou; [PR #395](https://github.com/TechsioCZ/ontos/pull/395) přesunul boundary do `party.registry`. Jejich merge commits jsou předky pinned SHA. PR body není samostatný zdroj business normy. #249/#250 jsou stále PARK; audit žádnou migration neaktivuje.
3. Native attach čte canonical Party aktuální typ v owner-local Action transaction, odmítá alias/archived/špatný typ a až poté vkládá profil. [Native validace](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/services/engagement-reference-validation.service.ts#L151-L198).
4. **Po platné PERSON↔ORGANIZATION Correction profil drží původní ref a profile kind.** Normal producer je standardní attach existujícího profilu a standardní authorized type Correction s dostatečnou evidencí, bez konfliktních claims/relationships; nejde o injected future port. [Correction](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/services/party-correction.service.ts#L514-L610) mění canonical type a zachovává historii; [profil find/transition](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/services/engagement-profile-persistence.service.ts#L125-L215) PartyType nečte. Read je reference-only. Archive/unarchive obou kinds lockují profil a mění `archivedAt`/`updatedAt`; typ Party ani profile kind nemění. Skutečné HTTP/Action/service/transaction bindings jsou uloženy v evidence-index.

## Co se netvrdí

V prohlédnutých exact current norms a scoped replacement provenance nebyla nalezena accepted povinnost existing profil po type Correction převést, deaktivovat, odmítnout Read nebo revalidovat unarchive. [ADR0018 merge reconciliation](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/docs/adr/0018-party-registry-operational-boundaries.md#L152-L170) nelze přenést na Correction. Zachovaný profile resourceType není sám current Party classification. Proto **žádný nový nález**; přesná owner norma pro tento stav zůstává podmíněnou hranicí, nikoli důkazem chyby nebo úspěšné lifecycle acceptance.

Žádné testy, DB, provider, provisioning ani runtime request. Public PartyDetail tenant-only známý mask #0045 se automaticky nepřenáší na owner-local attach read. Běh je podmíněn auth/module/DB gates. Přímé fixture/double testy nebyly spuštěny a neprokazují native Correction→profil flow.

## Zdroje a změny během čtení

`issue-250-parent-start/end.json` dokládá skutečnou větev **179→190→250**. Rozhodující fresh #179/#195/#198/#249/#250 a PR313/387/395 včetně comments mají start/end JSON-equal. Časy retrieval a `updated_at` jsou v JSON. Některé doplňkové první GH reads (#95/#177, PR reviews) selhaly kvůli síťové chybě; raw diagnostiky uloženy, nepovažováno za důkaz neexistence rozhodnutí.

Strojový balík: [person-engagement-authority10.json](../person-engagement-authority10.json). Přesné SHA/path/line quotes: [evidence-index.json](evidence-index.json). Pouze auditní zápisy; constants_changed=[]; kanonické findings/coverage beze změny.
