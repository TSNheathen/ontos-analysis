<!-- ontos-privacy-tenant-controls:2026-11:PRIV-05 -->

**Závazné PO rozhodnutí DEC-23 — demo není closure gate:** Agenti nebudou mít přístup k externímu dev/QA demu. Nepožadovat přístup, nepokoušet se o přihlášení, nečekat na demo ani na jeho testy. Provedené či neprovedené testování na demu samo o sobě není blocker pro uzavření implementovaných issues v `TechsioCZ/ontos`; closure posuzovat podle splnění jejich aktivního scope, acceptance a požadované evidence v Ontos. Demo-only validaci evidovat odděleně jako `NOT_RUN` (`NO_AGENT_ACCESS`, `closure_blocker=false`) nebo jako doloženou externí evidenci; neověřená hlášení jsou `REPORTED_UNVERIFIED`. Absence dema neznamená PASS ani prominutí povinných Ontos testů; skutečná doložená chyba či chybějící povinný důkaz v Ontos zůstává relevantní blocker. Audit pouze doporučuje closure, nemění Ontos ani jeho issue state.

# PRIV-05 — Retence, Legal Hold a recovery: tenant governance bez univerzálního four-eyes a bez nového automatického mazání

Parent: [umbrella #12](https://github.com/TechsioCZ/ontos-analysis/issues/12). Závazný [PROCESS.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/PROCESS.md). Specifikace: [features/PRIV-05.md](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/features/PRIV-05.md).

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

## 1. Výchozí model a skutečný problém

[Privacy context](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/docs/contexts/privacy/CONTEXT.md) výslovně říká, že Retention Rule Authority, Exception Authority a Legal Hold Authority jsou odlišné odpovědnosti, které samy nevyžadují různé osoby ani univerzální four-eyes pravidlo. Tuto hranici zachovat. Pokud UI nebo tenant role vyžadují dalšího člověka při každém běžném kroku pouze kvůli názvům těchto rolí, jde o kandidáta pro odstranění nadbytečné friction, ne požadavek původního modelu.

[record-retention-exception.action.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/actions/record-retention-exception.action.ts) používá `resolveRetentionExceptionGovernance` a `validateRetentionProtection`; [record-legal-hold.action.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/actions/record-legal-hold.action.ts) má samostatnou `resolveLegalHoldGovernance`. [record-disposition-decision.action.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/actions/record-disposition-decision.action.ts) rozlišuje authoritative evaluation a rozhodnutí. [dispatch-privacy-measure.action.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/actions/dispatch-privacy-measure.action.ts) vytváří owner handoff/outbox, nepředstírá, že zápis rozhodnutí sám smazal data jiného ownera.

[measure-execution-eligibility.service.ts](https://github.com/TechsioCZ/ontos/blob/252697d09f4182e38005a2d9d6d722ae3f2e4c33/app/verticals/privacy/src/services/measure-execution-eligibility.service.ts) obsahuje `evaluateMeasureExecutionEligibility` a kvalifikaci obsahu. Prověřit, zda guardy odpovídají skutečnému scope a zda nezastavují nezávislé operace pouze kvůli širokému person-level markeru. Nepředpokládat konkrétní incident; jde o auditní hypotézu.

## 2. Cíl a explicitní zákaz destruktivního rozšíření

Oddělit čtyři různé fáze: **schválení pravidla → opakované vyhodnocení → rozhodnutí o konkrétním opatření → skutečné owner provedení a výsledek**. Schválení pravidla nemá znamenat nové lidské schválení každého neškodného vyhodnocení. Výsledek vyhodnocení ale není volný mandát k destrukci.

**Tento issue nesmí přidat ani aktivovat automatické mazání, anonymizaci, rušení historie či jinou destruktivní automatizaci.** Expirace výjimky, ukončení Legal Hold, vypršení retenční doby nebo přepnutí tenant nastavení samo nesmí spustit nový destructive effect. V tomto běhu se nic nemaže, nepřepisuje a nemigruje. Návrh potřebné budoucí opravy musí být oddělený, konkrétní a reviewovatelný.

Tenant může nastavit odpovědné role, kdo připravuje a schvaluje retenční pravidla, zda je pro konkrétní vysoce dopadové opatření vyžadován další člověk, a jak se revidují legitimní výjimky/holds. Nemůže přepínačem obejít applicable obligations nebo aktivní Legal Hold. Délky retence, review intervaly ani retry limity agent nedoplňuje číslem bez podkladu. Požadovat skutečný inventář existujících pravidel a jejich autorit.

Doporučený default k ověření: automaticky provést pouze existující podporované nedestruktivní vyhodnocení a připravit vysvětlitelný výsledek. Konkrétní destructive execution zůstává oddělená explicitně oprávněná cesta. Dvoučlenné review lze cílit na hromadné či obtížně vratné zásahy, změny pravidel a některé releases, ne plošně na každý read nebo evidence update.

## 3. Role, data a invariants

| Role | Doménový úkon | Co role nedává |
|---|---|---|
| Retention Rule Authority | Schválit pravidlo a jeho platný rozsah | Právo měnit cizí canonical data |
| Exception Authority | Posoudit legitimní scoped výjimku | Možnost zastřít právně povinné opatření |
| Legal Hold Authority | Založit/revidovat/uvolnit skutečný hold | Automatickou blanket restrikci celé osoby |
| Oprávněný operátor/workload | Vyhodnotit nebo provést povolenou konkrétní fázi | Implicitní přeskakování jiných fází |
| Owner osobních dat | Provést svou podporovanou operaci a doložit výsledek | Změnit Privacy decision nebo cizí owner data |

Zachovat původní retention start, applicable rule version a historické důvody. Import/retry/restore nezačne novou retenční dobu. `RESTRICT` disposition, Processing Restriction a Consent withdrawal jsou různé fakty. Uvolnění jednoho neobnoví ostatní oprávnění. Historická immutable evidence není povolení uchovávat všechny payloady neomezeně. Současně musí protective evidence zůstat použitelná pro relevantní staré zdroje podle jejího vlastního doloženého lifecycle.

Anti-resurrection ochrana se vztahuje na doloženě odstraněný/anonymizovaný/omezený obsah a jeho skutečné source vazby. Partial outcome nesmí vytvořit falešnou ochranu nebo fake success pro celý resource. Nový legitimní source input a platný podklad se odlišují od staré kopie; nový grant sám neopravňuje obnovit starý backup. Nezávislý scope B nemá být zablokován jen proto, že v A proběhlo opatření.

## 3a. Povinné oddělení microvertical owners

| Microvertical / infrastruktura | Vlastní doménová fakta, konfigurace a rozhodnutí | Veřejný handoff |
|---|---|---|
| Privacy | Retention pravidla/rozhodnutí, výjimky, Legal Holds, measures a vlastní protective evidence | Scoped decision/handoff a Current execution eligibility |
| Data owner každého obsahu | Canonical stored data, fyzické nebo doménové provedení podporovaného opatření, vlastní outcome | Public execution/outcome; Privacy nikdy neprovádí přímý DELETE cizí tabulky |
| Integration / recovery owner | Původní source a technický replay/restore job | Získá current protection/eligibility a respektuje owner boundaries |
| Search / projection owner | Vlastní rebuildable read model | Owner-governed index/update/remove kontrakt; index není nový master |
| Core / evidence infrastruktura | Obecný audit/artifact a runtime mechanismus | Bez univerzálního retenčního/hold/delete business enginu |

Tenant konfigurace zůstane u příslušného domain ownera. Koordinace Retention Decision s owner execution nesmí vzniknout shared SQL transakcí ani soukromým importem owner repository. U každého opatření doložit dvě nezávislé identity: rozhodnutí Privacy a skutečný owner commit/outcome. Prokázat independent deployment, izolované DB přístupy a typed failure při nedostupnosti; žádná mezera se nevyplní přímou destrukcí. Outbox/reconciliation nesmějí fiktivně rollbackovat již potvrzený cizí účinek.

## 4. Konkrétní práce pro harness

1. **PRIV-05-T01 — Inventarizovat retention fáze a authority.** Inventarizovat `TechsioCZ/ontos:app/verticals/privacy/src/actions/upsert-retention-rule.action.ts`, `TechsioCZ/ontos:app/verticals/privacy/src/actions/retention-rule-governance-authority.ts`, `TechsioCZ/ontos:app/verticals/privacy/src/actions/enqueue-retention-evaluation.action.ts`, `TechsioCZ/ontos:app/verticals/privacy/src/actions/privacy-retention-disposition-authority.ts` a jejich bindingy. Označit existující automatické vyhodnocení versus skutečné destructive execution, default active/inactive a chybějící authority.
2. **PRIV-05-T02 — Odlišit responsibility od počtu schvalovatelů.** Trasovat `resolveRetentionExceptionGovernance`, `resolveLegalHoldGovernance`, `validateRetentionProtection` a native persistence. Pro každý krok uvést business authority, Core Permission, skutečný lidský approval a automatické invarianty; žádné vynucení více osob odvozené jen z rozdílných rolí.
3. **PRIV-05-T03 — Doložit disposition decision a currentness.** U `recordDispositionDecisionFromAuthoritativeEvaluation` a `validateDispositionDecisionAuthorityResult` doložit přesný zdroj facts, scope, čas a references. Připravit mapu, co se má při změně hold/rule/restriction přehodnotit před owner boundary a co zůstává historicky pravdivé.
4. **PRIV-05-T04 — Zmapovat veřejné owner execution řetězce.** Trasovat dispatch → owner receiving → owner transaction → outcome → Privacy reconciliation. Pro každý dostupný owner uvést jeho veřejný kontrakt a podporované measures. Pokud owner danou operaci neumí, neřešit to přímým SQL z Privacy ani novým univerzálním delete enginem.
5. **PRIV-05-T05 — Prověřit hold a retry při execution.** Prověřit `evaluateMeasureExecutionEligibility`, exact content qualification a admitted dispatch identity. Ověřit hold vzniklý po naplánování, release před retry, concurrent owner completion a operation timeout po možném commit. Bez skutečného outcome nelze označit SUCCEEDED ani slepě opakovat.
6. **PRIV-05-T06 — Doložit přesnou anti-resurrection ochranu.** Prověřit `TechsioCZ/ontos:app/verticals/privacy/shared/domain/anti-resurrection.ts`, `TechsioCZ/ontos:app/verticals/privacy/src/actions/record-anti-resurrection-protection.action.ts` a source-processing `readSourceProtections`. Doložit propojení SOURCE_ASSERTED/admitted Subject/target, aliases, source record changes a nové legitimní vstupy. Změna source identifieru nesmí ochranu obejít.
7. **PRIV-05-T07 — Vymezit restore a projection kontrakt.** Vymezit restore/replay/projection/search kontrakt podle [Ontos #605](https://github.com/TechsioCZ/ontos/issues/605). Obnovené bytes nejsou oprávnění je běžně číst/publikovat. Bez post-backup authority má zůstat přesně vymezený blocked stav, nikoli univerzální odstavení nesouvisejících dat.
8. **PRIV-05-T08 — Navrhnout tenant governance bez destruktivní aktivace.** Navrhnout tenant nastavení a migrační review bez jeho provedení. Uvést které choices mohou být tenant policy, které mají mandatory legal/business limit, a které jsou pevné integrity invarianty. Vytvořit guard, že žádná konfigurace bez explicitního execution postupu nepřidá automatickou destrukci.

9. **PRIV-05-T09 — Prokázat oddělení Privacy decision a owner mutation.** Prokázat oddělení Privacy rozhodnutí a vlastního owner execution/commit. Doložit public contracts, oddělené DB identity a nezávislé kompatibilní nasazení; žádný unavailable owner nesmí být nahrazen přímým DELETE/UPDATE nebo sdílenou transakcí. Vše pouze analyticky nebo bezpečným nedestruktivním izolovaným důkazem.

## 5. Povinné E2E scénáře

| Case ID | Scénář | Požadovaný důkaz | Výchozí result |
|---|---|---|---|
| **PRIV-05-C01** | Opakované nedestruktivní vyhodnocení schváleného pravidla | Bez nového lidského approval pouze kvůli opakování, bez změny owner dat | NOT_RUN |
| **PRIV-05-C02** | Jedna oprávněná osoba má více responsibility rolí | Operace se posoudí podle konkrétních práv/policy, ne podle povinného počtu osob | NOT_RUN |
| **PRIV-05-C03** | Tenant zapne další review konkrétního opatření | Review se uplatní jen na deklarovaný krok; neuděluje chybějící Permission | NOT_RUN |
| **PRIV-05-C04** | Nový Legal Hold před execution | Relevantní destructive boundary je zastavena; dřívější plán není výjimkou | NOT_RUN |
| **PRIV-05-C05** | Hold release / exception expiry | Nenastane automatické mazání ani automatické obnovení Consent | NOT_RUN |
| **PRIV-05-C06** | Partial owner outcome | Chrání a vykazuje pouze doložený scope; zbytek je pravdivě nehotový | NOT_RUN |
| **PRIV-05-C07** | Timeout po možném owner commit | Reconciliation před retry; žádný duplicitní effect | NOT_RUN |
| **PRIV-05-C08** | Stará kopie po DELETE/ANONYMIZE | Neobnoví chráněný obsah ani s novým technickým source ID | NOT_RUN |
| **PRIV-05-C09** | Nový legitimní source input | Samostatně posouzený přesný use; nezneužije starou chráněnou kopii | NOT_RUN |
| **PRIV-05-C10** | Scope A chráněný, nezávislý B přípustný | Žádný blanket zákaz B ani rozšíření opatření na B | NOT_RUN |
| **PRIV-05-C11** | Restore se starými protective metadata | Nepředstírá, že novější ochrana neexistuje; nezveřejní dotčený obsah | NOT_RUN |
| **PRIV-05-C12** | Retention config změna a retry | Zachová původní start/history; nevznikne nová číselná policy od agenta | NOT_RUN |
| **PRIV-05-C13** | Oddělené Privacy rozhodnutí a data owner runtime | Decision/handoff nejsou cizí mutation; public contract a oddělené credentials jsou doloženy bez destructive testu | NOT_RUN |
| **PRIV-05-C14** | Owner unavailable při připraveném opatření | Žádná přímá destrukce ani private fallback, pravdivý retry/reconciliation a zachované nesouvisející scopes | NOT_RUN |


```gherkin
Feature: Retenční governance bez skryté destruktivní automatizace
  Scenario: Konec výjimky sám nemaže data
    Given existuje časově omezená retenční výjimka pro scope S
    When výjimka přestane být účinná
    Then může vzniknout nové nedestruktivní vyhodnocení S
    And owner data nejsou automaticky smazána ani anonymizována
    And případné opatření vyžaduje vlastní podporovanou explicitní cestu

  Scenario: Replay neobnoví prokazatelně odstraněný obsah
    Given owner doložil odstranění konkrétního obsahu A
    When integrace znovu předá jeho starou kopii
    Then ochrana zůstane účinná přes odpovídající source vazby
    And nezávislý přípustný obsah B není označen za odstraněný
```

## 6. Výstupy a návaznosti

Odevzdat owner/measure coverage matrix, všechny skutečné authority/read/write boundaries, návrh tenant governance, přesné false-positive hypotézy, E2E plán a seznam zachovaných destructive guardů. Nespouštět produkční opatření pro získání důkazu; použít pouze povolené izolované prostředí a testovací data. Bez takového prostředí označit execution scénáře `NOT_RUN` a dodat přesné předpoklady.

Vazby: [#585–#594](https://github.com/TechsioCZ/ontos/issues/585), [#600–#605](https://github.com/TechsioCZ/ontos/issues/600), [#1258](https://github.com/TechsioCZ/ontos/issues/1258) pro bounded completion při drain. PRIV-01 vlastní příjem source processing, PRIV-04 dočasné DSR výstupy jako consumer, PRIV-06 wiring. Žádné vytvoření centrálního storage masteru, shared business transaction či Core retention policy enginu. Tento issue uzavřít až se samostatně označenými doloženými závěry, návrhy a neprovedenými testy.

## 7. Přesný výstup a kontrola dokončení

Výstupní adresář v pracovní větvi: `TechsioCZ/ontos-analysis:ontos-analysis-output-2026-11-privacy-tenant-controls/runs/<run_id>/tasks/PRIV-05/`. Zde uložit `findings.md` (doložené závěry a oddělené hypotézy), `owner-contracts.json` (fakta/config/decisions a veřejné handoffy jednotlivých microverticals), `acceptance-matrix.json` (všechny níže identifikované case IDs a status), `evidence-index.json` (SHA, bezpečný source reference, test/run nebo NOT_RUN důvod) a `remediation-design.md` (nejmenší konkrétní návrh bez vykonání změny Ontos). Použít méně souborů jen při zachování všech těchto rozlišitelných výstupů a dohledatelnosti.

Pokrytí tohoto child: **9 leaf tasks** `PRIV-05-T01` až `PRIV-05-T09` a **14 acceptance cases** `PRIV-05-C01` až `PRIV-05-C14`. Každý task má výstup/evidence, každý case výsledek `PASS`, `FAIL`, `NOT_RUN` nebo `BLOCKED` s odůvodněním; žádný nenahrazovat pouhým seznamem názvů testů. Test bez skutečné public owner boundary označit přesným omezením. Před uzavřením porovnat zdrojový SHA a novější změny, vyřešit duplicity se stávajícími Ontos issues a zkontrolovat, že nebyl proveden žádný zápis do informačního repozitáře.

Jediná tvrdá závislost: **CTRL-01 — baseline a přístupové hranice**. Všechny ostatní feature/Core/Integration/diagnostic odkazy jsou neblokující handoff references; konkrétní neprovedený integrační test má svůj vlastní upstream důvod. Nevytvářet kruhovou blokaci celých analytických children.

## ZÁVAZNÉ cross-audit routing v2 — 2026-11-26

Canonical owner v této větvi: #31. [Závazný v2 manifest](https://github.com/TechsioCZ/ontos-analysis/blob/audit/2026-11-privacy-tenant-controls/audit-specs/2026-11-privacy-tenant-controls/control/cross-audit-routing-v2.json). 

Převzaté přesné coverage z #39 (nikoliv samostatné úkoly; načti `rows[].routes[].requirement` z v2):
- #93: `PRIV-02-T03`, `PRIV-02-T04`, `PRIV-02-T06`, `PRIV-02-T07`, `PRIV-02-C02`, `PRIV-02-C03`, `PRIV-02-C04`, `PRIV-02-C06`

V tomto owner tasku proveď jednu canonical trace/fixture/execution a návrh opravy. Původní požadavky z #39 zůstávají závaznou coverage včetně dependency path, stage/lock/receipt a negative assertions; spoj s již připravenými lokálními leaf/cases. Explicitně zaznamenej COVERED_BY nebo unikátní assertion, exact evidence/owner/conditions a exportuj edges pro #41. Nikdo nesmí založit další worker pro importované ID ani opakovat již doložené assertion. Scope #253 a security zůstávají. 
