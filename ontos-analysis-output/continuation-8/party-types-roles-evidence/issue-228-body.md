## GOLD — domain-modeling reviewed

### A. Executive summary

`COUNTERPARTY_ROLE` je canonical, provenance-backed a temporal business classification **jedné konkrétní Counterparty**.

Odpovídá na otázku:

> Jakou konkrétní obchodní roli má tato Party vůči této konkrétní managed Legal Entity?

Role nepatří samotné Party. Scope role je dán Counterparty contextem `Party + managed Legal Entity`. Stejná Party proto může mít vůči různým managed Legal Entities různé role a jedna Counterparty může mít současně více různých rolí.

V1 production Role Types jsou:

- `CUSTOMER`
- `SUPPLIER`

`BUSINESS_PARTNER` není V1 production Role Type a nesmí fungovat jako generic fallback.

Každá role má vlastní temporal lifecycle. Role period může začít v minulosti, nyní nebo v budoucnosti, může být open-ended, může skončit s past/present/future effective time, ukončený period zůstává historical a pozdější skutečné obnovení stejné role vytváří nový lifecycle period.

Counterparty může legitimně existovat s nulou current roles. Counterparty Role nikdy sama nemění Party identity ani Party Type a sama nevytváří Principal, permission ani Principal → Counterparty authorization.

Tato specifikace nepředepisuje technickou reprezentaci role katalogu, temporal periodů, overlap detection, event delivery ani persistence.

### B. Business cíl

Poskytnout jeden sdílený canonical model obchodních rolí Counterparties bez chybných globálních flags typu `Party.isCustomer` nebo `Party.isSupplier` a bez směšování business classification s authorization.

Business musí bezpečně rozlišit:

- **Party** — kdo subjekt je,
- **Counterparty** — commercial/contractual context této Party vůči jedné managed Legal Entity,
- **Counterparty Role** — jakou konkrétní obchodní roli v tomto contextu Party má,
- **Principal authorization** — kdo za tuto Counterparty smí v systému jednat.

Role lifecycle má zároveň zachovat business historii místo přepisování mutable boolean stavu.

### C. Aktéři

- **Counterparty** — durable commercial/contractual context Party vůči jedné managed Legal Entity.
- **Managed Legal Entity** — legal-entity scope role prostřednictvím Counterparty.
- **Party** — canonical real-world identity; role její identitu nemění.
- **Party Registry** — canonical owner Counterparties a jejich roles.
- **Business/import flow** — dodává provenance-backed evidence pro vznik nebo konec role.
- **Sales / CRM / Commerce flows** — mohou CUSTOMER konzumovat nebo dodat relevantní evidence; své profily/workflows vlastní samostatně.
- **Procurement / Finance / Operations flows** — mohou SUPPLIER konzumovat nebo dodat relevantní evidence; své operational states vlastní samostatně.
- **Historical/audit consumer** — potřebuje vysvětlit current i historical role periods.
- **Product/domain owner** — schvaluje semantics budoucích Role Types.
- **Authorization domain** — samostatně vlastní Principal permissions a B2B authority.

### D. Scope

Do `COUNTERPARTY_ROLE` patří:

- legal-entity-scoped role model,
- vazba role na existující Counterparty,
- V1 Role Type katalog,
- více současných různých rolí,
- type-specific business preconditions,
- provenance/evidence,
- temporal `valid_from`, včetně future-effective role,
- open-ended validity,
- past/present/future effective end,
- current versus historical role,
- duplicate/overlap business invariant,
- nové lifecycle období při skutečném obnovení,
- Counterparty bez current roles,
- governance budoucích Role Types,
- boundary vůči Party identity, Party Relationships, consuming profiles/workflows a Principal authorization.

### E. Mimo scope

`COUNTERPARTY_ROLE` neřeší:

- Party Type,
- Party Create nebo Matching,
- Counterparty Create samotný,
- globální customer/supplier flags na Party,
- Party Relationship Types,
- CRM lead/prospect/opportunity lifecycle,
- Commerce customer account/profile,
- Procurement vendor workflow,
- vendor/bank/tax master data,
- orders, invoices, purchases nebo contracts samotné,
- Principal/RBAC roles,
- SpiceDB relationships,
- Principal → Counterparty authority,
- generic free-text role,
- automatický Counterparty archive/end lifecycle,
- technickou reprezentaci katalogu nebo role periodů.

### F. Business pravidla

#### Základní role model

1. Counterparty Role patří existující Counterparty.
2. Role nepatří globálně Party.
3. Scope role je vždy jedna konkrétní Party vůči jedné konkrétní managed Legal Entity prostřednictvím Counterparty.
4. Stejná Party může mít vůči různým managed Legal Entities různé role.
5. Role jedné Counterparty se nesmí automaticky přenášet na jinou Counterparty stejné Party.
6. Jedna Counterparty může mít současně více různých Role Types.
7. Existence jedné role neimplikuje existenci jiné.
8. Role nemění Party Type.
9. Role nemění canonical Party identity.
10. Role nemění canonical Counterparty identity.

#### V1 production katalog

11. `CUSTOMER` je V1 production Counterparty Role Type.
12. CUSTOMER znamená potvrzený sell-side commercial/customer relationship vůči dané managed Legal Entity.
13. `SUPPLIER` je V1 production Counterparty Role Type.
14. SUPPLIER znamená potvrzený buy-side commercial/supplier relationship vůči dané managed Legal Entity.
15. CUSTOMER a SUPPLIER mohou současně existovat na stejné Counterparty, pokud oba facts odpovídají realitě.
16. `BUSINESS_PARTNER` není V1 production Role Type.
17. Counterparty bez CUSTOMER nebo SUPPLIER nesmí automaticky dostat BUSINESS_PARTNER.
18. BUSINESS_PARTNER nesmí fungovat jako generic `OTHER` nebo fallback pro neznámý význam.
19. Provider/legacy classification sama neurčuje canonical Role Type.
20. Budoucí nový Role Type musí projít explicitním domain discovery.

#### Role Add

21. Nová role se přidává pouze k existující Counterparty.
22. Role musí používat schválený production Role Type.
23. Type-specific create preconditions musí být splněné.
24. CUSTOMER může vzniknout před první completed transaction, pokud provenance-backed evidence již potvrzuje skutečný customer relationship.
25. Lead, prospect nebo opportunity samy CUSTOMER nezakládají.
26. SUPPLIER může vzniknout před první completed purchase, pokud provenance-backed evidence již potvrzuje skutečný supplier relationship.
27. Vendor candidate nebo samotný rozpracovaný onboarding SUPPLIER nezakládají.
28. Každý role add musí být provenance-backed.
29. Audit add operace musí umožnit určit actor/source a čas změny.
30. Generic free-text add reason není povinný.
31. Konkrétní Role Type může požadovat další type-specific evidence nebo reason semantics.

#### Temporal validity

32. Counterparty Role je temporal business fact.
33. Role period může mít `valid_from` v minulosti, nyní nebo v budoucnosti, pokud tomu odpovídá evidence.
34. Future-effective role před svým `valid_from` není current.
35. Neznámý business začátek se nesmí nahrazovat vymyšleným časem.
36. Role period může být open-ended, pokud skutečný konec není znám.
37. Neznámý konec se nesmí nahrazovat umělým end time.
38. Role může mít business effective end v minulosti, nyní nebo v budoucnosti.
39. Future-ended role zůstává current do svého effective end time.
40. Po effective end již role není current.
41. Ukončený role period zůstává historical a čitelný.

#### Duplicate a overlap

42. Dva businessově ekvivalentní overlapping periods stejného Role Type na stejné Counterparty nesmějí představovat dvě canonical pravdy.
43. Jiná provenance sama není důvodem vytvořit duplicate role period.
44. Další evidence stejného business factu může obohatit provenance existujícího periodu podle odpovídajících update/correction semantics.
45. Duplicate/overlap je business invariant; tato specifikace nepředepisuje technický mechanismus jeho vynucení.

#### Role Remove

46. Role Remove ukončuje jeden konkrétní role period.
47. Remove není hard delete.
48. End musí mít business effective time.
49. End musí být provenance-backed a businessově vysvětlitelný.
50. Generic shared free-text end reason není povinný.
51. Konkrétní Role Type může mít vlastní businessově definovaný end reason.
52. Ukončení CUSTOMER nesmí automaticky ukončit SUPPLIER na stejné Counterparty.
53. Ukončení SUPPLIER nesmí automaticky ukončit CUSTOMER.
54. Samotná transakční nebo CRM neaktivita CUSTOMER automaticky neukončuje.
55. Samotná transakční neaktivita, temporary Procurement block nebo purchase suspension SUPPLIER automaticky neukončují.
56. Role Remove nemaže ani nearchivuje Party.
57. Role Remove nemaže Counterparty.

#### Re-establishment a historie

58. Pokud role skutečně skončila a později vznikne nový business relationship stejného typu, vzniká nový role period.
59. Historical period se při obnovení nepřepisuje ani znovu neotevírá pouze kvůli novému období.
60. Nový period může mít vlastní provenance a validity.
61. Current a historical role periods musí být businessově rozlišitelné.
62. Pokud byl původní role fact nebo jeho end od začátku chybný, oprava musí zachovat rozdíl mezi correction a skutečným novým lifecycle obdobím.

#### Counterparty bez role

63. Counterparty může legitimně existovat s nulou current roles.
64. Ukončení poslední current role samo Counterparty neukončuje ani nearchivuje.
65. Nulový počet current roles nesmí automaticky vytvořit BUSINESS_PARTNER.
66. Počet current roles sám neurčuje Counterparty lifecycle state.
67. Pokud bude Counterparty mít vlastní explicitní archive/end lifecycle, musí být řízen vlastními business pravidly, ne role countem.

#### Boundary vůči Party a ostatním doménám

68. CUSTOMER/SUPPLIER nejsou Party Types.
69. Counterparty Roles nejsou Party Relationships.
70. Counterparty Roles nejsou CRM pipeline stages.
71. Counterparty Roles nejsou Procurement operational statuses.
72. Counterparty Role nevlastní Commerce/CRM/Procurement profile data.
73. Consuming domain může canonical role používat, ale svůj vlastní profile/workflow lifecycle vlastní samostatně.

#### Authorization boundary

74. Counterparty Role nevytváří Principal.
75. CUSTOMER sama nedává Principalu právo nakupovat nebo jinak jednat za Counterparty.
76. SUPPLIER sama nedává Principalu žádné systémové oprávnění.
77. Counterparty Role sama není permission ani authorization grant.
78. Přidání role automaticky nevytváří Principal → Counterparty authority.
79. Ukončení role automaticky nerevokuje Principal → Counterparty authority.
80. Authorization lifecycle je samostatný canonical concern.

#### Governance budoucích Role Types

81. Nový production Role Type musí mít explicitní canonical název.
82. Musí tvrdit samostatný business fact odlišný od samotné existence Counterparty.
83. Musí být odlišitelný od již existujících Role Types.
84. Musí mít explicitní create preconditions.
85. Musí mít explicitní end semantics.
86. Musí mít validity semantics.
87. Musí mít provenance requirements.
88. Musí mít potvrzeného canonical ownera.
89. Musí mít jasnou hranici vůči Party Relationship Types.
90. Musí mít jasnou hranici vůči authorization.
91. Free-text role není production extensibility mechanismus.
92. Neznámý role význam je discovery state, ne důvod uložit generic fallback.

### G. Klíčové výjimky a hraniční situace

**ACME je CUSTOMER i SUPPLIER Legal Entity A** — oba role facts mohou být current současně.

**ACME je CUSTOMER Legal Entity A a SUPPLIER Legal Entity B** — jde o dvě různé Counterparties stejné Party; role se mezi nimi nepřenášejí.

**ACME podepíše customer smlouvu, ale ještě neproběhla completed transaction** — CUSTOMER může vzniknout, pokud smlouva skutečně zakládá customer relationship.

**ACME je pouze CRM prospect** — CUSTOMER nevznikne.

**ACME je pouze vendor candidate** — SUPPLIER nevznikne.

**Supplier relationship má účinnost od příštího měsíce** — SUPPLIER period může být zaznamenán s future `valid_from`, ale před tímto okamžikem není current.

**CUSTOMER už current je a nový source potvrzuje stejný fact** — druhý overlapping CUSTOMER period nevzniká pouze kvůli jiné provenance.

**CUSTOMER skončí, SUPPLIER pokračuje** — ukončí se pouze CUSTOMER.

**Poslední current role skončí** — Counterparty zůstává zachovaná s nulou current roles a BUSINESS_PARTNER se nepřidává.

**Historical SUPPLIER se později obnoví** — vzniká nový SUPPLIER period; původní zůstává historical.

**Principal má samostatnou authority vůči Counterparty** — vznik nebo konec CUSTOMER/SUPPLIER tuto authority automaticky nemění.

**Business přinese reseller use-case** — nepersistuje se jako BUSINESS_PARTNER; nejprve musí být definována přesná canonical semantics nového Role Type.

### H. Akceptační kritéria

- Counterparty Role je scoped ke konkrétní Counterparty/managed Legal Entity.
- Role není globální Party flag.
- V1 production katalog obsahuje `CUSTOMER` a `SUPPLIER`.
- `BUSINESS_PARTNER` není production Role Type.
- CUSTOMER a SUPPLIER mohou současně koexistovat.
- Role má type-specific create preconditions a povinnou provenance.
- Future `valid_from` je podporovaný; future role není current před začátkem.
- Open-ended role je podporovaná.
- Effective end může být past/present/future.
- Future-ended role zůstává current do effective end.
- Historical role zůstává čitelná.
- Businessově ekvivalentní overlapping duplicate nevzniká.
- Jiná provenance sama duplicate nevytváří.
- Re-establishment po skutečném end vytváří nový period.
- Ukončení jedné role neovlivňuje ostatní roles.
- Counterparty může existovat s nulou current roles.
- Poslední role Counterparty automaticky neukončuje.
- Nula rolí nevytváří BUSINESS_PARTNER fallback.
- Role nemění Party identity ani Party Type.
- Role nevytváří ani nerevokuje Principal authorization.
- Nové production Role Types vyžadují explicitní domain contract.

### I. BDD scénáře v Gherkinu

```gherkin
Feature: Counterparty Role

  Rule: Role patří Counterparty, ne globálně Party

    Scenario: ACME má různé role vůči dvěma Legal Entities
      Given ACME je jedna canonical Party
      And má Counterparty vůči Legal Entity A
      And má Counterparty vůči Legal Entity B
      When Counterparty A má CUSTOMER
      And Counterparty B má SUPPLIER
      Then CUSTOMER nesmí být globální property ACME Party
      And SUPPLIER z Counterparty B se nesmí automaticky přenést na A

  Rule: Jedna Counterparty může mít více různých rolí

    Scenario: ACME současně nakupuje i dodává
      Given ACME má Counterparty vůči Legal Entity A
      And provenance-backed evidence potvrzuje customer relationship
      And provenance-backed evidence potvrzuje supplier relationship
      When jsou role vyhodnoceny
      Then Counterparty může mít současně CUSTOMER i SUPPLIER

  Rule: Role vzniká pouze z dostatečného business factu

    Scenario: CRM eviduje pouze prospect
      Given ACME má CRM prospect state
      But není potvrzen skutečný customer relationship
      When se CUSTOMER eligibility vyhodnotí
      Then CUSTOMER nesmí vzniknout pouze z prospect statusu

    Scenario: Procurement eviduje pouze vendor candidate
      Given ACME je vendor candidate
      But není potvrzen skutečný supplier relationship
      When se SUPPLIER eligibility vyhodnotí
      Then SUPPLIER nesmí vzniknout pouze z candidate statusu

  Rule: Role může začít v budoucnosti

    Scenario: Supplier relationship má budoucí účinnost
      Given existuje Counterparty
      And evidence potvrzuje SUPPLIER s budoucím valid_from
      When je role period zaznamenán
      Then před valid_from není SUPPLIER current
      And od valid_from může být current

  Rule: Businessově ekvivalentní overlapping duplicate nevzniká

    Scenario: Stejný CUSTOMER potvrdí další source
      Given Counterparty již má current CUSTOMER
      And další trusted evidence potvrzuje tentýž customer relationship
      When je evidence zpracována
      Then další overlapping CUSTOMER period nesmí vzniknout pouze kvůli jiné provenance

  Rule: Role end zachovává historii

    Scenario: Customer relationship skončí
      Given Counterparty má current CUSTOMER
      And provenance-backed evidence potvrzuje effective end
      When CUSTOMER skončí
      Then po effective end již není current
      And historical CUSTOMER period zůstává čitelný

  Rule: Ostatní role jsou nezávislé

    Scenario: Customer skončí, supplier pokračuje
      Given Counterparty má current CUSTOMER
      And current SUPPLIER
      When CUSTOMER skončí
      Then SUPPLIER zůstává current

  Rule: Poslední role neukončuje Counterparty

    Scenario: Poslední current role skončí
      Given Counterparty má pouze current CUSTOMER
      When CUSTOMER skončí
      Then Counterparty zůstává existující
      And může mít nula current roles
      And BUSINESS_PARTNER se nesmí automaticky přidat

  Rule: Re-establishment vytváří nové lifecycle období

    Scenario: Historical supplier se později vrátí
      Given Counterparty má historical ukončený SUPPLIER period
      And nová evidence potvrzuje nový supplier relationship
      When je SUPPLIER znovu přidán
      Then vznikne nový role period
      And původní period zůstává historical

  Rule: Role není authorization

    Scenario: Counterparty získá CUSTOMER
      Given Counterparty získala CUSTOMER
      When se vyhodnocují Principal permissions
      Then CUSTOMER sama žádné permission neposkytuje

    Scenario: CUSTOMER skončí
      Given Principal má samostatný authorization grant vůči Counterparty
      And Counterparty má CUSTOMER
      When CUSTOMER skončí
      Then role end nesmí automaticky revokovat authorization grant

  Rule: Generic BUSINESS_PARTNER není fallback

    Scenario: Counterparty nemá žádnou current production role
      Given Counterparty existuje
      And nemá current CUSTOMER
      And nemá current SUPPLIER
      When se canonical role set vyhodnotí
      Then BUSINESS_PARTNER se nesmí automaticky vytvořit
```

### J. Explicitní hypotézy

Žádná hypotéza neblokuje GOLD.

Záměrně zde není definován konkrétní technický mechanismus storage role periodů, overlap detection, future-effective evaluation, role history API/DTO, event delivery ani persistence. Stejně tak zde není zaváděna nová samostatná correction capability; business invariant je pouze zachovat rozdíl mezi opravou původně chybného canonical factu a skutečným novým lifecycle obdobím.

Závazný business contract je:

> **Counterparty Role je provenance-backed temporal business classification konkrétní Counterparty. Může existovat více rolí současně, historie se nepřepisuje, Counterparty může zůstat bez current role a role nikdy sama neurčuje Party identity ani Principal authorization.**

## Implementační oprava

- `Counterparty Role` je samostatné temporal období nad jednou Counterparty; není mutable flag na Party ani permission.
- V1 Role Types jsou pouze `CUSTOMER` a `SUPPLIER`. `BUSINESS_PARTNER` se nepersistuje.
- Jedna Counterparty může mít oba types současně. Stejný type nesmí mít překrývající se current periods; opětovná aktivace vytváří nové období.
- Každý period nese `validFrom`, optional `validTo`, provenance, recorded time a create/end reason podle type contractu.
- Counterparty může legitimně existovat bez current role a kvůli nulovému role countu se automaticky nemaže ani neukončuje.
- Role add/remove nikdy nevytváří ani nerevokuje Principal authorization. B2B authority je samostatný authz vztah.
- Consuming CRM/Commerce/Procurement profily zůstávají module-owned a Counterparty Role pouze referencují.

V1 katalog a temporal invariants jsou v PR #313.
