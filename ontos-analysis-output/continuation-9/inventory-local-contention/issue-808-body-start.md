Parent: #794
Inventory root: #794

# Inventory Reservation Lifecycle

## Co to znamená lidsky

Normal runtime Inventory Reservation je úplný provisional stock závazek jednoho exact Order Commitment Attempt pod jedním selected Inventory Backend / Reservation Authority. Není boolean reserved=true: zachovává co, v jakém množství a kde je drženo, kdo to garantuje a co dovoluje bezpečný commit nebo ukončení.

## Canonical lifecycle

```text
Purchase Demand Occurrences -> Stock Requirements -> Stock Allocations
  -> successful establishment of exactly one Reservation for the whole Attempt
  -> one Reservation Confirmation identity
  -> one Commitment Protection identity
  -> proven commit: same obligation identity becomes COMMITTED_OBLIGATION
  -> proven non-commit + definitive Attempt closure: safe whole Release
  -> unknown effect/outcome: preserve constraints and Reconcile
```

## Klíčové invarianty

- Reservation je bound na exact Tenant/Attempt a selected Inventory Backend / actual Reservation Authority. Jedna Customer Configuration používá jeden backend pro všechny své Locations, Positions a Reservations.
- Úspěšné vytvoření znamená jednu Reservation pokrývající celý mandatory Requirement set, s 1..N Allocations přes podporované Positions/Locations pod stejným backendem.
- Každý demand occurrence si zachová vlastní Requirement a provenance: jeden Stock Item, exact requested Quantity + Unit a allocations. Žádná Unit conversion, Package/Set decomposition ani změna Itemu podle dostupnosti.
- Failed/indeterminate create nevytváří partial valid Reservation. Známé či možné partial holds zůstávají debt původního Attemptu/create effectu podle #839/#847/#848; nelze je považovat za volné nebo obejít replacementem.
- Selected backend vydává Confirmation a ustanovuje Protection. Standardní Launch purchase vyžaduje obojí; retry/recovery nevytváří sibling proof identities.
- Confirmation má bounded validity a Launch nepodporuje renewal. Pre-Protection EXPIRED nebo REVOKED je terminal pro Inventory readiness Attemptu. AT_RISK/UNVERIFIABLE se mohou owner-validně zotavit jen na stejné Confirmation identity podle #840.
- Rozhoduje skutečné authoritative establishment Protection, nikoli čas doručení výsledku. Recovery může po expiry prokázat, že Protection vznikla včas; nové ustanovení z expired Confirmation dovoleno není.
- VALID, AT_RISK, REVOKED, EXPIRED, UNVERIFIABLE jsou odlišné proof meanings; žádný není RELEASED.
- Whole provisional Release je samostatný owner transition vyžadující authoritative NOT COMMITTED + CLOSED AGAINST FUTURE COMMIT. Expiry, revocation, opuštění nákupu ani timeout samy tento důkaz nedávají.
- Abandoned/uncontinued Attempt musí eventualně získat authoritative non-commit + closure před safe Release; neprokázaný výsledek zůstává Reconciliation debt.
- Established Protection je monotonic fence. Expiry původní Confirmation, timeout nebo source change ji neuvolní. Physical impairment může znamenat protected AT_RISK, ne reusable stock.
- Proven commit převádí stejnou underlying obligation identity do COMMITTED_OBLIGATION; nevzniká druhý souběžný závazek.
- Pozdější nový purchase Attempt dostává novou Reservation po safe predecessor resolution. Late predecessor work se nepřevazuje ani neotevírá uzavřený Attempt.

## Confirmed HITL — live binding mismatch and priority membership

- A proven erroneous `S -> X` binding on a live Reservation never retargets existing Requirements/Allocations to Current Y. Before Protection the same Confirmation is `AT_RISK` and unusable for new Protection; after Protection the X fence remains `AT_RISK`/Reconciliation; after commit actual X lineage is preserved as a post-commit exception.
- Binding correction itself is neither definitive `REVOKED` nor `RELEASED`.
- The same Confirmation identity keeps one authoritative issuance rank through `AT_RISK`, `UNVERIFIABLE`, repeated evaluation and owner-valid recovery.
- Explicit exit from the unprotected provisional priority pool is not equivalent to Release or proof of reusable stock.

## Provisional shortage priority

Při následném shortage competing unprotected provisional Confirmations platí striktní pořadí podle autoritativního vydání Reservation Confirmation: stable oldest-first podle původního authoritative issuance ranku. Žádný best-fit, B2C/B2B/Selling Legal Entity/Purchasing Subject priority ani technické arrival pořadí. Protection a committed obligations jsou mimo tento pool; creation races vlastní #844.

## Migration boundary

Imported Committed Obligation může začít přímo v committed meaning pro již prokázaný imported Order s lineage, bez synthetic OntOS Attemptu. Legacy uncommitted hold bez real Attemptu se na runtime Reservation nepřejmenuje.

## BDD

```gherkin
Scenario: Expired Inventory Confirmation is not renewed
  Given Reservation R for Attempt A has Confirmation C
  And C expires before Commitment Protection was established
  When Inventory evaluates A
  Then A cannot regain Inventory readiness
  And Inventory does not renew C or create another Reservation under A
  And expiry alone does not release R

Scenario: Protection is established without a second obligation
  Given Reservation R constrains 5 piece for Attempt A
  When the selected Reservation Authority establishes Protection P for R while C is valid
  Then P protects those same 5 piece
  And no second independent 5 piece obligation is created

Scenario: Commit preserves one obligation identity
  Given R protects 5 piece for Attempt A
  When Order O is authoritatively proven committed
  Then the same obligation identity continues as COMMITTED_OBLIGATION for 5 piece of O
  And those 5 piece are not counted as both a provisional and a separate committed obligation
```

## Co sem nepatří

Availability promise, Unit conversion, Package/Set decomposition, Payment Authorization, Order ownership/orchestration, Fulfillment execution, provider-specific hold API nebo database locking.

## Hotovo když

Každá obligation má exact demand/allocation, ownera, origin, proof health a bezpečný lifecycle. Neúspěšné efekty nezmizí, expiry neuvolní zásobu a Protection/commit nezdvojí tentýž závazek.

## Children

- [x] #838 `INVENTORY_RESERVATION_IDENTITY_AND_ORIGIN`
- [x] #839 `INVENTORY_RESERVATION_CREATE_RESULT`
- [x] #840 `INVENTORY_RESERVATION_CONFIRMATION`
- [x] #841 `INVENTORY_RESERVATION_CONFIRMATION_EXPIRY`
- [x] #842 `INVENTORY_RESERVATION_RELEASE`
- [x] #843 `INVENTORY_RESERVATION_AFTER_ORDER_COMMIT`

## Reference

`docs/contexts/inventory/CONTEXT.md`; ADR-0023/0024/0026; #831/#844/#846–#850.