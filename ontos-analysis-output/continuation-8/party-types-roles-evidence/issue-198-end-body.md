## GOLD — domain-modeling reviewed

### A. Executive summary

`UNRESOLVED` je canonical Party Type pro situaci, kdy OntOS má dostatečnou business evidence, že jde o jeden konkrétní reálný Party subjekt, ale zatím nemá dost evidence k bezpečnému určení `PERSON` versus `ORGANIZATION`.

Klíčový invariant je:

> Identitu známe dostatečně na existenci Party; Party Type ještě neznáme dostatečně na PERSON nebo ORGANIZATION.

UNRESOLVED není placeholder pro nekvalitní importní data, obecná značka „něco chybí“, Party Candidate ani Duplicate Candidate. Samotný technický záznam, label nebo provider-issued external ID bez další business evidence canonical Party nevytváří.

UNRESOLVED může legitimně zůstat dlouhodobým Party Type, pokud žádný konkrétní business flow nevyžaduje resolved type. Pozdější `UNRESOLVED → PERSON/ORGANIZATION` je enrichment a zachovává stejnou Party identity a reference.

### B. Business cíl

Umožnit OntOS pravdivě zachovat canonical business identitu konkrétního reálného subjektu ještě před tím, než má dost evidence pro přesnou type classification.

Tím zabránit dvěma chybám:

- odmítnutí legitimní business reference jen proto, že zatím neznáme Party Type,
- předčasnému hádání PERSON versus ORGANIZATION.

Současně musí Party Registry zůstat registrem skutečných Party identities a nesmí se stát skladištěm raw importních nebo provider-specific technických záznamů.

### C. Aktéři

- **Business/import flow** — potřebuje canonical Party reference, ale nemá dost evidence pro type classification.
- **Type-agnostic consumer** — business capability, které stačí fakt, že jde o konkrétní Party.
- **Type-sensitive consumer** — business capability vyžadující explicitně PERSON nebo ORGANIZATION a před pokračováním může vyžadovat type resolution.

### D. Scope

Do `UNRESOLVED` patří:

- přesný význam UNRESOLVED Party Type,
- minimum identity evidence pro existenci canonical Party,
- dlouhodobý unresolved stav,
- hranice vůči sparse PERSON/ORGANIZATION,
- enrichment `UNRESOLVED → PERSON/ORGANIZATION`,
- zachování Party identity a existujících referencí,
- type-sensitive versus type-agnostic business flows,
- hranice enrichment versus correction.

### E. Mimo scope

`UNRESOLVED` neřeší:

- raw import staging,
- provider-specific external-ID mapping jako samostatnou canonical Party identity,
- Party Candidate před identity rozhodnutím,
- Duplicate Candidate review,
- anonymous/guest Principal,
- Party Merge,
- konkrétní matching algoritmy,
- UI pro type resolution,
- obecnou data-quality klasifikaci.

### F. Business pravidla

1. `UNRESOLVED` je canonical Party Type.
2. UNRESOLVED Party musí reprezentovat jeden konkrétní reálný Party subjekt.
3. Pro vznik UNRESOLVED Party musí existovat dostatečná business evidence, že reference odpovídá právě jednomu konkrétnímu reálnému subjektu.
4. Samotný technický importní řádek nestačí.
5. Samotný textový label nestačí.
6. Samotný provider-issued external ID bez dostatečné evidence skutečné Party identity nestačí.
7. Provider-issued external ID může být součástí provenance/evidence nebo external-ID mappingu, ale sám neurčuje canonical Party identity.
8. Pokud není dost evidence ani pro tvrzení, že jde o jeden konkrétní reálný Party subjekt, canonical Party nesmí vzniknout pouze jako UNRESOLVED placeholder.
9. UNRESOLVED neznamená „neúplná data“.
10. Sparse PERSON zůstává PERSON, pokud bezpečně známe lidský type.
11. Sparse ORGANIZATION zůstává ORGANIZATION, pokud bezpečně známe organizační type.
12. UNRESOLVED není Party Candidate.
13. UNRESOLVED není Duplicate Candidate.
14. UNRESOLVED není anonymní nebo guest Principal.
15. UNRESOLVED není technický staging record.
16. UNRESOLVED může být legitimním dlouhodobým canonical Party Type.
17. Neexistuje globální deadline, do které musí být každá UNRESOLVED Party resolved.
18. Konkrétní business flow může explicitně vyžadovat resolved Party Type.
19. Pokud flow vyžaduje PERSON, UNRESOLVED nesmí být automaticky považováno za PERSON.
20. Pokud flow vyžaduje ORGANIZATION, UNRESOLVED nesmí být automaticky považováno za ORGANIZATION.
21. Type-agnostic flow může pracovat s UNRESOLVED, pokud jeho vlastní business pravidla přesnější klasifikaci nevyžadují.
22. Pokud nová evidence bezpečně určí PERSON nebo ORGANIZATION, Party může být enriched na tento type.
23. `UNRESOLVED → PERSON` je enrichment, pokud původní stav pravdivě znamenal „type zatím neznáme“.
24. `UNRESOLVED → ORGANIZATION` je za stejné podmínky enrichment.
25. Type resolution zachovává stejnou Party identity.
26. Existující reference na Party zůstávají referencemi na tentýž Party subjekt.
27. Pokud byl dříve explicitně potvrzen PERSON nebo ORGANIZATION a následně se ukáže, že type byl chybný, nejde o UNRESOLVED enrichment.
28. Oprava dříve chybně potvrzeného Party Type patří do Party Correction.

### G. Klíčové výjimky a hraniční situace

**Historická protistrana s jasnou business kontinuitou** — evidence potvrzuje jeden konkrétní subjekt, ale nevíme PERSON versus ORGANIZATION. Může být UNRESOLVED.

**Jeden raw řádek `XYZ`** — bez důkazu, že představuje konkrétní reálný Party subjekt, nesmí automaticky vytvořit Party.

**Provider-issued external ID** — může přispět k evidence/provenance, ale samotná technická hodnota neprokazuje canonical Party identity.

**Sparse PERSON** — chybí telefon a e-mail, ale type člověka je bezpečně znám. Party je PERSON, nikoli UNRESOLVED.

**Sparse ORGANIZATION** — chybí Official Identifier, ale organizační type je bezpečně znám. Party je ORGANIZATION, nikoli UNRESOLVED.

**UNRESOLVED dlouhodobě** — pokud žádný business flow přesnější type nepotřebuje a nepřišla nová evidence, stav může zůstat legitimní.

**Flow vyžadující ORGANIZATION** — UNRESOLVED se nesmí za ORGANIZATION pouze předpokládat; před pokračováním je třeba bezpečně resolve type.

**Pozdější evidence potvrzuje člověka** — Party Type se enrichne na PERSON a identity zůstává stejná.

**Dříve potvrzený PERSON byl chybný** — nejde o enrichment z UNRESOLVED; jde o Party Correction.

### H. Akceptační kritéria

- UNRESOLVED vždy reprezentuje jeden konkrétní reálný Party subjekt.
- Pouhý technický záznam nesmí automaticky vytvořit UNRESOLVED Party.
- Provider-issued external ID sám není dostatečná evidence canonical Party identity.
- Sparse data sama nemění bezpečně resolved Party na UNRESOLVED.
- UNRESOLVED může být dlouhodobý canonical Party Type.
- Neexistuje globální povinnost všechny UNRESOLVED Party resolve.
- Type-sensitive flow může resolution vyžadovat.
- Type-agnostic flow může UNRESOLVED přijmout.
- Resolution na PERSON/ORGANIZATION zachovává stejnou Party identity a existující reference.
- Resolution původně neznámého typu je enrichment.
- Oprava dříve chybně známého typu je correction.

### I. BDD scénáře v Gherkinu

```gherkin
Feature: UNRESOLVED Party Type

  Rule: UNRESOLVED reprezentuje konkrétní reálný Party subjekt

    Scenario: Konkrétní business protistrana má neznámý Party Type
      Given business evidence potvrzuje jeden konkrétní reálný Party subjekt
      And evidence nestačí pro bezpečné určení PERSON ani ORGANIZATION
      When je potřeba canonical Party identity
      Then Party může být vytvořena nebo zachována jako UNRESOLVED

  Rule: Technický artefakt není automaticky Party

    Scenario: Import obsahuje pouze neověřený label
      Given import obsahuje řádek "XYZ"
      And neexistuje dostatečná evidence, že "XYZ" představuje jeden konkrétní reálný Party subjekt
      When se rozhoduje o vytvoření Party
      Then UNRESOLVED Party nesmí vzniknout pouze na základě tohoto řádku

    Scenario: Existuje pouze provider-issued external ID
      Given import obsahuje stabilní provider-issued external ID
      And není dostatečně doloženo, jaký konkrétní reálný Party subjekt reference představuje
      When se rozhoduje o vytvoření Party
      Then samotný external ID nesmí být dostatečným důvodem pro UNRESOLVED Party

  Rule: Sparse data nejsou unresolved type

    Scenario: Sparse osoba má známý type
      Given evidence bezpečně potvrzuje konkrétního člověka
      And nejsou známé Contact Points
      When je určen Party Type
      Then Party je PERSON
      And není UNRESOLVED pouze kvůli chybějícím údajům

    Scenario: Sparse organizace má známý type
      Given evidence bezpečně potvrzuje konkrétní organizovaný subjekt
      And není znám Official Identifier
      When je určen Party Type
      Then Party je ORGANIZATION
      And není UNRESOLVED pouze kvůli chybějícím údajům

  Rule: UNRESOLVED může být dlouhodobý canonical Party Type

    Scenario: Žádný business flow nepotřebuje přesný type
      Given existuje canonical Party typu UNRESOLVED
      And nepřišla nová evidence určující její type
      And používaný business flow nevyžaduje PERSON ani ORGANIZATION
      When Party zůstává používána v type-agnostic kontextu
      Then není povinné její type resolve pouze kvůli délce trvání stavu

  Rule: Type-sensitive flow může resolution vyžadovat

    Scenario: Business operace vyžaduje ORGANIZATION
      Given Party má type UNRESOLVED
      And business operace vyžaduje potvrzenou ORGANIZATION
      When je operace požadována
      Then UNRESOLVED nesmí být automaticky považováno za ORGANIZATION
      And před pokračováním je potřeba bezpečně resolve Party Type

  Rule: Type resolution zachovává Party identity

    Scenario: Nová evidence potvrzuje PERSON
      Given Party má type UNRESOLVED
      And nová evidence bezpečně potvrzuje, že jde o člověka
      When je Party Type resolved
      Then Party Type se změní na PERSON
      And Party identity zůstává stejná
      And existující reference zůstávají platné

    Scenario: Nová evidence potvrzuje ORGANIZATION
      Given Party má type UNRESOLVED
      And nová evidence bezpečně potvrzuje organizovaný subjekt
      When je Party Type resolved
      Then Party Type se změní na ORGANIZATION
      And Party identity zůstává stejná

  Rule: Correction je oddělena od enrichmentu

    Scenario: Dříve potvrzený Party Type byl chybný
      Given Party byla dříve potvrzena jako PERSON
      And nová evidence prokazuje, že šlo o chybnou klasifikaci
      When je potřeba napravit Party Type
      Then změna nesmí být považována za UNRESOLVED type enrichment
      And musí být řešena jako Party Correction
```

### J. Explicitní hypotézy

Žádná hypotéza neblokuje GOLD.

Přesný mechanismus hodnocení „dostatečné business evidence jednoho konkrétního reálného subjektu“ závisí na source/provenance a navazujících Party Create/Matching pravidlech. Tento issue však stanovuje pevnou business hranici: technický artefakt ani provider-issued external ID sám canonical Party identity nevytváří.

## Implementation fix

`UNRESOLVED` smí vzniknout pouze pro **jeden evidovaný real-world subject**, ne jako fallback pro technickou row, provider ID, chybějící name nebo neprovedený matching.

- Create bez strong identifieru je explicitní policy path; při relevantní podobnosti jde Candidate do Duplicate Candidate Case.
- Party musí nést dost provenance, aby bylo později vysvětlitelné, proč byl subjekt považován za konkrétní.
- `UNRESOLVED → PERSON|ORGANIZATION` je enrichment se stejným PartyRef.
- Business flows musí explicitně deklarovat, zda UNRESOLVED přijímají; Counterparty/customer onboarding může vyžadovat resolution.
- UNRESOLVED není ambiguity case, Principal ani cross-Tenant identity.
- Dlouhodobě unresolved je dovoleno jen tam, kde consuming contracts bezpečně fungují bez typu.

Canonical fix: #313.
