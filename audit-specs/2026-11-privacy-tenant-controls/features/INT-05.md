<!-- ontos-privacy-tenant-controls:2026-11:INT-05 -->

**Závazné PO rozhodnutí DEC-23 — demo není closure gate:** Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.

**Parent:** [ROOT #12](https://github.com/TechsioCZ/ontos-analysis/issues/12)
**Pracovní větev:** [audit/2026-11-privacy-tenant-controls](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls)
**Proces:** [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md)
**Stav auditního běhu:** NOT_STARTED. **Stav všech acceptance scénářů:** NOT_RUN.
**Evidence:** níže uvedené source reference jsou podklady ke specifikaci; nejsou výsledky E2E. Výsledky a odkazy na runtime důkazy se zapisují odděleně do evidence registry v task output adresáři.

## Závazné směrování repozitářů

- **Výstupní adresář:** `TechsioCZ/ontos-analysis:ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/INT-05/`; report.md, evidence registry a související podklady patří sem.

- **WORKING / OUTPUT:** TechsioCZ/ontos-analysis, v nové pracovní branch určené umbrella a CTRL-01. Veškeré návrhy, evidence registry a výsledky této práce patří sem.
- **SOURCE:** TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33 jako kontrolní baseline; aktuální read-only snapshot a jeho lokální mount poskytne CTRL-01. Ontos kód, konfiguraci, issues ani PR v rámci tohoto issue neměnit.

- Cesty app/... v evidence tabulkách jsou kvalifikované SOURCE lokátory. Chybějící app/ ve working repozitáři ontos-analysis není chybějící produktová implementace. Není-li source snapshot dostupný, označit přístupovou blokaci a nevymýšlet nález o absenci feature.
- Tvrdá závislost: CTRL-01 baseline. Ostatní handoff_dependencies jsou vstupy ke koordinaci, nikoliv zákaz zahájit tuto analýzu. Chybějící handoff označit explicitně a pokračovat v nezávislé práci.

## Účel a hranice

Vyřešit analyticky provozní situaci, kdy oprávněný ERP zdroj pošle stock pro SKU, jehož Catalog nebo Inventory vazba ještě není vytvořená. Je nutné rozlišit neznámý Product, chybějící StockItem/Position, neprovedený provisioning, nepovolený zdroj a nedostupný owner. Tyto stavy nesmějí být automaticky interpretovány jako stejná chyba Privacy či permission.

Issue pouze vytváří analýzu a implementační specifikaci v ontos-analysis. Ontos kód a issues jsou read-only. Nic nezapisovat do produkčních skladů, nevytvářet Product z pouhého množství a nevymýšlet Unit, location, backend nebo source mapping. Žádné automatické mazání čekajících vstupů není součást tohoto zadání.

## Ověřený baseline a evidence registry

Výchozí main SHA: 252697d09f4182e38005a2d9d6d722ae3f2e4c33. Aktualizaci a runtime rozdíl ověří CTRL-01.

| ID | Soubor/symbol | Doložené chování |
|---|---|---|
| E1 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/persistence/symmy-stock-plan.ts`; buildSymmyStockPlan | Každý ITEM+LOCATION potřebuje CURRENT RESOLVED; nevyhovující řádek způsobí absenci celého plánu. |
| E2 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/persistence/symmy-job-store.ts`; syncPlanSource | Stock pre-admission odmítne batch před native commandy při unresolved/out-of-policy row. |
| E3 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/persistence/symmy-product-plan.ts`; buildProduct | Product plán může mít dependent ProvisionSourceStockItem po skutečném Catalog receipt. |
| E4 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/inventory/src/actions/define-source-provisioning-policy.action.ts`; defineSourceProvisioningPolicyAction | Inventory vlastní governed definici source provisioning policy. |
| E5 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/inventory/src/actions/provision-source-stock-item.action.ts` | Enrollment workloadu commerce.inventory.source-provision a vlastní native provisioning hranice. |
| E6 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/inventory/src/services/source-provisioning.service.ts`; recordSourceProvisioningPolicy | Owner služby a policy rozhodnutí, nikoliv Symmy lokální skladová implementace. |

Reference: [#1110](https://github.com/TechsioCZ/ontos/issues/1110), [#1133](https://github.com/TechsioCZ/ontos/issues/1133), [#1134](https://github.com/TechsioCZ/ontos/issues/1134), [#875](https://github.com/TechsioCZ/ontos/issues/875), [#806](https://github.com/TechsioCZ/ontos/issues/806). [PR #1541](https://github.com/TechsioCZ/ontos/pull/1541) bylo v baseline merged a ruční per-SKU přípravu nahrazovalo source policy/provisioning cestou. Ověřit současný kód, nasazené migrace a source konfiguraci; stav z historického PR body není důkaz.

## Microvertical ownership

| Owner | Výhradní data, nastavení a lifecycle | Veřejný kontrakt |
|---|---|---|
| Inventory | StockItem, Positions, on-hand fakta, source correlation/binding, backend/Unit/location policy a její ukončení | Provisioning, CURRENT resolution, source import a owner receipts. |
| Catalog | Product/Variant identity a readiness | Reference pocházejí ze skutečného Catalog Action/Read. |
| Symmy | Zdrojová route, orchestrace závislostí, queued input a job výsledky | Nepřepočítává dostupnost, rezervace ani Inventory oprávnění. |
| Core / Privacy | Technická identita a permissions / příslušná eligibility/retention autorita | Veřejná rozhodnutí pouze pro relevantní scope. |

Každé doménové nastavení má lokálního ownera, veřejnou změnovou operaci a dohledatelný lifecycle. Společný tenant setup pouze koordinuje jeho konfiguraci. Žádné sdílené tabulky, privátní importy nebo centrální policy store v Symmy. Pro všechny hranice zaznamenat moduleId, entrypointKey, schemaVersion, kompatibilitu a chování při samostatném redeployi.

## Číslované úkoly auditu a návrhu

1. **INT-05-T01 — Rozdělit chybějící entity a důvody.** Pro stock request vypsat existence Product/Variant, StockItem, source ITEM correlation, location correlation, Position a binding. U každého absent stavu určit ownera a přípustný způsob doplnění. Nedostupný read je neověřený stav, nikoliv důkaz absence.

2. **INT-05-T02 — Zkontrolovat source policy a enrollment.** Doložit backend, namespace, customerConfigurationId, externalScope, Unit, povolené locations, časovou platnost a workload identity. Posoudit co je jednorázový setup zdroje a co by zbytečně vyžadovalo nový zásah pro každý SKU. Scope nesmí být rozšířen implicitně podle payloadu.

3. **INT-05-T03 — Trasovat první produktový provisioning.** Od Catalog CreateProduct receipt sledovat skutečný Variant target, dependent ProvisionSourceStockItem request a jeho originální receipt. Ověřit, co owner vytvoří atomicky uvnitř Inventory a co vzniká odděleně v Catalog. Nepředpokládat společnou transakci nebo společný rollback těchto vlastníků.

4. **INT-05-T04 — Doložit současné stock admission.** Ověřit pořadí CURRENT resolution, kontrolu Unit/location/policy a pinování plánu. V baseline jeden unresolved řádek odmítal celý batch. Popsat přesný rozsah tohoto chování a předat INT-06 návrh per-item výsledků; neslibovat, že stock bez targetu je již dnes podporovaný pending stav.

5. **INT-05-T05 — Navrhnout tři odlišné workflow.** Strict varianta stock pro neznámou vazbu odmítne. Deferred varianta oprávněný vstup podrží jako čekající na konkrétní owner závislost. Automatický provisioning je přípustný jen z úplných product/source faktů a schválené Inventory policy. Žádná varianta nesmí vytvářet chybějící fakta z odhadu.

6. **INT-05-T06 — Specifikovat bezpečné probuzení čekající práce.** Popsat jak se zjistí vznik skutečné vazby, kdy se znovu ověří authority a ordering, kdo vlastní wait state a jaké důkazy zabrání duplicitě. Nezavádět nekonečný polling ani automatické úpravy policy. Přesný scheduling, limity a uchování mají převzít existující provozní/retention kontrakty, nikoliv vymyšlené intervaly či automatické mazání.

7. **INT-05-T07 — Zachovat Inventory business význam.** Import absolutního physical on-hand se nesmí stát rezervací, commitmentem ani výpočtem available = stocked − reserved z neověřených údajů. Ověřit stale revision, duplicate source assertion a source čas. Pozdě doručený čekající vstup nesmí přepsat novější autoritativní stav.

8. **INT-05-T08 — Prověřit lifecycle policy a souběhy.** Připravit případ ukončení zdroje, změny location/Unit a deaktivace principala mezi admission, resolution a commit. Nový efekt potřebuje aktuální autoritu. Originální uncertain effect se rekonciluje z immutable request/receipt bez opakování mutace a bez přesměrování na jiný backend.

9. **INT-05-T09 — Vypracovat konkrétní owner zadání.** Rozlišit rollout existujícího PR #1541, konfigurační nápravu, nový deferred workflow a skutečný bug. Pro každý krok uvést ownera, veřejné kontrakty, stav dat při chybě a potřebu PO rozhodnutí. Zachovat single-backend policy a nativní scope původních Inventory issues.

## Návrh tenant nastavení

Návrh pro běžný ERP sync: oprávněná route může vytvářet potřebné Inventory struktury z potvrzených Catalog/source faktů podle standing policy; stock doručený dříve může čekat na tuto konkrétní závislost. Alternativou je strict odmítnutí s požadavkem nejprve dokončit product import. Tyto defaulty nejsou schválené.

Tenant může zvolit strict versus deferred, povolené locations a rozsah provisioning autority. Nemůže přepínačem ignorovat nesoulad Unit, cizí tenant, zrušenou source authority nebo nemožnost ověřit existenci targetu. PO rozhodne zda deferred stav zavést, jak se eskaluje dlouhé čekání a jak se uživateli ukáže neprovedená stock změna. Retention a mazání jsou samostatná doména, nikoliv vedlejší efekt retry.

## Reálná E2E akceptace

- **INT-05-C01 — První provisioning dvou SKU bez per-SKU seedů.** **Stav: NOT_RUN.** Dvě dosud neviděná SKU projdou Catalog create a Inventory provisioning bez per-SKU seedů; vzniknou pravdivé StockItems, Positions, korelace a bindingy.
- **INT-05-C02 — Stock po dokončeném provisioningu.** **Stav: NOT_RUN.** Stock po dokončeném provisioningu provede přesný native on-hand efekt a vrátí receipt.
- **INT-05-C03 — Stock před product importem.** **Stav: NOT_RUN.** Stock před product importem prokáže aktuální strict chování a případný navržený deferred kontrakt odděleně; žádný fake Product ani Unit.
- **INT-05-C04 — Smíšený batch známých a neznámých SKU.** **Stav: NOT_RUN.** Known a unknown SKU ve stejném batchi doloží současné odmítnutí a návrh nezávislých výsledků pro INT-06.
- **INT-05-C05 — Nesoulad Unit location nebo source scope.** **Stav: NOT_RUN.** Wrong location, Unit, tenant, backend nebo namespace nemají žádný nepovolený Inventory efekt.
- **INT-05-C06 — Souběžný provisioning stejného SKU.** **Stav: NOT_RUN.** Dva workery současně provisionují stejné source SKU; owner invarianty zabrání dvojímu StockItem/Position/bindingu.
- **INT-05-C07 — Lost ACK provisioning a originální receipt.** **Stav: NOT_RUN.** Owner commitne provisioning a odpověď se ztratí. Restart obnoví přesný originální receipt; následný stock nepoužije odhadnutou referenci.
- **INT-05-C08 — Změna policy mezi resolution a commit.** **Stav: NOT_RUN.** Policy skončí nebo se změní mezi resolution a commit. Nový nepovolený efekt se zastaví; originální committed stav zůstane dohledatelný.
- **INT-05-C09 — Pozdní starší stock revision.** **Stav: NOT_RUN.** Deferred starší source revision se probudí po novější stock změně a nepřepíše ji jako aktuálnější.
- **INT-05-C10 — Inventory redeploy a negativní owner hranice.** **Stav: NOT_RUN.** Samostatný redeploy Inventory při běžícím Catalog jobu zachová Catalog úspěch a bezpečné obnovení veřejných Inventory operací. Private DB fallback, nepublikovaný endpoint a cross-owner scope musí negativní kontrola odmítnout.

## Výstupy a Definition of Done

Dodat mapu požadovaných entit, source policy a enrollment matici, sekvenci prvního SKU, rozhodnutí strict/deferred/provisioning s alternativami, source ordering/recovery kontrakt a nativní evidence registry. CTRL-01 je jediná tvrdá závislost analýzy; INT-01 dodává setup a INT-03 skutečné Catalog refs. INT-06 přebírá batch/recovery výstupy.

Za hotový nepovažovat pouze zelený unit test nebo fixture s ručně vytvořenými všemi SKU. Doložit které source a owner předpoklady musely být připravené jednou a které vznikly veřejnými operacemi během testu. Neprovedené scénáře označit konkrétně; žádné administrativní uzavření #875 či dalších Inventory owner závazků.

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

Canonical owner v této větvi: #17. [Závazný v2 manifest](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing-v2.json). 

Převzaté přesné coverage z #39 (nikoliv samostatné úkoly; načti `rows[].routes[].requirement` z v2):
- #58: `INV-01-T01`, `INV-01-T02`, `INV-01-T03`, `INV-01-T04`, `INV-01-T05`, `INV-01-T06`, `INV-01-T07`, `INV-01-C01`, `INV-01-C02`, `INV-01-C03`, `INV-01-C04`, `INV-01-C05`, `INV-01-C06`

V tomto owner tasku proveď jednu canonical trace/fixture/execution a návrh opravy. Původní požadavky z #39 zůstávají závaznou coverage včetně dependency path, stage/lock/receipt a negative assertions; spoj s již připravenými lokálními leaf/cases. Explicitně zaznamenej COVERED_BY nebo unikátní assertion, exact evidence/owner/conditions a exportuj edges pro #41. Nikdo nesmí založit další worker pro importované ID ani opakovat již doložené assertion. Scope #253 a security zůstávají. 
