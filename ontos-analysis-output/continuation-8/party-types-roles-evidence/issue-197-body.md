## GOLD — domain-modeling reviewed

### A. Executive summary

`ORGANIZATION` je canonical tenant-scoped Party reprezentující jeden konkrétní organizovaný reálný subjekt, který není konkrétním člověkem.

ORGANIZATION není omezena na obchodní společnosti, právnické osoby s konkrétní právní formou ani subjekty s českým IČO. Může reprezentovat firmu, spolek, SVJ, školu, nadaci, instituci nebo jiný business-relevantní organizovaný subjekt, pokud je jeho povaha dostatečně doložena.

Customer, Supplier ani jiná obchodní role nevytváří novou ORGANIZATION identity. Ostatní moduly mají používat shared Party identity a vlastnit pouze svůj business kontext.

Managed Legal Entity je od Party identity oddělený canonical concept. V autoritativním modelu OntOS `develop` vlastní managed Legal Entities Core; `organization.registry` nad nimi modeluje sdílenou organizační strukturu a group/view concepts. Pokud tentýž reálný subjekt již existuje jako managed Legal Entity, Party Registry nesmí automaticky vytvořit mirror ORGANIZATION Party. Případná reprezentace stejného subjektu přes obě domain boundaries vyžaduje explicitní cross-domain identity/link rule.

### B. Business cíl

Poskytnout jednu shared Party identitu organizovaného subjektu použitelnou napříč CRM, Commerce a dalšími business moduly bez kopírování stejné organizace podle business role, smluvního vztahu, modulu, lokace nebo zdrojového systému.

Současně zabránit nekontrolovanému dvojímu canonical ownershipu stejného reálného subjektu mezi Party Registry a managed Legal Entity modelem.

### C. Aktéři

- **Business flow** — vytváří, klasifikuje nebo používá Party představující organizovaný subjekt.
- **Business moduly** — CRM, Commerce a další consumers shared Party identity.
- **Managed Legal Entity context** — reprezentuje tenantem spravované accounting/operating companies jako oddělený canonical concept; nejde o Party Type ani automatický mirror ORGANIZATION Party.

### D. Scope

Do `ORGANIZATION` patří:

- business význam organizované Party,
- obecné organizované reálné subjekty,
- shared canonical Party identity organizace,
- sparse ORGANIZATION,
- hranice ORGANIZATION versus `UNRESOLVED`,
- oddělení od Customer/Supplier/Counterparty rolí,
- oddělení od location/provozovny,
- explicitní hranice vůči managed Legal Entity.

### E. Mimo scope

`ORGANIZATION` neřeší:

- Customer/Supplier lifecycle,
- Counterparty role lifecycle,
- contracts,
- corporate ownership structure,
- shareholders nebo control rights,
- managed Legal Entity lifecycle,
- organization.registry group/view model,
- provozovny/location model,
- Party Matching,
- Party Merge,
- konkrétní jurisdiction-specific Identifier katalog,
- technickou implementaci cross-domain linku.

### F. Business pravidla

1. `ORGANIZATION` reprezentuje jeden konkrétní organizovaný reálný subjekt.
2. ORGANIZATION není konkrétní člověk.
3. ORGANIZATION není omezena na obchodní společnosti.
4. Právní forma není podmínkou samotného domain conceptu ORGANIZATION.
5. Český Official Identifier, například IČO, není obecnou podmínkou existence ORGANIZATION.
6. Jako ORGANIZATION lze klasifikovat například firmu, spolek, SVJ, školu, nadaci nebo jiný konkrétní organizovaný subjekt, pokud evidence bezpečně potvrzuje jeho organizační povahu.
7. Pokud evidence potvrzuje jeden konkrétní subjekt, ale bezpečně neurčuje PERSON versus ORGANIZATION, Party má být `UNRESOLVED`.
8. ORGANIZATION může být sparse.
9. Absence Official Identifieru sama neznamená `UNRESOLVED`.
10. ORGANIZATION není Customer.
11. ORGANIZATION není Supplier.
12. ORGANIZATION není Counterparty.
13. Customer/Supplier a jiné business role samy nevytvářejí novou ORGANIZATION Party pro již známou stejnou Party identity.
14. Tentýž Party subjekt může současně vystupovat v několika business rolích prostřednictvím stejné ORGANIZATION Party.
15. CRM, Commerce a další moduly mají používat shared ORGANIZATION Party a vlastnit pouze svůj modulový business kontext.
16. Více locations nebo provozoven samo nevytváří více ORGANIZATION Party.
17. ORGANIZATION není automaticky managed Legal Entity.
18. Managed Legal Entity je samostatný canonical concept pro tenantem spravovanou accounting/operating company.
19. Pokud tentýž real-world subject již existuje jako managed Legal Entity, další ORGANIZATION Party se nesmí automaticky vytvořit pouze proto, že jiný flow obvykle pracuje s Party.
20. Pokud business skutečně potřebuje reprezentovat tentýž real-world subject přes obě domain boundaries, musí existovat explicitní cross-domain identity/link rule.
21. Taková druhá reprezentace nesmí vzniknout skrytě, implicitním mirroringem ani pouhou technickou konverzí.
22. Pokud v témže tenantu vzniknou dvě ORGANIZATION Party, které jsou později potvrzené jako tentýž reálný subjekt, jde o identity duplication problém, nikoli o normální způsob modelování více business rolí.

### G. Klíčové výjimky a hraniční situace

**Organizace bez IČO** — může být ORGANIZATION, pokud je její organizační povaha bezpečně známá.

**SVJ, škola nebo spolek** — mohou být ORGANIZATION i bez typického komerčního Customer/Supplier kontextu.

**Customer a Supplier zároveň** — obě role používají stejnou ORGANIZATION Party; role nemění Party identity.

**Více provozoven** — samotné locations neznamenají více organizací.

**Managed Legal Entity potřebovaná v Party-oriented flow** — nesmí se automaticky vytvořit mirror Party. Flow musí respektovat existující canonical ownership a případná druhá domain reprezentace vyžaduje explicitní identity/link rule.

**Nejasný `Jan Novák Consulting`** — pokud evidence bezpečně neurčuje organizaci versus člověka, Party zůstává `UNRESOLVED`.

### H. Akceptační kritéria

- ORGANIZATION reprezentuje jeden konkrétní organizovaný subjekt.
- ORGANIZATION není omezená na komerční firmy ani konkrétní právní formu.
- Official Identifier není obecnou podmínkou ORGANIZATION.
- Bez bezpečné type evidence lze použít `UNRESOLVED`.
- Customer/Supplier role samy nevytvářejí další ORGANIZATION Party.
- Jedna ORGANIZATION Party může být používána ve více business rolích.
- Více locations samo nevytváří další ORGANIZATION Party.
- Managed Legal Entity není automaticky ORGANIZATION Party.
- Managed Legal Entity canonical ownership zůstává oddělený od Party Registry.
- Cross-domain reprezentace stejného reálného subjektu vyžaduje explicitní identity/link rule.
- Ostatní business moduly používají shared Party identity a nevlastní alternativní canonical organization identity.

### I. BDD scénáře v Gherkinu

```gherkin
Feature: ORGANIZATION Party Type

  Rule: ORGANIZATION reprezentuje konkrétní organizovaný subjekt

    Scenario: Obchodní společnost je klasifikována jako ORGANIZATION
      Given evidence potvrzuje jeden konkrétní organizovaný reálný subjekt
      And evidence potvrzuje, že nejde o konkrétního člověka
      When je určen Party Type
      Then Party může být klasifikována jako ORGANIZATION

    Scenario: Nekomerční organizovaný subjekt je klasifikován jako ORGANIZATION
      Given evidence potvrzuje konkrétní SVJ, školu, spolek nebo jiný organizovaný subjekt
      When je určen Party Type
      Then Party může být ORGANIZATION
      And komerční povaha není podmínkou

  Rule: Official Identifier není podmínkou ORGANIZATION identity

    Scenario: Organizace nemá české IČO
      Given evidence bezpečně potvrzuje konkrétní organizovaný subjekt
      And subjekt nemá české IČO
      When je určen Party Type
      Then Party může být ORGANIZATION

  Rule: Business role nevytváří další ORGANIZATION identity

    Scenario: ACME je současně Customer a Supplier
      Given ACME je jedna ORGANIZATION Party
      When ACME získá Customer role
      And ACME získá Supplier role
      Then obě role používají stejnou ORGANIZATION Party
      And nevzniká další ORGANIZATION Party pouze kvůli další roli

  Rule: Locations nejsou automaticky Organizations

    Scenario: Organizace provozuje tři pobočky
      Given ACME je ORGANIZATION Party
      And ACME má tři business locations
      When jsou locations evidovány
      Then samotné locations nevytvářejí tři další ORGANIZATION Party

  Rule: Managed Legal Entity se nesmí tiše duplikovat jako Party

    Scenario: Reálný subjekt již existuje jako managed Legal Entity
      Given konkrétní reálný subjekt již existuje jako managed Legal Entity
      When Party-oriented flow potřebuje pracovat s tímto subjektem
      Then nesmí být automaticky vytvořena nezávislá mirror ORGANIZATION Party
      And případná reprezentace přes obě domain boundaries vyžaduje explicitní identity nebo link rule

  Rule: Nejasný Party Type se nesmí hádat

    Scenario: Evidence nepotvrzuje člověka ani organizaci
      Given evidence potvrzuje jeden konkrétní reálný subjekt
      And evidence bezpečně neurčuje PERSON ani ORGANIZATION
      When je určen Party Type
      Then Party zůstává UNRESOLVED
```

### J. Explicitní hypotézy

Žádná hypotéza neblokuje GOLD.

Konkrétní podoba cross-domain identity/link mechanismu není součástí tohoto business briefu. Domain invariant je pouze tento: managed Legal Entity a ORGANIZATION Party se nesmějí pro tentýž reálný subjekt tiše a automaticky duplikovat.

Domain-modeling review zároveň zpřesnil ownership podle `ontos/develop`: managed Legal Entities vlastní Core; `organization.registry` modeluje group/view struktury nad nimi, nikoli jejich canonical identity.

## Implementation fix

`ORGANIZATION` je Party organizace **mimo Tenant managed Legal Entity structure**.

- Legal Entity a ORGANIZATION Party jsou odlišné typed Resources; žádné auto-mirror, shared row ani implicitní conversion.
- Oficiální identita managed Legal Entity zůstává na Legal Entity boundary; Party Registry ji nesmí duplikovat.
- Customer/Supplier, provozovna, org unit, location nebo obchodní relationship nikdy samy nevytvářejí ORGANIZATION Party.
- Pokud budoucí use-case skutečně potřebuje stejný real-world subjekt na obou boundaries, vyžaduje nový explicitní correlation ADR s uniqueness, ownership, synchronization a recovery; V1 jej nemá.
- V1 organization identifiers: ICO/CZ_DIC podle applicability a evidence.

Canonical fix: #313.
