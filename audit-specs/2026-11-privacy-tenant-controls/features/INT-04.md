<!-- ontos-privacy-tenant-controls:2026-11:INT-04 -->

**Závazné PO rozhodnutí DEC-23 — demo není closure gate:** Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.

**Parent:** [ROOT #12](https://github.com/TechsioCZ/ontos-analysis/issues/12)
**Pracovní větev:** [audit/2026-11-privacy-tenant-controls](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls)
**Proces:** [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md)
**Stav auditního běhu:** NOT_STARTED. **Stav všech acceptance scénářů:** NOT_RUN.
**Evidence:** níže uvedené source reference jsou podklady ke specifikaci; nejsou výsledky E2E. Výsledky a odkazy na runtime důkazy se zapisují odděleně do evidence registry v task output adresáři.

## Závazné směrování repozitářů

- **Výstupní adresář:** `TechsioCZ/ontos-analysis:ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/INT-04/`; report.md, evidence registry a související podklady patří sem.

- **WORKING / OUTPUT:** TechsioCZ/ontos-analysis, v nové pracovní branch určené umbrella a CTRL-01. Veškeré návrhy, evidence registry a výsledky této práce patří sem.
- **SOURCE:** TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33 jako kontrolní baseline; aktuální read-only snapshot a jeho lokální mount poskytne CTRL-01. Ontos kód, konfiguraci, issues ani PR v rámci tohoto issue neměnit.

- Cesty app/... v evidence tabulkách jsou kvalifikované SOURCE lokátory. Chybějící app/ ve working repozitáři ontos-analysis není chybějící produktová implementace. Není-li source snapshot dostupný, označit přístupovou blokaci a nevymýšlet nález o absenci feature.
- Tvrdá závislost: CTRL-01 baseline. Ostatní handoff_dependencies jsou vstupy ke koordinaci, nikoliv zákaz zahájit tuto analýzu. Chybějící handoff označit explicitně a pokračovat v nezávislé práci.

## Problém a cílový výsledek

Běžný cenový import může být oprávněný na API i Core úrovni, ale stále postrádat Pricing source authority pro konkrétní Price key. Dřívější per-SKU granty vytvářely provozní překážku u nových ERP produktů. Aktuální main již obsahoval standing source policies; je nutné ověřit jejich skutečné pokrytí, nasazení a vztah k existujícím exact grants. Toto issue nesmí vydávat dříve opravené chování za současnou chybu.

Cílem je doložené rozlišení nutné zdrojové autority, obchodně volitelného schvalování cenových změn a implementačních nedostatků. Práce mění pouze ontos-analysis. Žádné změny cen, práv, konfigurace ani Ontos issues nejsou povolené. Testy níže specifikují samostatně autorizovaný izolovaný běh; nelze je nahrazovat upravením skutečných zákaznických cen.

## Výchozí evidence

Kontrolní baseline main 252697d09f4182e38005a2d9d6d722ae3f2e4c33; aktualizovat přes CTRL-01 před závěrem.

| ID | Soubor a symbol | Doložený význam |
|---|---|---|
| E1 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/pricing/src/services/external-price-input-boundary.service.ts`; makeExternalPriceInputBoundary, policyCoversRequest, priceGroupCoverageAdmits | Vedle Action permission se kontroluje přesná owner source authority a mapping. |
| E2 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/pricing/src/persistence/external-price-source-authority-persistence.ts`; externalPriceSourceAuthorityForScope | Pricing vlastní persistence a assessment exact grants i standing policies. |
| E3 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/pricing/drizzle/20261122090100_external-price-source-policy-runtime-v1/migration.sql`; assess_external_price_source_authority_v1 | Exact-key rozhodování má vlastní prioritu před policy fallback. |
| E4 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/pricing/src/actions/manage-external-price-source-policy.action.ts`; manageExternalPriceSourcePolicyAction | Governed establishment/end policy; critical risk a run/propose/approve neznamenají automaticky povinné lidské review každé ceny. |
| E5 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/apps/shell-super-app/api/symmy/product-batch-facts.ts`; readSymmyProductPriceGroupFacts | Group code se převádí přes skutečnou source association; neznámá skupina není odhadnutý target. |
| E6 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/persistence/symmy-product-plan.ts`; resolvePrice, buildSymmyProductPlan | Neúplný Price key nebo scope nevytvoří platný cenový efekt. |

Reference: [#1101](https://github.com/TechsioCZ/ontos/issues/1101), [#1111](https://github.com/TechsioCZ/ontos/issues/1111), [#1112](https://github.com/TechsioCZ/ontos/issues/1112), [#1130](https://github.com/TechsioCZ/ontos/issues/1130), [#1131](https://github.com/TechsioCZ/ontos/issues/1131), [#893](https://github.com/TechsioCZ/ontos/issues/893). [PR #1541](https://github.com/TechsioCZ/ontos/pull/1541) bylo při baseline merged; znovu ověřit metadata, migrace a skutečný runtime rollout.

## Vlastnictví microverticalů

| Owner | Vlastní odpovědnost a lifecycle | Veřejný handoff |
|---|---|---|
| Pricing | Prices, source grants/policies, effective periods, cenové tolerance, rozhodnutí aktivovat/podržet změnu | Verzované define/revise/policy Actions a reads/receipts. |
| Price Group Catalog | Definice a source association cenové skupiny | Vlastní veřejné group kontrakty; shoda textového kódu není autorita. |
| Catalog | Product/Variant identity a Current obchodní selection/readiness | Skutečné veřejné Catalog důkazy. |
| Symmy | Převod ověřeného source payloadu a orchestrace efektů | Nemění cenové limity ani nerozhoduje source authority. |

Tenant obrazovka smí vytvořit jeden reviewovatelný setup, ale Pricing spravuje své policy a tolerance včetně změn, ukončení a historie. Nezavádět centrální integrační policy store, kopii Pricing výpočtů ani shared DB transakci s Catalog. U každého volání doložit moduleId, entrypointKey, schemaVersion, public exports a negativní kontrolu private imports.

## Číslované auditní úkoly

1. **INT-04-T01 — Rozlišit permission a business authority.** Pro DefinePrice, RevisePrice a source import zaznamenat kdo smí volat Action a kdo deklaruje správnost zdroje/mappingu. Běžné uživatelské nebo worker oprávnění není náhradou za source authority. Podobně schválení zdroje neobchází současné Core permissions.

2. **INT-04-T02 — Vypsat úplný Price key a scope.** Doložit Catalog selection, selling legal entity, market, channel, currency, Unit basis, quantity tier, price-group selector, source authority a mapping version, effective time. U každé chybějící hodnoty určit pravdivou route konfiguraci nebo požadovaný source field; nepředpokládat měnu, jednotku, net/gross nebo datum.

3. **INT-04-T03 — Prověřit standing policy coverage.** Otestovat NO_GROUP, konkrétní PRICE_GROUP a ANY_PRICE_GROUP. Doložit, že ANY_PRICE_GROUP nepokrývá základní cenu bez skupiny. Navrhnout srozumitelnou volbu „základní ceny / ceníkové ceny / obojí“, která vytváří ownerem řízené odpovídající politiky, nikoliv jednu neomezenou blanket autoritu.

4. **INT-04-T04 — Rozebrat precedence a ukončení.** U exact grant vyhodnotit aktivní, expirovaný, neodpovídající a odvolaný stav; ověřit skutečné SQL a boundary chování při souběhu se standing policy. Explicitní revokaci nesmí širší policy obejít. Pokud legacy grant blokuje legitimní přechod, navrhnout explicitní owner-managed migraci s historií a konkrétním review, ne přepínač ignorovat granty.

5. **INT-04-T05 — Oddělit přijetí ceny od obchodní aktivace.** Prověřit Category/readiness závislost přes INT-03. Pokud cena nemůže být aktivní, navrhnout skutečný Pricing-owned pending koncept pouze pokud je potřebný a není již implementovaný. Uložený importní payload v Symmy není aktivní Price ani druhý cenový source of truth.

6. **INT-04-T06 — Popsat tenant tolerance a schvalovací výjimky.** Navrhnout cenové změny uvnitř schváleného scope automaticky; tenant může určit limity či typy změn k review. Doložit baseline pro porovnání, měnu, jednotku, efektivní interval, první cenu bez historie a hromadnou změnu. Nevymýšlet pevný procentní limit jako schválený požadavek.

7. **INT-04-T07 — Zachovat časové a source ordering invarianty.** Revidovaná či pozdě doručená cena nesmí překrýt novější autoritativní stav jen kvůli poslednímu HTTP requestu. Připravit kontrakt pro souběh policy změny a cenového zápisu, pro uncertain commit a pro originální receipt. Změna tenant tolerance nesmí zpětně přepsat historii již přijatých cen.

8. **INT-04-T08 — Připravit rollout a rozhodovací matici.** Oddělit existující kód po PR #1541, potřebné migrace/policy konfigurace, chybějící UI a skutečný nový feature návrh. Z dostupných již dodaných podkladů případně určit, zda demo používalo starý per-SKU model; jinak REPORTED_UNVERIFIED, bez přístupu či čekání na demo. Všechny zjištěné mezery přiřadit Pricing ownerovi; Symmy smí upravit jen svůj veřejný mapping a prezentaci skutečného výsledku.

## Návrhy defaultů a otevřená rozhodnutí

Návrh defaultu: automatický import cen ve výslovně pokrytém source scope; extra review pouze pro tenantem zvolenou obchodní výjimku. Alternativa je review všech cenových změn. Obě varianty zachovávají scope, source identity, aktuální právní/autorizační podmínky a skutečné owner validation.

PO rozhodne, zda tolerance zavést, kdo je spravuje, jak se řeší první cena bez srovnávacího základu a zda pending změna ovlivňuje veřejné čtení. Doporučení není schválení implementace. Tax/Assortment rozsah se tím neaktivuje a import ceny nevytváří zákaznické členství ani customer price-group assignment.

## Reálné E2E scénáře

- **INT-04-C01 — Nové SKU a základní cena pod standing policy.** **Stav: NOT_RUN.** Nové SKU bez exact-key grant získá skutečnou základní Price při platné NO_GROUP policy; zaznamenat owner receipt a úplný key.
- **INT-04-C02 — Oddělené base a group coverage.** **Stav: NOT_RUN.** Totéž SKU s list cenou projde příslušnou group policy, ale NO_GROUP policy sama nepovolí skupinovou cenu a ANY_PRICE_GROUP sama nepovolí základní cenu.
- **INT-04-C03 — Neznámý nebo nejednoznačný group code.** **Stav: NOT_RUN.** Unknown nebo ambiguous group code nevytvoří cenu v náhradní skupině; nesmí proběhnout Commerce assignment.
- **INT-04-C04 — Nesoulad úplného Price key.** **Stav: NOT_RUN.** Wrong currency, Unit, market, company, issuer nebo mapping version je odmítnuté bez aktivní ceny.
- **INT-04-C05 — Exact grant precedence a revokace.** **Stav: NOT_RUN.** Exact grant ukončený či nevyhovující a současně platná širší policy prokážou současnou precedence; revokace se nesmí obejít.
- **INT-04-C06 — Tenant tolerance a zachování aktivní ceny.** **Stav: NOT_RUN.** Tenant tolerance varianta v izolovaném prototypu/implementaci podrží překročení k review a ponechá původní aktivní cenu; bez implementace vykázat plánovaný důkaz, ne test pass.
- **INT-04-C07 — Ukončení policy před execution.** **Stav: NOT_RUN.** Policy se ukončí mezi admission a execution. Nová cena neprojde pod starou autoritou; již provedený efekt zůstane dohledatelný.
- **INT-04-C08 — Lost ACK Define nebo Revise.** **Stav: NOT_RUN.** Ztracená odpověď Define/Revise a restart workeru vedou k originálnímu receipt, nikoliv ke druhé ceně nebo druhé revizi.
- **INT-04-C09 — Samostatný redeploy cenových ownerů.** **Stav: NOT_RUN.** Nezávisle redeployovat Pricing a Price Group Catalog; Catalog import může zůstat úspěšný. Použít pouze kompatibilní veřejné kontrakty, žádný private DB fallback.
- **INT-04-C10 — Souběžné revize a negativní boundary kontrola.** **Stav: NOT_RUN.** Dvě souběžné policy změny nebo cenové revize zachovají owner invarianty; negativní cross-tenant a private-import kontrola neprojde.

## Dodávka a dokončení

Dodat source-authority rozhodovací tabulku, úplnou key/config matici, precedence důkazy, návrh tenant tolerance a pending workflow, rollout rozdíl a nativní E2E registry. CTRL-01 je jediný tvrdý auditní předpoklad. INT-01 poskytuje setup a INT-03 Catalog readiness handoff; audit může pokračovat s explicitně neověřeným vstupem.

Hotovo znamená konkrétní owner zadání a označené PO rozhodnutí, nikoliv nasazené změny. Nevyřešený rozdíl mezi codebase a demem uvést přímo. Nesmí vzniknout další paralelní Pricing autorita v integrační vrstvě ani administrativní uzavření původních owner issues bez jejich vlastních důkazů.

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

Canonical owner v této větvi: #16. [Závazný v2 manifest](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing-v2.json). 

Převzaté přesné coverage z #39 (nikoliv samostatné úkoly; načti `rows[].routes[].requirement` z v2):
- #57: `PRC-01-T01`, `PRC-01-T02`, `PRC-01-T03`, `PRC-01-T04`, `PRC-01-T05`, `PRC-01-T06`, `PRC-01-T07`, `PRC-01-C01`, `PRC-01-C02`, `PRC-01-C03`, `PRC-01-C04`, `PRC-01-C05`, `PRC-01-C06`

V tomto owner tasku proveď jednu canonical trace/fixture/execution a návrh opravy. Původní požadavky z #39 zůstávají závaznou coverage včetně dependency path, stage/lock/receipt a negative assertions; spoj s již připravenými lokálními leaf/cases. Explicitně zaznamenej COVERED_BY nebo unikátní assertion, exact evidence/owner/conditions a exportuj edges pro #41. Nikdo nesmí založit další worker pro importované ID ani opakovat již doložené assertion. Scope #253 a security zůstávají. 
