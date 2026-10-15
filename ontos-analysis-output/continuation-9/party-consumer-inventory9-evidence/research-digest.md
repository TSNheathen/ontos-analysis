# Party type lifecycle: downstream inventory C9

Main: `70519ca01b2e725d796a784f6c18ddc1b93ea7ca`. Pouze statický audit. Žádné testy ani živé služby.
## Nový bounded výsledek
- **0 nových kandidátů, 4 nové kontraktové řezy.** Nedochází k uzavření celých #196–198.
- Finite probe: **9264 app souborů**; **26 exact type hit files** = 9 owner-runtime + 3 owner-public + 10 testů + 4 historical migration snapshots. Širší probe má 131 hit files (obsahuje jiné domény). Public import/PartyDetail probe má 39 externích souborů; reference probe 332 souborů, z toho 54 externích production/reference souborů. Tyto množiny se překrývají; nelze je sčítat.
- **16 reader/consumer families:** 15 current/declared native families, 1 future-written boundary. Není to počet modulů ani atomic business rules.
## Čtyři řezy a primární evidence
### 1. Type lifecycle post-commit → native canonical Search snapshot → Core projection/query bez PartyType klasifikace

2 type-changing Action producer links a 2 registered worker targets traced. Worker default host supplies native snapshot/ingestion/store. Snapshot gates verified claim+tenant+event watermark and reads repeatable-read canonical state; source SELECT includes current name/archive/ref but no currentType; document/result likewise no type. Search is type-agnostic, current classification must use canonical PartyDetail; lack of type field not contradiction with V1 searchable fields. Event delivery ordering/time/runtime not executed.

- [search-fields](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/shared/domain/search-descriptor.ts#L1-L24) — `app/verticals/party-registry/shared/domain/search-descriptor.ts`, lines [1, 24].
- [search-result](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/shared/domain/search-result.ts#L22-L28) — `app/verticals/party-registry/shared/domain/search-result.ts`, lines [22, 28].
- [update-event](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/actions/update-party.action.ts#L75-L91) — `app/verticals/party-registry/src/actions/update-party.action.ts`, lines [75, 91].
- [correction-event](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/actions/correct-party-fact.action.ts#L49-L65) — `app/verticals/party-registry/src/actions/correct-party-fact.action.ts`, lines [49, 65].
- [worker-update](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/workers/project-party-updated-to-search.worker.ts#L15-L32) — `app/verticals/party-registry/src/workers/project-party-updated-to-search.worker.ts`, lines [15, 32].
- [worker-correction](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/workers/project-party-fact-corrected-to-search.worker.ts#L15-L32) — `app/verticals/party-registry/src/workers/project-party-fact-corrected-to-search.worker.ts`, lines [15, 32].

### 2. Catalog Manufacturer native public Party reader: lifecycle/revision/ref, nikoli automatická ORGANIZATION classification

Native default executePartyDetail, nikoli budoucí injected test port, returns canonical PartyRef+ownerRevision and archive/alias state after trusted tenant/reference checks. Manufacturer is explicit PARTY/LEGAL_ENTITY union; no PERSON/UNRESOLVED cast into ORGANIZATION and no identity mirror. Current Catalog relation retains original source ref and revision provenance; unresolved type alone is not defined prohibition in #445, and provider unavailable is mapped unavailable rather than new identity. Acceptance/Order runtime absent is separate future boundary.

- [manufacturer-default](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/catalog/src/persistence/manufacturer-target-resolver.ts#L95-L117) — `app/verticals/catalog/src/persistence/manufacturer-target-resolver.ts`, lines [95, 117].
- [manufacturer-native](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/catalog/src/persistence/manufacturer-target-resolver.ts#L128-L146) — `app/verticals/catalog/src/persistence/manufacturer-target-resolver.ts`, lines [128, 146].
- [manufacturer-consumer](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/catalog/src/persistence/manufacturer-target-resolver.ts#L170-L184) — `app/verticals/catalog/src/persistence/manufacturer-target-resolver.ts`, lines [170, 184].
- [manufacturer-own-history](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/catalog/src/persistence/manufacturer-current-reads.ts#L212-L234) — `app/verticals/catalog/src/persistence/manufacturer-current-reads.ts`, lines [212, 234].
- [manufacturer-write-read](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/catalog/src/persistence/manufacturer-persistence.ts#L206-L220) — `app/verticals/catalog/src/persistence/manufacturer-persistence.ts`, lines [206, 220].
- [party-detail-native](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/api/party-detail.read.ts#L145-L148) — `app/verticals/party-registry/src/api/party-detail.read.ts`, lines [145, 148].

### 3. Bounded reverse inventory of additional native owner type readers: identifier claims, Guest outcome, Unarchive, engagement profiles

Reader families inventoried with exact hits/snapshots. Claim eligibility requires VERIFIED + ORGANIZATION + version; Guest reads actual current type and preserves same PartyRef without canonical write; Unarchive requires review for unknown identity rather than guessing type; engagement owner read gets current type before create. Organization gate exact, Person profile gate explicitly admits PERSON or UNRESOLVED; profile DTO contains reference only and does not mutate Party type. #250 permits PERSON/UNRESOLVED CRM reference, but exact present PersonEngagement acceptance and post-Correction profile-kind lifecycle are not conclusively specified in checked norms. No new finding from name or code-only assumption.

- [engagement-native-reader](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/services/engagement-reference-validation.service.ts#L98-L122) — `app/verticals/party-registry/src/services/engagement-reference-validation.service.ts`, lines [98, 122].
- [engagement-type-exception](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/services/engagement-reference-validation.service.ts#L179-L197) — `app/verticals/party-registry/src/services/engagement-reference-validation.service.ts`, lines [179, 197].
- [engagement-action-person](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/actions/attach-person-engagement.action.ts#L61-L77) — `app/verticals/party-registry/src/actions/attach-person-engagement.action.ts`, lines [61, 77].
- [engagement-before-write](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/actions/attach-engagement-handler.ts#L22-L29) — `app/verticals/party-registry/src/actions/attach-engagement-handler.ts`, lines [22, 29].
- [claim-sensitive](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/shared/domain/identifier-contracts.ts#L58-L65) — `app/verticals/party-registry/shared/domain/identifier-contracts.ts`, lines [58, 65].
- [claim-native-current](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/actions/add-party-official-identifier.action.ts#L178-L211) — `app/verticals/party-registry/src/actions/add-party-official-identifier.action.ts`, lines [178, 211].

### 4. Accepted historical fact retention vs Current Party type projection: owner-local assertions and future Order/Billing boundary

Current Search is rebuildable projection, no accepted type snapshot; Catalog retains own relation provenance and references, not owner of historical Order identity snapshot. PartyDetail includeFactHistory exposes retained stored assertion history, not rewrite as current. Pinned vertical directory inventory has no Order/Billing vertical; #445 rule12 and contexts bind future accepted consumers only. No future capability absence reported as defect and no immutable Order retention claimed tested.

- [accepted-fact](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/docs/contexts/ontos/CONTEXT.md#L43-L45) — `docs/contexts/ontos/CONTEXT.md`, lines [43, 45].
- [search-result](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/shared/domain/search-result.ts#L22-L28) — `app/verticals/party-registry/shared/domain/search-result.ts`, lines [22, 28].
- [manufacturer-own-history](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/catalog/src/persistence/manufacturer-current-reads.ts#L212-L234) — `app/verticals/catalog/src/persistence/manufacturer-current-reads.ts`, lines [212, 234].
- [party-detail-history](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/app/verticals/party-registry/src/services/party-detail-persistence.service.ts#L48-L84) — `app/verticals/party-registry/src/services/party-detail-persistence.service.ts`, lines [48, 84].
- [norm-issue-445](https://github.com/TechsioCZ/ontos/issues/445) — `/body`, lines [23, 25].
- [party-adr-history-complete](https://github.com/TechsioCZ/ontos/blob/70519ca01b2e725d796a784f6c18ddc1b93ea7ca/docs/adr/0015-party-registry-owns-shared-identity.md#L76-L77) — `docs/adr/0015-party-registry-owns-shared-identity.md`, lines [76, 77].

## Co zůstává
- **Known:** Privacy structural PartyRef → DATA_SUBJECT bez type owner read je již ONT-AUD-0058; Guest evidence je ONT-AUD-0019. Nedoplňují se nové ID. Tenant-only PartyDetail runtime mask je ONT-AUD-0045.
- **Future-written:** Accepted Order/Billing snapshot owner nebyl nalezen v 13 pinned vertical dirs. Normy ukládají historii vlastníku completed business dokumentu; není nález z absence budoucí implementace.
- **Přesně neuzavřeno:** PersonEngagement explicitně přijímá PERSON nebo UNRESOLVED; #250 dovoluje CRM reference na oba, ale exact současný profile-level acceptance a lifecycle po Correction nebyly normativně rozhodnuty. Není důvod tvrdit type coercion pouze z názvu profilu. Další krok: přesný owner replacement decision/PR a native profile Read/archive/reactivate po Correction, respektovat PARK.
- **Runtime/provider limit:** nic nebylo vykonáno; static native transaction seam není rollback/concurrency test.
## Temporalita podkladů
Fresh vlastní GitHub issue+comment start/end snapshots: #179, #180, #195, #196–198, #247, #445, #249–250, #254–255, #513, #313, #177; žádná změna relevantního content/state/labels/updated_at během own start→end nebyla zaznamenána. Přesná metadata a URL jsou v JSON source_records; request response arrival nebyl logován, retrieved_at je první observation kompletních metadat (není vydáváno za původní authoring time). PR313 je historické dokumentační merged PR; žádný pozdější main kód použit.
## Artefakty
- `../party-consumer-inventory9.json` — 4 standard coverage rows, 6 residual assessments (2 static_checked, 1 known_finding, 1 masked_provider_limit, 1 future_written_boundary, 1 unexamined_with_exact_nextstep).
- `evidence-index.json` — exact SHA/path/line ranges + quotes. `inventory-probes.json` — finite full line-hit inventory. `code/` — pinned exact inspected source snapshots.
- `constants_changed=[]`; žádný produkt ani GitHub záznam změněn.
