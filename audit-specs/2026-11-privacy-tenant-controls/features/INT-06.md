<!-- ontos-privacy-tenant-controls:2026-11:INT-06 -->

**Závazné PO rozhodnutí DEC-23 — demo není closure gate:** Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.

**Parent:** [ROOT #12](https://github.com/TechsioCZ/ontos-analysis/issues/12)
**Pracovní větev:** [audit/2026-11-privacy-tenant-controls](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls)
**Proces:** [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md)
**Stav auditního běhu:** NOT_STARTED. **Stav všech acceptance scénářů:** NOT_RUN.
**Evidence:** níže uvedené source reference jsou podklady ke specifikaci; nejsou výsledky E2E. Výsledky a odkazy na runtime důkazy se zapisují odděleně do evidence registry v task output adresáři.

## Závazné směrování repozitářů

- **Výstupní adresář:** `TechsioCZ/ontos-analysis:ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/INT-06/`; report.md, evidence registry a související podklady patří sem.

- **WORKING / OUTPUT:** TechsioCZ/ontos-analysis, v nové pracovní branch určené umbrella a CTRL-01. Veškeré návrhy, evidence registry a výsledky této práce patří sem.
- **SOURCE:** TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33 jako kontrolní baseline; aktuální read-only snapshot a jeho lokální mount poskytne CTRL-01. Ontos kód, konfiguraci, issues ani PR v rámci tohoto issue neměnit.

- Cesty app/... v evidence tabulkách jsou kvalifikované SOURCE lokátory. Chybějící app/ ve working repozitáři ontos-analysis není chybějící produktová implementace. Není-li source snapshot dostupný, označit přístupovou blokaci a nevymýšlet nález o absenci feature.
- Tvrdá závislost: CTRL-01 baseline. Ostatní handoff_dependencies jsou vstupy ke koordinaci, nikoliv zákaz zahájit tuto analýzu. Chybějící handoff označit explicitně a pokračovat v nezávislé práci.

## Problém a cílový kontrakt

Importní HTTP request, batch item, owner effect a business snapshot nejsou stejná jednotka. Jeden neznámý stock target dnes může zablokovat všechny položky; naopak již potvrzený Catalog efekt nelze vrátit zpět jen proto, že následný Pricing selhal. Retry po timeoutu nesmí vytvořit další mutaci a job completed nesmí znamenat, že uspěly všechny požadované části.

Cílem je přesná specifikace dávkové granularity, výsledků, dependencies a recovery. Ontos je read-only source, práce a návrhy patří do ontos-analysis. Žádné změny produkčních jobů, rušení práce, mazání payloadů, replay na živé zákaznické systémy ani úpravy Ontos issues nejsou schváleny. Testy představují požadavky pro autorizovaný izolovaný ověřovací běh.

## Výchozí evidence registry

Baseline main 252697d09f4182e38005a2d9d6d722ae3f2e4c33; stav porovnat s CTRL-01 a skutečným runtime.

| ID | Soubor/symbol | Co se ověřuje |
|---|---|---|
| E1 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/persistence/symmy-job-store.ts` | Admission, idempotency, pinování plánu a refusal před přijetím dávky. |
| E2 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/services/symmy-job-worker.service.ts`; executeNewEffect, makeAdapterInput, recoverOrExecute | Per-effect execution, původní principal, závislosti a recovery. |
| E3 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/services/symmy-party-commerce-adapters.ts`; recoverWithOriginalCommand, recoverProfileMode, recoverSavedAddress | Customer owner receipts a původní request identita. |
| E4 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/services/symmy-catalog-pricing-inventory-adapters.ts` | Samostatné native owner execute/recovery operace. |
| E5 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/persistence/symmy-stock-plan.ts`; buildSymmyStockPlan | Současné rozšíření jedné unresolved stock položky na odmítnutí batch. |
| E6 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/src/persistence/customer-group-membership-source-persistence.ts` | Source-managed membership a rozdíl snapshotu oproti samostatnému assignmentu. |
| E7 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/services/symmy-job-retention.service.ts` | Retention/cancellation má vlastní authority; nesmí se zaměnit s běžným retry. |

Související issues: [#1118](https://github.com/TechsioCZ/ontos/issues/1118), [#1119](https://github.com/TechsioCZ/ontos/issues/1119), [#1124](https://github.com/TechsioCZ/ontos/issues/1124), [#1127](https://github.com/TechsioCZ/ontos/issues/1127), [#1138](https://github.com/TechsioCZ/ontos/issues/1138). Při baseline bylo [#1541](https://github.com/TechsioCZ/ontos/pull/1541) merged a [#1542](https://github.com/TechsioCZ/ontos/pull/1542), [#1536](https://github.com/TechsioCZ/ontos/pull/1536) otevřené. Před převzetím recovery nebo enrollment tvrzení znovu ověřit PR metadata a kód; samotné PR body může být zastaralé.

## Povinné microvertical vlastnictví

| Owner | Co vlastní včetně nastavení/lifecycle | Co Symmy smí převzít |
|---|---|---|
| Symmy | Admission identity, plán, item/effect stav, závislosti, receipt odkazy a dispatch historii | Orchestrace a pravdivá agregace veřejných výsledků. |
| Party / Customer Context | Identita / profily, kontakty, adresy, source memberships a případná snapshot atomická hranice | Pouze skutečné owner outcome a recovery receipts. |
| Catalog / Pricing / Inventory | Vlastní mutace, invarianty, policies, časové pořadí a lokální transakce | Veřejné verzované execute/recovery kontrakty. |
| Core / Privacy | Action identity/permissions / aktuální processing a retention authority | Aktuální rozhodnutí; stará assertion není nová autorita. |

Žádný consumer nesmí opravovat cizí výsledek přímým SQL, private importem nebo domnělým receipt. Společný job není sdílená business transakce. U všech hranic doložit moduleId, entrypointKey, schemaVersion a kompatibilitu po nezávislém redeployi; společný UI workflow nezakládá centrální ownership.

## Číslované úkoly

1. **INT-06-T01 — Definovat jednotky zpracování.** Pro každou route vypsat request, položku, source record, occurrence, owner efekt a dependency. Označit co může proběhnout nezávisle a co tvoří jeden nedělitelný business intent. Nepoužít obecnou formulaci „vždy zpracovat každý řádek zvlášť“ bez posouzení významu.

2. **INT-06-T02 — Rozlišit admission a execution výsledky.** Syntaktická chyba, nepovolený request principal nebo route může odmítnout celý request. Chyba nezávislé položky nemá automaticky blokovat jiné validní položky. HTTP 202 znamená přijetí jobu; finální odpověď musí vyjmenovat skutečné per-item a per-owner výsledky včetně částečného úspěchu.

3. **INT-06-T03 — Specifikovat snapshot nedělitelnost.** Kompletní source membership snapshot má význam jako celek: omission celého snapshot pole znamená žádnou změnu; omission konkrétního člena z validního kompletního source-owned snapshotu může podle owner kontraktu znamenat jeho odebrání. Partial/paginated seznam není kompletní replacement a prázdný complete seznam nemůže ukončovat cizí či ruční členství. Neplatný nebo nedoloženě kompletní snapshot nesmí spustit částečnou replacement větev. Atomickou hranici určuje Customer Context, nikoliv Symmy domněnka.

4. **INT-06-T04 — Prověřit skutečné stavové přechody.** Rozlišit nepokuseno, čeká na závislost, odmítnuto, potvrzený úspěch, potvrzený no-change, unavailable před odesláním a indeterminate po možném commitu. Tyto názvy jsou analytické kategorie, nikoliv tvrzení o existujícím enumu. Žádný exception handler nesmí uncertain effect převést na failed a slepě opakovat mutaci.

5. **INT-06-T05 — Zafixovat originální intent.** Doložit Idempotency-Key, request hash, původní principal/executor, route a mapping revision, owner operation version, source occurrence a target. Stejný klíč s jiným intentem musí být konflikt. Nová konfigurace nesmí přesměrovat recovery původní operace na jinou firmu, backend, Party nebo Product.

6. **INT-06-T06 — Oddělit recovery od nového efektu.** Po lost ACK se nejprve zjistí originální commit/receipt veřejnou owner cestou. Teprve prokázaná neprovedená operace může být znovu vykonána podle kontraktu. Recovery read potřebuje aktuální oprávnění; nemusí se stát novým lidským schválením původní mutace. Nepoužívat uložený vstupní API token ani expirovanou gateway assertion.

7. **INT-06-T07 — Prověřit autoritu při pokračování.** Rotace API klíče a deaktivace integration principala jsou odlišné situace. Změna Privacy, route či owner policy před dalším efektem může další práci zastavit. Zachovat pravdivost již potvrzených efektů a minimalizovat read odpověď podle aktuálního oprávnění; zákaz nových efektů není důvod tvrdit, že původní commit neexistoval.

8. **INT-06-T08 — Definovat tenant batch režimy.** Navrhnout partial processing nezávislých položek jako běžný režim a strict preflight jako alternativu. Strict „přijmout pouze když vše projde preflight“ není slib, že pozdější cross-owner runtime selhání vrátí všechny commity zpět. U snapshotu či jiné owner atomické jednotky nabídnout pouze kontraktem podporovaný režim.

9. **INT-06-T09 — Připravit provozní eskalaci bez cyklení.** Omezit opakování na konkrétní retryable stav a stejný nezměněný intent; při nezměněné missing konfiguraci nezkoušet nekonečně stejné volání. Dodat čekající dependency a ownera nápravy. Přesné intervaly/limity převzít z platného runtime kontraktu nebo označit jako rozhodnutí, nikoliv je vymyslet.

10. **INT-06-T10 — Sestavit implementační handoff.** Pro každý route/outcome určit owner změny, veřejný response kontrakt, dopad na současné klienty a nezbytné migrace. Diagnostická větev umbrella vlastní lidské zprávy a troubleshooting; toto issue dodává přesné stavové a cause informace. Retention a mazání payloadů se řeší zvlášť a nesmí vzniknout jako implicitní cleanup retry.

## Návrhy a PO rozhodnutí

Doporučený návrh defaultu: nezávislé položky vrací pravdivé samostatné výsledky a pokračují, pokud jejich vlastní předpoklady platí. Tenant může zvolit strict preflight pro obchodně související dávku. Nerozdělitelný owner snapshot zůstává nedělitelný v obou režimech.

PO musí potvrdit režimy pro jednotlivé route, případný deferred stav a způsob oznámení částečného úspěchu. Nejsou předem schválené nové automatické destructive kroky, rollbacky, rušení rezervací či mazání. Bezpečný idempotentní recovery a rozlišení unknown výsledku jsou technické povinnosti, nikoliv preference tenanta.

## Reálná E2E matice

- **INT-06-C01 — Granularita smíšeného stock batch.** **Stav: NOT_RUN.** Mixed stock batch se známým, neznámým a nepovoleným řádkem prokáže aktuální granularitu; navržená změna musí oddělit nezávislé validní efekty od request-wide denial.
- **INT-06-C02 — Catalog úspěch a Pricing odmítnutí.** **Stav: NOT_RUN.** Catalog success a Pricing refusal zůstanou dvěma pravdivými výsledky; retry nevytvoří nový Product.
- **INT-06-C03 — Nedělitelný membership snapshot.** **Stav: NOT_RUN.** Kompletní membership snapshot s jednou neplatnou položkou nesmí částečně provést replacement/removal. Partial stránka nesmí být interpretována jako complete snapshot.
- **INT-06-C04 — Idempotency stejného a změněného intentu.** **Stav: NOT_RUN.** Stejný Idempotency-Key se stejným intentem vrátí původní receipt; changed intent s týmž klíčem skončí konfliktem bez nových efektů.
- **INT-06-C05 — Fault points před odesláním a po commitu.** **Stav: NOT_RUN.** Přerušit spojení před owner send, po owner commit před response a po response před uložení Symmy výsledku. Každý bod musí vést k odpovídajícímu recovery, ne stejnému blind retry.
- **INT-06-C06 — Restart workeru uprostřed dependencies.** **Stav: NOT_RUN.** Restart workeru uprostřed dependencies zachová originální plán, executor a provedené sibling efekty.
- **INT-06-C07 — Souběžný claim jednoho effectu.** **Stav: NOT_RUN.** Dva workery soutěží o jeden effect; claim/version ochrana a owner idempotency zabrání dvěma business mutacím.
- **INT-06-C08 — Revokace mezi efekty.** **Stav: NOT_RUN.** Route nebo Privacy authority skončí mezi dvěma efekty. Nové nepovolené efekty se zastaví a committed receipts nejsou přepsány na failed.
- **INT-06-C09 — Nedostupný owner při recovery.** **Stav: NOT_RUN.** Originální owner je nedostupný při recovery. Výsledek zůstane indeterminate, nevznikne náhradní write přes jiného ownera.
- **INT-06-C10 — Nezávislý owner redeploy a schemaVersion.** **Stav: NOT_RUN.** Nezávisle redeployovat Party, Pricing nebo Inventory během jobu. Kompatibilní veřejné receipts umožní recovery; nekompatibilní schemaVersion je explicitní překážka, nikoliv motivace k private DB přístupu.
- **INT-06-C11 — Scope substitution a nepovolený recovery endpoint.** **Stav: NOT_RUN.** Cross-tenant/scope substitution v uloženém plánu a pokus o nepublikovaný owner recovery endpoint selžou bez cizího read/write.
- **INT-06-C12 — Pravdivá agregace dokončeného jobu.** **Stav: NOT_RUN.** Dokončený job s unsupported/denied siblingy nesmí mít klientsky vykládaný full success; agregace zachová přesný počet a identitu jednotlivých výsledků.

## Výstupy a dokončení

Dodat route-by-route matici granularity, owner snapshot hranic, stavových přechodů, originální identity, recovery oprávnění a klientských outcomes. Evidence registry musí uvést runtime SHA, fault point, originální invocation/effect IDs a skutečné owner receipts; testovací seedy odlišit od běžného workflow.

Tvrdým předpokladem je CTRL-01; INT-01 až INT-05 a PRIV-01 předávají konkrétní setup/owner/authority vstupy bez blokování samotné analýzy. Akceptace vyžaduje konečný seznam implementačních mezer a rozhodnutí, ne nové grandchildren issues pro každý test. Nativní E2E bez dostupného prostředí vykázat jako neprovedené, nikdy jako unit-test náhradu nebo potvrzenou opravu dema.

## Cross-audit scope routing — 2026-11-26 (závazné)
Tento issue je jediný vykonavatel níže uvedených převzatých požadavků z #38. Větev `audit/2026-11-privacy-tenant-controls`. Původní #38 IDs jsou traceability/coverage requirements **uvnitř existujících** INT-06-T04/T05/T06/T07/T10; INT-06-C04/C05/C07/C11; nejsou další runnable work items. Přiřaď každý ID k jednomu existujícímu leaf/case, rozšiř jen chybějící assertion. Jeden společný native průchod/trace pro identické assertion a fingerprint, nikoli dva testy/návrhy. Když se skutečný test nedá vykonat, zapiš NOT_RUN/BLOCKED; žádný fake PASS. #39 vlastní globální graph/cycle/technical dependency audit; #38 pouze své unikátní template/consumer delty. Přečti [cross-audit-routing.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing.json). Závazné i při samostatném issue assignmentu. Žádný product write, PARK/LATER activation ani demo gate.
- **Převzato z [#79](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/INT-01.md) / `INT-01-T04` (leaf)** — Check owner-local idempotency, dedupe, concurrency, partial batch, unknown ACK, recovery; no cross-owner SQL or rollback of committed facts.
- **Převzato z [#79](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/INT-01.md) / `INT-01-E03` (case)** — INT-01-E03 Given Duplicate batch/lost ACK When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then same effects, typed reconciliation.

Scope: Integration route setup & original author/executor/source provenance #13; domain owner import evidence #14/#15/#16/#17, batch recovery #18; #27 Core attribution, #39 #43/#44/#47/#48/#57/#58/#62 cycle-only. One owner per finding and case.. Výstup: cross-audit coverage map source_id → canonical leaf/case + evidence refs + disposition v result.json; review jen v tomto ownerovi.

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

Canonical owner v této větvi: #18. [Závazný v2 manifest](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing-v2.json). 

Převzaté přesné coverage z #39 (nikoliv samostatné úkoly; načti `rows[].routes[].requirement` z v2):
- #48: `CAT-02-T01`, `CAT-02-T05`, `CAT-02-T06`, `CAT-02-T07`, `CAT-02-C04`, `CAT-02-C05`, `CAT-02-C06`
- #62: `INT-01-T01`, `INT-01-T02`, `INT-01-T03`, `INT-01-T04`, `INT-01-T05`, `INT-01-T06`, `INT-01-T07`, `INT-01-C01`, `INT-01-C02`, `INT-01-C03`, `INT-01-C04`, `INT-01-C05`, `INT-01-C06`

V tomto owner tasku proveď jednu canonical trace/fixture/execution a návrh opravy. Původní požadavky z #39 zůstávají závaznou coverage včetně dependency path, stage/lock/receipt a negative assertions; spoj s již připravenými lokálními leaf/cases. Explicitně zaznamenej COVERED_BY nebo unikátní assertion, exact evidence/owner/conditions a exportuj edges pro #41. Nikdo nesmí založit další worker pro importované ID ani opakovat již doložené assertion. Scope #253 a security zůstávají. 
