## GOLD — domain-modeling reviewed

### A. Executive summary

`ROLE_TYPES` je řízený katalog canonical business rolí Counterparty vůči jedné konkrétní managed Legal Entity. Role patří Counterparty contextu, nikoli samotné Party, a nikdy sama nepředstavuje Principal/RBAC roli ani authorization grant.

V1 production katalog obsahuje:

- `CUSTOMER`
- `SUPPLIER`

`BUSINESS_PARTNER` se ve V1 **nepersistuje jako production Counterparty Role Type**. Samotný `Counterparty` už znamená Party v commercial/contractual relationship s managed Legal Entity; generic BUSINESS_PARTNER by tento význam pouze duplikoval a stal se neurčitým fallbackem.

Jedna Counterparty může současně mít více různých rolí, například CUSTOMER i SUPPLIER, pokud každý role fact odpovídá realitě. Každý Role Type má explicitní business meaning, create/end preconditions, temporal validity a provenance semantics. Ukončený role period zůstává historical; pozdější skutečné obnovení role vytváří nové období.

Role Types jsou business/domain katalog. Tato specifikace nepředepisuje jejich technickou reprezentaci jako enum, tabulku, config ani static relation catalog v Module Manifestu.

### B. Business cíl

Zajistit jednotný ubiquitous language pro legal-entity-scoped business classification Counterparties, aby různé moduly nepoužívaly `customer`, `client`, `vendor`, `supplier` nebo `partner` s různým významem a aby se role nezměnily v globální Party flags, workflow statusy nebo authorization koncepty.

Výsledkem má být malý, explicitní a bezpečně rozšiřitelný katalog business facts, které mohou CRM, Commerce, Procurement, Finance a další moduly používat bez převzetí canonical ownershipu role.

### C. Aktéři

- **Counterparty** — commercial/contractual context Party vůči jedné managed Legal Entity.
- **Managed Legal Entity** — legal-entity scope role.
- **Party Registry** — canonical owner Counterparty Roles ve svém scope.
- **Sales/CRM/Commerce flows** — mohou dodat evidence pro CUSTOMER a roli konzumovat; své profily/workflows vlastní samostatně.
- **Procurement/Finance/Operations flows** — mohou dodat evidence pro SUPPLIER a roli konzumovat; své profily/workflows vlastní samostatně.
- **Product/domain owner** — rozhoduje readiness a semantics nových Role Types.
- **Authorization domain** — samostatně vlastní Principal permissions a B2B authority.

### D. Scope

Do `ROLE_TYPES` patří:

- V1 production katalog Counterparty Role Types,
- canonical business meaning jednotlivých rolí,
- legal-entity scope,
- možnost více současných rolí jedné Counterparty,
- create/end preconditions jednotlivých types,
- temporal validity/open-ended semantics,
- provenance requirements,
- historical role periods,
- governance přidávání nových Role Types,
- boundary vůči Party identity, Party Relationships, CRM/Commerce/Procurement profilům a authorization.

### E. Mimo scope

`ROLE_TYPES` neřeší:

- Principal/RBAC roles,
- SpiceDB/AuthZ relationships,
- Principal → Counterparty B2B authority,
- Party Relationship Types,
- globální customer/supplier flags na Party,
- CRM pipeline stages,
- Procurement operational statuses,
- Commerce customer accounts/profiles,
- vendor/bank/tax profiles,
- orders, invoices, purchases nebo contracts samotné,
- free-text role bez explicitní semantics,
- technickou reprezentaci Role Type katalogu.

### F. Business pravidla

#### Obecná pravidla katalogu

1. Každá production Counterparty Role musí používat explicitně schválený Role Type.
2. Role je vždy scoped ke konkrétní Counterparty, a tím ke konkrétní managed Legal Entity.
3. Role není globální vlastností Party.
4. Stejná Party může mít vůči různým managed Legal Entities odlišné role.
5. Jedna Counterparty může současně mít více různých Role Types, pokud každý popisuje samostatný pravdivý business fact.
6. Existence jedné role neimplikuje jinou roli.
7. Každý Role Type musí mít explicitní canonical business meaning.
8. Každý Role Type musí mít definované create preconditions.
9. Každý Role Type musí mít definované end semantics.
10. Každý Role Type musí mít definované temporal validity/open-ended semantics.
11. Každý Role Type musí mít provenance requirements.
12. Role period může být open-ended, pokud konec není znám a semantics type to dovoluje.
13. Ukončený role period nesmí dál působit jako current.
14. Ukončený role period zůstává historical a čitelný.
15. Pokud stejný role relationship po skutečném ukončení později znovu vznikne, vzniká nové role období; předchozí historical period se nepřepisuje.
16. Counterparty Role sama nevytváří Principal.
17. Counterparty Role sama neuděluje permission ani authorization grant.
18. Změna nebo ukončení role sama automaticky nemění Principal authorization.
19. Consuming domain může roli používat, ale své vlastní profily, workflows a operational states nadále vlastní samostatně.
20. Provider/legacy classification sama není canonical Role Type.
21. Free-text role není production extensibility mechanismus.
22. Tato business specifikace nepředepisuje technickou reprezentaci katalogu jako enum, tabulku, config ani static relation catalog.

#### CUSTOMER

23. `CUSTOMER` je V1 production Counterparty Role Type.
24. CUSTOMER znamená potvrzený sell-side commercial/customer relationship Counterparty vůči konkrétní managed Legal Entity.
25. CUSTOMER může vzniknout před první completed transaction, pokud provenance-backed evidence již potvrzuje skutečný customer relationship.
26. Platná smlouva může CUSTOMER založit, pokud businessově skutečně zakládá customer relationship.
27. Přijatá závazná objednávka může CUSTOMER založit, pokud businessově skutečně zakládá customer relationship.
28. Customer onboarding decision může CUSTOMER založit pouze tehdy, pokud jeho outcome explicitně znamená vznik customer relationshipu.
29. Lead sám CUSTOMER nezakládá.
30. Prospect sám CUSTOMER nezakládá.
31. Opportunity sama CUSTOMER nezakládá.
32. Nezávazná quotation sama CUSTOMER nezakládá.
33. Samotná transakční nebo CRM neaktivita CUSTOMER automaticky neukončuje.
34. CUSTOMER končí pouze na základě provenance-backed business evidence, že customer relationship skončil.
35. CUSTOMER není CRM profile, Commerce account ani B2B purchasing authority.

#### SUPPLIER

36. `SUPPLIER` je V1 production Counterparty Role Type.
37. SUPPLIER znamená potvrzený buy-side commercial/supplier relationship Counterparty vůči konkrétní managed Legal Entity.
38. SUPPLIER může vzniknout před první completed purchase, pokud provenance-backed evidence již potvrzuje skutečný supplier relationship.
39. Platná supplier contract může SUPPLIER založit, pokud businessově skutečně zakládá supplier relationship.
40. Závazný purchase order může SUPPLIER založit, pokud businessově skutečně zakládá supplier relationship.
41. Supplier onboarding decision může SUPPLIER založit pouze tehdy, pokud jeho outcome explicitně znamená vznik supplier relationshipu.
42. Vendor candidate sám SUPPLIER nezakládá.
43. Rozpracovaný vendor onboarding sám SUPPLIER nezakládá.
44. Procurement approval/compliance status sám není automaticky synonymem SUPPLIER.
45. Samotná transakční neaktivita SUPPLIER automaticky neukončuje.
46. Dočasný procurement block nebo dočasné pozastavení purchases SUPPLIER automaticky neukončuje.
47. SUPPLIER končí pouze na základě provenance-backed business evidence, že supplier relationship skončil.
48. SUPPLIER nevlastní vendor/bank/tax master profile ani operational Procurement/Finance workflow.

#### Koexistence rolí

49. `CUSTOMER` a `SUPPLIER` mohou současně existovat na stejné Counterparty, pokud oba business facts odpovídají realitě.
50. Role stejné Party vůči jedné managed Legal Entity se nesmějí automaticky přenášet na její Counterparty vůči jiné managed Legal Entity.

#### BUSINESS_PARTNER

51. `BUSINESS_PARTNER` není V1 production Counterparty Role Type.
52. Samotná existence Counterparty BUSINESS_PARTNER nezakládá.
53. BUSINESS_PARTNER nesmí pouze opakovat obecný commercial/contractual význam Counterparty.
54. Absence CUSTOMER nebo SUPPLIER BUSINESS_PARTNER nezakládá.
55. Counterparty může legitimně existovat bez CUSTOMER/SUPPLIER a bez generic BUSINESS_PARTNER role.
56. BUSINESS_PARTNER nesmí fungovat jako `OTHER` nebo generic fallback pro neznámý role význam.
57. Legacy/source/provider `business partner` classification je pouze evidence a nesmí se automaticky mapovat na canonical production role.
58. Presentation wording „business partner“ samo canonical role nevytváří.

#### Governance nových Role Types

59. Nový production Role Type musí mít explicitní canonical název.
60. Musí mít explicitní business semantics odlišnou od samotného Counterparty contextu.
61. Musí být jasné, jak se liší od již podporovaných Role Types.
62. Musí mít create/end preconditions.
63. Musí mít validity a provenance semantics.
64. Musí mít potvrzeného canonical ownera.
65. Musí mít jasnou boundary vůči Party Relationship Types.
66. Musí mít jasnou boundary vůči authorization.
67. Konkrétní future use-case jako distributor nebo reseller se nesmí předem ukládat jako BUSINESS_PARTNER jen proto, že přesnější Role Type zatím neexistuje.
68. Budoucí `DISTRIBUTOR`, `RESELLER` nebo jiný role-like concept není tímto issue automaticky požadován; vzniká pouze po samostatném discovery skutečného business factu.

### G. Klíčové výjimky a hraniční situace

**ACME je CUSTOMER i SUPPLIER Legal Entity A** — oba canonical role facts mohou současně existovat.

**ACME je CUSTOMER Legal Entity A a SUPPLIER Legal Entity B** — role jsou scoped ke svým Counterparties a mezi managed Legal Entities se nepřenášejí.

**ACME má platnou customer smlouvu, ale ještě neproběhla completed transaction** — CUSTOMER může vzniknout, pokud smlouva skutečně zakládá customer relationship.

**ACME je pouze CRM prospect** — CUSTOMER nevznikne.

**ACME má supplier smlouvu, ale ještě nic nedodala** — SUPPLIER může vzniknout, pokud smlouva skutečně zakládá supplier relationship.

**ACME je pouze vendor candidate** — SUPPLIER nevznikne.

**Procurement ACME dočasně zablokuje** — SUPPLIER může zůstat current, pokud underlying supplier relationship neskončil.

**ACME dlouho nic nenakoupí/neprodá** — inactivity sama CUSTOMER/SUPPLIER neukončuje.

**Counterparty nemá CUSTOMER ani SUPPLIER** — BUSINESS_PARTNER se nepřidává jako výplň.

**Business přinese reseller use-case** — nejprve musí být definován konkrétní canonical reseller fact; generic BUSINESS_PARTNER není fallback.

**Principal smí jednat za Counterparty** — jde o samostatnou authorization skutečnost, nikoli důsledek CUSTOMER/SUPPLIER role.

### H. Akceptační kritéria

- V1 production katalog obsahuje `CUSTOMER` a `SUPPLIER`.
- `BUSINESS_PARTNER` není V1 production Role Type.
- Roles jsou scoped ke konkrétní Counterparty/managed Legal Entity.
- Role nejsou globální Party flags.
- CUSTOMER a SUPPLIER mohou současně koexistovat.
- CUSTOMER může vzniknout před první completed transaction při dostatečné provenance-backed evidence skutečného customer relationshipu.
- Lead/prospect/opportunity samy CUSTOMER nezakládají.
- SUPPLIER může vzniknout před první completed purchase při dostatečné provenance-backed evidence skutečného supplier relationshipu.
- Vendor candidate/rozpracovaný onboarding samy SUPPLIER nezakládají.
- Inactivity sama CUSTOMER ani SUPPLIER neukončuje.
- Temporary procurement block sám SUPPLIER neukončuje.
- Ukončené role periods zůstávají historical.
- Pozdější obnovení vytváří nové role období.
- Role sama nevytváří Principal permission/authorization.
- Counterparty bez CUSTOMER/SUPPLIER nemusí dostat žádnou generic role.
- Nový Role Type vyžaduje explicitní domain contract a nesmí vzniknout jako free-text fallback.

### I. BDD scénáře v Gherkinu

```gherkin
Feature: Counterparty Role Types

  Rule: Role je scoped ke konkrétní Counterparty

    Scenario: ACME má různé role vůči různým Legal Entities
      Given ACME je jedna canonical Party
      And má Counterparty vůči Legal Entity A
      And má Counterparty vůči Legal Entity B
      When Counterparty A má CUSTOMER
      And Counterparty B má SUPPLIER
      Then CUSTOMER nesmí být globální property ACME Party
      And role jedné Counterparty se nesmí automaticky přenést na druhou

  Rule: CUSTOMER a SUPPLIER mohou koexistovat

    Scenario: ACME současně nakupuje i dodává Legal Entity A
      Given provenance-backed evidence potvrzuje customer relationship
      And provenance-backed evidence potvrzuje supplier relationship
      When se Counterparty Roles vyhodnotí
      Then stejná Counterparty může mít CUSTOMER i SUPPLIER

  Rule: CUSTOMER vyžaduje skutečný customer relationship

    Scenario: ACME je pouze CRM prospect
      Given CRM eviduje ACME jako prospect
      But neexistuje potvrzený sell-side customer relationship
      When se CUSTOMER eligibility vyhodnotí
      Then CUSTOMER nesmí vzniknout pouze z prospect statusu

    Scenario: Customer relationship vznikne před první completed transaction
      Given existuje Counterparty
      And platná business evidence zakládá skutečný customer relationship
      But první transaction ještě není completed
      When se CUSTOMER eligibility vyhodnotí
      Then CUSTOMER může vzniknout

  Rule: SUPPLIER vyžaduje skutečný supplier relationship

    Scenario: ACME je pouze vendor candidate
      Given Procurement eviduje ACME jako candidate
      But neexistuje potvrzený buy-side supplier relationship
      When se SUPPLIER eligibility vyhodnotí
      Then SUPPLIER nesmí vzniknout pouze z candidate statusu

    Scenario: Supplier relationship vznikne před první completed purchase
      Given existuje Counterparty
      And platná business evidence zakládá skutečný supplier relationship
      But první purchase ještě není completed
      When se SUPPLIER eligibility vyhodnotí
      Then SUPPLIER může vzniknout

  Rule: Operational inactivity sama canonical role neukončuje

    Scenario: Customer dlouho nic nenakoupil
      Given Counterparty má current CUSTOMER
      And neexistuje evidence o ukončení customer relationshipu
      When dlouho nevznikne nová transakce
      Then CUSTOMER zůstává current

    Scenario: Supplier je dočasně blokován Procurementem
      Given Counterparty má current SUPPLIER
      And Procurement dočasně blokuje nové purchases
      But supplier relationship nebyl ukončen
      Then SUPPLIER zůstává current

  Rule: BUSINESS_PARTNER není fallback

    Scenario: Counterparty nemá CUSTOMER ani SUPPLIER
      Given Counterparty existuje
      And nemá žádnou current V1 production role
      When se Role Type katalog vyhodnotí
      Then BUSINESS_PARTNER se nesmí automaticky přidat

    Scenario: Legacy source říká business partner
      Given external source obsahuje generic business partner classification
      But přesný canonical role fact není známý
      When se data mapují do OntOS
      Then BUSINESS_PARTNER nesmí automaticky vzniknout jako production role

  Rule: Nový role význam vyžaduje explicitní discovery

    Scenario: Business potřebuje evidovat reseller roli
      Given konkrétní use-case popisuje reseller business fact
      When se připravuje canonical Counterparty Role
      Then musí mít explicitní semantics, lifecycle, provenance a ownera
      And nesmí být uložen jako generic BUSINESS_PARTNER

  Rule: Counterparty Role není authorization

    Scenario: Counterparty má CUSTOMER
      Given ACME má CUSTOMER vůči Legal Entity A
      When se posuzují permissions Principalu jednat za ACME
      Then CUSTOMER sama žádné permission neposkytuje
```

### J. Explicitní hypotézy

Žádná hypotéza neblokuje GOLD.

Budoucí Role Types jako `DISTRIBUTOR` nebo `RESELLER` nejsou touto specifikací vyžadovány. Jsou pouze možné budoucí concepts, pokud samostatné product/domain discovery prokáže konkrétní business fact odlišný od Counterparty, CUSTOMER a SUPPLIER.

Technická reprezentace Role Type katalogu zůstává implementační rozhodnutí owning modulu; business specifikace vyžaduje stabilní semantics a governance, nikoli konkrétní enum/tabulku/config.

## Implementační oprava

- V1 `Counterparty Role Type` katalog obsahuje pouze `CUSTOMER` a `SUPPLIER`.
- `BUSINESS_PARTNER` se nepersistuje: samotná Counterparty už tvrdí commercial/contractual relationship a generic partner role by tento fact pouze duplikovala.
- Každý production Role Type musí mít explicitní business meaning, create/end preconditions, temporal semantics, provenance requirements, consuming boundaries a odlišení od authorization.
- Katalog není free-text ani tenantový `OTHER`; nový type vznikne až z konkrétního use-casu s novým contractem a behavior tests.
- Role Types jsou vždy scoped ke Counterparty a tím ke konkrétní Legal Entity; nikdy nejsou globálními flags na Party.
- Role Type nesmí být zaměněn za CRM stage, Commerce profile, Procurement status ani Principal/RBAC role.

Katalog a ubiquitous language opravuje PR #313.
