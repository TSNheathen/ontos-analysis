<!-- ontos-privacy-tenant-controls:2026-11:CORE-04 -->

**Závazné PO rozhodnutí DEC-23 — demo není closure gate:** Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.

# [Privacy governance][CORE-04] Oddělené human, agent a workload režimy automatizace

**Umbrella:** [#12](https://github.com/TechsioCZ/ontos-analysis/issues/12) · **Proces:** [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md) · **Pracovní větev:** [audit/2026-11-privacy-tenant-controls](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls)

## 0. Repozitáře, mandát a pravdivý stav

- **WORKING + OUTPUT:** `TechsioCZ/ontos-analysis`, branch `audit/2026-11-privacy-tenant-controls`. Cwd, návrhy, evidence i případné analytické opravy patří sem.
- **SOURCE READ ONLY:** `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33` je přípravná baseline. CTRL-01 připne při skutečném spuštění aktuální main a změny proti této baseline; důkazy různých SHA nemíchat.
- Produktové cesty `app/verticals/...`, `app/packages/...`, `app/apps/...` a produktové `docs/...` v tomto issue patří **SOURCE repozitáři Ontos**, nikoli pracovnímu cwd ontos-analysis. Absence `app/` v working repu není nález chybějící implementace. Nedostupný source je přístupová blokace.
- **Výstup:** `ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/CORE-04/`. Žádný output ani build/cache artefakt nevznikne v read-only source checkoutu. Žádné zápisy do Ontos souborů, branchí, issues, komentářů, labels, PR ani dependency objektů.
- Autorizovaný rozsah tohoto zadání je analýza, dostupné bezpečné ověření a konkrétní návrh. Vytvoření issue nespouští harness ani implementaci. Audit `NOT_STARTED`, lokální preflight `NOT_RUN`, všechny níže uvedené cases `NOT_RUN`.
- Dev/QA demo v jiném účtu/repu je nedostupné. Hlášení o něm zůstává `REPORTED_UNVERIFIED`; nevymýšlet jeho build, konfiguraci ani příčinu incidentu. Neaktivovat přiložené projektové soubory bez samostatného pokynu.

## 1. Cíl a výchozí evidence

Posoudit konkrétní hrubé zákazy agentům a provozní potřeby integrací. Navrhnout omezenou podporovanou matici tenant možností bez vydávání agenta za system workload a bez oslabení průniku person ∩ agent ∩ connection ceiling.

V `decision/engine.ts` agentTier zakazuje kind admin a requested mode approve vždy. Pro run a non-routine risk zakazuje read/field_read/export. Ostatní non-routine run vyžaduje podporované propose i approve; ephemeral se odmítá. Routine reads nejsou tímto pravidlem plošně zakázané a přesné field_write chování vyžaduje descriptor/modes. Human/agent permission graph a registered integration/service/system workload admission nejsou totožný model; API key ani lidský grant samy nejsou workload binding.

Výsledek musí odlišit doložený kód a kontrakt, runtime důkaz, hypotézu a návrh změny. Stav GitHub issue/PR, GOLD dokument ani test s nahrazenou authority samy neprokazují fungující veřejný E2E průchod.

## 2. MicroVertical ownership — ACCEPTED_BY_USER

Požadavek uživatele na skutečné oddělení ownerů je **ACCEPTED_BY_USER**, není čekajícím návrhem. Každá MicroVertical vlastní canonical data, tenant konfiguraci, business pravidla, rozhodnutí, persistence/migrations, události a lifecycle své domény. Core dodává neutrální identitu, scope, permission, mandate a audit mechanismy; nevlastní univerzální business engine. Symmy vlastní transport/mapping/orchestraci integrační práce; cílový owner vlastní účinek. Jedna tenant obrazovka skládá veřejná owner API a nevytváří druhý policy store.

| Owner | Vlastní autorita a výstup |
|---|---|
| Core | Actor identity, person/agent/connection intersection, capability modes, scope a registered workload enrollment. |
| Business MicroVertical | Podporovaná automatizace vlastní operace, business policy a její tenant konfigurace. |
| Integration owner | Zdroj/route, skutečný vykonavatel, job lifecycle a veřejné declared calls. |
| Privacy | Příslušný účel, facts a eligibility; výsledek nenahrazuje Core ani owner execute authority. |

U každé dotčené hranice doložit ownera faktu/config/decision, publikovaný kontrakt/verzi, caller a receiver, actor/scope, currentness, effect a failure semantics. Žádné cross-owner private imports, cizí SQL/repository, předávání cizího SQL executoru, shared business transakce nebo zápis do cizího schema. Sdílená platforma není důkaz porušení ownership; samotný samostatný package zase není důkaz nezávislého deploye. Ověřit veřejný průchod, samostatnou kompatibilní změnu ownera a failure isolation. Pokud testovací prostředí chybí, uvést konkrétní omezení, nikoli tvrdit splnění.

## 3. Výchozí source anchors

- [app/docs/architecture/AUTHORIZATION.md](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/docs/architecture/AUTHORIZATION.md) — Human/agent/workload hranice a capability policy.
- [app/packages/core-runtime/src/access/decision/engine.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/packages/core-runtime/src/access/decision/engine.ts) — agentTier, effective modes a jeden konzistentní permission snapshot.
- [app/packages/core-runtime/src/access/model.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/packages/core-runtime/src/access/model.ts) — Actor, capability a scope model.
- [app/packages/core-runtime/src/access/enforcement/service.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/packages/core-runtime/src/access/enforcement/service.ts) — Skutečné human/agent versus workload enforcement cesty.
- [app/verticals/symmy-integration/src/registered-workload-calls.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/symmy-integration/src/registered-workload-calls.ts) — Declared přesné integrační workload calls.

Každý použitý anchor při běhu znovu navázat na přesný SHA a symbol/call-site. Číst producer → kontrakt → consumer i opačně; nevyvozovat celou cestu z názvu souboru. Existující související Ontos issues/PR pouze načíst, zapsat URL, aktualizaci a snapshot/hash; duplikáty nepřidávat. Aktuální explicitní PO požadavek, source kontext a Accepted ADR oddělit od popisu implementace.

## 4. Konečný seznam leaf úkolů

### CORE-04-T01 — Inventarizovat skutečné aktéry

Odlišit human Principal, agent connection, integration/service/system workload a delegovaný subject. Pro každou dotčenou veřejnou cestu zapsat skutečný typ, identity issuer, scope, SpiceDB decision nebo workload binding registry.

**Konkrétní výstup:** Actor/call-path tabulka; žádná univerzální záměna service account a agent.
**Evidence leafu:** řádek `CORE-04-T01` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-04-T02 — Doložit přesnou current risk matici

Rozepisovat kind × risk × mode × ephemeral podle agentTier a publikovaných descriptors. Admin/approve zakázat vždy; non-routine read/field_read/export zvlášť; ostatní non-routine jen podporovaný proposal. Routine read nepopsat jako zakázaný bez jiného doloženého gate.

**Konkrétní výstup:** Current decision matrix a konkrétní legitimní journey blokovaná přesným pravidlem, ne obecný názor na agenty.
**Evidence leafu:** řádek `CORE-04-T02` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-04-T03 — Navrhnout konečnou supported target matici

Pro odůvodněné journey navrhnout konkrétní capability, scope a field rozsah. Nový podporovaný sensitive read je explicitní produktová změna; tenant nesmí změnit risk=sensitive na routine jako workaround.

**Konkrétní výstup:** PROPOSED actor/capability matrix, nejmenší rozsah a pozitivní i negativní acceptance.
**Evidence leafu:** řádek `CORE-04-T03` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-04-T04 — Zachovat průnik autorit

Doložit person, agent a connection ceiling jako průnik, nikoli součet grants. Zahrnout parent record read, field classification, target/scope a aktuální membership. Pouhá širší role agenta nesmí doplnit chybějící právo člověka.

**Konkrétní výstup:** Authority chain a denied/allowed příklady ze stejného konzistentního snapshotu.
**Evidence leafu:** řádek `CORE-04-T04` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-04-T05 — Prověřit workload enrollment a revocation

Navázat INT-01 a current source/PR #1536 snapshot. Určit kdo smí enrollovat/revokovat konkrétní workload binding a incarnation, co prokazuje module credential a co představuje business authority. Nepředpokládat merged stav otevřeného návrhu.

**Konkrétní výstup:** Workload setup/revocation kontrakt a current-versus-proposed evidence; žádný obecný API-key allow.
**Evidence leafu:** řádek `CORE-04-T05` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-04-T06 — Vymezit potřebná data pro asistenci

Pro podporovanou asistenci vypsat minimální údaje a účel použití. Nepovolit automaticky bulk export, bezpečnostní tajemství nebo jiného zpracovatele mimo smluvený kontrakt; data zůstávají u canonical ownera.

**Konkrétní výstup:** Scoped read/field potřebnost, recipient/processor hranice a veřejné API handoffy.
**Evidence leafu:** řádek `CORE-04-T06` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-04-T07 — Vymezit autonomii zapisování

Oddělit podporované routine write, proposal a owner business review. Citlivé operace posoudit individuálně podle modes; identity-bound a admin hranice neobcházet. System workload není automaticky univerzální autorita na vše co agent nesmí.

**Konkrétní výstup:** Tenant option table s konkrétními operacemi, defaulty PROPOSED a pevnými invarianty.
**Evidence leafu:** řádek `CORE-04-T07` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-04-T08 — Prověřit revokaci a queued práci

Ověřit konec connection, deaktivaci původního člověka, změnu role a source route během fronty. Nová identity nepřevezme původní effect s jinou autoritou; uncertain commit musí použít originální recovery identitu.

**Konkrétní výstup:** Queue/currentness/recovery matice se změnami authority mezi admission a poslední kontrolovatelnou hranicí.
**Evidence leafu:** řádek `CORE-04-T08` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-04-T09 — Doložit owner outage a isolation

Samostatné dostupné reads nesmí vzniknout centrálním skladem osobních dat. Výpadek povinného ownera má přesný scoped failure; optional outage nesmí bez důvodu blokovat nezávislou journey. Nevydávat stará nepovolená data jako fallback.

**Konkrétní výstup:** Veřejné outage výsledky, negative private access a independent owner version/restart proof.
**Evidence leafu:** řádek `CORE-04-T09` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

## 5. Tenant volby a hranice rozhodování

- **PROPOSED:** Podporované scoped agent reads potřebné pro konkrétní journey, nikoli globální agent allow.
- **PROPOSED:** Jednorázový řízený workload setup a rutinní běhy v jeho přesném current scope; source/business konfigurace patří vlastním ownerům.
- **PROPOSED:** Tenant volba jen v explicitně podporovaném operation matrix; žádná klientská změna risk, actor kind ani identity-bound pravidel.

Tyto konkrétní produktové defaulty a nové workflow nejsou automaticky schválené. Popsat dnešní chování, navržený nejmenší rozdíl, alternativu, doménového ownera, dopad a případný skutečný nerozhodnutý PO rozpor. Neptat se znovu na již schválené repo směrování, owner izolaci nebo samotnou přípravu analýzy. Požadavek na vlastní návrh není oprávnění aktivovat jej v produktu.

**Pevné hranice:** tenant isolation; current identity a skutečné permission; příslušné owner business podmínky a relevantní Privacy blockers; přesný původní intent a pravdivá evidence. Tenant volba nefalšuje classification, neudělá z výpadku allow a nenahradí chybějící provider. Lidské schválení, automatický runtime recheck a doménový stav pojmenovat odděleně.

## 6. Konečná acceptance matice

Každý case má samostatné ID a výchozí stav **NOT_RUN**. Při běhu doplnit skutečnou veřejnou route/entrypoint, actor, tenant/LE scope, účinnou konfiguraci a migrace, product/test SHA, příkaz/run ID a substitution hranice. Úspěch vyžaduje skutečný owner effect či autorizovaný read; negativní case také důkaz absence nepovoleného účinku. Statický nález není PASS a test double není produkční gateway E2E.

### CORE-04-C01 — Konkrétní podporovaný agent read návrh

```gherkin
Given navržená capability dovoluje potřebný scoped read a person, agent i connection splní své podmínky
When agent načte veřejnou owner cestu
Then vydá jen podporovaná pole a scope; nevznikne nový obecný export ani soukromý datový store
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-04-C02 — Chybějící právo člověka

```gherkin
Given agent má potřebný grant, ale jeho člověk ne
When agent žádá cílový record
Then průnik autorit jej odmítne bez read/write efektu
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-04-C03 — Connection ceiling

```gherkin
Given person i agent mají širší práva, ale connection povoluje jen konkrétní profil
When agent žádá jiný profil
Then ceiling přístup omezí; širší individuální role se nesčítají
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-04-C04 — Předstíraný system workload

```gherkin
Given agent předá module credential bez skutečného oprávněného registered bindingu
When receiver vyhodnotí operation context
Then nevydá agenta za workload a nepřidělí mu business authority
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-04-C05 — Revokace queued práce

```gherkin
Given agent návrh nebo job měl platné witnesses
When connection či membership zanikne před dalším effectem
Then nový effect nepoužije starou autoritu a committed minulý receipt se nepřepíše
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-04-C06 — Risk a mode bypass

```gherkin
Given tenant pošle klientský routine risk nebo požaduje approve pro agenta
When backend načte skutečný katalog a actor policy
Then použije vlastní risk/modes; admin/approve hranice neobejde změnou requestu
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-04-C07 — Independent owner failure

```gherkin
Given jedna required owner cesta je unavailable a jiná nezávislá má všechny předpoklady
When agent/workload provádí obě oddělené operace
Then dotčená cesta vrátí přesný failure, druhá nepoužije private fallback ani nezdědí bezdůvodný globální zákaz
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

## 7. Dependencies, handoff a canonical výstupy

**Tvrdé upstream dependencies:** `CTRL-01`.
**Handoff references:** `CORE-01`, `CORE-02`, `INT-01`, `PRIV-01`.

Kromě výslovných hard dependencies jsou odkazy koordinací, nikoli zákazem nezávislé analýzy. Chybějící handoff blokuje pouze konkrétní tvrzení/case, které jej potřebují; netvořit kruhové blokace celých children.

INT-01 převezme workload setup, PRIV-01 exact processing evidence, CORE-02 supported proposal a CORE-01 tenant presentation. Business owners musí explicitně potvrdit podporovaný kontrakt; Core nepřebírá jejich doménové rozhodování.

V adresáři `ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/CORE-04/` odevzdat:
- `assignment.json`: fixní scope, owner, task/case IDs, budget, authority digest, vstupní fingerprint a repo routing.
- `leaf-results.json`: kompletní výstupy všech 9 leafů, dohledatelná fakta, hypotézy a návrhy.
- `owner-contracts.json`: canonical fact/config/decision owner, veřejné hrany/verze, izolace a failure kontrakty.
- `policy-options.json`: podporované tenant možnosti, doporučený default, alternativy, invarianty a oddělená autorita rozhodnutí.
- `acceptance.json`: všech 7 cases, samostatný execution status a evidence level; nevykonané cases zůstávají NOT_RUN/BLOCKED s konkrétním důvodem.
- `result.json` a nezávislé `review.json`: závěr, pokrytí, nálezy, vazby na existující issues a konečný stav. Čitelný `report.md` může přidat syntézu, nenahrazuje povinná data.

## 8. Bounded RLM, review a ukončení

Řídit se společným PROCESS, jedním run_id, aktuální baseline a jedním canonical ledger writerem. Nejvýše čtyři souběžní agents včetně koordinátora/reviewera; worker nevytváří vlastní neomezený podstrom. Pro leaf jeden primary průchod, jeden nezávislý review a nanejvýš jedno cílené doplnění na konkrétní důkazní mezeru; technický resume pouze nad nezměněným fingerprintem. Po dvou stejných pokusech bez nové evidence skončit s přesnou blokací. Žádné nekonečné retry, automatické requeue nebo vytváření dalších issues kvůli neúplnosti.

Existující testy lze spustit jen v bezpečné izolované dočasné kopii mimo source checkout podle PROCESS. Neměnit produkt, jeho testy ani live konfiguraci; žádné live platby, cloud deployment, destrukce či čtení secrets/.env. Pokud povinný Ontos důkaz vyžaduje nepovolenou změnu, case zůstane pravdivě neprovedený s konkrétním blockerem. Demo-only validace je oddělená `NOT_RUN` / `NO_AGENT_ACCESS`, bez closure gate a bez čekání na follow-up.

**Definition of Done analytického child:** všechny stabilní leaf/case IDs mají výsledek nebo konkrétní blokaci; review vypořádá závažné rozpory; evidence nepřisuzuje nepřístupnému demu neověřená fakta; minimum navržené nápravy má doménového ownera a veřejný kontrakt; žádný write do Ontos. `SEALED` znamená uzavřený analytický balík, nikoli automaticky PASS produktu.


## Cross-audit scope routing — 2026-11-26 (závazné)
Tento issue je jediný vykonavatel níže uvedených převzatých požadavků z #38. Větev `audit/2026-11-privacy-tenant-controls`. Původní #38 IDs jsou traceability/coverage requirements **uvnitř existujících** CORE-04-T01/T02/T04/T05/T07/T08; CORE-04-C02/C04/C05/C06; nejsou další runnable work items. Přiřaď každý ID k jednomu existujícímu leaf/case, rozšiř jen chybějící assertion. Jeden společný native průchod/trace pro identické assertion a fingerprint, nikoli dva testy/návrhy. Když se skutečný test nedá vykonat, zapiš NOT_RUN/BLOCKED; žádný fake PASS. #39 vlastní globální graph/cycle/technical dependency audit; #38 pouze své unikátní template/consumer delty. Přečti [cross-audit-routing.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing.json). Závazné i při samostatném issue assignmentu. Žádný product write, PARK/LATER activation ani demo gate.
- **Převzato z [#72](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CORE-01.md) / `CORE-01-T01` (leaf)** — Inventarizovat require_access_principal_kinds triggers pro access_roles, revisions, assignments, memberships, teams, delegations, change decisions, consent snapshots, mandates a decision logs; FK/nullable/RLS a read contracts.
- **Převzato z [#72](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CORE-01.md) / `CORE-01-T02` (leaf)** — Trace každý writer (bootstrap, portal, human Action, workload, agent, integration, migration) a test; vytvořit field semantic matrix author/approver/executor/subject/recorded-by.
- **Převzato z [#72](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CORE-01.md) / `CORE-01-T03` (leaf)** — Pro každé human-only pole rozhodnout, zda vyjadřuje nutný skutečný human decision nebo technický zapisovatel. Nezrušit human mandate/approval guard plošně.
- **Převzato z [#72](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CORE-01.md) / `CORE-01-T04` (leaf)** — Prověřit import, bootstrap a deterministic roles/revisions, automated membership changes, absent human and revoked authority; porovnat source provenance vs fiktivní identity.
- **Převzato z [#72](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CORE-01.md) / `CORE-01-T05` (leaf)** — Navrhnout minimální additive schema/contract změnu pro prokázaný mismatch, migration truth preservation, old readers compatibility, audit and permission guards; žádný fake system-as-human.
- **Převzato z [#72](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CORE-01.md) / `CORE-01-T06` (leaf)** — Navrhnout native tests s real DB triggers, valid human approval + system execution, non-human denied approval, unauthorized cross-tenant writes, existing history.
- **Převzato z [#72](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CORE-01.md) / `CORE-01-E01` (case)** — CORE-01-E01 Given Skutečný human schválí, workload provede When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then audit rozliší oba; žádná záměna target subject.
- **Převzato z [#72](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CORE-01.md) / `CORE-01-E02` (case)** — CORE-01-E02 Given System bez práva human approval When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then denied, žádný grant.
- **Převzato z [#72](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CORE-01.md) / `CORE-01-E03` (case)** — CORE-01-E03 Given Bootstrap role z přijaté platform definice When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then evidence skutečné provenance, ne falešné autorství.
- **Převzato z [#72](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CORE-01.md) / `CORE-01-E04` (case)** — CORE-01-E04 Given Migrovaný historický záznam When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then zachovat původní evidence a nejistotu.
- **Převzato z [#73](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CORE-02.md) / `CORE-02-T01` (leaf)** — Najít attributionOf a všechny call-sites, passed actor, target principal, createdBy/assignedBy/recordedBy; citovat exact branch a tests.
- **Převzato z [#73](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CORE-02.md) / `CORE-02-T03` (leaf)** — Rozliš legitimní target attribution od tvrzení o vykonavateli nebo rozhodovateli; ověřit zda druhá evidence už drží origin actor/executor.
- **Převzato z [#73](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CORE-02.md) / `CORE-02-T05` (leaf)** — Navrhnout owner-local schema/readback only where semantics mismatch; migration historical evidence neoznačit target jako approver; preserve least privilege.
- **Převzato z [#73](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CORE-02.md) / `CORE-02-T06` (leaf)** — Native acceptance scénáře dle actual active journey; crossref CORE-01 a TechsioCZ/ontos-analysis#27 bez cyklické hard dependency.
- **Převzato z [#73](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CORE-02.md) / `CORE-02-E01` (case)** — CORE-02-E01 Given Machine provisioned role pro human target When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then audit pravdivě odliší target a executor.

Scope: Core human-only trigger/writer/attribution matrix a invarianty approval patří do #27; #24 role policy, #25 real approval→execute, #95 bootstrap jsou evidence consumers, nikoli druzí vlastníci stejné změny. attributionOf semantics #27; enrollment/claim/grant reachability a idempotency #102. Rozlišit skutečný actor/target; žádný fake human. #27 přebírá enrollment trace z #102.. Výstup: cross-audit coverage map source_id → canonical leaf/case + evidence refs + disposition v result.json; review jen v tomto ownerovi.