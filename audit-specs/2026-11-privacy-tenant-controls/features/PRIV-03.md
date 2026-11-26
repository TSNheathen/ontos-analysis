<!-- ontos-privacy-tenant-controls:2026-11:PRIV-03 -->

**Závazné PO rozhodnutí DEC-23 — demo není closure gate:** Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.


# PRIV-03 — Consent a Notice self-service: přímé odvolání, správný scope a přiměřené ověření

## 0. Povinné směrování, mandát a předpoklady

**WORKING / OUTPUT repository: TechsioCZ/ontos-analysis. Pracovní větev: [audit/2026-11-privacy-tenant-controls](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls). SOURCE / READ ONLY repository: TechsioCZ/ontos.**

Parent: [umbrella #12](https://github.com/TechsioCZ/ontos-analysis/issues/12). Závazný běhový postup: [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md). Specifikace: [features/PRIV-03.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/features/PRIV-03.md). Hard dependency: **CTRL-01**. Další níže uvedené keys jsou koordinační handoffy; nezavádějí kruhové blokování.

Produktové cesty `app/...` a `docs/...` v tomto zadání patří výhradně do **TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33**. Nehledej jejich chybění v pracovním ontos-analysis jako důkaz neimplementované funkce. Při spuštění CTRL-01 znovu připne aktuální source main, analysis HEAD a autoritativní scope; odchylky vůči přípravnému SHA výslovně uvede.

Autorizován je audit a návrh konkrétních náprav uložený do ontos-analysis. Tento issue neautorizuje úpravy produktu, jeho konfigurace, dat, issues, PR, větví ani jiných GitHub objektů v ontos. Žádný produkční side effect, zasílání zpráv, udělení práv nebo změna reálného Consent. Cizí demo není přístupné; původní QA hlášení zůstává REPORTED_UNVERIFIED.

Důkazní klasifikace: **STATIC_OBSERVED** = dohledatelný zdrojový kód nebo přesně citovaný design; u designu vždy připiš DESIGN_ONLY. **HYPOTHESIS** = možná příčina dosud nepotvrzená tokem. **PROPOSED** = doporučená produktová změna k rozhodnutí. Tyto klasifikace nejsou výsledky testů. Test result je výhradně PASS / FAIL / BLOCKED / NOT_RUN; všechny níže uvedené scénáře začínají **NOT_RUN**. Existující test ve zdroji ani zelený stub není důkaz fungování jiného deploymentu.

## 1. Cíl, vstupy a aktuálně známé důkazy

Auditovat celé Consent/Notice self-service od předložení textu a ověření subject/representation až po záznam rozhodnutí a dopad na consumers. Navrhnout odstranění nadbytečného staff či druhého lidského approval běžného souhlasu a zejména withdrawal. Zachovat prokazatelnou identitu, exact purpose/controller/version a skutečnou uživatelskou volbu bez umělého vynucení nesouvisejícího Notice.

**STATIC_OBSERVED, source:** [TechsioCZ/ontos: consent-self-service.action.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/actions/consent-self-service.action.ts) definuje `ConsentSelfServiceAuthority`, `consentSelfServiceAuthorityForScope`, `ConsentSelfServiceAuthorityUnavailableLive` a požadavek, že operace `CONSENT_WITHDRAW` zapisuje `WITHDRAWN`. Runtime předává trusted operation context a validuje purpose přes `loadAndValidateConsentPurpose`. Existující self-service handler sám nedokazuje skutečné end-to-end UI nebo production zapojení authority.

Další přesné entrypoints: [shared/apis/consent-self-service-action.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/shared/apis/consent-self-service-action.ts), [record-consent-decision.action.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/actions/record-consent-decision.action.ts), [acknowledge-privacy-notice.action.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/actions/acknowledge-privacy-notice.action.ts), [record-notice-provision.action.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/actions/record-notice-provision.action.ts), [privacy-notice-presentation.service.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/services/privacy-notice-presentation.service.ts).

[api/index.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/api/index.ts) v default composition používá several UnavailableLive, včetně self-service/presentation/delivery autorit. **HYPOTHESIS:** část friction může být nezapojený authority port, nikoli další lidské schvalování; skutečný composition root ověřuje PRIV-06. [Ontos #528](https://github.com/TechsioCZ/ontos/issues/528), [#529](https://github.com/TechsioCZ/ontos/issues/529), [#530](https://github.com/TechsioCZ/ontos/issues/530) a [#1451](https://github.com/TechsioCZ/ontos/issues/1451) jsou handoffy Notice/version/content; neztotožňuj publikovaný text, doložené provision, acknowledgement a Consent.

## 2. MicroVertical ownership a integrační hranice

Každá MicroVertical vlastní své canonical facts, vlastní tenant config, policy, rozhodnutí, persistence, události a lifecycle. Následující owner matice je závazná pro audit i návrh. Sdílené UI smí skládat owner API; nesmí převzít pravomoc rozhodovat za ownera.

| Owner | Vlastní fakta, konfigurace a rozhodnutí | Veřejný kontrakt / hranice |
|---|---|---|
| Privacy | Purpose/Consent lifecycle, Notice version/provision/acknowledgement, withdrawal, representation a aktuální relevance | Publikované self-service action/read contracts; privacy decision vlastní výhradně Privacy |
| Identity / Party / oprávněný subject owner | Authenticated subject binding, identity/representation facts v jejich canonical doméně | Bounded veřejný proof; Privacy nevytváří nové účty ani vlastní identitu |
| Content | Text, jazyková varianta, revision a edit/publish lifecycle | Exact content revision reference; publikování není Consent ani právní certifikace |
| Commerce Customer Context | Vlastní customer/profile binding a relevantní zákaznický context | Veřejná subject authority; žádný Privacy přímý read customer tabulek |
| Communications / kanál | Transport/presentation tam, kde je schválený owner, vlastní outcome | Doloží skutečnou provision delivery; nepřipisuje grant za otevřený email |
| Tenant Privacy správce | Purpose/Notice konfigurace, pověřené role a povolené kanály ve své doméně | Tenant config neudělá ze withdrawal žádost čekající na staff approval |

Komunikace mezi owners probíhá přes publikované verzované kontrakty a trusted operational context. Zakázané návrhy: cross-owner SQL, čtení cizích privátních tabulek či source modulů za běhu, cross-domain business transakce, kopie cizí canonical policy, univerzální centrální tenant business policy engine v Core. Core zůstává neutrální mechanismus identity, permission, audit a storage tam, kde mu současná architektura storage výslovně svěřuje. SpiceDB není autorita Privacy legal basis ani souhlas subjektu.

Dolož oddělené credentials/persistence a nezávislou deployovatelnost domén, explicitní contract version a compatibility pravidla. Výpadek ownera musí mít typovaný výsledek a definovaný retry/reconciliation režim; nesmí se změnit na implicitní povolení, převzetí cizího rozhodnutí nebo neřízené opakování účinku.

## 3. Rozhodnutí, tenant možnosti a nezměnitelné invarianty

**PROPOSED:** rutinní verified self-service grant/refuse/withdraw používá jednu vědomou uživatelskou akci a přiměřenou autentizaci/representation. Staff není prostředníkem, který musí schválit vůli subjecta. Withdrawal správně ověřeného subjecta se má účinně zaznamenat bez čekání na managera či druhého člověka; nesmí být podmíněn přijetím nové verze Notice, marketing Consent, vytvořením fake účtu nebo vyřízením nesouvisejícího DSR. To neznamená přijmout neověřený cizí subject reference.

Tenant může konfigurovat podporovaný self-service kanál, odpovědnou roli pro assisted path, materiálnost změn Notice v rámci owner pravidel a srozumitelný obsah. Nemůže vypnout možnost účinného odvolání ani vyžadovat novou vynucenou Consent kombinaci. Bez nového schválení neobjednávat kompletní customer preferences UI, nový authentication provider či generický approval engine. Přednost má zpřístupnění již existujícího owner flow a správné zapojení jeho autority.

Invarianty: exact subject/controller/purpose a relevantní Notice revision; záznam člověkem daného rozhodnutí se neodvozuje z publicace, faktu přihlášení nebo importu. Withdrawal nemění historický fakt předchozího rozhodnutí a nespouští automatické smazání. Změna textu stejné Notice nesmí zpětně přepsat evidence. Content může dovolit téže oprávněné osobě editovat a publikovat; druhý člověk se nesmí do Privacy toku doplnit jen kvůli dvěma action názvům.

Návrh rozlišuje: (a) technický gate, (b) platnost business stavu, (c) skutečný souhlas konkrétního člověka, (d) volitelný review proces tenanta. Přítomnost více kontrol sama neprokazuje více schvalujících osob. Ke každému zjištění uveď konkrétní aktéra, operaci, cílový resource a nejmenší nutnou změnu. Nenavrhuj plošné vypnutí Privacy ani automatický převod unavailable na allow.

## 4. Leaf tasks a ověřitelné výstupy

### PRIV-03-T01 — Sestavit úplný self-service a assisted flow

Dohledat public action/read routes, UI entrypoints, subject binding, representation authority a caller kontrakty. Rozlišit subject self-service, oprávněného zástupce, staff-assisted evidence zápis a správce konfigurace. Vyznačit kde je skutečné lidské potvrzení, technická autentizace a kde port vrací unavailable. Absentní UI nevydávat za další approval.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-03-T02 — Prověřit grant/refuse/withdraw scope

Zmapovat path.operation, decision enum, purpose/controller/version a temporal binding v handleru i doméně. Ověřit, že stejný universal validation pro grant neblokuje withdrawal nesouvisejícím novým textem. Opakovaný withdrawal je bezpečný a nenutí nové lidské potvrzení; request jiné osoby nebo jiné purpose se odmítne.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-03-T03 — Oddělit Notice publication, provision a Consent

Doložit všechny authority evidence pro presentation/provision/acknowledgement a jejich source. Porovnat Content [Ontos #1451](https://github.com/TechsioCZ/ontos/issues/1451) s Privacy [Ontos #528](https://github.com/TechsioCZ/ontos/issues/528)–530. Navrhnout UI text a audit eventy tak, aby publish, delivered, acknowledged a agreed nebyly synonymy; chybějící delivery proof nemůže být nahrazen admin check boxem bez skutečného podkladu.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-03-T04 — Ověřit přiměřené ověřování subjecta

Identifikovat existující assurance a representation contracts; předej jejich vlastníkovi rozhodnutí o vhodném důkazu. Pro expired proof nabídnout ověřenou obnovu podle existujícího flow, nikoli staff approval jako univerzální recovery. Nepřidávat vlastní OTP/Auth engine, dlouhodobé identity dokumenty ani libovolné timeouty.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-03-T05 — Navrhnout tenant nastavení a výchozí cestu

Vyjmenovat skutečně existující knobs a zvlášť PROPOSED volby. Default je dostupné verified self-service s okamžitým záznamem rozhodnutí, exact scope a viditelným výsledkem. Případná zvýšená kontrola staff-assisted korekce evidence nesmí být zaměněna za právo staffa zamítnout samotný withdrawal. U každého knobu určit Privacy nebo channel ownera.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-03-T06 — Prověřit materiality a version compatibility

Najít současný purpose/Notice materiality model a vazbu consent na verzi. Ověřit editorial vs material change na konkrétním kontraktu; nenavrhovat automaticky nový consent pro každý překlep ani automatické přenesení grant na nový účel. Content revision a Privacy legal relevance zůstávají dvě domény s public reference.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-03-T07 — Doložit concurrency a propagaci withdrawal

Sledovat idempotency, event/outbox a consumer current checks při současném grant/withdraw/send/import. Záznam withdrawal má jednoznačné pořadí a provenance; stale consumer allow nesmí povolit další účinek proti aktuálnímu exact scope. Reconciliation nesmí vyrábět nový consent nebo ztratit odmítnutí.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-03-T08 — Prověřit owner isolation a outage contract

Zkontrolovat, že consumer nečte Consent tabulku a UI nepíše přímo decision. Doložit samostatné deployment/version compatibility Identity, Privacy, Content a Communications. Definovat, co se uloží při nedostupné notification delivery po úspěšném withdrawal: vůle subjecta nezmizí kvůli zprávě. Unavailable authority a business denial zůstanou odlišné.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-03-T09 — Připravit E2E a minimální remediation

Vytvořit konkrétní wire/UX/validation návrhy s current scope a owner per change, bez nové plošné workflow platformy. Napojit testy na reálné public boundaries dostupného izolovaného harnessu; fixture authority není production proof. Popsat evidence uživatelského výsledku i skutečného serverového decision, ne jen HTTP status.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

## 5. Acceptance a E2E scénáře

Scénáře jsou zadáním budoucího ověření. Každý běh zapisuje case ID, source SHA, topology/contract verze, vstupy bez PII, aktéra a trusted scope, očekávaný i pozorovaný výsledek, evidence URI a result. Kombinace specifikace s fixture nesmí být vydávána za produkční E2E.

| Case | Název | Setup, akce a očekávaný invariant | Výchozí result |
|---|---|---|

| PRIV-03-C01 | Přímý verified grant | Subject s platným binding a relevantně předloženým textem provede vlastní grant; není potřeba dalšího schvalujícího staffa a Consent exact scope se uloží jednou. | NOT_RUN |

| PRIV-03-C02 | Refuse není consent | Subject odmítne; acknowledgement nebo předchozí provision nezmění výsledek na granted a unrelated service se neblokuje bez relevantního owner důvodu. | NOT_RUN |

| PRIV-03-C03 | Withdrawal bez staff approval | Ověřený subject odvolá exact Consent; účinný záznam nečeká na managera, frontu review ani druhou osobu. | NOT_RUN |

| PRIV-03-C04 | Novější Notice neblokuje odvolání | Existuje nová nepřijatá Notice; subject může odvolat dosavadní Consent bez jejího přijetí, při zachování ověřené identity a scope. | NOT_RUN |

| PRIV-03-C05 | Cizí subject/tenant a zástupce | Untrusted reference jiné osoby či tenant se odmítne; platný bounded representation proof dovolí jen vlastní relevantní scope. | NOT_RUN |

| PRIV-03-C06 | Expired proof a recovery | Neaktuální důkaz není přijat; stávající ověřovací flow ho obnoví bez povinného manuálního schválení každého withdrawal. | NOT_RUN |

| PRIV-03-C07 | Publikace textu není provision ani grant | Content Current revision sama nevytvoří Privacy provision evidence ani Consent; pozdější reálná prezentace má vlastní owner evidence. | NOT_RUN |

| PRIV-03-C08 | Editorial a material change | Editorial změna není automaticky nový účel; material změna nepřenese starý grant na nové zpracování bez relevantního owner posouzení. | NOT_RUN |

| PRIV-03-C09 | Duplicate withdrawal | Stejný action invocation zopakovaný po timeoutu skončí jedním konzistentním rozhodnutím a nespuští nový approval či automatické mazání. | NOT_RUN |

| PRIV-03-C10 | Grant/withdraw concurrency | Souběžné akce mají jasné pořadí/verzi; pozdní retry starého grant nesmí nepozorovaně přepsat novější withdrawal. | NOT_RUN |

| PRIV-03-C11 | Withdrawal proti send/import | Consumer s dřívějším allow před side effect prověří current relevant scope; po účinném withdrawal se consent-purpose účinek neprovede. | NOT_RUN |

| PRIV-03-C12 | Independent deployment a delivery outage | Privacy decision je vlastní canonical state; nedoručená potvrzovací zpráva nezruší již zaznamenaný withdrawal a nevede k private DB fallbacku. | NOT_RUN |

### Přesný behaviorální kontrakt pro reprezentativní cesty

```gherkin

Scenario: Odvolání není žádost o souhlas správce
  Given subject má platný důkaz totožnosti nebo reprezentace pro exact scope
  And existuje relevantní Consent
  When subject zvolí CONSENT_WITHDRAW
  Then Privacy zaznamená WITHDRAWN bez čekání na schválení staffa
  And nová Notice nesmí vyžadovat nový grant jako podmínku odvolání
  And záznam sám nespustí smazání osobních dat
Scenario: Publikace Notice nevytváří Consent
  Given Content zveřejnil přesnou revizi textu
  When žádný subject neprovedl Consent volbu
  Then Privacy nemá odvodit granted z pouhé publikace

```

## 6. Předání, evidence a Definition of Done

Veškeré výsledky ukládej výhradně do `TechsioCZ/ontos-analysis:ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/PRIV-03/`. Minimální balík: `findings.md` (konkrétní zásah a závažnost), `reverse-dependencies.json` (entrypoint → owner kontrakty → consumers), `owner-contracts.json` (owner, version, scope, failure a deployment hranice), `acceptance-matrix.json` (všechny case IDs a evidence), `remediation-design.md` (přesné změny navržené pro pozdější samostatně autorizovanou implementaci).

Ke každému findingu připoj evidence ID, source repo/SHA/path/symbol, design issue s datem čtení, aktuální aktivační status, skutečný nebo navrhovaný tenant knob a dopad na consumers. Evidence nesmí obsahovat raw osobní údaje, tajemství, tokeny, autentizační URL ani plné provider payloady. Absentní důkaz, neexistující implementace a unavailable dependency jsou tři rozdílné nálezy.

PRIV-02 vyhodnocuje relevanci rozhodnutí; PRIV-06 production zapojení self-service/presentation autorit. DOWN-03 vlastní content lifecycle a DOWN-01 delivery/consumer outcome. CORE-01/ARCH-01 pokrývají neutral identity a kontraktové hranice; nepřesouvat Consent rozhodnutí do Core. Nový preference management nebo customer UI z future roadmap se pouze označí DEFER.

Dokončení vyžaduje dohledání reverse dependencies v povoleném současném scope, explicitní owner mapu, scénáře pro stale/revoked evidence, retry/concurrency a izolaci. Nevyžaduje vytvořit nové future/PARK funkce. Pokud realizace čeká na dřívější owner rozhodnutí, zaznamenej přesný handoff; nevynucuj dodatečné approval gate v běžném uživatelském toku jako náhradu chybějící implementace. Žádná automatická destrukce, purge, anonymizace či mazání při expiry není tímto zadáním autorizována.

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

Canonical owner v této větvi: #29. [Závazný v2 manifest](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing-v2.json). 

Převzaté přesné coverage z #39 (nikoliv samostatné úkoly; načti `rows[].routes[].requirement` z v2):
- #92: `PRIV-01-T01`, `PRIV-01-T02`, `PRIV-01-T03`, `PRIV-01-T04`, `PRIV-01-T05`, `PRIV-01-T07`, `PRIV-01-C01`, `PRIV-01-C02`, `PRIV-01-C03`, `PRIV-01-C04`, `PRIV-01-C06`

V tomto owner tasku proveď jednu canonical trace/fixture/execution a návrh opravy. Původní požadavky z #39 zůstávají závaznou coverage včetně dependency path, stage/lock/receipt a negative assertions; spoj s již připravenými lokálními leaf/cases. Explicitně zaznamenej COVERED_BY nebo unikátní assertion, exact evidence/owner/conditions a exportuj edges pro #41. Nikdo nesmí založit další worker pro importované ID ani opakovat již doložené assertion. Scope #253 a security zůstávají. 
