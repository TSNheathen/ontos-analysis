Parent: #794
Inventory root: #794

# Inventory Reservation Consistency and Recovery

## Co to znamená lidsky

Constrained stock nesmí dostat dvě vzájemně neslučitelné platné guarantees. Timeout, race a retry musí zůstat dohledatelné k původnímu effectu a autoritativnímu výsledku bez duplicate mutation, unsafe Release nebo rollbacku proven Orderu.

## Canonical consistency model

- Stock Position je contention boundary. Successful establishment dává jednomu Attemptu jednu Inventory Reservation pokrývající celý exact Requirement set pod jedním selected Inventory Backend / Reservation Authority.
- Requirement smí použít 1..N Allocations stejného Stock Itemu a Unit; všechny vynucuje stejný selected backend.
- Create Reservation, Release Reservation a Establish Commitment Protection mají odlišné owner-scoped effect identities. Renewal není Launch effect.
- Exact retry řeší stejný effect; materially different intent se stejnou identity je CONFLICT.
- Timeout/lost response je INDETERMINATE do authoritative resolution původního effectu. Fresh random identity není recovery.
- Failed/indeterminate create s partial backend holds nevytvoří partial valid Reservation. Známé/možné holdy zůstávají debt původního Attemptu/create effectu; nejsou prokázaně reusable a blokují unsafe replacement podle #839/#847/#848/#850.

## Commitment boundary

Historický Confirmation read nestačí. Selected backend musí před final Order commit skutečně ustanovit jednu Attempt-bound Protection pro exact Reservation během platnosti její Confirmation. Rozhoduje authoritative establishment time/evidence, nikoli okamžik doručení výsledku; recovery může včasný vznik prokázat po expiry.

Established Protection je monotonic fence: expiry/timeout/event silence/ordinary source change ji neuvolňuje; physical impairment může znamenat protected AT_RISK, ne reusable stock. Proven commit převádí stejnou obligation identity do COMMITTED_OBLIGATION. Proven non-commit + definitive closure dovolí whole-Reservation compensation/Release. Unknown Order outcome ponechává fence a Reconciliation.

Pre-Protection EXPIRED nebo REVOKED je terminal pro readiness Attemptu, nikoli Release; Launch nevytváří successor Confirmation. AT_RISK/UNVERIFIABLE recovery zachovává původní proof identity podle #840.

## Confirmed HITL — recovery preserves meaning and priority

Recovery never uses a binding correction to retarget an existing Reservation from X to Y. A proven live binding mismatch is handled on the same Reservation/proof identity: pre-Protection proof is `AT_RISK`, established Protection remains fenced and `AT_RISK`, and post-commit mismatch is reconciled against preserved actual lineage.

Likewise, owner-valid recovery of the same `AT_RISK`/`UNVERIFIABLE` Confirmation preserves its original authoritative issuance rank. Recovery does not enqueue a new Confirmation, create a new rank or let a younger competing Confirmation advance.

## Recovery boundaries

- Pre-commit compensation vyžaduje authoritative non-commit a closure against future commit.
- Proven committed Order ukončuje rollback path; chybějící Inventory follow-up se reconciliuje jako reálný závazek.
- Physical Receipt/Issue, committed-obligation reduction a external ON_HAND coverage jsou oddělené truths; recovery neopakuje proven effect a neskrývá coverage uncertainty.
- Replacement potřebuje definitivně non-committed/closed predecessor a safe resolution jeho Reservation i známých/možných create effects. Dostává nové Attempt, Reservation a effect identities, ne převzatou Reservation.
- Late predecessor work zůstává jeho reconciliation debt, neotevírá closed Attempt a nepřevazuje se na replacement.

## BDD

```gherkin
Scenario: Expired Inventory Confirmation is not renewed
  Given Confirmation C for Attempt A expires before Protection was established
  When Inventory evaluates A
  Then A cannot regain Inventory readiness
  And Inventory does not renew C
  And expiry alone does not release the Reservation

Scenario: Partial create effects block a competing replacement
  Given create effect E for Attempt A may have held 6 piece of a required 10 piece
  And the original effect remains unresolved
  When a replacement Attempt is considered
  Then Inventory resolves E rather than issuing a fresh competing create
  And no partial valid Reservation or reusable 6 piece is assumed

Scenario: Late recovery proves in-time Protection
  Given Confirmation C expires at T
  And original Protection effect P was authoritatively established before T
  But its result was lost
  When recovery after T proves that establishment
  Then the same Protection P remains established
  And no second Protection is created
  And expiry does not release its fence
```

## Co sem nepatří

Order-wide #331 orchestration, Unit conversion, Package/Set decomposition, DB locking algorithm, shared cross-owner ACID transaction, provider-specific lease implementation nebo Fulfillment workflow.

## Hotovo když

Každý race/timeout/retry/commit-uncertainty scénář zachová původní effect identity, exact demand a ownera; nevznikne incompatible guarantee, duplicate mutation, false Release ani rollback proven Orderu.

## Children

- [x] #844 `INVENTORY_CONCURRENT_RESERVATIONS`
- [x] #845 `INVENTORY_RESERVATION_IDEMPOTENCY_AND_CONFLICT`
- [x] #846 `INVENTORY_COMMITMENT_PROTECTION`
- [x] #847 `INVENTORY_INDETERMINATE_RESERVATION_RECOVERY`
- [x] #848 `INVENTORY_PRE_COMMIT_COMPENSATION`
- [x] #849 `INVENTORY_POST_COMMIT_RESERVATION_RECONCILIATION`
- [x] #850 `INVENTORY_CLOSED_ATTEMPT_AND_REPLACEMENT_LINEAGE`

## Reference

`docs/contexts/inventory/CONTEXT.md`; ADR-0023/0026; #839/#840.