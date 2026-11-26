<!-- ontos-privacy-tenant-controls:2026-11:INT-01 -->

**Závazné PO rozhodnutí DEC-23 — demo není closure gate:** Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.

**Parent:** [ROOT #12](https://github.com/TechsioCZ/ontos-analysis/issues/12)
**Pracovní větev:** [audit/2026-11-privacy-tenant-controls](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls)
**Proces:** [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md)
**Stav auditního běhu:** NOT_STARTED. **Stav všech acceptance scénářů:** NOT_RUN.
**Evidence:** níže uvedené source reference jsou podklady ke specifikaci; nejsou výsledky E2E. Výsledky a odkazy na runtime důkazy se zapisují odděleně do evidence registry v task output adresáři.

## Závazné směrování repozitářů

- **Výstupní adresář:** `TechsioCZ/ontos-analysis:ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/INT-01/`; report.md, evidence registry a související podklady patří sem.

- **WORKING / OUTPUT:** TechsioCZ/ontos-analysis, v nové pracovní branch určené umbrella a CTRL-01. Veškeré návrhy, evidence registry a výsledky této práce patří sem.
- **SOURCE:** TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33 jako kontrolní baseline; aktuální read-only snapshot a jeho lokální mount poskytne CTRL-01. Ontos kód, konfiguraci, issues ani PR v rámci tohoto issue neměnit.

- Cesty app/... v evidence tabulkách jsou kvalifikované SOURCE lokátory. Chybějící app/ ve working repozitáři ontos-analysis není chybějící produktová implementace. Není-li source snapshot dostupný, označit přístupovou blokaci a nevymýšlet nález o absenci feature.
- Tvrdá závislost: CTRL-01 baseline. Ostatní handoff_dependencies jsou vstupy ke koordinaci, nikoliv zákaz zahájit tuto analýzu. Chybějící handoff označit explicitně a pokračovat v nezávislé práci.

## Účel a hranice práce

Vytvořit doložený návrh, jak tenant připraví integraci k běžnému importu bez ručního dohledávání skrytých workload bindings, owner schopností a Privacy kontextů. Správný API klíč dnes sám nedokazuje, že zákaznický či produktový job může přijmout vstup, spustit worker a dokončit navazující owner efekty. Výstupem tohoto issue je audit skutečného řetězce a konkrétní implementační zadání s ověřitelnou akceptací.

Práce v tomto issue smí měnit pouze analýzu a specifikaci v ontos-analysis. Ontos kód, konfigurace, issues a PR jsou pouze pro čtení. Níže uvedené testy jsou požadavky na důkaz v samostatně autorizovaném izolovaném prostředí; nejde o povolení měnit produkci. Bez přístupu k demu neprohlašovat příčinu jeho chyby za potvrzenou.

**Stav produktu:** navržené výchozí nastavení a tenant volby nejsou schválená PO rozhodnutí. Zachovat je jako návrhy do jejich konkrétního posouzení.

## Doložený výchozí stav a evidence

Kontrolní baseline: ontos/main commit 252697d09f4182e38005a2d9d6d722ae3f2e4c33. Před realizací ověřit aktuální main, stav PR, změněné soubory a skutečnou verzi testovaného runtime.

| ID | Autoritativní podklad | Co prokazuje |
|---|---|---|
| E1 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/ops/symmy-route-enrollment.ts`; SymmyRouteEnrollmentRequestSchema, symmyRouteInventoryOf, symmyEnrolledInventory, symmyOutstandingRefusals | Route inventář rozlišuje admission a owner operace; zákazníci potřebují company scope a alespoň jeden kompletní plán. |
| E2 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/services/symmy-worker-identity.service.ts`; symmyExecutionRegistration, SymmyWorkerIdentityLive | Worker používá registrovanou tenant system identitu, nikoliv uložený vstupní API klíč. |
| E3 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/services/symmy-job-worker.service.ts`; executeNewEffect, makeAdapterInput | Před novými efekty se kontroluje původní integration principal a canExecute. |
| E4 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/registered-workload-calls.ts`; `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/vertical.manifest.ts` | Deklarace owner volání a runtime závislosti se musí shodovat s enrollmentem. |
| E5 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/actions/admit-symmy-job.action.ts` | Admission vyžaduje api_key a integration principal; Privacy preflight předchází přijetí nového osobního vstupu. |

Související autority: [#1117](https://github.com/TechsioCZ/ontos/issues/1117), [#1118](https://github.com/TechsioCZ/ontos/issues/1118), [#1096](https://github.com/TechsioCZ/ontos/issues/1096). Při kontrolním čtení bylo [PR #1536](https://github.com/TechsioCZ/ontos/pull/1536) otevřené: zavádí governed enrollment tenant system principala. Jeho popis upozorňoval na samostatné owner workload bindings. Tento stav znovu ověřit přes PR metadata; popis ani testovací SQL nejsou důkaz produkčního self-service.

## Povinné oddělení microvertical vlastníků

| Vlastník | Jeho vlastní data, konfigurace a lifecycle | Povolené propojení |
|---|---|---|
| Core | Principals, credentials, workload identity a autorizační bindingy | Veřejné enrollment a authorization kontrakty. |
| Symmy | Route/source konfigurace, admission plán, job a per-effect receipts | Orchestrace deklarovaných owner Actions/Reads. |
| Privacy | Účely, eligibility a životní cyklus Privacy autorit | Veřejné aktuální rozhodnutí; kopie konfigurace v Symmy není autorita. |
| Party / Customer Context | Party identita / profily, adresy a zákaznická členství | Samostatné owner kontrakty a receipts. |
| Catalog / Pricing / Inventory | Product lifecycle a readiness / ceny a source authority / stock a provisioning policy | Každý owner vlastní také své nastavení, změny a ukončení policy. |

Jedna tenant obrazovka může připravit souhrnný setup, nesmí vytvořit centrální business policy store ani společnou transakci za více vlastníků. Každé volání musí nést veřejný moduleId, entrypointKey a schemaVersion a mít deklarovanou závislost. Zakázat private imports, přímé čtení či zápis cizích tabulek a kopírování owner pravidel do Symmy. Preflight je pozorování aktuálních veřejných schopností; autoritu drží původní owner.

## Požadovaný audit a návrh řešení

1. **INT-01-T01 — Zafixovat skutečně testovaný baseline.** Zapsat main SHA, dostupnou Ontos deployment revision, aktivní moduly a seznam zdrojů. Demo SHA/config pouze z již poskytnuté evidence; jejich absence není blocker ani důvod vyžádat přístup. U rozdílů označit kódovou změnu, migraci, runtime konfiguraci a dosud neověřenou domněnku. Nepřevést zastaralý text issue na aktuální blokaci.

2. **INT-01-T02 — Sestavit konečný inventář pro každou route.** Pro customers, products, customer groups, memberships, prices, stock a reads uvést požadované entrypointy, deklarace, owner moduly, principal druh, tenant/company scope, recovery reads a podmíněné závislosti. Závislost pouze na nepoužitém volitelném poli nesmí automaticky blokovat všechny ostatní requesty.

3. **INT-01-T03 — Oddělit identity a jejich životní cyklus.** Popsat integration principal, jeho API klíče, worker system principal, workload registrations a owner bindings. Vysvětlit kdo smí provést enrollment, kdo jeho ukončení, jak se prokáže aktivita a co zastaví novou práci. Rotace konkrétního API klíče nesmí být zaměněna s deaktivací původního principala.

4. **INT-01-T04 — Prověřit bootstrap mezeru.** Na čistém tenantovi doložit, které kroky existují jako skutečné veřejné Actions a které zatím vyžadují install administraci, ruční konfiguraci nebo pouze testovací SQL. Nevydávat fixture za dostupnou administrační feature. Pokud PR #1536 mezitím změnu dodalo, ověřit i navazující owner bindings a jejich deklarované scope.

5. **INT-01-T05 — Navrhnout průvodce s konkrétními výstupy.** Uživatel vybírá zdroj, firmu, datové oblasti a požadované chování. Průvodce připraví přehled skutečných autorit a jejich omezení, ne univerzální roli s neomezeným přístupem. Technické rozdíly mezi admission, workerem a ownerem mají být dostupné v diagnostice; běžný uživatel má rozumět tomu, které operace budou fungovat.

6. **INT-01-T06 — Definovat preflight bez skrytých mutací.** Preflight kontroluje přítomnost a současnou platnost konfigurace, dostupnost providerů, úplnost plánu, oprávnění pro reads/writes/recovery a Privacy readiness převzatou z PRIV-01. Výsledkem jsou konkrétní splněné a nesplněné předpoklady s vlastníkem nápravy. Nedostupný provider není odmítnuté oprávnění a platný API klíč není kompletní připravenost.

7. **INT-01-T07 — Navrhnout opravu konfigurace jako reviewovatelný krok.** Oddělit náhled změn od jejich vykonání, uvést přesně vytvářené bindingy, company rozsah a ukončované autority. Žádné automatické přepsání cizí role, rozšíření tenant scope, doplnění vymyšleného issueru nebo vytvoření principala s neomezenými oprávněními.

8. **INT-01-T08 — Doložit přechody po konfiguraci.** Zahrnout zneplatnění preflight výsledku po změně role, route, modulu, Privacy authority nebo owner policy. Starý zelený preflight nesmí suplovat aktuální enforcement. Předložit sekvenční mapu od přijetí requestu po jednotlivé owner efekty a bezpečný recovery.

## Navržené tenant volby a rozhodnutí

Doporučený návrh: standardní konfigurace schváleného zdroje pro vybrané datové oblasti, automatické rutinní zpracování v tomto rozsahu a samostatné schvalování výjimek. Alternativa: tenant vyžaduje review každé dávky. Dopad varianty uvést v počtu lidských zásahů, čekání jobů a provozních nákladech; nezaměnit review dávky s výjimkou z Privacy.

PO rozhodnutí se týká rozsahu self-service, role správce integrace a toho, které změny konfigurace musí znovu schválit vyšší role. Technické odstranění nedostupného bootstrap kroku, pravdivá diagnostika a správná izolace nejsou volitelné přepínače tenanta. Žádná varianta nesmí vypnout aktuální autoritu nebo směšovat tenanty.

## Reálná E2E akceptace

- **INT-01-C01 — Čistý tenant a governed setup.** **Stav: NOT_RUN.** Na čistém tenantovi připravit běžnou route dostupnými governed kroky. Oprávněný import vytvoří skutečný owner záznam a vrátí dohledatelný receipt; v reportu vyjmenovat případný dosud nezbytný install krok.
- **INT-01-C02 — Konkrétní chybějící konfigurace.** **Stav: NOT_RUN.** Vynechat worker enrollment, owner binding a Privacy authority postupně. Preflight pokaždé označí správný chybějící předpoklad; nevytvoří částečně skrytou konfiguraci.
- **INT-01-C03 — Izolace nepoužitého ownera.** **Stav: NOT_RUN.** Aktivovat pouze Catalog a použít produkt bez cen. Nedostupné nepoužité Pricing schopnosti nesmějí být chybně vyhodnoceny jako obecný zákaz Catalog importu.
- **INT-01-C04 — Rotace klíče u async jobu.** **Stav: NOT_RUN.** Přijmout async job, pozastavit worker, rotovat API klíč a pokračovat. Doložit správnou původní provenance a aktuální worker identitu.
- **INT-01-C05 — Deaktivace principala nebo route.** **Stav: NOT_RUN.** Ve stejné situaci deaktivovat principal nebo route. Nové owner efekty se zastaví, již provedené efekty zůstanou pravdivě vykázané.
- **INT-01-C06 — Změna company scope po preflightu.** **Stav: NOT_RUN.** Změnit company scope mezi preflightem a execution; nesmí dojít k zápisu pod starým či rozšířeným oprávněním.
- **INT-01-C07 — Souběžný workload enrollment.** **Stav: NOT_RUN.** Souběžný enrollment stejného workloadu nesmí vytvořit dva aktivní držitele. Pokud implementace zatím chybí, výsledek je konkrétní mezera, nikoliv simulovaný úspěch.
- **INT-01-C08 — Owner outage a chybná audience.** **Stav: NOT_RUN.** Simulovat nedostupný owner a chybnou audience assertion; oba případy musí být rozlišitelné a bez cizího zápisu.
- **INT-01-C09 — Nezávislý redeploy a owner hranice.** **Stav: NOT_RUN.** Nezávisle redeployovat Pricing při pozastaveném jobu; Catalog-only konfigurace zůstane použitelná a obnovené Pricing volání používá kompatibilní veřejný kontrakt. Negativní kontrola odmítne přímé cizí SQL/private import a nepovolený cross-owner scope.

## Výstupy, závislosti a dokončení

Dodat inventář konfigurace, matici identit/operací, důkazy existujících administračních cest, návrh průvodce, preflight kontrakt a seznam PO rozhodnutí s alternativami. PRIV-01 vlastní obsah standing Privacy authority; toto issue ji pouze ověřuje a připravuje s ostatní konfigurací. INT-02 až INT-06 konzumují zde doložený setup. Diagnostické issue umbrella vlastní společnou prezentaci chyb.

Hotovo znamená doložený rozdíl mezi main, dostupným runtime a navrhovanou funkcí, úplnou acceptance matici a žádné tvrzení o funkčním demu bez důkazu. Neprovedené povinné Ontos E2E musí mít konkrétní důvod a chybějící podmínku; demo-only validace je oddělená NOT_RUN / NO_AGENT_ACCESS a není closure blocker. Po auditu nevytvářet automaticky další duplicitní issues; nálezy přiřadit existujícím klíčům a uvést jejich ownera.

## Cross-audit scope routing — 2026-11-26 (závazné)
Tento issue je jediný vykonavatel níže uvedených převzatých požadavků z #38. Větev `audit/2026-11-privacy-tenant-controls`. Původní #38 IDs jsou traceability/coverage requirements **uvnitř existujících** INT-01-T02/T03/T04/T06/T08; INT-01-C01/C02/C05/C07; pro konkrétní target effect #14–#17; nejsou další runnable work items. Přiřaď každý ID k jednomu existujícímu leaf/case, rozšiř jen chybějící assertion. Jeden společný native průchod/trace pro identické assertion a fingerprint, nikoli dva testy/návrhy. Když se skutečný test nedá vykonat, zapiš NOT_RUN/BLOCKED; žádný fake PASS. #39 vlastní globální graph/cycle/technical dependency audit; #38 pouze své unikátní template/consumer delty. Přečti [cross-audit-routing.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing.json). Závazné i při samostatném issue assignmentu. Žádný product write, PARK/LATER activation ani demo gate.
- **Převzato z [#79](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/INT-01.md) / `INT-01-T01` (leaf)** — Inventory source mappings and import Actions for Party/customer, Catalog, Pricing, Inventory; actual owner schema/writers/attribution, provenance and source scope.
- **Převzato z [#79](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/INT-01.md) / `INT-01-T02` (leaf)** — Trace import/migration inputs, original record author (if known), operator approved source, integration workload executor, target owner decisions; unknown origin retained truthfully.
- **Převzato z [#79](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/INT-01.md) / `INT-01-T03` (leaf)** — Check first-use dependencies: tenant source policy, workload binding, SKU/customer identity mapping, default rules; distinguish missing prerequisite vs invalid business evidence.
- **Převzato z [#79](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/INT-01.md) / `INT-01-T05` (leaf)** — Propose owner-specific minimal field/contract changes only where proven, safe migration and version compatibility; avoid duplicate TechsioCZ/ontos-analysis#12 patch, reference exact shared evidence.
- **Převzato z [#79](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/INT-01.md) / `INT-01-T06` (leaf)** — Native fixture cases: clean and existing tenant import, unknown author, duplicate, wrong scope, revoke source, partial failure; not live customer import.
- **Převzato z [#79](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/INT-01.md) / `INT-01-E01` (case)** — INT-01-E01 Given Authorized machine import with original provenance When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then correct owner effect and truthful executor.
- **Převzato z [#79](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/INT-01.md) / `INT-01-E02` (case)** — INT-01-E02 Given Unknown author When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then no fake human; preserve uncertainty where allowed.
- **Převzato z [#79](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/INT-01.md) / `INT-01-E04` (case)** — INT-01-E04 Given Invalid foreign tenant mapping When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then no unauthorized target effect.

Scope: Integration route setup & original author/executor/source provenance #13; domain owner import evidence #14/#15/#16/#17, batch recovery #18; #27 Core attribution, #39 #43/#44/#47/#48/#57/#58/#62 cycle-only. One owner per finding and case.. Výstup: cross-audit coverage map source_id → canonical leaf/case + evidence refs + disposition v result.json; review jen v tomto ownerovi.

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

Canonical owner v této větvi: #13. [Závazný v2 manifest](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing-v2.json). Integration route/workload/source config only; #95 first Core identity/enrollment and #96 generic Composition, #27 actor attribution. Reuse their setup receipts; no second bootstrap graph.

