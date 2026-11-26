<!-- ontos-privacy-tenant-controls:2026-11:DOWN-01 -->

**Závazné PO rozhodnutí DEC-23 — demo není closure gate:** Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.

# DOWN-01 — Communications: send, recipient, Privacy, retry/resend a historie bez nadbytečných approvals

Parent: [umbrella #12](https://github.com/TechsioCZ/ontos-analysis/issues/12). Závazný [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md). Specifikace: [features/DOWN-01.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/features/DOWN-01.md).

## Povinné směrování repozitářů a mandát

- **Pracovní/výstupní repo:** `TechsioCZ/ontos-analysis`, větev `audit/2026-11-privacy-tenant-controls`. Cwd i veškeré nové analytické výstupy patří sem.
- **Zdroj produktového kódu a kontraktů:** `TechsioCZ/ontos` na SHA `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Novější HEAD a rozdíly zachytit odděleně. Produktové cesty číst přes pinned odkazy nebo oddělený read-only source checkout. **Chybějící `app/` v pracovním repozitáři analýzy není chybějící implementace produktu.**
- Prime-agent **nesmí zapisovat do Ontos, jeho kódu, konfigurace, issues, PR, labels ani branches**. Tato práce je analýza reverzních závislostí a návrh nápravy, nikoli autorizace implementace, aktivace nebo deploymentu.
- Jediná tvrdá závislost: `CTRL-01` pro baseline a přístupové hranice. Ostatní children jsou konkrétní handoffy. Nečíst přiložené projektové instrukční soubory bez explicitního pokynu.

Uživatelovo demo je v nepřístupném jiném repozitáři. Nelze tvrdit, že jeho incident byl reprodukován. Níže uvedené Ontos issues jsou autority pro **požadovaný design a jeho scope**, nikoli automatický důkaz existujícího runtime, skutečného provider průchodu nebo hotového E2E. Při auditu zaznamenat aktuální body/komentář, stav a aktivační rozhodnutí; samotné GOLD, open/closed či label není implementační důkaz. **Nevytvářet future/PARK/LATER funkce ani nový centrální policy engine pro splnění tohoto analytického issue.**

## Důkazní a běhový status

Doložený zdrojový kód nebo přesně citovaný design označuj STATIC_OBSERVED; design navíc DESIGN_ONLY a nikoli runtime evidence. Nepotvrzenou příčinu označuj HYPOTHESIS. Nové tenant možnosti jsou PROPOSED k rozhodnutí, nikoli dodaná implementace nebo aktivace future/PARK scope. Test result je samostatně PASS / FAIL / BLOCKED / NOT_RUN. **Všechny níže uvedené cases mají při vytvoření issue NOT_RUN**; pozitivní unit test nebo fixture nenahrazuje veřejný owner E2E. Cizí demo je REPORTED_UNVERIFIED.

## 1. Zdrojový kontrakt, problém a hranice důkazů

Primární design autority jsou [#1396](https://github.com/TechsioCZ/ontos/issues/1396), [#1403](https://github.com/TechsioCZ/ontos/issues/1403) a [#1409](https://github.com/TechsioCZ/ontos/issues/1409); při přípravě draftu jsou open a výslovně označují GOLD jako business kontrakt, nikoli hotový runtime. [Ontos #1396](https://github.com/TechsioCZ/ontos/issues/1396) rozlišuje Privacy `ALLOWED`, `NOT_ALLOWED` a `INDETERMINATE`, původního recipienta, source validity, provider/kanálové omezení a nezávislé vyhodnocení 0..N zpráv. Marketingový opt-out nemá blokovat nesouvisející legitimní transakční purpose, ale označení „transactional/security“ nedává výjimku z relevantní Privacy.

[Ontos #1403](https://github.com/TechsioCZ/ontos/issues/1403) již dovoluje automatický Technical Retry původního intentu při doloženém nepřijetí a schváleném recovery pravidle. Nevyžaduje nové lidské schválení každého bezpečného pokusu. Neznámý provider effect vyžaduje reconciliation, ne slepý resend. Explicit Resend je naopak nový source-owner-approved request/occurrence a nový korelovaný intent, pouze pro schválený message type. Původní recipient, jazyk a template revision se při technickém retry nepřepíšou na dnešní hodnoty.

[Ontos #1409](https://github.com/TechsioCZ/ontos/issues/1409) standardně dovoluje bezpečná metadata historie, nikoli automatický dlouhodobý archiv plných personalizovaných těl. Čtení historie není oprávnění znovu odeslat, otevřít Order nebo vydat dokument. Odkaz/příloha mají vlastní source/document owner podmínky; nesmí vzniknout automatické destruktivní čištění. Přístup DSR ke skutečně uchovávaným údajům má samostatný Privacy kontrakt.

Audit hledá především zbytečné opakované lidské approve, blanket marketing blocker a skrytý alias „missing provider = Privacy denied“. Neoznačuje všechny uvedené kontroly za implementované ani nadbytečné. Starší D21 body obsahují historické PARK odkazy na některé Commerce owner issues, zatímco novější [Ontos #1420](https://github.com/TechsioCZ/ontos/issues/1420) některé aktivuje pro D24. Rozsah sladit s aktuální [Ontos #253](https://github.com/TechsioCZ/ontos/issues/253); aktivace owner kontraktu pro D24 sama neaktivuje D21 future message producer, invitation flow, customer UI nebo preference centrum.

## 2. Microvertical ownership a veřejné kontrakty

| Owner | Vlastní fakta/config/rozhodnutí | Veřejný handoff |
|---|---|---|
| Source microvertical | Business důvod, skutečnou source occurrence, případný token/proof a jeho lifecycle | Versioned request a source validity; rozhodnutí o povoleném novém resend |
| Communications | Catalog/type policy, intent, přípustnost konkrétní zprávy, recovery decision a bezpečnou historii | Public request/result/history; neprovádí cizí business mutation |
| Privacy | Purpose/basis/Consent/objection/restriction a exact eligibility | Veřejný Current výsledek a evidence/currentness kontrakt |
| Recipient/Auth/Commerce owner | Identitu, endpoint a konkrétní oprávnění nebo security proof | Veřejná scoped authority; Communications nevydává nový token |
| Messaging Adapter / transport owner | Provider submission a skutečný outcome/reconciliation | Versioned transport result; provider acceptance není delivery |
| Core | Obecné Permission, Action/Read, outbox/workers, audit | Bez message-type nebo Privacy business policy enginu |

Zákaz cross-private čtení/zápisů, přímého přístupu Communications do Consent/Order/Party tabulek a sdílených business transakcí. Nevytvářet druhý consent store, recipient resolver, token issuer, e-mail framework nebo queue. Doložit veřejné verzované kontrakty, lokální transakce a nezávislé nasazení ownerů. Provider outage nesmí změnit business význam source faktu; Privacy outage nesmí vyvolat lokální allow fallback. Dříve committed owner fakta zůstávají pravdivá při partial failure.

## 3. Tenant options — PROPOSED, nikoli tichá změna schváleného scope

**PROPOSED k ověření:** tenantové řízení interního review vybraného message type nebo role oprávněné k explicit resend, pouze uvnitř skutečně schváleného katalogu a owner oprávnění. Běžná validní transakční zpráva ani bezpečný Technical Retry nemají vyžadovat ruční approval jen proto, že překročí několik modulů.

[Ontos #1396](https://github.com/TechsioCZ/ontos/issues/1396) a [Ontos #1403](https://github.com/TechsioCZ/ontos/issues/1403) však v první etapě výslovně vylučují user preference CRUD a odkládají tenant optional switches. Tento audit je nezavádí. Případnou novou volbu popsat jako oddělený návrh s dopadem do existujícího scope, bez UI/storage implementace nebo automatické aktivace. Tenant nikdy nesmí přepnout relevantní Privacy blocker, source validity, správného recipienta nebo uncertain-provider ochranu na „ignorovat“. Žádné odhadnuté retry počty, intervaly či neomezená smyčka.

## 4. Konkrétní leaf tasks

1. **DOWN-01-T01 — Inventarizovat skutečně aktivní producenty a runtime.** Ze zdrojového Ontos zjistit, které typy, Actions/Reads, public clients a transport adapters skutečně existují. Rozlišit implementováno, deklarováno a pouze design issue. Zaznamenat exact paths až po nalezení; absence Communications adresáře v analysis cwd nic nedokazuje. Aktivační matici porovnat s aktuální [Ontos #253](https://github.com/TechsioCZ/ontos/issues/253) a novějšími owner rozhodnutími.

2. **DOWN-01-T02 — Zmapovat source-to-send gate chain.** Pro každý existující typ dohledat source request, actor/workload, katalog, původní recipient/endpoint, Purpose/scope, Privacy request a poslední zastavitelnou boundary. U každého gate uvést skutečný důvod, business ownera a zda jde o lidské schválení, Permission nebo automatickou kontrolu.

3. **DOWN-01-T03 — Ověřit relevance a partial recipient výsledky.** Zkontrolovat nesouvisející marketingový withdrawal proti samostatnému transakčnímu účelu, relevantní restrictions a rozlišení NOT_ALLOWED/INDETERMINATE. Ověřit 0..N nezávislé recipients a konkrétní explicitní atomic-group výjimky; nevymyslet globální all-or-none.

4. **DOWN-01-T04 — Oddělit Technical Retry, Reconciliation a Explicit Resend.** Doložit provider proof of non-acceptance, původní intent a pinned obsah při retry; neznámý effect řešit skutečným reconciliation kontraktem. Explicit resend musí mít nový source request a korelovanou identitu. Ověřit, že read-history grant ani outbox redrive nevytvoří nové business oprávnění.

5. **DOWN-01-T05 — Prověřit bezpečnou historii a dokumentové handoffy.** Inventarizovat metadata fields, scope/field gates, preview versus skutečné odeslané znění, absence secrets/full-body defaultu a document/link/attachment reference. Čtení historie neobchází Core Media ani source document ownera; přílohy předat DOWN-02.

6. **DOWN-01-T06 — Navrhnout minimální tenant policy delta.** U každé nadbytečné friction doporučit odstranění duplicitního approval nebo cílenou review volbu u Communications/source ownera. Explicitně označit návrhy mimo první etapu jako PROPOSED/out-of-scope, bez aktivace user preferences, marketingu či nových producentů.

7. **DOWN-01-T07 — Doložit verzované owner kontrakty a izolaci.** Zmapovat public API/contract version, lokální persistence a currentness při oddělených runtime/DB identitách. Odmítnout private imports/queries a centrální message/Privacy policy v Core. Navrhnout independent deploy, revoked authority a owner/provider outage scénáře s pravdivým failure mappingem.

8. **DOWN-01-T08 — Připravit E2E evidence a bounded remediation.** Pokrytí všech osmi cases provázat se skutečnými producer/consumer paths a případnými design-only mezerami. Testovat pouze v povoleném izolovaném prostředí bez reálných zákaznických recipientů. Žádná fixture neprokazuje produkční doručení; neimplementované flows označit NOT_RUN a navrhnout nejmenší nápravu.

## 5. Acceptance cases

| Case ID | Scénář | Požadovaný výsledek a důkaz | Výchozí result |
|---|---|---|---|
| **DOWN-01-C01** | Validní transakční účel bez blanket marketing approval | Při samostatně platném purpose projde příprava/předání přes skutečné owner gates bez nového ručního schválení; nesouvisející newsletter refusal se nepřenese, relevantní blocker se respektuje. | NOT_RUN |
| **DOWN-01-C02** | Privacy zákaz versus neurčitost a source/recipient stop | Žádný nový send při mandatory NOT_ALLOWED/INDETERMINATE; každý důvod zůstane rozlišitelný od provider failure a bez fabricated souhlasu. | NOT_RUN |
| **DOWN-01-C03** | Více původních recipients a změna kontaktu | Nezávislé povolené zprávy mají správný partial výsledek; jeden zakázaný recipient neblokuje ostatní bez explicitní atomic policy. Retry nepřesměruje původní endpoint na dnešní kontakt. | NOT_RUN |
| **DOWN-01-C04** | Bezpečný Technical Retry | Doložená neakceptace a platné gates dovolí nový attempt původního intentu bez dalšího lidského approval; identita, recipient, jazyk a template revision zůstávají. | NOT_RUN |
| **DOWN-01-C05** | Nejistý provider effect a vědomý resend | Timeout nevede k blind duplicate. Po reconciliation se použije správná cesta; explicit resend vyžaduje oprávněný nový source request, ne samotné čtení historie. | NOT_RUN |
| **DOWN-01-C06** | History a dokumenty mají oddělený scope | Oprávněný read vrátí jen safe metadata, nikoli raw token/full body či cizí dokument. Nepřítomné document právo nevede k neautorizované příloze ani k přepisu source history. | NOT_RUN |
| **DOWN-01-C07** | Policy změna před irreversible boundary a concurrency | Queued send po relevantní revoke neprojde; již prokázaný handoff se fiktivně neruší. Concurrent retry/resend nevytvoří nechtěný druhý externí effect. | NOT_RUN |
| **DOWN-01-C08** | Nezávislí owners, version compatibility a outage | Public verzované contracts fungují bez private DB přístupů a sdílené business transakce; nepovinný výpadek neodstaví nesouvisející typ a povinný nevyvolá local allow. | NOT_RUN |

## 6. BDD rozvedení klíčových hranic

```gherkin
Feature: Přiměřené gates transakční komunikace
  Scenario: Technický retry není nové business schválení
    Given provider prokazatelně nepřijal původní attempt
    And schválený recovery kontrakt i všechny Current podmínky dovolují pokračovat
    When worker provede Technical Retry
    Then vznikne další attempt téhož intentu s původním recipientem a obsahem
    And nečeká se na nové lidské schválení pouze kvůli retry

  Scenario: Historie není univerzální resend oprávnění
    Given actor smí číst metadata zprávy
    But source owner nepovolil nový resend request
    When actor požádá o další kopii
    Then nový send nevznikne
    And původní historie zůstane zachována
```

## 7. Výstupy, handoffy a dokončení

Nejdříve doložit současný source stav. Primární reverse-dependency evidence vede do [Ontos #1396](https://github.com/TechsioCZ/ontos/issues/1396)/#1403/#1409; širší acceptance má vlastní [Ontos #1411](https://github.com/TechsioCZ/ontos/issues/1411) a provider krok 22. PRIV-02 předává purpose/basis relevance, PRIV-03 withdrawal/currentness význam, PRIV-06 authority availability; DOWN-02 dokumentové předání; Core/diagnostic child skutečný access verdict a bezpečné chyby. Žádný handoff není oprávněním rozšířit Launch scope. Výstup obsahuje matici skutečných lidských approval proti automatickým owner kontrolám a návrh konkrétního odstranění redundance, nikoli seznam všech gateů označených za chybu.

Povinný výstupní adresář: `TechsioCZ/ontos-analysis:ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/DOWN-01/`. `<run_id>` dosadí CTRL-01; nevytvářet svévolně druhý paralelní run. Uložit `findings.md`, `reverse-dependencies.json`, `owner-contracts.json`, `acceptance-matrix.json` a `remediation-design.md`, případně jejich jasně oddělený ekvivalent podle root manifestu. Evidence uvádí repo/SHA nebo přesný issue/comment, nalezenou cestu a symbol, actor/scope, skutečný výsledek a vedlejší účinek. Secrets a osobní payloady do analytického repozitáře nepatří.

Pokrytí: 8 leaf tasks a 8 acceptance cases se stabilními ID v tomto body i manifestu. Každý case má `PASS`, `FAIL`, `NOT_RUN` nebo `BLOCKED` a konkrétní důvod. Rozlišit ověřenou implementaci, nalezený nedodělek, design-only kontrakt a hypotézu. Pokud runtime dosud neexistuje nebo chybí povolené izolované testovací prostředí, dodat budoucí acceptance návrh a pravdivé `NOT_RUN`; nevytvořit kvůli testu novou feature, private fallback, skutečnou zprávu zákazníkovi ani destruktivní zásah.

Za dokončení se považuje cílená source mapa, posouzení redundantních gates, minimální návrh tenant konfigurace u správného ownera, preservation invariants a prokazatelná coverage všech task/case ID. Analytický závěr neznamená implementaci nebo E2E hotovo v Ontos. Žádné další tvrdé dependencies mimo `CTRL-01`; konkrétní integrační test může mít vlastní dohledatelný upstream předpoklad.


## Cross-audit scope routing — 2026-11-26 (závazné)
Tento issue je jediný vykonavatel níže uvedených převzatých požadavků z #38. Větev `audit/2026-11-privacy-tenant-controls`. Původní #38 IDs jsou traceability/coverage requirements **uvnitř existujících** DOWN-01-T01/T02/T03/T04/T05/T06/T07/T08; DOWN-01-C01–C08; nejsou další runnable work items. Přiřaď každý ID k jednomu existujícímu leaf/case, rozšiř jen chybějící assertion. Jeden společný native průchod/trace pro identické assertion a fingerprint, nikoli dva testy/návrhy. Když se skutečný test nedá vykonat, zapiš NOT_RUN/BLOCKED; žádný fake PASS. #39 vlastní globální graph/cycle/technical dependency audit; #38 pouze své unikátní template/consumer delty. Přečti [cross-audit-routing.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing.json). Závazné i při samostatném issue assignmentu. Žádný product write, PARK/LATER activation ani demo gate.
- **Převzato z [#50](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/ARCH-01.md) / `ARCH-01-T03` (leaf)** — Prověřit source→Communications→Privacy→transport a callback/recovery: kdo smí vydat request, kdo rozhodne obsah, kdo vydá token, kdo fakticky odešle; žádná cross-owner transakce.
- **Převzato z [#65](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/COM-06.md) / `COM-06-T06` (leaf)** — Test design: pre-Party, shared email, marketing withdrawal unrelated purpose, relevant restriction, authority outage, permission revoke a queued recheck.
- **Převzato z [#65](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/COM-06.md) / `COM-06-E04` (case)** — COM-06-E04 Given Relevantní revoke před handoffem When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then stop; již provedený handoff se nepřepíše.
- **Převzato z [#67](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/COM-07.md) / `COM-07-T01` (leaf)** — Inventarizovat request/decision/intent/attempt identities, dedupe/unique constraints a persisted outcomes; no-message vs suppressed vs not-sent vs failed vs unknown.
- **Převzato z [#67](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/COM-07.md) / `COM-07-T03` (leaf)** — Zkontrolovat existující per-type policy a provider non-acceptance evidence, reconciliation API/idempotency; nevyvozovat safe retry z timeoutu.
- **Převzato z [#67](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/COM-07.md) / `COM-07-T04` (leaf)** — Navrhnout recovery transitions s invarianty original recipient/language/revision, current Privacy/source/recipient a revocation; nepředělat historické rozhodnutí.
- **Převzato z [#67](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/COM-07.md) / `COM-07-T05` (leaf)** — Prověřit explicit resend authority a korelaci nového intentu; tenant options pouze v schváleném katalogu nebo PROPOSED, žádná univerzální resend.
- **Převzato z [#67](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/COM-07.md) / `COM-07-E02` (case)** — COM-07-E02 Given Definitivní provider nonacceptance + valid policy When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then safe retry téhož intentu.
- **Převzato z [#67](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/COM-07.md) / `COM-07-E03` (case)** — COM-07-E03 Given Unknown after timeout When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then reconcile before duplicate effect.
- **Převzato z [#67](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/COM-07.md) / `COM-07-E04` (case)** — COM-07-E04 Given Původní recipient již neplatný When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then stop; žádné automatické přesměrování.
- **Převzato z [#70](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/COM-08.md) / `COM-08-T05` (leaf)** — Zkontrolovat history read permissions vs resend/document access; retention/legal hold odkaz na příslušný Privacy/owner scope.
- **Převzato z [#84](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/BUS-03.md) / `BUS-03-E03` (case)** — BUS-03-E03 Given Original endpoint invalid When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then no redirect.
- **Převzato z [#88](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/BUS-07.md) / `BUS-07-T04` (leaf)** — Check sensitive details, original recipient/current visibility, links and attachments; current Privacy scope and no unrelated marketing opt-out.
- **Převzato z [#88](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/BUS-07.md) / `BUS-07-E04` (case)** — BUS-07-E04 Given Revoked access When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then no details/link exposure.
- **Převzato z [#89](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/BUS-08.md) / `BUS-08-T01` (leaf)** — Inventory actual history/attachment/read paths and current activation status; distinguish message metadata, personalized content, owner artifact, provider receipt.
- **Převzato z [#89](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/BUS-08.md) / `BUS-08-T03` (leaf)** — Check stored minimal history, preview, redaction, Privacy/retention obligations, no raw OTP/secret or unnecessary full bodies; no automatic destructive purge.
- **Převzato z [#89](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/BUS-08.md) / `BUS-08-T05` (leaf)** — Analyze owner-local failure and retry/resend separate from permission to open document; no global mandatory archive or customer account activation.

Scope: Globální mapy ownerů/hran/release vlastní #41/#42; #21 federované nastavení; #33 source-to-send handoff. V #38 pouze odkazy, žádný druhý arch audit. Privacy-owned generic/source eligibility před Party a runtime wiring #32; source-to-send/last stoppable boundary #33. #38 Auth consumers využijí jejich exact receipts. Pouze T02/T06 a E01: chybějící/opravená revize, co může být znovu zpracováno bez rewrite decision/auto historical replay. T02/T06 nepřepisují generic attempt identities, provider uncertainty, resend policy ani retry mechanism #33; #28 generic error contract. Pouze template artifact pin/durability/upgrade, synthetic preview, compatibility a template withdrawal. E01 = přesná dostupnost pinned revision pro #33, ne nový test generic retry; #33 historie access, #34 attachments, #31 retention, #32 Privacy; T06 pouze template-specific assertions. Pouze Guest message-specific no-principal template/recipient handoff; #102 Guest/enrollment/claim context, #37 visibility/public vs account rights, #32 pre-Party eligibility, #33 recipient/retry. T04 pouze exact guest message-specific source data/recipient binding; no duplicate guest audit. Pouze Claim/Aftercare owner outcome→message; #33 sensitive recipient/history/link/retry, #34 attachment permissions, #32 Privacy. PARK contract example only, no future workflow design. History metadata/minimization/retry #33; ResourceRef, Media V1/current access, attachment/document links #34; #31 retention; #37 customer visibility. No new archive or ACL.. Výstup: cross-audit coverage map source_id → canonical leaf/case + evidence refs + disposition v result.json; review jen v tomto ownerovi.

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

Canonical owner v této větvi: #33. [Závazný v2 manifest](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing-v2.json). 

Převzaté přesné coverage z #39 (nikoliv samostatné úkoly; načti `rows[].routes[].requirement` z v2):
- #102: `CRT-02-T05`

V tomto owner tasku proveď jednu canonical trace/fixture/execution a návrh opravy. Původní požadavky z #39 zůstávají závaznou coverage včetně dependency path, stage/lock/receipt a negative assertions; spoj s již připravenými lokálními leaf/cases. Explicitně zaznamenej COVERED_BY nebo unikátní assertion, exact evidence/owner/conditions a exportuj edges pro #41. Nikdo nesmí založit další worker pro importované ID ani opakovat již doložené assertion. Scope #253 a security zůstávají. 
