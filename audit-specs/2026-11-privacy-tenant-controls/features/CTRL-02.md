<!-- ontos-privacy-tenant-controls:2026-11:CTRL-02 -->

**Závazné PO rozhodnutí DEC-23 — demo není closure gate:** Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.

# [Privacy governance][CTRL-02] Finální integrace evidence, konečná E2E matice, review, report a řízené ukončení

**Umbrella:** [#12](https://github.com/TechsioCZ/ontos-analysis/issues/12) · **Proces:** [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md) · **Pracovní větev:** [audit/2026-11-privacy-tenant-controls](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls)

## 0. Repozitáře, mandát a pravdivý stav

- **WORKING + OUTPUT:** `TechsioCZ/ontos-analysis`, branch `audit/2026-11-privacy-tenant-controls`. Cwd, návrhy, evidence i případné analytické opravy patří sem.
- **SOURCE READ ONLY:** `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33` je přípravná baseline. CTRL-01 připne při skutečném spuštění aktuální main a změny proti této baseline; důkazy různých SHA nemíchat.
- Produktové cesty `app/verticals/...`, `app/packages/...`, `app/apps/...` a produktové `docs/...` v tomto issue patří **SOURCE repozitáři Ontos**, nikoli pracovnímu cwd ontos-analysis. Absence `app/` v working repu není nález chybějící implementace. Nedostupný source je přístupová blokace.
- **Výstup:** `ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/CTRL-02/`. Žádný output ani build/cache artefakt nevznikne v read-only source checkoutu. Žádné zápisy do Ontos souborů, branchí, issues, komentářů, labels, PR ani dependency objektů.
- Autorizovaný rozsah tohoto zadání je analýza, dostupné bezpečné ověření a konkrétní návrh. Vytvoření issue nespouští harness ani implementaci. Audit `NOT_STARTED`, lokální preflight `NOT_RUN`, všechny níže uvedené cases `NOT_RUN`.
- Dev/QA demo v jiném účtu/repu je nedostupné. Hlášení o něm zůstává `REPORTED_UNVERIFIED`; nevymýšlet jeho build, konfiguraci ani příčinu incidentu. Neaktivovat přiložené projektové soubory bez samostatného pokynu.

## 1. Cíl a výchozí evidence

Převzít výstupy všech ostatních 24 children, sjednotit důkazy a přesný návrh podle doménových ownerů, sestavit konečnou veřejnou E2E coverage matici a uzavřít analytický běh bez nekonečných opakování. Výstup musí být plnohodnotný reviewovatelný report a bounded handoff; ne slib hotové implementace nebo přístupného dema.

Tento child nevytváří novou produktovou autoritu. Integruje current code observations, skutečně provedené testy, neověřená dev/QA hlášení a konkrétní návrhy ostatních children. V přípravné fázi jsou všechny runtime cases NOT_RUN a audit NOT_STARTED. Terminální upstream výsledek může být také doložený BLOCKED; finální integrace nevyžaduje předstírané všechny zelené testy. Řídicí acceptance níže ověřují také konzistenci ledgeru/reportu; jejich artifact validation se nesmí označit za produktový gateway E2E.

Výsledek musí odlišit doložený kód a kontrakt, runtime důkaz, hypotézu a návrh změny. Stav GitHub issue/PR, GOLD dokument ani test s nahrazenou authority samy neprokazují fungující veřejný E2E průchod.

## 2. MicroVertical ownership — ACCEPTED_BY_USER

Požadavek uživatele na skutečné oddělení ownerů je **ACCEPTED_BY_USER**, není čekajícím návrhem. Každá MicroVertical vlastní canonical data, tenant konfiguraci, business pravidla, rozhodnutí, persistence/migrations, události a lifecycle své domény. Core dodává neutrální identitu, scope, permission, mandate a audit mechanismy; nevlastní univerzální business engine. Symmy vlastní transport/mapping/orchestraci integrační práce; cílový owner vlastní účinek. Jedna tenant obrazovka skládá veřejná owner API a nevytváří druhý policy store.

| Owner | Vlastní autorita a výstup |
|---|---|
| Koordinátor analýzy | Jediný canonical run ledger, source/evidence reconciliation, finální synthesis a stop. |
| Nezávislý reviewer | Důkazní a rozhodovací konzistence, konkrétní correction requests a konečný review stav. |
| Jednotliví MicroVertical owners | Vlastní doménové závěry, policy/kontrakt změny a budoucí implementační handoff; report jim autoritu nebere. |
| Report/rendering | Přesná čitelná prezentace skutečných dat a odkazů, nikoli nový business systém. |

U každé dotčené hranice doložit ownera faktu/config/decision, publikovaný kontrakt/verzi, caller a receiver, actor/scope, currentness, effect a failure semantics. Žádné cross-owner private imports, cizí SQL/repository, předávání cizího SQL executoru, shared business transakce nebo zápis do cizího schema. Sdílená platforma není důkaz porušení ownership; samotný samostatný package zase není důkaz nezávislého deploye. Ověřit veřejný průchod, samostatnou kompatibilní změnu ownera a failure isolation. Pokud testovací prostředí chybí, uvést konkrétní omezení, nikoli tvrdit splnění.

## 3. Výchozí source anchors

- [docs/README.md](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/docs/README.md) — Ověření source authority, kontextů a konfliktních závěrů.
- [docs/adr/0016-independently-deployable-microverticals.md](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/docs/adr/0016-independently-deployable-microverticals.md) — Invariant nezávislých owner seams při konsolidaci návrhů.
- [app/docs/architecture/AUTHORIZATION.md](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/docs/architecture/AUTHORIZATION.md) — Rozlišení Core permission/approval od business podmínek.
- [app/topology/authorization-catalog.json](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/topology/authorization-catalog.json) — Kontrola skutečných publikovaných capability/mode tvrzení napříč children.

Každý použitý anchor při běhu znovu navázat na přesný SHA a symbol/call-site. Číst producer → kontrakt → consumer i opačně; nevyvozovat celou cestu z názvu souboru. Existující související Ontos issues/PR pouze načíst, zapsat URL, aktualizaci a snapshot/hash; duplikáty nepřidávat. Aktuální explicitní PO požadavek, source kontext a Accepted ADR oddělit od popisu implementace.

## 4. Konečný seznam leaf úkolů

### CTRL-02-T01 — Rekonciliovat všech 24 upstream výsledků

Převzít exact stable keys, leaf/case IDs, input fingerprints, baseline SHA a terminal status. Nezměnit chybějící nebo blocked výstup na hotový. Dependency graf reprezentuje potřebu finálního převzetí všech výsledků, nikoli požadavek nekonečně opakovat jejich testy.

**Konkrétní výstup:** Kompletní upstream index a diff chybějících/duplicitních/stale artefaktů s přesným vlastníkem.
**Evidence leafu:** řádek `CTRL-02-T01` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CTRL-02-T02 — Sjednotit důkazní vrstvy a statusy

Oddělit SOURCE STATIC_OBSERVED, REPORTED_UNVERIFIED, HYPOTHESIS, PROPOSED, skutečný execution výsledek case a stav analytického úkolu. `SEALED` neznamená PASS a vytvořený issue není spuštěný audit. Rozporné baseline nezařadit pod jeden runtime výsledek.

**Konkrétní výstup:** Canonical status/evidence registry a seznam konkrétních opravených nesrovnalostí bez přepisování historie.
**Evidence leafu:** řádek `CTRL-02-T02` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CTRL-02-T03 — Integrovat owner a configuration mapu

Zkombinovat hranice pro Core, Privacy, Party/Commerce, Catalog, Pricing, Inventory, Symmy a downstream ownery. Každá option/decision má jednoho canonical ownera, public version a failure/currentness kontrakt. Report nesmí vytvořit druhý centrální policy model.

**Konkrétní výstup:** Cross-feature owner matrix a boundary register s aktuálními i navrženými kontrakty; accepted isolation oddělená od doloženého stavu.
**Evidence leafu:** řádek `CTRL-02-T03` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CTRL-02-T04 — Sestavit konečný human-step a blocker inventář

Pro jednotlivé journey vypsat skutečné lidské volby, automatické permission/Privacy/recheck gates a implementační či setup blokace. Duplicitní approval označit jen prokázaným stejným intentem/účelem. Rozlišit overkill, tenant workflow volbu, nutný invariant a unfinished wiring.

**Konkrétní výstup:** Prioritizovaný nálezový katalog s feature/owner, zdrojem, dopadem, příčinou a nejmenší nápravou.
**Evidence leafu:** řádek `CTRL-02-T04` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CTRL-02-T05 — Uzavřít finite E2E coverage matici

Navázat existing cases na skutečné public entrypoints a actor/scope: customer import, nový product, pricing/stock, approval→execute, consent/DSR/retention a relevantní downstream. Přidat jen konečné konkrétní chybějící cross-feature vazby v povoleném budgetu; nenavrhovat nekonečné nové child issues.

**Konkrétní výstup:** Coverage matice source→consumer→persistence/receipt, negativní ochrany, owner outage/redeploy a evidence limits.
**Evidence leafu:** řádek `CTRL-02-T05` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CTRL-02-T06 — Provedení pouze povolených cílených ověření

Je-li runtime autorizovaný a dostupný, spustit existující bezpečné testy v izolované kopii na přesné baseline. Nepsat nový produktový test ani měnit Ontos pro zelený výsledek. Chybějící povinnou Ontos fixture/provider vyjádřit jako konkrétní NOT_RUN/BLOCKED; externí demo vždy oddělit jako NOT_RUN / NO_AGENT_ACCESS bez closure blockeru a bez čekání na další schválení.

**Konkrétní výstup:** Skutečné command/run logs a evidence nebo přesné deferred proof zadání; žádné fake PASS/percent progress.
**Evidence leafu:** řádek `CTRL-02-T06` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CTRL-02-T07 — Uzavřít produktová rozhodnutí a handoff

Oddělit ACCEPTED_BY_USER owner/repo/process constraints od PROPOSED tenant defaultů a nových workflow. U návrhu uvést varianty, doporučení, ownera, config/migration/public contract změnu, acceptance a skutečný nerozhodnutý rozpor. Nenutit PO znovu potvrdit již daný směr.

**Konkrétní výstup:** Decision register a minimální implementační handoff podle ownerů; žádná implementace/deployment v tomto běhu.
**Evidence leafu:** řádek `CTRL-02-T07` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CTRL-02-T08 — Nezávisle zrevidovat konsolidaci

Reviewer projde source anchors, logiku permission versus business, current default wiring versus universální tvrzení, selfapproval nuance, snapshot atomicitu, repo routing a důkaz owner isolation. Jedna konkrétní correction vlna na závažnou mezeru; duplicitní zpětná vazba neobnovuje celý audit.

**Konkrétní výstup:** Review report s addressed/unresolved položkami a zdůvodněním, evidence odkazy a konečným disposition.
**Evidence leafu:** řádek `CTRL-02-T08` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CTRL-02-T09 — Vytvořit čitelný report a offline HTML

Připravit úplnou textovou synthesis, strojový manifest a jeden focused offline HTML dle vyžádaného humanlayer show-me. HTML používá skutečné feature/issue/count data, source odkazy, přehled repo rolí, vlastníky, bounded waves a proposed decisions. Prověřit desktop/mobile, filtry, klávesnici, bezpečné renderování a print; bez CDN nebo externího data fetch.

**Konkrétní výstup:** Report/HTML a lokální validační evidence; přípravné stavy jsou pravdivé a produktová políčka nejsou falešně zelená.
**Evidence leafu:** řádek `CTRL-02-T09` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CTRL-02-T10 — Zapečetit běh a zastavit

Jedním canonical writerem zapsat finální fingerprint, index výstupů, remaining blockers, přesně povolené budoucí kroky a stop. Staré Ontos issues automaticky neuzavírat. Resume je dovolen jen pro konkrétní nový input nebo technické pokračování podle PROCESS; žádný autorequeue kvůli nedostupnému prostředí.

**Konkrétní výstup:** Sealed analysis manifest, finální report/review, bounded follow-up a důkaz žádných Ontos mutations.
**Evidence leafu:** řádek `CTRL-02-T10` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

## 5. Tenant volby a hranice rozhodování

- **PROPOSED:** Konkrétní priorita a pořadí budoucích implementačních změn u původních ownerů, podle doloženého dopadu na legitimní journeys.
- **PROPOSED:** Tenant defaulty z children doporučit se zdrojem a tradeoff; nepovýšit je konsolidací na schválenou právní/business policy.
- **PROPOSED:** Konkrétní podoba reportu a přehledu výstupů. Read-only Ontos, izolované ownery a bounded proces jsou přijaté zadání, nikoli čekající produktové rozhodnutí.

Tyto konkrétní produktové defaulty a nové workflow nejsou automaticky schválené. Popsat dnešní chování, navržený nejmenší rozdíl, alternativu, doménového ownera, dopad a případný skutečný nerozhodnutý PO rozpor. Neptat se znovu na již schválené repo směrování, owner izolaci nebo samotnou přípravu analýzy. Požadavek na vlastní návrh není oprávnění aktivovat jej v produktu.

**Pevné hranice:** tenant isolation; current identity a skutečné permission; příslušné owner business podmínky a relevantní Privacy blockers; přesný původní intent a pravdivá evidence. Tenant volba nefalšuje classification, neudělá z výpadku allow a nenahradí chybějící provider. Lidské schválení, automatický runtime recheck a doménový stav pojmenovat odděleně.

## 6. Konečná acceptance matice

Každý case má samostatné ID a výchozí stav **NOT_RUN**. Při běhu doplnit skutečnou veřejnou route/entrypoint, actor, tenant/LE scope, účinnou konfiguraci a migrace, product/test SHA, příkaz/run ID a substitution hranice. Úspěch vyžaduje skutečný owner effect či autorizovaný read; negativní case také důkaz absence nepovoleného účinku. Statický nález není PASS a test double není produkční gateway E2E.

### CTRL-02-C01 — Úplnost a jedinečnost stromu

```gherkin
Given existují finální výsledky všech ostatních 24 keys a jejich leaf/case registrů
When koordinátor sestaví canonical manifest
Then žádný key nebo case není ztracen či zdvojen a hard dependencies odpovídají skutečnému scope
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CTRL-02-C02 — Rozdílná baseline

```gherkin
Given dva children používají různé product SHA nebo test substitution hranice
When report je porovnává pro jednu journey
Then rozdíl je explicitní, starý důkaz není vydán za aktuální E2E a případný cílený gap má konkrétní ownera
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CTRL-02-C03 — Neprovedený veřejný E2E

```gherkin
Given source analýza je doložená, externí demo agentům není přístupné nebo není dostupný povinný Ontos runtime/provider
When vznikne finální coverage a HTML
Then demo-only validace je NOT_RUN / NO_AGENT_ACCESS a neblokuje doporučení uzavřít implementované Ontos issue při splnění jeho vlastních acceptance; chybějící povinná Ontos evidence má vlastní NOT_RUN/BLOCKED; žádný falešný PASS
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CTRL-02-C04 — Permission versus owner rozhodnutí

```gherkin
Given Core run je ALLOWED, ale owner condition nebo relevantní Privacy blocker není splněn
When konsolidace počítá lidská schválení a navrhuje default
Then nepovažuje každý gate za druhého člověka a nenavrhuje vypnutí owner policy jako údajné odstranění duplicate approval
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CTRL-02-C05 — Snapshot a uncertain effect

```gherkin
Given mixed batch obsahuje nezávislé itemy, nedělitelný owner snapshot a lost ACK po možném commitu
When report sjednocuje recovery návrhy INT/Privacy/Core
Then oddělí jednotky, nevytvoří blind partial replacement ani slepý druhý zápis a zachová potvrzené receipts
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CTRL-02-C06 — Accepted invariants versus proposed defaults

```gherkin
Given owner isolation a repo routing jsou přijaté a konkrétní tenant workflow zůstává návrhem
When vygeneruje se decision register a HTML
Then statusy zachovají rozdíl; nic netvrdí schválené nové defaulty ani hotový independent deploy bez evidence
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CTRL-02-C07 — Pravdivý a použitelný HTML výstup

```gherkin
Given manifest obsahuje skutečné issue URLs, full bodies a aktuální analytické statusy
When ověří se desktop/mobile, search/filter, keyboard, print a bezpečné textové renderování
Then data/počty/odkazy souhlasí, oba repository roles jsou zřetelné a report nemá falešné PASS ani závislost na externím fetch
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CTRL-02-C08 — Konečné ukončení a idempotentní resume

```gherkin
Given primary a nezávislý review proběhly, cílené correction budgety jsou vyčerpány a zůstaly konkrétní blokace
When koordinátor uzavře a následně dostane opakovaný stejný vstup
Then běh má konečný kontrolovatelný stav a nezakládá nové stejné issues ani neobnovuje bez nové evidence již sealed práci
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

## 7. Dependencies, handoff a canonical výstupy

**Tvrdé upstream dependencies:** `CTRL-01`, `ARCH-01`, `CORE-01`, `CORE-02`, `CORE-03`, `CORE-04`, `CORE-05`, `PRIV-01`, `PRIV-02`, `PRIV-03`, `PRIV-04`, `PRIV-05`, `PRIV-06`, `INT-01`, `INT-02`, `INT-03`, `INT-04`, `INT-05`, `INT-06`, `BUS-01`, `DOWN-01`, `DOWN-02`, `DOWN-03`, `DOWN-04`.
**Handoff references:** `CTRL-01`, `ARCH-01`, `CORE-01`, `CORE-02`, `CORE-03`, `CORE-04`, `CORE-05`, `PRIV-01`, `PRIV-02`, `PRIV-03`, `PRIV-04`, `PRIV-05`, `PRIV-06`, `INT-01`, `INT-02`, `INT-03`, `INT-04`, `INT-05`, `INT-06`, `BUS-01`, `DOWN-01`, `DOWN-02`, `DOWN-03`, `DOWN-04`.

Finální integrace převezme terminální výsledek každého předchozího child včetně poctivého BLOCKED/NOT_RUN. Závislost neznamená požadavek na všechny zelené testy ani automatické znovuotevírání neproveditelných úkolů.

Výsledek se předá přes umbrella #12 a branch artefakty. Detailní návrhy zůstávají přiřazené původním business ownerům; budoucí implementace je samostatný autorizovaný krok. Native GitHub relations a jejich skutečný stav se mají uvést pravdivě vedle logických parent/dependency odkazů. Show-me zdroj: https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md.

V adresáři `ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/CTRL-02/` odevzdat:
- `assignment.json`: fixní scope, owner, task/case IDs, budget, authority digest, vstupní fingerprint a repo routing.
- `leaf-results.json`: kompletní výstupy všech 10 leafů, dohledatelná fakta, hypotézy a návrhy.
- `owner-contracts.json`: canonical fact/config/decision owner, veřejné hrany/verze, izolace a failure kontrakty.
- `policy-options.json`: podporované tenant možnosti, doporučený default, alternativy, invarianty a oddělená autorita rozhodnutí.
- `acceptance.json`: všech 8 cases, samostatný execution status a evidence level; nevykonané cases zůstávají NOT_RUN/BLOCKED s konkrétním důvodem.
- `result.json` a nezávislé `review.json`: závěr, pokrytí, nálezy, vazby na existující issues a konečný stav. Čitelný `report.md` může přidat syntézu, nenahrazuje povinná data.

## 8. Bounded RLM, review a ukončení

Řídit se společným PROCESS, jedním run_id, aktuální baseline a jedním canonical ledger writerem. Nejvýše čtyři souběžní agents včetně koordinátora/reviewera; worker nevytváří vlastní neomezený podstrom. Pro leaf jeden primary průchod, jeden nezávislý review a nanejvýš jedno cílené doplnění na konkrétní důkazní mezeru; technický resume pouze nad nezměněným fingerprintem. Po dvou stejných pokusech bez nové evidence skončit s přesnou blokací. Žádné nekonečné retry, automatické requeue nebo vytváření dalších issues kvůli neúplnosti.

Existující testy lze spustit jen v bezpečné izolované dočasné kopii mimo source checkout podle PROCESS. Neměnit produkt, jeho testy ani live konfiguraci; žádné live platby, cloud deployment, destrukce či čtení secrets/.env. Pokud povinný Ontos důkaz vyžaduje nepovolenou změnu, case zůstane pravdivě neprovedený s konkrétním blockerem. Demo-only validace je oddělená `NOT_RUN` / `NO_AGENT_ACCESS`, bez closure gate a bez čekání na follow-up.

**Definition of Done analytického child:** všechny stabilní leaf/case IDs mají výsledek nebo konkrétní blokaci; review vypořádá závažné rozpory; evidence nepřisuzuje nepřístupnému demu neověřená fakta; minimum navržené nápravy má doménového ownera a veřejný kontrakt; žádný write do Ontos. `SEALED` znamená uzavřený analytický balík, nikoli automaticky PASS produktu.

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

Konsoliduj vlastní 25 tasks/jejich scope, v1 + v2 incoming coverage dispositions a export exact owner edge facts pro #41/#42/#103. V2 transferred IDs nejsou nový denominator; při neprovedené unique assertion NOT_RUN, duplicate COVERED_BY s přesným compatible receipt. Žádné druhé review cizího scope ani hard wait.
[Manifest v2](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing-v2.json). Ontos READ ONLY, demo non-gating.
