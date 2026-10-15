Parent: #808
Inventory root: #794

# Inventory Reservation Confirmation Expiry

## Co to znamená lidsky

Reservation Confirmation má bounded validity. Launch nepodporuje renewal, prodloužení expiry ani successor/reissue, který by témuž Attemptu vrátil Inventory readiness po pre-Protection expiry nebo definitive REVOKED.

Pokud Confirmation expiruje před skutečným ustanovením Commitment Protection, Attempt už readiness nezíská. Další purchase retry vyžaduje authoritative NOT COMMITTED + CLOSED AGAINST FUTURE COMMIT, safe Release/Reconciliation původní Reservation a nový Attempt + Reservation + Confirmation.

Expiry po již established Protection existující fence neruší. Rozhoduje čas skutečného authoritative effectu, ne čas přijetí důkazu.

## Time semantics

- Trusted-time interval je [valid_from, expires_at); end boundary je exclusive. V čase T = expires_at je Confirmation EXPIRED.
- Stale Cart reference, missing event, process delay ani caller activity interval neprodlužují.
- Začít commit preparation před expiry nestačí: Protection musí být authoritatively established během platnosti Confirmation. Recovery může tuto skutečnost prokázat později.
- Expired Confirmation zůstává immutable historical evidence.

## Canonical no-renewal rule

Launch nemá Renew Reservation, prodloužení expiry, successor Confirmation po expiry/revocation, refresh vracející starému Attemptu readiness ani novou Reservation pod týmž Attemptem jako náhradu expired proofu.

```text
Confirmation expires before actual Protection establishment
  -> terminal loss of Inventory readiness for Attempt A
  -> authoritative NOT COMMITTED + CLOSED
  -> safe Release / Reconciliation of R
  -> optional new Attempt B + new Reservation + new Confirmation
```

Unresolved predecessor se neobchází: indeterminate Release, closure nebo effect truth blokuje replacement podle #850.

## Health-state boundary

- EXPIRED není RELEASED. AT_RISK/REVOKED významy vlastní #840.
- Expired Confirmation nevytvoří novou Protection a v Launch se neobnovuje.
- Protection vzniklá včas zůstává fenced i po expiry, včetně případu, kdy je včasný vznik prokázán až recovery.
- Proven committed obligation není řízena provisional expiry.
- Safe whole Release vyžaduje proven non-commit + definitive closure podle #842/#848.

## Abandoned purchase invariant

Zmizení customera/callera Reservation neuvolňuje. Nepokračující Attempt bez Protection musí eventualně dospět k authoritative NOT COMMITTED + CLOSED před safe Release; bez důkazu zůstává Reconciliation debt.

## BDD

```gherkin
Scenario: Confirmation expires before Commitment Protection
  Given Attempt A has Reservation R
  And Confirmation C for R expires before Commitment Protection is established
  When Inventory evaluates A for final commitment
  Then C is EXPIRED
  And A cannot regain Inventory readiness
  And Inventory does not renew C
  And Inventory does not create another Reservation under A

Scenario: Customer wants to retry after expiry
  Given Confirmation C for Attempt A expired before Commitment Protection
  And A is authoritatively NOT COMMITTED
  And A is CLOSED AGAINST FUTURE COMMIT
  And Reservation R has been safely released or reconciled
  When the purchase is attempted again
  Then a new Order Commitment Attempt B is created
  And B receives a new Inventory Reservation
  And the old Reservation R and Confirmation C are not reused

Scenario: Predecessor remains unresolved after expiry
  Given Confirmation C for Attempt A expired
  But A or Reservation R still has unresolved authoritative outcome
  When another purchase attempt is considered
  Then a replacement Attempt is blocked
  And Inventory does not bypass the unresolved predecessor with a new Reservation

Scenario: Confirmation expires after Commitment Protection
  Given Commitment Protection P was established for Reservation R before Confirmation C expired
  When C later becomes EXPIRED
  Then P remains fenced
  And protected Quantity is not reusable solely because C expired

Scenario: Protection was established before expiry but proven later
  Given Confirmation C expires at time T
  And the selected Reservation Authority established Protection P before T
  But OntOS did not receive authoritative success evidence before T
  When recovery after T proves that P was established before T
  Then P is treated as established
  And C being EXPIRED does not invalidate P

Scenario: Protection was not established before expiry
  Given Confirmation C expires at time T
  And authoritative recovery proves that Protection P was not established before T
  When Inventory evaluates Attempt A
  Then A cannot regain Inventory readiness
  And no successor Confirmation or new Protection is created under A
```

## Co sem nepatří

Concrete abandonment timeout, scheduler, polling, provider TTL implementation, Unit conversion, substitution nebo generic renewal of non-Inventory owner proofs.

## Hotovo když

Expiry před Protection je terminal pro readiness původního Attemptu; expiry není Release. Včasná Protection není zneplatněna pozdním doručením důkazu. Replacement vzniká až po safe predecessor resolution a nepřebírá původní identity.

## Reference

`docs/contexts/inventory/CONTEXT.md`; ADR-0026; #840/#842/#846/#850; #329/#331 downstream read-only.