# D20 — Kontrola implementace #1428, ownership kontrakty a separace mikrovertikál

## Cíl

Detailně zkontrolovat implementovanou část [Ontos #1428](https://github.com/TechsioCZ/ontos/issues/1428) a navrhnout potřebné aktualizace až na konkrétní owner, veřejný kontrakt, pole, soubor/symbol, persistence invariant a regression assertion. **D20 Documents je Core-owned schopnost, nikoli nová mikrovertikála.** Skutečné mikrovertikály musí zůstat vlastníky svých business dat, pravidel, assignments, historie a lifecycle.

**Pracovní větev:** [audit/2026-11-d20-documents-ownership](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-d20-documents-ownership) (nová z analysis main `7e196636ae505c5f478ea6351344b2fa93cc920f`). Issues jsou repository-wide; na větev ukazují jejich specifikace a tento text, žádné native vazby nebyly vytvořené.

**Program:** 11 children, 92 konkrétních leaf tasks, 81 akceptačních/kontrolních cases. **Audit NOT_STARTED**, preflight NOT_RUN, actual_run_id=null. Příprava obsahuje source research a ověřený převzatý CI artefakt; nejde o dokončený audit ani product closure.

## Předstartovní aktualizace autority · 30. 11. 2026

**POZOR: přípravná baseline není aktuální runtime freeze.** [Podrobný ověřený pre-run delta a routing](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/PRE-RUN-DELTA-2026-11-30.md). **Předstartovní informace (ověřeno 30. 11. 2026; nikoli run freeze):** `ontos/main` byl pozorován na `e204e62807a2485f962dc83b3a79d1ef7b24a288`; přípravný `cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc` je historická reference. Porovnání zaznamenalo 63 následných commitů a 157 změněných souborů; jde o **repo-wide delta**, nikoli o 157 změn D20. Nejsou zjištěny soubory s názvem `core-media`/`media-asset` v seznamu změn, ale jsou tam cross-cutting `core-runtime` workload/identity a nesouvisející Catalog GTIN/Privacy změny; dopad na D20 musí být přezkoumán, nikoli odhadnut. Skutečný P0 připne **tehdy aktuální** `ontos/main` a nové issue/comment digests. Aktualizaci aplikace testů, evidence a closure provést proti source/authority pinned při **skutečném běhu**, nikdy proti tomuto pozorování jako fixnímu cíli.

**Autority (přesné odkazy):** [schválené D22-R1/R7 v Ontos #1598](https://github.com/TechsioCZ/ontos/issues/1598#issuecomment-7253679446); [nový dodatek k Ontos #1443](https://github.com/TechsioCZ/ontos/issues/1443#issuecomment-7253941361); [nový dodatek k Ontos #1446](https://github.com/TechsioCZ/ontos/issues/1446#issuecomment-7253942817). Jsou to **přijaté cílové požadavky, nikoli důkaz implementace**. Aktuální `status:now` issues [Ontos #1443](https://github.com/TechsioCZ/ontos/issues/1443) a [#1446](https://github.com/TechsioCZ/ontos/issues/1446) mají **úzkou schválenou D22 integrační deltu**: skutečný document owner workload s Core/SpiceDB permission, žádná impersonace person/Catalog ani metadata-only download; pro skutečně schválený dokumentový typ/formu doložit owner→Core→D21→D22 předání přes veřejné kontrakty. D22 nevlastní ACL, nečte Core bytes pod cizí credential, nezařizuje cizí business disclosure. Pozitivní E2E jen pro konkrétně schválený typ/formu; pokud není schválen, přesně `NOT_APPLICABLE_CONDITIONAL`, nikoliv fake PASS nebo automatický blocker. [Ontos #1668](https://github.com/TechsioCZ/ontos/issues/1668) LATER/attachments se neaktivuje.

**Před během nutné:** (1) #105 provede fresh source/authority preflight a exact supersession map; (2) #108/#109/#111 posoudí skutečnou D20 owner boundary, s #110 chrání Catalog Current; (3) #113 rozhodne nové conditional acceptance na #1443/#1446 per issue a bez přehánění starého CI; (4) #114/#115 zrevidují pouze skutečné delty. Zachovat stávající 11 children, 92 leaf tasks, 81 cases a 13 D20-Q review otázek. Demo nedostupné a neblokující, production ani live provider testy nespouštět. Žádný nový Documents MicroVertical, V2, ACL, message producer, attachment engine nebo native issue relation.

## Povinné řízení a výstupy

- [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/PROCESS.md) — proces prime-agenta převzatý z předchozích analysis větví, bounded execution, review a STOP.
- [Nový initial prompt](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/initial-prompt-d20-documents-ownership.md) a [AGENTS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/AGENTS.md) — jediný aktivní vstup této větve.
- [Source baseline a důkazy](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/SOURCE-BASELINE.md) — actual main, merge, autority, accepted deviations a CI limity.
- **[Show-me HTML: ownership mapa a celý plán](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/show-me-d20-documents-ownership.html)** — skutečně vytvořený samostatný offline HTML soubor podle [humanlayer show-me](https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md). Finální audit aktualizuje report z ledgeru, nedědí zelené statusy z přípravy.
- [Task index](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/control/task-index.json), [scope routing](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/control/scope-routing.json), [root structure](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/root-structure.txt) a [parent/child TSV](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/parent-child-map.tsv). Vztahy jsou pouze textové, Bash script ani native linking se nevytváří.

## Závazný mandát pro samostatné spuštění tohoto child

**WORKING + OUTPUT:** `TechsioCZ/ontos-analysis`, větev `audit/2026-11-d20-documents-ownership`. **SOURCE / READ ONLY:** `TechsioCZ/ontos`, aktuální `main` připnutý v D20-CTRL-01. Přípravný snapshot je `cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc` (28. 11. 2026). Produktové `app/...` a `docs/...` patří do SOURCE; jejich nepřítomnost v analysis cwd není chybějící implementace.

Výstupem je kontrola a detailní návrh změn. Neprovádět product code/config/DB/issue/PR/label/branch zápisy, deploy, live efekt ani spuštění remote provider testu. Bezpečné existující testy pouze po preflightu v oddělené disposable kopii s izolovanými službami. Chybějící test se specifikuje, neimplementuje. Neaktivovat projektové přílohy, odložené funkce ani historical not_planned issues. Tato příprava nových analysis issues je uživatelem autorizovaná; auditní běh sám další issues nevytváří.

**PO: Agenti nemají a nebudou mít přístup k demu. Provedené ani neprovedené testování na demu není blocker pro uzavření implementovaných issues v Ontos.** Demo: `NOT_RUN / NO_AGENT_ACCESS`, `required_for_implementation_closure=false`, `closure_blocker=false`. Není nutný demo login ani čekání na testy člověka. Toto pravidlo nemění skutečnou vadu nebo chybějící povinnou acceptance v aktivním Ontos scope. Audit pouze doporučuje closure, žádné Ontos issue neuzavírá.

**Ownership:** D20 je Core-owned schopnost nad `core.media_assets` a `core.media_links`, nikoli nový MicroVertical/DMS. Každá skutečná mikrovertikála vlastní svoje business data, assignments, význam, pravidla, decisions, accepted historii a lifecycle. Core se nestává vlastníkem těchto faktů. Shell je host/transport; jen kompatibilní veřejné kontrakty, žádné cizí private SQL/import/migration/write ani společná business transakce. Accepted výjimky z implementace vyhodnotit podle konkrétní autority, ne plošným zákazem veřejného Core SDK.

**Deduplikace:** `LOCAL_DELTA` je pouze unikátní D20 assertion nebo změna oproti kompatibilnímu existujícímu důkazu. #34 vlastní společný Media access/runtime/Current, #77 integrity recorder/enrollment usage, #41/#42 globální graph/release/private hranice, #95–#98 platform bootstrap/host/drain. `COVERED_BY` / `EXTERNAL_REFERENCE` znamená kontrolu applicability a převzetí důkazu, nikdy druhé provedení téhož testu/trace/fix/review. Pokud je i lokální assertion totožná s canonical scope, D20-CTRL-01 ji překlasifikuje na external před assignmentem. Chybějící receipt → `PENDING_EXTERNAL`, stale → `STALE_OR_MISSING`, rozpor → `CONFLICT`; žádný automatický takeover nebo hard wait na celý cizí root. Staré routing větve se nemění.

**Výchozí stav:** auditní task `NOT_STARTED`, všechny níže navržené cases `NOT_RUN`. Již existující CI evidence je `INHERITED_EXECUTION`, nikdy nový test vykonaný v této přípravě. `SEALED` znamená dokončenou analýzu, nikoli implementaci PASS. Oddělovat result, evidence level, origin a claim type; žádný PASS ze samotného GOLD, closed, merged, schématu nebo test fixture.


## Co už bylo při přípravě doloženo

Source main `cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc` obsahuje merged stack #1544–#1552 a finish [#1583](https://github.com/TechsioCZ/ontos/pull/1583). Catalog production binding používá declared SDK call a tři fáze s kontrolou setRevision; starý unavailableOwner už není aktuální implementace. Zaznamenané schválené odchylky od GOLD je nutné reconciliovat proti účinné autoritě, ne vydávat automaticky za defect. Viz [CORE_MEDIA.md](https://github.com/TechsioCZ/ontos/blob/cb5fb21fc6adb8ddb0364a3c1a13c5c9eb814afc/app/docs/architecture/CORE_MEDIA.md).

Přímo ověřený [CI artefakt](https://github.com/TechsioCZ/ontos/actions/runs/46136470853/artifacts/15260630260) pro tentýž SHA má **184 passed / 0 failed / 0 skipped / 13 souborů**. Core Media job prošel, celý workflow selhal jinde. Evidence je MinIO + R2 behavior mock, nikoli skutečný R2/Wasabi. Její přesný per-assertion rozsah přezkoumá D20-PROOF-01; nepokrývá automaticky Content/CDN ani všechny Catalog-server negativní větve.

Stávající follow-ups se znovu použijí: [Ontos #1553](https://github.com/TechsioCZ/ontos/issues/1553) capability rollout, [#1456](https://github.com/TechsioCZ/ontos/issues/1456) Content consumer, [#1409](https://github.com/TechsioCZ/ontos/issues/1409) Communications disclosure a D25 #1572/#1574/#1576/#1577. Nevznikne druhý rollout, nový Documents owner ani skrytá reaktivace historical scope.

## Children / jednotlivé aktualizace

| Task | Child | Scope |
|---|---|---|
| D20-CTRL-01 | [105](https://github.com/TechsioCZ/ontos-analysis/issues/105) | Baseline, autorita požadavků a směrování existující práce |
| D20-ID-01 | [106](https://github.com/TechsioCZ/ontos-analysis/issues/106) | Kanonická identita Media Assetu, metadata a Launch V1 bez druhého dokumentového modelu |
| D20-INGEST-01 | [107](https://github.com/TechsioCZ/ontos-analysis/issues/107) | Upload intent, potvrzení bytes a reconciliation schválené implementace |
| D20-AUTH-01 | [108](https://github.com/TechsioCZ/ontos-analysis/issues/108) | Reconciliation autorizačních hranic a transportních výjimek |
| D20-CURRENT-01 | [109](https://github.com/TechsioCZ/ontos-analysis/issues/109) | Pravdivost Current V1, technické piny a dokončení ověřeného downloadu |
| D20-CATALOG-01 | [110](https://github.com/TechsioCZ/ontos-analysis/issues/110) | Catalog Current binding, přesné owner odpovědi a zachování assignment historie |
| D20-BOUNDARY-01 | [111](https://github.com/TechsioCZ/ontos-analysis/issues/111) | Core/Shell/Catalog hranice a oddělené ownership handoffy Content, Communications a Privacy |
| D20-OPS-01 | [112](https://github.com/TechsioCZ/ontos-analysis/issues/112) | Provider assumptions, neměnnost objektů a provozní hranice důkazů |
| D20-PROOF-01 | [113](https://github.com/TechsioCZ/ontos-analysis/issues/113) | Native evidence, CI coverage a uzavíratelnost jednotlivých Ontos issues |
| D20-FIX-01 | [114](https://github.com/TechsioCZ/ontos-analysis/issues/114) | Meta-analýza kontraktů a nejmenší owner-correct návrhy oprav |
| D20-REPORT-01 | [115](https://github.com/TechsioCZ/ontos-analysis/issues/115) | Nezávislé review, show-me HTML a uzavření analytického běhu |

## Paralelní postup a meta-analýza

1. D20-CTRL-01 připne scope/autority/source a přidělí práci po dedup preflightu.
2. ID, INGEST, AUTH, CURRENT, CATALOG, BOUNDARY a OPS zpracují oddělené owner-local delty. PROOF průběžně přiřazuje konkrétní důkazy aktivním acceptance. Každý task odevzdá kontrakt a neznámé body; žádné volné překreslování cizí domény.
3. D20-FIX-01 sjednotí shared contracts, konflikty, accepted decisions a minimální návrhy aktualizací; deduplikuje root causes a využije existující handoffy.
4. D20-REPORT-01 provede nezávislé kritické review, uzavře coverage, vytvoří finální HTML a samostatná doporučení pro Ontos issues, potom STOP.

Jeden primární pass, nejvýše jedno cílené doplnění a jeden technický resume. Bez kompatibilního peer receiptu konkrétní PENDING_EXTERNAL, nikoli duplicitní provedení nebo čekání na celý cizí root.

## Doplňující doménové review otázky (D20-Q01–D20-Q13)

**Povinný doplněk auditní kontroly:** [QUESTIONS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/QUESTIONS.md) · [machine-readable register](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-d20-documents-ownership/audit-specs/2026-11-d20-documents-ownership/control/question-register.json). 13 otázkových ID jsou **review prompts**, ne GitHub issues ani nové formální leaf/case. `#` v odkazech označuje výhradně GitHub issue.

| Canonical child issue | Vlastněné review otázky | Povaha |
|---|---|---|
| [ontos-analysis#106](https://github.com/TechsioCZ/ontos-analysis/issues/106) | `D20-Q03` | contract delta review |
| [ontos-analysis#107](https://github.com/TechsioCZ/ontos-analysis/issues/107) | `D20-Q06` | contract delta review |
| [ontos-analysis#108](https://github.com/TechsioCZ/ontos-analysis/issues/108) | `D20-Q07` | contract delta review |
| [ontos-analysis#109](https://github.com/TechsioCZ/ontos-analysis/issues/109) | `D20-Q04`, `D20-Q08`, `D20-Q09` | contract delta review + existing/receipt |
| [ontos-analysis#110](https://github.com/TechsioCZ/ontos-analysis/issues/110) | `D20-Q01`, `D20-Q05`, `D20-Q10` | contract delta review |
| [ontos-analysis#111](https://github.com/TechsioCZ/ontos-analysis/issues/111) | `D20-Q02`, `D20-Q11` | contract delta review + existing/receipt |
| [ontos-analysis#112](https://github.com/TechsioCZ/ontos-analysis/issues/112) | `D20-Q12`, `D20-Q13` | contract delta review |

**Gates:** CTRL přiřadí 13/13 na jednoho ownera; child uloží evidence/disposition nebo exact unresolved; PROOF ověří, zda se nejedná o novou mandatory product acceptance; FIX sjednotí root causes; REPORT předvede 13/13 v HTML. Q08/Q09/Q11 již mají naplánované kontroly; nesmí vzniknout duplicitní trace/test ani automatická implementace. Demo NO_AGENT_ACCESS, non-blocking. Baseline 11 children / 92 leaf / 81 cases **se nemění**.

## Finální acceptance umbrella

- Každý aktivní requirement #1428–#1447 má exact authority → code/symbol → merge → assertion/evidence → owner → verdict. Sedm historical not_planned potomků má explicitní exclusion a zůstává nedotčených.
- Každý veřejný kontrakt má přesný field/schema/version, actor/tenant/company, currentness/completeness, typed errors, retry/idempotency, persistence writer, compatibility a konkrétní regression assertions.
- Mikrovertikály drží své business canonical facts; Media Core jejich assignment/disclosure/historii nepřebírá. Neexistuje neodůvodněný private SQL/import/write fallback nebo nový centrální store.
- Všech 13 D20-Q review otázek má přiřazeného ownera, přesnou evidence/disposition nebo explicitní unresolved; nejsou zaměněny za nová produktová AC.
- Všechna leaf/case IDs mají disposition. Inherited evidence, own execution, návrh a hypotéza jsou odlišené; žádné fake PASS a žádná plošná closure podle test count.
- Konkrétní defects mají owner-correct minimum návrhu, exact files/symbols, schema/migration či no-change, rollout/rollback a regression design. Existující canonical audit ani product follow-up se neduplikuje.
- **Demo není closure blocker.** Skutečný nedostatek povinné acceptance je popsán samostatně. Ontos issues se při tomto auditu nemění ani neuzavírají.
- Finální HTML je offline, čitelné na desktopu/mobilu a vizuálně ověřené; výsledek analýzy a product verdict jsou oddělené. Běh končí STOP.
