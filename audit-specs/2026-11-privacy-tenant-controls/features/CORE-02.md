<!-- ontos-privacy-tenant-controls:2026-11:CORE-02 -->

**Závazné PO rozhodnutí DEC-23 — demo není closure gate:** Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.

# [Privacy governance][CORE-02] Funkční approval → execute a odstranění duplicitního schvalování

**Umbrella:** [#12](https://github.com/TechsioCZ/ontos-analysis/issues/12) · **Proces:** [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md) · **Pracovní větev:** [audit/2026-11-privacy-tenant-controls](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls)

## 0. Repozitáře, mandát a pravdivý stav

- **WORKING + OUTPUT:** `TechsioCZ/ontos-analysis`, branch `audit/2026-11-privacy-tenant-controls`. Cwd, návrhy, evidence i případné analytické opravy patří sem.
- **SOURCE READ ONLY:** `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33` je přípravná baseline. CTRL-01 připne při skutečném spuštění aktuální main a změny proti této baseline; důkazy různých SHA nemíchat.
- Produktové cesty `app/verticals/...`, `app/packages/...`, `app/apps/...` a produktové `docs/...` v tomto issue patří **SOURCE repozitáři Ontos**, nikoli pracovnímu cwd ontos-analysis. Absence `app/` v working repu není nález chybějící implementace. Nedostupný source je přístupová blokace.
- **Výstup:** `ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/CORE-02/`. Žádný output ani build/cache artefakt nevznikne v read-only source checkoutu. Žádné zápisy do Ontos souborů, branchí, issues, komentářů, labels, PR ani dependency objektů.
- Autorizovaný rozsah tohoto zadání je analýza, dostupné bezpečné ověření a konkrétní návrh. Vytvoření issue nespouští harness ani implementaci. Audit `NOT_STARTED`, lokální preflight `NOT_RUN`, všechny níže uvedené cases `NOT_RUN`.
- Dev/QA demo v jiném účtu/repu je nedostupné. Hlášení o něm zůstává `REPORTED_UNVERIFIED`; nevymýšlet jeho build, konfiguraci ani příčinu incidentu. Neaktivovat přiložené projektové soubory bez samostatného pokynu.

## 1. Cíl a výchozí evidence

Vyhodnotit skutečná slepá místa Shell approval workflow a připravit úplný veřejný contract/UX/execution handoff. Odlišit nedokončené wiring od Privacy zákazu, identitu původního intentu od nového příkazu a skutečné druhé lidské approval od automatického recheck.

Na připnutém main Shell access-admin approvals execute po admission kontrolách končí `approval_execution_disabled`; record-targeted approval má limit `approval_record_read_unpublished`. Toto je konkrétní Shell cesta, nikoli důkaz, že Core nemá runner: `action-mandate-dispatch.ts` implementuje neutrální mandate dispatch. Core approval policy zná selfApproval permitted/forbidden, Shell live assembly používá forbidden. Ani permitted nedovolí stejnému člověku schválit raisesAuthority proposal; tento invariant se nepřenáší na univerzální požadavek dvou lidí pro každý direct run.

Výsledek musí odlišit doložený kód a kontrakt, runtime důkaz, hypotézu a návrh změny. Stav GitHub issue/PR, GOLD dokument ani test s nahrazenou authority samy neprokazují fungující veřejný E2E průchod.

## 2. MicroVertical ownership — ACCEPTED_BY_USER

Požadavek uživatele na skutečné oddělení ownerů je **ACCEPTED_BY_USER**, není čekajícím návrhem. Každá MicroVertical vlastní canonical data, tenant konfiguraci, business pravidla, rozhodnutí, persistence/migrations, události a lifecycle své domény. Core dodává neutrální identitu, scope, permission, mandate a audit mechanismy; nevlastní univerzální business engine. Symmy vlastní transport/mapping/orchestraci integrační práce; cílový owner vlastní účinek. Jedna tenant obrazovka skládá veřejná owner API a nevytváří druhý policy store.

| Owner | Vlastní autorita a výstup |
|---|---|
| Core approvals | Proposal, immutable command identity, witnesses, mandate lifetime/single-use a neutrální execution mechanismus. |
| Shell approvals BFF | Veřejný inbox, eligibility, lidské operace a napojení na podporovaný Core dispatch. |
| Owning MicroVertical | Původní Action, aktuální business podmínky, vlastní transaction/effect a receipt. |
| Approver/executor | Konkrétní člověk s approve+run a potřebným record read; generic role label nestačí. |

U každé dotčené hranice doložit ownera faktu/config/decision, publikovaný kontrakt/verzi, caller a receiver, actor/scope, currentness, effect a failure semantics. Žádné cross-owner private imports, cizí SQL/repository, předávání cizího SQL executoru, shared business transakce nebo zápis do cizího schema. Sdílená platforma není důkaz porušení ownership; samotný samostatný package zase není důkaz nezávislého deploye. Ověřit veřejný průchod, samostatnou kompatibilní změnu ownera a failure isolation. Pokud testovací prostředí chybí, uvést konkrétní omezení, nikoli tvrdit splnění.

## 3. Výchozí source anchors

- [app/apps/shell-super-app/api/access-admin/approvals.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/apps/shell-super-app/api/access-admin/approvals.ts) — Shell execute gate a record approval eligibility.
- [app/apps/shell-super-app/api/access-admin/approvals-live.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/apps/shell-super-app/api/access-admin/approvals-live.ts) — Skutečná Shell policy/composition včetně selfApproval forbidden.
- [app/packages/core-runtime/src/access/approvals/action-mandate-dispatch.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/packages/core-runtime/src/access/approvals/action-mandate-dispatch.ts) — Existující original-intent mandate dispatch a recovery mechanismus.
- [app/packages/core-runtime/src/access/approvals/approval.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/packages/core-runtime/src/access/approvals/approval.ts) — Approval authority, self-approval a witness validity.
- [app/packages/core-runtime/src/access/approvals/policy.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/packages/core-runtime/src/access/approvals/policy.ts) — raisesAuthority a katalogově odvozená policy/lifetimes.

Každý použitý anchor při běhu znovu navázat na přesný SHA a symbol/call-site. Číst producer → kontrakt → consumer i opačně; nevyvozovat celou cestu z názvu souboru. Existující související Ontos issues/PR pouze načíst, zapsat URL, aktualizaci a snapshot/hash; duplikáty nepřidávat. Aktuální explicitní PO požadavek, source kontext a Accepted ADR oddělit od popisu implementace.

## 4. Konečný seznam leaf úkolů

### CORE-02-T01 — Trasovat návrh od veřejné operace

Vybrat skutečně podporovanou ne-identity-bound capability. Sledovat propose-only odmítnutí, vytvoření proposal, frozen intent, inbox read a selection. Žádný syntetický approved object místo reálné cesty.

**Konkrétní výstup:** End-to-end sequence s actor/scope, public route, proposal identity a místem vzniklé blokace.
**Evidence leafu:** řádek `CORE-02-T01` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-02-T02 — Popsat přesný execute gate

Ověřit `approval_execution_disabled` na skutečné baseline a zdokumentovanou podmínku uvolnění. Navrhnout minimální napojení Shell na existující neutral mandate dispatch; nedělat druhý runner nebo tenant bypass gate.

**Konkrétní výstup:** Shell-to-Core execution contract delta, current versus proposed a veřejné výsledky failure.
**Evidence leafu:** řádek `CORE-02-T02` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-02-T03 — Doložit cílené record approval

Zmapovat `approval_record_read_unpublished`, parentRecordReadCapabilityKey a skutečný owner/record projection port po konkrétní call path. Neodvodit čtení z write, ownership labelu nebo univerzální domněnky o SQL versus SpiceDB.

**Konkrétní výstup:** Record read witness matrix, missing port/none semantics a přesné podmínky podporovaného cíleného proposal.
**Evidence leafu:** řádek `CORE-02-T03` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-02-T04 — Ověřit witness chain a lifetime

Doložit requester propose, approver approve+run, případný parent read, assignment/grant incarnation, scope, actor a expiry. Role revision zachovávající authority a skutečná revokace nesmějí být slity; nový assignment nesmí oživit revokovaný mandát.

**Konkrétní výstup:** Witness/lifetime/currentness tabulka se zdroji a testy revoke, expiry, suspend a změny role.
**Evidence leafu:** řádek `CORE-02-T04` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-02-T05 — Vymezit identity-bound a ephemeral hranice

Vyjmenovat skutečné operace bez delegovaného approve a operace s krátkodobým proof. Osobní consent/claim nesmí jiný člověk převzít generic mandátem; nepřidávat approval mode jen kvůli sjednocenému UI.

**Konkrétní výstup:** Seznam dotčených descriptors, supported modes a konkrétní odmítnutí neplatného delegování.
**Evidence leafu:** řádek `CORE-02-T05` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-02-T06 — Zpřesnit self-approval po jednotlivých vrstvách

Doložit Core permitted/forbidden a hardcoded Shell forbidden. U raisesAuthority proposal zachovat nezávislého approvera i při permitted; nejde o blanket four-eyes direct-run administrativních operací. Posoudit zda tenant volba u non-authority proposal má užitečný účel místo extra kliknutí.

**Konkrétní výstup:** Rozhodovací matice Core/Shell/raisesAuthority a parametrizovaný CORE-02-C08.
**Evidence leafu:** řádek `CORE-02-T06` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-02-T07 — Zafixovat původní intent a executor

Schvalovat frozen payload/command digest, capability, target a scope. Klient po approval nesmí dodat jiný payload, jiného executor ani cizí firmu. Změněný intent vyžaduje novou identitu, nejde o retry.

**Konkrétní výstup:** Immutable command contract a tamper cases pro digest, target, executor a scope.
**Evidence leafu:** řádek `CORE-02-T07` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-02-T08 — Ověřit jediný skutečný business effect

Navrhnout concurrent execute, lost ACK a restart ownera. Oddělit přečtení originálního receipt od nové mutace a její aktuální autority. Netvrdit univerzální exactly-once transport; dokládat nejvýše jeden effect a pravdivé recovery výsledky.

**Konkrétní výstup:** Fault-point matice, originální invocation identity, claim/idempotency a owner receipts.
**Evidence leafu:** řádek `CORE-02-T08` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-02-T09 — Najít pouze skutečné duplicitní lidské schválení

Pro konkrétní nákupní/finanční flow rozlišit Core způsobilost approvera, doménové rozhodnutí a execution recheck. Za duplicitu označit jen dva prokázané lidské úkony schvalující stejný intent se stejným účelem.

**Konkrétní výstup:** Human-step inventory s účelem každého kroku a minimální owner-specific nápravou; handoff BUS-01.
**Evidence leafu:** řádek `CORE-02-T09` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

### CORE-02-T10 — Navrhnout proveditelný inbox a recovery UX

Inbox nabídne pouze skutečně podporované kroky, vysvětlí expiry/denial/unavailable a current refresh. Nedokončený backend se nesmí tvářit jako čekání na další osobu. Partial owner failure nesmí být business success.

**Konkrétní výstup:** Stavový UI/API kontrakt, safe reasons, remediation owner a recovery bez druhého approval stejného nezměněného intentu.
**Evidence leafu:** řádek `CORE-02-T10` v `leaf-results.json` s ownerem, přesnými source symboly nebo veřejným průchodem, klasifikací tvrzení, mezerou/příčinou, návrhem a navázanými case IDs. Samotné přečtení souboru není dokončený závěr.

## 5. Tenant volby a hranice rozhodování

- **PROPOSED:** Dokončení konkrétní podporované Shell approval→execute cesty pomocí existujícího Core dispatch; žádný konfigurační bypass vypnutého gate.
- **PROPOSED:** Non-authority self-approval tenant možnost pouze pokud má doložený workflow účel. Výjimka z nezávislosti raisesAuthority proposal není tenant volba.
- **PROPOSED:** Odstranění prokázaného druhého lidského review stejného intentu při zachování owner business podmínek a automatických runtime rechecks.

Tyto konkrétní produktové defaulty a nové workflow nejsou automaticky schválené. Popsat dnešní chování, navržený nejmenší rozdíl, alternativu, doménového ownera, dopad a případný skutečný nerozhodnutý PO rozpor. Neptat se znovu na již schválené repo směrování, owner izolaci nebo samotnou přípravu analýzy. Požadavek na vlastní návrh není oprávnění aktivovat jej v produktu.

**Pevné hranice:** tenant isolation; current identity a skutečné permission; příslušné owner business podmínky a relevantní Privacy blockers; přesný původní intent a pravdivá evidence. Tenant volba nefalšuje classification, neudělá z výpadku allow a nenahradí chybějící provider. Lidské schválení, automatický runtime recheck a doménový stav pojmenovat odděleně.

## 6. Konečná acceptance matice

Každý case má samostatné ID a výchozí stav **NOT_RUN**. Při běhu doplnit skutečnou veřejnou route/entrypoint, actor, tenant/LE scope, účinnou konfiguraci a migrace, product/test SHA, příkaz/run ID a substitution hranice. Úspěch vyžaduje skutečný owner effect či autorizovaný read; negativní case také důkaz absence nepovoleného účinku. Statický nález není PASS a test double není produkční gateway E2E.

### CORE-02-C01 — Úplný proposal až owner effect

```gherkin
Given žadatel má propose, jiný člověk approve+run a potřebný parent read pro podporovanou capability
When schvalovatel schválí a provede frozen návrh přes veřejnou cestu
Then proběhne právě původní owner Action s aktuálními podmínkami, receipt a audit trail; current Shell gate je odděleně přiznaný dokud není podporovaně odstraněn
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-02-C02 — Odvolaná execution authority

```gherkin
Given mandát byl schválen a původní execution grant/incarnation odvolán
When někdo zkusí execute po vytvoření nového assignmentu
Then nevznikne effect a původní mandát se novým assignmentem neoživí
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-02-C03 — Cizí cílený record

```gherkin
Given approver má roli v jiné LE nebo chybí parent record read
When otevře nebo schválí cílený proposal
Then nezíská cizí obsah ani execution authority; odpověď neprozradí nepovolenou existenci
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-02-C04 — Souběžný execute

```gherkin
Given dva requesty používají stejný mandát a původní intent
When dorazí současně nebo po lost ACK
Then vznikne nejvýše jeden business effect a oba výsledky respektují pravdivý single-use/idempotency kontrakt
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-02-C05 — Změněný intent

```gherkin
Given schválený digest a target jsou A
When klient předá payload nebo scope B
Then B se neprovede a není vydáván za retry A; původní receipt se nepřepíše
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-02-C06 — Identity-bound operace

```gherkin
Given úkon patří původnímu subjektu a nemá podporovaný delegated approve
When jiný člověk jej zkusí převzít generic mandátem
Then identity-bound hranice jej odmítne bez cizího consent/claim efektu
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-02-C07 — Owner outage po approval

```gherkin
Given Core approval je platný a cílový owner při dispatch nedostupný
When execute narazí na výpadek nebo nejistou odpověď
Then nevznikne falešné business success; original intent lze podle owner kontraktu bezpečně reconciliovat
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

### CORE-02-C08 — Self-approval a raisesAuthority matice

```gherkin
Given jsou připraveny non-authority a raisesAuthority proposals, stejný i nezávislý actor a Core permitted/forbidden varianty
When ve třech subcases se zkusí Core permitted non-authority selfapproval, current Shell forbidden a Core permitted raisesAuthority selfapproval
Then první smí uspět jen při ostatních splněných grants, Shell se stejnou osobou odmítne, raisesAuthority se stejnou osobou odmítne i při permitted; direct run se touto proposal maticí neprohlašuje za povinné four-eyes
```

**Stav:** `NOT_RUN`. **Požadovaná evidence:** skutečný vstup/výstup, veřejná owner hranice, persistence/receipt nebo absence efektu, audit/correlation a uvedené omezení prostředí.

## 7. Dependencies, handoff a canonical výstupy

**Tvrdé upstream dependencies:** `CTRL-01`.
**Handoff references:** `CORE-01`, `CORE-03`, `BUS-01`, `CTRL-02`.

Kromě výslovných hard dependencies jsou odkazy koordinací, nikoli zákazem nezávislé analýzy. Chybějící handoff blokuje pouze konkrétní tvrzení/case, které jej potřebují; netvořit kruhové blokace celých children.

CORE-01 obdrží supported workflow a precise selfapproval pravidla, CORE-03 record/field read předpoklady a BUS-01 odlišení obchodního approval. CTRL-02 převezme Shell current limitation, návrh nejmenšího doplnění a evidence úrovně.

V adresáři `ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/CORE-02/` odevzdat:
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
