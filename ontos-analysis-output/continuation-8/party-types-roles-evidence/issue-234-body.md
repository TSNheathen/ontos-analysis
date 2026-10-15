## GOLD — domain-modeling reviewed

### A. Executive summary

`BUSINESS_PARTNER` se ve V1 **nepersistuje jako production Counterparty Role Type**.

Důvod je doménový: samotný `Counterparty` už v OntOS znamená Party v commercial/contractual relationship s konkrétní managed Legal Entity. Pokud by `BUSINESS_PARTNER` znamenal pouze „máme s touto Party business vztah“, nepřidává žádný nový canonical fact a pouze duplikuje Counterparty context.

Taková generic role by navíc rychle fungovala jako neurčitý fallback pro odlišné use-cases typu reseller, distributor, strategic partner nebo channel partner. Tím by zhoršila ubiquitous language a obešla governance Counterparty Role Types.

Proto platí:

- samotná existence Counterparty nezakládá BUSINESS_PARTNER,
- absence CUSTOMER nebo SUPPLIER nezakládá BUSINESS_PARTNER,
- legacy/provider `business partner` classification je pouze evidence, ne canonical target role,
- konkrétní budoucí partner-like use-case musí projít vlastní domain discovery a dostat přesný canonical název, business semantics, lifecycle a ownera.

BUSINESS_PARTNER není globální Party classification, Party Relationship Type ani authorization role.

### B. Business cíl

Zabránit vzniku redundantní nebo vágní Counterparty Role, která by:

- duplikovala význam Counterparty,
- směšovala odlišné business relationships pod jeden label,
- sloužila jako generic fallback pro nepochopené use-cases,
- komplikovala lifecycle, reporting a testovatelnost,
- nebo obcházela řízený Role Type katalog.

Cílem je, aby každý production Counterparty Role Type tvrdil konkrétní samostatný business fact.

### C. Aktéři

- **Counterparty** — canonical commercial/contractual context Party vůči managed Legal Entity.
- **Party Registry** — owner Counterparty a Counterparty Roles ve svém scope.
- **Product/domain owner** — rozhoduje význam a readiness nových Role Types.
- **Consuming business domain** — přináší konkrétní nový partner-like use-case.
- **Authorization domain** — samostatně vlastní Principal permissions.

### D. Scope

Do tohoto issue patří:

- rozhodnutí BUSINESS_PARTNER ve V1 nepersistovat,
- rozlišení Counterparty versus Counterparty Role,
- zákaz generic partner fallbacku,
- governance budoucích partner-like Role Types,
- požadavek na přesný canonical business význam.

### E. Mimo scope

Toto issue neřeší:

- definici `DISTRIBUTOR`,
- definici `RESELLER`,
- definici strategic/channel partnership bez konkrétního requirementu,
- generic business classification,
- Party Relationship Types,
- Principal authorization,
- globální Party category,
- technickou reprezentaci Role Type katalogu.

### F. Business pravidla

1. `BUSINESS_PARTNER` není V1 production Counterparty Role Type.
2. BUSINESS_PARTNER se nesmí automaticky vytvářet pro každou Counterparty.
3. Samotná existence Counterparty už znamená commercial/contractual relationship Party s konkrétní managed Legal Entity.
4. BUSINESS_PARTNER nesmí pouze opakovat tento Counterparty význam.
5. BUSINESS_PARTNER nesmí znamenat generic „máme s touto Party business vztah“.
6. BUSINESS_PARTNER nesmí být fallback pro Counterparty, která není CUSTOMER ani SUPPLIER.
7. Absence CUSTOMER nebo SUPPLIER není důvodem přidat BUSINESS_PARTNER.
8. Counterparty může legitimně existovat bez další BUSINESS_PARTNER role.
9. BUSINESS_PARTNER nesmí fungovat jako `OTHER` pro Counterparty Role katalog.
10. Free-text explanation nesmí z BUSINESS_PARTNER udělat production extensibility mechanismus.
11. Legacy/source value typu `business partner` je pouze evidence a nesmí se automaticky mapovat na canonical BUSINESS_PARTNER role.
12. Provider-specific partner classification sama není canonical Role Type.
13. BUSINESS_PARTNER není globální Party classification.
14. BUSINESS_PARTNER není Party Relationship Type.
15. BUSINESS_PARTNER není Principal/RBAC role ani authorization grant.
16. Pokud business potřebuje specifický role fact typu distributor, reseller nebo jiný partner-like význam, musí být tento fact nejprve přesně definován.
17. Budoucí nový Role Type musí mít explicitní canonical název.
18. Musí mít explicitní business semantics odlišnou od samotného Counterparty contextu.
19. Musí být jasné, jak se liší od již podporovaných Role Types.
20. Musí mít create/end preconditions.
21. Musí mít validity a provenance semantics.
22. Musí mít potvrzeného canonical ownera.
23. Musí být ověřena boundary vůči Party Relationship Types a authorization.
24. Teprve potom může nový Role Type vstoupit do production katalogu.
25. Konkrétní future use-case se nesmí předem ukládat jako BUSINESS_PARTNER jen proto, že přesnější terminology zatím neznáme.

### G. Klíčové výjimky a hraniční situace

**ACME je Counterparty, ale není CUSTOMER ani SUPPLIER** — nemusí mít žádnou další role; BUSINESS_PARTNER se nepřidává jako výplň.

**ACME je v business řeči označena jako „obchodní partner“** — presentation wording samo nevytváří canonical Role Type.

**ACME je strategický partner** — nejprve musí být definováno, jaký konkrétní business fact „strategic partner“ znamená a kdo jej vlastní.

**ACME je reseller** — pokud jde o významný canonical fact, má vzniknout samostatné reseller discovery/type, nikoli generic BUSINESS_PARTNER.

**Legacy systém používá `BusinessPartner=true`** — legacy flag je pouze evidence a nesmí automaticky vytvořit production role.

**Provider vrátí partner category** — provider taxonomy sama neurčuje canonical Counterparty Role.

**UI chce zobrazit text „business partner“** — presentation label nemusí odpovídat persisted canonical role stejného názvu.

### H. Akceptační kritéria

- V1 production katalog neobsahuje BUSINESS_PARTNER.
- Existence Counterparty automaticky nevytváří generic partner role.
- Counterparty bez CUSTOMER/SUPPLIER nemusí mít jinou role.
- BUSINESS_PARTNER není fallback ani `OTHER` role.
- Legacy/provider partner classification se nepřevádí automaticky na production Role Type.
- Presentation wording „business partner“ samo canonical role nevytváří.
- Konkrétní budoucí partner use-case musí dostat explicitní vlastní semantics, lifecycle, provenance a ownera.
- BUSINESS_PARTNER nikdy nevytváří authorization semantics.

### I. BDD scénáře v Gherkinu

```gherkin
Feature: BUSINESS_PARTNER Role Governance

  Rule: BUSINESS_PARTNER není production Counterparty Role

    Scenario: Counterparty má pouze obecný obchodní vztah
      Given existuje Counterparty mezi ACME a Legal Entity A
      And neexistuje žádný další explicitní role-specific business fact
      When se vyhodnocují Counterparty Roles
      Then BUSINESS_PARTNER nesmí být vytvořen pouze z existence Counterparty

  Rule: Absence známých rolí nevytváří generic partner role

    Scenario: Counterparty není CUSTOMER ani SUPPLIER
      Given ACME je Counterparty
      And ACME nemá CUSTOMER
      And ACME nemá SUPPLIER
      When se Role Type katalog vyhodnotí
      Then systém nesmí automaticky přiřadit BUSINESS_PARTNER

  Rule: Legacy partner flag není canonical role

    Scenario: Legacy source označuje ACME jako business partner
      Given external source obsahuje generic business partner classification
      But přesná canonical role semantics nejsou známé
      When se data mapují do OntOS
      Then BUSINESS_PARTNER nesmí automaticky vzniknout jako production Counterparty Role

  Rule: Přesný use-case vyžaduje přesný canonical term

    Scenario: Business potřebuje evidovat reseller roli
      Given konkrétní use-case popisuje reseller business fact
      When se připravuje canonical Counterparty Role
      Then musí nejprve projít samostatným domain discovery
      And nesmí být uložen jako BUSINESS_PARTNER pouze proto, že přesnější type zatím neexistuje

  Rule: Presentation wording není canonical role

    Scenario: UI označuje Counterparty jako obchodního partnera
      Given UI používá obecný text „business partner“
      But neexistuje samostatný canonical role-specific fact
      When se canonical Counterparty state vyhodnotí
      Then presentation wording nesmí vytvořit BUSINESS_PARTNER role

  Rule: BUSINESS_PARTNER není authorization

    Scenario: Business označuje Party jako partnera
      Given existuje Counterparty relationship
      When se posuzují systémová oprávnění Principalu
      Then generic partner význam nesmí vytvářet permission
```

### J. Explicitní hypotézy

Žádná hypotéza neblokuje GOLD.

`BUSINESS_PARTNER` může zůstat jako planning issue dokumentující explicitní rozhodnutí, že generic role nepatří do production katalogu. Budoucí `DISTRIBUTOR`, `RESELLER` nebo jiný partner-like Role Type zde nejsou požadavkem; vzniknou pouze tehdy, pokud konkrétní business discovery prokáže samostatný canonical fact.

## Implementační oprava

`BUSINESS_PARTNER` se ve V1 neimplementuje ani nepersistuje.

- Samotná `Counterparty` už znamená commercial/contractual relationship Party s konkrétní Legal Entity. Generic partner role nepřidává nový canonical fact.
- Absence CUSTOMER/SUPPLIER nesmí automaticky vytvořit BUSINESS_PARTNER; Counterparty může legitimně existovat bez current role.
- Legacy/provider flag nebo obecný UI label „business partner“ je pouze source/presentation evidence, ne produkční Role Type.
- Distributor, reseller, franchise nebo strategic/channel partner jsou odlišné možné use-cases. Každý případný nový type musí dostat vlastní přesný název, ownera, preconditions, lifecycle, provenance a authorization boundary.
- Nepřidávat enum, tabulkovou hodnotu, manifest entry, search filter ani UI option BUSINESS_PARTNER.
- Tento issue má zůstat rozhodovacím záznamem odmítnutého generic type, ne vývojovým deliverablem.

V1 cutline a slovník opravuje PR #313.
