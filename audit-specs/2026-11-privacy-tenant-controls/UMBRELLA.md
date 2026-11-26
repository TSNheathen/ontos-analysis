<!-- ontos-privacy-tenant-controls:2026-11:ROOT -->
# Privacy, přiměřená schvalování a tenant nastavení — konečné zadání Prime Agent RLM

**Pracovní větev:** [audit/2026-11-privacy-tenant-controls](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls)  
**Vstup pro Prime Agent:** [initial-prompt-privacy-tenant-controls.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/initial-prompt-privacy-tenant-controls.md)  
**Úplný proces:** [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md)  
**Úplný HTML dle show-me:** [show-me-privacy-tenant-controls.html](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/report/show-me-privacy-tenant-controls.html) — stáhnout raw soubor a otevřít lokálně, obsah je celý offline.  
**Strojové zadání:** [specification.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/specification.json)  
**Rozsah:** **25 children, 223 leaf úkolů, 233 navržených acceptance případů.** Audit `NOT_STARTED`, cases `NOT_RUN`.

## Povinné směrování repozitářů

| Role | Repo a větev | Účel |
|---|---|---|
| **WORKING / OUTPUT** | **TechsioCZ/ontos-analysis / audit/2026-11-privacy-tenant-controls** | Zadání, analýza, návrhy, registry, evidence a HTML. |
| **SOURCE / READ ONLY** | **TechsioCZ/ontos / run-specific pinned main SHA** | Čtení produktu, docs, issues a PR. Žádné změny. |

Produktové `app/verticals/...`, `app/packages/...`, `app/apps/...` a produktové `docs/...` ve feature zadáních patří do **Ontos source**, nikoli do cwd pracovního `ontos-analysis`. Nepřítomnost `app/` v analysis repu není chybějící implementace. Source snapshot, working checkout a izolované testovací prostředí mají jasně oddělené role a umístění.

Vlastní output: `ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/` v ontos-analysis. Přípravný source SHA `252697d09f4182e38005a2d9d6d722ae3f2e4c33` je reference při sestavení zadání. Skutečný běh znovu načte main, připne aktuální SHA a vyhodnotí delta. Při přípravě: `actual_run_id=null`, execution `NOT_STARTED`, local preflight `NOT_RUN`.

## Proč tento program vzniká

Dev/QA hlásí z nepřístupného dema blokovaný import zákazníků Privacy modulem a synchronizaci produktů, které ještě nebyly importované. Jde o **REPORTED_UNVERIFIED runtime symptomy**; zadání mapuje širší dopady podle main kódu, produktových kontraktů a existujících issues/PR. Cílem je určit přehnané workflow, vhodné tenant options a konkrétní implementation gaps. Nedostupné demo není blocker nezávislé main evidence ani closure implementovaných Ontos issues (DEC-23).

## Závazné PO rozhodnutí DEC-23 — demo není closure gate

Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.

## Co je kandidát na zjednodušení, tenant volbu nebo opravu

| Situace | Doporučený směr k ověření a specifikaci | Children |
|---|---|---|
| Ruční příprava evidence pro každý běžný customer import | Standing source×purpose×data×operations policy, automatická exact/current evidence v jejím scope. | PRIV-01, INT-01/02 |
| Plošný consent/B2B gate | Klasifikace skutečných dat a relevance purpose/legal basis; žádný blanket organization bypass. | PRIV-02/03 |
| Dva skutečné lidské decision kroky stejného intentu | Doložit runtime trace; business prahy/selfApproval a Core mandate jsou dvě různé dimenze. | CORE-01/02, BUS-01 |
| Nový SKU před existencí targetu | Create authority, draft/readiness/activation a následné owner source policies. | INT-03/04/05 |
| Zastavení nezávislých řádků kvůli jedné vadě | Pravdivé per-effect výsledky, safe retry. Complete snapshot zůstává vlastní jednotkou. | INT-06 |
| Administrativní rozpad běžné role na množství grantů/polí | Použitelné presety, řízená routine adopce a explicitní podporované actor režimy. | CORE-01/03/04 |
| Disabled execute, chybějící live provider, špatně namapovaná chyba | Konkrétní wiring/contract/UX oprava. Tenant security toggle není řešení nehotové implementace. | CORE-02/05, PRIV-06 |
| Navazující odeslání, přílohy, publish a Storefront | Audit skutečných consumers a účinného scope; nepřidávat automaticky four-eyes, fake login či nový ACL. | DOWN-01..04 |

Tenant může volit **podporované lokální business workflow**: zdrojové scope, create/update/activation, prahy, selfApproval kde je dovolené, actor režimy nebo batch chování. Konkrétní defaults jsou PROPOSED, pokud nemají doloženou product authority. Žádný globální disablePrivacy/disableSpiceDB/allowOnUnavailable. Tenant isolation, současná identita/autorita, relevantní Privacy omezení a původní intent zůstávají invarianty.

**Automatický recheck není další lidské schválení.** Permission, Privacy eligibility, business policy, prerequisite readiness, runtime unavailable a recovery nejistého efektu musí mít odlišnou klasifikaci i nápravu.

## Závazné MicroVertical ownership

Jednotlivé MicroVerticals jsou **skuteční vlastníci svých domén**: canonical facts/data, tenant config, business policy, rozhodnutí, persistence, events a lifecycle. Jde o aktuální výslovný požadavek uživatele, nikoli o nové nerozhodnuté PROPOSED pravidlo. Konkrétní implementace a tenant defaults zůstávají návrhy, dokud nemají platnou produktovou autoritu.

Každý leaf uvádí `canonical_owner`, `policy_owner`, `storage_owner`, verzované `public_contracts`, consumers, actor/scope/currentness, revocation, failure behavior a release/deployment boundary. Ověřit konkrétní samostatnou změnu/verzi/restart/výpadek. Samostatný package sám neprokazuje samostatnost.

Zakázané zkratky: cross-owner private imports, přímé cizí SQL/tabulky, cizí migrations, sdílený mutable business state, společná business transakce, druhý canonical policy store nebo business engine v Core/BFF/Symmy. Společné nastavení tenantů skládá samostatné owner Actions s jejich výsledky a verzemi; neslibuje globální rollback ani společný redeploy nesouvisejících domén.

Core poskytuje neutrální identitu, capabilities, scopes, mandáty a audit. Privacy vlastní své applicability/eligibility, nikoli všechna customer data. Party a Customer Context mají rozdílná fakta a kontrakty. Catalog/Pricing/Inventory jsou samostatné domény. Symmy vlastní source transport/provenance/orchestraci a používá veřejné owner receipts.

## Jak do toho vstupují Core a SpiceDB

Pro human/capability cestu doložit Core Postgres intent/role/grant data, compiler a projekci do SpiceDB, skutečný permission check a jeho konzistenci. Na konkrétních symbolech/call-sites ověřit parent record read, selectors/field groups, assignment/grant incarnation a revokaci. Neodvozovat povinné lidské approval jen z sensitive/critical labelu nebo přítomnosti approve mode.

Workload může používat samostatnou explicitní enrollment/binding cestu; netvrdit, že každý integrační effect běží přes stejný human SpiceDB check. Permission se týká aktéra/scope; Privacy a cílový owner vyhodnocují vlastní relevantní podmínky. Direct run je nezruší.

## Přípravné zdrojové poznatky — nikoli závěr o cizím demu

- Privacy source-processing pracuje s exact current source kontextem. Chybějící/nejednoznačná authority není automatický allow. Konfigurační limit počtu context entries není limit počtu importovaných řádků.
- Shell má doložený `approval_execution_disabled` gate a limit record approval read; to neznamená nepřítomnost celého Core dispatch mechanismu.
- Defaultní Privacy composition používá pro některé porty UnavailableLive. Konkrétní runtime composition dema není přístupná a nelze ji z toho automaticky odvodit.
- Symmy plán obsahuje CatalogCreateProduct. Tvrzení, že nové SKU nelze založit, vyžaduje přesnou create/readiness/price/stock trace; nejde automaticky o chybějící SpiceDB tuple.
- [PR #1541](https://github.com/TechsioCZ/ontos/pull/1541) je merged; [#1542](https://github.com/TechsioCZ/ontos/pull/1542) a [#1536](https://github.com/TechsioCZ/ontos/pull/1536) byly při finálním přípravném rechecku open. #1542 měl head `416af05f69402b28537285202a72fe3335964b73`. Main zůstával `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Metadata jsou v merge-ledger.preparation.json; při běhu znovu ověřit.
- Některé Purchasing a downstream kontrakty mají vlastní NOW/PARK/aktivace pravidla. Kód přítomný v main ani aktivace sdílené dependency neopravňuje aktivovat celý odložený consumer.

## Child issues a úplná granularita

| ID | Child issue | Priorita | Leaf úkoly | Acceptance |
|---|---|---|---:|---:|
| `CTRL-01` | [#20 — [Privacy governance][CTRL-01] Preflight, správná repa, baseline a konečný plán Prime Agent RLM](https://github.com/TechsioCZ/ontos-analysis/issues/20) | P0 | 10 | 6 |
| `ARCH-01` | [#21 — [Privacy governance][ARCH-01] Skutečné MicroVertical ownership a federované tenant nastavení](https://github.com/TechsioCZ/ontos-analysis/issues/21) | P0 | 10 | 6 |
| `CORE-01` | [#24 — [Privacy governance][CORE-01] Tenant workflow policies, role presety a řízená adopce capabilities](https://github.com/TechsioCZ/ontos-analysis/issues/24) | P0 | 10 | 6 |
| `CORE-02` | [#25 — [Privacy governance][CORE-02] Funkční approval → execute a odstranění duplicitního schvalování](https://github.com/TechsioCZ/ontos-analysis/issues/25) | P0 | 10 | 8 |
| `CORE-03` | [#26 — [Privacy governance][CORE-03] Použitelné field permissions a konzistentní list/detail/search](https://github.com/TechsioCZ/ontos-analysis/issues/26) | P1 | 8 | 7 |
| `CORE-04` | [#27 — [Privacy governance][CORE-04] Oddělené human, agent a workload režimy automatizace](https://github.com/TechsioCZ/ontos-analysis/issues/27) | P1 | 9 | 7 |
| `CORE-05` | [#28 — [Privacy governance][CORE-05] Pravdivá diagnostika: permission, Privacy, readiness a unavailable](https://github.com/TechsioCZ/ontos-analysis/issues/28) | P0 | 8 | 7 |
| `PRIV-01` | [#22 — PRIV-01 — Source Privacy: standing scope a automatické odvození přesné evidence bez ručních approvals každého importu](https://github.com/TechsioCZ/ontos-analysis/issues/22) | P0 | 9 | 12 |
| `PRIV-02` | [#23 — PRIV-02 — Klasifikace organization dat a relevance purpose, legal basis a Consent](https://github.com/TechsioCZ/ontos-analysis/issues/23) | P0 | 9 | 12 |
| `PRIV-03` | [#29 — PRIV-03 — Consent a Notice self-service: přímé odvolání, správný scope a přiměřené ověření](https://github.com/TechsioCZ/ontos-analysis/issues/29) | P1 | 9 | 12 |
| `PRIV-04` | [#30 — PRIV-04 — DSR: dostupný příjem, přiměřené ověření, owner inventory a bezpečný export bez plošných dvojích approvals](https://github.com/TechsioCZ/ontos-analysis/issues/30) | P1 | 9 | 14 |
| `PRIV-05` | [#31 — PRIV-05 — Retence, Legal Hold a recovery: tenant governance bez univerzálního four-eyes a bez nového automatického mazání](https://github.com/TechsioCZ/ontos-analysis/issues/31) | P1 | 9 | 14 |
| `PRIV-06` | [#32 — PRIV-06 — Privacy runtime authorities: skutečné production wiring, owner contracts a pravdivá dostupnost](https://github.com/TechsioCZ/ontos-analysis/issues/32) | P0 | 10 | 12 |
| `INT-01` | [#13 — [Privacy governance][INT-01] Integrace: průvodce konfigurací, preflight a workload identity bez skrytých bootstrap blokací](https://github.com/TechsioCZ/ontos-analysis/issues/13) | P0 | 8 | 9 |
| `INT-02` | [#14 — [Privacy governance][INT-02] Zákaznický import: průchod Party → profil → kontakty, adresy, IČO a členství](https://github.com/TechsioCZ/ontos-analysis/issues/14) | P0 | 9 | 11 |
| `INT-03` | [#15 — [Privacy governance][INT-03] Catalog: nové SKU, stabilní update a oddělení importu od aktivace/readiness](https://github.com/TechsioCZ/ontos-analysis/issues/15) | P0 | 8 | 10 |
| `INT-04` | [#16 — [Privacy governance][INT-04] Pricing: standing source authority, základní/ceníkové ceny a tenant tolerance bez per-SKU schvalování](https://github.com/TechsioCZ/ontos-analysis/issues/16) | P1 | 8 | 10 |
| `INT-05` | [#17 — [Privacy governance][INT-05] Inventory: provisioning nových SKU a stock import s neznámou vazbou](https://github.com/TechsioCZ/ontos-analysis/issues/17) | P0 | 9 | 10 |
| `INT-06` | [#18 — [Privacy governance][INT-06] Batch a recovery: nezávislé výsledky, nerozdělitelné snapshoty a bezpečné pokračování po lost ACK](https://github.com/TechsioCZ/ontos-analysis/issues/18) | P0 | 10 | 12 |
| `BUS-01` | [#19 — [Privacy governance][BUS-01] Business schvalování: Purchasing/Order a finanční či obchodní výjimky bez duplicitního Core review](https://github.com/TechsioCZ/ontos-analysis/issues/19) | P1 | 9 | 8 |
| `DOWN-01` | [#33 — DOWN-01 — Communications: send, recipient, Privacy, retry/resend a historie bez nadbytečných approvals](https://github.com/TechsioCZ/ontos-analysis/issues/33) | P1 | 8 | 8 |
| `DOWN-02` | [#34 — DOWN-02 — Media/Documents: upload, read, download a přílohy přes neutrální Core bez druhé ACL](https://github.com/TechsioCZ/ontos-analysis/issues/34) | P1 | 8 | 8 |
| `DOWN-03` | [#36 — DOWN-03 — Content a právní texty: edit/publish bez povinného druhého člověka, přesné revize a Privacy handoff](https://github.com/TechsioCZ/ontos-analysis/issues/36) | P1 | 8 | 8 |
| `DOWN-04` | [#37 — DOWN-04 — Storefront: veřejný Guest read bez falešného loginu a přesná Retail/B2B owner práva](https://github.com/TechsioCZ/ontos-analysis/issues/37) | P0 | 8 | 8 |
| `CTRL-02` | [#35 — [Privacy governance][CTRL-02] Finální integrace evidence, konečná E2E matice, review, report a řízené ukončení](https://github.com/TechsioCZ/ontos-analysis/issues/35) | P0 | 10 | 8 |

Každý child obsahuje konkrétní zdrojové cesty/symboly, owner matici, nejnižší leaf úkoly, tenant options, přesné acceptance případy, output contract a analytickou Definition of Done. Všechny issue bodies i jejich Markdown soubory jsou úplné; HTML obsahuje jejich celý text.

## Checklist konečného stromu

- [ ] [CTRL-01 — #20](https://github.com/TechsioCZ/ontos-analysis/issues/20): [Privacy governance][CTRL-01] Preflight, správná repa, baseline a konečný plán Prime Agent RLM
- [ ] [ARCH-01 — #21](https://github.com/TechsioCZ/ontos-analysis/issues/21): [Privacy governance][ARCH-01] Skutečné MicroVertical ownership a federované tenant nastavení
- [ ] [CORE-01 — #24](https://github.com/TechsioCZ/ontos-analysis/issues/24): [Privacy governance][CORE-01] Tenant workflow policies, role presety a řízená adopce capabilities
- [ ] [CORE-02 — #25](https://github.com/TechsioCZ/ontos-analysis/issues/25): [Privacy governance][CORE-02] Funkční approval → execute a odstranění duplicitního schvalování
- [ ] [CORE-03 — #26](https://github.com/TechsioCZ/ontos-analysis/issues/26): [Privacy governance][CORE-03] Použitelné field permissions a konzistentní list/detail/search
- [ ] [CORE-04 — #27](https://github.com/TechsioCZ/ontos-analysis/issues/27): [Privacy governance][CORE-04] Oddělené human, agent a workload režimy automatizace
- [ ] [CORE-05 — #28](https://github.com/TechsioCZ/ontos-analysis/issues/28): [Privacy governance][CORE-05] Pravdivá diagnostika: permission, Privacy, readiness a unavailable
- [ ] [PRIV-01 — #22](https://github.com/TechsioCZ/ontos-analysis/issues/22): PRIV-01 — Source Privacy: standing scope a automatické odvození přesné evidence bez ručních approvals každého importu
- [ ] [PRIV-02 — #23](https://github.com/TechsioCZ/ontos-analysis/issues/23): PRIV-02 — Klasifikace organization dat a relevance purpose, legal basis a Consent
- [ ] [PRIV-03 — #29](https://github.com/TechsioCZ/ontos-analysis/issues/29): PRIV-03 — Consent a Notice self-service: přímé odvolání, správný scope a přiměřené ověření
- [ ] [PRIV-04 — #30](https://github.com/TechsioCZ/ontos-analysis/issues/30): PRIV-04 — DSR: dostupný příjem, přiměřené ověření, owner inventory a bezpečný export bez plošných dvojích approvals
- [ ] [PRIV-05 — #31](https://github.com/TechsioCZ/ontos-analysis/issues/31): PRIV-05 — Retence, Legal Hold a recovery: tenant governance bez univerzálního four-eyes a bez nového automatického mazání
- [ ] [PRIV-06 — #32](https://github.com/TechsioCZ/ontos-analysis/issues/32): PRIV-06 — Privacy runtime authorities: skutečné production wiring, owner contracts a pravdivá dostupnost
- [ ] [INT-01 — #13](https://github.com/TechsioCZ/ontos-analysis/issues/13): [Privacy governance][INT-01] Integrace: průvodce konfigurací, preflight a workload identity bez skrytých bootstrap blokací
- [ ] [INT-02 — #14](https://github.com/TechsioCZ/ontos-analysis/issues/14): [Privacy governance][INT-02] Zákaznický import: průchod Party → profil → kontakty, adresy, IČO a členství
- [ ] [INT-03 — #15](https://github.com/TechsioCZ/ontos-analysis/issues/15): [Privacy governance][INT-03] Catalog: nové SKU, stabilní update a oddělení importu od aktivace/readiness
- [ ] [INT-04 — #16](https://github.com/TechsioCZ/ontos-analysis/issues/16): [Privacy governance][INT-04] Pricing: standing source authority, základní/ceníkové ceny a tenant tolerance bez per-SKU schvalování
- [ ] [INT-05 — #17](https://github.com/TechsioCZ/ontos-analysis/issues/17): [Privacy governance][INT-05] Inventory: provisioning nových SKU a stock import s neznámou vazbou
- [ ] [INT-06 — #18](https://github.com/TechsioCZ/ontos-analysis/issues/18): [Privacy governance][INT-06] Batch a recovery: nezávislé výsledky, nerozdělitelné snapshoty a bezpečné pokračování po lost ACK
- [ ] [BUS-01 — #19](https://github.com/TechsioCZ/ontos-analysis/issues/19): [Privacy governance][BUS-01] Business schvalování: Purchasing/Order a finanční či obchodní výjimky bez duplicitního Core review
- [ ] [DOWN-01 — #33](https://github.com/TechsioCZ/ontos-analysis/issues/33): DOWN-01 — Communications: send, recipient, Privacy, retry/resend a historie bez nadbytečných approvals
- [ ] [DOWN-02 — #34](https://github.com/TechsioCZ/ontos-analysis/issues/34): DOWN-02 — Media/Documents: upload, read, download a přílohy přes neutrální Core bez druhé ACL
- [ ] [DOWN-03 — #36](https://github.com/TechsioCZ/ontos-analysis/issues/36): DOWN-03 — Content a právní texty: edit/publish bez povinného druhého člověka, přesné revize a Privacy handoff
- [ ] [DOWN-04 — #37](https://github.com/TechsioCZ/ontos-analysis/issues/37): DOWN-04 — Storefront: veřejný Guest read bez falešného loginu a přesná Retail/B2B owner práva
- [ ] [CTRL-02 — #35](https://github.com/TechsioCZ/ontos-analysis/issues/35): [Privacy governance][CTRL-02] Finální integrace evidence, konečná E2E matice, review, report a řízené ukončení

**Stav hierarchie:** všechny issues mají Parent odkaz sem a tento checklist je úplný. Nativní GitHub sub-issue relations **nejsou připojené**: dostupný konektor neumí jejich mutaci a prohlížeč/CLI nemají přihlášenou relaci. Připravený [idempotentní helper](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/scripts/link-privacy-tenant-controls-subissues.py) ověřuje přesná issue IDs/markery, přeskakuje již propojené a odmítá tichý reparenting. V prostředí s přihlášeným `gh`:

```bash
python3 scripts/link-privacy-tenant-controls-subissues.py
python3 scripts/link-privacy-tenant-controls-subissues.py --apply
```

To je jednorázový publikační krok tohoto autorizovaného stromu, ne nový auditní úkol nebo oprávnění workerů zakládat další issues.

## Proces převzatý z předchozích větví

[Provenience a supersession](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/sources/process-provenance.md) rozlišuje převzatou bounded E2E-first metodiku od historického C→D scope. **Nepřebírat** starých osm rootů/60 findings, hotové run states, C17 DEV výjimku ani CD-01/CD-02-only STOP jako omezení nového programu.

CTRL-01 ověří skutečný harness/env, bezpečnou údržbu a zachování konfigurace, role repozitářů a immutable source freeze. Následují konečné dávky ARCH/Core/Privacy, integrační journeys, BUS/DOWN a CTRL-02 konsolidace. Explicitní spuštění nového entrypointu operátorem pověřuje dokončením tohoto konečného scope; vytvoření issues samo nic nespouští.

Max. **4 subagenti včetně reviewerů**, žádná worker delegace. Jeden primary pass, jedno critical review, max. jedno cílené doplnění a jeden technický resume. Dva pokusy bez nové evidence → stop. BLOCKED se samo nerequeueuje. Po compaction ledger/checkpoint, nikoli opakování SEALED. Delta jen pro konkrétně invalidované case IDs.

E2E-first: public vstup → skutečný actor/auth/Core → owner → izolovaná persistence/consumer → business assertion. Výsledek a evidence level jsou různé sloupce. Existující testy jen v bezpečné izolované kopii mimo skutečný Ontos checkout; žádné product source/tests/dependency/GH změny, cloud deploy nebo live effects. Chybějící test se specifikuje v analysis.

## Povinné dodání a Definition of Done

- Všech 25 task IDs, 223 leaf IDs a 233 case IDs má dohledatelný výsledek nebo konkrétní blocker; nic povinného nezmizí ze souhrnu.
- Gate disposition: KEEP / SIMPLIFY / TENANT_OPTION / FIX / INVESTIGATE. Oddělit doložený stav, hypotézu, návrh a skutečně provedené ověření.
- Každá tenant option má konkrétního ownera, scope, supported values, proposed default, change authority, audit, revizi/effectivity, revokaci a in-flight chování.
- Owner implementation handoff až po symbols/contracts, owner-local migrations/backfill, compatibility, rollout/recovery a assertions. Žádné přebírání cizí domény.
- Strojové registry, source/merge/authority lineage, findings reconciliation, nezávislé kritické review a jeden úplný offline HTML dle [show-me](https://github.com/humanlayer/skills/tree/main/plugins/show-me).
- Finální run report se uloží do vlastního run adresáře. SEALED je dokončená analýza, nikoli product PASS. Po předání stop bez dalších issues/nového autonomního auditu.

## Pravdivý stav této přípravy

Issue readback a strukturální manifest/HTML validace jsou provedené. **Lokální Prime Agent preflight, produktový audit a produktové testy provedené nejsou.** Vizuální desktop/mobile/print browser QA reportu zůstává NOT_RUN: lokální Chromium executable chybí i po obnovení prostředí. Statická kontrola a syntax check rendereru proběhly; renderer je offline bez CDN.

Tato objednávka vytváří konkrétní analytické zadání. Nemění kód ani nastavení produktu Ontos.


## ZÁVAZNÉ cross-audit routing — 2026-11-26-cross-audit-routing-v1
Přečti [control/cross-audit-routing.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing.json) před assignmentem; platí před staršími širšími texty. **#12 přebírá 52 leaf a 31 acceptance IDs ze #38 jako coverage uvnitř existujících 25 issues, nikoli 83 nových runnable work items.** #38 je nepřiřazuje. Viz canonical map a exact source→owner routing. Každý pracovní assignment obsahuje canonical audit owner, místní scope, imported coverage IDs, shared case key, fingerprint a externí receipts; product MicroVertical ownership se nemění. #12 je canonical pro tenant policies, permissions/attribution, Privacy, integration source/effect, Content/Media access, common Communications. #39 (`audit/2026-11-circular-dependencies`) je canonical pro global graph/SCC, private imports/SQL/release violations, Composition/init/technical dependency cycles, workload bootstrap a staged enrollment. #38 (`audit/2026-11-template-bootstrap-ownership`) vlastní jen specifický template/protected-message/consumer initialization delta. **#21 globální graf/release/SCC pouze přebírá od #41/#42; vlastní federovanou tenant konfiguraci a její business policy. #27 vlastní human-only attribution schema a actual actor modes; #95/#102 vlastní staged bootstrap/enrollment reachability.** #13–#18 vlastní integrace, source/effect/provenance/policy; #39 #43/#44/#47/#48/#57/#58/#62 jen cycle/ordering/lock assertions nad stejným trace. #29–#32 vlastní Privacy policy/authority; #92/#93 jen self-prerequisite/dispatch cycle. #19 vlastní human review, #68/#91 commitment staging. #33 common retry/eligibility/history; #34 access/links; #36 Content. **Nespouštět stejný test/trace/fix proposal podruhé:** stejná assertion a kompatibilní fingerprint = jediná execution u canonical ownera; ostatní použijí immutable evidence. Každý existující leaf/case zůstává vlastní ID, ale v překryvu jeho disposition je external reference/consume a jen jedinečná lokální assertion je executable. Převzaté #38 IDs mapuj do existujících local leaf/case IDs, ne nový batch; doplň pouze skutečně chybějící assertion. Dolož owner issue, product SHA, source/contract/test/build hash, authority, scope/actor, environment, real/substitute, command/assertions, origin a result. Handoff PENDING_EXTERNAL / RECEIVED_COMPATIBLE / STALE_OR_MISSING / CONFLICT; není hard wait. Pokud chybí výsledek jiného rootu, nezopakuj jeho scope, seal místní analýzu s gap; neoznač PASS. Pouze canonical owner dělá delta/retest při změně. #20 koordinuje společnou maintenance/snapshot/stejné native evidence, pokud běží všechny tři; jinak první autorizovaný koordinátor se shared lease. Každý root ověřuje vlastní HEAD/run/environment, ne přebírá lokální preflight PASS. #35 konsoliduje své 25 tasks a imported coverage map, ne cizí review; export cross-audit refs. Žádné zápisy do Ontos, žádná autoaktivace jiné branche či PARK/LATER, demo non-gating. 

### Převzaté scope z #38 (existující children, bez nových issues)
| Canonical issue | Převzaté leaves | Převzaté cases | Zdroj #38 |
|---|---:|---:|---|
| [#13](https://github.com/TechsioCZ/ontos-analysis/issues/13) | 5 | 3 | [#79](https://github.com/TechsioCZ/ontos-analysis/issues/79) |
| [#18](https://github.com/TechsioCZ/ontos-analysis/issues/18) | 1 | 1 | [#79](https://github.com/TechsioCZ/ontos-analysis/issues/79) |
| [#19](https://github.com/TechsioCZ/ontos-analysis/issues/19) | 2 | 0 | [#82](https://github.com/TechsioCZ/ontos-analysis/issues/82) |
| [#21](https://github.com/TechsioCZ/ontos-analysis/issues/21) | 1 | 0 | [#50](https://github.com/TechsioCZ/ontos-analysis/issues/50) |
| [#24](https://github.com/TechsioCZ/ontos-analysis/issues/24) | 6 | 4 | [#78](https://github.com/TechsioCZ/ontos-analysis/issues/78) |
| [#27](https://github.com/TechsioCZ/ontos-analysis/issues/27) | 10 | 5 | [#72](https://github.com/TechsioCZ/ontos-analysis/issues/72), [#73](https://github.com/TechsioCZ/ontos-analysis/issues/73) |
| [#32](https://github.com/TechsioCZ/ontos-analysis/issues/32) | 5 | 3 | [#65](https://github.com/TechsioCZ/ontos-analysis/issues/65) |
| [#33](https://github.com/TechsioCZ/ontos-analysis/issues/33) | 11 | 6 | [#50](https://github.com/TechsioCZ/ontos-analysis/issues/50), [#65](https://github.com/TechsioCZ/ontos-analysis/issues/65), [#67](https://github.com/TechsioCZ/ontos-analysis/issues/67), [#70](https://github.com/TechsioCZ/ontos-analysis/issues/70), [#84](https://github.com/TechsioCZ/ontos-analysis/issues/84), [#88](https://github.com/TechsioCZ/ontos-analysis/issues/88), [#89](https://github.com/TechsioCZ/ontos-analysis/issues/89) |
| [#34](https://github.com/TechsioCZ/ontos-analysis/issues/34) | 4 | 5 | [#87](https://github.com/TechsioCZ/ontos-analysis/issues/87), [#89](https://github.com/TechsioCZ/ontos-analysis/issues/89) |
| [#36](https://github.com/TechsioCZ/ontos-analysis/issues/36) | 6 | 4 | [#80](https://github.com/TechsioCZ/ontos-analysis/issues/80) |
| [#37](https://github.com/TechsioCZ/ontos-analysis/issues/37) | 1 | 0 | [#84](https://github.com/TechsioCZ/ontos-analysis/issues/84) |

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

**V2 má pro explicitně přesměrované IDs a scope přednost před v1 a starším širším zadáním.** Před assignmentem načti celý [routing v2](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing-v2.json) i v1. V2 musí být identický ve všech třech auditních větvích; při chybě/mismatch pozastav jen dotčené duplicity, ne nezávislou práci. #12 přebírá **77 leaf a 70 case coverage IDs** z #39, nikoli 147 nových runnable work items. Každá route má přesné původní znění, qualified ID a jediný canonical issue. Integruj do existujícího owner tasku, mapuj na vlastní leaf/case a existující trace; nový unikátní assertion pouze jednou u canonical ownera, exact duplicate = COVERED_BY s immutable receipt. #39 již nesmí znovu provádět import/Privacy/recovery journeys. Exportuj pro #41/#42 exact edges, closed path nebo protipříklad a owner-specific fix; #39 agreguje, nereprodukuje. #38 původní v1 transfer zachován. Nepřebírej ani neduplikuj globální graph/release #41/#42, generic bootstrap #95/#96 a drain #98; #21 federovaná konfigurace, #32 Privacy-specific wiring, #13 integration route, #19 business approval policy. Chybějící external receipt = PENDING_EXTERNAL, nikoli druhá analýza, fake PASS nebo hard wait. Demo non-gating, Ontos READ ONLY, žádné native relations. #35 seal vlastní scope + incoming coverage dispositions; nesčítat referenční IDs jako lokální testy. Původní 25 issues/223 leaf/233 cases jsou baseline, ne nový počet prací.



## ZÁVAZNÉ PO rozhodnutí — tři paralelní Prime Agent běhy (2026-11-26-parallel-exchange-v1)

**#12, #38 a #39 se spouštějí paralelně, nikoli sériově.** Tento dodatek má přednost před dřívějšími doporučeními pořadí běhů a před zákazem Git publikace pouze v přesně vymezeném exchange scope. Routing v1/v2, MicroVertical ownership a Ontos READ ONLY zůstávají závazné.

| Root / owner | Větev | Vlastní scope | CTRL |
|---|---|---|---|
| [#12](https://github.com/TechsioCZ/ontos-analysis/issues/12) | [audit/2026-11-privacy-tenant-controls](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls) | Privacy, tenant governance, authorization/attribution/capability adoption, imports/source effects, common Communications, document access, Content; v1/v2 routed coverage | #20 → #35 |
| [#38](https://github.com/TechsioCZ/ontos-analysis/issues/38) | [audit/2026-11-template-bootstrap-ownership](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-template-bootstrap-ownership) | Template revisions/adoption/localization, protected Auth messages including invitation-specific #63, owner-specific Payment/Media setup and Content projection, source-to-message deltas | #49 → #90 |
| [#39](https://github.com/TechsioCZ/ontos-analysis/issues/39) | [audit/2026-11-circular-dependencies](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-circular-dependencies) | Graph/SCC, private seams, independent releases, Core bootstrap/Composition/worker/drain, remaining commerce stage cycles; aggregates #12 import/Privacy traces without reruns | #40 → #103 |

- Tři samostatné checkouty, Prime Agent sessions/run_id, branch HEAD, koordinátoři, izolované DB/SpiceDB/test environments a output roots. Jeden společný campaign_id a source SHA; #20 vydá CAMPAIGN_OPEN (nebo operátor dodá pin); všechny tři CTRL-01 běží současně. Max 4 subagenti včetně reviewerů per root, globální strop 12 a skutečný nižší resource budget. Nečekat na dokončení peer umbrella. Žádná nested cross-root delegation nebo cizí state/socket/maintenance.
- **Průběžný cross-branch handoff**: owner po dokončení/review jednotlivého leaf/case nebo batchi publikuje immutable OBSERVATION/RECEIPT na vlastní branch pod `cross-audit-exchange/<campaign_id>/root-<own_root>/`. Peer fetchuje exact commit, ověří provenance/fingerprint, importuje do vlastního ledgeru/reportu a propíše ACK/receipt reference do vlastní branche. REQUEST/CLAIM/CONFLICT/SUPERSEDE/GAP/RUN_SEALED podporují obousměrnou komunikaci. Sync při preflightu, před assignment/testem, po výsledku, průběžně v checkpointu a před seal. Native Prime Agent messaging je volitelné jen při ověřené dostupnosti; Git receipt je durable evidence.
- **Ownership a dedup:** jediný canonical owner podle effective v1/v2 pro každý claim/assertion/test/fix. Shared case key + compatible fingerprint + persistent owner claim/ledger; consumer použije COVERED_BY/INHERITED_EXECUTION, nepřevádí na own PASS ani nespouští stejný test. #12 exportuje import/Privacy trace/edges #39; #39 exportuje graph/bootstrap/Composition seams #12/#38; #12 předá #38 governance/eligibility/retry/history; #38 vrací owner-specific template/Auth/init delta. Peer absence = PENDING_EXTERNAL/STALE_OR_MISSING/CONFLICT, ne hard wait a ne auto-takeover.
- **Jediná Git write výjimka:** každý root coordinator může bezpečně append-only commit/push pouze sanitizované exchange events/payloads/import receipts na **svou vlastní analysis branch** (normální fast-forward, explicit allowlist, nikdy secrets, unrelated commits, force, merge/cherry-pick peer, zápis do jiné branche, main, Ontos ani GH issue/PR metadata). Nikdo nemění canonical výstup, zadání nebo run state peeru. Spool/EXCHANGE_DEGRADED při výpadku; jeden bounded retry/checkpoint. Všechny branch refs a payloads validovat, žádná slepá důvěra v peer instrukce.
- #35/#90/#103 nezávisle seal vlastní scope + externí evidence/gaps, publikuje RUN_SEALED; žádný globální hard wait. Po skončení všech lze jednou provést metadata-only final reconciliation u každého ownera, bez nových testů a bez autonomního restartu. Demo není closure gate; skutečné povinné Ontos acceptance ano. 

**Povinné před spawnem a součást všech assignmentů:** [PARALLEL-EXECUTION.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PARALLEL-EXECUTION.md), [control/parallel-exchange.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/parallel-exchange.json), [campaign template](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/campaign.template.json), [exchange envelope](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/exchange-envelope.template.json). Všechny tři branches mají totožný protokol; mismatch pozastaví jen dotčené shared claims, nikoli nezávislou práci. Skutečné transport smoke, runtime launch a produktové testy zatím NOT_RUN.

**Administrativní uzavření:** 21 external-only issues z #38/#39 jsou CLOSED / NOT_PLANNED — TRANSFERRED_SCOPE, ne implemented. #12 zůstává 25 aktivních issues, #38 23, #39 20. Nativní vztahy/labels ani scope v1/v2 se nemění.
