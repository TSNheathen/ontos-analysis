# Nezávislý review: original input IČO

Audit SHA `70519ca01b2e725d796a784f6c18ddc1b93ea7ca`. **Verdict: přijmout ohraničený statický kandidát**, po přesných formulačních podmínkách v JSON. Bez přidělení ID. Žádný produktový test/PoC ani služba nebyly spuštěny.

## Závěr a normativní vazba

- [#203, Implementation fix](https://github.com/TechsioCZ/ontos/issues/203) přesně žádá „Uchovat original input i canonical normalized value“. [#1197, Scoped supersession](https://github.com/TechsioCZ/ontos/issues/1197) nahrazuje cílové vlastnictví IČO; nenahrazuje všechny ostatní požadavky #203 a zakazuje migraci před discovery. [Accepted ADR18](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/docs/adr/0018-party-registry-operational-boundaries.md) a [current Party Registry](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/docs/architecture/PARTY_REGISTRY.md) nejsou blanket retention waiver.
- [#199 F10–F11](https://github.com/TechsioCZ/ontos/issues/199) dovoluje Add bez authoritative verification. Standardní payload má [optional externalEvidence](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/shared/actions/add-party-official-identifier.ts#L10-L22). Manual UNVERIFIED Add tedy nepotřebuje ARES.

## Native producer, owner a consumer

[Standard generated command](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/api/party-command-client.ts#L195-L219) → [explicit POST](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/shared/command-api.ts#L321-L336) → [real owner wire decode](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/api/party-command-server.ts#L87-L131) → [Add factory](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/actions/add-party-official-identifier.action.ts#L150-L232) → [canonical persistence](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/services/party-official-identifier-persistence.service.ts#L166-L262) → [history mapper](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/services/party-official-identifier-persistence.service.ts#L545-L594).

[Input schema a normalization](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/shared/domain/identifier-contracts.ts#L15-L56) přijme kratší `1000004`; statická ruční kontrola padded `01000004`: weighted sum 7, check digit 4. Normalization odstraní input.value a předá jen normalizedValue. [Canonical table](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/db/schema.ts#L270-L324) ukládá normalizedValue. Číslicová sekvence před padding se tím v normal canonical history neuchovává.

## Protichůdné důkazy a hranice

1. [Native permission checks](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/actions/runtime.ts#L1626-L1668) vyžadují executor/tenant permission; není implicitní allow. [Owner fallback](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/permissions/owner-authorization-overlay.ts#L83-L115) ovšem dovoluje tenant-only target Add. Native producer není future unavailable mock. Live grants/composition nejsou ověřeny.
2. [Core invocation](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/actions/repository.ts#L405-L427) ukládá requestHash, nikoli request body. Hash může rozlišit input varianty; **netvrdíme matematickou nemožnost obnovy low-entropy IČO**. Není uloženou original value ani normální history projection.
3. [Add handler](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/actions/add-party-official-identifier.action.ts#L88-L145) publikuje refs a metadata-only evidence. [Core audit](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/actions/repository.ts#L771-L830) neukládá původní value. Full-app TypeScript `action.invoked` search nemá hit; pozitivní invocation/evidence chain prověřena.
4. [ARES applied envelope](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/shared/domain/ares-application.ts#L99-L118) je optional; [queryIco](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/shared/domain/ares-evidence.ts#L18-L20) je již osmimístné. Provider source artifacts ani dobrovolné opisování do provenance prose nejsou povinnou součástí manual Add. Alternate Candidate snapshot normalizuje identifiers; jiné operace nepokrývají každý standalone Add.
5. [Core native transaction](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/packages/core-runtime/src/actions/runtime.ts#L1982-L2023) zahrnuje business/evidence atomicitu; skutečná chyba může rollbackovat vše. Úspěšný validní padding však retention guard nemá. Netvrdíme partial commit.
6. `Schema.Trim` působí před ownerem: závěr je o **original submitted digitsequence**, ne exact bytes/whitespace. Canonical value, accepted actor/invocation, source/method a policy se uchovávají; nejde o úplnou ztrátu provenance.

## Číselný rozsah

5 přesně ohraničených coverage kontraktů, 6 rule cuts, 2 residual dispositions; 35 exact code/document citations prošlo quote+snapshot QA. To není whole-leaf procento. Versioned catalog residual a live issuer/runtime acceptance zůstávají samostatné limity. `whole_leaf_acceptance=false`, `runtime_acceptance=false`.

Fresh start/end: #203/#1197/#199/#202/#181 a PR313 body/state/labels/comments beze změny v intervalu tohoto review. Časy a updated_at jsou v `source_records`; nedochází k repin remote main. Canonical 58 nálezů/715 coverage nebyly měněny. ONT-AUD-0018 je odlišná correction-to-existing-value duplicity, nikoli tento Add provenance root.

## Artefakty

- `../party-original-input-independent9.json`: celý kandidát, 13-field validation, coverage, přesné evidence, verdict podmínky.
- `citation-qa.json`, `search-evidence.json`, raw fresh issue/PR/parent/subissue snapshots a pinned source copies v této složce.
