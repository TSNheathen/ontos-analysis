<!-- ontos-privacy-tenant-controls:2026-11:CORE-05 -->

**Závazné PO rozhodnutí DEC-23 — demo není closure gate:** Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.

# [Privacy governance][CORE-05] Pravdivá diagnostika: permission, Privacy, readiness a unavailable

**Umbrella:** [#12](https://github.com/TechsioCZ/ontos-analysis/issues/12) · **Proces:** [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md) · **Pracovní větev:** [audit/2026-11-privacy-tenant-controls](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls)

## 0. Repozitáře, mandát a pravdivý stav

- **WORKING + OUTPUT:** `TechsioCZ/ontos-analysis`, branch `audit/2026-11-privacy-tenant-controls`. Cwd, návrhy, evidence i případné analytické opravy patří sem.
- **SOURCE READ ONLY:** `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33` je přípravná baseline. CTRL-01 připne při skutečném spuštění aktuální main a změny proti této baseline; důkazy různých SHA nemíchat.
- Produktové cesty `app/verticals/...`, `app/packages/...`, `app/apps/...` a produktové `docs/...` v tomto issue patří **SOURCE repozitáři Ontos**, nikoli pracovnímu cwd ontos-analysis. Absence `app/` v working repu není nález chybějící implementace. Nedostupný source je přístupová blokace.
- **Výstup:** `ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/CORE-05/`. Žádný output ani build/cache artefakt nevznikne v read-only source checkoutu. Žádné zápisy do Ontos souborů, branchí, issues, komentářů, labels, PR ani dependency objektů.
- Autorizovaný rozsah tohoto zadání je analýza, dostupné bezpečné ověření a konkrétní návrh. Vytvoření issue nespouští harness ani implementaci. Audit `NOT_STARTED`, lokální preflight `NOT_RUN`, všechny níže uvedené cases `NOT_RUN`.
- Dev/QA demo v jiném účtu/repu je nedostupné. Hlášení o něm zůstává `REPORTED_UNVERIFIED`; nevymýšlet jeho build, konfiguraci ani příčinu incidentu. Neaktivovat přiložené projektové soubory bez samostatného pokynu.

## 1. Cíl a výchozí evidence

Zachovat skutečný důvod blokace od ownera až k uživateli a integračnímu klientovi. Rozlišit nedostatek permission, potřebu skutečného approval, Privacy nepřípustnost, chybějící setup/provider, readiness a uncertain effect; žádný falešný approve button nebo nekonečný retry.

Customer intake mapuje konkrétní Privacy source výsledky do integračních problems; je nutné trasovat AUTHORITY_NOT_CURRENT, unavailable/persistence503 a not-allowed/403 po přesné cestě, nikoli obecně sjednotit všechny blokace. SpiceDB transport chyba je UNAVAILABLE, explicitní no permission je DENIED. Povinný decision-log failure může rovněž způsobit unavailable; absence logu nesmí tvrdit věcné odmítnutí owner policy. Default UnavailableLive v Privacy prokazuje wiring dané assembly, ne konfiguraci každého dema.

Výsledek musí odlišit doložený kód a kontrakt, runtime důkaz, hypotézu a návrh změny. Stav GitHub issue/PR, GOLD dokument ani test s nahrazenou authority samy neprokazují fungující veřejný E2E průchod.

## 2. MicroVertical ownership — ACCEPTED_BY_USER

Požadavek uživatele na skutečné oddělení ownerů je **ACCEPTED_BY_USER**, není čekajícím návrhem. Každá MicroVertical vlastní canonical data, tenant konfiguraci, business pravidla, rozhodnutí, persistence/migrations, události a lifecycle své domény. Core dodává neutrální identitu, scope, permission, mandate a audit mechanismy; nevlastní univerzální business engine. Symmy vlastní transport/mapping/orchestraci integrační práce; cílový owner vlastní účinek. Jedna tenant obrazovka skládá veřejná owner API a nevytváří druhý policy store.

| Owner | Vlastní autorita a výstup |
|---|---|
| Core runtime | Neutrální permission, engine/audit availability a bezpečná obecná transportní struktura. |
| Privacy a business owners | Význam svých reason codes, current facts, typed problems a požadované nápravy. |
| Symmy | Job/item/effect state a věrné přenesení owner outcome včetně indeterminate. |
| Shell/UI | Srozumitelné safe vysvětlení a navigace na skutečného ownera nápravy; žádná nová policy. |

U každé dotčené hranice doložit ownera faktu/config/decision, publikovaný kontrakt/verzi, caller a receiver, actor/scope, currentness, effect a failure semantics. Žádné cross-owner private imports, cizí SQL/repository, předávání cizího SQL executoru, shared business transakce nebo zápis do cizího schema. Sdílená platforma není důkaz porušení ownership; samotný samostatný package zase není důkaz nezávislého deploye. Ověřit veřejný průchod, samostatnou kompatibilní změnu ownera a failure isolation. Pokud testovací prostředí chybí, uvést konkrétní omezení, nikoli tvrdit splnění.

## 3. Výchozí source anchors

- [app/verticals/symmy-integration/src/services/symmy-customer-intake-privacy.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/symmy-integration/src/services/symmy-customer-intake-privacy.ts) — Privacy intake decision mapping.
- [app/verticals/symmy-integration/src/actions/admit-symmy-job.action.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/symmy-integration/src/actions/admit-symmy-job.action.ts) — Veřejná admission odpověď.
- [app/verticals/symmy-integration/shared/domain/admit-symmy-job-business-problems.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/symmy-integration/shared/domain/admit-symmy-job-business-problems.ts) — Typed integrační business problems a retryable contract.
- [app/verticals/privacy/src/api/source-processing-eligibility.read.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/api/source-processing-eligibility.read.ts) — Skutečné source eligibility a authority reasons.
- [app/packages/core-runtime/src/access/decision/spicedb-check-port.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/packages/core-runtime/src/access/decision/spicedb-check-port.ts) — SpiceDB transport versus permission outcome.

Každý použitý anchor při běhu znovu navázat na přesný SHA a symbol/call-site. Číst producer → kontrakt → consumer i opačně; nevyvozovat celou cestu z názvu souboru. Existující související Ontos issues/PR pouze načíst, zapsat URL, aktualizaci a snapshot/hash; duplikáty nepřidávat. Aktuální explicitní PO požadavek, source kontext a Accepted ADR oddělit od popisu implementace.

## 4. Konečný seznam leaf úkolů

### CORE-05-T01 — Trasovat error lineage

Pro konkrétní customer a stock request zaznamenat všechny transformace interního reason, HTTP status, retryable a příčiny. Ověřit AUTHORITY_NOT_CURRENT→unavailable/persistence a skutečné denied větve; při anonymizaci nesmí zaniknout původní klasifikace.

**Konkrétní výstup:** Source→adapter→Action/BFF→client error chain s přesnými symboly a veřejnými samples.
**Evidence leafu:** řádek `CORE-05-T01` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-05-T02 — Definovat oddělené diagnostické kategorie

Odlišit authentication, permission denied, needs approval, Privacy not allowed, indeterminate facts, missing setup, owner unavailable, missing readiness, conflict a unknown completed effect. Kategorie není druhý univerzální policy engine ani nahrazení owner reason.

**Konkrétní výstup:** Taxonomy mapping s canonical reason ownerem a explicitním current/proposed rozlišením.
**Evidence leafu:** řádek `CORE-05-T02` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-05-T03 — Navrhnout bezpečný public problem kontrakt

Definovat verzovaný category/safe reason/correlation/remediation owner a případný retry hint. Nevydávat cizí Subject, obsah payloadu, secret nebo nepovolenou existenci recordu přes explain. Rozlišit interní evidence a veřejnou odpověď.

**Konkrétní výstup:** Public schema a safe versus restricted examples pro každý reprezentativní cause.
**Evidence leafu:** řádek `CORE-05-T03` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-05-T04 — Vymezit retry a recovery

Chybějící konfigurace potřebuje konkrétní nápravu a není důvod k nekonečnému retry. Technický outage lze retry podle owner kontraktu; unknown possible commit nejprve reconciliovat přes originální receipt. Nevymýšlet univerzální timeout/TTL.

**Konkrétní výstup:** Cause→retry/reconcile/manual configuration matice s hranicí nového effectu.
**Evidence leafu:** řádek `CORE-05-T04` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-05-T05 — Zachovat per-item a per-owner výsledky

Při mixed batch zachovat nepokuseno, čekající dependency, confirmed success/no-change, denied a indeterminate na správné jednotce. HTTP202 není dokončená business práce; snapshot atomickou hranici určuje owner a nelze ji slepě rozdělit.

**Konkrétní výstup:** Společná diagnostická prezentace stavů, handoff INT-06 a examples partial success bez cross-owner rollback slibu.
**Evidence leafu:** řádek `CORE-05-T05` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-05-T06 — Navrhnout Why UI a konkrétní nápravu

UI řekne kdo rozhodl a jaký povolený krok vede k řešení: správce role, owner setup, doplnění facts, review skutečného proposal nebo obnovení dependency. Missing provider nesmí nabídnout další souhlas jako falešné řešení.

**Konkrétní výstup:** UI/state specifikace s reálnými operacemi a safe texty; bez implementačních detailů které uživateli nepomáhají.
**Evidence leafu:** řádek `CORE-05-T06` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-05-T07 — Prověřit observability a audit failure

Spojit request, admission, effect, owner invocation a decision refs bez plného personal payload či secrets. Doložit povinné logování pro konkrétní risk/delegated cestu a co nastane když audit sink selže; routine allow nelogovat tvrzením univerzální povinnosti bez kontraktu.

**Konkrétní výstup:** Trace/evidence schema a actual failure behavior podle konkrétního gate; bez zaměnění audit outage za business deny.
**Evidence leafu:** řádek `CORE-05-T07` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-05-T08 — Oddělit statický mapping od runtime důkazu

Kód prokazuje mapování, veřejný E2E skutečný výsledek a absenci nepovoleného effectu. PR body claim ani zelený mock test nejsou owner journey. Prověřit zároveň izolovaný outage a přenos typed reasons přes kompatibilní redeploy.

**Konkrétní výstup:** Evidence-level registry, current/pending runtime coverage a konečný diagnostický handoff.
**Evidence leafu:** řádek `CORE-05-T08` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

## 5. Tenant volby a hranice rozhodování

- **PROPOSED:** Jednotná bezpečná struktura vysvětlení se zachováním původního domain ownera a reason semantics, bez centrálního rozhodování.
- **PROPOSED:** Konkrétní UI nápravné kroky a per-item shrnutí; pravdivé rozlišení unavailable/denied/unknown effect je integrity constraint, nikoli tenant bezpečnostní přepínač.

Tyto konkrétní produktové defaulty a nové workflow nejsou automaticky schválené. Popsat dnešní chování, navržený nejmenší rozdíl, alternativu, doménového ownera, dopad a případný skutečný nerozhodnutý PO rozpor. Neptat se znovu na již schválené repo směrování, owner izolaci nebo samotnou přípravu analýzy. Požadavek na vlastní návrh není oprávnění aktivovat jej v produktu.

**Pevné hranice:** tenant isolation; current identity a skutečné permission; příslušné owner business podmínky a relevantní Privacy blockers; přesný původní intent a pravdivá evidence. Tenant volba nefalšuje classification, neudělá z výpadku allow a nenahradí chybějící provider. Lidské schválení, automatický runtime recheck a doménový stav pojmenovat odděleně.

## 6. Konečná acceptance matice

Každý case má samostatné ID a výchozí stav **NOT_RUN**. Při běhu doplnit skutečnou veřejnou route/entrypoint, actor, tenant/LE scope, účinnou konfiguraci a migrace, product/test SHA, příkaz/run ID a substitution hranice. Úspěch vyžaduje skutečný owner effect či autorizovaný read; negativní case také důkaz absence nepovoleného účinku. Statický nález není PASS a test double není produkční gateway E2E.

### CORE-05-C01 — Missing Privacy source setup

```gherkin
Given chybí skutečný source context/authority pro customer intake
When přijde autentizovaný přípustný request
Then výsledek označí missing authority/setup; nevydá jej za doložený právní zákaz nebo náhodný DB outage
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-05-C02 — Doložený relevantní Privacy zákaz

```gherkin
Given current Privacy blocker platí pro přesný use a scope
When stejný oprávněný request se zkusí provést
Then je not allowed, bez nepovoleného effectu a bez automatického nekonečného retry beze změny věcného stavu
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-05-C03 — SpiceDB outage

```gherkin
Given permission engine neodpoví nebo vrátí transport chybu
When human Action dorazí k permission gate
Then UNAVAILABLE není prezentováno jako no permission ani allow; nedojde k business bypass
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-05-C04 — Unknown ACK po možném commitu

```gherkin
Given owner mohl commitnout effect, ale odpověď se ztratila
When client nebo worker načítá výsledek a plánuje retry
Then výsledek zůstane pravdivě nejistý a recovery nejprve zjistí původní receipt bez slepého druhého zápisu
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-05-C05 — Explain bez úniku cizího targetu

```gherkin
Given uživatel nemá přístup k cíli
When požádá o diagnostické vysvětlení
Then safe reason neprozradí osobní údaje ani nepovolenou existenci recordu
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-05-C06 — Chybějící doménová readiness

```gherkin
Given navazující Pricing operaci chybí doložená potřebná Unit nebo jiný owner prerequisite
When provede se příslušná veřejná cesta
Then zpráva identifikuje doménový předpoklad a jeho ownera; neoznačí jej automaticky jako Privacy či SpiceDB problém
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-05-C07 — Povinná audit evidence selže

```gherkin
Given konkrétní sensitive/delegated cesta musí zapsat decision evidence a sink je unavailable
When permission flow se pokusí tuto hranici dokončit
Then vrátí skutečný typed unavailable podle kontraktu bez falešného business deny, allow nebo neexistujícího audit success
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

## 7. Dependencies, handoff a canonical výstupy

**Tvrdé upstream dependencies:** `CTRL-01`.
**Handoff references:** `INT-01`, `INT-06`, `PRIV-06`, `CTRL-02`.

Kromě výslovných hard dependencies jsou odkazy koordinací, nikoli zákazem nezávislé analýzy. Chybějící handoff blokuje pouze konkrétní tvrzení/case, které jej potřebují; netvořit kruhové blokace celých children.

INT-01 dodá missing setup příklady, INT-06 status/recovery jednotky a PRIV-06 actual composition předpoklady. Každý owner potvrdí bezpečný reason a nápravu; CTRL-02 sestaví konečné lidské shrnutí bez změny jejich významu.

V adresáři `ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/CORE-05/` odevzdat:
- `assignment.json`: fixní scope, owner, task/case IDs, budget, authority digest, vstupní fingerprint a repo routing.
- `leaf-results.json`: kompletní výstupy všech 8 leafů, dohledatelná fakta, hypotézy a návrhy.
- `owner-contracts.json`: canonical fact/config/decision owner, veřejné hrany/verze, izolace a failure kontrakty.
- `policy-options.json`: podporované tenant možnosti, doporučený default, alternativy, invarianty a oddělená autorita rozhodnutí.
- `acceptance.json`: všech 7 cases, samostatný execution status a evidence level; nevykonané cases zůstávají NOT_RUN/BLOCKED s konkrétním důvodem.
- `result.json` a nezávislé `review.json`: závěr, pokrytí, nálezy, vazby na existující issues a konečný stav. Čitelný `report.md` může přidat syntézu, nenahrazuje povinná data.

## 8. Bounded RLM, review a ukončení

Řídit se společným PROCESS, jedním run_id, aktuální baseline a jedním canonical ledger writerem. Nejvýše čtyři souběžní agents včetně koordinátora/reviewera; worker nevytváří vlastní neomezený podstrom. Pro leaf jeden primary průchod, jeden nezávislý review a nanejvýš jedno cílené doplnění na konkrétní důkazní mezeru; technický resume pouze nad nezměněným fingerprintem. Po dvou stejných pokusech bez nové evidence skončit s přesnou blokací. Žádné nekonečné retry, automatické requeue nebo vytváření dalších issues kvůli neúplnosti.

Existující testy lze spustit jen v bezpečné izolované dočasné kopii mimo source checkout podle PROCESS. Neměnit produkt, jeho testy ani live konfiguraci; žádné live platby, cloud deployment, destrukce či čtení secrets/.env. Pokud povinný Ontos důkaz vyžaduje nepovolenou změnu, case zůstane pravdivě neprovedený s konkrétním blockerem. Demo-only validace je oddělená `NOT_RUN` / `NO_AGENT_ACCESS`, bez closure gate a bez čekání na follow-up.

**Definition of Done analytického child:** všechny stabilní leaf/case IDs mají výsledek nebo konkrétní blokaci; review vypořádá závažné rozpory; evidence nepřisuzuje nepřístupnému demu neověřená fakta; minimum navržené nápravy má doménového ownera a veřejný kontrakt; žádný write do Ontos. `SEALED` znamená uzavřený analytický balík, nikoli automaticky PASS produktu.
