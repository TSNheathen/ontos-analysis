## GOLD — domain-modeling reviewed

### A. Executive summary

`PARTY_TYPE` je canonical fact Party, který odpovídá pouze na otázku:

> **Jakého druhu reálný subjekt tato Party představuje, pokud je jeho povaha bezpečně známá?**

V1 používá právě tři canonical hodnoty:

- `PERSON`
- `ORGANIZATION`
- `UNRESOLVED`

`PERSON` reprezentuje konkrétního člověka.

`ORGANIZATION` reprezentuje konkrétní organizovaný reálný subjekt, který není konkrétním člověkem.

`UNRESOLVED` je záměrně epistemická hodnota v rámci stejného canonical Party Type factu: nepopisuje třetí druh reálného subjektu, ale pravdivě říká, že Party představuje jeden konkrétní reálný subjekt, jehož povahu zatím neumíme bezpečně rozhodnout jako `PERSON` nebo `ORGANIZATION`.

Party Type není business role, relationship, oprávnění ani systémová identita. `Customer`, `Supplier`, Counterparty, employee/contact role, Principal, CRM profile nebo Commerce profile proto nejsou Party Types a samy Party Type nemění.

Resolution původně neznámého typu `UNRESOLVED → PERSON/ORGANIZATION` je enrichment a zachovává stejnou Party identity a existující reference.

Pokud byl dříve potvrzený type chybný, jde o Party Correction. Correction může proběhnout přímo `PERSON → ORGANIZATION` nebo `ORGANIZATION → PERSON`, pokud je nový správný type bezpečně znám. `UNRESOLVED` se nepoužívá jako technický mezistav při každé změně.

### B. Business cíl

Poskytnout malou, stabilní a jednoznačnou klasifikaci samotné povahy Party, kterou mohou bezpečně používat ostatní business pravidla.

Model musí umožnit:

- bezpečně rozlišit člověka od organizovaného subjektu,
- pravdivě vyjádřit, že povahu konkrétní Party zatím neznáme,
- zpřesnit původně neznámý type bez změny identity,
- opravit dříve chybnou klasifikaci,
- zabránit tomu, aby se z Party Type stala obecná taxonomy business rolí nebo modulových profilů.

### C. Aktéři

- **Party Registry** — vlastní tenant-scoped canonical Party identity a její Party Type.
- **Party Create flow** — při vzniku Party rozhoduje podle dostupné evidence, zda je type `PERSON`, `ORGANIZATION` nebo `UNRESOLVED`.
- **Party Update / enrichment flow** — zpřesňuje `UNRESOLVED` na `PERSON` nebo `ORGANIZATION`, pokud nová evidence bezpečně určí povahu subjektu.
- **Party Correction flow** — opravuje dříve potvrzený, ale chybný Party Type.
- **Business consumers** — mohou být type-agnostic, nebo mohou vlastním business pravidlem vyžadovat konkrétní resolved Party Type.

### D. Scope

Do `PARTY_TYPE` patří:

- canonical katalog Party Types,
- význam `PERSON`,
- význam `ORGANIZATION`,
- význam `UNRESOLVED`,
- hranice mezi těmito hodnotami,
- význam evidence potřebné k bezpečné type classification,
- sparse versus unresolved semantics,
- type enrichment,
- type correction,
- povolené type transitions,
- zachování Party identity při type enrichment/correction,
- hranice Party Type vůči business rolím, relationships a systémovým identitám.

### E. Mimo scope

`PARTY_TYPE` neřeší:

- Customer, Supplier nebo Business Partner klasifikaci,
- Counterparty role,
- buyer/approver role,
- employee/contact relationships,
- CRM Lead/Contact/Customer profile,
- Commerce Customer profile,
- Principal, login, credentials nebo authorization,
- Party Matching,
- Duplicate Candidate,
- Party Merge,
- konkrétní Official Identifier Types,
- konkrétní mechanismus získávání evidence,
- managed Legal Entity jako další Party Type,
- právní formu organizace jako Party Type,
- obecnou data-quality klasifikaci.

### F. Business pravidla

1. Každá canonical Party má právě jeden aktuální `PARTY_TYPE`.
2. V1 podporuje právě tři canonical Party Type values: `PERSON`, `ORGANIZATION`, `UNRESOLVED`.
3. Katalog těchto tří hodnot je pro V1 uzavřený.
4. Další business klasifikace se nesmí přidávat jako Party Types pouze proto, že popisují významný business kontext.
5. `PERSON` znamená, že Party představuje jednoho konkrétního člověka.
6. Klasifikace jako `PERSON` vyžaduje pozitivní evidence, že konkrétní subjekt je člověk.
7. Samotné jméno nebo person-like label není dostatečná evidence pro `PERSON`.
8. `PERSON` může být sparse.
9. Chybějící Contact Points nebo Official Identifier samy nemění bezpečně známého člověka na `UNRESOLVED`.
10. `ORGANIZATION` znamená, že Party představuje jeden konkrétní organizovaný reálný subjekt, který není konkrétním člověkem.
11. `ORGANIZATION` není omezena na obchodní společnosti ani konkrétní právní formu.
12. Existence konkrétního Official Identifieru, například českého IČO, není obecnou podmínkou `ORGANIZATION`.
13. `ORGANIZATION` může být sparse.
14. Pokud evidence potvrzuje jeden konkrétní Party subjekt, ale bezpečně neurčuje `PERSON` ani `ORGANIZATION`, Party Type je `UNRESOLVED`.
15. `UNRESOLVED` není třetí ontologický druh reálného subjektu; vyjadřuje nevyřešenou znalost Party Type u již konkrétní Party identity.
16. `UNRESOLVED` neznamená pouze „máme neúplná data“.
17. UNRESOLVED Party musí stále představovat jeden konkrétní reálný Party subjekt.
18. Pokud evidence nestačí ani k potvrzení existence jednoho konkrétního reálného Party subjektu, nejde pouze o problém Party Type a nesmí být automaticky vytvořena UNRESOLVED Party jako placeholder.
19. `UNRESOLVED` není Party Candidate.
20. `UNRESOLVED` není Duplicate Candidate.
21. `UNRESOLVED` není technický importní nebo staging stav.
22. `UNRESOLVED` může legitimně zůstat dlouhodobým canonical Party Type.
23. Neexistuje globální povinnost všechny UNRESOLVED Party časem resolve.
24. Konkrétní business flow může vyžadovat resolved Party Type.
25. Flow vyžadující `PERSON` nesmí předpokládat, že `UNRESOLVED` je PERSON.
26. Flow vyžadující `ORGANIZATION` nesmí předpokládat, že `UNRESOLVED` je ORGANIZATION.
27. `UNRESOLVED → PERSON` je enrichment, pokud původní stav pravdivě znamenal „Party Type zatím neznáme“.
28. `UNRESOLVED → ORGANIZATION` je za stejné podmínky enrichment.
29. Type enrichment zachovává stejnou canonical Party identity.
30. Existující reference na Party zůstávají při enrichmentu referencemi na tentýž subjekt.
31. Pokud byl dříve potvrzený `PERSON` nebo `ORGANIZATION` ve skutečnosti chybný, změna není enrichment.
32. Oprava potvrzeného chybného Party Type musí proběhnout přes Party Correction.
33. Pokud je nový správný Party Type při correction bezpečně znám, je povolen přímý `PERSON → ORGANIZATION` nebo `ORGANIZATION → PERSON`.
34. Correction nemusí uměle přecházet přes `UNRESOLVED`.
35. `UNRESOLVED` se používá pouze tehdy, když je Party Type skutečně neznámý, nikoli jako workflow waypoint.
36. Customer není Party Type.
37. Supplier není Party Type.
38. Counterparty není Party Type.
39. Principal není Party Type.
40. Business role, relationship, modulový profile ani systémové oprávnění samy Party Type nemění.
41. Získání nebo ztráta loginu/Principalu Party Type nemění.
42. Jeden člověk s více relationships zůstává `PERSON`.
43. Jedna organizace s více Customer/Supplier rolemi zůstává `ORGANIZATION`.
44. Pojmy jako sole trader, institution, nonprofit, guest, customer, supplier, employee nebo contact nejsou ve V1 samostatnými canonical Party Types pouze kvůli této charakteristice.
45. Pokud některý z těchto významů potřebuje explicitní business model, musí být reprezentován vhodným samostatným factem, relationship, role nebo modulovým profilem.

### G. Klíčové výjimky a hraniční situace

**Person-like název** — `Jan Novák Consulting` sám neurčuje `PERSON`. Pokud víme, že jde o konkrétní Party, ale její povaha není bezpečně známá, použije se `UNRESOLVED`.

**Sparse PERSON** — Jan je bezpečně identifikovaný jako člověk, ale nemáme telefon, e-mail ani person-specific Official Identifier. Party Type je stále `PERSON`.

**Sparse ORGANIZATION** — existence konkrétní organizace je bezpečně známá, ale nemáme IČO. Party Type je stále `ORGANIZATION`.

**Technický importní záznam** — importní row `XYZ` bez dostatečné evidence jednoho konkrétního reálného subjektu nemá automaticky Party Type `UNRESOLVED`.

**Dlouhodobý UNRESOLVED** — pokud business flow nepotřebuje konkrétní type a nepřichází další evidence, může Party legitimně zůstat `UNRESOLVED`.

**Type-sensitive flow** — pokud business pravidlo vyžaduje `ORGANIZATION`, `UNRESOLVED` nemůže být za organizaci pouze považováno.

**UNRESOLVED se zpřesní** — nová evidence potvrdí člověka. `UNRESOLVED → PERSON` je enrichment a Party identity zůstává stejná.

**Potvrzený type byl chybný** — Party byla klasifikována jako PERSON, ale nová authoritative evidence bezpečně prokáže ORGANIZATION. Jde o Party Correction `PERSON → ORGANIZATION`; není nutný umělý mezistav `UNRESOLVED`.

**Customer a Supplier zároveň** — Party je stále jedna `ORGANIZATION`; Customer a Supplier jsou samostatné business role/facts.

**PERSON získá login** — Party zůstává `PERSON`. Principal je samostatný concept.

**Sole trader** — skutečnost, že člověk podniká, sama nezavádí čtvrtý Party Type. Pokud canonical subjekt představuje člověka, Party Type je `PERSON`; podnikatelský význam se modeluje mimo základní Party Type taxonomy.

### H. Akceptační kritéria

- Každá Party má právě jeden aktuální Party Type.
- V1 podporuje pouze `PERSON`, `ORGANIZATION`, `UNRESOLVED`.
- `UNRESOLVED` je explicitní stav nevyřešené znalosti type konkrétní Party, nikoli třetí druh reálného subjektu.
- Customer, Supplier, Counterparty ani Principal nejsou Party Types.
- PERSON vyžaduje bezpečnou pozitivní evidence lidského typu.
- ORGANIZATION nevyžaduje konkrétní právní formu ani IČO.
- Sparse data sama nevedou na UNRESOLVED.
- UNRESOLVED vždy reprezentuje konkrétní reálný Party subjekt.
- Technický artefakt sám nestačí na UNRESOLVED Party.
- UNRESOLVED může být dlouhodobý canonical stav.
- Type-sensitive business flow může před pokračováním vyžadovat resolution.
- `UNRESOLVED → PERSON/ORGANIZATION` je enrichment.
- Enrichment zachovává Party identity a existující reference.
- Dříve chybně potvrzený type se opravuje přes Party Correction.
- Přímá correction `PERSON ↔ ORGANIZATION` je dovolena, pokud nový správný type bezpečně známe.
- Correction nemusí používat UNRESOLVED jako mezistav.
- Business role, relationship ani Principal lifecycle Party Type nemění.
- Nové business klasifikace se nepřidávají automaticky jako další Party Types.

### I. BDD scénáře v Gherkinu

```gherkin
Feature: Party Type

  Rule: Party má právě jeden canonical Party Type

    Scenario: Party představuje konkrétního člověka
      Given evidence bezpečně potvrzuje jednoho konkrétního člověka
      When je určen Party Type
      Then Party Type je PERSON

    Scenario: Party představuje konkrétní organizovaný subjekt
      Given evidence bezpečně potvrzuje jeden konkrétní organizovaný reálný subjekt
      And subjekt není konkrétním člověkem
      When je určen Party Type
      Then Party Type je ORGANIZATION

    Scenario: Party je konkrétní, ale její type zatím není bezpečně znám
      Given evidence potvrzuje jeden konkrétní reálný Party subjekt
      And evidence bezpečně neurčuje PERSON ani ORGANIZATION
      When je určen Party Type
      Then Party Type je UNRESOLVED

  Rule: V1 používá uzavřený katalog canonical Party Types

    Scenario: ORGANIZATION se stane Customer a Supplier
      Given Party má type ORGANIZATION
      When získá Customer role
      And získá Supplier role
      Then Party Type zůstává ORGANIZATION
      And nevzniká nový Party Type CUSTOMER
      And nevzniká nový Party Type SUPPLIER

    Scenario: PERSON vystupuje jako employee a contact
      Given Party má type PERSON
      When člověk získá employee relationship
      And contact relationship
      Then Party Type zůstává PERSON
      And role ani relationships nevytvářejí nový Party Type

  Rule: Sparse data sama neurčují UNRESOLVED

    Scenario: Sparse člověk má bezpečně známý type
      Given evidence bezpečně potvrzuje konkrétního člověka
      And nejsou známy některé Contact Points
      And není znám person-specific Official Identifier
      When je určen Party Type
      Then Party Type je PERSON

    Scenario: Sparse organizace má bezpečně známý type
      Given evidence bezpečně potvrzuje konkrétní organizovaný subjekt
      And není znám Official Identifier
      When je určen Party Type
      Then Party Type je ORGANIZATION

  Rule: UNRESOLVED vyjadřuje neznámý type konkrétní Party

    Scenario: Technický artefakt nereprezentuje potvrzenou Party
      Given source obsahuje importní row, label nebo provider-issued external ID
      And není dost evidence, že reprezentuje jeden konkrétní reálný Party subjekt
      When se rozhoduje o Party classification
      Then záznam nesmí automaticky dostat Party Type UNRESOLVED

    Scenario: UNRESOLVED může zůstat dlouhodobě unresolved
      Given Party má type UNRESOLVED
      And nepřišla nová evidence určující její type
      And používaný business flow přesnější Party Type nevyžaduje
      When Party zůstává používána
      Then není povinné resolve její Party Type pouze kvůli času

  Rule: Type-sensitive flow nesmí neznámý type hádat

    Scenario: Operace vyžaduje ORGANIZATION
      Given Party má type UNRESOLVED
      And business operace vyžaduje potvrzenou ORGANIZATION
      When je operace požadována
      Then UNRESOLVED nesmí být automaticky považováno za ORGANIZATION
      And před pokračováním musí být Party Type bezpečně resolved

  Rule: Resolution původně neznámého typu je enrichment

    Scenario: UNRESOLVED Party je později potvrzena jako PERSON
      Given Party má type UNRESOLVED
      And nová evidence bezpečně potvrzuje konkrétního člověka
      When je Party Type zpřesněn
      Then Party Type se změní na PERSON
      And Party identity zůstává stejná
      And existující reference zůstávají platné
      And změna je enrichment

    Scenario: UNRESOLVED Party je později potvrzena jako ORGANIZATION
      Given Party má type UNRESOLVED
      And nová evidence bezpečně potvrzuje konkrétní organizovaný subjekt
      When je Party Type zpřesněn
      Then Party Type se změní na ORGANIZATION
      And Party identity zůstává stejná
      And změna je enrichment

  Rule: Chybný potvrzený Party Type se opravuje jako correction

    Scenario: PERSON byl ve skutečnosti ORGANIZATION
      Given Party byla dříve potvrzena jako PERSON
      And nová evidence bezpečně prokáže, že správný Party Type je ORGANIZATION
      When je Party Type opraven přes Party Correction
      Then Party Type se může změnit přímo z PERSON na ORGANIZATION
      And není nutný mezistav UNRESOLVED
      And Party identity zůstává stejná

    Scenario: ORGANIZATION byla ve skutečnosti PERSON
      Given Party byla dříve potvrzena jako ORGANIZATION
      And nová evidence bezpečně prokáže, že správný Party Type je PERSON
      When je Party Type opraven přes Party Correction
      Then Party Type se může změnit přímo z ORGANIZATION na PERSON
      And není nutný mezistav UNRESOLVED
      And Party identity zůstává stejná

  Rule: Principal není Party Type

    Scenario: PERSON získá možnost autentizace
      Given Party má type PERSON
      When člověk získá Principal a login
      Then Party Type zůstává PERSON

    Scenario: PERSON ztratí login
      Given Party má type PERSON
      And člověk má Principal
      When možnost autentizace skončí
      Then Party Type zůstává PERSON
```

### J. Explicitní hypotézy

Žádná hypotéza neblokuje GOLD.

V1 je záměrně postavena na malé canonical klasifikaci `PERSON | ORGANIZATION | UNRESOLVED`.

Domain-modeling review zpřesnil zejména význam `UNRESOLVED`: jde o epistemickou hodnotu v rámci canonical Party Type factu — vyjadřuje, že povaha již konkrétní Party identity zatím není bezpečně známá. Nesmí být interpretována jako třetí ontologický druh subjektu ani jako technický workflow stav.

Pokud pozdější discovery přinese potřebu rozlišovat další charakteristiky Party — například právní formu, podnikatelský status, institucionální kategorii nebo obchodní roli — výchozí pravidlo je modelovat je jako samostatné domain facts, relationships, roles nebo modulové profily, nikoli automaticky rozšiřovat `PARTY_TYPE`.

## Implementation fix

V1 Party Type katalog je uzavřený:

```text
PERSON
ORGANIZATION
UNRESOLVED
```

- `ORGANIZATION` neobsahuje managed Legal Entity a nesmí ji mirrorovat.
- `UNRESOLVED` znamená jeden konkrétní reálný subjekt s neznámým person/organization typem, ne staging row nebo chybějící pole.
- `UNRESOLVED → PERSON|ORGANIZATION` je enrichment.
- `PERSON ↔ ORGANIZATION` po přijaté klasifikaci je Party Correction.
- Customer/Supplier, Principal, employee status, CRM profil ani Contact Point typ nikdy nemění Party Type.
- Type rules a evidence threshold musí být versioned a použité shodně v Create, Matching i Correction.

Canonical fix: #313.
