<!-- ontos-circular-dependencies:2026-11:ROOT -->
# Circular dependencies & independent MicroVertical ownership — Prime Agent RLM
**Pracovní větev:** [audit/2026-11-circular-dependencies](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-circular-dependencies) · **Source baseline při přípravě:** [ontos@252697d0](https://github.com/TechsioCZ/ontos/commit/252697d09f4182e38005a2d9d6d722ae3f2e4c33). **Base analysis:** [C→D 510b666c](https://github.com/TechsioCZ/ontos-analysis/commit/510b666c0cad9b08f3dbf9546fafb65b5efd5bb8).
**Rozsah:** 31 children · 228 leaf úkolů · 194 acceptance scénářů. NOT_STARTED, všechny cases NOT_RUN.
**Vstup:** [initial-prompt-circular-dependencies.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/initial-prompt-circular-dependencies.md) · [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/PROCESS.md) · [specification.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/specification.json) · [Úplný offline HTML dle show-me](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/report/show-me-circular-dependencies.html) (stáhnout Raw a otevřít lokálně) · [copy/paste root structure](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-circular-dependencies/audit-specs/2026-11-circular-dependencies/control/root-structure.txt).

## Povinné směrování repozitářů
| Role | Repo / revize | Účel |
|---|---|---|
| **WORKING / OUTPUT** | **TechsioCZ/ontos-analysis / audit/2026-11-circular-dependencies** | Cwd, zadání, evidence, návrhy a HTML. Output: `ontos-analysis-output-2026-11-circular-dependencies/runs/<run_id>/`. |
| **SOURCE / READ ONLY** | **TechsioCZ/ontos / run-specific pinned remote main SHA** | Produktové app/..., docs/..., issues a PR. Přípravný SHA 252697d09f4182e38005a2d9d6d722ae3f2e4c33; skutečný pin až při preflightu. |
| **TEST** | Oddělená disposable kopie mimo produktový checkout | Existující testy, build/cache/DB; nikdy zapisovat do skutečného Ontos. |
| **DEMO** | Cizí účet/repo, žádný agent nemá přístup | Feedback REPORTED_UNVERIFIED; NOT_RUN / OUT_OF_SCOPE, required_for_dev_closure=false. |
Produktové cesty app/... a docs/... uvedené ve feature specs patří do SOURCE; jejich absence v analysis cwd není chybějící implementace. Source snapshot, working repo a test sandbox jsou tři různé role. **Provedení ani neprovedení testů na demu není blocker pro uzavření implementovaných issues v Ontos, DONE_READY ani DEV acceptance.** Nepožadovat demo access, SHA, credentials nebo výsledky jako podmínku; nevyvozovat demo PASS. Lidská demo acceptance je oddělená a non-gating. Vlastní schválená Ontos acceptance, security, skutečné známé vady zůstávají závazné. 
Žádné mutace Ontos: code/tests/fixtures/snapshots/config/dependencies/lockfile/migrations/docs, GH issues/comments/labels/state/PR/branches/commits/push/merge/deploy. Žádné automatické GitHub mutace ani v analysis při běhu; pouze lokální auditní výstupy v output rootu, publikace na samostatný pokyn. Žádné čtení .env/secrets, zákaznická data, live effects, cloud Zerops/Cloudflare test/deploy/provisioning. Existující testy pouze v izolované disposable kopii; chybějící test detailně popsat v analysis.

## Závazné skutečné MicroVertical ownership
Každá MicroVertical je skutečný owner vlastních canonical facts/data/config, business policy/invariants, decisions, persistence/migrations, local transaction, events a lifecycle. Jiný owner využívá přesný verzovaný public API/Action/Read/event/schema/owner-issued evidence; public contract nesmí přitahovat provider private runtime. Žádné foreign private imports (handler, registration, repository, tables, test fixtures v production), foreign SQL/writes, shared mutable business state, cross-owner business transakce, druhá autorita nebo nový common business engine. Core poskytuje business-neutral identity/access/operation lifecycle/audit/Composition; BFF/Shell transportují a skládají, Symmy orchestruje source mapping/provenance/job effects. Doménové rozhodnutí nepřebírají. Orchestrace koordinuje committed receipts a recovery, nikoli globální rollback.
Každý leaf doloží canonical_owner, policy_owner, storage_owner, lifecycle_owner, owner-issued public contract/version, consumer, exact actor/scope/permissions, required facts/currentness/completeness, revocation/failure a independent release boundary. Samostatný package není samostatný owner. Ověř independent build/start/restart/version skew/partial composition/provider outage: nezávislá oprávněná operation zůstane operable, dependent operation vrací typed non-success bez neoprávněného write/grantu. Ownership breach je finding i bez cyklu; legitimate reciprocal public calls pro různé operations/stages nejsou samy runtime recursion. Neodstraňovat business invariant ani security kvůli acyclic grafu.

## Cíl a rozsah
Dev/QA hlásí circular dependencies v main i demu. Rozlišit package/import/build, Effect Layer/init, intrinsic activation, runtime recursion, business prerequisite, SQL lock, event/retry/recovery a release/drain cykly od legitimních reciprocal operations, unavailable providers, config a shared failure domain. Přípravně pozorované manifest hrany Privacy↔Party, Privacy↔CCC, Privacy↔Symmy a CCC↔Cart; dřívější SCC zahrnoval 9 verticals. Rebaseline povinný; nejde o runtime proof. Pokrýt 23 původních oblastí, navíc profile reconciliation, Payment Term retirement, Promotion/Tax/Shipping a Portal enrollment/repeat cart. CTRL/ARCH řídí analýzu. Priority jsou audit routing, ne product execution gates ani confirmed severity.

## Textový strom (bez nativních relations)
| ID | Issue | Priorita | Leaves | Cases |
|---|---|---|---:|---:|
| CTRL-01 | [#40 — Preflight, source authority, baseline a RLM matice](https://github.com/TechsioCZ/ontos-analysis/issues/40) | P0 | 8 | 6 |
| ARCH-01 | [#41 — Úplný vícevrstvý dependency graph, SCC a reprodukce](https://github.com/TechsioCZ/ontos-analysis/issues/41) | P0 | 9 | 7 |
| ARCH-02 | [#42 — Skutečné MicroVertical ownership, public seams a nezávislý release](https://github.com/TechsioCZ/ontos-analysis/issues/42) | P0 | 9 | 7 |
| ID-01 | [#43 — První import osoby, Party identity a Retail profile](https://github.com/TechsioCZ/ontos-analysis/issues/43) | P0 | 7 | 6 |
| ID-02 | [#44 — První firma, IČO, Counterparty a B2B profil](https://github.com/TechsioCZ/ontos-analysis/issues/44) | P0 | 7 | 6 |
| ID-03 | [#45 — Párování, deduplikace a rozhodnutí o shodě](https://github.com/TechsioCZ/ontos-analysis/issues/45) | P1 | 7 | 6 |
| ID-04 | [#46 — Opravy identity, kontakty, adresy a exporty](https://github.com/TechsioCZ/ontos-analysis/issues/46) | P1 | 7 | 6 |
| ID-05 | [#99 — Profile reconciliation, alias/merge, grants a nezbytné in-case transitions](https://github.com/TechsioCZ/ontos-analysis/issues/99) | P0 | 7 | 6 |
| PRIV-01 | [#92 — Consent withdrawal, Privacy Notice a přístup před vlastním acknowledgement](https://github.com/TechsioCZ/ontos-analysis/issues/92) | P1 | 7 | 6 |
| PRIV-02 | [#93 — DSR, retention, Legal Hold a Privacy Measure execution](https://github.com/TechsioCZ/ontos-analysis/issues/93) | P1 | 7 | 6 |
| CRT-02 | [#102 — Portal enrollment, B2B pozvánka, Guest context a opakování nákupu](https://github.com/TechsioCZ/ontos-analysis/issues/102) | P1 | 7 | 6 |
| CAT-01 | [#47 — První Product a explicitní Variant bez readiness cyklu](https://github.com/TechsioCZ/ontos-analysis/issues/47) | P0 | 7 | 6 |
| CAT-02 | [#48 — Produktový batch: varianty, kategorie, ceny, sklad a readiness pořadí](https://github.com/TechsioCZ/ontos-analysis/issues/48) | P0 | 7 | 6 |
| PRC-01 | [#57 — Import ceníků, Price Groups a zákaznických cen](https://github.com/TechsioCZ/ontos-analysis/issues/57) | P0 | 7 | 6 |
| INV-01 | [#58 — První Stock Item, binding a první import zásob](https://github.com/TechsioCZ/ontos-analysis/issues/58) | P0 | 7 | 6 |
| ASR-01 | [#60 — Sortiment, Customer Groups, členství a first rule](https://github.com/TechsioCZ/ontos-analysis/issues/60) | P1 | 7 | 6 |
| INT-01 | [#62 — Obnova jobů, lost ACK, retry a reconciliation bez cyklického recovery](https://github.com/TechsioCZ/ontos-analysis/issues/62) | P0 | 7 | 6 |
| MKT-01 | [#64 — Market bootstrap, Storefront a purchasing context](https://github.com/TechsioCZ/ontos-analysis/issues/64) | P0 | 7 | 6 |
| PRC-02 | [#66 — Currency Support, Price Group resolution a Pricing purchase context](https://github.com/TechsioCZ/ontos-analysis/issues/66) | P0 | 8 | 7 |
| CRT-01 | [#68 — Cart, Quotation, purchase proposal, limits a approval staging](https://github.com/TechsioCZ/ontos-analysis/issues/68) | P0 | 7 | 6 |
| CAT-03 | [#69 — Catalog lifecycle, Variant/Package změny a otevřené Carts](https://github.com/TechsioCZ/ontos-analysis/issues/69) | P1 | 7 | 6 |
| AVL-01 | [#71 — Availability, Stock evidence, reservation a Delivery context](https://github.com/TechsioCZ/ontos-analysis/issues/71) | P0 | 7 | 6 |
| ORD-01 | [#91 — Order preparation, Pricing confirmation, Payment a commitment proof](https://github.com/TechsioCZ/ontos-analysis/issues/91) | P0 | 8 | 7 |
| MKT-02 | [#94 — Market retirement, reference cleanup a recovery](https://github.com/TechsioCZ/ontos-analysis/issues/94) | P1 | 7 | 6 |
| PAY-01 | [#100 — Payment Term Catalog, CCC entitlement a retirement](https://github.com/TechsioCZ/ontos-analysis/issues/100) | P1 | 7 | 6 |
| PRM-01 | [#101 — Pricing, Promotion, Tax, doprava a payable bez monetary cycle](https://github.com/TechsioCZ/ontos-analysis/issues/101) | P1 | 7 | 6 |
| CORE-01 | [#95 — První Tenant, administrátor, workload a SpiceDB bootstrap](https://github.com/TechsioCZ/ontos-analysis/issues/95) | P0 | 7 | 6 |
| CORE-02 | [#96 — Composition, activation, operation requirements, Shell/BFF routing](https://github.com/TechsioCZ/ontos-analysis/issues/96) | P0 | 8 | 7 |
| CORE-03 | [#97 — Sdílený Outbox worker host, failure isolation a samostatný start](https://github.com/TechsioCZ/ontos-analysis/issues/97) | P0 | 7 | 6 |
| CORE-04 | [#98 — Composition drain, admission, seal, migrations a dokončení accepted work](https://github.com/TechsioCZ/ontos-analysis/issues/98) | P0 | 8 | 7 |
| CTRL-02 | [#103 — Konsolidace nálezů, fix handoff, nezávislé review a show-me report](https://github.com/TechsioCZ/ontos-analysis/issues/103) | P0 | 9 | 8 |
Textový parent a tabulka pouze navigace; nativní parent/sub-issue relations nevytvářet.

## Metodická provenience a authority
- [Říjen — audit/2026-10-a-b-to-c-e2e, initial prompt](https://github.com/TechsioCZ/ontos-analysis/blob/7e196636ae505c5f478ea6351344b2fa93cc920f/initial%20prompt.md): analysis-only, immutable source, native tests v izolaci, source/issue/PR snapshots, evidence a bounded orchestration.
- [Listopad — C→D prompt](https://github.com/TechsioCZ/ontos-analysis/blob/510b666c0cad9b08f3dbf9546fafb65b5efd5bb8/initial%20prompt%20november.md), [zachovaný podklad](https://github.com/TechsioCZ/ontos-analysis/blob/510b666c0cad9b08f3dbf9546fafb65b5efd5bb8/audit-reference/initial-prompt-2026-11-12.md), [#1](https://github.com/TechsioCZ/ontos-analysis/issues/1), [PO dodatek](https://github.com/TechsioCZ/ontos-analysis/issues/1#issuecomment-6954335915): actual analysis HEAD, pre-freeze harness maintenance, E2E-first, truthful evidence, DEV/manual separation a stop.
- [Privacy audit PROCESS](https://github.com/TechsioCZ/ontos-analysis/blob/661c5dc85e730d72b8fed7ca6f0fdcc0e7ed48d1/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md) a [prompt](https://github.com/TechsioCZ/ontos-analysis/blob/661c5dc85e730d72b8fed7ca6f0fdcc0e7ed48d1/initial-prompt-privacy-tenant-controls.md): explicitní repo roles, leaf ownership, repair proposals v analysis, no demo gate.
- [show-me SKILL](https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md) přečten při přípravě.
Nepřebírat historické run/session IDs, 8 roots/60 findings, scoped C17 DEV exception, staré sandbox/cloud permissions ani původní preflight-only STOP. Tento nový program po explicitním spuštění operátorem zahrnuje celý strom. Návrhy oprav jsou autorizovány v analysis, nikoli implementace produktu. Neaktivovat projektové přílohy bez explicitního souhlasu.
Autorita: explicitní PO rozhodnutí a konkrétní scoped supersession, živá roadmapa [#253](https://github.com/TechsioCZ/ontos/issues/253), relevantní issues/komentáře, accepted ADR/context. Přečíst Ontos AGENTS.md, app/AGENTS.md, docs/README.md, CONTEXT-MAP.md, relevantní app/docs. Kód a testy dokládají implementation reality; Closed/GOLD/Merged != acceptance, open PR != main. #1094/#1283/#1287/#1289/#1292/#1297, #1215/#1258/#327 jsou routing a prior evidence; rebaseline/dedup. NOW scope, TRACKING index, PARK/LATER pouze boundary a handoff; žádná změna labels, new capabilities ani implicitní unpark. Analysis issues nejsou product implementation authorization.

## Process a DoD
CTRL-01 actual baseline/preflight → konečné ARCH/feature batches (max 4 včetně reviewerů) → CTRL-02 review, dedup, report a seal. Handoff refs nejsou hard waits. Jeden primary pass, independent critical review, max jedno targeted supplement a jeden technical resume; dva pokusy bez progress stop. E2E-first, existing tests isolated disposable copy. Každý leaf source/symbol/condition, owner boundary a disposition; každý finding exact closed path nebo non-cycle, affected features, root cause, proposed file/symbol/contracts/migrations/rollout/acceptance a evidence. Analysis SEALED/BLOCKED != product PASS/FAIL/NOT_RUN. Demo non-gating, no demo access; žádné product writes/closure. Podrobnosti závazně PROCESS.md.
