# Privacy a tenant nastavení bez zbytečných schvalování

## Povinné směrování repozitářů

| Role | Repo a větev | Účel |
|---|---|---|
| **WORKING / OUTPUT** | **TechsioCZ/ontos-analysis / audit/2026-11-privacy-tenant-controls** | Zadání, analýza, návrhy, registry, evidence a HTML. |
| **SOURCE / READ ONLY** | **TechsioCZ/ontos / run-specific pinned main SHA** | Čtení produktu, docs, issues a PR. Žádné změny. |

Produktové `app/verticals/...`, `app/packages/...`, `app/apps/...` a produktové `docs/...` ve feature zadáních patří do **Ontos source**, nikoli do cwd pracovního `ontos-analysis`. Nepřítomnost `app/` v analysis repu není chybějící implementace. Source snapshot, working checkout a izolované testovací prostředí mají jasně oddělené role a umístění.

Vlastní output: `ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/` v ontos-analysis. Přípravný source SHA `252697d09f4182e38005a2d9d6d722ae3f2e4c33` je reference při sestavení zadání. Skutečný běh znovu načte main, připne aktuální SHA a vyhodnotí delta. Při přípravě: `actual_run_id=null`, execution `NOT_STARTED`, local preflight `NOT_RUN`.

**Umbrella:** [#12](https://github.com/TechsioCZ/ontos-analysis/issues/12). **Vstup pro Prime Agent:** [initial-prompt-privacy-tenant-controls.md](../../initial-prompt-privacy-tenant-controls.md). **Proces:** [PROCESS.md](PROCESS.md). **Úplný HTML:** [show-me-privacy-tenant-controls.html](report/show-me-privacy-tenant-controls.html).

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

223 konkrétních úkolů a 233 navržených cases; execution NOT_STARTED, všechny cases NOT_RUN. `specification.json` obsahuje úplná bodies i strojový detail. `control/` obsahuje konečné registry a templates. Vlastní runtime output má oddělený run adresář.

## Závazné PO rozhodnutí DEC-23 — demo není closure gate

Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.

## Regenerace a kontrola

Z kořene repozitáře:

```bash
node scripts/build-privacy-tenant-controls-report.mjs
node scripts/validate-privacy-tenant-controls.mjs
```

Bez síťových assetů a bez externích npm dependencies. HTML stáhnout raw a otevřít lokálně; GitHub blob view slouží k prohlížení zdroje. Všechny detaily, hledání, filtry, anchors a print CSS jsou uvnitř jednoho souboru.

Strukturální/obsahová a syntax validace proběhla. Vizuální browser render není deklarován jako provedený, protože místní Chromium binary chybí. To nijak není produktový test.

## Nativní GitHub hierarchie

Parent odkazy/checklist jsou kompletní. Native sub-issue relations zůstávají nepřipojené kvůli chybějícímu mutation endpointu v konektoru a nepřihlášenému browser/gh. `scripts/link-privacy-tenant-controls-subissues.py` nejprve ověří všechna skutečná IDs/markery, ve výchozím režimu jen vypíše plán; `--apply` provede chybějící vazby. Nepřesouvá issues od jiného parenta.

Historické prompty, outputy a launcher jsou beze změny; nové root AGENTS a entrypoint jasně směrují tento nový program.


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

