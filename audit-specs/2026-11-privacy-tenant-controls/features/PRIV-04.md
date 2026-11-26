<!-- ontos-privacy-tenant-controls:2026-11:PRIV-04 -->

**Závazné PO rozhodnutí DEC-23 — demo není closure gate:** Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.


# PRIV-04 — DSR: dostupný příjem, přiměřené ověření, owner inventory a bezpečný export bez plošných dvojích approvals

## 0. Povinné směrování, mandát a předpoklady

**WORKING / OUTPUT repository: TechsioCZ/ontos-analysis. Pracovní větev: [audit/2026-11-privacy-tenant-controls](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls). SOURCE / READ ONLY repository: TechsioCZ/ontos.**

Parent: [umbrella #12](https://github.com/TechsioCZ/ontos-analysis/issues/12). Závazný běhový postup: [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md). Specifikace: [features/PRIV-04.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/features/PRIV-04.md). Hard dependency: **CTRL-01**. Další níže uvedené keys jsou koordinační handoffy; nezavádějí kruhové blokování.

Produktové cesty `app/...` a `docs/...` v tomto zadání patří výhradně do **TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33**. Nehledej jejich chybění v pracovním ontos-analysis jako důkaz neimplementované funkce. Při spuštění CTRL-01 znovu připne aktuální source main, analysis HEAD a autoritativní scope; odchylky vůči přípravnému SHA výslovně uvede.

Autorizován je audit a návrh konkrétních náprav uložený do ontos-analysis. Tento issue neautorizuje úpravy produktu, jeho konfigurace, dat, issues, PR, větví ani jiných GitHub objektů v ontos. Žádný produkční side effect, zasílání zpráv, udělení práv nebo změna reálného Consent. Cizí demo není přístupné; původní QA hlášení zůstává REPORTED_UNVERIFIED.

Důkazní klasifikace: **STATIC_OBSERVED** = dohledatelný zdrojový kód nebo přesně citovaný design; u designu vždy připiš DESIGN_ONLY. **HYPOTHESIS** = možná příčina dosud nepotvrzená tokem. **PROPOSED** = doporučená produktová změna k rozhodnutí. Tyto klasifikace nejsou výsledky testů. Test result je výhradně PASS / FAIL / BLOCKED / NOT_RUN; všechny níže uvedené scénáře začínají **NOT_RUN**. Existující test ve zdroji ani zelený stub není důkaz fungování jiného deploymentu.

## 1. Cíl, vstupy a aktuálně známé důkazy

Prověřit DSR od intake po doručení a oddělit administrativní předání mezi rolemi od skutečně nutného lidského schvalování. Navrhnout jednoduchou běžnou cestu ověřeného požadavku subjektu, přitom zachovat přiměřené identity/representation proof, vlastnictví podkladů u jednotlivých microverticals a kontrolu přesného exportu před jeho vydáním.

**STATIC_OBSERVED, source entrypoints:** [TechsioCZ/ontos: create-dsr-case.action.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/actions/create-dsr-case.action.ts), [record-dsr-verification.action.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/actions/record-dsr-verification.action.ts), [privacy-dsr-owner-inventory-authority.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/actions/privacy-dsr-owner-inventory-authority.ts), [privacy-dsr-owner-task-authority.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/actions/privacy-dsr-owner-task-authority.ts), [privacy-dsr-substantive-decision-authority.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/actions/privacy-dsr-substantive-decision-authority.ts).

Pro export/delivery ověř [upsert-temporary-dsr-export.action.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/actions/upsert-temporary-dsr-export.action.ts), [dsr-delivery-access-authority.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/actions/dsr-delivery-access-authority.ts), [issue-dsr-delivery-access.action.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/actions/issue-dsr-delivery-access.action.ts), [record-dsr-delivery-evidence.action.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/actions/record-dsr-delivery-evidence.action.ts) a [owner-inventory.read.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/api/owner-inventory.read.ts). Veřejné schemas leží v `TechsioCZ/ontos:app/verticals/privacy/shared/apis/` pod odpovídajícími názvy.

Default [api/index.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/api/index.ts) obsahuje DsrIntakeReceipt, Verification, OwnerInventory/Task, SubstantiveDecision, Deadline, Delivery a DeliveryAccess UnavailableLive. Je to **STATIC_OBSERVED default composition**, nikoli důkaz, že každý runtime je nefunkční. **HYPOTHESIS:** chybějící důvěryhodná authority může být prezentována jako další schválení. [Ontos #1409](https://github.com/TechsioCZ/ontos/issues/1409) odděluje minimalizovanou Communications historii od DSR přístupu ke skutečně uchovaným datům; nejde o oprávnění exportovat kompletní cizí storage.

## 2. MicroVertical ownership a integrační hranice

Každá MicroVertical vlastní své canonical facts, vlastní tenant config, policy, rozhodnutí, persistence, události a lifecycle. Následující owner matice je závazná pro audit i návrh. Sdílené UI smí skládat owner API; nesmí převzít pravomoc rozhodovat za ownera.

| Owner | Vlastní fakta, konfigurace a rozhodnutí | Veřejný kontrakt / hranice |
|---|---|---|
| Privacy | DSR case, ověření/reprezentace ve svém procesu, koordinace, substantive response a delivery authority | Verzované DSR inventory/task/contribution/response/delivery contracts |
| Každý datový microvertical owner | Canonical osobní data, jejich význam, inventory, redaction a vlastní povolené execution | Vlastní public contribution/execution contract; žádný centrální SQL export |
| Identity / Party / subject owner | Důvěryhodný subject binding a pravomoc zástupce | Bounded proof, ne neomezený přístup všech resolverů k identity dokumentům |
| Core Authz / Media | Permission k chráněnému action/read a neutrální uložení/vydání bytes dle stávajícího modelu | Žádné právní rozhodnutí DSR a žádná druhá DSR ACL vedle public owner authority |
| Communications / kanál | Odeslání schváleného oznámení či delivery message a jeho outcome | Message evidence není receipt by subject nebo automatické vydání exportu |
| Tenant DSR správce/resolver | Přiřazení zodpovědnosti, supported workflow a review požadovaného scope | Role a pravidla ve vlastním Privacy owneru; přiřazení rolí není povinné rozdělení na různé osoby |

Komunikace mezi owners probíhá přes publikované verzované kontrakty a trusted operational context. Zakázané návrhy: cross-owner SQL, čtení cizích privátních tabulek či source modulů za běhu, cross-domain business transakce, kopie cizí canonical policy, univerzální centrální tenant business policy engine v Core. Core zůstává neutrální mechanismus identity, permission, audit a storage tam, kde mu současná architektura storage výslovně svěřuje. SpiceDB není autorita Privacy legal basis ani souhlas subjektu.

Dolož oddělené credentials/persistence a nezávislou deployovatelnost domén, explicitní contract version a compatibility pravidla. Výpadek ownera musí mít typovaný výsledek a definovaný retry/reconciliation režim; nesmí se změnit na implicitní povolení, převzetí cizího rozhodnutí nebo neřízené opakování účinku.

## 3. Rozhodnutí, tenant možnosti a nezměnitelné invarianty

**PROPOSED:** intake přijme minimální požadavek a evidence přijetí bez falešného požadavku na předem existující Portal login nebo dokončený export approval. Ověření identity/reprezentace a rozsahu následuje přiměřeně před zpřístupněním citlivých dat; příjem žádosti se nesmí zaměnit s právem obdržet celý export. Oprávněný člověk může plnit více procesních rolí, pokud doložený SoD invariant konkrétního toku nevyžaduje rozdílné identity.

Tenant může určit resolver assignment, podporované ověřovací/delivery kanály, delegace odpovědností a review pro přesně vymezené rizikové případy. Default pro běžnou verified vlastní žádost nemá vyžadovat druhého člověka pouze proto, že existují kroky intake→verification→response→delivery. U hromadného exportu, zastoupení či konfliktních podkladů lze navrhnout zvýšený review, ale každý práh a rozsah musí mít doménové odůvodnění; žádné vymyšlené počty/TTL.

Invarianty: DSR není univerzální download permission. Export má konkrétní subject/case/tenant/recipient/revision a current release authority. Owner inventory výpadek se nesmí vydávat za „žádná data“ ani case úplně vyřízen. Role resolvera neobchází cizí owner policy; DSR orchestrace nepřenáší canonical data ownership do Privacy. Existence deadline a receipt je evidence k ověření, ne záminka ke spuštění nové právní kalkulačky či automatického deletion jobu.

Návrh rozlišuje: (a) technický gate, (b) platnost business stavu, (c) skutečný souhlas konkrétního člověka, (d) volitelný review proces tenanta. Přítomnost více kontrol sama neprokazuje více schvalujících osob. Ke každému zjištění uveď konkrétní aktéra, operaci, cílový resource a nejmenší nutnou změnu. Nenavrhuj plošné vypnutí Privacy ani automatický převod unavailable na allow.

## 4. Leaf tasks a ověřitelné výstupy

### PRIV-04-T01 — Sestavit DSR state/action a actor mapu

Dohledat intake, assign resolver, verification, owner inventory/tasks, contribution, substantive decision, response, export, delivery a uzavření. Ke každému stavu uvést kdo jej mění, jaká evidence je nutná a zda se vyžaduje jiná lidská identita nebo pouze jiná permission. Oddělit existující handler od design-only kanálu nebo UI.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-04-T02 — Prověřit intake bez zbytečné vstupní blokace

Zmapovat receipt authority a payload minimálního požadavku. Vyhodnotit cestu bez přihlášeného účtu a případného zástupce; žádný skutečný export nesmí vzniknout jen intake. Popsat idempotentní příjem a viditelný stav pending verification v existujícím scope. No mandatory fake login není dovoleno číst citlivá data anonymně.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-04-T03 — Prověřit identity a representation proporcionalitu

Dohledat authoritative proof, expiry/revocation a scope žádosti. Rozlišit nedostatečný důkaz od skutečně neoprávněného žadatele. Navrhnout obnovu nebo doplnění podle existujících owner flow bez automatického sběru dalších dokumentů. Tenant konfigurace nesmí zrušit exact subject/recipient kontrolu ani libovolně blokovat intake.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-04-T04 — Doložit distributed owner inventory

Vypsat skutečné owner registrace, public inventory contracts, completeness a failure markers. Owner musí potvrdit empty vs unavailable. Doložit, že Privacy nepoužívá cross-schema SQL nebo přímý read cizího repo internals. Definovat complete/partial response a evidence pro unresolved owner; absence integrace je nález wiring, ne souhlas k centrálnímu skladu.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-04-T05 — Přezkoumat role, substantive review a tenant options

Rozložit konkrétní business rozhodnutí, procesní assignment a oprávnění. Navrhnout jeden odpovědný resolver pro rutinní case, pokud současné invarianty dovolují. Pro rizikové review popsat exact trigger, scope a odpovědného ownera; nebudovat nový obecný workflow framework. Změny klasifikovat CONFIGURE versus SIMPLIFY versus WIRE.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-04-T06 — Prověřit export assembly a release authority

Sledovat odkud přichází owner contributions, jak se vážou k exact snapshot/revision a jak se chrání údaje třetích osob. Zmapovat temporary export, access issuance, recipient verification a download gate při vydání bytes. Odlišit připravený soubor od vydaného a od prokazatelně doručeného; historie linku nesmí fungovat jako trvalý access grant.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-04-T07 — Prověřit deadlines, partial failure a recovery

Zkontrolovat authority pro deadline/response/delivery evidence a skutečnou current kompozici. Při nedostupném owneru zachovat známý case a neuvádět falešné complete; retry idempotentně doplní jen chybějící contribution. Nejisté doručení vyžaduje reconciliation, nikoli automatický druhý export nebo nový approval celého případu.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-04-T08 — Ověřit isolation, revocation a concurrency

Doložit public contract verze, samostatné persistence/credentials a nezávislé deployment Privacy, datových owners, Media a kanálu. Prověřit revokovaného resolvera po vytvoření exportu, změnu subject proof a stale contribution. Souběh dvou resolverů musí respektovat version/conflict pravidla místo tichého overwrite či dvojího vydání.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-04-T09 — Připravit scénáře, evidence a bounded návrh

Ke každému unnecessary approval určit přesný owner change a mapu spotřebitelů. Případné chybějící authority řešit PRIV-06, download DOWN-02 a send DOWN-01. Výstupem je konkrétní návrh v analysis repo, žádná reálná žádost, PII export nebo aktivace future DSR kanálu. Evidence nesmí obsahovat citlivý exportní obsah.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

## 5. Acceptance a E2E scénáře

Scénáře jsou zadáním budoucího ověření. Každý běh zapisuje case ID, source SHA, topology/contract verze, vstupy bez PII, aktéra a trusted scope, očekávaný i pozorovaný výsledek, evidence URI a result. Kombinace specifikace s fixture nesmí být vydávána za produkční E2E.

| Case | Název | Setup, akce a očekávaný invariant | Výchozí result |
|---|---|---|

| PRIV-04-C01 | Intake bez existujícího loginu | Povolený intake kanál přijme minimální žádost bez fake account; uloží receipt/pending state, ale nevydá žádná chráněná data. | NOT_RUN |

| PRIV-04-C02 | Běžný verified vlastní DSR | Jeden oprávněný resolver projde procesem v scope, kde neexistuje SoD; samostatné action názvy nevyžadují druhého člověka. | NOT_RUN |

| PRIV-04-C03 | Neověřený žadatel | Po intake není subject/representation prokázán; export ani jeho tajný link se nevydá a doplnění proof není prezentováno jako schvalování vůle žadatele. | NOT_RUN |

| PRIV-04-C04 | Zástupce s omezeným scope | Platný representation proof dovolí pouze daného subjecta a typ žádosti; jiný subject nebo rozšíření requestu vyžaduje novou relevantní evidence. | NOT_RUN |

| PRIV-04-C05 | Jiný tenant nebo case | Export/access evidence z jiného tenant/case/recipient se odmítne i oprávněnému resolverovi s obecným DSR permission. | NOT_RUN |

| PRIV-04-C06 | Authoritative empty inventory | Datový owner potvrzeně nemá relevantní data; jeho empty contribution je auditovatelná a nezakládá zbytečný manuální approval. | NOT_RUN |

| PRIV-04-C07 | Owner unavailable není empty | Timeout jednoho ownera vede k explicitně incomplete/blocked stavu; systém neuzavře case jako kompletně vyřízený. | NOT_RUN |

| PRIV-04-C08 | Partial retry contributions | Po doplnění dostupnosti se znovu získá pouze chybějící exact contribution; hotové podklady se neduplikují a case evidence neztratí provenance. | NOT_RUN |

| PRIV-04-C09 | Export revision a redaction | Vydává se právě schválená exact sestava s owner redakcí; starší link nesmí zobrazit novější obsah nebo údaje jiného subjecta. | NOT_RUN |

| PRIV-04-C10 | Revoked resolver/access | Po vytvoření exportu je oprávnění odvoláno; nové vydání/download aktuálně selže bez zničení samotného evidence objektu. | NOT_RUN |

| PRIV-04-C11 | Souběžní resolveři | Dva účastníci mění case/response; konflikt je explicitní, final response a delivery se neopakují jako dva nepřiznané výsledky. | NOT_RUN |

| PRIV-04-C12 | Nejistý delivery outcome | Provider timeout po možném převzetí není doručení ani jisté selhání; reconciliation proběhne před resend a zachová korelaci. | NOT_RUN |

| PRIV-04-C13 | Deadline evidence versus automatika | Case ukazuje aktuální ověřenou deadline authority a stav; chybějící autorita se netváří jako nová lidská povinnost, nevzniká libovolně zvolená lhůta. | NOT_RUN |

| PRIV-04-C14 | Oddělené owners a žádné auto mazání | Public contributions fungují s oddělenými DB/credentials; export expiry či uzavření case nezpůsobí novou automatickou purge/anonymizaci. | NOT_RUN |

### Přesný behaviorální kontrakt pro reprezentativní cesty

```gherkin

Scenario: Přijetí žádosti nepodmiňuje falešný účet
  Given tenant má schválený DSR intake kanál
  When oprávněným kanálem přijde žádost bez existující Portal session
  Then Privacy zaznamená minimální intake a receipt
  And chráněná data zůstanou nevydaná do relevantního ověření
Scenario: Chybějící owner odpověď není potvrzení absence
  Given jeden datový owner není dostupný
  When Privacy skládá owner inventory
  Then výsledek nese incomplete stav a konkrétní owner handoff
  And případ není označen jako kompletně vyřízený

```

## 6. Předání, evidence a Definition of Done

Veškeré výsledky ukládej výhradně do `TechsioCZ/ontos-analysis:ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/PRIV-04/`. Minimální balík: `findings.md` (konkrétní zásah a závažnost), `reverse-dependencies.json` (entrypoint → owner kontrakty → consumers), `owner-contracts.json` (owner, version, scope, failure a deployment hranice), `acceptance-matrix.json` (všechny case IDs a evidence), `remediation-design.md` (přesné změny navržené pro pozdější samostatně autorizovanou implementaci).

Ke každému findingu připoj evidence ID, source repo/SHA/path/symbol, design issue s datem čtení, aktuální aktivační status, skutečný nebo navrhovaný tenant knob a dopad na consumers. Evidence nesmí obsahovat raw osobní údaje, tajemství, tokeny, autentizační URL ani plné provider payloady. Absentní důkaz, neexistující implementace a unavailable dependency jsou tři rozdílné nálezy.

PRIV-06 vlastní audit production authority wiring, PRIV-05 retention/hold kolize a PRIV-03 subject flow. DOWN-02 kontroluje bytes/release hranici, DOWN-01 bezpečnou delivery/retry. Core poskytuje neutral permissions; ARCH-01 potvrzuje skutečné microvertical separation. Žádné nové temporary-export storage provider, univerzální case engine nebo automatické vykonání erasure není součástí objednaného auditu.

Dokončení vyžaduje dohledání reverse dependencies v povoleném současném scope, explicitní owner mapu, scénáře pro stale/revoked evidence, retry/concurrency a izolaci. Nevyžaduje vytvořit nové future/PARK funkce. Pokud realizace čeká na dřívější owner rozhodnutí, zaznamenej přesný handoff; nevynucuj dodatečné approval gate v běžném uživatelském toku jako náhradu chybějící implementace. Žádná automatická destrukce, purge, anonymizace či mazání při expiry není tímto zadáním autorizována.

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

Canonical owner v této větvi: #30. [Závazný v2 manifest](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing-v2.json). 

Převzaté přesné coverage z #39 (nikoliv samostatné úkoly; načti `rows[].routes[].requirement` z v2):
- #93: `PRIV-02-T01`, `PRIV-02-T02`, `PRIV-02-C01`, `PRIV-02-C05`

V tomto owner tasku proveď jednu canonical trace/fixture/execution a návrh opravy. Původní požadavky z #39 zůstávají závaznou coverage včetně dependency path, stage/lock/receipt a negative assertions; spoj s již připravenými lokálními leaf/cases. Explicitně zaznamenej COVERED_BY nebo unikátní assertion, exact evidence/owner/conditions a exportuj edges pro #41. Nikdo nesmí založit další worker pro importované ID ani opakovat již doložené assertion. Scope #253 a security zůstávají. 
