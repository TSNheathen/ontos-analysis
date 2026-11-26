<!-- ontos-privacy-tenant-controls:2026-11:CORE-01 -->

**Závazné PO rozhodnutí DEC-23 — demo není closure gate:** Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.

# [Privacy governance][CORE-01] Tenant workflow policies, role presety a řízená adopce capabilities

**Umbrella:** [#12](https://github.com/TechsioCZ/ontos-analysis/issues/12) · **Proces:** [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md) · **Pracovní větev:** [audit/2026-11-privacy-tenant-controls](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls)

## 0. Repozitáře, mandát a pravdivý stav

- **WORKING + OUTPUT:** `TechsioCZ/ontos-analysis`, branch `audit/2026-11-privacy-tenant-controls`. Cwd, návrhy, evidence i případné analytické opravy patří sem.
- **SOURCE READ ONLY:** `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33` je přípravná baseline. CTRL-01 připne při skutečném spuštění aktuální main a změny proti této baseline; důkazy různých SHA nemíchat.
- Produktové cesty `app/verticals/...`, `app/packages/...`, `app/apps/...` a produktové `docs/...` v tomto issue patří **SOURCE repozitáři Ontos**, nikoli pracovnímu cwd ontos-analysis. Absence `app/` v working repu není nález chybějící implementace. Nedostupný source je přístupová blokace.
- **Výstup:** `ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/CORE-01/`. Žádný output ani build/cache artefakt nevznikne v read-only source checkoutu. Žádné zápisy do Ontos souborů, branchí, issues, komentářů, labels, PR ani dependency objektů.
- Autorizovaný rozsah tohoto zadání je analýza, dostupné bezpečné ověření a konkrétní návrh. Vytvoření issue nespouští harness ani implementaci. Audit `NOT_STARTED`, lokální preflight `NOT_RUN`, všechny níže uvedené cases `NOT_RUN`.
- Dev/QA demo v jiném účtu/repu je nedostupné. Hlášení o něm zůstává `REPORTED_UNVERIFIED`; nevymýšlet jeho build, konfiguraci ani příčinu incidentu. Neaktivovat přiložené projektové soubory bez samostatného pokynu.

## 1. Cíl a výchozí evidence

Zpřístupnit tenantům srozumitelnou volbu podporovaného execution workflow a použitelné role presety. Odstranit zbytečné ruční skládání desítek interních grantů pro legitimní journey, při zachování konkrétních scope, field práv a owner business pravidel.

Core granular authorization rozlišuje capability kind/risk/modes, role revision, assignment a přesný tenant/legal-entity scope. Lidský aktér s platným run může provést i sensitive operaci přímo; sensitive label ani přítomnost propose/approve v descriptoru samy nezakládají povinné druhé lidské schválení. Full access bootstrap reprezentuje aktuální katalog, nikoli neomezené automatické udělení všech budoucích capabilities. Permission ALLOWED nenahrazuje Privacy ani owner business condition.

Výsledek musí odlišit doložený kód a kontrakt, runtime důkaz, hypotézu a návrh změny. Stav GitHub issue/PR, GOLD dokument ani test s nahrazenou authority samy neprokazují fungující veřejný E2E průchod.

## 2. MicroVertical ownership — ACCEPTED_BY_USER

Požadavek uživatele na skutečné oddělení ownerů je **ACCEPTED_BY_USER**, není čekajícím návrhem. Každá MicroVertical vlastní canonical data, tenant konfiguraci, business pravidla, rozhodnutí, persistence/migrations, události a lifecycle své domény. Core dodává neutrální identitu, scope, permission, mandate a audit mechanismy; nevlastní univerzální business engine. Symmy vlastní transport/mapping/orchestraci integrační práce; cílový owner vlastní účinek. Jedna tenant obrazovka skládá veřejná owner API a nevytváří druhý policy store.

| Owner | Vlastní autorita a výstup |
|---|---|
| Core Access | Role revisions, assignments, capability katalog, adoption a enforcement konkrétních grants. |
| Business MicroVertical | Vlastní prahy, publication pravidla, zdrojové policies, lifecycle a jejich tenant konfiguraci. |
| Shell/BFF | Federovaný preview a nastavení přes veřejné owner APIs; bez vlastní canonical policy. |
| Tenant správce | Volí podporované role/workflow v oprávněném scope; nepřepisuje technické risk tagy jako bypass. |

U každé dotčené hranice doložit ownera faktu/config/decision, publikovaný kontrakt/verzi, caller a receiver, actor/scope, currentness, effect a failure semantics. Žádné cross-owner private imports, cizí SQL/repository, předávání cizího SQL executoru, shared business transakce nebo zápis do cizího schema. Sdílená platforma není důkaz porušení ownership; samotný samostatný package zase není důkaz nezávislého deploye. Ověřit veřejný průchod, samostatnou kompatibilní změnu ownera a failure isolation. Pokud testovací prostředí chybí, uvést konkrétní omezení, nikoli tvrdit splnění.

## 3. Výchozí source anchors

- [app/packages/core-runtime/src/access/model.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/packages/core-runtime/src/access/model.ts) — Datový model rolí, scope, modes a souvisejících autorit.
- [app/docs/architecture/AUTHORIZATION.md](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/docs/architecture/AUTHORIZATION.md) — Schválený význam grants, human/agent policy a adoption.
- [app/topology/authorization-catalog.json](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/topology/authorization-catalog.json) — Skutečně publikované capability descriptors a field groups.
- [app/packages/core-runtime/src/access/decision/engine.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/packages/core-runtime/src/access/decision/engine.ts) — Jednotný runtime permission decision a proposal nabídka.

Každý použitý anchor při běhu znovu navázat na přesný SHA a symbol/call-site. Číst producer → kontrakt → consumer i opačně; nevyvozovat celou cestu z názvu souboru. Existující související Ontos issues/PR pouze načíst, zapsat URL, aktualizaci a snapshot/hash; duplikáty nepřidávat. Aktuální explicitní PO požadavek, source kontext a Accepted ADR oddělit od popisu implementace.

## 4. Konečný seznam leaf úkolů

### CORE-01-T01 — Inventarizovat skutečné modes a scopes

Pro dotčené capabilities načíst kind/risk/modes, selectors, parent read, field groups a workload carrier. Oddělit podporu návrhu od vynucení návrhu. Zaznamenat kde route představuje create na scope a kde update konkrétního existujícího recordu.

**Konkrétní výstup:** Capability matrix z přesného catalog snapshotu s call-sites a kandidáty administrativní friction.
**Evidence leafu:** řádek `CORE-01-T01` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-01-T02 — Sestavit role a journey matici

Pro admina, operátora, schvalovatele a omezeného pracovníka vypsat potřebné run/propose/approve, read a field práva v tenant/LE scope. Configure permission nepovažovat automaticky za business run a schvalovatele bez run nepovažovat za způsobilého executor.

**Konkrétní výstup:** Journey→role→exact capability/scope matice s rozdílem bootstrap a skutečného tenant nastavení.
**Evidence leafu:** řádek `CORE-01-T02` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-01-T03 — Rozdělit ownership každého pravidla

Rozlišit Core permission a owner business condition. Cenová tolerance patří Pricing, nákupní přístup a limit příslušnému Commerce ownerovi, účel a eligibility Privacy. Stejná settings obrazovka nesmí z těchto pravidel udělat centrální Core tabulku.

**Konkrétní výstup:** Owner-local config/API mapa a seznam pravidel, která nejsou SpiceDB grant.
**Evidence leafu:** řádek `CORE-01-T03` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-01-T04 — Vyjádřit execution a business podmínky odděleně

Navrhnout dvě souběžné dimenze: Core run nebo proposal/mandate; a aktuální owner podmínky platné v obou režimech. Direct run neznamená vypnutí business review. Stanovit kdy navržený tenant review vyvolá owner workflow a jak se opře o neutrální mandate mechanismus bez duplicity.

**Konkrétní výstup:** Konkrétní decision flow pro direct/proposal a owner condition se dvěma pozitivními a negativními příklady.
**Evidence leafu:** řádek `CORE-01-T04` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-01-T05 — Navrhnout použitelné role presety

Sestavit malé business presety obsahující skutečně potřebné read/write/field capabilities pro konkrétní práci. Před aktivací zobrazit přesný scope/diff; neudělit blanket tenant-wide přístup nebo export jen pro pohodlí.

**Konkrétní výstup:** Preset specifikace, effective permission preview a scope/field regression příklady.
**Evidence leafu:** řádek `CORE-01-T05` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-01-T06 — Popsat správu a změnu konfigurace

Určit kdo smí změnit roli a kdo doménovou policy, audit a effective revision. Vyhodnotit dopad na existing proposals, queued jobs, in-flight intent a revocation. Klientská volba nezmění server authorization.

**Konkrétní výstup:** Owner-specific config lifecycle, permission na edit, audit a revocation/currentness kontrakt.
**Evidence leafu:** řádek `CORE-01-T06` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-01-T07 — Vyřešit adopci nových capabilities

Zpracovat stale Full access snapshot po releasu. Posoudit opt-in automatickou adopci pouze publikovaných kompatibilních routine capabilities ve vybraném balíku; sensitive/critical, export/admin a rozšíření scope oddělit. Nezaměnit nové capability s pouhou změnou popisu.

**Konkrétní výstup:** Adoption diff, explicitní bounds, default a migration preview bez automatického rozšíření citlivé autority.
**Evidence leafu:** řádek `CORE-01-T07` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-01-T08 — Oddělit direct run a vlastní approval

Doložit Core permitted/forbidden versus Shell current forbidden. Nezávislost u raisesAuthority se týká schválení příslušného proposal, nikoli univerzálního four-eyes pro každou direct admin operaci. Re-use CORE-02 case namísto zavedení druhé approval logiky.

**Konkrétní výstup:** Přesná self-approval pravidla po cestách a mapování na CORE-02-C08.
**Evidence leafu:** řádek `CORE-01-T08` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-01-T09 — Navrhnout migraci existujících tenantů

Inventarizovat stávající role/presety a kompatibilitu bez zápisu. Připravit preview změn a postup zachování existujících omezení; žádná automatická plošná relaxace grants nebo změna risk klasifikace.

**Konkrétní výstup:** Migration/cutover návrh, explicitní opt-in změny a rollback konfigurace u canonical ownera.
**Evidence leafu:** řádek `CORE-01-T09` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-01-T10 — Omezit první sadu tenant options

Doporučit minimum srozumitelných voleb bez obecného policy DSL. U každé určit zlepšenou journey, provozní náklad alternativy, zakázanou journey která zůstane zakázaná, a canonical ownera.

**Konkrétní výstup:** Policy-options specifikace s defaultem PROPOSED, alternativou a konkrétním acceptance.
**Evidence leafu:** řádek `CORE-01-T10` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

## 5. Tenant volby a hranice rozhodování

- **PROPOSED:** Role presety s potřebnými field groups a explicitním preview; jejich obsah a default vyžadují konkrétní posouzení scope.
- **PROPOSED:** Podporované execution workflow přímý run nebo proposal/mandate; owner business podmínky se uplatní v obou a zůstávají u původního ownera.
- **PROPOSED:** Opt-in routine adoption ve zvoleném kompatibilním balíku bez budoucího neomezeného Full access a bez automatického citlivého exportu.

Tyto konkrétní produktové defaulty a nové workflow nejsou automaticky schválené. Popsat dnešní chování, navržený nejmenší rozdíl, alternativu, doménového ownera, dopad a případný skutečný nerozhodnutý PO rozpor. Neptat se znovu na již schválené repo směrování, owner izolaci nebo samotnou přípravu analýzy. Požadavek na vlastní návrh není oprávnění aktivovat jej v produktu.

**Pevné hranice:** tenant isolation; current identity a skutečné permission; příslušné owner business podmínky a relevantní Privacy blockers; přesný původní intent a pravdivá evidence. Tenant volba nefalšuje classification, neudělá z výpadku allow a nenahradí chybějící provider. Lidské schválení, automatický runtime recheck a doménový stav pojmenovat odděleně.

## 6. Konečná acceptance matice

Každý case má samostatné ID a výchozí stav **NOT_RUN**. Při běhu doplnit skutečnou veřejnou route/entrypoint, actor, tenant/LE scope, účinnou konfiguraci a migrace, product/test SHA, příkaz/run ID a substitution hranice. Úspěch vyžaduje skutečný owner effect či autorizovaný read; negativní case také důkaz absence nepovoleného účinku. Statický nález není PASS a test double není produkční gateway E2E.

### CORE-01-C01 — Lidský run přímo

```gherkin
Given lidská role má platný run, správný scope a všechny owner podmínky jsou splněny
When provede podporovanou sensitive aktualizaci
Then samotná sensitive klasifikace nevytvoří nutnost dalšího proposal; skutečný owner effect zůstane auditovaný
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-01-C02 — Propose-only bez run

```gherkin
Given role má propose, ale nemá run pro podporovanou Action
When pokusí se o přímé provedení
Then dostane přesný approval-required výsledek bez business effect a může použít podporovaný návrh
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-01-C03 — Business podmínka platí i při run

```gherkin
Given Core permission je ALLOWED a Pricing current policy požaduje review cenové výjimky
When uživatel spustí cenovou změnu
Then Pricing rozhodne vlastní podmínku; Core grant ji nepřebije a BFF nevymyslí nové allow
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-01-C04 — Revokace během čekání

```gherkin
Given proposal nebo queued práce dříve měla platnou autoritu
When tenant autoritu odvolá před execution boundary
Then nový effect nepoužije staré allow; historický committed receipt zůstane pravdivý
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-01-C05 — Omezená adoption

```gherkin
Given release přidal rutinní kompatibilní capability a citlivý export
When tenant má opt-in jen pro konkrétní routine balík
Then export ani nový nepokrytý scope se automaticky neudělí a diff zůstane vysvětlitelný
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-01-C06 — Integrita tenant nastavení

```gherkin
Given klient tvrdí jiný režim nebo risk než canonical owner policy a katalog
When backend vyhodnotí požadavek
Then použije skutečnou aktuální konfiguraci a permission; klientské tvrzení autoritu nerozšíří
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

## 7. Dependencies, handoff a canonical výstupy

**Tvrdé upstream dependencies:** `CTRL-01`.
**Handoff references:** `ARCH-01`, `CORE-02`, `CORE-03`, `BUS-01`.

Kromě výslovných hard dependencies jsou odkazy koordinací, nikoli zákazem nezávislé analýzy. Chybějící handoff blokuje pouze konkrétní tvrzení/case, které jej potřebují; netvořit kruhové blokace celých children.

CORE-02 přebírá konkrétní workflow/mandate a self-approval hranice; CORE-03 dodává potřebné field groups; BUS-01 a jednotliví business owners vlastní své review podmínky. ARCH-01 ověří federované nastavení bez centralizace.

V adresáři `ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/CORE-01/` odevzdat:
- `assignment.json`: fixní scope, owner, task/case IDs, budget, authority digest, vstupní fingerprint a repo routing.
- `leaf-results.json`: kompletní výstupy všech 10 leafů, dohledatelná fakta, hypotézy a návrhy.
- `owner-contracts.json`: canonical fact/config/decision owner, veřejné hrany/verze, izolace a failure kontrakty.
- `policy-options.json`: podporované tenant možnosti, doporučený default, alternativy, invarianty a oddělená autorita rozhodnutí.
- `acceptance.json`: všech 6 cases, samostatný execution status a evidence level; nevykonané cases zůstávají NOT_RUN/BLOCKED s konkrétním důvodem.
- `result.json` a nezávislé `review.json`: závěr, pokrytí, nálezy, vazby na existující issues a konečný stav. Čitelný `report.md` může přidat syntézu, nenahrazuje povinná data.

## 8. Bounded RLM, review a ukončení

Řídit se společným PROCESS, jedním run_id, aktuální baseline a jedním canonical ledger writerem. Nejvýše čtyři souběžní agents včetně koordinátora/reviewera; worker nevytváří vlastní neomezený podstrom. Pro leaf jeden primary průchod, jeden nezávislý review a nanejvýš jedno cílené doplnění na konkrétní důkazní mezeru; technický resume pouze nad nezměněným fingerprintem. Po dvou stejných pokusech bez nové evidence skončit s přesnou blokací. Žádné nekonečné retry, automatické requeue nebo vytváření dalších issues kvůli neúplnosti.

Existující testy lze spustit jen v bezpečné izolované dočasné kopii mimo source checkout podle PROCESS. Neměnit produkt, jeho testy ani live konfiguraci; žádné live platby, cloud deployment, destrukce či čtení secrets/.env. Pokud povinný Ontos důkaz vyžaduje nepovolenou změnu, case zůstane pravdivě neprovedený s konkrétním blockerem. Demo-only validace je oddělená `NOT_RUN` / `NO_AGENT_ACCESS`, bez closure gate a bez čekání na follow-up.

**Definition of Done analytického child:** všechny stabilní leaf/case IDs mají výsledek nebo konkrétní blokaci; review vypořádá závažné rozpory; evidence nepřisuzuje nepřístupnému demu neověřená fakta; minimum navržené nápravy má doménového ownera a veřejný kontrakt; žádný write do Ontos. `SEALED` znamená uzavřený analytický balík, nikoli automaticky PASS produktu.


## Cross-audit scope routing — 2026-11-26 (závazné)
Tento issue je jediný vykonavatel níže uvedených převzatých požadavků z #38. Větev `audit/2026-11-privacy-tenant-controls`. Původní #38 IDs jsou traceability/coverage requirements **uvnitř existujících** CORE-01-T07/T09/T10; CORE-01-C04/C05/C06; nejsou další runnable work items. Přiřaď každý ID k jednomu existujícímu leaf/case, rozšiř jen chybějící assertion. Jeden společný native průchod/trace pro identické assertion a fingerprint, nikoli dva testy/návrhy. Když se skutečný test nedá vykonat, zapiš NOT_RUN/BLOCKED; žádný fake PASS. #39 vlastní globální graph/cycle/technical dependency audit; #38 pouze své unikátní template/consumer delty. Přečti [cross-audit-routing.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing.json). Závazné i při samostatném issue assignmentu. Žádný product write, PARK/LATER activation ani demo gate.
- **Převzato z [#78](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/OPS-02.md) / `OPS-02-T01` (leaf)** — Trace published authorization release, module declarations/catalog, Core projection/SpiceDB, tenant scope and current roles; identify evidence for existing-env capability gap.
- **Převzato z [#78](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/OPS-02.md) / `OPS-02-T02` (leaf)** — Map fresh DB bootstrap vs existing environment, upgrade vs release promotion, role preset revision and owner-local readiness readback; distinguish installed/deployed/active/authorized.
- **Převzato z [#78](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/OPS-02.md) / `OPS-02-T03` (leaf)** — Prověřit whether new capability is automatic legitimate adopted default or requires explicit owner/admin grant; preserve old revocations, no blanket widening.
- **Převzato z [#78](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/OPS-02.md) / `OPS-02-T04` (leaf)** — Navrhnout migration/adoption path for compatible new capability: versioned catalog, scoped authorization intent, idempotent readback, clear incomplete/denied/unavailable states.
- **Převzato z [#78](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/OPS-02.md) / `OPS-02-T05` (leaf)** — Analyze rollout/rollback and mixed version, existing tenant overrides and module states; no manual SQL bypass, no rewrite historical evidence.
- **Převzato z [#78](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/OPS-02.md) / `OPS-02-T06` (leaf)** — Prove native fresh and upgraded tenant acceptance with positive/negative assertions; document actual pending issues rather than duplicate patch.
- **Převzato z [#78](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/OPS-02.md) / `OPS-02-E01` (case)** — OPS-02-E01 Given Fresh tenant authorized Media capability When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then allowed; existing upgrade with explicit adoption → same correct scope.
- **Převzato z [#78](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/OPS-02.md) / `OPS-02-E02` (case)** — OPS-02-E02 Given Revoked existing grant When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then upgrade never resurrects it.
- **Převzato z [#78](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/OPS-02.md) / `OPS-02-E03` (case)** — OPS-02-E03 Given Missing adoption When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then typed readiness evidence, not Privacy denial.
- **Převzato z [#78](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/OPS-02.md) / `OPS-02-E04` (case)** — OPS-02-E04 Given Rollback When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then no rights widening, existing history preserved.

Scope: Role preset/authorization release/capability adoption existing tenant vs fresh #24, včetně konkrétní Media gap. #95 first tenant bootstrap, #96 Composition install/activation, #28 error diagnostics. Žádný druhý rollout/adoption proposal.. Výstup: cross-audit coverage map source_id → canonical leaf/case + evidence refs + disposition v result.json; review jen v tomto ownerovi.