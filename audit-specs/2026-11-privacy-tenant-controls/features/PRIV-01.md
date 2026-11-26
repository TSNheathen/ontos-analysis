<!-- ontos-privacy-tenant-controls:2026-11:PRIV-01 -->

**Závazné PO rozhodnutí DEC-23 — demo není closure gate:** Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.


# PRIV-01 — Source Privacy: standing scope a automatické odvození přesné evidence bez ručních approvals každého importu

## 0. Povinné směrování, mandát a předpoklady

**WORKING / OUTPUT repository: TechsioCZ/ontos-analysis. Pracovní větev: [audit/2026-11-privacy-tenant-controls](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls). SOURCE / READ ONLY repository: TechsioCZ/ontos.**

Parent: [umbrella #12](https://github.com/TechsioCZ/ontos-analysis/issues/12). Závazný běhový postup: [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md). Specifikace: [features/PRIV-01.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/features/PRIV-01.md). Hard dependency: **CTRL-01**. Další níže uvedené keys jsou koordinační handoffy; nezavádějí kruhové blokování.

Produktové cesty `app/...` a `docs/...` v tomto zadání patří výhradně do **TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33**. Nehledej jejich chybění v pracovním ontos-analysis jako důkaz neimplementované funkce. Při spuštění CTRL-01 znovu připne aktuální source main, analysis HEAD a autoritativní scope; odchylky vůči přípravnému SHA výslovně uvede.

Autorizován je audit a návrh konkrétních náprav uložený do ontos-analysis. Tento issue neautorizuje úpravy produktu, jeho konfigurace, dat, issues, PR, větví ani jiných GitHub objektů v ontos. Žádný produkční side effect, zasílání zpráv, udělení práv nebo změna reálného Consent. Cizí demo není přístupné; původní QA hlášení zůstává REPORTED_UNVERIFIED.

Důkazní klasifikace: **STATIC_OBSERVED** = dohledatelný zdrojový kód nebo přesně citovaný design; u designu vždy připiš DESIGN_ONLY. **HYPOTHESIS** = možná příčina dosud nepotvrzená tokem. **PROPOSED** = doporučená produktová změna k rozhodnutí. Tyto klasifikace nejsou výsledky testů. Test result je výhradně PASS / FAIL / BLOCKED / NOT_RUN; všechny níže uvedené scénáře začínají **NOT_RUN**. Existující test ve zdroji ani zelený stub není důkaz fungování jiného deploymentu.

## 1. Cíl, vstupy a aktuálně známé důkazy

Prověřit a navrhnout odstranění opakovaného ručního nastavování Privacy evidence pro každý importovaný zákaznický záznam. Cílem je tenantem spravovaný source scope, ze kterého Privacy při konkrétní operaci odvodí aktuální, přesnou a auditovatelnou eligibility. Source konfigurace nesmí nahradit aktuální rozhodnutí ani přesunout jeho vlastnictví do Symmy/Core. Audit odděluje přísnou policy od chybějícího production wiring.

**STATIC_OBSERVED, source:** [TechsioCZ/ontos: source-processing-eligibility.read.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/api/source-processing-eligibility.read.ts) obsahuje `evaluateSourceProcessingEligibility`, `currentContextMatches`, `sourceRequestMatches` a konfiguraci `ONTOS_PRIVACY_SOURCE_PROCESSING_CONTEXTS`. Výchozí konfigurace je prázdná; schema omezuje seznam na 4096 contextů. Match zahrnuje trusted tenant/Legal Entity/principal/authMethod, přesný request a časovou platnost. Request obsahuje occurrence a scope; nejde o obecné povolení konektoru. Ve [veřejném kontraktu](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/shared/apis/source-processing-eligibility.ts) ověř pole a failure enumy.

Nativní handler má úzkou větev `CURRENT_SOURCE_PERSON` pro související vznik cíle v `commerce.customer-context` / PROFILE_CREATE. Nezobecňuj ji na veškeré party/product operace. Ne-ALLOWED generic eligibility může být shrnuta do `DENIED / PROCESSING_NOT_ALLOWED`; ověř míru ztráty důvodu pro diagnostický handoff. [Ontos PR #1542](https://github.com/TechsioCZ/ontos/pull/1542) se při přípravě týkal standing integration authority a zůstával open; není důkazem nasazené source Privacy konfigurace a jeho merge status je nutné při běhu znovu ověřit.

**HYPOTHESIS:** požadavek na přesný ručně dodaný context pro každou occurrence může být hlavní administrativní překážkou importu; není doloženo, že stejná kompozice běží v cizím demu. Symmy pre-admission a receiving owner recheck jsou dvě technické hranice, nikoli automaticky dva lidé. Evidence o source mapping, native input a caller existenci se koordinuje s INT children.

## 2. MicroVertical ownership a integrační hranice

Každá MicroVertical vlastní své canonical facts, vlastní tenant config, policy, rozhodnutí, persistence, události a lifecycle. Následující owner matice je závazná pro audit i návrh. Sdílené UI smí skládat owner API; nesmí převzít pravomoc rozhodovat za ownera.

| Owner | Vlastní fakta, konfigurace a rozhodnutí | Veřejný kontrakt / hranice |
|---|---|---|
| Privacy | Source processing scope, purpose/legal basis relevance, evidence derivation a finální Privacy eligibility | Verzovaný source-processing-eligibility kontrakt; bounded decision pro přesnou operaci |
| Party / Commerce Customer Context | Canonical customer/party/profile data, target existence, business admissibility, native write a lokální tenant policy | Vlastní public intake/commands; Privacy smí rozhodnout, nikoli zapisovat jejich tabulky |
| Symmy / integration owner | Connection identity, mapování vstupu, transport, occurrence/idempotency a orchestrace | Předá provenance/source keys přes public contracts; nesmí podepsat vlastní Privacy allow |
| Core / Authz | Trusted principal/scope, workload permission, technické delegování a audit mechanismy | Permission/mandate rozhodnutí bez účelu, právního základu nebo kopie Consent |
| Tenant Privacy správce | Schválená doménová konfigurace zdroje a její revize v Privacy | Owner UI/API; nerozesílá JSON pro každý customer a neuděluje blanket wildcard |

Komunikace mezi owners probíhá přes publikované verzované kontrakty a trusted operational context. Zakázané návrhy: cross-owner SQL, čtení cizích privátních tabulek či source modulů za běhu, cross-domain business transakce, kopie cizí canonical policy, univerzální centrální tenant business policy engine v Core. Core zůstává neutrální mechanismus identity, permission, audit a storage tam, kde mu současná architektura storage výslovně svěřuje. SpiceDB není autorita Privacy legal basis ani souhlas subjektu.

Dolož oddělené credentials/persistence a nezávislou deployovatelnost domén, explicitní contract version a compatibility pravidla. Výpadek ownera musí mít typovaný výsledek a definovaný retry/reconciliation režim; nesmí se změnit na implicitní povolení, převzetí cizího rozhodnutí nebo neřízené opakování účinku.

## 3. Rozhodnutí, tenant možnosti a nezměnitelné invarianty

**PROPOSED:** správce jednou nastaví v Privacy zdroj, controller/Legal Entity, přesný přípustný účel, zpracovávané kategorie, relevantní operace a omezení; změny revizuje v rámci owner API. Default pro rutinní occurrence uvnitř platného scope je automatické odvození evidence bez dalšího člověka. Změna purpose, controller, kategorie dat nebo rozsahu operace je změna konfigurace k opětovnému posouzení, ne tichá eskalace. Možný tenant review pro vybrané citlivé změny je návrh k validaci, nikoli nový univerzální approval engine.

Invarianty: exact tenant/LE/source/occurrence/operation/target binding, aktuální basis a relevantní intervention, protection proti replay, stale evidence a cross-tenant použití. `APPROVED` stav legal basis je business stav; bez dokladu dvou identit jej nepojmenovávej four-eyes. Standing authority nesmí být neomezená, nesmí kopírovat core mandate a nemá libovolně vymyšlenou TTL. Doba platnosti má vycházet z existujícího kontraktu a doménové potřeby. Autoritativní absence námitky může vzniknout úplným owner lookupem; neobjednávej ruční seed záznamů „žádná námitka“ pro každého zákazníka.

Návrh rozlišuje: (a) technický gate, (b) platnost business stavu, (c) skutečný souhlas konkrétního člověka, (d) volitelný review proces tenanta. Přítomnost více kontrol sama neprokazuje více schvalujících osob. Ke každému zjištění uveď konkrétní aktéra, operaci, cílový resource a nejmenší nutnou změnu. Nenavrhuj plošné vypnutí Privacy ani automatický převod unavailable na allow.

## 4. Leaf tasks a ověřitelné výstupy

### PRIV-01-T01 — Zafixovat skutečný source-to-owner tok

Dohledat reverse dependencies veřejného source eligibility Read od API přes Symmy až po Party a Commerce receiving commands. Zaznamenat konkrétní operation IDs, payload, source occurrence a okamžik skutečného zápisu. U každé větve určit implementováno/design-only/test harness. Zvlášť sledovat create před existencí targetu a update již importovaného targetu; nedávat missing product target automaticky za vinu Privacy.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-01-T02 — Rozebrat přesný context matching a defaulty

V pinned readeru rozložit requestEquivalent/currentContextMatches, effective/validUntil, trusted actor, target ref a 4096 cap. Doložit co musí přinést caller a co poskytuje server. Rozlišit no context, multiple/conflicting context, expired context, target mismatch a owner unavailable. Ukázat, které položky jsou příprava source scope a které mají vznikat automaticky při occurrence.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-01-T03 — Navrhnout owner-managed standing source konfiguraci

Popsat minimální Privacy-owned model source scope, revize a effective state, způsob nastavení existujícím tenant správcem a read-only preview dopadu. Nepřidávat druhý connection registry ani kopii Core mandate. Pro každé pole určit authoritative owner, validation a změny vyžadující nové vědomé potvrzení správce. Konkrétní shape označit PROPOSED, nikoli hotový runtime.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-01-T04 — Navrhnout odvození exact evidence

Od standing scope odvodit při konkrétním requestu exact decision se source occurrence, controller, purpose, operation a cílem nebo povoleným create admission. Pojmenovat currentness/revocation a provenance důkaz bez klientského self-asserted allow. U bulk importu popsat dávkování owner lookupů bez weakening jednotlivého scope a bez přesouvání PII do konfiguračních záznamů.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-01-T05 — Oddělit business state od lidského review

Vypsat každou permission, basis APPROVED, owner authority, source applicability a native gate. Doložit počet lidských úkonů a lidských identit z reálného action graphu. Označit redundanci, skutečný SoD invariant a pouhou technickou validaci. Navrhnout automatickou rutinní cestu a tenant review pouze konkrétní změny scope; žádný plošný bypass.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-01-T06 — Ověřit create admission, idempotency a replay

Pro CURRENT_SOURCE_PERSON doložit přesné povolené operace a korelaci nového targetu; zachovat úzký případ. Prověřit duplicate occurrence, mutation téhož idempotency key, stale target a souběžné revocation. Odpověď source ownera nesmí dovolovat arbitrary target ani přeskočit receiving owner gate. Retry po nejistém native commit musí nejprve reconciliovat.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-01-T07 — Připravit uživatelsky akční důvody blokace

Navrhnout mapping no source setup / expired authority / basis not applicable / protected material / unavailable owner do bezpečné diagnostiky. Zachovat příčinu a jejího ownera přes pre-admission i receiving recheck. Administrátor musí poznat konfigurační krok versus výpadek; konečný zákaz neprezentovat jako žádost o další schválení, pokud žádné approval API neexistuje.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-01-T08 — Doložit izolaci a kompatibilní handoff

Připravit contract inventory Privacy→integration→receiving owner včetně verzí, přenášené evidence a závislostí runtime. Dokázat možnost samostatného deploymentu Privacy a source ownera bez privátních importů nebo sdílené business transakce. Při unavailable Privacy žádné vymyšlené allow; bounded retry se týká technického selhání, ne změny právního rozhodnutí.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### PRIV-01-T09 — Navrhnout bounded remediation a pokrýt E2E

Sepsat přesný change set pro pozdější implementaci, migration z per-occurrence env pouze jako návrh, seznam dotčených consumers a rollback hranice. K existujícím PR/issues uvést overlap, nic v ontos neměnit. E2E scénáře musí zahrnovat skutečný public boundary a nativní persistence v izolovaném povoleném prostředí; absence takového prostředí je NOT_RUN/BLOCKED.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

## 5. Acceptance a E2E scénáře

Scénáře jsou zadáním budoucího ověření. Každý běh zapisuje case ID, source SHA, topology/contract verze, vstupy bez PII, aktéra a trusted scope, očekávaný i pozorovaný výsledek, evidence URI a result. Kombinace specifikace s fixture nesmí být vydávána za produkční E2E.

| Case | Název | Setup, akce a očekávaný invariant | Výchozí result |
|---|---|---|

| PRIV-01-C01 | Rutinní import po nastavení zdroje | Platný tenant source scope, basis a workload importují novou oprávněnou occurrence; evidence vznikne automaticky, jeden člověk nepřidává další JSON/approval a target zapíše jen jeho owner. | NOT_RUN |

| PRIV-01-C02 | Chybějící source konfigurace | Bez contextu nebo nové konfigurace request bezpečně neprojde; UI vrátí ownera a chybějící nastavení, nikoli smyšlený právní zákaz nebo neurčitý další souhlas. | NOT_RUN |

| PRIV-01-C03 | Změna účelu a categorie | Request mimo schválený purpose/data category nepoužije starý scope; správce dostane konkrétní návrh změny konfigurace, běžící import se sám nerozšíří. | NOT_RUN |

| PRIV-01-C04 | Scope jiného tenant/LE/principal | Zachycená evidence z jiného tenant/LE nebo workloadu se odmítne i při shodném source ID a occurrence; záznam příslušného ownera zůstane beze změny. | NOT_RUN |

| PRIV-01-C05 | Create ještě neexistujícího targetu | Povolený PROFILE_CREATE CURRENT_SOURCE_PERSON koreluje nový target; jiný operation/target se stejným contextem neprojde. | NOT_RUN |

| PRIV-01-C06 | Revocation před native write | Po pre-admission je source scope nebo relevantní basis odvolán; receiving owner current check zabrání vedlejšímu účinku a vrátí rozlišitelný důvod. | NOT_RUN |

| PRIV-01-C07 | Bez souhlasu tam, kde není basis consent | Relevantní jiný platný právní základ a žádný jiný blocker nevyžadují marketing Consent; exact relevance se rozhoduje v Privacy, nikoli v integraci. | NOT_RUN |

| PRIV-01-C08 | Relevantní restriction/hold | Aktuální ochrana pro konkrétní materiál se respektuje; source standing scope ji nemůže přehlasovat ani po retry. | NOT_RUN |

| PRIV-01-C09 | Duplicate a changed payload | Opakování stejné occurrence vede k jednom účinku; stejné idempotency key se změněným obsahem není druhé nepozorované zpracování. | NOT_RUN |

| PRIV-01-C10 | Souběžná revize source scope | Import a změna konfigurace mají dohledatelnou decision revision; stale allow se nepřenese na novou kategorii či controller. | NOT_RUN |

| PRIV-01-C11 | Nejistý owner write a retry | Při timeoutu po možném commitu integrace reconciliuje výsledek; nevytváří druhého zákazníka ani nové neodůvodněné lidské approval. | NOT_RUN |

| PRIV-01-C12 | Oddělené deployment a výpadek | Privacy a receiving owner mají samostatné persistence/credentials; výpadek nebo incompatible contract je unavailable bez private DB fallbacku a bez nekonečného retry. | NOT_RUN |

### Přesný behaviorální kontrakt pro reprezentativní cesty

```gherkin

Scenario: Rutinní occurrence používá předem nastavený Privacy source scope
  Given Privacy vlastní aktuální scope pro přesný tenant, zdroj, účel a operaci
  And receiving owner potvrzuje přípustnost vlastní business operace
  When oprávněný workload zpracuje novou odpovídající occurrence
  Then Privacy odvodí exact current evidence
  And není vyžadován nový lidský approval každého řádku
  And pouze receiving owner zapíše svůj canonical target
Scenario: Zdrojová konfigurace nezastoupí revokované oprávnění
  Given pre-admission byl povolen
  When relevantní scope před native write přestane platit
  Then receiving boundary další účinek odmítne s konkrétním důvodem

```

## 6. Předání, evidence a Definition of Done

Veškeré výsledky ukládej výhradně do `TechsioCZ/ontos-analysis:ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/PRIV-01/`. Minimální balík: `findings.md` (konkrétní zásah a závažnost), `reverse-dependencies.json` (entrypoint → owner kontrakty → consumers), `owner-contracts.json` (owner, version, scope, failure a deployment hranice), `acceptance-matrix.json` (všechny case IDs a evidence), `remediation-design.md` (přesné změny navržené pro pozdější samostatně autorizovanou implementaci).

Ke každému findingu připoj evidence ID, source repo/SHA/path/symbol, design issue s datem čtení, aktuální aktivační status, skutečný nebo navrhovaný tenant knob a dopad na consumers. Evidence nesmí obsahovat raw osobní údaje, tajemství, tokeny, autentizační URL ani plné provider payloady. Absentní důkaz, neexistující implementace a unavailable dependency jsou tři rozdílné nálezy.

Koordinace: INT-01/INT-02 pro connection/setup a customer intake, PRIV-02 pro relevance, PRIV-06 pro production composition, CORE-01/ARCH-01 pro neutral authority/ownership. [Ontos PR #1542](https://github.com/TechsioCZ/ontos/pull/1542) je související zdroj k porovnání, nikoli hard dependency nebo objednávka jeho merge. Produkty před importem patří do integračního owner toku; tento child neodstraňuje jejich business admission.

Dokončení vyžaduje dohledání reverse dependencies v povoleném současném scope, explicitní owner mapu, scénáře pro stale/revoked evidence, retry/concurrency a izolaci. Nevyžaduje vytvořit nové future/PARK funkce. Pokud realizace čeká na dřívější owner rozhodnutí, zaznamenej přesný handoff; nevynucuj dodatečné approval gate v běžném uživatelském toku jako náhradu chybějící implementace. Žádná automatická destrukce, purge, anonymizace či mazání při expiry není tímto zadáním autorizována.

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

Canonical owner v této větvi: #22. [Závazný v2 manifest](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing-v2.json). 

Převzaté přesné coverage z #39 (nikoliv samostatné úkoly; načti `rows[].routes[].requirement` z v2):
- #43: `ID-01-T03`, `ID-01-T07`, `ID-01-C04`, `ID-01-C05`

V tomto owner tasku proveď jednu canonical trace/fixture/execution a návrh opravy. Původní požadavky z #39 zůstávají závaznou coverage včetně dependency path, stage/lock/receipt a negative assertions; spoj s již připravenými lokálními leaf/cases. Explicitně zaznamenej COVERED_BY nebo unikátní assertion, exact evidence/owner/conditions a exportuj edges pro #41. Nikdo nesmí založit další worker pro importované ID ani opakovat již doložené assertion. Scope #253 a security zůstávají. 
