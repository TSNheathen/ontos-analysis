<!-- ontos-privacy-tenant-controls:2026-11:PRIV-06 -->

**Závazné PO rozhodnutí DEC-23 — demo není closure gate:** Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.

# PRIV-06 — Privacy runtime authorities: skutečné production wiring, owner contracts a pravdivá dostupnost

Parent: [umbrella #12](https://github.com/TechsioCZ/ontos-analysis/issues/12). Závazný [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md). Specifikace: [features/PRIV-06.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/features/PRIV-06.md).

## Povinné směrování repozitářů

- **Pracovní a výstupní repo:** `TechsioCZ/ontos-analysis`, pracovní větev `audit/2026-11-privacy-tenant-controls`. Cwd, nové analytické soubory a issue evidence patří sem.
- **Zdroj informací o produktu:** `TechsioCZ/ontos` na SHA `252697d09f4182e38005a2d9d6d722ae3f2e4c33`; případný novější HEAD zaznamenat odděleně. Produktový kód číst přes pinned GitHub odkazy nebo samostatný read-only source checkout, nikdy jej nehledat jako implementaci v pracovním cwd analýzy.
- Produktové cesty níže označují `TechsioCZ/ontos`, nikoli `ontos-analysis`. **Absence adresáře `app/` v analytickém repozitáři není chybějící produktová implementace.** Do Ontos ani jeho issues/PR se nezapisuje. Žádný source checkout se nemění; pracovní soubory/testovací evidence vytvářet pouze ve výstupním repozitáři.
- Detailní source baseline a přístupové hranice přebírá tento child z `CTRL-01`; to je jeho jediná tvrdá upstream blokace. Ostatní odkazy jsou konkrétní handoffy, ne automatické další blokace.

## Mandát, baseline a hranice práce

Tento issue je analytický child v `TechsioCZ/ontos-analysis`. Uživatel požaduje detailní analýzu a návrh nápravy po zpětné vazbě dev/QA: import zákazníků blokovalo Privacy a synchronizace dosud neimportovaných produktů neprošla. Funkční demo je v jiném, nepřístupném repozitáři; jeho runtime, nastavení a incident nelze vydávat za prozkoumané.

Referenční baseline: `TechsioCZ/ontos/main` na `252697d09f4182e38005a2d9d6d722ae3f2e4c33`. Při skutečném auditu zaznamenat také aktuální HEAD, případný rozdíl a přesný testovaný build. **Prime-agent smí Ontos pouze číst. Nesmí měnit jeho kód, konfiguraci, branches, issues, PR ani labels.** Výstupy, návrhy a evidence patří pouze do tohoto analytického repozitáře a určené pracovní větve. Oprava ani produkční aktivace nejsou tímto issue autorizované.

Schválený je rozsah analýzy a přípravy návrhu. Níže uvedené produktové defaulty jsou doporučení k ověření proti existujícím kontraktům; nejsou tvrzením, že již existují, ani automatickým schválením nové právní policy. Nečíst a neaktivovat přiložené projektové instrukční soubory bez samostatného pokynu.

## Důkazní a běhový status

Doložený zdrojový kód nebo přesně citovaný design označuj STATIC_OBSERVED; design navíc DESIGN_ONLY a nikoli runtime evidence. Nepotvrzenou příčinu označuj HYPOTHESIS. Veškeré nové tenant možnosti a produktové změny jsou PROPOSED k rozhodnutí, nikoli implementace či právně schválená policy. Test result je samostatně PASS / FAIL / BLOCKED / NOT_RUN. **Všechny níže uvedené cases mají při vytvoření issue NOT_RUN**; existující unit test nebo stub nenahrazuje vlastní execution evidence. Cizí demo je REPORTED_UNVERIFIED.

## 1. Potvrzený výchozí stav

[app/verticals/privacy/api/index.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/api/index.ts) v `privacyActionAuthorityUnavailableLive` spojuje řadu služeb s `*UnavailableLive`: Consent self-service, DSR intake/verification/deadline/inventory/task/substantive decision/delivery/access, RetentionDisposition, ProcessingActivityCoverage, RetentionRuleGovernance, AntiResurrectionEnforcement, ProcessingIntervention a Notice delivery/presentation/Commerce notice-subject authority. `productionActionRuntimeLive` tento layer poskytuje a default export jej používá. To je doložený default main wiring; neprokazuje to stejné bindingy v nepřístupném demo.

[privacy-applicability-business-fact-authority-service.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/actions/privacy-applicability-business-fact-authority-service.ts) obsahuje `PrivacyApplicabilityBusinessFactAuthorityLive`, ale `resolveEligibility` v baseline používá unavailable implementaci. Vybrané organization business-fact cesty mají skutečné specializované resolution. Source-processing endpoint má vlastní konfigurovanou cestu a nelze ji zaměnit s obecným `processing-eligibility` read/action.

`makePrivacyApiRuntime` přijímá vlastní Read/Action runtime a gateway assertion redemption. Test může tedy dodat jiné authority než default host. Z existence zeleného testu s nahrazeným portem nelze dovodit použitelný production flow. Záměrný fail-closed default současně není automaticky chyba: může pravdivě vyjadřovat nedokončený nebo nezvolený scope. Problém vzniká, pokud produkt tvrdí dostupnou feature nebo uživateli nabízí další schválení, ačkoli skutečný provider chybí.

## 2. Cíl a pravidlo nejmenšího řešení

Připravit přesný inventory a návrh explicitního host zapojení pro schválené produktové cesty. Každá authority musí mít skutečný owner, zdroj faktů, veřejný kontrakt, autentizaci a oprávnění, lifecycle/currentness a failure semantics. Pokud potřebný provider neexistuje, označit konkrétní upstream práci; nevymyslet chybějící právní policy, mock provider, implicitní default Controller nebo všeobecné povolení.

Tenant může zvolit podporovaný workflow a nastavit své platné business policy. Deployment určuje dostupné adapters a provozní zapojení. Permission owner určuje, kdo je smí použít. Tyto tři roviny mají být explicitně oddělené; administrátor nemá řešit neexistující adapter formulářem s fiktivními evidence references.

Doporučené chování: feature je dostupná pouze se skutečně splněnými povinnými předpoklady; nepodporovaný volitelný flow má pravdivý stav a srozumitelný nápravný krok. Výpadek adapteru ani chybějící konfigurace se nesmí přeložit na „subjekt neposkytl souhlas“ či univerzální business deny. Zároveň žádný `allow_on_unavailable`, direct private table lookup nebo bypass přes admin roli.

## 3. Povinná inventory schema a owner odpovědnosti

Pro každou authority zaznamenat: název služby/symbol, používající action/read, povinný či volitelný flow, default layer, skutečně implementovaný provider, owner canonical faktu a konfigurace, public export/endpoint, identity a scope předávané přes boundary, permissions/workload deklarace, credential provisioning owner, readiness/state gate, currentness/recheck, safe error mapping, observability a test coverage. Nezveřejňovat secrets ani jejich hodnoty; inventarizovat pouze bezpečné názvy a skutečné routing vazby.

| Skupina | Co musí být prokázáno |
|---|---|
| Applicability/Eligibility | Autoritativní business fakta a policy owner; žádný caller-supplied allow |
| Consent a Notice | Skutečná subject/flow authority, presentation/provision evidence, odlišení grant/withdrawal |
| DSR | Skutečný intake, assurance, inventory, decision a delivery provider pro konkrétní právo/scope |
| Retention/Measures | Rule/hold/exception authority a veřejná owner execution cesta |
| Source processing | Skutečný způsob odvození kontextů; consumer není novým vlastníkem Privacy rozhodnutí |

Privacy drží vlastní policy/decision facts, ale cizí owner identity, customer/profile data, kontakty, delivery outcomes a stored bytes musí číst veřejnými kontrakty. Core dodává pouze obecnou execution/access/composition infrastrukturu, ne sdílený Privacy nebo tenant business engine. Host wiring není oprávnění importovat `src/persistence` jiné microvertical a připojit se k její tabulce.

## 3a. Povinné oddělení microvertical owners

| Owner | Zodpovídá za | Nesmí převzít |
|---|---|---|
| Privacy | Vlastní authority porty, business rozhodnutí, svoji konfiguraci a composition deklaraci | Canonical customer/profile/transport fakta cizích domén |
| Každá volaná microvertical | Vlastní fakta, public kontrakt, datový lifecycle a skutečné provedení | Privacy purpose/consent/retention rozhodnutí bez jejího public contractu |
| Host/composition infrastruktura | Explicitní sestavení podporovaných runtime adapters a technické availability | Nový centrální engine tenant business policy |
| Core | Obecné auth, access, execution, audit/outbox a module state | Doménovou klasifikaci, právní základ, DSR completeness nebo integrací deklarovaný Privacy bypass |
| Integration | Vlastní source/job/connection lifecycle | Všechna data a policy jen proto, že jimi protékají |

Tento child musí dodat **důkaz oddělení**, ne pouze seznam rozhraní. Zakázat cross-private code imports, přímé SELECT/UPDATE cizí DB, sdílené repository/executor objekty a cross-domain business transaction. Použít owner-public contracts s verzí, explicitními actor/scope daty a failure semantics. Každý domain owner musí být nezávisle nasaditelný v rozsahu kompatibility kontraktu. Společná technická platforma ani jediný host proces nejsou důkazem společného business ownership; opačně oddělený deployment nesmí opravňovat k přímému čtení cizího storage.

## 4. Detailní pracovní seznam

1. **PRIV-06-T01 — Sestavit úplný authority inventory.** Z `TechsioCZ/ontos:app/verticals/privacy/api/index.ts`, `TechsioCZ/ontos:app/verticals/privacy/vertical.runtime-declaration.ts`, `TechsioCZ/ontos:app/verticals/privacy/vertical.registration.ts`, `TechsioCZ/ontos:app/verticals/privacy/src/registered-workload-calls.ts` a action/read factories sestavit úplnou mapu authority services. Uvést, které jsou skutečně unavailable, které mají native owner-local implementaci a které veřejný cross-owner adapter.
2. **PRIV-06-T02 — Porovnat production assembly s test replacements.** Pro každý default porovnat production assembly s relevantními HTTP/native integration testy. Označit test-only replacements, seeded facts a unsupported bypasses. Výstupem není seznam všech tests, ale důkaz, které pozitivní flows běží přes stejné veřejné gates jako zamýšlená instalace.
3. **PRIV-06-T03 — Rozlišit generic, source a organization authority.** Trasovat `PrivacyApplicabilityBusinessFactAuthorityLive.resolve` a `resolveEligibility`; odlišit organization specialization, source context resolution a obecný eligibility API. Navrhnout nejmenší podporovaný binding nebo pravdivé označení unsupported; neudělat globální fallback na source endpoint.
4. **PRIV-06-T04 — Ověřit consent adaptery a transaction hranice.** U Consent/Notice služeb ověřit Commerce adaptery, `forScope` lifetime, owner-local transaction a veřejné získání cizích faktů. Lokální repository může poskytovat jen Privacy-owned fakta; runtime objekt nesmí přes boundary přenášet cizí SQL executor nebo mutable transaction.
5. **PRIV-06-T05 — Určit povinné a volitelné dependency.** U DSR/retention služeb určit skutečný dependency graph a minimální použitelné flows. Chybějící provider pro volitelnou operaci nemá samo vypínat nezávislou implementovanou feature. Povinný provider naopak nesmí být přejmenován na optional, aby readiness zezlena.
6. **PRIV-06-T06 — Navrhnout explicitní composition validaci.** Připravit explicitní composition/configuration návrh s validací přítomnosti a kompatibility kontraktů při startu/aktivaci. Nezavádět univerzální timeout, nový secret store, provider ani tenant settings engine. Použít existující host a module lifecycle autority.
7. **PRIV-06-T07 — Doložit gateway a workload authority.** Doložit serving/worker identity přes declared public gateway, workload a Module State Gate; handoff na Core child pro SpiceDB/grant/assignment readiness. Privacy approval výsledek nikdy nezapisuje univerzální access grant ani nenahrazuje oprávnění consumeru.
8. **PRIV-06-T08 — Prokázat independent deployment a izolaci.** Navrhnout nezávislé nasazení a compatibility test každého relevantního owner adapteru: deployment jedné microvertical, oddělené DB identity, public contract version, owner outage, recovery a composition drain. Zapsat konkrétní důkazy izolace, ne jen slogan „microverticals are separate“.
9. **PRIV-06-T09 — Předat přesnou runtime failure diagnostiku.** Navrhnout diagnostiku a provozní inventory: chybějící binding, nesplněná konfigurace, owner unavailable, auth denied, policy denied, conflict, stale facts a unsupported flow. Globální taxonomy vlastní diagnostický child; zde dodat přesné typy a místa mapování bez rozšíření citlivých veřejných detailů.
10. **PRIV-06-T10 — Připravit nevykonaný rollout a activation návrh.** Připravit rollout návrh a ověřitelnou activation checklist pro budoucí oprávněnou implementaci. Žádná aktivace, deployment, backfill ani zápis do Ontos se v tomto analytickém issue neprovádí. U každého unresolved předpokladu uvést ownera a konkrétní input, ne obecný požadavek na další souhlas uživatele.

## 5. Acceptance a E2E matice

| Case ID | Scénář | Očekávaný důkaz | Výchozí result |
|---|---|---|---|
| **PRIV-06-C01** | Feature s plným skutečným bindingem | Pozitivní veřejný HTTP/worker průchod přes stejnou assembly a oprávnění jako cílový runtime | NOT_RUN |
| **PRIV-06-C02** | Chybějící povinný provider | Pravdivá unavailable/unsupported diagnostika, žádný business deny vydávaný za rozhodnutí subjektu | NOT_RUN |
| **PRIV-06-C03** | Chybějící volitelný provider | Nepodporovaný flow je omezen přesně; nezávislá implementovaná feature zůstává použitelná | NOT_RUN |
| **PRIV-06-C04** | Test s nahrazeným authority portem | Evidence jej označí jako izolovaný kontraktový test, nikoli production acceptance | NOT_RUN |
| **PRIV-06-C05** | Tenant mění business konfiguraci | Neobjeví se neexistující adapter ani obecná Permission; změna zůstane u svého ownera | NOT_RUN |
| **PRIV-06-C06** | Privacy ALLOWED, consumer Permission chybí | Consumer mutation neprojde; Privacy outcome se nepřepíše na auth grant | NOT_RUN |
| **PRIV-06-C07** | Owner outage a recovery | Žádný private-storage fallback; typed failure a bezpečný retry/reconciliation | NOT_RUN |
| **PRIV-06-C08** | Oddělené DB credentials pro microverticals | Flow funguje bez přístupu do cizích tabulek; forbidden private access je prokazatelně nepoužitelný | NOT_RUN |
| **PRIV-06-C09** | Nezávislé nasazení kompatibilního ownera | Žádné importy jeho private runtime ani společná business transakce; public contract průchod | NOT_RUN |
| **PRIV-06-C10** | Nekompatibilní owner contract | Žádné tiché best-effort allow; přesná compatibility/readiness failure | NOT_RUN |
| **PRIV-06-C11** | Composition drain v probíhající delivery | Zachová supported bounded completion podle vlastníka, nezahájí neoprávněnou novou práci | NOT_RUN |
| **PRIV-06-C12** | Revocation nebo policy change před boundary | Dřívější host readiness ani cached allow neudrží zaniklou authority | NOT_RUN |


```gherkin
Feature: Pravdivé zapojení Privacy authorities
  Scenario: Chybějící adapter nevytvoří požadavek na další souhlas
    Given povinná authority pro konkrétní feature není v host composition dostupná
    When oprávněný uživatel požádá o tuto feature
    Then výsledek označí chybějící provozní předpoklad
    And nepředstírá odmítnutý Consent ani potřebu druhého lidského approval
    And žádná owner operace není provedena přes fallback

  Scenario: Privacy používá jiného ownera jen veřejným kontraktem
    Given Privacy a owner zákaznických dat používají oddělené runtime a DB identity
    And veřejný owner contract je dostupný a kompatibilní
    When Privacy potřebuje aktuální owner fact pro své rozhodnutí
    Then získá jej deklarovanou veřejnou cestou
    And nevstoupí do private storage ani business transakce jiného ownera
```

## 6. Výstupy, hranice a navazující práce

Povinný výstup: strojově čitelný i lidsky čitelný authority inventory, dependency graph, public-contract ownership mapa, rozlišení implementováno/wired/test-only/unavailable, návrh explicitního composition delta a E2E evidence matrix. Každý řádek musí mít pinned source anchor a skutečného domain ownera. Srovnání dema pouze pokud oprávněný vlastník již poskytl konkrétní build/config inventory; jinak NOT_RUN / NO_AGENT_ACCESS, bez closure blockeru a bez čekání či vytváření přístupu.

PRIV-01..05 definují konkrétní business flows a mohou být analyzovány paralelně. Tento child je integrační handoff, nikoli univerzální blokace jejich source research. Core/Integration children dodají access/connection identity; diagnostický child společnou bezpečnou error prezentaci. Relevantní existující umbrella [#1223](https://github.com/TechsioCZ/ontos/issues/1223), bounded drain [#1258](https://github.com/TechsioCZ/ontos/issues/1258), [PR #1542](https://github.com/TechsioCZ/ontos/pull/1542) jako otevřený související návrh. Schválený analytický závěr může být také „tento optional flow zůstává nepodporovaný“, pokud je to pravdivě zdokumentované a neblokuje schválený základní scope; nesmí se kvůli completeness vyrábět nový provider.

## 7. Přesný výstup a kontrola dokončení

Výstupní adresář v pracovní větvi: `TechsioCZ/ontos-analysis:ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/PRIV-06/`. Zde uložit `findings.md` (doložené závěry a oddělené hypotézy), `owner-contracts.json` (fakta/config/decisions a veřejné handoffy jednotlivých microverticals), `acceptance-matrix.json` (všechny níže identifikované case IDs a status), `evidence-index.json` (SHA, bezpečný source reference, test/run nebo NOT_RUN důvod) a `remediation-design.md` (nejmenší konkrétní návrh bez vykonání změny Ontos). Použít méně souborů jen při zachování všech těchto rozlišitelných výstupů a dohledatelnosti.

Pokrytí tohoto child: **10 leaf tasks** `PRIV-06-T01` až `PRIV-06-T10` a **12 acceptance cases** `PRIV-06-C01` až `PRIV-06-C12`. Každý task má výstup/evidence, každý case výsledek `PASS`, `FAIL`, `NOT_RUN` nebo `BLOCKED` s odůvodněním; žádný nenahrazovat pouhým seznamem názvů testů. Test bez skutečné public owner boundary označit přesným omezením. Před uzavřením porovnat zdrojový SHA a novější změny, vyřešit duplicity se stávajícími Ontos issues a zkontrolovat, že nebyl proveden žádný zápis do informačního repozitáře.

Jediná tvrdá závislost: **CTRL-01 — baseline a přístupové hranice**. Všechny ostatní feature/Core/Integration/diagnostic odkazy jsou neblokující handoff references; konkrétní neprovedený integrační test má svůj vlastní upstream důvod. Nevytvářet kruhovou blokaci celých analytických children.


## Cross-audit scope routing — 2026-11-26 (závazné)
Tento issue je jediný vykonavatel níže uvedených převzatých požadavků z #38. Větev `audit/2026-11-privacy-tenant-controls`. Původní #38 IDs jsou traceability/coverage requirements **uvnitř existujících** PRIV-06-T01/T02/T03/T05/T07/T09/T10; PRIV-06-C01/C02/C04/C06/C12; nejsou další runnable work items. Přiřaď každý ID k jednomu existujícímu leaf/case, rozšiř jen chybějící assertion. Jeden společný native průchod/trace pro identické assertion a fingerprint, nikoli dva testy/návrhy. Když se skutečný test nedá vykonat, zapiš NOT_RUN/BLOCKED; žádný fake PASS. #39 vlastní globální graph/cycle/technical dependency audit; #38 pouze své unikátní template/consumer delty. Přečti [cross-audit-routing.json](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing.json). Závazné i při samostatném issue assignmentu. Žádný product write, PARK/LATER activation ani demo gate.
- **Převzato z [#65](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/COM-06.md) / `COM-06-T01` (leaf)** — Trace generic/source Processing Eligibility Reads, runtime authority wiring a supported consumers; znovu zkontrolovat TechsioCZ/ontos#1396's historical AUTHORITY_UNAVAILABLE and DENIED mapping proti actual SHA.
- **Převzato z [#65](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/COM-06.md) / `COM-06-T02` (leaf)** — Rozliš Auth identifier control vs canonical Party Contact Point; source asserted locator jen kvalifikovaný evidence reference, ne identita či právní základ.
- **Převzato z [#65](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/COM-06.md) / `COM-06-T03` (leaf)** — Map Tenant/Controller/Purpose Version/Activity/subject/channel data; přesné owner-provided facts a currentness/last stoppable boundary; žádný universal consent prerequisite.
- **Převzato z [#65](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/COM-06.md) / `COM-06-T04` (leaf)** — Prověřit three-way ALLOWED/NOT_ALLOWED/INDETERMINATE a oddělené permission denial/unavailable; false deny při chybějící konfiguraci neukrývat.
- **Převzato z [#65](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/COM-06.md) / `COM-06-T05` (leaf)** — Navrhnout veřejný versioned cross-owner contract a minimální source onboarding metadata; změna Privacy právního modelu pouze HITL, reuse TechsioCZ/ontos-analysis#12 findings.
- **Převzato z [#65](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/COM-06.md) / `COM-06-E01` (case)** — COM-06-E01 Given Source-bound pre-Party recipient s doloženým přesným scope When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then skutečné owner eligibility, žádná fake Party.
- **Převzato z [#65](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/COM-06.md) / `COM-06-E02` (case)** — COM-06-E02 Given Stejný e-mail druhé identity When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then nepřevzít cizí ALLOWED.
- **Převzato z [#65](https://github.com/TechsioCZ/ontos-analysis/blob/bac7f4764bb4f4253c59e42f623107d3bac6cab9/audit-specs/2026-11-template-bootstrap-ownership/features/COM-06.md) / `COM-06-E03` (case)** — COM-06-E03 Given Privacy UNAVAILABLE When je provedena odpovídající veřejná owner operace/ověření v přesném scope Then no handoff s indeterminate/typed unavailable, ne fabricated deny.

Scope: Privacy-owned generic/source eligibility před Party a runtime wiring #32; source-to-send/last stoppable boundary #33. #38 Auth consumers využijí jejich exact receipts.. Výstup: cross-audit coverage map source_id → canonical leaf/case + evidence refs + disposition v result.json; review jen v tomto ownerovi.

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

Canonical owner v této větvi: #32. [Závazný v2 manifest](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing-v2.json). Privacy-specific runtime binding/required eligibility belongs #32; generic composition credentials/activation #96, independent release/SQL #42, drain #98. T06/T08 and C08–C11 reuse external receipts for generic part; execute only Privacy-specific assertion on same trace when possible. No duplicate generic validation or drain test.

Převzaté přesné coverage z #39 (nikoliv samostatné úkoly; načti `rows[].routes[].requirement` z v2):
- #92: `PRIV-01-T06`, `PRIV-01-C05`
- #93: `PRIV-02-T05`

V tomto owner tasku proveď jednu canonical trace/fixture/execution a návrh opravy. Původní požadavky z #39 zůstávají závaznou coverage včetně dependency path, stage/lock/receipt a negative assertions; spoj s již připravenými lokálními leaf/cases. Explicitně zaznamenej COVERED_BY nebo unikátní assertion, exact evidence/owner/conditions a exportuj edges pro #41. Nikdo nesmí založit další worker pro importované ID ani opakovat již doložené assertion. Scope #253 a security zůstávají. 
