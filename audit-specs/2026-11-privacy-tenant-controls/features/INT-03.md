<!-- ontos-privacy-tenant-controls:2026-11:INT-03 -->

**Závazné PO rozhodnutí DEC-23 — demo není closure gate:** Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.

**Parent:** [ROOT #12](https://github.com/TechsioCZ/ontos-analysis/issues/12)
**Pracovní větev:** [audit/2026-11-privacy-tenant-controls](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls)
**Proces:** [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md)
**Stav auditního běhu:** NOT_STARTED. **Stav všech acceptance scénářů:** NOT_RUN.
**Evidence:** níže uvedené source reference jsou podklady ke specifikaci; nejsou výsledky E2E. Výsledky a odkazy na runtime důkazy se zapisují odděleně do evidence registry v task output adresáři.

## Závazné směrování repozitářů

- **Výstupní adresář:** `TechsioCZ/ontos-analysis:ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/INT-03/`; report.md, evidence registry a související podklady patří sem.

- **WORKING / OUTPUT:** TechsioCZ/ontos-analysis, v nové pracovní branch určené umbrella a CTRL-01. Veškeré návrhy, evidence registry a výsledky této práce patří sem.
- **SOURCE:** TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33 jako kontrolní baseline; aktuální read-only snapshot a jeho lokální mount poskytne CTRL-01. Ontos kód, konfiguraci, issues ani PR v rámci tohoto issue neměnit.

- Cesty app/... v evidence tabulkách jsou kvalifikované SOURCE lokátory. Chybějící app/ ve working repozitáři ontos-analysis není chybějící produktová implementace. Není-li source snapshot dostupný, označit přístupovou blokaci a nevymýšlet nález o absenci feature.
- Tvrdá závislost: CTRL-01 baseline. Ostatní handoff_dependencies jsou vstupy ke koordinaci, nikoliv zákaz zahájit tuto analýzu. Chybějící handoff označit explicitně a pokračovat v nezávislé práci.

## Cíl a výchozí problém

Ověřit, zda běžný import dosud neexistujícího SKU projde bez ručního vytváření Product, Variant a jednotlivých source korelací. Současně odlišit přijetí katalogových dat od jejich aktivace, obchodní použitelnosti a následných Pricing/Inventory efektů. Hlášení „nešla synchronizace produktu“ může znamenat úspěšný Catalog create a neúspěšnou navazující cenu nebo stock provisioning; tyto výsledky nesmějí být sloučeny do jednoho neurčitého selhání.

Zadání je analytické: úpravy pouze v ontos-analysis, Ontos pouze číst. Návrhy defaultů a tenant voleb nejsou PO schválení. Existující doménové invarianty nezměnit jen proto, aby se batch stal zeleným. Nezakládat vymyšlené kategorie, Unit, source identity ani fiktivní Variant.

## Baseline a evidence registry

Výchozí čtení main: 252697d09f4182e38005a2d9d6d722ae3f2e4c33. Před prací ověřit aktuální Ontos SHA; rozdíl proti demu uvést jen z již dodané evidence. Přístup k demu ani jeho build/config inventory nejsou podmínkou uzavření.

| ID | Kód nebo kontrakt | Doložený význam |
|---|---|---|
| E1 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/persistence/symmy-product-plan.ts`; buildSymmyProductPlan, buildProduct, catalogSource | Nový Product vzniká CatalogCreateProduct; závislé efekty přebírají owner reference z jeho receipt. |
| E2 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/catalog/src/actions/create-product.action.ts`; createProductAction, handleCreateProduct | Běžný create má routine risk, selectors [], policies []; existence nového Product není univerzální vstupní podmínka. |
| E3 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/services/symmy-catalog-pricing-inventory-adapters.ts` | Veřejné Catalog create/update/readiness operace a jejich recovery. |
| E4 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/ops/symmy-route-enrollment.ts`; productsBatch inventory | Route enrolluje CreateProduct a podle payloadu další konkrétní owner operace. |
| E5 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/persistence/symmy-job-store.ts` | Admission plán a kapacitní odmítnutí se liší od per-owner runtime výsledků. |

Související issues: [#1106](https://github.com/TechsioCZ/ontos/issues/1106), [#1121](https://github.com/TechsioCZ/ontos/issues/1121), [#1122](https://github.com/TechsioCZ/ontos/issues/1122), [#1124](https://github.com/TechsioCZ/ontos/issues/1124), [#1196](https://github.com/TechsioCZ/ontos/issues/1196). [PR #1541](https://github.com/TechsioCZ/ontos/pull/1541) bylo při baseline merged; řešilo nové ERP SKU, readiness, source-supplied Category a provisioning. Historický text v body PR může tvrdit opak: stav vždy ověřit metadata a skutečným kódem.

## Microvertical ownership

| Vlastník | Vlastní data, konfigurace a lifecycle | Hranice spolupráce |
|---|---|---|
| Catalog | Product/Variant identita, source korelace, klasifikace, readiness, lifecycle a publikovatelnost | Veřejné Actions/Reads a neměnné originální receipts. |
| Pricing | Ceny, source authority a jejich obchodní platnost | Konzumuje skutečnou Catalog selection, nepřepisuje Product readiness. |
| Inventory | StockItem, Positions, bindingy a provisioning policy | Konzumuje owner potvrzené katalogové reference. |
| Symmy | Zdrojový mapping, plán závislostí a výsledky jobu | Pouze orchestruje deklarované owner operace. |

Catalog musí vlastnit i nastavení automatické aktivace a jeho životní cyklus. Tenant UI může nabídnout společný workflow, nesmí přesunout readiness politiku do Symmy nebo společného integration policy store. V každém volání evidovat moduleId, entrypointKey, schemaVersion a podporovanou kompatibilitu. Žádné private imports, shared DB ani zápis do cizích tabulek.

## Číslované auditní úkoly

1. **INT-03-T01 — Doložit nejmenší běžný create.** Najít skutečný veřejný payload pro Product a initial WIP Variant. Popsat které hodnoty musí dodat zdroj, které pocházejí z pravdivé route konfigurace a které vytváří Catalog. Otestovat bez předem vytvořeného Product a bez per-SKU source grants; neodstraňovat potřebné source kvalifikátory.

2. **INT-03-T02 — Oddělit identity a změnové významy.** Trasovat tenant, issuer, namespace, product source ID a variant source ID. Rozlišit exact replay, legitimní update, korekci, nový Product a materiální successor. Změna source revision sama nesmí automaticky vytvořit další Product. Array pořadí nesmí bez owner kontraktu určovat identitu varianty.

3. **INT-03-T03 — Prověřit create autorizaci nového targetu.** Porovnat scope-level create a record-level update s jejich selektory. Pokud se objevuje požadavek na neexistující target nebo autorizaci jeho budoucího záznamu, doložit přesný call-site a kontrakt. Netvrdit obecně, že chybí SpiceDB tuple; nejprve ověřit dnešní Core enforcement a owner projekce.

4. **INT-03-T04 — Rozebrat readiness řetězec.** Ve skutečném plánu sledovat AXES, CONFIRM, NAME, ACTIVATE, UNIT, UNTYPED a Category assignment. U každého kroku uvést invariant, aktuální owner operaci, požadované důkazy, možný lidský zásah a závislé consumers. Rozlišit podmínku uložení faktu od podmínky aktivace či použití při cenotvorbě.

5. **INT-03-T05 — Zpochybnit nadbytečné blokování dat správnou cestou.** Chybějící Category nebo readiness může oprávněně blokovat obchodní použití. Posoudit, zda musí zároveň blokovat příjem zdrojových dat. Navrhnout Draft/pending hranici pouze přes Catalog kontrakt a předat dopad INT-04/INT-05; nesmí vzniknout druhá „aktivní“ verze produktu v Symmy.

6. **INT-03-T06 — Prověřit konfigurační granularitu.** Route má obsahovat jen skutečně požadované schopnosti; pokud payload neobsahuje ceny, Pricing není automaticky podmínkou Catalog create. Naopak requested category, další varianty či lifecycle změna musí mít vlastní povolenou operaci. Zjistit zda chybějící enrollment blokuje celý plán nebo jen legitimně závislou část.

7. **INT-03-T07 — Specifikovat izolaci výsledků ownerů.** Catalog úspěch zůstává úspěchem i při Pricing nebo Inventory odmítnutí. Závislý efekt čeká na skutečný receipt a nesmí pokračovat s odhadnutou referencí. Sjednotit per-effect závislosti a podklady pro INT-06 bez slibu globálního rollbacku.

8. **INT-03-T08 — Připravit návrh tenant workflow a migračního přechodu.** Uvést jak se konfigurace liší před a po změnách PR #1541, co musí být nasazené a co již nemá smysl ručně povolovat pro každý SKU. Doložit jak se nové nastavení vztahuje na již přijaté joby a originální receipts; nesmí zpětně přepsat jejich intent.

## Navrhované tenant volby, nikoliv schválené rozhodnutí

Doporučený návrh defaultu: oprávněný zdroj vytvoří Product ve stavu Draft a inicializuje skutečně dodané údaje; automatická aktivace je samostatně volitelná až po splnění Catalog podmínek. Alternativa: tenant všechny nové produkty ručně schvaluje před aktivací. Přínos první varianty je nepřerušený import, druhá dává obchodnímu týmu kontrolu nad nabídkou za cenu fronty čekajících produktů.

PO musí potvrdit hranici import versus aktivace, chování při chybějící kategorii a případnou automatickou aktivaci z důvěryhodného zdroje. Povinné invarianty, explicitní successor a ochrana identity nejsou volitelné checkboxy. Rozhodnutí nesmí být nahrazeno tichým přiřazením default Category, Unit nebo lifecycle.

## Reálná E2E acceptance matice

- **INT-03-C01 — První SKU bez ruční přípravy.** **Stav: NOT_RUN.** První SKU pouze s minimálními Catalog fakty vytvoří přesně jeden Product a jeho initial Variant bez předchozího per-SKU setupu.
- **INT-03-C02 — Více variant a initial Variant identita.** **Stav: NOT_RUN.** První SKU s více variantami zachová stabilní source korelace; opakování nevytvoří druhý initial Variant.
- **INT-03-C03 — Replay versus nová legitimní revize.** **Stav: NOT_RUN.** Stejný source record pod stejným klíčem vrátí původní výsledek; nový klíč se stejným business intentem a změněná revize projdou přes skutečný owner kontrakt, nikoliv slepý duplicate create.
- **INT-03-C04 — Souběžný create a rozdílní issuers.** **Stav: NOT_RUN.** Dvě současné dávky téhož source Product nezaloží dva produkty. Same source text jiného issueru nesmí být automaticky sloučen.
- **INT-03-C05 — Chybějící Category nebo readiness.** **Stav: NOT_RUN.** Product bez Category či jiné readiness podmínky zůstane pravdivě Draft/pending nebo odmítnutý podle zjištěného kontraktu; žádné vymyšlené doplnění. Dodat oddělený důkaz dopadu na Pricing.
- **INT-03-C06 — Lost ACK Catalog create.** **Stav: NOT_RUN.** Catalog create commitne a jeho odpověď se ztratí. Restart workeru obnoví originální receipt; dependent efekty použijí správné reference.
- **INT-03-C07 — Nezávislý Pricing a Inventory neúspěch.** **Stav: NOT_RUN.** Pricing a Inventory samostatně selžou po Catalog success. Výsledkem není obecné created=false ani odstranění Product.
- **INT-03-C08 — Catalog redeploy mezi owner operacemi.** **Stav: NOT_RUN.** Nezávisle redeployovat Catalog mezi create a readiness; kompatibilní veřejné kontrakty umožní recovery, nekompatibilní verze zastaví příslušný efekt bezpečně.
- **INT-03-C09 — Změna autority před aktivací.** **Stav: NOT_RUN.** Změna oprávnění nebo deaktivace zdroje mezi admission a aktivací zabrání novému nepovolenému efektu bez zneplatnění již provedeného create.
- **INT-03-C10 — Negativní cross-owner a scope kontrola.** **Stav: NOT_RUN.** Negativní kontrola direct DB/private owner call, nesprávného tenant scope a nepovoleného record update nesmí obejít Catalog lifecycle.

## Výstupy a Definition of Done

Dodat matici prvního importu, update a successor; sekvenci owner efektů; klasifikaci každého readiness blockeru; návrh Draft/activation policy; rozdíl main a dostupné konfigurace, demo srovnání jen pokud existuje dodaná evidence (jinak NOT_RUN / NO_AGENT_ACCESS, non-blocking); a testovací evidence registry s runtime SHA, skutečnými receipts a očekávanými výstupy. INT-01 poskytuje preflight vstupy; INT-04/INT-05 přebírají veřejné Catalog kontrakty; INT-06 skládá výsledky a retry.

Tvrdým předpokladem analýzy je pouze CTRL-01 baseline. Ostatní handoffy nesmějí zastavit čtení a návrh; otevřený business rozpor dostane konkrétní otázku a alternativy. Dokončení neznamená implementovaný fix v Ontos ani potvrzené demo. Každý neprovedený nativní scénář musí být označen jako neověřený s přesným důvodem.

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

Canonical owner v této větvi: #15. [Závazný v2 manifest](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing-v2.json). 

Převzaté přesné coverage z #39 (nikoliv samostatné úkoly; načti `rows[].routes[].requirement` z v2):
- #47: `CAT-01-T01`, `CAT-01-T02`, `CAT-01-T03`, `CAT-01-T04`, `CAT-01-T05`, `CAT-01-T06`, `CAT-01-T07`, `CAT-01-C01`, `CAT-01-C02`, `CAT-01-C03`, `CAT-01-C04`, `CAT-01-C05`, `CAT-01-C06`
- #48: `CAT-02-T02`, `CAT-02-T03`, `CAT-02-T04`, `CAT-02-C01`, `CAT-02-C02`, `CAT-02-C03`

V tomto owner tasku proveď jednu canonical trace/fixture/execution a návrh opravy. Původní požadavky z #39 zůstávají závaznou coverage včetně dependency path, stage/lock/receipt a negative assertions; spoj s již připravenými lokálními leaf/cases. Explicitně zaznamenej COVERED_BY nebo unikátní assertion, exact evidence/owner/conditions a exportuj edges pro #41. Nikdo nesmí založit další worker pro importované ID ani opakovat již doložené assertion. Scope #253 a security zůstávají. 
