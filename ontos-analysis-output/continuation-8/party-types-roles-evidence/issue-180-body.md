## GOLD — domain-modeling reviewed

### A. Executive summary

`PARTY` je tenant-scoped canonical business resource reprezentující **jeden konkrétní reálný subjekt**, který OntOS potřebuje dlouhodobě znát a sdílet mezi business moduly.

Party odpovídá na otázku:

> **Který konkrétní reálný subjekt v rámci tohoto tenantu známe?**

Party sama neříká, zda je subjekt Customer, Supplier, Counterparty, kontaktní osoba, Principal nebo uživatel systému. Business role, relationships, modulové profily, autentizace a oprávnění mají vlastní domain ownership a pouze na Party odkazují.

Každá canonical Party má právě jeden aktuální Party Type:

- `PERSON` — konkrétní člověk,
- `ORGANIZATION` — konkrétní organizovaný reálný subjekt,
- `UNRESOLVED` — canonical Party jednoho konkrétního reálného subjektu, jehož povahu zatím neumíme bezpečně rozhodnout jako PERSON nebo ORGANIZATION.

`UNRESOLVED` není třetí ontologický druh subjektu ani technický placeholder; je to pravdivé vyjádření dosud nevyřešené znalosti Party Type.

Party identity je canonical **v rámci jednoho tenantu**. Stejný real-world subjekt může mít samostatnou Party v jiném tenantu; cross-tenant correlation nesmí vytvořit jednu mutable globální Party.

`party.registry` je System of Record pro tenant-scoped Party identity. Ostatní moduly používají Party reference a vlastní pouze svůj business kontext.

Managed Legal Entity je oddělený canonical concept. Pokud tentýž reálný subjekt již existuje jako managed Legal Entity, Party Registry nesmí automaticky vytvořit mirror ORGANIZATION Party. Případná reprezentace stejného subjektu přes obě domain boundaries vyžaduje explicitní cross-domain identity/link rule.

### B. Business cíl

Poskytnout stabilní shared identity layer pro osoby a organizace, aby všechny OntOS business moduly mohly odkazovat na tentýž reálný subjekt bez vytváření vlastních canonical kopií podle:

- business role,
- source systému,
- modulu,
- relationship,
- systémového účtu,
- nebo aktuálního lifecycle.

Model musí současně umožnit:

- bezpečný vznik nové Party bez vytváření identity duplicit,
- sparse a `UNRESOLVED` Party,
- pozdější enrichment stejné identity,
- opravu dříve chybného identity tvrzení přes Correction,
- merge skutečných duplicit bez rozbití historických referencí,
- archive/unarchive bez ztráty canonical identity,
- použití stejné Party napříč CRM, Commerce a dalšími moduly.

### C. Aktéři

- **Party Registry** — System of Record pro tenant-scoped canonical Party identity, Party Type a Party-owned lifecycle/state.
- **Business/import flow** — přináší Party Candidate nebo potřebuje existující Party použít.
- **Business module** — CRM, Commerce a další consumers Party reference; vlastní svůj business profil a workflow, nikoli alternativní canonical Party identity.
- **Party Matching** — rozhoduje, zda Candidate odpovídá existující Party nebo zda může pokračovat create nové identity.
- **Party Correction** — opravuje dříve chybně tvrzené identity facts.
- **Party Merge** — řeší situaci, kdy dvě již existující Party reprezentují tentýž reálný subjekt.
- **Principal/auth context** — samostatný systémový actor concept; není Party identity.
- **Managed Legal Entity context** — samostatný canonical concept tenantem spravované accounting/operating company; není automatickým mirror ORGANIZATION Party.

### D. Scope

Do `PARTY` patří:

- tenant-scoped existence canonical Party,
- stabilní Party identity a reference,
- invariant „jeden konkrétní reálný subjekt“,
- Party Type `PERSON | ORGANIZATION | UNRESOLVED`,
- sparse Party,
- Party Create lifecycle,
- canonical Party Read,
- Party-owned Update/enrichment,
- Party archive/unarchive,
- zachování reference integrity,
- high-level hranice vůči Matching, Correction a Merge,
- hranice vůči business roles, Party Relationships a Counterparty,
- hranice vůči Principal/auth identity,
- hranice vůči modulovým business profilům,
- hranice vůči managed Legal Entity,
- shared použití Party napříč business moduly,
- tenant isolation a cross-tenant identity boundary.

### E. Mimo scope

`PARTY` samo neřeší:

- Customer/Supplier role lifecycle,
- Counterparty role lifecycle,
- Party Relationship lifecycle,
- Official Identifier lifecycle,
- Contact Point lifecycle,
- CRM nebo Commerce business profile,
- employee profile,
- Principal, login, credentials nebo authorization,
- konkrétní Matching rules a confidence,
- Duplicate Candidate review,
- detailní Correction rules,
- Merge algorithm,
- Party Search,
- Customer 360,
- provider-specific external-ID mapping lifecycle,
- managed Legal Entity lifecycle,
- globální mutable identity napříč tenanty.

Tyto concepts mohou Party referencovat nebo ovlivňovat práci s její identitou, ale nejsou samotnou Party.

### F. Business pravidla

1. Party reprezentuje právě jeden konkrétní reálný subjekt.
2. Party identity je canonical v rámci jednoho tenantu.
3. `party.registry` je System of Record pro tenant-scoped Party identity.
4. Stejný real-world subjekt v jiném tenantu není automaticky stejná canonical Party.
5. Cross-tenant correlation nesmí změnit několik tenant-owned Party identities na jednu mutable globální Party.
6. Ostatní business moduly používají shared Party reference a nesmějí vlastnit alternativní canonical person/organization identity místo Party Registry.
7. Jeden business subjekt může být používán více moduly současně prostřednictvím stejné Party.
8. Business role nevytváří novou Party identity.
9. Party není Customer.
10. Party není Supplier.
11. Party není Counterparty.
12. Party není Principal, login, credential ani user account.
13. Party není employee/contact role ani permission grant.
14. Přidání nebo odebrání business role samo Party nevytváří, nemaže ani nearchivuje.
15. Party Relationship je samostatný business fact a sama nedefinuje novou Party identity.
16. Každá canonical Party má právě jeden aktuální Party Type.
17. V1 podporuje právě `PERSON`, `ORGANIZATION` a `UNRESOLVED`.
18. `PERSON` reprezentuje konkrétního člověka.
19. `ORGANIZATION` reprezentuje konkrétní organizovaný reálný subjekt, který není konkrétním člověkem.
20. `UNRESOLVED` vyjadřuje nevyřešenou znalost Party Type u již konkrétní Party identity; není třetím druhem reálného subjektu.
21. Sparse data sama nejsou důvodem pro `UNRESOLVED`.
22. Pokud evidence nestačí ani k potvrzení jednoho konkrétního reálného subjektu, canonical Party nesmí vzniknout jako technický `UNRESOLVED` placeholder.
23. Před vznikem nové Party pracuje create flow s Party Candidate.
24. Party Candidate ještě není Party a nemá canonical Party ID.
25. Source Record Reference ani provider-issued external ID samy nejsou Party identity ani důkazem nové Party.
26. Nový source record automaticky neznamená nový real-world subject.
27. Nová Party může vzniknout pouze tehdy, když Candidate splní business minimum existence jednoho konkrétního subjektu a matching bezpečně dovolí create.
28. Candidate musí mít provenance-backed evidence a alespoň jeden identity fact použitelný k rozlišení subjektu; jméno/název ani Official Identifier nejsou univerzálně povinné.
29. `MATCHED` znamená reuse existující Party a nesmí vytvořit další Party.
30. `NO_MATCH` pouze dovoluje pokračovat v create eligibility a nenahrazuje business minimum Candidate.
31. `AMBIGUOUS` blokuje automatický create.
32. Matching failure, timeout nebo nedostupnost není `NO_MATCH`.
33. Pokud je matching pro create povinný a nelze jej bezpečně dokončit, create se zastaví.
34. Úspěšný create vytvoří právě jednu stabilní tenant-scoped Party identity.
35. Party může vzniknout jako sparse PERSON nebo ORGANIZATION.
36. Party může vzniknout jako UNRESOLVED, pokud existence konkrétního subjektu je bezpečně potvrzená, ale Party Type nikoli.
37. Party Create nevytváří automaticky Customer, Supplier, Counterparty, Principal, login ani modulový business profil.
38. Party Read musí umět resolve stabilní Party reference na současnou canonical Party.
39. Základní Party Read vrací canonical Party identity/reference, Party Type a Party lifecycle state.
40. Canonical Party-level display/name fact může být součástí read, pokud jej Party model vlastní a fact existuje.
41. Official Identifiers, Contact Points, Party Relationships, Counterparties a modulové profily nejsou automaticky součástí základního Party Read contractu.
42. Archived Party zůstává čitelná; archive nesmí znamenat `not found`.
43. Merge nesmí rozbít historické Party reference.
44. Reference na absorbovanou Party musí zůstat resolvovatelná na současnou canonical Party a resolution musí umožnit rozlišit requested a canonical reference.
45. Merged alias/redirect není archived lifecycle state.
46. Party Update mění pouze explicitní Party-owned facts stejného reálného subjektu.
47. Update nesmí změnit canonical Party identity ani obejít lifecycle factu vlastněného jinou capability.
48. Official Identifier, Contact Point, Party Relationship, Counterparty role ani modulový profile se nesmějí měnit přes obecný Party Update.
49. `UNRESOLVED → PERSON/ORGANIZATION` je enrichment, pokud původní UNRESOLVED pravdivě znamenal skutečnou neznalost Party Type.
50. Enrichment zachovává stejnou Party identity a existující reference.
51. Pokud se ukáže, že dříve potvrzený identity fact byl chybný, nejde o běžný update, ale o Party Correction.
52. Potvrzený chybný `PERSON ↔ ORGANIZATION` je Correction; pokud je správný nový type bezpečně znám, není nutný umělý mezistav UNRESOLVED.
53. Obecný Party Update nesmí být fallback pro fact bez jasného domain ownera.
54. Každý běžný Party Update je auditovatelný minimálně přes měněný fact, old/new state, actor/source a čas.
55. Party Archive není delete a nemaže canonical Party identity ani historii.
56. Archive zachovává Party ID a historické reference.
57. Archived Party zůstává canonical Party a zůstává čitelná.
58. Archived Party není standardně dostupná pro nové business selections/operations, dokud není unarchived.
59. Party Archive neznamená real-world zánik osoby nebo organizace.
60. Archive automaticky neukončuje Party Relationships, Counterparty roles ani modulové profily.
61. Ukončení Relationship, role nebo modulového profilu samo Party nearchivuje.
62. Unarchive obnovuje tutéž canonical Party identity a nevytváří nové Party ID.
63. Před unarchive musí identity/duplicate kontrola potvrdit, že obnovení aktivního používání nevytvoří identity conflict.
64. Identity ambiguity nebo potvrzená duplicita blokuje automatický unarchive a pokračuje příslušným identity review/correction/merge flow.
65. „Stejná Party“ znamená stále tentýž reálný subjekt v rámci stejného tenantu.
66. Nový fact, legitimní změna nebo nová business role o témže subjektu sama nevytváří novou Party.
67. Dvě existující Party později potvrzené jako tentýž reálný subjekt představují identity duplication problém, nikoli legitimní dvě canonical identities.
68. Managed Legal Entity není automaticky ORGANIZATION Party.
69. Pokud tentýž real-world subject již existuje jako managed Legal Entity, Party Registry nesmí automaticky vytvořit mirror ORGANIZATION Party pouze proto, že jiný flow pracuje s Party.
70. Pokud business potřebuje reprezentovat tentýž subjekt přes managed Legal Entity i Party domain boundary, musí existovat explicitní cross-domain identity/link rule; dvojí reprezentace nesmí vzniknout skrytě nebo implicitním mirroringem.

### G. Klíčové výjimky a hraniční situace

**ACME je Customer i Supplier** — stále jde o jednu ORGANIZATION Party. Customer/Supplier jsou samostatné business role.

**Jan je kontaktem dvou společností** — Jan zůstává jedna PERSON Party; vzniknou samostatné Party Relationships.

**Jan získá login** — Party zůstává PERSON; Principal a authentication lifecycle jsou samostatné.

**Nový source record `row-58142`** — source record sám neznamená novou Party. Nejdříve musí být potvrzena existence konkrétního reálného subjektu a bezpečné identity rozhodnutí.

**Person-like název `Jan Novák Consulting`** — samotný název neurčuje PERSON. Pokud je konkrétní subjekt známý, ale jeho povaha nikoli, Party může být UNRESOLVED.

**Sparse člověk** — pokud bezpečně víme, že jde o člověka, chybějící telefon, e-mail nebo Official Identifier z něj nedělá UNRESOLVED.

**Sparse organizace** — absence IČO sama nebrání ORGANIZATION, pokud organizační povaha subjektu je bezpečně známá.

**UNRESOLVED se zpřesní** — `UNRESOLVED → PERSON/ORGANIZATION` je enrichment stejné Party a zachovává reference.

**Dříve potvrzený type byl chybný** — `PERSON → ORGANIZATION` nebo opačně není běžný update; jde o Party Correction.

**Dvě Party jsou potvrzeny jako tentýž subjekt** — nejde o update jedné Party na druhou; jde o duplicate/merge problém.

**Party je archived** — stále existuje, je čitelná a historické reference fungují; pouze není standardně určena pro nové použití.

**Archived Party se po letech vrátí** — pokud identity situace zůstává bezpečná, unarchive obnoví původní Party místo create nové.

**Během archivace vznikla duplicita** — unarchive se zastaví, dokud není identity conflict vyřešen.

**Stejná ACME v jiném tenantu** — existence Party v Tenant A sama neblokuje samostatnou Party identity v Tenant B.

**Managed Legal Entity potřebovaná v Party-oriented flow** — nesmí se automaticky vytvořit mirror ORGANIZATION Party; případná druhá domain reprezentace vyžaduje explicitní cross-domain identity/link rule.

### H. Akceptační kritéria

- Party reprezentuje právě jeden konkrétní reálný subjekt.
- Party je tenant-scoped canonical identity a Party Registry je její System of Record.
- Business role, relationship, modulový profile ani Principal nejsou Party identity.
- Ostatní business moduly používají shared Party reference místo vlastní canonical identity.
- Každá Party má právě jeden Party Type z `PERSON | ORGANIZATION | UNRESOLVED`.
- `UNRESOLVED` je stav nevyřešené znalosti type konkrétní Party, nikoli technický placeholder.
- Sparse Party je legitimní.
- Party Candidate není Party.
- Source/provider reference sama Party nevytváří.
- `MATCHED` vede k reuse existující Party.
- `AMBIGUOUS` blokuje auto-create.
- Matching failure není `NO_MATCH`.
- Úspěšný create vytvoří jednu stabilní Party identity.
- Party Read funguje pro active i archived Party.
- Merged historical reference zůstává resolvovatelná na canonical Party.
- Party Update zachovává Party identity a nemůže obcházet ownership specializovaných facts.
- Enrichment a Correction mají rozdílnou business semantics.
- Archive nemaže Party ani reference a archived Party není standardně používána pro nové operace.
- Unarchive obnovuje stejnou identity a identity conflict jej blokuje.
- Role, relationships a modulové profily mají nezávislý lifecycle.
- Stejný real-world subject v jiném tenantu není automaticky stejná Party.
- Managed Legal Entity není automaticky ORGANIZATION Party; cross-domain dvojí reprezentace vyžaduje explicitní identity/link rule.

### I. BDD scénáře v Gherkinu

```gherkin
Feature: Canonical Party

  Rule: Party reprezentuje jeden konkrétní reálný subjekt v jednom tenantu

    Scenario: Organizace je používána více business moduly
      Given ACME je canonical ORGANIZATION Party v Tenant A
      When CRM používá ACME
      And Commerce používá ACME
      Then oba moduly odkazují na stejnou Party identity
      And každý modul vlastní pouze svůj business context

    Scenario: Stejný subjekt existuje v jiném tenantu
      Given ACME má Party identity v Tenant A
      When Tenant B potřebuje evidovat tutéž reálnou organizaci
      Then existence Party v Tenant A sama neznamená reuse stejné canonical Party v Tenant B

  Rule: Business role ani Principal Party identity nemění

    Scenario: Organizace je Customer i Supplier
      Given ACME je jedna ORGANIZATION Party
      When ACME získá Customer role
      And ACME získá Supplier role
      Then Party identity zůstává stejná
      And nevzniká další Party pouze kvůli business roli

    Scenario: Člověk získá Principal
      Given Jan je PERSON Party
      When Jan získá Principal a login
      Then Janova Party identity zůstává stejná
      And Principal není nová Party

  Rule: Nová Party vzniká pouze z bezpečně rozhodnuté identity

    Scenario: Nový Candidate může vytvořit Party
      Given Party Candidate bezpečně reprezentuje jeden konkrétní reálný subjekt
      And Candidate splňuje Party Create business minimum
      And tenant-scoped matching vrátí NO_MATCH
      When je Party vytvořena
      Then vznikne právě jedna stabilní canonical Party identity

    Scenario: Candidate odpovídá existující Party
      Given tenant-scoped matching vrátí MATCHED
      When je Candidate zpracován
      Then nová Party nevznikne
      And použije se existující Party

    Scenario: Candidate má ambiguous identity
      Given tenant-scoped matching vrátí AMBIGUOUS
      When je Candidate zpracován
      Then nová Party nesmí vzniknout automaticky

    Scenario: Povinný matching nelze dokončit
      Given Party Create vyžaduje matching
      And matching nelze spolehlivě dokončit
      When je požadován create
      Then failure nesmí být interpretován jako NO_MATCH
      And nová Party nesmí vzniknout

  Rule: Party může pravdivě vyjádřit neznámý Party Type

    Scenario: Konkrétní subjekt má neznámou povahu
      Given evidence bezpečně potvrzuje jednu konkrétní Party identity
      And evidence bezpečně neurčuje PERSON ani ORGANIZATION
      When je určen Party Type
      Then Party Type může být UNRESOLVED

    Scenario: Technický záznam není UNRESOLVED Party
      Given existuje pouze source record nebo provider-issued external ID
      And evidence nepotvrzuje jeden konkrétní reálný subjekt
      When je posuzována existence Party
      Then nesmí vzniknout UNRESOLVED Party pouze jako technický placeholder

  Rule: Enrichment zachovává Party identity

    Scenario: UNRESOLVED Party je později potvrzena jako PERSON
      Given Party má type UNRESOLVED
      And původní state pravdivě znamenal neznámý Party Type
      And nová evidence bezpečně potvrzuje PERSON
      When je Party enriched
      Then Party Type se změní na PERSON
      And Party identity zůstává stejná
      And existující reference zůstávají platné

  Rule: Chybný identity fact není běžný update

    Scenario: Potvrzený PERSON type byl chybný
      Given Party byla potvrzena jako PERSON
      And nová evidence bezpečně prokáže ORGANIZATION
      When je potřeba Party Type napravit
      Then změna musí pokračovat jako Party Correction
      And nesmí být provedena jako běžný Party Update

  Rule: Specialized facts zachovávají vlastní domain ownership

    Scenario: Změna se týká Official Identifieru
      Given existuje canonical Party
      When je potřeba změnit její Official Identifier
      Then změna nesmí obejít Official Identifier lifecycle přes obecný Party Update

    Scenario: Změna se týká Contact Pointu
      Given existuje canonical Party
      When je potřeba změnit její Contact Point
      Then změna nesmí obejít Contact Point lifecycle přes obecný Party Update

  Rule: Stabilní reference umožňuje canonical read

    Scenario: Archived Party je načtena
      Given consumer drží reference na archived Party
      When Party načte
      Then read uspěje
      And výsledek obsahuje canonical Party identity
      And výsledek uvádí archived lifecycle state

    Scenario: Reference ukazuje na merged alias
      Given historická Party reference byla zachována jako merged alias
      When je Party načtena
      Then reference se resolve na současnou canonical Party
      And resolution zachová informaci o původní requested reference

  Rule: Archive zachovává canonical identity

    Scenario: Party je archivována
      Given existuje aktivní canonical Party
      When je Party archivována
      Then Party ID zůstává stejné
      And Party zůstává čitelná
      And historické reference zůstávají platné
      And Party není standardně dostupná pro nové business použití

    Scenario: Party archive neukončí business relationship
      Given Party má aktivní Party Relationship
      When je Party archivována
      Then Relationship není automaticky ukončena

  Rule: Unarchive obnovuje tutéž Party

    Scenario: Archived Party se bezpečně vrací
      Given Party je archived
      And identity kontrola nepotvrdí ambiguity ani duplicate conflict
      When je Party unarchived
      Then stejná Party se vrátí do nového používání
      And Party ID zůstává stejné
      And nová Party nevzniká

    Scenario: Před unarchive existuje identity conflict
      Given Party je archived
      And identity kontrola zjistí relevantní ambiguity nebo duplicate
      When je požadován unarchive
      Then Party nesmí být automaticky vrácena do nového používání
      And situace musí pokračovat příslušným identity resolution flow

  Rule: Managed Legal Entity se nesmí tiše duplikovat jako Party

    Scenario: Reálný subjekt již existuje jako managed Legal Entity
      Given konkrétní reálný subjekt již existuje jako managed Legal Entity
      When Party-oriented flow potřebuje pracovat s tímto subjektem
      Then nesmí být automaticky vytvořena mirror ORGANIZATION Party
      And případná reprezentace přes obě domain boundaries vyžaduje explicitní identity nebo link rule
```

### J. Explicitní hypotézy

Žádná hypotéza neblokuje GOLD.

Detailní pravidla capabilities, které Party obklopují — například konkrétní Matching rules, Official Identifier lifecycle, Contact Point lifecycle, Relationships, Correction, Merge nebo cross-domain identity/link mechanismus k managed Legal Entity — zůstávají vlastnictvím jejich samostatných specifications.

Parent `PARTY` stanovuje jejich společný invariant:

> **Party je stabilní tenant-scoped canonical identity jednoho konkrétního reálného subjektu. Role, zdroje dat, moduly, relationships a systémové účty mohou kolem této identity vznikat, měnit se a zanikat, aniž by samy definovaly novou Party.**

## Implementation fix

`Party` je tenant-scoped Resource pro reálnou osobu nebo organizaci **mimo managed Legal Entity structure**. Nesmí suplovat Legal Entity ani module-owned CRM/Commerce profil.

Implementační pravidla:

- Party Actions: `legalEntityScope: optional`, permission target Tenant;
- stabilní PartyRef, žádný hard delete;
- current state odvozovat z historizovaných Party Fact Assertions, ne z neauditovaného overwrite;
- create vždy přes atomický `PARTY_CREATE`; čtení přes canonical store a alias resolution;
- PERSON/ORGANIZATION/UNRESOLVED jsou jediné V1 typy;
- business moduly drží PartyRef a pouze vlastní contextual profile.

Canonical fix: #313.
