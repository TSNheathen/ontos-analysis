# D20 — Předstartovní delta autority a source (30. 11. 2026)

**Účel:** závazný doplněk k [ontos-analysis #104](https://github.com/TechsioCZ/ontos-analysis/issues/104), nikoliv náhrada [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/PROCESS.md) ani dokončený audit. Použij při preflightu P0 jako vstup, ne jako vlastní run freeze. **WORKING/OUTPUT:** TechsioCZ/ontos-analysis, `audit/2026-11-d20-documents-ownership`; **SOURCE/READ ONLY:** `TechsioCZ/ontos` na aktuálním `main`.

## A. Změna source od přípravy

**Předstartovní informace (ověřeno 30. 11. 2026; nikoli run freeze):** `ontos/main` byl pozorován na `e204e62807a2485f962dc83b3a79d1ef7b24a288`; přípravný `cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc` je historická reference. Porovnání zaznamenalo 63 následných commitů a 157 změněných souborů; jde o **repo-wide delta**, nikoli o 157 změn D20. Nejsou zjištěny soubory s názvem `core-media`/`media-asset` v seznamu změn, ale jsou tam cross-cutting `core-runtime` workload/identity a nesouvisející Catalog GTIN/Privacy změny; dopad na D20 musí být přezkoumán, nikoli odhadnut. Skutečný P0 připne **tehdy aktuální** `ontos/main` a nové issue/comment digests. Aktualizaci aplikace testů, evidence a closure provést proti source/authority pinned při **skutečném běhu**, nikdy proti tomuto pozorování jako fixnímu cíli.

- Přípravný D20 SOURCE SHA: [`cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc`](https://github.com/TechsioCZ/ontos/commit/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc).
- Pozorovaný nový SOURCE SHA k 30. 11.: [`e204e62807a2485f962dc83b3a79d1ef7b24a288`](https://github.com/TechsioCZ/ontos/commit/e204e62807a2485f962dc83b3a79d1ef7b24a288) · [porovnání](https://github.com/TechsioCZ/ontos/compare/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc...e204e62807a2485f962dc83b3a79d1ef7b24a288).
- `observed_main` není `frozen_run_main`. Při spuštění ověř aktuální SHA a issue body/GOLD/supersession a vytvoř vlastní `run_id`. Neodvozovat D20 defect z diffů v GTIN/Symmy/Privacy; vyhodnotit jen konkrétní relevantní kontrakty a jejich dependency/symbol hashes.
- Nový důkaz už nelze prohlásit za PASS ze staršího [D20 CI receipt](https://github.com/TechsioCZ/ontos/actions/runs/46136470853) bez source/contract compatibility. Starý receipt zůstává historicky přesný pro vlastní SHA a vlastní rozsah, nikoliv automaticky pro nové D22 acceptance.

## B. Schválená dodatečná autorita 29. 11. 2026

**Autority (přesné odkazy):** [schválené D22-R1/R7 v Ontos #1598](https://github.com/TechsioCZ/ontos/issues/1598#issuecomment-7253679446); [nový dodatek k Ontos #1443](https://github.com/TechsioCZ/ontos/issues/1443#issuecomment-7253941361); [nový dodatek k Ontos #1446](https://github.com/TechsioCZ/ontos/issues/1446#issuecomment-7253942817). Jsou to **přijaté cílové požadavky, nikoli důkaz implementace**.

**Účinnost:** původní úplné D20 GOLD zůstávají platné ve všech nenahrazených částech. D22 schválené rozhodnutí se týká pouze autentického, přesně scoped document-owner workload handoffu pro skutečně schválený typ/formu D21/D22 integrace. Nepřenášet cizí D21/D22 workflow do Core; nevyžadovat budoucí typ/attachment bez explicitního schválení.

### Ontos #1443 — nový kontrakt/Core owner binding

1. Core udržuje skutečnou autoritu pro execution context, workload identity a konkrétní Core/SpiceDB Permission. Oprávněný document owner přistupuje přes **veřejný governovaný Media kontrakt** pro přesný tenant/resource/účel. Nikdy impersonace osoby/Catalog identity; žádný plošný D22 credential, nový ACL nebo provider-secret bypass.
2. Document owner vlastní vlastní business authorization, účel a rozhodnutí o disclosure/recipient/formě; D21 koordinuje protected preparation, D22 dostává hotový povolený transportní vstup. D22 nedělá Media ACL orchestration ani si nepůjčuje authority.
3. Metadata-only/Current/readability nesmí být interpretované jako oprávnění stáhnout bytes. Každý **nový** download/reconnect/Range má fresh permission a byte-integrity/currentness; nedostupná autorita/binding = fail closed bez fake AVAILABLE/ABSENT. Již legálně zahájený transfer **může** doběhnout.
4. Zůstává přesný V1 `revision=1`, původní asset/hash/ResourceRef a Catalog Current port. Žádné V2, jiné bytes, DocumentVersion, nové document owner producer ani automatický attachment engine.

### Ontos #1446 — conditional acceptance/evidence

Pro skutečně schválený konkrétní typ/formu prokázat řetězec **document owner veřejný kontrakt → skutečný Core workload/Permission → stejný Media Asset V1/bytes nebo autentizovaný link → protected D21 preparation → hotový D22 transportní input**. V každé hranici doložit exact tenant/resource, pin/content identity, actor/workload a správné failure taxonomy. Negativní: metadata-only, cross-tenant/resource, impersonace, revoke před novým přenosem, missing/unavailable binding. Doložit že simulovaná D22 transportní část není reálný Core permission/bytes E2E ani provider delivery.

**Applicability gate:** je-li schválen pouze LINK, má LINK otevření vlastní Current authorization; ATTACHMENT se netestuje ani neimplementuje bez skutečného schválení per-type a ownera. [Ontos #1668](https://github.com/TechsioCZ/ontos/issues/1668) má `status:later`, neaktivovat. Pokud schválený dokumentový typ/formu nenajdeš, zapiš přesně `APPROVAL_NOT_FOUND/NOT_APPLICABLE_CONDITIONAL` s dotazem na ownera, ne falešný PASS ani náhradního producenta. Pokud schválení existuje, vyžaduj skutečný auth/Media proof nebo pravdivé `NOT_PROVEN/BLOCKED` a per-issue closure dopad. Handoff/absence nasazení není sama o sobě implementace.

**Evidence rozhraní:** pozdější transportní provider submission, Privacy outcome, claim/grant a obecná D22 message delivery nejsou D20 acceptance. Nesmí se zaměnit se stopem D20/MEDIA autentického workloadu.

## C. Povinné kroky před a během běhu

1. P0/CTRL **ověří** aktuální source HEAD, body/issues/labely a přesné GOLD + dodatky #1443/#1446. Zaznamená přesný `superseded_clause → effective_clause → applicability_gate → target_owner → acceptance_ref`. Zachová primární prioritu PO decision/ADR/GOLD, fakt implementace čte z main.
2. P0 **porovná** skutečné diff files, relevantní code/symbol/contract/test/lockfile/permission migrations a označí `MATERIAL`, `NON_MATERIAL_WITH_REASON` nebo `UNKNOWN` pro každou D20 assertion. Vybraná cross-cutting `core-runtime` změna je kandidát, nikoli doložený D20 defect.
3. P0 **ověří** skutečný Prime Agent binary/version/help, branch, session/state/socket, vybere konečný budget a concurrency max 4 včetně koordinátora/reviewerů; žádné předčasné spouštění cizího běhu. Bezpečné local tests pouze po validaci izolované disposable DB/RLS/SpiceDB/object storage. Pokud není environment, běží statický pass, runtime zůstává `NOT_RUN/BLOCKED`.
4. P1/OWNERS zkontrolují existující specifikaci a exact code proti novému rozhraní a pouze nutné unikátní delta assertions. Shared identity/auth/runtime/Current z [ontos-analysis #34](https://github.com/TechsioCZ/ontos-analysis/issues/34), integrity z [#77](https://github.com/TechsioCZ/ontos-analysis/issues/77), platform/release z [#42](https://github.com/TechsioCZ/ontos-analysis/issues/42), žádné druhé execution. Absence receipt `PENDING_EXTERNAL`.
5. P3/PROOF pro aktivní Ontos #1443/#1446 explicitně rozliší původní D20 scope a novou **podmíněnou** D22 deltu; `IMPLEMENTED_ON_MAIN`/native evidence/accepted followup/close recommendation pro každou zvlášť. Samotné schválení dodatku ani úspěch 184 starých testů není runtime PASS. Nevyžadovat testování na demu.
6. P4/FIX/REPORT uvedou skutečná rozhodnutí/vady, jejich correct owner, test návrh, případné blocked conditional scenarios, aktualizují HTML a STOP. Nikdo nesmí editovat produktové issues, hlavní `ontos` repo, peer větve ani native issue links; žádné spouštění PARK/LATER.

## D. Ownership / evidence směrování v analytickém stromu

| Analytické issue | Odpovědnost doplnění |
|---|---|
| [#105](https://github.com/TechsioCZ/ontos-analysis/issues/105) | Aktuální source + authority freeze; preflight; ověřené D22 applicability a issue updated_at. |
| [#108](https://github.com/TechsioCZ/ontos-analysis/issues/108) | Autentická identita document-owner workloadu, Core/SpiceDB permission, metadata-only/cross-scope/impersonace/revoke. |
| [#109](https://github.com/TechsioCZ/ontos-analysis/issues/109) | V1 Current versus nový fresh download, exact original bytes/pin, LINK open auth, stream závěry. |
| [#110](https://github.com/TechsioCZ/ontos-analysis/issues/110) | Zachovat Catalog port a assignment historii; žádné Catalog identity jako cizí document-owner credential. |
| [#111](https://github.com/TechsioCZ/ontos-analysis/issues/111) | Oddělit document owner/Core, D21 protected preparation a D22 transport; LINK/ATTACHMENT conditional scope. |
| [#113](https://github.com/TechsioCZ/ontos-analysis/issues/113) | Nové acceptance a důkazní klasifikace #1443/#1446; conditional applicability a product closure. |
| [#114](https://github.com/TechsioCZ/ontos-analysis/issues/114) | Owner-correct minimum návrhu, zamezit scopu D22/ATTACHMENT/DMS navíc. |
| [#115](https://github.com/TechsioCZ/ontos-analysis/issues/115) | Nezávislé review a HTML s aktuální autoritou i neověřenými conditional scénáři. |

**Stav přípravy:** pouze research/source verification a změna zadání. `audit_status=NOT_STARTED`, `preflight=NOT_RUN`, `actual_run_id=null`, `runtime_execution=NOT_RUN`; žádná změna product branch ani demo blocker.
