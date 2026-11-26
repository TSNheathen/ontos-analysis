<!-- ontos-privacy-tenant-controls:2026-11:PRIV-02 -->

**Závazné PO rozhodnutí DEC-23 — demo není closure gate:** Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.


# PRIV-02 — Klasifikace organization dat a relevance purpose, legal basis a Consent

## 0. Povinné směrování, mandát a předpoklady

**WORKING / OUTPUT repository: TechsioCZ/ontos-analysis. Pracovní větev: [audit/2026-11-privacy-tenant-controls](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls). SOURCE / READ ONLY repository: TechsioCZ/ontos.**

Parent: [umbrella #12](https://github.com/TechsioCZ/ontos-analysis/issues/12). Závazný běhový postup: [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md). Specifikace: [features/PRIV-02.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/features/PRIV-02.md). Hard dependency: **CTRL-01**. Další níže uvedené keys jsou koordinační handoffy; nezavádějí kruhové blokování.

Produktové cesty `app/...` a `docs/...` v tomto zadání patří výhradně do **TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33**. Nehledej jejich chybění v pracovním ontos-analysis jako důkaz neimplementované funkce. Při spuštění CTRL-01 znovu připne aktuální source main, analysis HEAD a autoritativní scope; odchylky vůči přípravnému SHA výslovně uvede.

Autorizován je audit a návrh konkrétních náprav uložený do ontos-analysis. Tento issue neautorizuje úpravy produktu, jeho konfigurace, dat, issues, PR, větví ani jiných GitHub objektů v ontos. Žádný produkční side effect, zasílání zpráv, udělení práv nebo změna reálného Consent. Cizí demo není přístupné; původní QA hlášení zůstává REPORTED_UNVERIFIED.

Důkazní klasifikace: **STATIC_OBSERVED** = dohledatelný zdrojový kód nebo přesně citovaný design; u designu vždy připiš DESIGN_ONLY. **HYPOTHESIS** = možná příčina dosud nepotvrzená tokem. **PROPOSED** = doporučená produktová změna k rozhodnutí. Tyto klasifikace nejsou výsledky testů. Test result je výhradně PASS / FAIL / BLOCKED / NOT_RUN; všechny níže uvedené scénáře začínají **NOT_RUN**. Existující test ve zdroji ani zelený stub není důkaz fungování jiného deploymentu.

## 1. Cíl, vstupy a aktuálně známé důkazy

Prověřit, kde se na čistě organizační údaje nebo na účel s jiným platným právním základem nesprávně aplikuje osobní Consent. Navrhnout přesný applicability a purpose/basis model s běžnou automatickou cestou. Ochrana skutečných osob, kontaktů a relevantních námitek zůstává účinná; company flag nesmí vytvořit plošnou výjimku.

**STATIC_OBSERVED, source:** relevantní vstupy jsou [organization-business-applicability.read.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/api/organization-business-applicability.read.ts), [organization-business-applicability.service.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/services/organization-business-applicability.service.ts) a [veřejný kontrakt](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/shared/apis/organization-business-applicability.ts). Kontexty `ONTOS_PRIVACY_ORGANIZATION_BUSINESS_CONTEXTS` mají prázdný default. NOT_APPLICABLE cesta není globální vypnutí Privacy: vyžaduje exact current owner proof, klasifikaci, controller/purpose/native decision a omezené allowedFields. Samostatné organization IČO/profile-IČO public Reads neztotožňuj s povolením osobních kontaktů.

[processing-eligibility.read.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/api/processing-eligibility.read.ts), [evaluate-processing-eligibility.action.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/actions/evaluate-processing-eligibility.action.ts) a [processing-eligibility.policy.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/policies/processing-eligibility.policy.ts) tvoří cílové entrypoints pro dohledání skutečné doménové evaluace. Předchozí čtení odhalilo `ReliableConsentBlocker` s refused/withdrawn větví bez stejného `consentIsRequired` guardu, jaký řídí missing consent. **HYPOTHESIS:** bez důkazu správného purpose/scope může blocker přetékat na jiný platný základ; neoznačovat za potvrzenou univerzální chybu. Přesné definice a reverse deps vyhledat v připnutém source.

Legal basis vyžaduje odpovídající platné schválené přiřazení, ne dvě schvalující osoby. Nativní kompletní owner lookup může vytvořit autoritativní ABSENT pro intervention; není nutné ručně vkládat no-objection záznam pro každého subject. DESIGN_ONLY relevance zpráv navazuje na [Ontos #1396](https://github.com/TechsioCZ/ontos/issues/1396).

## 2. MicroVertical ownership a integrační hranice

Každá MicroVertical vlastní své canonical facts, vlastní tenant config, policy, rozhodnutí, persistence, události a lifecycle. Následující owner matice je závazná pro audit i návrh. Sdílené UI smí skládat owner API; nesmí převzít pravomoc rozhodovat za ownera.

| Owner | Vlastní fakta, konfigurace a rozhodnutí | Veřejný kontrakt / hranice |
|---|---|---|
| Privacy | Applicability, klasifikace použité pro ochranu, purpose verze, basis assignment, relevance Consent/interventions | Public eligibility/applicability response s exact scope a allowedFields |
| Party / customer owner | Pravdivá canonical identita a typ subjektu, source provenance, organization/contact fakta | Public owner proof; Privacy nerozhoduje canonical registraci firmy |
| Commerce / ostatní consumer | Business význam konkrétní operace a její vstupní/vrácená pole | Publikuje potřebný purpose/data use; vykonává vlastní business policy |
| Content / Communications | Přesný obsah a message use v jejich doméně | Předávají exact purpose/reference, nevybírají si vhodnější legal basis sami |
| Core / SpiceDB | Aktér a permission k operaci v tenant/LE scope | Neutrální allow/deny access; žádná právní klasifikace ani kopie souhlasů |
| Tenant Privacy správce | Doménové přiřazení relevantního purpose/basis a schválené klasifikační nastavení | Změny přes Privacy owner API, nikoli wildcard exempt v integraci |

Komunikace mezi owners probíhá přes publikované verzované kontrakty a trusted operational context. Zakázané návrhy: cross-owner SQL, čtení cizích privátních tabulek či source modulů za běhu, cross-domain business transakce, kopie cizí canonical policy, univerzální centrální tenant business policy engine v Core. Core zůstává neutrální mechanismus identity, permission, audit a storage tam, kde mu současná architektura storage výslovně svěřuje. SpiceDB není autorita Privacy legal basis ani souhlas subjektu.

Dolož oddělené credentials/persistence a nezávislou deployovatelnost domén, explicitní contract version a compatibility pravidla. Výpadek ownera musí mít typovaný výsledek a definovaný retry/reconciliation režim; nesmí se změnit na implicitní povolení, převzetí cizího rozhodnutí nebo neřízené opakování účinku.

## 3. Rozhodnutí, tenant možnosti a nezměnitelné invarianty

**PROPOSED:** tenant spravuje purpose/basis mapping a podporované kategorie použití v Privacy, s vysvětlením potřebných evidence. Default pro čistě organizační allowedFields je dokumentovaná NOT_APPLICABLE cesta, pokud ji owner facts a aktuální klasifikace skutečně opravňují. Default pro zpracování osobních údajů s platným jiným základem nevyžaduje samostatný marketing Consent. Změna základu je vědomá změna posouzení k danému účelu, nesmí se automaticky provést až po withdrawal tak, aby obcházela práva subjektu.

Invarianty: kontaktní osoba, identifikovatelný živnostník, personal email, poznámky nebo smíšený payload nejsou čistě organization jen proto, že mají IČO. Field-level exemption musí být bounded, auditovatelná a aktuální; unknown/mixed klasifikace nedostane plošné allow. Relevantní restriction/objection/hold a nativní business pravidla zůstávají. Privacy musí vyhodnotit konkrétní purpose, controller, subject a operaci, ne globální „customer má consent“. Nepřidávat automatické právní závěry podle jména nebo klientského booleanu. Určité duplicitní lookupy lze optimalizovat, ale receiving owner currentness musí zůstat obhajitelná.

Návrh rozlišuje: (a) technický gate, (b) platnost business stavu, (c) skutečný souhlas konkrétního člověka, (d) volitelný review proces tenanta. Přítomnost více kontrol sama neprokazuje více schvalujících osob. Ke každému zjištění uveď konkrétní aktéra, operaci, cílový resource a nejmenší nutnou změnu. Nenavrhuj plošné vypnutí Privacy ani automatický převod unavailable na allow.

## 4. Leaf tasks a ověřitelné výstupy

### PRIV-02-T01 — Inventarizovat applicability a všechny consumers

Vyhledat reference organization-business/ico/profile-ico applicability, source eligibility a generic processing response. Zaznamenat všechny operace a pole, nejen customer import; zahrnout source create/update, export a communications v aktivovaném scope. Identifikovat private reads, vlastní classify logiku u consumerů a fallbacky převádějící unknown na personal nebo na exempt.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-02-T02 — Doložit pravdu o organization proof

V current service rozložit owner proof, source/current object binding, allowedFields, controller a native decision. Určit, která fakta zaručuje Party/CCC a která Privacy. Připravit matrix čistá společnost / společnost s kontaktem / fyzická osoba / živnostník / neznámý záznam. Žádnou konkrétní klasifikaci nevydávat za právní výrok bez owner evidence a posouzení.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-02-T03 — Prověřit purpose a legal-basis resolution

Dohledat přesný assignment lookup a pravidla pro APPROVED, active window, cardinality a scope. Rozlišit missing basis, ambiguous basis a wrong purpose. Identifikovat kde UI mylně komunikuje business approval jako nutnost dalšího člověka. Navrhnout konfiguraci a default srozumitelný tenantovi bez univerzálního legal-basis dropdownu dostupného každému importéru.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-02-T04 — Ověřit Consent blocker relevance

Vyhledat ReliableConsentBlocker a consentIsRequired, sepsat truth table aktuální/absent/refused/withdrawn Consent pro consent a non-consent basis. Přesně svázat scope, účel a čas. Potvrdit nebo vyvrátit hypotézu přes legitimní fixture; samotná absence guardu není důkaz vadného business chování. Neodstraňovat blocker dříve, než je doložena zamýšlená relevance.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-02-T05 — Prověřit interventions a autoritativní absenci

Sledovat complete owner lookup, ABSENT syntézu, incomplete/unavailable lookup a jeho provenance. Doplnit matrix relevantní námitka vs námitka jiného účelu, restriction vs blanket zákaz. Navrhnout oddělený typ unknown, aby se absence evidence nevydávala ani za consent, ani za povinnost ručně schválit žádnou námitku.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-02-T06 — Navrhnout tenant classification a basis workflow

Popsat Privacy-owned nastavení kategorií, scope, basis mapping a způsob preview dopadu změny. Typové výjimky mají použít existující contracts a business evidence; žádný integrátorův skipPrivacy flag. Vymezit, kdy stačí jeden odpovědný správce a kdy je tenantem zvolená kontrola; neobjednávat novou centrální policy platformu.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-02-T07 — Připravit minimalizaci a smíšené payloady

Zjistit, zda owner může přijmout bezpečnou subset allowedFields, nebo musí odmítnout atomickou business operaci. Výsledek má být explicitní per field/operation, ne nepozorované ořezání údajů. Osobní kontakt nemá zablokovat nezávislý čistě company identifikátor, pokud public owner contract partial operaci podporuje; tuto možnost pouze navrhnout, pokud implementace chybí.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-02-T08 — Doložit public contracts a izolaci

Prověřit, že klasifikace, legal-basis resolution a Consent relevance nejsou duplikovány v Core, Symmy nebo UI. Popsat versioned request/response, compatibility a invalidation po klasifikační změně. Připravit independent deployment/outage scénář; consumer nesmí kvůli unavailable Privacy přímo číst její tabulky ani přepnout na vlastní právní engine.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-02-T09 — Uzavřít truth tables, E2E a change proposal

Ke všem zjištěním přidat exact source permalink a current activation. Dodělat tabulku kombinací actor/subject class/purpose/basis/Consent/intervention v reprezentativním rozsahu. Vybrat nejmenší změny normalizace, relevance a komunikace; hypotézy, které se nepotvrdí, uzavřít jako vyvrácené bez změny chování.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

## 5. Acceptance a E2E scénáře

Scénáře jsou zadáním budoucího ověření. Každý běh zapisuje case ID, source SHA, topology/contract verze, vstupy bez PII, aktéra a trusted scope, očekávaný i pozorovaný výsledek, evidence URI a result. Kombinace specifikace s fixture nesmí být vydávána za produkční E2E.

| Case | Název | Setup, akce a očekávaný invariant | Výchozí result |
|---|---|---|

| PRIV-02-C01 | Čisté organization allowedFields | Aktuální owner proof pro společnost a povolená neosobní pole vedou k bounded NOT_APPLICABLE; automatické current rozhodnutí nepotřebuje osobní Consent. | NOT_RUN |

| PRIV-02-C02 | Company s osobním kontaktem | Stejný payload obsahuje konkrétní osobu/email; organization exemption nepovolí osobní část. Owner buď zpracuje explicitně podporovaný subset, nebo srozumitelně odmítne atomickou operaci. | NOT_RUN |

| PRIV-02-C03 | Živnostník nebo nejasný typ | IČO či company label samy nestačí; current owner klasifikace rozhodne relevantní režim, unknown se nezmění na allow. | NOT_RUN |

| PRIV-02-C04 | Platný non-consent basis | Pro daný účel je platný jiný schválený basis a žádný relevantní blocker; chybějící marketing Consent nepřidá povinné schválení importu. | NOT_RUN |

| PRIV-02-C05 | Consent basis bez souhlasu | Když je pro exact scope Consent skutečně potřebný a chybí, operation neprojde. Návrh zjednodušení nesmí vytvořit default granted. | NOT_RUN |

| PRIV-02-C06 | Withdrawal stejného účelu | Relevantní withdrawn Consent zastaví future zpracování pro daný consent účel; automatický switch na jiný základ se neprovede. | NOT_RUN |

| PRIV-02-C07 | Withdrawal cizího účelu | Marketing withdrawal je oddělen od jiného legitimního transakčního purpose; nejprve ověřit přesné scope, aby se „relevance“ nestala bypass. | NOT_RUN |

| PRIV-02-C08 | APPROVED versus dvě identity | Jeden oprávněný správce platně nastaví basis dle existujícího modelu; pokud žádný skutečný SoD neexistuje, UI nevyžaduje dalšího člověka jen kvůli enum APPROVED. | NOT_RUN |

| PRIV-02-C09 | ABSENT versus unavailable intervention | Úplný autoritativní lookup bez námitek může dát ABSENT; timeout/incomplete lookup je unknown/unavailable a není zaměnitelný s absencí. | NOT_RUN |

| PRIV-02-C10 | Změna klasifikace během operace | Před native side effect se company-only scope změní na smíšený; stale exemption se nepoužije pro nově osobní pole. | NOT_RUN |

| PRIV-02-C11 | Cross-scope proof a retry | Reused proof z jiné osoby/tenant/controller nebo změněného payloadu se odmítne; opakování exact requestu zůstává idempotentní v owning operation. | NOT_RUN |

| PRIV-02-C12 | Owner isolation a contract drift | Privacy a Party mají oddělené DB a verze; unsupported contract nebo nedostupný proof nevytvoří lokální klasifikační fallback v integraci. | NOT_RUN |

### Přesný behaviorální kontrakt pro reprezentativní cesty

```gherkin

Scenario: Jiný platný účel se neposuzuje jako marketing Consent
  Given Privacy doložila exact purpose a platný non-consent legal basis
  And neexistuje jiný relevantní blocker
  When consumer požádá o tuto přesnou operaci
  Then chybějící marketing Consent sám o sobě operaci nezablokuje
Scenario: Company exemption není exemption kontaktní osoby
  Given organization proof povoluje pouze company allowedFields
  When request přidá údaje identifikovatelného kontaktu
  Then tyto údaje nedostanou NOT_APPLICABLE z pouhého company flagu

```

## 6. Předání, evidence a Definition of Done

Veškeré výsledky ukládej výhradně do `TechsioCZ/ontos-analysis:ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/PRIV-02/`. Minimální balík: `findings.md` (konkrétní zásah a závažnost), `reverse-dependencies.json` (entrypoint → owner kontrakty → consumers), `owner-contracts.json` (owner, version, scope, failure a deployment hranice), `acceptance-matrix.json` (všechny case IDs a evidence), `remediation-design.md` (přesné změny navržené pro pozdější samostatně autorizovanou implementaci).

Ke každému findingu připoj evidence ID, source repo/SHA/path/symbol, design issue s datem čtení, aktuální aktivační status, skutečný nebo navrhovaný tenant knob a dopad na consumers. Evidence nesmí obsahovat raw osobní údaje, tajemství, tokeny, autentizační URL ani plné provider payloady. Absentní důkaz, neexistující implementace a unavailable dependency jsou tři rozdílné nálezy.

PRIV-01 používá relevance výsledky pro source evidence; PRIV-03 řeší skutečné Consent/self-service operace; PRIV-06 production authority. INT-02 zachovává customer canonical ownership. DOWN-01 potřebuje exact purpose relevance před send. Přímé odkazy na definice ReliableConsentBlocker doplní běh, jejich název v přípravě není samo o sobě prokázaný runtime defect.

Dokončení vyžaduje dohledání reverse dependencies v povoleném současném scope, explicitní owner mapu, scénáře pro stale/revoked evidence, retry/concurrency a izolaci. Nevyžaduje vytvořit nové future/PARK funkce. Pokud realizace čeká na dřívější owner rozhodnutí, zaznamenej přesný handoff; nevynucuj dodatečné approval gate v běžném uživatelském toku jako náhradu chybějící implementace. Žádná automatická destrukce, purge, anonymizace či mazání při expiry není tímto zadáním autorizována.

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

Canonical owner v této větvi: #23. [Závazný v2 manifest](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing-v2.json). 

Převzaté přesné coverage z #39 (nikoliv samostatné úkoly; načti `rows[].routes[].requirement` z v2):
- #44: `ID-02-T02`, `ID-02-T05`, `ID-02-T07`, `ID-02-C04`, `ID-02-C06`
- #46: `ID-04-T04`, `ID-04-C03`, `ID-04-C05`

V tomto owner tasku proveď jednu canonical trace/fixture/execution a návrh opravy. Původní požadavky z #39 zůstávají závaznou coverage včetně dependency path, stage/lock/receipt a negative assertions; spoj s již připravenými lokálními leaf/cases. Explicitně zaznamenej COVERED_BY nebo unikátní assertion, exact evidence/owner/conditions a exportuj edges pro #41. Nikdo nesmí založit další worker pro importované ID ani opakovat již doložené assertion. Scope #253 a security zůstávají. 
