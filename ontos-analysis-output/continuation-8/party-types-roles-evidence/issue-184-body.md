## GOLD — domain-modeling reviewed

### A. Executive summary

`COUNTERPARTY` je durable canonical business context mezi **jednou existující tenant-scoped Party** a **jednou konkrétní managed Legal Entity**, pokud mezi nimi existuje provenance-backed commercial nebo contractual relationship.

Party odpovídá na otázku:

> **Kdo to je?**

Counterparty odpovídá na otázku:

> **Je tato Party obchodní nebo smluvní protistranou této konkrétní managed Legal Entity?**

Counterparty Role potom odpovídá:

> **Jakou konkrétní obchodní roli v tomto contextu Party má nebo měla?**

A Principal authorization samostatně odpovídá:

> **Kdo smí za tuto Counterparty v systému jednat?**

Tyto concepts se nesmějí sloučit.

Pro stejnou dvojici `Party + managed Legal Entity` existuje nejvýše jeden durable canonical Counterparty context. Stejná Party může mít samostatné Counterparties vůči více managed Legal Entities, aniž by se duplikovala Party identity.

Counterparty může odkazovat na jakoukoli existující canonical Party, jejíž konkrétní real-world subjekt je potvrzen a vůči dané managed Legal Entity je bezpečně doložen commercial/contractual relationship. To zahrnuje `PERSON` i `ORGANIZATION`; protože `UNRESOLVED` je stále canonical Party jednoho konkrétního reálného subjektu a nikoli technický placeholder, samotná nevyřešená Party Type není univerzální zákaz Counterparty. Pokud ale konkrétní consuming flow nebo Role Type vyžaduje bezpečně známý Party Type, musí tento type-sensitive požadavek řešit explicitně a nesmí si typ domýšlet.

V1 production Counterparty Role Types jsou `CUSTOMER` a `SUPPLIER`. Jedna Counterparty může mít obě současně. Role mají vlastní provenance-backed temporal lifecycle; Counterparty samotná může legitimně existovat s nulou current roles.

Project-owner rozhodnutí pro V1 je, že Counterparty **nemá vlastní explicitní archive/end lifecycle**. Je to durable context pro historii commercial/contractual vztahu Party + managed Legal Entity. Ukončení poslední role Counterparty nemaže, nearchivuje ani neukončuje. Pokud se později znovu objeví business role, použije se stejná Counterparty a vznikne nový role period.

Counterparty ani její role samy nevytvářejí Principal ani permission/authorization grant.

### B. Business cíl

Poskytnout jeden shared canonical model pro legal-entity-scoped commercial/contractual kontext Party tak, aby OntOS nemusel vytvářet:

- duplicitní Party identity podle jednotlivých Legal Entities,
- globální `Party.isCustomer` / `Party.isSupplier` flags,
- alternativní customer/vendor identity v CRM, Commerce, Procurement nebo Finance,
- implicitní permission model odvozený z business role.

Business musí být schopný bezpečně rozlišit:

- **Party** — konkrétní real-world subjekt,
- **Managed Legal Entity** — tenantem spravovanou accounting/operating company,
- **Counterparty** — jejich durable commercial/contractual context,
- **Counterparty Role** — konkrétní temporal business classification tohoto contextu,
- **Principal authorization** — samostatné oprávnění aktéra za Counterparty jednat.

Model musí současně zachovat historii a reference, i když se v čase mění role nebo Party projde merge.

### C. Aktéři

- **Party** — existující tenant-scoped canonical real-world subject.
- **Managed Legal Entity** — konkrétní tenantem spravovaná accounting/operating company, vůči které Counterparty context existuje.
- **Counterparty** — durable canonical commercial/contractual context Party vůči jedné managed Legal Entity.
- **Party Registry** — System of Record pro Counterparties a jejich Roles.
- **Business/import flow** — přináší evidence o commercial/contractual relationshipu nebo o jeho konkrétní roli.
- **Sales / CRM / Commerce** — mohou Counterparty a CUSTOMER role používat; své profily/workflows vlastní samostatně.
- **Procurement / Finance / Operations** — mohou Counterparty a SUPPLIER role používat; své profily/workflows vlastní samostatně.
- **Historical/audit consumer** — potřebuje vysvětlit Counterparty identity, role history a reference resolution.
- **Authorization domain** — samostatně vlastní Principal permissions a Principal → Counterparty B2B authority.

### D. Scope

Do `COUNTERPARTY` patří:

- canonical business význam Counterparty,
- vazba jedné Party na jednu managed Legal Entity,
- tenant a legal-entity scope,
- commercial/contractual create threshold,
- provenance create rozhodnutí,
- durable identity/reference Counterparty,
- uniqueness/deduplication Party + managed Legal Entity dvojice,
- použití PERSON, ORGANIZATION a bezpečně konkrétní UNRESOLVED Party,
- možnost Counterparty bez current role,
- Counterparty Roles `CUSTOMER` a `SUPPLIER`,
- více současných různých rolí,
- role temporal lifecycle a history,
- base read Counterparty contextu a current roles,
- Party merge/reference preservation,
- V1 rozhodnutí nemít samostatný Counterparty archive/end lifecycle,
- boundary vůči Party identity,
- boundary vůči Party Relationships,
- boundary vůči CRM/Commerce/Procurement profilům,
- boundary vůči Principal authorization.

### E. Mimo scope

`COUNTERPARTY` samo neřeší:

- Party Create, Party Matching, Party Correction nebo Party Merge algoritmus,
- Party Type lifecycle samotný,
- managed Legal Entity lifecycle,
- Party Relationship Types,
- CRM lead/prospect/opportunity lifecycle,
- Commerce customer account/profile,
- Procurement vendor workflow nebo operational status,
- vendor/bank/tax master data,
- order, invoice, purchase nebo contract lifecycle samotný,
- Principal creation, login, credentials nebo sessions,
- Principal/RBAC roles,
- Principal → Counterparty authorization grant/revoke,
- generic `BUSINESS_PARTNER` production role,
- technickou persistence Counterparty,
- konkrétní database uniqueness mechanismus,
- API/DTO/event transport design,
- samostatný Counterparty archive/end lifecycle ve V1.

### F. Business pravidla

#### Canonical význam a ownership

1. Counterparty reprezentuje commercial nebo contractual business context mezi jednou Party a jednou managed Legal Entity.
2. `party.registry` je canonical owner Counterparties a jejich Counterparty Roles.
3. Counterparty není alternativní Party identity.
4. Counterparty není managed Legal Entity.
5. Counterparty není Principal ani user/account.
6. Counterparty není Party Relationship.
7. Counterparty sama není permission nebo authorization grant.

#### Party + managed Legal Entity scope

8. Counterparty musí odkazovat na existující tenant-scoped Party.
9. Counterparty musí odkazovat na existující managed Legal Entity v odpovídajícím tenant scope.
10. Managed Legal Entity je tenantem spravovaná accounting/operating company; external ORGANIZATION Party se nestává managed Legal Entity pouze proto, že je organization.
11. Jedna Counterparty je scoped právě k jedné dvojici Party + managed Legal Entity.
12. Pro stejnou Party + managed Legal Entity existuje nejvýše jeden durable canonical Counterparty context.
13. Uniqueness této dvojice je business invariant; specifikace nepředepisuje technický mechanismus jeho vynucení.
14. Stejná Party může mít samostatné Counterparties vůči více managed Legal Entities.
15. Vznik druhé Counterparty vůči jiné managed Legal Entity nevytváří novou Party identity.
16. Role nebo historie jedné Counterparty se nesmějí automaticky přenášet na jinou Counterparty stejné Party.

#### Jaká Party může být Counterparty

17. Counterparty není omezená pouze na ORGANIZATION Party.
18. `PERSON` Party může být Counterparty, pokud skutečný commercial/contractual relationship vůči managed Legal Entity existuje.
19. `ORGANIZATION` Party může být Counterparty, pokud skutečný commercial/contractual relationship vůči managed Legal Entity existuje.
20. `UNRESOLVED` je stále canonical Party jednoho konkrétního reálného subjektu, nikoli technický placeholder.
21. Samotný Party Type `UNRESOLVED` proto není univerzální zákaz vytvoření nebo existence Counterparty, pokud je existence konkrétní Party a její commercial/contractual relationship k managed Legal Entity bezpečně doložený.
22. Flow nesmí z UNRESOLVED Party domýšlet PERSON nebo ORGANIZATION pouze proto, aby vytvořil Counterparty.
23. Pokud konkrétní Role Type nebo consuming business flow potřebuje známý Party Type, musí mít tento požadavek explicitně definovaný a při nesplnění může danou type-sensitive operaci blokovat; nesmí tím přepisovat Party identity.
24. Party Type sama Counterparty status nezakládá.
25. Změna/enrichment Party Type sama nevytváří novou Counterparty pro stejnou Party + managed Legal Entity dvojici.

#### Create threshold a provenance

26. Pouhá existence Party Counterparty nezakládá.
27. Pouhé to, že business modul Party zná, vyhledal, zobrazil nebo referencuje, Counterparty nezakládá.
28. Counterparty vzniká pouze tehdy, když provenance-backed evidence potvrzuje skutečný commercial nebo contractual relationship mezi Party a konkrétní managed Legal Entity.
29. Evidence musí vysvětlovat, proč je Party protistranou právě této managed Legal Entity.
30. CRM lead nebo prospect sám Counterparty nezakládá.
31. Search result, contact discovery nebo technická reference na Party samy Counterparty nezakládají.
32. Provider/legacy customer/vendor record je pouze evidence; sám neurčuje canonical Party identity ani managed Legal Entity scope.
33. Legacy/source evidence musí být explicitně mapovatelná na správnou Party a managed Legal Entity, než může podpořit canonical Counterparty fact.
34. Konkrétní Counterparty Role není univerzálně povinná už při Counterparty Create.
35. Counterparty může vzniknout bez current `CUSTOMER` nebo `SUPPLIER`, pokud samotný commercial/contractual context je dostatečně potvrzený.
36. Absence current CUSTOMER/SUPPLIER nesmí automaticky vytvořit generic `BUSINESS_PARTNER`.

#### Durable Counterparty identity

37. Counterparty má vlastní durable canonical identity/reference jako business context Party + managed Legal Entity.
38. Změna role Counterparty nevytváří novou Counterparty.
39. Ukončení role Counterparty nevytváří novou Counterparty.
40. Obnovení role po historickém end používá stejnou Counterparty pro stejnou Party + managed Legal Entity dvojici.
41. Counterparty se automaticky nezahazuje jen proto, že momentálně nemá žádnou current role.
42. Historická obchodní relevance Counterparty je legitimní důvod pro zachování stejného durable contextu.

#### V1 Counterparty Roles

43. Counterparty Role patří Counterparty, nikoli globálně Party.
44. V1 production Counterparty Role Types jsou `CUSTOMER` a `SUPPLIER`.
45. `CUSTOMER` znamená potvrzený sell-side customer/commercial relationship vůči konkrétní managed Legal Entity.
46. `SUPPLIER` znamená potvrzený buy-side supplier/commercial relationship vůči konkrétní managed Legal Entity.
47. Jedna Counterparty může mít současně CUSTOMER i SUPPLIER, pokud oba business facts odpovídají realitě.
48. Existence CUSTOMER neimplikuje SUPPLIER.
49. Existence SUPPLIER neimplikuje CUSTOMER.
50. `BUSINESS_PARTNER` není V1 production Counterparty Role Type.
51. BUSINESS_PARTNER nesmí fungovat jako fallback pro Counterparty bez známé production role.
52. Budoucí nový Role Type vyžaduje vlastní explicitní domain discovery a canonical business semantics.

#### Role lifecycle

53. Každá Counterparty Role má vlastní temporal lifecycle nezávislý na durable identity Counterparty.
54. Role může mít `valid_from` v minulosti, nyní nebo v budoucnosti, pokud tomu odpovídá evidence.
55. Future-effective role před svým `valid_from` není current.
56. Role může být open-ended, pokud skutečný konec není znám.
57. Role může mít effective end v minulosti, nyní nebo v budoucnosti.
58. Future-ended role zůstává current do effective end time.
59. Ukončený role period již není current, ale zůstává historical a čitelný.
60. Role add a role end musí být provenance-backed podle Role Type semantics.
61. Businessově ekvivalentní overlapping periods stejného Role Type na stejné Counterparty nesmějí představovat dvě canonical pravdy.
62. Jiná provenance sama není důvodem vytvořit duplicate role period.
63. Pokud role skutečně skončila a později vznikne nový relationship stejného typu, vzniká nový role period na stejné Counterparty.
64. Předchozí historical role period se nepřepisuje ani znovu neotevírá pouze kvůli novému business období.
65. Pokud byl původní role fact nebo jeho end od začátku chybný, musí být zachován rozdíl mezi correction a skutečným novým lifecycle obdobím.

#### Counterparty bez current role

66. Counterparty může legitimně existovat s nulou current roles.
67. Prázdný current role set neznamená, že Counterparty neexistuje.
68. Prázdný current role set sám neznamená archived nebo ended Counterparty.
69. Počet current roles sám neurčuje Counterparty lifecycle state.
70. Ukončení poslední current role nesmí automaticky vytvořit BUSINESS_PARTNER nebo jinou generic role.

#### V1 Counterparty lifecycle rozhodnutí

71. Ve V1 Counterparty nemá vlastní explicitní archive/end lifecycle nezávislý na rolích.
72. Counterparty je durable canonical context Party + managed Legal Entity, který může zachovat historical commercial/contractual relevance i bez current role.
73. Ukončení poslední role Counterparty samo neukončuje.
74. Ukončení poslední role Counterparty samo nearchivuje.
75. Pozdější vznik nové role používá stejnou Counterparty.
76. Pokud budoucí product discovery objeví samostatný business fact typu explicitního Counterparty archive/end, musí být definován jako vlastní lifecycle se svými preconditions a consequences; nesmí být zpětně odvozen pouze z role countu.

#### Read semantics

77. `COUNTERPARTY_READ` čte jeden konkrétní canonical Counterparty context.
78. Read musí zachovat rozdíl mezi Party identity a Counterparty contextem.
79. Read musí explicitně určit managed Legal Entity scope.
80. Read musí odkazovat na current canonical Party.
81. Base read vrací všechny current Counterparty Roles dané Counterparty.
82. Historical role period se nesmí prezentovat jako current.
83. Kompletní role history musí zůstat businessově dostupná, ale base read ji nemusí celou inline agregovat.
84. Counterparty s nulou current roles zůstává čitelná a její read uspěje.
85. Role jiné Counterparty stejné Party se nesmějí automaticky agregovat do výsledku.

#### Party merge a reference preservation

86. Party merge nesmí rozbít Counterparty reference semantics.
87. Pokud Party reference Counterparty ukazuje na merged alias, read resolve Party endpoint na current canonical Party.
88. Současně musí zůstat businessově vysvětlitelná původní/stored Party reference nebo ekvivalentní alias-resolution context.
89. Party merge sama nevytváří novou Counterparty.
90. Party merge sama Counterparty neukončuje.
91. Party merge sama nemění CUSTOMER/SUPPLIER role periods ani jejich validity.
92. Counterparty identity/reference zůstává stabilní přes Party merge resolution.

#### Party lifecycle boundary

93. Party Archive sama automaticky neukončuje Counterparty ani její Counterparty Roles.
94. Existující Counterparty reference a historie musí zůstat čitelné i tehdy, když její Party není aktuálně dostupná pro standardní nové business použití.
95. Zda je konkrétní nová Counterparty nebo Role operace dovolena vůči archived Party se řídí Party lifecycle/policy pravidly; Counterparty nesmí archived Party skrytě unarchivovat ani obejít její lifecycle gate.

#### Boundary vůči ostatním doménám

96. Counterparty není CRM profile, opportunity ani pipeline stage.
97. Counterparty není Commerce customer account/profile.
98. Counterparty není Procurement vendor profile nebo operational status.
99. Counterparty Role nevlastní modulově specifické profile/workflow facts.
100. Consuming domain může Counterparty a její Role používat, ale vlastní svůj canonical profile/workflow state samostatně.
101. Contract, order, invoice nebo purchase může být evidence commercial/contractual contextu, ale není samotná Counterparty.
102. Party Relationship je samostatný real-world relationship fact mezi Party a není Counterparty Role ani Principal authority.

#### Authorization boundary

103. Counterparty nevytváří Principal.
104. Vznik Counterparty sám neuděluje žádnému Principalu permission nebo B2B authority.
105. CUSTOMER sama nedává Principalu právo nakupovat za Counterparty.
106. SUPPLIER sama nedává Principalu žádné systémové oprávnění.
107. Principal → Counterparty authorization je samostatný canonical authorization fact.
108. Role add automaticky Principal authorization nevytváří.
109. Role end automaticky Principal authorization nerevokuje.
110. SpiceDB/authorization graph není business ontology Counterparty a jejích rolí.

### G. Klíčové výjimky a hraniční situace

**ACME je jedna ORGANIZATION Party a obchoduje s Legal Entity A i B** — ACME zůstává jedna Party; vznikají dva legal-entity-scoped Counterparty contexts, jeden vůči A a jeden vůči B.

**Jan je PERSON a nakupuje přímo od Legal Entity A** — PERSON může být Counterparty; Counterparty není omezena pouze na firmy.

**Máme konkrétní Party, ale její Party Type je zatím UNRESOLVED** — pokud je bezpečně doloženo, že jde o jeden konkrétní subjekt a existuje skutečný commercial/contractual relationship vůči Legal Entity A, samotný UNRESOLVED type nemusí Counterparty blokovat. Flow si však nesmí domyslet PERSON/ORGANIZATION; případný type-sensitive downstream requirement může vyžádat resolution.

**ACME je pouze CRM prospect** — samotný prospect status Counterparty nezakládá.

**Legacy source má `customer=true`, ale neumíme určit managed Legal Entity** — legacy flag sám nestačí k canonical Counterparty, protože chybí legal-entity scope.

**Commercial relationship je potvrzený, ale neumíme jej zatím klasifikovat CUSTOMER ani SUPPLIER** — Counterparty může existovat bez current role a BUSINESS_PARTNER se nepřidává jako fallback.

**ACME je současně CUSTOMER i SUPPLIER Legal Entity A** — obě roles mohou být current na stejné Counterparty.

**CUSTOMER skončí, SUPPLIER pokračuje** — ukončí se pouze CUSTOMER; Counterparty i SUPPLIER zůstávají.

**Poslední current role skončí** — Counterparty zůstává čitelný durable context s prázdným current role setem; ve V1 se nearchivuje ani neukončuje.

**Po dvou letech vznikne nový CUSTOMER relationship** — použije se stejná Counterparty a vznikne nový CUSTOMER role period; historical role period se nepřepisuje.

**Party je merged do jiné canonical Party** — Counterparty identity zůstává stejná, read používá current canonical Party a původní alias/reference context zůstává vysvětlitelný.

**Party je archived** — Counterparty a její historie se automaticky nemažou ani neukončují. Nová operace nesmí Party lifecycle obejít nebo Party implicitně unarchivovat.

**Janův Principal smí jednat za ACME** — jde o samostatnou Principal → Counterparty authority; existence Counterparty ani CUSTOMER/SUPPLIER ji nevytváří.

### H. Akceptační kritéria

- Counterparty vždy odkazuje na existující Party a jednu managed Legal Entity v odpovídajícím tenant scope.
- Counterparty vzniká pouze při provenance-backed commercial/contractual relationshipu.
- Pouhá znalost nebo reference Party Counterparty nezakládá.
- PERSON i ORGANIZATION mohou být Counterparty.
- UNRESOLVED Party není automaticky vyloučena, pokud jde o bezpečně konkrétní Party a relationship je doložen; typ se nesmí domýšlet.
- Pro Party + managed Legal Entity existuje nejvýše jeden durable canonical Counterparty context.
- Stejná Party může mít samostatné Counterparties vůči různým managed Legal Entities.
- Counterparty může vzniknout a existovat bez current CUSTOMER/SUPPLIER role.
- BUSINESS_PARTNER není fallback.
- V1 production roles jsou CUSTOMER a SUPPLIER.
- CUSTOMER a SUPPLIER mohou koexistovat.
- Role mají provenance-backed temporal lifecycle a zachovanou historii.
- Equivalent overlapping duplicate stejné role nevzniká.
- Obnovení po skutečném role end vytváří nový role period na stejné Counterparty.
- Counterparty může mít nula current roles.
- Ve V1 nemá Counterparty samostatný archive/end lifecycle.
- Ukončení poslední role Counterparty nemaže, nearchivuje ani neukončuje.
- Base read vrací current canonical Party, managed Legal Entity a current roles.
- Historical role není prezentována jako current a zůstává dostupná v historii.
- Party merge Counterparty identity/reference nerozbíjí.
- Party archive automaticky Counterparty ani roles neukončuje.
- Counterparty ani její roles samy nevytvářejí Principal authorization.

### I. BDD scénáře v Gherkinu

```gherkin
Feature: Counterparty

  Rule: Counterparty je commercial nebo contractual context Party vůči jedné managed Legal Entity

    Scenario: ORGANIZATION Party začne obchodovat s Legal Entity A
      Given ACME existuje jako canonical ORGANIZATION Party
      And Legal Entity A existuje jako managed Legal Entity ve stejném tenant scope
      And provenance-backed evidence potvrzuje commercial nebo contractual relationship
      When vznikne Counterparty
      Then vznikne jeden Counterparty context ACME vůči Legal Entity A
      And nová ACME Party nevznikne

    Scenario: PERSON může být Counterparty
      Given Jan existuje jako canonical PERSON Party
      And Legal Entity A s Janem má provenance-backed commercial nebo contractual relationship
      When vznikne Counterparty
      Then Counterparty může odkazovat na Janovu PERSON Party
      And eligibility nesmí být omezena pouze na ORGANIZATION

    Scenario: UNRESOLVED Party může mít doložený Counterparty context
      Given existuje canonical UNRESOLVED Party reprezentující jeden konkrétní real-world subjekt
      And provenance-backed evidence potvrzuje commercial nebo contractual relationship s Legal Entity A
      But Party Type zatím nelze bezpečně určit jako PERSON nebo ORGANIZATION
      When vznikne Counterparty
      Then samotný UNRESOLVED Party Type nemusí Counterparty blokovat
      And systém nesmí kvůli Counterparty domyslet PERSON ani ORGANIZATION

  Rule: Pouhá znalost Party Counterparty nezakládá

    Scenario: ACME je pouze CRM prospect
      Given ACME existuje jako Party
      And CRM ji eviduje jako prospect
      But není potvrzen commercial ani contractual relationship s Legal Entity A
      When se Counterparty eligibility vyhodnotí
      Then Counterparty nesmí vzniknout pouze z prospect statusu

    Scenario: Legacy customer flag nemá legal-entity scope
      Given legacy source označuje ACME jako customer
      But není bezpečně určena managed Legal Entity, vůči které fact platí
      When se canonical Counterparty vyhodnotí
      Then legacy flag sám nesmí vytvořit Counterparty

  Rule: Party + managed Legal Entity mají jeden durable Counterparty context

    Scenario: Counterparty už existuje
      Given ACME má Counterparty vůči Legal Entity A
      When další business flow potřebuje stejný Party + Legal Entity context
      Then druhá canonical Counterparty nesmí vzniknout

    Scenario: Stejná Party obchoduje s jinou Legal Entity
      Given ACME má Counterparty vůči Legal Entity A
      And provenance-backed evidence potvrzuje relationship s Legal Entity B
      When vznikne Counterparty pro Legal Entity B
      Then ACME zůstává jedna canonical Party
      And existují dva samostatné legal-entity-scoped Counterparty contexts

  Rule: Counterparty může existovat bez current role

    Scenario: Commercial context je potvrzen, ale production role není klasifikována
      Given commercial nebo contractual relationship vůči Legal Entity A je potvrzen
      And není potvrzen current CUSTOMER ani SUPPLIER
      When Counterparty existuje
      Then current role set může být prázdný
      And BUSINESS_PARTNER se nesmí automaticky vytvořit

  Rule: Jedna Counterparty může mít více různých rolí

    Scenario: ACME je customer i supplier Legal Entity A
      Given ACME má Counterparty vůči Legal Entity A
      And provenance-backed evidence potvrzuje customer relationship
      And provenance-backed evidence potvrzuje supplier relationship
      When se Counterparty Roles vyhodnotí
      Then CUSTOMER může být current
      And SUPPLIER může být současně current

  Rule: Role lifecycle je oddělený od Counterparty identity

    Scenario: CUSTOMER skončí, SUPPLIER pokračuje
      Given Counterparty má current CUSTOMER
      And current SUPPLIER
      And provenance-backed evidence potvrzuje end CUSTOMER
      When nastane CUSTOMER effective end
      Then CUSTOMER již není current
      And SUPPLIER zůstává current
      And Counterparty identity zůstává stejná

    Scenario: Poslední current role skončí
      Given Counterparty má pouze current CUSTOMER
      And provenance-backed evidence potvrzuje jeho end
      When nastane effective end CUSTOMER
      Then Counterparty zůstává existující
      And current role set je prázdný
      And Counterparty se ve V1 automaticky nearchivuje ani neukončuje
      And BUSINESS_PARTNER se nesmí vytvořit jako fallback

    Scenario: Historical customer relationship se později obnoví
      Given Counterparty má historical ukončený CUSTOMER period
      And momentálně nemá current CUSTOMER
      And nová provenance-backed evidence potvrzuje nový customer relationship
      When je CUSTOMER znovu přidán
      Then použije se stejná Counterparty
      And vznikne nový CUSTOMER role period
      And původní historical period zůstává zachovaný

  Rule: Counterparty Read zachovává legal-entity scope a historii

    Scenario: ACME má různé role vůči A a B
      Given ACME je jedna canonical Party
      And Counterparty A má current CUSTOMER
      And Counterparty B má current SUPPLIER
      When je načtena Counterparty A
      Then read vrátí ACME jako current canonical Party
      And Legal Entity A
      And current CUSTOMER
      And nesmí přidat SUPPLIER z Counterparty B

    Scenario: Counterparty nemá žádnou current role
      Given Counterparty stále existuje
      And nemá žádnou current role
      When je Counterparty načtena
      Then read uspěje
      And current role set je prázdný
      And Counterparty nesmí být považována za not found nebo ended pouze kvůli role countu

  Rule: Party merge nerozbije Counterparty

    Scenario: Party byla merged
      Given Counterparty historicky odkazuje na Party reference
      And tato Party byla merged do current canonical Party
      When je Counterparty načtena
      Then Counterparty identity zůstává stejná
      And read používá current canonical Party
      And původní stored nebo alias reference context zůstává vysvětlitelný
      And Counterparty Roles se merge samotným nemění

  Rule: Party archive neukončuje Counterparty automaticky

    Scenario: Party je archived
      Given existuje Counterparty a její role history
      When Party přejde do archived lifecycle state
      Then Counterparty ani její role history se automaticky nemažou
      And Counterparty se tím sama automaticky neukončí
      And nová Counterparty operace nesmí obejít Party lifecycle policy

  Rule: Counterparty není authorization

    Scenario: Counterparty má CUSTOMER
      Given ACME má Counterparty vůči Legal Entity A
      And Counterparty má current CUSTOMER
      When se posuzuje oprávnění Principalu jednat za ACME
      Then Counterparty ani CUSTOMER samy žádné permission neposkytují

    Scenario: Role skončí, Principal má samostatnou authority
      Given Principal má samostatný authorization grant vůči Counterparty
      And Counterparty má current CUSTOMER
      When CUSTOMER skončí
      Then role end nesmí automaticky revokovat Principal authorization
```

### J. Explicitní hypotézy

Žádná hypotéza neblokuje GOLD.

Project owner explicitně potvrdil V1 variantu, ve které Counterparty **nemá vlastní archive/end lifecycle** a zůstává durable context i při nulovém počtu current roles.

Domain-modeling review zpřesnil původní parent otázku „PERSON nebo ORGANIZATION“ tak, aby byla konzistentní s canonical Party modelem: Counterparty není omezená na ORGANIZATION; PERSON je legitimní a `UNRESOLVED` není technický třetí druh ani automatický zákaz Counterparty. Závazné je, že musí jít o existující canonical Party jednoho konkrétního subjektu a commercial/contractual relationship musí být bezpečně doložený. Type-sensitive downstream flow může vyžadovat resolution, ale nesmí si Party Type domýšlet.

Přesný technický mechanismus Counterparty persistence, uniqueness, ResourceRef shape, role storage, history endpointu, overlap detection, audit storage nebo event delivery není součástí této business specifikace.

## Implementation fix

Counterparty je durable context `Party × Legal Entity`, nikoli další Party ani globální customer/supplier flag.

- Vynutit unique `(tenantId, partyId, legalEntityId)` atomicky i při concurrent create.
- Counterparty Actions: `legalEntityScope: required`, permission target konkrétní Legal Entity nebo Counterparty.
- Create vyžaduje provenance-backed commercial/contractual evidence; pouhá znalost Party nestačí.
- Counterparty může existovat bez current role; role periods jsou samostatné.
- V1 Role Types pouze `CUSTOMER` a `SUPPLIER`; `BUSINESS_PARTNER` není production role.
- Odebrání poslední role nemaže ani automaticky neukončuje Counterparty.
- Intercompany vztah dvou managed Legal Entities není Counterparty v tomto modelu.

Canonical fix: #313.
