Parent: #808
Inventory root: #794

# Inventory Reservation After Order Commit

## Co to znamená lidsky

Po proven Order commit už provisional Reservation není pouze provisional. **Jeden Order Commitment Attempt má exactly one Inventory Reservation a stejná underlying stock-obligation identity po proven commit pokračuje v `COMMITTED_OBLIGATION` lifecycle meaning pro exact Accepted Order. Commit nevytváří druhý paralelní obligation Resource.**

Inventory step 11 definuje co stock obligation znamená; Fulfillment workflow patří podle #253 až step 36.

## Inventory-owned semantics

- runtime proven commit -> the same successful Reservation/obligation identity transitions into `COMMITTED_OBLIGATION` meaning bound to exact Order; no second duplicate stock-obligation Resource is created;
- committed obligation preserves exact Catalog Selection provenance, Stock Items, Quantity + Unit, Stock Allocations and selected Inventory Backend / original Reservation Authority;
- old provisional Confirmation expiry committed obligation neuvolňuje;
- remaining committed Quantity remains constrained until explicit owner-governed transition reduces/ends it;
- obligation Quantity se nepřevádí do jiné Unit a Package/Set se post-commit nerozkládá;
- physical inability honorovat committed Quantity je real post-commit exception, not false non-commit or silent free stock;
- `Imported Committed Obligation` may begin directly in committed meaning for already-proven imported Order without fake historical Attempt.

## Confirmed HITL — binding correction after commit

If owner-valid correction later proves that committed Selection S was historically reserved through erroneous `S -> X` while Current S resolves to Y, the committed obligation remains historically bound to X. Inventory does not retarget it to Y, fabricate a replacement obligation or roll back the Accepted Order; the mismatch is a post-commit Inventory exception/Reconciliation matter.

```gherkin
Scenario: Binding correction after commit preserves actual obligation history
  Given Order O is committed with an Inventory obligation for Selection S through Stock Item X
  And owner-valid correction later proves Current S should resolve to Stock Item Y
  When Inventory evaluates the committed obligation
  Then the obligation remains historically bound to X
  And Inventory does not retarget it to Y
  And Order O is not rolled back
  And the mismatch requires post-commit Reconciliation
```

## Physical Issue boundary

- physical Issue and committed-obligation reduction are distinct business transitions;
- proven Issue is not repeated because a later obligation update failed;
- external ON_HAND + Issue composition requires Source Coverage Evidence;
- reducing obligation alone does not create reusable physical stock.

## Roadmap boundary — step 36

Fulfillment later defines preparation/picking/handoff, partial fulfillment and exact choreography of physical Issue/obligation reduction. Inventory only defines the continuing stock obligation and safety invariants.

## BDD

```gherkin
Scenario: Attempt commits
  Given Attempt A has complete protected Inventory Reservation R
  When Order O is authoritatively proven committed
  Then the same obligation identity represented by R continues in COMMITTED_OBLIGATION meaning for O
  And its selected Inventory Backend / Reservation Authority provenance remains preserved

Scenario: Commit preserves exact stock meaning
  Given Reservation R holds 10 piece of Stock Item X
  And exact allocations are recorded
  When Order O is authoritatively proven committed
  Then R continues as COMMITTED_OBLIGATION for the same 10 piece of X
  And Inventory does not convert Unit or decompose the Selection

Scenario: Obligation reduction does not recreate physical stock
  Given physical Issue 5 piece has occurred
  And committed obligation is reduced by 5 piece
  When old external ON_HAND still excludes that Issue
  Then reduction does not make those 5 piece reusable
  And Source Coverage Evidence is required
```

## Co sem nepatří

Fulfillment workflow, shipment model, customer cancellation/refund, Unit conversion, Package/Set decomposition, picking algorithm or Order acceptance orchestration.

## Hotovo když

Pozdější Fulfillment může bezpečně spotřebovat committed Inventory obligation bez změny exact Stock Item/Quantity/Unit meaningu a bez toho, aby #794 vlastnil fulfillment lifecycle.

## Reference

`docs/contexts/inventory/CONTEXT.md`; ADR-0026; #253 step 36; #833/#836/#849.
