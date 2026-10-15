Parent: #810
Inventory root: #794

# Inventory Closed Attempt and Replacement Lineage

## Co to znamená lidsky

Closed `Order Commitment Attempt` is definitively closed against future Order commit. Replacement Attempt is a new Attempt with its own one Inventory Reservation; late work from the predecessor must not reopen it or be rebound to replacement.

The same closure meaning applies to abandoned/uncontinued purchase: customer disappearance, pre-Protection Confirmation expiry, or Confirmation revocation is not closure. **Pre-Protection `EXPIRED` and `REVOKED` are terminal for Inventory readiness of that Attempt; Launch does not replace them with a new Confirmation.**

## Canonical pravidla

- each normal-runtime Inventory Reservation belongs to one exact Attempt and the selected Inventory Backend / one actual Reservation Authority;
- one runtime Attempt has exactly one Reservation;
- predecessor must be authoritatively proven non-committed **and** closed against any future commit before safe replacement or safe provisional Release;
- indeterminate/still-committable predecessor blocks replacement and false Release;
- unresolved Reservation-create side effects, including partial backend holds from an unsuccessful create, count as unresolved predecessor effects and block replacement until authoritatively resolved;
- replacement gets its own Attempt identity, Reservation and owner effects; after pre-protection Confirmation expiry, any later purchase retry follows this replacement path only after predecessor is definitively closed and its Reservation safely released/reconciled;
- predecessor Reservation is not transferred or rebound even when new purchase meaning appears equal;
- predecessor/replacement lineage is preserved without identity/effect reuse;
- late response/work/provider effect still belongs to predecessor;
- late work cannot reopen a closed Attempt or become evidence for replacement;
- actual late provider effect after closure is predecessor reconciliation debt;
- if authoritative Order truth later proves predecessor commit, committed Order is preserved and replacement effects become explicit conflict/debt;
- replacement does not switch Inventory Backend implicitly; backend replacement is separate migration/cutover.

## Abandonment boundary

```text
purchase abandoned / caller disappears
  -> Reservation Confirmation may expire
  -> Attempt still requires authoritative resolution
  -> NOT COMMITTED + CLOSED
  -> Reservation may be released/compensated under selected Reservation Authority
```

Orphan provisional Reservation must not remain active indefinitely merely because no further customer request occurs. If authoritative closure cannot be established, it remains reconciliation debt.

## BDD

```gherkin
Scenario: Abandoned Attempt is safely closed
  Given Attempt A has provisional Reservation R
  And customer flow no longer continues
  And Confirmation expires
  When authoritative Order lifecycle proves A NOT COMMITTED and CLOSED
  Then R may proceed to safe whole-Reservation Release

Scenario: Abandoned Attempt remains indeterminate
  Given customer disappeared
  But A may still commit or its truth is not authoritative
  When cleanup evaluates R
  Then R is not released solely because of abandonment or expiry
  And unresolved state remains reconciliation debt

Scenario: Closed predecessor has a late effect
  Given A is closed and replacement B has its own Reservation
  When late Inventory/backend effect for A arrives
  Then A is not reopened
  And effect is not rebound to B
  And remains debt attributable to A
```

## Co sem nepatří

Approval rebinding semantics, customer cancellation of committed Order, backend migration or implementation scheduler for abandonment.

## Hotovo když

Every failed/replaced/abandoned Attempt has authoritative closure semantics, its single Reservation is safely resolved and Reservation identity is never transferred between Attempts or backends.

## Reference

ADR-0026; #842/#848.
