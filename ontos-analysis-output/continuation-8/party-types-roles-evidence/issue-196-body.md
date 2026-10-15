## GOLD — domain-modeling reviewed

### A. Executive summary

`PERSON` je canonical tenant-scoped Party reprezentující jednoho konkrétního skutečného člověka.

Klasifikace `PERSON` vyžaduje pozitivní evidence, že daný konkrétní subjekt je člověk. Samotné person-like jméno, label nebo podobnost dat nestačí.

PERSON může legitimně existovat bez Principalu, loginu, vztahu k organizaci, Customer/Counterparty role, konkrétního person-specific Official Identifieru nebo kompletního profilu.

Relationships, obchodní role, oprávnění a autentizační identita jsou od PERSON Party oddělené. Více business vztahů nebo rolí stejného člověka není důvodem k vytvoření další PERSON Party; pokud vzniknou dvě Party pro tentýž člověk, jde o identity duplication problém řešený jinou capability.

### B. Business cíl

Zachovat v rámci jednoho tenantu jednu shared canonical Party identity konkrétního člověka použitelnou napříč business moduly bez vytváření nové identity podle role, vztahu nebo systémového účtu.

Tím zabránit tomu, aby byl tentýž člověk nezávisle modelován například jako CRM contact, Customer, buyer, approver, kontaktní osoba několika organizací nebo Principal s loginem.

Party Registry vlastní shared Party identity; ostatní moduly na PERSON odkazují a vlastní pouze svůj business kontext.

### C. Aktéři

- **Business flow** — vytváří, klasifikuje nebo používá Party představující konkrétního člověka.
- **Business moduly** — CRM, Commerce a další consumers shared Party identity.
- **Principal** — samostatná systémová identita aktéra; může být spojena s člověkem, ale není totožná s PERSON Party.

### D. Scope

Do `PERSON` patří:

- business význam lidské Party,
- klasifikace konkrétního subjektu jako člověka,
- shared canonical PERSON identity v rámci tenantu,
- sparse PERSON,
- PERSON bez Principalu/loginu,
- PERSON bez relationship k organizaci,
- oddělení Party Type od business rolí,
- oddělení Party Type od auth identity,
- hranice `PERSON` vůči `UNRESOLVED`.

### E. Mimo scope

`PERSON` neřeší:

- login, credentials a authentication lifecycle,
- permissions a Principal lifecycle,
- Customer/Counterparty role,
- employee/contact relationships,
- CRM engagement profile,
- Party Matching,
- duplicate resolution a Party Merge,
- katalog konkrétních person-specific Official Identifier Types.

### F. Business pravidla

1. `PERSON` reprezentuje právě jednoho konkrétního skutečného člověka.
2. PERSON je tenant-scoped Party identity.
3. Klasifikace jako PERSON vyžaduje pozitivní evidence, že konkrétní subjekt je člověk.
4. Samotné jméno nebo person-like label není dostatečná evidence pro PERSON.
5. Pokud víme, že existuje jeden konkrétní subjekt, ale nedokážeme bezpečně určit člověk versus organizace, Party má být `UNRESOLVED`.
6. Sparse data sama neznamenají `UNRESOLVED`.
7. Pokud je lidský typ bezpečně znám, PERSON může existovat i bez e-mailu, telefonu, adresy nebo Official Identifieru.
8. V1 nevyžaduje konkrétní person-specific Official Identifier jako podmínku existence PERSON.
9. PERSON není Principal.
10. PERSON nemusí mít Principal ani login.
11. Existence nebo lifecycle Principalu nemění sama o sobě Party Type.
12. PERSON může existovat bez vztahu k jakékoli organizaci.
13. Relationship osoby k organizaci je samostatný business fact.
14. Jedna PERSON Party může mít více relationships k více Party.
15. Nová business relationship, modulový profil nebo business role nesmí sama vytvořit další PERSON Party pro již známou stejnou Party identity.
16. Business role jako Customer, contact, buyer, approver nebo employee není Party Type.
17. Oprávnění jednat za organizaci není vlastnost Party Type `PERSON`.
18. CRM, Commerce a další moduly mají používat shared PERSON Party a vlastnit pouze svůj modulový business kontext.
19. Pokud v témže tenantu vzniknou dvě Party, které jsou později potvrzené jako tentýž člověk, jde o identity duplication problém, nikoli o normální model více rolí.

### G. Klíčové výjimky a hraniční situace

**Person-like obchodní jméno** — `Jan Novák Consulting` samo nedokazuje PERSON. Pokud type není bezpečně znám, použije se `UNRESOLVED`.

**PERSON bez Contact Points** — člověk může být PERSON bez telefonu nebo e-mailu.

**PERSON bez loginu** — canonical Party zůstává validní i bez Principalu.

**Jeden člověk je kontaktem více organizací** — vznikají samostatné relationships ke stejné PERSON Party, nikoli nové PERSON Party kvůli každému vztahu.

**Člověk je zároveň buyer a approver** — role/oprávnění se mění; Party Type zůstává PERSON.

**V1 nemá konkrétní osobní Official Identifier** — to neblokuje PERSON. Konkrétní Identifier Types se doplní až podle reálného business use-case.

### H. Akceptační kritéria

- PERSON reprezentuje jednoho konkrétního člověka.
- Person-like jméno samo nestačí pro klasifikaci PERSON.
- Bez bezpečné type evidence může konkrétní Party zůstat `UNRESOLVED`.
- Sparse PERSON zůstává PERSON.
- PERSON může existovat bez Official Identifieru.
- PERSON může existovat bez Principalu/loginu.
- PERSON může existovat bez organization relationship.
- Více relationships nebo business rolí samo nevytváří další PERSON Party.
- Principal není modelován jako PERSON Party Type.
- Ostatní moduly používají shared Party identity a nevlastní alternativní canonical person identity.

### I. BDD scénáře v Gherkinu

```gherkin
Feature: PERSON Party Type

  Rule: PERSON reprezentuje konkrétního skutečného člověka

    Scenario: Pozitivní evidence potvrzuje člověka
      Given evidence identifikuje jeden konkrétní reálný subjekt
      And evidence bezpečně potvrzuje, že subjekt je člověk
      When je určen Party Type
      Then Party může být klasifikována jako PERSON

    Scenario: Person-like jméno samo nestačí
      Given evidence identifikuje jeden konkrétní reálný subjekt
      And jedinou type evidence je person-like název "Jan Novák Consulting"
      When je určen Party Type
      Then Party nesmí být klasifikována jako PERSON pouze podle názvu
      And může zůstat UNRESOLVED

  Rule: Sparse lidská identita může být PERSON

    Scenario: Člověk nemá Contact Points ani person-specific Official Identifier
      Given evidence bezpečně potvrzuje konkrétního člověka
      And není znám telefon
      And není znám e-mail
      And není znám person-specific Official Identifier
      When je Party klasifikována
      Then Party může být PERSON

  Rule: PERSON je oddělena od Principalu

    Scenario: Člověk nemá login
      Given existuje Party typu PERSON
      And neexistuje pro člověka Principal ani login
      When je PERSON použita v business procesu
      Then Party zůstává platnou canonical business identitou

    Scenario: Člověk později získá Principal
      Given Jan je existující PERSON Party
      When Jan získá Principal a možnost autentizace
      Then jeho Party Type zůstává PERSON
      And nevzniká nová PERSON Party kvůli Principalu

  Rule: Relationships nevytvářejí nové lidské identity

    Scenario: Jeden člověk je kontaktem dvou organizací
      Given Jan je jedna PERSON Party
      When vznikne relationship Jana k organizaci A
      And vznikne relationship Jana k organizaci B
      Then oba relationships odkazují na stejnou PERSON Party
      And nevzniká další PERSON Party pouze kvůli druhému vztahu

  Rule: Business role není lidská identita

    Scenario: PERSON získá více business rolí
      Given Jan je PERSON Party
      When Jan získá roli buyer
      And Jan získá roli approver
      Then jeho Party Type zůstává PERSON
      And role samy nevytvářejí novou PERSON Party
```

### J. Explicitní hypotézy

Žádná hypotéza neblokuje GOLD.

Konkrétní person-specific Official Identifier Types budou přidávány až podle reálných business use-cases a nejsou součástí základního PERSON contractu.

## Implementation fix

`PERSON` je jedna tenant-scoped Party konkrétního člověka; nikdy Principal, login, CRM child contact ani employee profile.

- PERSON může existovat bez organizace, Counterparty i Principalu.
- Stejné jméno, email nebo telefon samo PERSON nematchuje; EMAIL/PHONE jsou non-unique weak signals.
- Multiple relationships nevytvářejí další PERSON Party.
- Create vyžaduje evidence jednoho konkrétního člověka; jinak Candidate zůstává review nebo vznikne přes řízený `UNRESOLVED` path.
- Person-specific Official Identifier se přidá až jako explicitní Identifier Type; žádný free-text bucket.
- Přístup k osobním Contact Points vyžaduje explicitní privacy/authorization policy.

Canonical fix: #313.
