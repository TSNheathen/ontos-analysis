<!-- ontos-privacy-tenant-controls:2026-11:CTRL-01 -->

**Závazné PO rozhodnutí DEC-23 — demo není closure gate:** Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.

# [Privacy governance][CTRL-01] Preflight, správná repa, baseline a konečný plán Prime Agent RLM

**Umbrella:** [#12](https://github.com/TechsioCZ/ontos-analysis/issues/12) · **Proces:** [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md) · **Pracovní větev:** [audit/2026-11-privacy-tenant-controls](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls)

## 0. Repozitáře, mandát a pravdivý stav

- **WORKING + OUTPUT:** `TechsioCZ/ontos-analysis`, branch `audit/2026-11-privacy-tenant-controls`. Cwd, návrhy, evidence i případné analytické opravy patří sem.
- **SOURCE READ ONLY:** `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33` je přípravná baseline. CTRL-01 připne při skutečném spuštění aktuální main a změny proti této baseline; důkazy různých SHA nemíchat.
- Produktové cesty `app/verticals/...`, `app/packages/...`, `app/apps/...` a produktové `docs/...` v tomto issue patří **SOURCE repozitáři Ontos**, nikoli pracovnímu cwd ontos-analysis. Absence `app/` v working repu není nález chybějící implementace. Nedostupný source je přístupová blokace.
- **Výstup:** `ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/CTRL-01/`. Žádný output ani build/cache artefakt nevznikne v read-only source checkoutu. Žádné zápisy do Ontos souborů, branchí, issues, komentářů, labels, PR ani dependency objektů.
- Autorizovaný rozsah tohoto zadání je analýza, dostupné bezpečné ověření a konkrétní návrh. Vytvoření issue nespouští harness ani implementaci. Audit `NOT_STARTED`, lokální preflight `NOT_RUN`, všechny níže uvedené cases `NOT_RUN`.
- Dev/QA demo v jiném účtu/repu je nedostupné. Hlášení o něm zůstává `REPORTED_UNVERIFIED`; nevymýšlet jeho build, konfiguraci ani příčinu incidentu. Neaktivovat přiložené projektové soubory bez samostatného pokynu.

## 1. Cíl a výchozí evidence

Založit jednoznačný a konečný auditní běh nad správným zdrojovým repozitářem, zachovat existující harness nastavení a připravit proveditelný plán práce. Výstupem je skutečná readiness, přesná baseline a bounded assignments; samotná příprava této specifikace není spuštěný audit.

Procesní předlohy jsou předchozí větve ontos-analysis: `audit/2026-10-a-b-to-c-e2e@7e196636ae505c5f478ea6351344b2fa93cc920f` a `audit/2026-11-c-to-d-e2e@510b666c0cad9b08f3dbf9546fafb65b5efd5bb8`, včetně nativního root/child stylu issues #1–#11. Jejich E2E a reconciliation metodika je relevantní; historický business scope, runtime výsledky ani individuální PO výjimky se nepřenášejí automaticky. Aktuální uživatel již autorizoval vytvoření nové větve a tohoto stromu v analysis.

Výsledek musí odlišit doložený kód a kontrakt, runtime důkaz, hypotézu a návrh změny. Stav GitHub issue/PR, GOLD dokument ani test s nahrazenou authority samy neprokazují fungující veřejný E2E průchod.

## 2. MicroVertical ownership — ACCEPTED_BY_USER

Požadavek uživatele na skutečné oddělení ownerů je **ACCEPTED_BY_USER**, není čekajícím návrhem. Každá MicroVertical vlastní canonical data, tenant konfiguraci, business pravidla, rozhodnutí, persistence/migrations, události a lifecycle své domény. Core dodává neutrální identitu, scope, permission, mandate a audit mechanismy; nevlastní univerzální business engine. Symmy vlastní transport/mapping/orchestraci integrační práce; cílový owner vlastní účinek. Jedna tenant obrazovka skládá veřejná owner API a nevytváří druhý policy store.

| Owner | Vlastní autorita a výstup |
|---|---|
| Koordinátor analýzy | Run identity, baselines, konečný scope, canonical ledger a správné adresování výstupů. |
| Prime Agent harness | Plánování a resume podle doložené verze a zachovaných existujících settings; nevlastní produktovou policy. |
| Produktoví MicroVertical owners | Význam doménových kontraktů, nikoli automatické schválení analytikova návrhu. |
| Nezávislý reviewer | Kontrola evidence a pokrytí; neprovádí skryté produktové opravy. |

U každé dotčené hranice doložit ownera faktu/config/decision, publikovaný kontrakt/verzi, caller a receiver, actor/scope, currentness, effect a failure semantics. Žádné cross-owner private imports, cizí SQL/repository, předávání cizího SQL executoru, shared business transakce nebo zápis do cizího schema. Sdílená platforma není důkaz porušení ownership; samotný samostatný package zase není důkaz nezávislého deploye. Ověřit veřejný průchod, samostatnou kompatibilní změnu ownera a failure isolation. Pokud testovací prostředí chybí, uvést konkrétní omezení, nikoli tvrdit splnění.

## 3. Výchozí source anchors

- [docs/README.md](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/docs/README.md) — Autorita dokumentace a způsob čtení kontextů.
- [docs/adr/0016-independently-deployable-microverticals.md](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/docs/adr/0016-independently-deployable-microverticals.md) — Přijaté deployment seams, odlišit požadavek od důkazu aktuálního deploye.
- [app/AGENTS.md](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/AGENTS.md) — Source guardrails aplikace; nepřenášet cwd ani výstupy do source.
- [app/docs/architecture/AUTHORIZATION.md](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/docs/architecture/AUTHORIZATION.md) — Rozlišení permission, actor a approval před stanovením počtu lidských kroků.

Každý použitý anchor při běhu znovu navázat na přesný SHA a symbol/call-site. Číst producer → kontrakt → consumer i opačně; nevyvozovat celou cestu z názvu souboru. Existující související Ontos issues/PR pouze načíst, zapsat URL, aktualizaci a snapshot/hash; duplikáty nepřidávat. Aktuální explicitní PO požadavek, source kontext a Accepted ADR oddělit od popisu implementace.

## 4. Konečný seznam leaf úkolů

### CTRL-01-T01 — Zafixovat dvě repozitářové role

Zaznamenat working cwd, remote a branch analysis, source remote Ontos a konkrétní read-only snapshot/mount. Ověřit, že každý produktový locator míří do SOURCE a žádný output root neleží v product checkoutu. Absenci app/ v analysis klasifikovat jako očekávanou strukturu, ne nález.

**Konkrétní výstup:** Repo routing manifest, absolutní mount/reference, write allowlist a negativní kontrola chybného cwd.
**Evidence leafu:** řádek `CTRL-01-T01` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CTRL-01-T02 — Založit jeden nový run

Zvolit jeden run_id, vytvořit canonical control/task/evidence registry v analysis a zapsat počáteční NOT_STARTED/NOT_RUN. Historické runy zůstávají nedotčené. Před založením zkontrolovat existující run marker a fingerprint, aby retry nevytvořil duplicitní běh.

**Konkrétní výstup:** Run manifest s původem, stabilními IDs, writerem a reconciliation pravidlem.
**Evidence leafu:** řádek `CTRL-01-T02` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CTRL-01-T03 — Prověřit a udržet harness nastavení

Zjistit skutečně dostupnou verzi Prime Agent, její vlastní návod/konfiguraci a bezpečný postup již autorizované aktualizace. Zachovat providers, modely, endpoints, limity a uživatelská nastavení; nepřepsat konfiguraci ukázkovým defaultem. Nečíst ani zveřejnit secret hodnoty a .env; neodhadovat příkazy neznámé verze.

**Konkrétní výstup:** Bezpečný version/setup inventory, změnový plán a výsledek skutečně provedeného preflight; bez tvrzení o neprovedené aktualizaci.
**Evidence leafu:** řádek `CTRL-01-T03` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CTRL-01-T04 — Připnout zdroje a execution baseline

Při zahájení načíst aktuální Ontos main SHA a skutečný HEAD této analysis větve, prompt hash, harness verzi a environment IDs. Porovnat změny od přípravného source SHA; nepoužít analysis/main jako náhradu skutečné pracovní větve.

**Konkrétní výstup:** Source snapshot index a explicitní baseline delta; každý důkaz nese svůj product/test SHA.
**Evidence leafu:** řádek `CTRL-01-T04` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CTRL-01-T05 — Rekonciliovat autority a minulá zjištění

Přečíst relevantní počáteční prompty, procesní paměti a korekce předchozích dvou běhů. U konfliktu uvést přesný scope a autoritu; novější datum samo nepřebíjí jiný scope. Historickou C17 PO výjimku nepřenést na Privacy a historický preflight-only stop oddělit od aktuálního mandátu.

**Konkrétní výstup:** Authority/decision ledger s převzatými procesními pravidly, nepřenesenými výjimkami a důvody.
**Evidence leafu:** řádek `CTRL-01-T05` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CTRL-01-T06 — Inventarizovat existující issue a PR práci

Načíst relevantní current Ontos issue/PR snapshots a analysis #1–#11; zapsat URL, stav, updated_at a obsahový otisk. Rozlišit merged kód, open návrh a skutečné runtime evidence. Nový známý nález přiřadit existujícímu ownerovi bez duplicitního issue.

**Konkrétní výstup:** Issue reconciliation registry, mapování stable feature keys a závažných známých oprav.
**Evidence leafu:** řádek `CTRL-01-T06` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CTRL-01-T07 — Ověřit dostupné testovací prostředí

Ověřit dostupnost izolované testovací kopie, DB, SpiceDB, owner služeb, migrací a existujících testů. Build/cache/dependency změny pouze mimo read-only SOURCE. Testovat jen bezpečné existující scénáře; nedostupný povinný Ontos runtime přiznat konkrétně; externí demo je mimo přístup agentů a jeho validace není closure blocker.

**Konkrétní výstup:** Environment readiness s oddělenými SOURCE_READY, LOCAL_PREFLIGHT, TEST_ENVIRONMENT výsledky a skutečnými blocking inputs; demo validation NOT_RUN / NO_AGENT_ACCESS / closure_blocker=false.
**Evidence leafu:** řádek `CTRL-01-T07` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CTRL-01-T08 — Vytvořit konečné RLM waves a budget

Rozdělit přesný seznam 25 children a jejich leaf/case IDs do konečných vln. Použít jediného koordinátora, nejvýše čtyři souběžní agents včetně reviewerů, bez worker subtrees. Přidělit primary/review/targeted-pass budget a stop pro opakování bez nové evidence.

**Konkrétní výstup:** Bounded assignment manifest, dependency DAG bez cyklů a rezerva pro jeden cílený corrective pass.
**Evidence leafu:** řádek `CTRL-01-T08` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CTRL-01-T09 — Předat owner hranice do každého child

Každému assignmentu předat accepted owner invariant, source anchors, veřejný producer/consumer směr a výstupní path. ARCH-01 nesmí být náhradou místní kontroly hranic v ostatních children. Handoffs nesmějí být omylem všechny hard dependencies.

**Konkrétní výstup:** Vyplněné assignments a kontrola, že každý child zná canonical ownery, runtime hranice a evidence standard.
**Evidence leafu:** řádek `CTRL-01-T09` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CTRL-01-T10 — Uzavřít pravdivou readiness a activation boundary

Zapsat co skutečně proběhlo, co nebylo spuštěno a proč. Vytvoření issue nebo zelené statické preflight neaktivuje celý audit. Po runtime autorizaci pokračovat v dovoleném nezávislém scope; chybějící konkrétní test neblokuje všechny jiné analýzy.

**Konkrétní výstup:** Preflight result/review, aktuální activation state, konkrétní blokace a další dovolený krok bez zbytečné žádosti o stejné schválení.
**Evidence leafu:** řádek `CTRL-01-T10` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

## 5. Tenant volby a hranice rozhodování

- **PROPOSED:** Konkrétní pořadí paralelních vln podle zjištěných dependency a dostupného prostředí. Bounded E2E-first metodika a read-only Ontos jsou závazné procesní constraints, nikoli produktové volby tenanta.
- **PROPOSED:** Návrh minimálních chybějících runtime předpokladů pro budoucí autorizované ověření, bez nasazení nové infrastruktury v rámci tohoto child.

Tyto konkrétní produktové defaulty a nové workflow nejsou automaticky schválené. Popsat dnešní chování, navržený nejmenší rozdíl, alternativu, doménového ownera, dopad a případný skutečný nerozhodnutý PO rozpor. Neptat se znovu na již schválené repo směrování, owner izolaci nebo samotnou přípravu analýzy. Požadavek na vlastní návrh není oprávnění aktivovat jej v produktu.

**Pevné hranice:** tenant isolation; current identity a skutečné permission; příslušné owner business podmínky a relevantní Privacy blockers; přesný původní intent a pravdivá evidence. Tenant volba nefalšuje classification, neudělá z výpadku allow a nenahradí chybějící provider. Lidské schválení, automatický runtime recheck a doménový stav pojmenovat odděleně.

## 6. Konečná acceptance matice

Každý case má samostatné ID a výchozí stav **NOT_RUN**. Při běhu doplnit skutečnou veřejnou route/entrypoint, actor, tenant/LE scope, účinnou konfiguraci a migrace, product/test SHA, příkaz/run ID a substitution hranice. Úspěch vyžaduje skutečný owner effect či autorizovaný read; negativní case také důkaz absence nepovoleného účinku. Statický nález není PASS a test double není produkční gateway E2E.

### CTRL-01-C01 — Správné repository routing

```gherkin
Given analysis working branch a oddělený read-only source snapshot jsou dostupné
When agent vyhodnotí produktový locator a zapisuje výsledek
Then čte správný source SHA a zapisuje pouze do canonical analysis run path; absence app/ v analysis není bug
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CTRL-01-C02 — Read-only zdroj

```gherkin
Given product snapshot má explicitní read-only hranici
When existující test potřebuje build nebo cache soubory
Then běží pouze v povolené izolované kopii, source se nezmění a použité substitutions jsou uvedeny
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CTRL-01-C03 — Resume bez duplikátu

```gherkin
Given run již má stejný authority/input fingerprint a dokončené leaf IDs
When po technickém přerušení se obnoví koordinátor
Then reconciliuje stav, zachová dokončenou evidence a nezakládá duplicitní issues ani nové stejné assignments
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CTRL-01-C04 — Změna baseline

```gherkin
Given Ontos main se od přípravného SHA změnil
When preflight připíná skutečný běh
Then zaznamená delta a nový source SHA, původní důkazy nepřeznačí jako aktuální bez přezkoumání
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CTRL-01-C05 — Nedostupné demo nebo služba

```gherkin
Given agenti nemají přístup k externímu demu nebo není dostupný povinný Ontos owner
When je plánován konkrétní veřejný E2E
Then demo-only validace zůstane NOT_RUN / NO_AGENT_ACCESS a není blocker pro uzavření implementovaného Ontos issue; nedostupný povinný Ontos owner má vlastní NOT_RUN/BLOCKED s důvodem; analýza pokračuje bez fiktivního PASS
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CTRL-01-C06 — Konečný budget a preserved settings

```gherkin
Given existující harness má uživatelské settings a dva stejné neúspěšné pokusy nepřidaly evidence
When proběhne maintenance/preflight a rozhodnutí o dalším běhu
Then settings se nepřepíší defaultem, worker se znovu bez důvodu nequeued a vznikne konečný kontrolovatelný výsledek
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

## 7. Dependencies, handoff a canonical výstupy

**Tvrdé upstream dependencies:** žádné.
**Handoff references:** `ARCH-01`, `CTRL-02`.

Kromě výslovných hard dependencies jsou odkazy koordinací, nikoli zákazem nezávislé analýzy. Chybějící handoff blokuje pouze konkrétní tvrzení/case, které jej potřebují; netvořit kruhové blokace celých children.

Předat všem children run_id, source/working baseline, environment readiness, shared evidence schema a bounded budget. CTRL-02 dostane canonical seznam všech 25 keys a mechanismus rozhodnutí o terminálním stavu; žádná stará issue se automaticky neuzavírá.

V adresáři `ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/CTRL-01/` odevzdat:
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

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

Před assignmentem ověř identický v2 blob ve všech třech branches a integruj incoming coverage (77 leaf/70 case) do existujících owner assignments; shared lease a fingerprint dle v1. Neplánuj přesunuté #39 jako druhý worker, nepoužívej staré v1 pouze.
[Manifest v2](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing-v2.json). Ontos READ ONLY, demo non-gating.
