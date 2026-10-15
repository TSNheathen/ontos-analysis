Parent: #808
Inventory root: #794

# Inventory Reservation Identity and Origin

## Co to znamená lidsky

Normal runtime `Inventory Reservation` je jeden durable stock obligation pro jeden exact `Order Commitment Attempt` pod jedním selected Inventory Backendem / Reservation Authority.

Jeden Attempt má v Launch právě jednu Reservation. Reservation není přenositelný „voucher“ podle stejného SKU nebo Quantity.

Migrace zároveň nesmí vymýšlet historii: proven committed legacy Order může mít obligation importovanou přímo v committed meaning bez fabrikovaného OntOS Attemptu.

## Canonical pravidla

- Reservation/obligation má vlastní stable Inventory identity. Proven Order commit does not create a second stock-obligation Resource; the same runtime obligation identity changes from provisional Reservation meaning to `COMMITTED_OBLIGATION` lifecycle meaning.
- Normal runtime provisional Reservation je bound na exact Tenant + exact Order Commitment Attempt + selected Inventory Backend / exactly one actual Reservation Authority.
- Jeden Attempt má exactly one normal-runtime Inventory Reservation.
- Reservation může pokrývat více Stock Requirements a 1..N Stock Allocations, pokud všechny Allocations spadají pod stejný selected Inventory Backend.
- Jeden Stock Requirement může být rozdělen přes 1..N Stock Positions/Locations pro tentýž Stock Item + Unit; není tím rozdělen do více Reservations.
- Requirements se neslučují jen proto, že mají stejný Catalog Selection nebo Stock Item.
- Každý Requirement zachovává upstream `Purchase Demand Occurrence` identity/provenance, exact Catalog Selection, exactly one Stock Item, exact Quantity/Unit a exact Stock Position allocation(s). Equal-valued occurrences nejsou zaměnitelné.
- Reservation identity není Product, Variant, SKU, Cart line, Order ID, external correlation ani idempotency key.
- Materially changed candidate nebo jiný Attempt původní Reservation nereuse.
- Replacement Attempt dostává vlastní Reservation; predecessor lineage není transfer effectu.
- Unresolved predecessor blokuje unsafe replacement.
- Switching Inventory Backend is a migration/cutover operation and never reinterprets historical Reservation identity.

## Migration-origin exception

- `Imported Committed Obligation` může vzniknout přímo v committed meaning **jen** pro already-proven imported Order s explicitní source lineage. It has its own imported obligation identity because no historical runtime Reservation identity existed.
- Neznamená to, že historicky existoval OntOS Order Commitment Attempt, pokud neexistoval.
- Legacy uncommitted hold bez real OntOS Attemptu se nesmí importovat jako canonical provisional Reservation vytvořením fake Attemptu.

## BDD

```gherkin
Scenario: One Attempt has one Reservation across two Stock Positions
  Given one Stock Requirement is allocated partly to P1 and partly to P2
  And both Positions are governed by the selected Inventory Backend
  When Inventory establishes Reservation for Attempt A
  Then A has exactly one Inventory Reservation R
  And R contains both Allocations
  And R has exactly one Reservation Authority

Scenario: Proven imported Order has no historical Attempt
  Given an imported Order is authoritatively proven committed
  And a continuing stock obligation exists
  But no historical OntOS Attempt existed
  When Inventory imports the obligation
  Then it uses Imported Committed Obligation meaning
  And it does not fabricate a provisional Reservation or synthetic Attempt
```

## Co sem nepatří

Reservation identity není Fulfillment allocation engine, Catalog identity, Unit conversion, Package/Set decomposition ani multi-backend composition.

## Hotovo když

U každé Inventory obligation lze jednoznačně vysvětlit které Stock Items/Quantities/Units drží, který selected Inventory Backend / Reservation Authority ji enforceuje, pro jaký Attempt nebo imported Order vznikla a proč ji jiný purchase flow nemůže reuse.

## Reference

`docs/contexts/inventory/CONTEXT.md`; ADR-0026; #843; #860/#861.
