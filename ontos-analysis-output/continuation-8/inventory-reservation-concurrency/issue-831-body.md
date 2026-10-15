Parent: #804
Inventory root: #794

# Inventory Stock Change Impact on Reservations

## Co to znamená lidsky

Authoritative physical stock změna může zhoršit schopnost honorovat existující obligations. Launch rozlišuje provisional Reservation guarantee, Commitment Protection a COMMITTED_OBLIGATION; shortage priority se týká pouze nechráněných provisional potvrzení, nikoli skladového vyskladňování.

## Confirmed Launch shortage policy

Pro competing unprotected provisional Reservation Confirmations v affected constrained stock scope selected Inventory Backendu platí **striktní pořadí podle autoritativního vydání Reservation Confirmation**:

> Nejstarší owner-issued Confirmation, která ještě neopustila unprotected provisional priority pool, má přednost před mladší Confirmation.

Pořadí musí pocházet z authoritative issuance/order evidence selected Inventory Backendu / Reservation Authority. HTTP request, message delivery, worker ani DB arrival order tuto prioritu neurčuje. Pravidlo se vztahuje k následnému shortage již vydaných Confirmations; winner nových souběžných create requests se řídí #844.

### Přesný význam priority

- Žádná B2C/B2B, Selling Legal Entity, Purchasing Subject nebo price priority.
- Žádný best-fit / quantity optimization: mladší Confirmation nepřeskočí starší jen proto, že se lépe vejde.
- Každá Confirmation zůstává all-or-nothing podle exact Stock Items, Quantities/Units a Allocations.
- Pokud starší Confirmation nelze fully owner-validně honorovat, stane se AT_RISK; následně může být explicitně REVOKED podle #840.
- Unresolvable authoritative issuance order znamená INDETERMINATE / Reconciliation, nikoli odhad pořadí.

## Lifecycle boundaries

- AT_RISK není Release.
- Established Commitment Protection vyjímá protected Quantity z tohoto provisional priority poolu.
- Physical impairment protected obligation může vytvořit protected AT_RISK, ale Quantity zůstává fenced.
- COMMITTED_OBLIGATION je mimo tento priority pool.
- Pozdější replenishment samo neobnovuje starou guarantee.
- Pořadí neurčuje výběr jiného backendu. Jedna konfigurace používá jeden backend; outage/uncertainty neaktivuje fallback, změna backendu je migration/cutover a nepřepisuje historickou evidenci.

## BDD

```gherkin
Scenario: Čtyři Confirmations, physical stock stačí pro tři
  Given authoritative owner-issued pořadí je C1, C2, C3, C4
  And všechny jsou competing unprotected provisional valid Confirmations po 1 unit
  And material shortage dovolí honorovat pouze 3 units
  When Inventory aplikuje striktní pořadí podle autoritativního vydání Confirmation
  Then C1, C2 a C3 mají prioritu před C4

Scenario: Starší 3-unit Confirmation se nevejde, mladší 1-unit by se vešla
  Given C1 je starší Confirmation na exact 3 units
  And C2 je mladší competing Confirmation na exact 1 unit
  And remaining physical capacity jsou 2 units
  When shortage evaluation použije striktní pořadí podle autoritativního vydání Confirmation
  Then C1 není healthy
  And C2 nepřeskočí C1 pouze proto, že její Quantity by se vešla

Scenario: Technické doručení neobrací autoritativní pořadí
  Given Reservation Authority prokazatelně vydala C1 před C2
  And obě jsou competing unprotected provisional valid Confirmations
  And OntOS obdrželo zprávu o C2 dříve než zprávu o C1
  When pozdější shortage vyžaduje určit prioritu
  Then C1 má prioritu před C2
  And arrival order toto pořadí neobrací
```

## Confirmed HITL — stable shortage-priority membership

Authoritative issuance order creates a stable priority rank for the same Reservation Confirmation identity. Current health and priority rank are separate meanings.

- `VALID -> AT_RISK` or `VALID -> UNVERIFIABLE` does not remove the Confirmation from the pool, reset its rank or allow a younger competing Confirmation to skip it.
- Owner-valid recovery of the same `AT_RISK` / `UNVERIFIABLE` Confirmation keeps the original issuance rank; recovery never re-enqueues it as newest.
- A Confirmation leaves the unprotected provisional priority pool only at an explicit lifecycle boundary: established Commitment Protection, `EXPIRED`, definitive `REVOKED`, `RELEASED`, or transition of the underlying obligation to `COMMITTED_OBLIGATION`.
- Leaving this priority pool is not Reservation Release. In particular an expired or revoked Confirmation may still have an underlying backend hold/Reservation that is not reusable until its safe Release/Reconciliation contract completes.
- For a Reservation spanning multiple Stock Positions, shortage priority applies only inside the actually affected constrained stock scope. Unrelated Positions are not pulled into the queue merely because they belong to another Reservation.

```gherkin
Scenario: AT_RISK does not let a younger Confirmation advance
  Given C1 was authoritatively issued before competing C2
  And shortage makes C1 AT_RISK because its whole Quantity cannot be honored
  And C2 would fit the remaining Quantity
  When Inventory evaluates the same shortage again
  Then C1 keeps its original priority position before C2
  And C2 does not advance merely because C1 health is no longer VALID

Scenario: Recovery preserves original issuance rank
  Given C1 was issued before C2
  And C1 becomes UNVERIFIABLE
  When owner-valid recovery proves the same Confirmation C1 healthy again
  Then C1 retains its original issuance rank before C2
  And recovery does not enqueue C1 as a newer Confirmation

Scenario: Multi-Position shortage affects only the constrained scope
  Given older Reservation R1 has Confirmation C1 with Allocations on P1 and P2
  And younger Reservation R2 has Confirmation C2 competing with R1 on P2
  And another Reservation R3 uses unrelated Position P3
  And a material shortage occurs on P2
  When shortage priority is evaluated
  Then C1 retains priority before C2 for the affected P2 contention
  And R3 is not pulled into that priority decision merely because it exists on P3

Scenario: Priority-pool exit is not Release
  Given Confirmation C is definitively REVOKED and therefore leaves the provisional priority pool
  But its underlying Reservation R has not been safely released
  When Inventory evaluates reusable stock
  Then R's constrained Quantity is not assumed reusable solely because C left the pool
```

## Co sem nepatří

Customer compensation, Fulfillment/Aftercare workflow, pořadí fyzického vyskladňování ani generic priority engine.

## Hotovo když

Každá material physical stock změna má vysvětlitelný impact podle lifecycle fáze. Priorita competing unprotected provisional Confirmations plyne z autoritativního vydání, bez skrytých priority classes, best-fit skipping nebo závislosti na technickém doručení. Protection ani committed obligation se tím neuvolní.

## Reference

#840/#843/#844/#846; `docs/contexts/inventory/CONTEXT.md`; ADR-0023/0026.