<!-- ontos-privacy-tenant-controls:2026-11:DOWN-03 -->

**Závazné PO rozhodnutí DEC-23 — demo není closure gate:** Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.


# DOWN-03 — Content a právní texty: edit/publish bez povinného druhého člověka, přesné revize a Privacy handoff

## 0. Povinné směrování, mandát a předpoklady

**WORKING / OUTPUT repository: TechsioCZ/ontos-analysis. Pracovní větev: [audit/2026-11-privacy-tenant-controls](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls). SOURCE / READ ONLY repository: TechsioCZ/ontos.**

Parent: [umbrella #12](https://github.com/TechsioCZ/ontos-analysis/issues/12). Závazný běhový postup: [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md). Specifikace: [features/DOWN-03.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/features/DOWN-03.md). Hard dependency: **CTRL-01**. Další níže uvedené keys jsou koordinační handoffy; nezavádějí kruhové blokování.

Produktové cesty `app/...` a `docs/...` v tomto zadání patří výhradně do **TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33**. Nehledej jejich chybění v pracovním ontos-analysis jako důkaz neimplementované funkce. Při spuštění CTRL-01 znovu připne aktuální source main, analysis HEAD a autoritativní scope; odchylky vůči přípravnému SHA výslovně uvede.

Autorizován je audit a návrh konkrétních náprav uložený do ontos-analysis. Tento issue neautorizuje úpravy produktu, jeho konfigurace, dat, issues, PR, větví ani jiných GitHub objektů v ontos. Žádný produkční side effect, zasílání zpráv, udělení práv nebo změna reálného Consent. Cizí demo není přístupné; původní QA hlášení zůstává REPORTED_UNVERIFIED.

Důkazní klasifikace: **STATIC_OBSERVED** = dohledatelný zdrojový kód nebo přesně citovaný design; u designu vždy připiš DESIGN_ONLY. **HYPOTHESIS** = možná příčina dosud nepotvrzená tokem. **PROPOSED** = doporučená produktová změna k rozhodnutí. Tyto klasifikace nejsou výsledky testů. Test result je výhradně PASS / FAIL / BLOCKED / NOT_RUN; všechny níže uvedené scénáře začínají **NOT_RUN**. Existující test ve zdroji ani zelený stub není důkaz fungování jiného deploymentu.

## 1. Cíl, vstupy a aktuálně známé důkazy

Auditovat reverse dependencies Content authoring/publishing a použití textů v Privacy Notice či dalších aktivovaných consumers. Ověřit, zda implementace nevnucuje druhého schvalovatele, nerozbíjí Current obsah při obyčejném draftu a nepovažuje publikaci za právní schválení nebo subjektův Consent. Návrh má zachovat přesný version/language/scope contract a vlastnictví rozhodnutí u správné microvertical.

**STATIC_OBSERVED, DESIGN_ONLY:** [Ontos #1451 — D23/A2](https://github.com/TechsioCZ/ontos/issues/1451), při přípravě open a aktualizované 2026-11-23, obsahuje potvrzené PO2A rozhodnutí: práva editovat a publikovat jsou samostatná, **stejná osoba může mít obě a publikovat vlastní práci**. Povinný druhý člověk není baseline požadavek. Tenant odpovídá za věcnou/právní správnost textu; systém ověřuje proces, oprávnění a exact revision, neposkytuje právní certifikaci.

Kontrakt rozlišuje rozpracovaný obsah, explicitní publish přesné revize/varianty a withdrawal. Nejvýše jeden Current pro daný content/language/scope; uložení nového draftu neruší dosavadní platný Current. Varianty jsou samostatné. Withdrawal sám neobnovuje starší verzi ani jiný jazyk. Stale concurrent edit nesmí nepozorovaně přepsat novější stav; repeated publish intent je idempotentní a nejistý outcome není automaticky úspěch.

Handoff [#1450](https://github.com/TechsioCZ/ontos/issues/1450) řeší výběr obsahu; [#1448](https://github.com/TechsioCZ/ontos/issues/1448) širší D23; [#1461](https://github.com/TechsioCZ/ontos/issues/1461) a [#1462](https://github.com/TechsioCZ/ontos/issues/1462) ověřování/evidence dle aktuálního scope. [Privacy #528](https://github.com/TechsioCZ/ontos/issues/528), [#529](https://github.com/TechsioCZ/ontos/issues/529), [#530](https://github.com/TechsioCZ/ontos/issues/530) ponechávají Notice version/provision u Privacy. Publikovaný Content není provision, acknowledgement, právní acceptance ani Consent.

Konkrétní runtime cesty teprve dohledat v source Ontos při auditu; design issue, GOLD či open/closed state není důkaz implementation/E2E. **HYPOTHESIS:** povinné four-eyes či duplicate publish approval mohou vzniknout v UI/role composition, nikoli v schváleném contractu. Tento child neobjednává scheduler, obecný approval workflow, právní audit, kompletní Terms/account/Checkout implementaci ani jiné future/PARK consumers.

## 2. MicroVertical ownership a integrační hranice

Každá MicroVertical vlastní své canonical facts, vlastní tenant config, policy, rozhodnutí, persistence, události a lifecycle. Následující owner matice je závazná pro audit i návrh. Sdílené UI smí skládat owner API; nesmí převzít pravomoc rozhodovat za ownera.

| Owner | Vlastní fakta, konfigurace a rozhodnutí | Veřejný kontrakt / hranice |
|---|---|---|
| Content | Canonical text, revision/language/scope, draft/Current/withdraw lifecycle a vlastní publish decision | Veřejné verzované authoring/publish/read contracts; exact immutable reference pro consumers |
| Tenant Content role / Core Authz | Tenant role přiřazení podle owner permission katalogu; technická identity/access evidence | Edit a publish práva lze spojit u jedné osoby; Core nedělá redakční či právní policy |
| Privacy | Notice relevance/materiality, provision, acknowledgement, Consent a jeho lifecycle | Exact Content revision jako input; samostatný public Privacy rozhodovací kontrakt |
| Commerce / Terms owner | Význam Terms pro konkrétní vlastní business tok a případná acceptance evidence v aktivovaném scope | Consumer contract; Content nepřebírá Commerce pravidla ani account/checkout scope |
| Core Media | Bytes/reference příloh či publikovaných assetů dle současného V1 storage modelu | Public protected Media contract; Content není druhý storage master/ACL |
| Storefront / Channel owner | Přípustnost veřejného zobrazení a výběr varianty pro skutečný Channel/use | Versioned reference/read; publicace nedává všem channels automatické právo na obsah |

Komunikace mezi owners probíhá přes publikované verzované kontrakty a trusted operational context. Zakázané návrhy: cross-owner SQL, čtení cizích privátních tabulek či source modulů za běhu, cross-domain business transakce, kopie cizí canonical policy, univerzální centrální tenant business policy engine v Core. Core zůstává neutrální mechanismus identity, permission, audit a storage tam, kde mu současná architektura storage výslovně svěřuje. SpiceDB není autorita Privacy legal basis ani souhlas subjektu.

Dolož oddělené credentials/persistence a nezávislou deployovatelnost domén, explicitní contract version a compatibility pravidla. Výpadek ownera musí mít typovaný výsledek a definovaný retry/reconciliation režim; nesmí se změnit na implicitní povolení, převzetí cizího rozhodnutí nebo neřízené opakování účinku.

## 3. Rozhodnutí, tenant možnosti a nezměnitelné invarianty

**Schválená design baseline, nikoli nová tenant volba:** autor s oběma platnými právy smí explicitně publikovat vlastní přesnou verzi. Oddělená permission neimplikuje různé lidi. Běžné save draft, preview a oprávněný publish nesmějí uměle čekat na managera jen kvůli názvu právního textu. Bez skutečného owner požadavku se nepřidává právní certifikace systému.

**PROPOSED k ověření:** tenant může spravovat vlastní edit/publish role, relevantní varianty a interní redakční postup. Pokud by chtěl zvláštní second-person review konkrétního typu, je to samostatná explicitní product-policy změna k rozhodnutí v rámci současného scope; tento audit nesmí kvůli tomu dodat obecný workflow engine ani nové schvalovací UI. Přednost mají existující permission/role mechanismy a proces tenanta.

Invarianty: draft nepřepíše Current; publish je konkrétní vědomý owner action, ne automatický následek editace. Material relevance Notice posuzuje Privacy, nikoli Content editorův boolean. Editorial změna není automaticky nová povinná Consent kampaň; nový účel se nepřenese do starých grantů. Exact consumer reference zůstává historicky rozlišitelná. Žádné automatické mazání historie po withdrawal nebo rollback na jinou revizi/jazyk. Případná consumer outage nepřepisuje již committed Content publication a nevyvolává shared transakci Content+Privacy+Commerce.

Návrh rozlišuje: (a) technický gate, (b) platnost business stavu, (c) skutečný souhlas konkrétního člověka, (d) volitelný review proces tenanta. Přítomnost více kontrol sama neprokazuje více schvalujících osob. Ke každému zjištění uveď konkrétní aktéra, operaci, cílový resource a nejmenší nutnou změnu. Nenavrhuj plošné vypnutí Privacy ani automatický převod unavailable na allow.

## 4. Leaf tasks a ověřitelné výstupy

### DOWN-03-T01 — Doložit Content runtime a aktivační rozsah

V read-only source dohledat skutečné Content Actions/Reads, authoring UI, revision storage, public exports a consumers. U každého nálezu uvést SHA/path/symbol a current roadmap activation. Rozlišit implementation, design-only a harness placeholder; absence app v analysis cwd je irelevantní. Nepřidávat future Terms či legal workflow pro dosažení úplnosti.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### DOWN-03-T02 — Zmapovat edit a publish authorization

Trasovat actor identity, tenant/LE, exact content scope a edit/publish permissions od UI po receiving owner gate. Ověřit confirmed same-person baseline [Ontos #1451](https://github.com/TechsioCZ/ontos/issues/1451) a hledat navíc vynucenou creator≠publisher podmínku či duplicate approval. Pokud existuje, doložit její původ/autoritu; neodstraňovat bez důkazu legitimní explicitní tenant policy nebo jiný platný scope.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### DOWN-03-T03 — Prověřit draft, Current a variant scope

Rozložit save/preview/publish/withdraw state transitions a invariants nejvýše jednoho Current. Doložit, že nový draft nezruší platnou publicaci, druhý jazyk nebo jiný Channel scope nepřebírá stav jiné varianty a withdrawal neudělá fallback na starý obsah. Návrh opravy musí být lokální Content owner change s jasným consumer contractem.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### DOWN-03-T04 — Oddělit Notice, Terms a Consent handoffy

Dohledat všechny public references Content→Privacy/Commerce. Ověřit, že publish event sám nepřipisuje Notice provision, acknowledgement, acceptance ani Consent. U aktivovaného consumeru určit source authoritu relevance/materiality, exact version a audit chain. Chybějící consumer flow označit jako upstream/design-only, nevyrobit za něj direct DB write z Content.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### DOWN-03-T05 — Vymezit tenant review bez nové právní authority

Sepsat existující role/config a minimální PROPOSED změnu. Běžný same-person publish je už schválený contract; optional second-person redakční review vyžaduje zvláštní product rozhodnutí, není default. Tenant zůstává odpovědný za text, systém nedává právní stamp. Nepřidávat obecný scheduler, legal audit nebo central tenant engine.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### DOWN-03-T06 — Ověřit concurrency, retry a withdrawal

Prověřit stale edits, souběžné publish intentions, idempotency, timeout po možném commitu a recipient visibility. Při nejistotě reconciliovat přes owner read/evidence, nevydávat automatic success ani slepě opakovat nový intent. Revoked publisher nesmí uspět s dřívější cached permission; historické přesné reference se nemění.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### DOWN-03-T07 — Prokázat nezávislé owners a public compatibility

Popsat public versioned Content/Privacy/Media/Channel interfaces, samostatné credentials/persistence a možnosti deployovat kompatibilní owner nezávisle. Zakázat private table reads a shared publication/consent business transaction. Outage downstream consumeru má typovaný stav; už committed text nezmizí ani se nepřenese cizí policy do Core.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

### DOWN-03-T08 — Připravit E2E a minimální remediation

Každý case navázat na skutečný source entrypoint a actor/use scope. Ověřit v povoleném izolovaném prostředí s neprodukčními texty, nebo pravdivě NOT_RUN. Výsledkem je konkrétní návrh změny redundantního gate, version handling či wiring; žádná skutečná publikace právního textu a žádná activation future consumeru.

**Výstup:** dohledatelný finding s klasifikací, source permalinkem/symbolem a relevantními case IDs; jasně označený owner a doporučená disposition KEEP / SIMPLIFY / CONFIGURE / WIRE / DEFER. Úkol je hotov až po pokrytí pozitivní i zamítací větve svého rozsahu; neověřitelný runtime označ BLOCKED nebo NOT_RUN.

## 5. Acceptance a E2E scénáře

Scénáře jsou zadáním budoucího ověření. Každý běh zapisuje case ID, source SHA, topology/contract verze, vstupy bez PII, aktéra a trusted scope, očekávaný i pozorovaný výsledek, evidence URI a result. Kombinace specifikace s fixture nesmí být vydávána za produkční E2E.

| Case | Název | Setup, akce a očekávaný invariant | Výchozí result |
|---|---|---|

| DOWN-03-C01 | Stejná osoba smí editovat a publikovat | Actor s aktuálním edit i publish právem vytvoří draft a explicitně zveřejní svou přesnou revizi; není vyžadován druhý člověk ani právní certifikace. | NOT_RUN |

| DOWN-03-C02 | Edit-only a revoked publish actor | Editor bez publish práva může dovoleně upravit draft, ale nepublikuje; revocation před publish boundary je respektována, cached allow nepomůže. | NOT_RUN |

| DOWN-03-C03 | Draft a varianty neovlivní jiné Current | Uložení draftu zachová předchozí Current; změna jazyka/scope nemění další variantu. Publikace má jednoznačnou exact target revizi. | NOT_RUN |

| DOWN-03-C04 | Notice/Terms publication není Consent | Nově Current text sám nevytvoří provision, acknowledgement, acceptance či grant; příslušný consumer musí mít vlastní doložený public flow. | NOT_RUN |

| DOWN-03-C05 | Editorial a material změna | Editorial změna se automaticky nevydává za nový účel/Consent requirement; relevantní material změnu posoudí správný owner a staré granty se svévolně nerozšíří. | NOT_RUN |

| DOWN-03-C06 | Stale edit, souběžná publikace a retry | Stará editace neoverwrite novější revision; concurrent publish zachová nejvýše jeden Current; opakovaný intent po reconciliation nevytvoří duplicitní publikaci. | NOT_RUN |

| DOWN-03-C07 | Withdrawal a historické reference | Withdraw přesné varianty nepřepne automaticky na starší revision/jiný jazyk a nemaže historii; consumers odlišují Current výběr od historické reference. | NOT_RUN |

| DOWN-03-C08 | Public contracts, deployment a owner outage | Content a Privacy/Media/Channel fungují s oddělenými credentials; unavailable consumer nezpůsobí private query, shared rollback nebo vymyšlené legal allow. | NOT_RUN |

### Přesný behaviorální kontrakt pro reprezentativní cesty

```gherkin

Scenario: Autor s oběma právy publikuje vlastní práci
  Given actor má Current edit i publish permission pro přesný content scope
  When uloží draft a explicitně publikuje jeho revizi
  Then Content dovolí same-person publish podle schváleného kontraktu
  And nevynucuje druhého člověka nebo právní certifikaci
Scenario: Zveřejněná Notice není rozhodnutí subjektu
  Given Content publikoval přesnou jazykovou revizi Notice
  When žádný Privacy provision nebo Consent flow neproběhl
  Then samotná publikace nezaloží provision, acknowledgement ani Consent

```

## 6. Předání, evidence a Definition of Done

Veškeré výsledky ukládej výhradně do `TechsioCZ/ontos-analysis:ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/DOWN-03/`. Minimální balík: `findings.md` (konkrétní zásah a závažnost), `reverse-dependencies.json` (entrypoint → owner kontrakty → consumers), `owner-contracts.json` (owner, version, scope, failure a deployment hranice), `acceptance-matrix.json` (všechny case IDs a evidence), `remediation-design.md` (přesné změny navržené pro pozdější samostatně autorizovanou implementaci).

Ke každému findingu připoj evidence ID, source repo/SHA/path/symbol, design issue s datem čtení, aktuální aktivační status, skutečný nebo navrhovaný tenant knob a dopad na consumers. Evidence nesmí obsahovat raw osobní údaje, tajemství, tokeny, autentizační URL ani plné provider payloady. Absentní důkaz, neexistující implementace a unavailable dependency jsou tři rozdílné nálezy.

Primární [Ontos #1451](https://github.com/TechsioCZ/ontos/issues/1451), výběr [Ontos #1450](https://github.com/TechsioCZ/ontos/issues/1450), root [Ontos #1448](https://github.com/TechsioCZ/ontos/issues/1448) a evidence [Ontos #1461](https://github.com/TechsioCZ/ontos/issues/1461)/#1462 ověřit podle aktuálního scope. PRIV-02/PRIV-03 řeší purpose/materiality/Consent relevance, DOWN-02 protected Media a DOWN-04 veřejné zobrazení. Chybějící konkrétní runtime doložit a odložit navazující future feature; audit nevytváří scheduling, account/Checkout ani centrální právní workflow.

Dokončení vyžaduje dohledání reverse dependencies v povoleném současném scope, explicitní owner mapu, scénáře pro stale/revoked evidence, retry/concurrency a izolaci. Nevyžaduje vytvořit nové future/PARK funkce. Pokud realizace čeká na dřívější owner rozhodnutí, zaznamenej přesný handoff; nevynucuj dodatečné approval gate v běžném uživatelském toku jako náhradu chybějící implementace. Žádná automatická destrukce, purge, anonymizace či mazání při expiry není tímto zadáním autorizována.

## Cross-audit scope routing — 2026-11-26 (závazné)
Tento issue je jediný vykonavatel níže uvedených převzatých požadavků z #38. Větev `audit/2026-11-privacy-tenant-controls`. Původní #38 IDs jsou traceability/coverage requirements **uvnitř existujících** DOWN-03-T01/T02/T03/T04/T05/T06/T07/T08; DOWN-03-C01/C02/C03/C04/C06/C07; nejsou další runnable work items. Přiřaď každý ID k jednomu existujícímu leaf/case, rozšiř jen chybějící assertion. Jeden společný native průchod/trace pro identické assertion a fingerprint, nikoli dva testy/návrhy. Když se skutečný test nedá vykonat, zapiš NOT_RUN/BLOCKED; žádný fake PASS. #39 vlastní globální graph/cycle/technical dependency audit; #38 pouze své unikátní template/consumer delty. Přečti [cross-audit-routing.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing.json). Závazné i při samostatném issue assignmentu. Žádný product write, PARK/LATER activation ani demo gate.
- **Převzato z [#80](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CNT-01.md) / `CNT-01-T01` (leaf)** — Trace D23 model/Actions/Reads vs actual main owner presence; D28 CMS separate UI consumer, no requirement for full CMS to close D23.
- **Převzato z [#80](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CNT-01.md) / `CNT-01-T02` (leaf)** — Inventory draft/revision author, publication actor, selection actor, default content provenance and permissions; avoid mandatory human attribution for unchanged delivered artifact.
- **Převzato z [#80](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CNT-01.md) / `CNT-01-T03` (leaf)** — Respect explicit PO variant selection one or none, no implicit fallback; distinguish proposed default adoption from existing NO_SELECTION policy; HITL for change.
- **Převzato z [#80](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CNT-01.md) / `CNT-01-T04` (leaf)** — Analyze first tenant and existing tenant upgrade, source of service/legal text, one authorized actor may edit/publish; no mandatory second approver, no invented legal acceptance.
- **Převzato z [#80](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CNT-01.md) / `CNT-01-T05` (leaf)** — Propose only scoped owner-local bootstrap/adoption alternatives, audit/CAS/idempotence/recovery, preserve published history; legal notice acceptance remains owner contract; no destructive deletion.
- **Převzato z [#80](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CNT-01.md) / `CNT-01-T06` (leaf)** — Design cases no CMS UI, author provenance, edit vs publish, concurrent selection, preview revoke, no cross-tenant publication.
- **Převzato z [#80](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CNT-01.md) / `CNT-01-E01` (case)** — CNT-01-E01 Given Delivered draft adoption When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then provenance retained; does not auto-publish or establish legal acceptance.
- **Převzato z [#80](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CNT-01.md) / `CNT-01-E02` (case)** — CNT-01-E02 Given Authorized editor+publisher When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then publish exact revision without second person.
- **Převzato z [#80](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CNT-01.md) / `CNT-01-E03` (case)** — CNT-01-E03 Given Tenant explicitly selects none When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then NO_SELECTION, not invisible fallback.
- **Převzato z [#80](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/CNT-01.md) / `CNT-01-E04` (case)** — CNT-01-E04 Given Concurrent select/unselect When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then typed conflict; T2 unaffected.

Scope: Content delivered text, revision provenance, edit/publish, variant selection NO_SELECTION a D23 vs D28 boundary #36. #81 retains independent projection initialization/rebuild only. Notice/Consent ownership #29.. Výstup: cross-audit coverage map source_id → canonical leaf/case + evidence refs + disposition v result.json; review jen v tomto ownerovi.