Parent: #810
Inventory root: #794

# Inventory Concurrent Reservations

## Co to znamená lidsky

Nové souběžné purchase Attempts soutěžící o stejný constrained stock nesmějí dostat vzájemně neslučitelné valid guarantees. Creation-race pravidlo není totéž co priorita při pozdějším shortage již vydaných Confirmations.

## Canonical creation-race invariant

- Contention scope je exact Stock Position a všechny exact Allocations potřebné pro Reservation.
- Jeden Attempt má při úspěšném establishmentu jednu Reservation pod jedním selected Inventory Backend / Reservation Authority.
- Úspěch vyžaduje pokrytí celého exact Stock Requirement setu.
- Pokud constrained stock stačí jen na jednu ze dvou Reservations, backend nesmí vydat mutually incompatible guarantees.
- B2C/B2B Channel, Selling Legal Entity, Storefront, Price, Assortment ani Purchasing Subject type nevytváří automatickou prioritu.
- U jinak rovnocenných nových concurrent Attempts Inventory neslibuje konkrétního vítěze; slibuje, že nevzniknou incompatible winners.
- Technické row/worker/message order není canonical customer priority.
- Historie zachovává původní identity a nepřepisuje se podle pozdější konfigurace; nevzniká druhý backend, duplicate obligation ani nezávislá kopie stock constraintu.

## Hranice vůči prioritě již vydaných Confirmations

Po vydání unprotected provisional Confirmation se následný shortage řídí #831: striktní pořadí podle autoritativního vydání Reservation Confirmation se stabilním issuance rankem. `AT_RISK`/`UNVERIFIABLE` ani recovery stejné Confirmation identity rank neresetují; Current health není queue-order tie-breaker. Toto pravidlo neurčuje vítěze nových requests před vznikem Confirmation. Nejde o pořadí fyzického vyskladňování ani technického doručení.

## BDD

```gherkin
Scenario: B2C and B2B simultaneously request the final unit
  Given both purchase contexts are eligible for shared Stock Position P
  And P can cover only one complete Reservation
  When their create requests race
  Then at most one Attempt receives a successful Reservation guarantee
  And there is no generic B2C or B2B precedence

Scenario: One Attempt needs two Stock Positions under the same backend
  Given Attempt A needs 10 piece of X
  And Allocation on P1 can cover 6 piece
  And Allocation on P2 can cover 4 piece
  And both Positions are governed by the selected Inventory Backend
  When A wins the required contention
  Then A has one successful Reservation containing both Allocations

Scenario: After creation two Confirmations face later shortage
  Given C1 and C2 were issued as compatible valid Confirmations
  And Reservation Authority issued C1 before C2
  When later physical shortage creates conflict between their unprotected guarantees
  Then creation-race policy no longer decides
  And #831 strict priority by authoritative Confirmation issuance order gives C1 priority before C2
```

## Co sem nepatří

DB locking algorithm, worker topology, generic priority engine, mixed-backend contention nebo later shortage reprioritization mimo #831.

## Hotovo když

Nové concurrent Attempts nevytvoří incompatible guarantees. Reservation uspěje jen pro celý demand; následný shortage již vydaných unprotected Confirmations používá autoritativní pořadí vydání, nikoli předem přislíbeného vítěze create race.

## Reference

`docs/contexts/inventory/CONTEXT.md`; ADR-0026; #831.