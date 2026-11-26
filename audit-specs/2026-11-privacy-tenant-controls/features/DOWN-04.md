<!-- ontos-privacy-tenant-controls:2026-11:DOWN-04 -->

**Závazné PO rozhodnutí DEC-23 — demo není closure gate:** Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.


# DOWN-04 — Storefront: veřejný Guest read bez falešného loginu a přesná Retail/B2B owner práva

## 0. Povinné směrování, mandát a předpoklady

**WORKING / OUTPUT repository: TechsioCZ/ontos-analysis. Pracovní větev: [audit/2026-11-privacy-tenant-controls](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls). SOURCE / READ ONLY repository: TechsioCZ/ontos.**

Parent: [umbrella #12](https://github.com/TechsioCZ/ontos-analysis/issues/12). Závazný běhový postup: [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md). Specifikace: [features/DOWN-04.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/features/DOWN-04.md). Hard dependency: **CTRL-01**. Další níže uvedené keys jsou koordinační handoffy; nezavádějí kruhové blokování.

Produktové cesty `app/...` a `docs/...` v tomto zadání patří výhradně do **TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33**. Nehledej jejich chybění v pracovním ontos-analysis jako důkaz neimplementované funkce. Při spuštění CTRL-01 znovu připne aktuální source main, analysis HEAD a autoritativní scope; odchylky vůči přípravnému SHA výslovně uvede.

Autorizován je audit a návrh konkrétních náprav uložený do ontos-analysis. Tento issue neautorizuje úpravy produktu, jeho konfigurace, dat, issues, PR, větví ani jiných GitHub objektů v ontos. Žádný produkční side effect, zasílání zpráv, udělení práv nebo změna reálného Consent. Cizí demo není přístupné; původní QA hlášení zůstává REPORTED_UNVERIFIED.

Důkazní klasifikace: **STATIC_OBSERVED** = dohledatelný zdrojový kód nebo přesně citovaný design; u designu vždy připiš DESIGN_ONLY. **HYPOTHESIS** = možná příčina dosud nepotvrzená tokem. **PROPOSED** = doporučená produktová změna k rozhodnutí. Tyto klasifikace nejsou výsledky testů. Test result je výhradně PASS / FAIL / BLOCKED / NOT_RUN; všechny níže uvedené scénáře začínají **NOT_RUN**. Existující test ve zdroji ani zelený stub není důkaz fungování jiného deploymentu.

## 1. Cíl, vstupy a aktuálně známé důkazy

Auditovat aktuálně aktivované public/guest Storefront a protected Portal/Retail/B2B hranice. Odstranit kandidáty zbytečného loginu/Guest session nebo customer binding u schváleného veřejného B2C čtení; současně zachovat přesná aktuální práva tam, kde operace pracuje s chráněným customer/Counterparty kontextem. Doložit, kdo rozhoduje každou viditelnost a permission, bez převzetí policy do BFF.

**STATIC_OBSERVED, DESIGN_ONLY + tvrzení k runtime ověření:** [Ontos #1420 — D24](https://github.com/TechsioCZ/ontos/issues/1420) v aktualizovaném PO rozhodnutí z 2026-11-23 dovoluje public B2C read přes verified Storefront Client, Current Channel a public owner visibility. Pro tuto cestu **není předpokladem Portal login, existující Guest session, Retail binding ani Counterparty grant**. Technická Guest session může existovat, ale není oprávněním a nesmí se stát falešným povinným approval.

Protected Retail/B2B operace potřebují Current Commerce Portal Principal a exact target/operation oprávnění; OAuth2 Storefront token je nenahrazuje. Každý operation row má odlišit client authority, actor/customer/Guest/workload, target, Permission a owner Business Policy. BFF edge check neruší receiving owner gate; server nesmí nahradit odvolané customer právo silnějším service principalem.

Scope nuance: novější D24 aktivuje původní owner issues [#325](https://github.com/TechsioCZ/ontos/issues/325) (binding/individual grants), [#332](https://github.com/TechsioCZ/ontos/issues/332) (Retail katalog), [#328](https://github.com/TechsioCZ/ontos/issues/328) (Counterparty delegace), [#326](https://github.com/TechsioCZ/ontos/issues/326) (B2B grantor/invite owner rozsah). To neaktivuje všechny jejich future consumers. Starší D21 PARK věty nelze použít k opětovnému zakázání nyní schváleného D24 owner scope; současně nejde o blanket aktivaci preference UI nebo nových message producers.

[Ontos #1420](https://github.com/TechsioCZ/ontos/issues/1420) uvádí částečnou implementaci a historické zjištění širokých práv z active binding na dřívějším SHA; stav na přípravném 252697d… je nutné znovu dohledat, netvrdit stále otevřený bug. Evidence navazuje na [#1427](https://github.com/TechsioCZ/ontos/issues/1427), širší D24 [#1414](https://github.com/TechsioCZ/ontos/issues/1414) a aktuální roadmap [#253](https://github.com/TechsioCZ/ontos/issues/253). Budoucí Guest Checkout v D29/D33–D34 nesmí odmítat jen absenci loginu, ale tento child ho neimplementuje. GuestClaim [Ontos #324](https://github.com/TechsioCZ/ontos/issues/324), customerHistory [Ontos #336](https://github.com/TechsioCZ/ontos/issues/336), account/Assisted Support UI [Ontos #869](https://github.com/TechsioCZ/ontos/issues/869) a FX zůstávají mimo scope, pokud novější explicitní autorita neurčí jinak.

## 2. MicroVertical ownership a integrační hranice

Každá MicroVertical vlastní své canonical facts, vlastní tenant config, policy, rozhodnutí, persistence, události a lifecycle. Následující owner matice je závazná pro audit i návrh. Sdílené UI smí skládat owner API; nesmí převzít pravomoc rozhodovat za ownera.

| Owner | Vlastní fakta, konfigurace a rozhodnutí | Veřejný kontrakt / hranice |
|---|---|---|
| Storefront identity / host | Ověřený storefront client, host/domain binding a trusted ingress context | Public client authority; klientský token neprohlašuje customer práva |
| D24/D25 BFF | Orchestrace konkrétní veřejné nebo chráněné route a minimální response composition | Předává skutečného aktéra a scope; nevlastní nový katalog oprávnění ani canonical data |
| Commerce Customer Context | Portal Principal, Retail binding, individual permission, Counterparty delegace a jejich current lifecycle | Public exact authorization/owner contract; BFF nesmí kopírovat grants |
| Catalog / Assortment / Channel owner | Canonical nabídka, channel publikovatelnost, field visibility a business relevanci | Veřejný owner read/selection pro exact Channel; public route neznamená všechny fields public |
| Content / Core Media | Publikovaný text/variant reference a autorizované bytes podle vlastních domén | Public versioned read; receiving owner kontroluje vlastní hranici |
| Privacy / Core Authz | Privacy relevance u příslušného osobního použití; Core neutrální identity/access mechanismy | Žádná blanket Privacy brána pro neosobní veřejný katalog, žádný globální BFF policy engine |

Komunikace mezi owners probíhá přes publikované verzované kontrakty a trusted operational context. Zakázané návrhy: cross-owner SQL, čtení cizích privátních tabulek či source modulů za běhu, cross-domain business transakce, kopie cizí canonical policy, univerzální centrální tenant business policy engine v Core. Core zůstává neutrální mechanismus identity, permission, audit a storage tam, kde mu současná architektura storage výslovně svěřuje. SpiceDB není autorita Privacy legal basis ani souhlas subjektu.

Dolož oddělené credentials/persistence a nezávislou deployovatelnost domén, explicitní contract version a compatibility pravidla. Výpadek ownera musí mít typovaný výsledek a definovaný retry/reconciliation režim; nesmí se změnit na implicitní povolení, převzetí cizího rozhodnutí nebo neřízené opakování účinku.

## 3. Rozhodnutí, tenant možnosti a nezměnitelné invarianty

**Schválená design baseline:** public B2C read nevyžaduje fake účet/login/Guest session, pokud jsou ověřeny skutečné client/Channel/owner visibility předpoklady. Odstranění dodatečné bariéry je návrat k tomuto contractu. Anonymní návštěvník přesto nemá oprávnění číst soukromé údaje, neveřejné ceny, cizí profil či Counterparty resources. „Public“ se vztahuje na přesný owner-approved read a fields.

**PROPOSED k ověření:** tenant spravuje Channel/publication a public visibility u jejich owners, Retail/B2B exact grants/delegace u CCC a role přes stávající authority. Default chráněné cesty je precise permission; neudělovat všechna Retail práva z pouhého active binding. Tenant nesmí změnit verified-client pravidlo na důvěru browseru nebo použít all-public/přístup-jménem-admina switch. Žádný centrální tenant config store, který kopíruje policy všech domén.

Invarianty: odvolání jednoho permission code v živé session odebere právě jeho operaci a zachová ostatní platné grants. Browser/cart ID nejsou authority. Currentness a cache invalidation se vážou k owner revision a scope, ne k nově vymyšlenému obecnému TTL. Guest technický context je požadován jen tam, kde ho konkrétní aktivovaná operace skutečně potřebuje; nelze z budoucího checkout důvodu podmínit veřejný katalog session. Source scope/activation důkaz má přednost před domněnkou „všechno guest je unsafe“.

Návrh rozlišuje: (a) technický gate, (b) platnost business stavu, (c) skutečný souhlas konkrétního člověka, (d) volitelný review proces tenanta. Přítomnost více kontrol sama neprokazuje více schvalujících osob. Ke každému zjištění uveď konkrétní aktéra, operaci, cílový resource a nejmenší nutnou změnu. Nenavrhuj plošné vypnutí Privacy ani automatický převod unavailable na allow.

## 4. Leaf tasks a ověřitelné výstupy

### DOWN-04-T01 — Sestavit route a aktivační inventář

Z read-only source vyhledat Storefront/BFF veřejné routes, protected Portal/Retail/B2B consumers, identity propagation a exact owner contracts. Ke každé route uvést implementováno/design-only/future a source permalink. Porovnat current [Ontos #1420](https://github.com/TechsioCZ/ontos/issues/1420)/#253 s historickým D21 PARK; nevytvářet nové checkout, claim, customer-history nebo support features.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### DOWN-04-T02 — Ověřit veřejný B2C tok bez fake loginu

Rozebrat verified Storefront Client, Current Channel a public owner visibility od ingress po data owner. Vyhledat zbytečnou Portal session, Guest record, Retail binding, Consent nebo manual approval podmínku. Nepovolit automaticky všechny fields; dokumentovat přesný schválený public response a výjimky relevantního ownera.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### DOWN-04-T03 — Ověřit actor propagation a receiving gate

Zmapovat OAuth2 client vs Portal Principal vs Guest vs workload pro každou operaci. Doložit, že BFF zachovává skutečného aktéra, target a trusted tenant/LE/Channel; receiving owner recheck platí i po edge allow. Vyhledat fallback na service principal, session cache a substituci customer permission klientským tokenem.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### DOWN-04-T04 — Prověřit Retail a Counterparty granularitu

Dohledat nyní aktivovaný owner scope [Ontos #325](https://github.com/TechsioCZ/ontos/issues/325)/#332/#328/#326 a skutečné individual permission codes. Ověřit historical broad-binding hypotézu na current SHA; pokud už opravena, zapsat důkaz bez duplicitní nápravy. Testovat revoke jednoho práva v platné session, grantor authority a target-specific delegation bez vytvoření nových future consumerů.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### DOWN-04-T05 — Prověřit field visibility, cache a context reuse

Doložit cache keys/invalidation pro tenant, Storefront, Channel, profile/Counterparty a permission/visibility revision. Ověřit přechod public→private, scope switch a stale response. Neodvozovat oprávnění z browser/cart ID nebo předchozího public přečtení; žádný libovolně odhadnutý TTL jako náhrada exact semantics.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### DOWN-04-T06 — Navrhnout tenant nastavení u správných ownerů

Vyjmenovat podporované public visibility/publishing knobs a CCC grants/delegace. U každé nové volby PROPOSED uvést ownera, default, invariant a scope rozhodnutí. Odstranění fake login neznamená vypnutí access; tenantův interní review má být cílený na vlastní publication/grant změnu, ne na každého návštěvníka.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### DOWN-04-T07 — Prokázat versioned contracts a owner isolation

Připravit public contract mapu a independent deployment/credentials důkaz mezi BFF, CCC, Catalog/Channel, Content/Media a Privacy. BFF nesmí držet canonical kopii policy ani číst jejich private DB; owner outage nebo incompatible version má typed fail bez vyššího service-principal fallbacku. Nesouvisející veřejný scope se neblokuje globálně bez závislosti.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### DOWN-04-T08 — Připravit aktuální E2E a přesný remediation handoff

Převést osm cases do dostupného izolovaného veřejného HTTP toku; fixture permission test označit omezením. Porovnat existující audit [Ontos #1238](https://github.com/TechsioCZ/ontos/issues/1238)/#1290/#1291/#1343 a navazující [Ontos #1427](https://github.com/TechsioCZ/ontos/issues/1427) pro duplicity. Každou nápravu určit přesným ownerem a path až po dohledání; absence runtime je NOT_RUN/upstream, ne objednávka celé future obchodní vertikály.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

## 5. Acceptance a E2E scénáře

Scénáře jsou zadáním budoucího ověření. Každý běh zapisuje case ID, source SHA, topology/contract verze, vstupy bez PII, aktéra a trusted scope, očekávaný i pozorovaný výsledek, evidence URI a result. Kombinace specifikace s fixture nesmí být vydávána za produkční E2E.

| Case | Název | Setup, akce a očekávaný invariant | Výchozí result |
|---|---|---|

| DOWN-04-C01 | Schválený public read bez Portal/Guest session | Verified Storefront Client a Current Channel požádají o owner-approved public B2C fields bez loginu/session/binding; tok je dostupný a nevytvoří fake account. | NOT_RUN |

| DOWN-04-C02 | Neověřený klient nebo skrytý target | Neplatný client, neaktuální Channel nebo owner-private target/field neprojdou public cestou; odmítnutí nezaměňovat za missing customer login. | NOT_RUN |

| DOWN-04-C03 | Storefront token nenahradí Retail/B2B právo | Platný storefront OAuth2 token bez exact Portal Principal permission neodemkne chráněný profil/Counterparty resource; žádný fallback na silnější service principal. | NOT_RUN |

| DOWN-04-C04 | Granulární revoke v platné session | Po odebrání jednoho permission code stejná session ztratí danou operaci, ale jiné platné grants zůstávají; active binding sám nevrací odebrané právo. | NOT_RUN |

| DOWN-04-C05 | Jiný profil, Counterparty, Storefront nebo Tenant | Context reuse či změna targetu zachytí scope mismatch; permission/visibility z jiného tenant/channel/profile se nepřenese a response neuniká z cache. | NOT_RUN |

| DOWN-04-C06 | Revocation, publication změna a cache race | Během requestu owner stáhne visibility nebo právo; poslední relevantní boundary uplatní current contract, stale cache se nevydá jako nové allow a replay je bezpečný. | NOT_RUN |

| DOWN-04-C07 | Guest future hranice bez scope expansion | Audit pojmenuje podmínky budoucího guest checkout, ale neaktivuje D29/D33–D34, GuestClaim, history ani support UI; veřejné read neblokuje kvůli nepřítomnému future contextu. | NOT_RUN |

| DOWN-04-C08 | Nezávislé owners a unavailable permission/visibility | Samostatné BFF/CCC/Channel deployment s public verzemi fungují bez private reads; mandatory owner outage je bezpečný typed failure, nesouvisející scope není automaticky odstaven. | NOT_RUN |

### Přesný behaviorální kontrakt pro reprezentativní cesty

```gherkin

Scenario: Veřejné čtení nepotřebuje fiktivního zákazníka
  Given Storefront Client je ověřený a Channel Current
  And owner dovoluje přesný public B2C read a jeho fields
  When návštěvník bez Portal loginu a bez Guest session požádá o tento read
  Then systém nevynucuje vytvoření účtu, binding ani další approval
  And response obsahuje pouze owner-approved veřejná data
Scenario: Silnější backend identita nenahradí ztracené customer právo
  Given Portal Principal měl přesné Retail oprávnění
  When owner toto oprávnění odvolá v dosud platné session
  Then další chráněná operace neprojde
  And BFF ji neprovede pod silnějším service principalem

```

## 6. Předání, evidence a Definition of Done

Veškeré výsledky ukládej výhradně do `TechsioCZ/ontos-analysis:ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/DOWN-04/`. Minimální balík: `findings.md` (konkrétní zásah a závažnost), `reverse-dependencies.json` (entrypoint → owner kontrakty → consumers), `owner-contracts.json` (owner, version, scope, failure a deployment hranice), `acceptance-matrix.json` (všechny case IDs a evidence), `remediation-design.md` (přesné změny navržené pro pozdější samostatně autorizovanou implementaci).

Ke každému findingu připoj evidence ID, source repo/SHA/path/symbol, design issue s datem čtení, aktuální aktivační status, skutečný nebo navrhovaný tenant knob a dopad na consumers. Evidence nesmí obsahovat raw osobní údaje, tajemství, tokeny, autentizační URL ani plné provider payloady. Absentní důkaz, neexistující implementace a unavailable dependency jsou tři rozdílné nálezy.

Current source authority: [Ontos #1420](https://github.com/TechsioCZ/ontos/issues/1420)/#1414/#253; owner activation [Ontos #325](https://github.com/TechsioCZ/ontos/issues/325)/#332/#328/#326; evidence [Ontos #1427](https://github.com/TechsioCZ/ontos/issues/1427). DOWN-03 řeší Content Current/publication, DOWN-02 bytes; Core/ARCH-01 neutral access/owner boundaries. Existující audit refs [Ontos #1238](https://github.com/TechsioCZ/ontos/issues/1238)/#1290/#1291/#1343 jen porovnat. Žádný child zde nepřidává mandatory fake login ani plošnou public výjimku a nevytváří odložené GuestClaim/customerHistory/AssistedSupport/FX.

Dokončení vyžaduje dohledání reverse dependencies v povoleném současném scope, explicitní owner mapu, scénáře pro stale/revoked evidence, retry/concurrency a izolaci. Nevyžaduje vytvořit nové future/PARK funkce. Pokud realizace čeká na dřívější owner rozhodnutí, zaznamenej přesný handoff; nevynucuj dodatečné approval gate v běžném uživatelském toku jako náhradu chybějící implementace. Žádná automatická destrukce, purge, anonymizace či mazání při expiry není tímto zadáním autorizována.

## Cross-audit scope routing — 2026-11-26 (závazné)
Tento issue je jediný vykonavatel níže uvedených převzatých požadavků z #38. Větev `audit/2026-11-privacy-tenant-controls`. Původní #38 IDs jsou traceability/coverage requirements **uvnitř existujících** DOWN-04-T02/T03/T04/T05/T06/T08; DOWN-04-C01/C03/C04/C05/C07; nejsou další runnable work items. Přiřaď každý ID k jednomu existujícímu leaf/case, rozšiř jen chybějící assertion. Jeden společný native průchod/trace pro identické assertion a fingerprint, nikoli dva testy/návrhy. Když se skutečný test nedá vykonat, zapiš NOT_RUN/BLOCKED; žádný fake PASS. #39 vlastní globální graph/cycle/technical dependency audit; #38 pouze své unikátní template/consumer delty. Přečti [cross-audit-routing.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing.json). Závazné i při samostatném issue assignmentu. Žádný product write, PARK/LATER activation ani demo gate.
- **Převzato z [#84](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/BUS-03.md) / `BUS-03-T05` (leaf)** — Check historical customer visibility TechsioCZ/ontos#336 and Guest Order Claim TechsioCZ/ontos#324 boundaries; message itself grants no access; no new grant or auto-signup.

Scope: Pouze Guest message-specific no-principal template/recipient handoff; #102 Guest/enrollment/claim context, #37 visibility/public vs account rights, #32 pre-Party eligibility, #33 recipient/retry. T04 pouze exact guest message-specific source data/recipient binding; no duplicate guest audit.. Výstup: cross-audit coverage map source_id → canonical leaf/case + evidence refs + disposition v result.json; review jen v tomto ownerovi.

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

Canonical owner v této větvi: #37. [Závazný v2 manifest](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing-v2.json). 

Převzaté přesné coverage z #39 (nikoliv samostatné úkoly; načti `rows[].routes[].requirement` z v2):
- #102: `CRT-02-C04`

V tomto owner tasku proveď jednu canonical trace/fixture/execution a návrh opravy. Původní požadavky z #39 zůstávají závaznou coverage včetně dependency path, stage/lock/receipt a negative assertions; spoj s již připravenými lokálními leaf/cases. Explicitně zaznamenej COVERED_BY nebo unikátní assertion, exact evidence/owner/conditions a exportuj edges pro #41. Nikdo nesmí založit další worker pro importované ID ani opakovat již doložené assertion. Scope #253 a security zůstávají. 
