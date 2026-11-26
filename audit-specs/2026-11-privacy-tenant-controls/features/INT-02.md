<!-- ontos-privacy-tenant-controls:2026-11:INT-02 -->

**Závazné PO rozhodnutí DEC-23 — demo není closure gate:** Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.

**Parent:** [ROOT #12](https://github.com/TechsioCZ/ontos-analysis/issues/12)
**Pracovní větev:** [audit/2026-11-privacy-tenant-controls](https://github.com/TechsioCZ/ontos-analysis/tree/audit/2026-11-privacy-tenant-controls)
**Proces:** [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md)
**Stav auditního běhu:** NOT_STARTED. **Stav všech acceptance scénářů:** NOT_RUN.
**Evidence:** níže uvedené source reference jsou podklady ke specifikaci; nejsou výsledky E2E. Výsledky a odkazy na runtime důkazy se zapisují odděleně do evidence registry v task output adresáři.

## Závazné směrování repozitářů

- **Výstupní adresář:** `TechsioCZ/ontos-analysis:ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/INT-02/`; report.md, evidence registry a související podklady patří sem.

- **WORKING / OUTPUT:** TechsioCZ/ontos-analysis, v nové pracovní branch určené umbrella a CTRL-01. Veškeré návrhy, evidence registry a výsledky této práce patří sem.
- **SOURCE:** TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33 jako kontrolní baseline; aktuální read-only snapshot a jeho lokální mount poskytne CTRL-01. Ontos kód, konfiguraci, issues ani PR v rámci tohoto issue neměnit.

- Cesty app/... v evidence tabulkách jsou kvalifikované SOURCE lokátory. Chybějící app/ ve working repozitáři ontos-analysis není chybějící produktová implementace. Není-li source snapshot dostupný, označit přístupovou blokaci a nevymýšlet nález o absenci feature.
- Tvrdá závislost: CTRL-01 baseline. Ostatní handoff_dependencies jsou vstupy ke koordinaci, nikoliv zákaz zahájit tuto analýzu. Chybějící handoff označit explicitně a pokračovat v nezávislé práci.

## Problém, cíl a oprávněný rozsah

Zákaznický import není jeden zápis. Skládá Party, případnou Counterparty roli, Retail nebo Counterparty purchasing profil, kontakty, adresy, IČO a členství. Každá část může samostatně vyžadovat oprávnění a aktuální Privacy rozhodnutí. Úspěšné vytvoření Party proto neprokazuje dokončený customer import. Cílem je doložit, které kontroly jsou nutné, které opakují stejné business schválení a které představují chybějící konfiguraci nebo nesprávný přenos kontextu.

Toto issue provádí analýzu a připravuje implementační zadání v ontos-analysis. Ontos a jeho issues zůstávají pouze pro čtení. Žádné automatické spojování zákazníků, doplňování identity, obcházení Privacy, mazání dat ani přepisování ručních údajů není tímto zadáním schváleno. Navrhované tenant defaulty vyžadují výslovné rozhodnutí, pokud mění dosavadní produktový kontrakt.

## Ověřený výchozí stav a evidence

Baseline čtení: main 252697d09f4182e38005a2d9d6d722ae3f2e4c33. Autoritativní je aktuální Ontos; starší issue handoff je třeba porovnat s kódem.

| ID | Soubor a symbol | Doložená role |
|---|---|---|
| E1 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/persistence/symmy-customer-plan.ts`; buildSymmyCustomerPlan, enrolledSource | Plán vyžaduje company scope a operace podle PERSON/ORGANIZATION, kontaktů a adres. |
| E2 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/services/symmy-customer-intake-privacy.ts`; projectSymmyCustomerIntakeRequests, requireSymmyCustomerIntakePrivacy, processingTarget | Privacy preflight před přijetím nového osobního vstupu; existující a teprve vytvářené targety mají odlišnou projekci. |
| E3 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/symmy-integration/src/services/symmy-party-commerce-adapters.ts`; freshOwnerContext, currentIntentPrivacy, recoverWithOriginalCommand | Nová owner volání, další Privacy kontrola při price-group assignment a recovery originálního commandu. |
| E4 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/src/integrations/source-processing-eligibility.ts`; `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/src/profile-service-factory.ts` | Commerce používá vlastní source eligibility a owner proof. |
| E5 | `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/src/services/saved-address-source.service.ts`; `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/src/persistence/customer-group-membership-source-persistence.ts`; `TechsioCZ/ontos@252697d09f4182e38005a2d9d6d722ae3f2e4c33:app/verticals/commerce-customer-context/src/persistence/customer-profile-ico-persistence.ts` | Adresy, membership a IČO mají vlastní source/Privacy hranice. |

Související issues: [#1107](https://github.com/TechsioCZ/ontos/issues/1107), [#1125](https://github.com/TechsioCZ/ontos/issues/1125), [#1127](https://github.com/TechsioCZ/ontos/issues/1127), [#1128](https://github.com/TechsioCZ/ontos/issues/1128), [#1197](https://github.com/TechsioCZ/ontos/issues/1197), [#1316](https://github.com/TechsioCZ/ontos/issues/1316). [PR #1542](https://github.com/TechsioCZ/ontos/pull/1542) bylo při baseline otevřené a popisovalo standing Privacy authority a membership podle ERP ID. Před analýzou ověřit metadata a skutečný merge; návrh PR není chování main.

## Povinná matice microvertical vlastnictví

| Vlastník | Lokální autorita a lifecycle | Veřejná hranice |
|---|---|---|
| Party Registry | Party, identity matching, source korelace a kontaktní fakta | Party Actions/Reads a originální receipts. |
| Commerce Customer Context | Retail/Counterparty profily, kontextové IČO, uložené adresy, membership a price-group assignment | Vlastní profile/source Actions/Reads. |
| Privacy | Applicability a aktuální source-processing eligibility | Verzované eligibility rozhodnutí; owner je znovu ověřuje. |
| Symmy | Zdrojová route, plán závislostí, admission a job state | Přenos source faktů a orchestrace veřejných owner operací. |

Každý owner uchovává a mění vlastní konfiguraci i lifecycle dat a policy. Symmy nesmí rozhodovat matching, vytvořit profil zápisem do cizí DB nebo implementovat druhou Privacy politiku. Sdílená obrazovka může poskládat výsledek, nikoliv převzít ownership. U každého hraničního volání zaznamenat moduleId, entrypointKey, schemaVersion a kompatibilitu veřejného contract package; přímé private imports a shared-DB přístup jsou nepřípustné.

## Číslované realizační úkoly analýzy

1. **INT-02-T01 — Rozdělit zákaznické scénáře podle business významu.** Minimálně nový PERSON, existující PERSON, nová ORGANIZATION, existující ORGANIZATION, Retail profil, Counterparty profil a smíšený batch. Pro každý scénář uvést skutečné owner operace, jejich pořadí a závislost na výsledku předchozí operace. Nerozhodovat typ zákazníka podle přítomnosti emailu, názvu firmy nebo shodného IČO.

2. **INT-02-T02 — Sledovat identitu od zdroje po každý owner target.** Zapsat issuer, namespace, route, record ID, occurrence, revision, Party a profile refs. Rozlišit create, přesný source match, změnu, korekci a nejednoznačný match. Ověřit, že nový záznam není blokován požadavkem na existující vlastní target, a že změna zdrojového ID neobchází ochranu existující identity.

3. **INT-02-T03 — Zmapovat každé opakování Privacy kontroly.** Pro pre-admission, Party a Commerce uvést konkrétní request, účel, scope, target a čas. Určit, zda jde o oprávněnou aktuální kontrolu před odlišným efektem, nebo opakované lidské schválení stejného účelu. Standing authority a její změny vlastní PRIV-01; zde popsat pouze správný převod schváleného kontextu do owner volání.

4. **INT-02-T04 — Prověřit nově vytvořené owner reference.** Party vytvořená prvním efektem musí být předána profilu přes skutečný receipt; profil obdobně adrese a dalším závislostem. Ověřit company scope a povolené tenant-only hranice. Nevytvářet nové univerzální Customer ID, fake receipt ani náhradní identitu při nedostupném ownerovi.

5. **INT-02-T05 — Oddělit běžné firemní a osobní zpracování.** Organization business cesta nemá být prohlášena za automatickou výjimku všech firemních dat. Název společnosti, IČO, osobní kontakt a adresa mohou mít odlišné klasifikace. Zjistit, zda povolený běžný firemní efekt zbytečně čeká na osobní autoritu, a zároveň zda jeho exemption stojí na skutečném owner důkazu.

6. **INT-02-T06 — Definovat změnovou a source ownership matici.** Pro jméno, kontakty, adresy, IČO, skupiny a cenové skupiny určit význam chybějícího pole, null, prázdného seznamu a konkrétní změny. Rutinní update nesmí přepsat ruční nebo cizím zdrojem vlastněný údaj bez definované autority. IČO nesmí sloužit k automatickému sloučení profilů.

7. **INT-02-T07 — Prověřit membership a price-group assignment.** Oddělit vytvoření skupiny, přiřazení člena a přiřazení cenové skupiny. Zjistit, co main přijímá jako ERP customer ID a co vyžaduje předchozí korelaci. Kompletní snapshot má zvláštní význam a nelze jej libovolně rozdělit na nezávislé mutace; pravidla zpracování dávky a recovery patří INT-06.

8. **INT-02-T08 — Zachovat dílčí úspěch a přesný recovery.** Po úspěšné Party a neúspěšném profilu zobrazit oba výsledky a pokračovat jen v oprávněných zbývajících efektech. Neprovádět rollback cizího ownera ani nový create po ztracené odpovědi. Rozlišit nezpracovanou operaci, potvrzené odmítnutí a neurčitý výsledek původního commitu.

9. **INT-02-T09 — Připravit implementační kontrakt.** U každého blockeru doporučit jednu kategorii: nutná ochrana, tenant workflow volba, chybějící konfigurace, chyba scope/identity nebo špatná diagnostika. Uvést nejmenší potřebnou změnu a existující owner issue; nevytvářet paralelní Privacy engine ani nový onboardingový systém.

## Navržené chování a tenant volby

Návrh defaultu: povolený zdroj automaticky vytváří a aktualizuje běžná zákaznická data v předem schváleném rozsahu. Jednotlivé aktuální technické kontroly zůstávají automatické. Ruční review se vyžádá pro nejednoznačnou identitu, nový účel nebo tenantem vybrané změny.

Možné tenant volby: importovat kontakty/adresy/IČO; povolit create versus update; schvalovat jen změny vybraných polí; upřednostnit zdroj pouze u výslovně source-owned údajů. Alternativou je ruční review všech změn, s přiznaným dopadem na provoz. Žádná varianta nesmí znamenat ignorování aktuálního zákazu, slučování podle emailu či IČO nebo domýšlení účelu adresy.

PO rozhodnutí: které běžné změny mají být automatické, které vyžadují review a jak se řeší konflikt ruční versus zdrojové správy. Tyto body nesmějí být tiše vydávány za již schválené preference.

## Reálné E2E důkazy

- **INT-02-C01 — První PERSON a všechny závislé efekty.** **Stav: NOT_RUN.** První oprávněný PERSON vytvoří Party, Retail profil, kontakt a adresu přes skutečné owner API bez ručního schvalování každého child efektu; doložit každou identitu a receipt.
- **INT-02-C02 — První ORGANIZATION a klasifikace údajů.** **Stav: NOT_RUN.** První ORGANIZATION vytvoří Party, Counterparty roli a purchasing profil; samostatně otestovat čistě firemní IČO a osobní kontaktní údaj.
- **INT-02-C03 — Stabilní identita a změněná source revize.** **Stav: NOT_RUN.** Stejný zdrojový záznam s novou legitimní revizí aktualizuje správný target, nevytvoří novou Party. Stejný email jiného issueru se nesloučí.
- **INT-02-C04 — Chybějící scope a nejednoznačná identita.** **Stav: NOT_RUN.** Chybějící company scope, nejednoznačná Party a owner proof mismatch vedou k pravdivému odmítnutí bez náhradního create.
- **INT-02-C05 — Party success a nedostupný profil owner.** **Stav: NOT_RUN.** Party commitne, profil owner vypadne. Výsledek zachová Party úspěch; restart a recovery nevytvoří duplikát.
- **INT-02-C06 — Ukončená Privacy autorita před dalším efektem.** **Stav: NOT_RUN.** Privacy autorita skončí po admission a před adresou. Nové nepovolené efekty se zastaví, originální receipts zůstanou pravdivé; nelze použít starou gateway assertion.
- **INT-02-C07 — Souběžné dávky stejného zákazníka.** **Stav: NOT_RUN.** Současně běží dvě dávky stejného zákazníka. Prokázat source ordering, identity a absenci dvou Current profilů či dvojího kontaktu.
- **INT-02-C08 — Source snapshot respektuje ruční membership.** **Stav: NOT_RUN.** Ruční membership přežije zdrojový complete snapshot, pokud mu tento zdroj nevlastní změnovou autoritu. Neúplný seznam nic implicitně neukončuje.
- **INT-02-C09 — Samostatná price-group assignment autorita.** **Stav: NOT_RUN.** Price-group assignment a jeho recovery prochází vlastní aktuální autoritou; existence customer a group sama neznamená povolený assignment.
- **INT-02-C10 — Exact retry a změněný intent.** **Stav: NOT_RUN.** Porovnat first import, update, exact retry a changed-intent retry; výsledky musí odpovídat skutečně provedeným efektům.
- **INT-02-C11 — Samostatný redeploy ownerů a veřejné kontrakty.** **Stav: NOT_RUN.** Samostatně restartovat/redeployovat Party, Customer Context a Privacy mezi owner efekty. Kompatibilní veřejné receipts musí umožnit bezpečné pokračování bez přímého přístupu do jejich databází; nekompatibilní kontrakt skončí explicitní nedostupností. Negativní test cizího scope a nepublikovaného owner endpointu nic nezapíše.

## Dodávka a dokončení

Výstup obsahuje mapu owner řetězce, tabulku všech kontrol, identit a field semantics, klasifikovaný seznam blockerů, návrh tenant voleb a E2E evidence registry. INT-01 dodává setup; PRIV-01 standing Privacy kontrakt; INT-06 dávkové výsledky a recovery. Společné zobrazování chyb odkazuje na diagnostickou větev umbrella.

Akceptace tohoto analytického issue vyžaduje přesné rozlišení doloženého main, neověřeného demo chování a navržených změn. Nativní ověření nesmí být nahrazeno mockem, zeleným unit testem ani synteticky přiděleným schválením. Pokud se scénář nedá spustit, uvést konkrétní chybějící runtime autoritu a způsob pozdějšího důkazu.

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

Canonical owner v této větvi: #14. [Závazný v2 manifest](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing-v2.json). 

Převzaté přesné coverage z #39 (nikoliv samostatné úkoly; načti `rows[].routes[].requirement` z v2):
- #43: `ID-01-T01`, `ID-01-T02`, `ID-01-T04`, `ID-01-T05`, `ID-01-T06`, `ID-01-C01`, `ID-01-C02`, `ID-01-C03`, `ID-01-C06`
- #44: `ID-02-T01`, `ID-02-T03`, `ID-02-T04`, `ID-02-T06`, `ID-02-C01`, `ID-02-C02`, `ID-02-C03`, `ID-02-C05`
- #45: `ID-03-T01`, `ID-03-T02`, `ID-03-T03`, `ID-03-T05`, `ID-03-T06`, `ID-03-T07`, `ID-03-C01`, `ID-03-C02`, `ID-03-C03`, `ID-03-C04`, `ID-03-C05`, `ID-03-C06`
- #46: `ID-04-T01`, `ID-04-T02`, `ID-04-T03`, `ID-04-T05`, `ID-04-T06`, `ID-04-T07`, `ID-04-C01`, `ID-04-C02`, `ID-04-C04`, `ID-04-C06`

V tomto owner tasku proveď jednu canonical trace/fixture/execution a návrh opravy. Původní požadavky z #39 zůstávají závaznou coverage včetně dependency path, stage/lock/receipt a negative assertions; spoj s již připravenými lokálními leaf/cases. Explicitně zaznamenej COVERED_BY nebo unikátní assertion, exact evidence/owner/conditions a exportuj edges pro #41. Nikdo nesmí založit další worker pro importované ID ani opakovat již doložené assertion. Scope #253 a security zůstávají. 
