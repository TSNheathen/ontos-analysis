# P1 Inventory

**Standalone root / umbrella issue.** #253 is the Commerce planning catalog/sequence reference, not this issue's parent.


## Execution status labels — authoritative agent gate

Every human or coding/planning agent working in the #794 tree must inspect the issue's execution-status label **before** treating its body, comments, checklist, GOLD/readiness wording or `specified` label as permission to work.

Exactly one of these execution labels may govern an open actionable issue:

- **`status:now`** — this issue's defined Current scope may be processed now. The label does not authorize work explicitly owned by a downstream capability, bypass dependencies, or replace required HITL decisions.
- **`status:park`** — **do not implement, expand, or pull this scope forward.** Do not add code, architecture, dependencies, workflows or speculative detail merely to complete it. Resume only when the explicitly linked #253 roadmap topic is activated by the product owner/HITL and the status label is changed away from PARK.
- **`status:tracking`** — organizational umbrella/index only. Do not implement the parent itself. Work only on separately scoped descendants whose own execution label permits it.
- **`status:later`** — outside the accepted Launch scope. Roadmap progress alone does not activate it. Planning or implementation requires explicit product-owner activation and a subsequent status-label change.

Agent rules:

1. For an open issue, the execution-status label is the authoritative execution gate. `planning`, `specified`, GOLD/readiness text, unchecked tasks, older comments or an open GitHub state never override `status:park`, `status:tracking` or `status:later`.
2. A closed / not-planned / duplicate issue remains non-actionable regardless of an old label.
3. **Missing or multiple execution-status labels are an execution ambiguity.** Do not guess. Stop work on that issue and return it for HITL/status correction.
4. Agents must not change these execution-status labels on their own. A status transition requires explicit product-owner/HITL instruction.
5. A PARK issue must identify the #253 roadmap topic that can later reactivate it. Until that activation and status change, upstream completion does not implicitly unpark it.
6. There is no PARTIAL execution state. If Current and future work would otherwise coexist in one work item, split the work into separate issues before assigning NOW/PARK/LATER.


## Canonical purpose

Inventory owns provider-neutral stock-bearing Resources, physical-stock meanings/evidence, exact Catalog-to-Stock Bindings, Stock Requirements, Stock Allocations and Inventory-recognized obligations within explicit authority boundaries. It answers what exact stock exists, where it is constrained, what its Quantity means, what demand must be held, who enforces it and what safely changes or ends the obligation. Availability owns the customer-facing sell/deliver promise.

## Authority and backend selection

One Customer Configuration selects exactly one Inventory Backend for all Launch Stock Locations, Stock Positions and Inventory Reservations: a customer-provided External Business System or the OntOS-provided WMS. Backend selection is not separate per location, Channel, Selling Legal Entity or Attempt. These are alternative modes, never simultaneous authoritative backends.

An external backend is used directly through its supported API / Integration Route; the OntOS-provided WMS is not an intermediary or automatic fallback. The selected backend is the actual Reservation Authority and the authoritative physical-stock backend under its declared contract. Inventory remains the public domain boundary, not a competing physical writer. Availability, Order Gate, Integration Route and provider adapter do not become authority by consuming or transporting evidence.

Changing backend is an explicit migration/cutover decision, not ordinary runtime composition or outage recovery.

## Stock model and demand

- Each supported exact Launch Catalog Selection requires exactly one valid Stock Item; each Stock Item has one immutable exact Selection meaning and explicit stock Unit. Catalog-to-Stock Binding selects the Current relation but never mutates Stock Item meaning. If a historical binding `S -> X` is proven erroneous and corrected to `S -> Y`, X does not retroactively become another representation of S; the erroneous relation and actual historical obligation lineage remain evidence, while Y must itself carry the correct S meaning. Missing/conflicting/incompatible binding is typed non-success, not inference or a stock-free purchase path.
- Material Package Content, Set Composition or Product Configuration meaning change requires a new Item; historical Items remain addressable. Configuration Definition Revision alone is validation evidence, not a new stock identity.
- Stock Location is an explicit operational scope, not a Storefront/address/pickup identity. Stock Position is a durable Inventory Resource with its own stable identity and is the constrained quantity scope for one Item in one Location. `(Customer Configuration, Stock Item, Stock Location)` is the Launch Current-uniqueness rule, not the Position identity itself; ordinary quantity/evidence/correlation/backend changes do not rotate Position identity, while a later distinct Position never rewrites historical references to an older Position. Distinct simultaneous constraints require distinct Locations.
- ON_HAND is authoritative absolute physical Quantity. RESERVED is derived from Current provisional Reservation Allocations, not independently writable truth. COMMITTED_OBLIGATION remains separate. Quantities are non-negative and use exact Item Unit/precision; inconsistency is explicit, not repaired by hidden arithmetic.
- Known 0 and `Stock Evidence` states `UNKNOWN`, `MISSING`, `STALE`, `INDETERMINATE` are distinct. The same tokens used by another typed outcome keep that outcome's meaning; UNAVAILABLE describes a dependency and OMITTED describes absence from a batch, not another stock-evidence state. Owner evidence determines Currentness/order, never arrival time.
- One stable `Purchase Demand Occurrence` identity from the exact prospective purchase + exact Selection + requested Quantity/Unit produces one Requirement for its Item, or typed failure. Equal-valued occurrences remain distinct when their occurrence identities differ; the occurrence identity is preserved into the exact Order Acceptance Decision Bundle and Inventory never derives it from array order, Pricing calculation or a Stock Requirement it creates.
- Inventory preserves Quantity/Unit: 2 piece with length=500 mm remains 2 piece, not 1000 mm. A Stock Item actually measured in millimeter remains measured in millimeter.
- Exact Package Selection is one Package Stock Item; fixed Set Selection one Set Stock Item. Inventory never decomposes their contents, converts Units or derives purchase Quantity from configuration attributes.
- Demand is defined before allocation. One Requirement may use 1..N Allocations across Positions/Locations for the same Item/Unit, collectively covering the unchanged requested Quantity. Location availability never substitutes another Item or Unit.
- Shared Position access requires explicit Inventory-owned `Stock Sharing Eligibility` for a qualified commercial scope; common Channel, Selling Legal Entity, Product or address does not infer shared capacity.

## Standard Launch purchase and Reservation lifecycle

Every supported standard B2C/B2B purchase requires enforceable owner-issued Reservation evidence and Commitment Protection before Order commit. Positive stock, local RESERVED, cached evidence, Availability result, backend outage or unsupported capability never substitutes this guarantee. Preorder/backorder/made-to-order/order-to-source without that protection is a separate future capability, not fallback.

Successful Reservation establishment means exactly one normal-runtime Inventory Reservation for one exact Tenant/Order Commitment Attempt, covering its whole mandatory Requirement set through Allocations under the same selected backend. No caller-visible partial success and no separate COMPLETE lifecycle status exist.

Each Reservation/Attempt has one Confirmation identity and one Commitment Protection identity; exact retries recover the original effects/proofs rather than create siblings. Reservation, Attempt and effect idempotency identities are distinct. Same effect identity plus materially changed intent is CONFLICT. Timeout/lost response remains INDETERMINATE until the original owner resolves it.

Failed/indeterminate create may leave real or possible partial backend holds without a successful Reservation. Those portions remain attributable to the original Attempt/create effect as Reconciliation debt, are not a partial valid Reservation and are not assumed reusable. When relevant to stock consumers, Inventory exposes this separately from `RESERVED` as `Unresolved Reservation Effect Constraint` evidence: exact Position/Quantity/Unit when owner-proven, otherwise explicit `INDETERMINATE` constraint uncertainty. They must be safely resolved before competing replacement.

Confirmation has bounded validity [valid_from, expires_at) and is not renewable in Launch. Pre-Protection EXPIRED or REVOKED is terminal for that Attempt's Inventory readiness; AT_RISK/UNVERIFIABLE may recover only through owner-valid verification of the same proof identity. None of these proof meanings is RELEASED.

Whole provisional Reservation Release is a separate owner effect, safe only with authoritative NOT COMMITTED + CLOSED AGAINST FUTURE COMMIT. Expiry, revocation, abandonment, payment failure, missing projection and timeout do not supply that proof. Abandoned Attempts must eventually reach authoritative closure before safe Release; unresolved work remains visible debt. Replacement gets new Attempt/Reservation/effect identities after safe predecessor resolution. Late predecessor work is not rebound or allowed to reopen the closed Attempt.

## Provisional shortage priority

**Strict priority by authoritative Reservation Confirmation issuance order — stable oldest-first rank while the Confirmation remains in the unprotected provisional priority pool** (striktní pořadí podle autoritativního vydání Reservation Confirmation).

This applies only to competing unprotected provisional Confirmations after a material shortage in the affected constrained scope. It is not physical picking order or a promised winner of new concurrent create requests. Technical HTTP/message/worker/DB arrival order does not determine priority. No B2C/B2B/Selling Legal Entity/Purchasing Subject precedence, best-fit skipping or quantity optimization. If an older Confirmation cannot remain fully healthy, a younger one does not bypass it merely because it fits. Unknown authoritative order remains indeterminate. Protection and committed obligations are outside this pool; replenishment alone does not renew an old guarantee.

### Confirmed HITL — live binding correction

If owner-valid correction proves that a live Reservation was created from erroneous Catalog-to-Stock Binding `S -> X` and Current correct meaning is `S -> Y`, the existing Reservation/Requirements/Allocations are never retargeted from X to Y and history is never rewritten. Before Protection the affected Confirmation is `AT_RISK` and unusable for new Protection. After Protection, the X fence remains and the protected obligation is `AT_RISK`/Reconciliation debt. After proven commit, actual X lineage is preserved and the mismatch is a post-commit Inventory exception/Reconciliation matter. Binding correction itself is neither definitive `REVOKED` nor `RELEASED`.

### Confirmed HITL — stable provisional shortage rank

Authoritative issuance rank is independent of Current health. `AT_RISK` / `UNVERIFIABLE`, repeated evaluation and owner-valid recovery of the same Confirmation identity do not reset or lower the rank and do not allow a younger Confirmation to skip the older one. Explicit exit from the unprotected provisional priority pool occurs only at a lifecycle boundary such as established Protection, `EXPIRED`, definitive `REVOKED`, `RELEASED`, or transition to `COMMITTED_OBLIGATION`; pool exit is never itself proof of Release or reusable stock.

## Commitment Protection and post-commit

Immediately before final Order commit, the selected Reservation Authority must actually establish one Attempt-bound Protection for the exact Reservation while its Confirmation is valid. Actual authoritative establishment time/evidence matters, not when OntOS learns the result. Recovery after expiry may prove that the original Protection was established in time; it does not create a new Protection from expired evidence.

Once established, the exact protected Quantity stays fenced from incompatible use. Confirmation expiry/revocation history, timeout, event silence or ordinary source/binding change do not release it. Physical impairment may mean protected AT_RISK, not reusable stock. Proven commit changes the same underlying obligation identity into COMMITTED_OBLIGATION for the exact Accepted Order; no duplicate obligation Resource or double-counted Quantity is created. Proven non-commit + definitive closure permits safe whole Release/compensation. Unknown Order outcome keeps the fence and requires Reconciliation.

Committed obligations preserve Selection provenance, Items, requested Quantity/Unit, Allocations and original authority. Physical Stock Issue and obligation reduction are separate owner transitions; recovery never repeats a proven physical effect. Post-commit physical inability is a real exception, not false rollback, cancellation or silent release.

## Physical changes, source coverage and relations

Supported Receipt/Issue and high-risk Stock Correction act only through the selected backend's authority contract. Correction establishes absolute corrected ON_HAND, not an ordinary movement or hidden local override. Evidence must still represent Current physical truth at application: uncovered intervening Receipt/Issue prevents blindly applying an old count. Proven unreliable truth with unknown replacement remains INDETERMINATE.

Source Coverage Evidence must establish whether an external ON_HAND assertion includes/excludes/predates each material separately known authoritative Receipt or Issue. Unknown material coverage remains Reconciliation/INDETERMINATE; no guessed subtraction/addition, double apply or stale snapshot presented as post-effect stock. Physical changes and source imports never silently create, shorten or release obligations. Stock Block/Release is Later (#829).

Inventory-owned relations have explicit owner-governed lifecycle: establish/correct/end-or-supersede Catalog-to-Stock Binding; establish/confirm/correct/end external Item/Location correlation; establish/change/end sharing eligibility for future Reservations. Corrections preserve historical use. Concrete UI/import mechanics are downstream; missing Current relations are typed non-success.

## Migration

An already-proven imported Order may receive Imported Committed Obligation directly with source lineage, without a fabricated historical OntOS Attempt. Legacy uncommitted hold without a real Attempt is not relabeled as canonical provisional Reservation.

Backend replacement is optional and atomic for the whole Customer Configuration. All pre-cutover provisional Reservations/effects must be authoritatively resolved before switch; unresolved possible effects block the whole switch. Provisional Reservations do not move to the replacement backend. Committed obligations may continue with preserved lineage. Migration tooling may read both systems without creating simultaneous runtime authority. External identifier/correlation evidence preserves its actual issuer/backend origin across the boundary; a late pre-cutover assertion is never re-qualified through the post-cutover backend merely because that backend is Current. Late old data does not overwrite new authority.

## Public boundary and governance

Consumers use declared Inventory Actions/governed reads, typed outcomes and minimal committed Domain Events with real consumer use cases. No private table access, generic patch, direct provider Reservation bypass, shared business transaction or raw provider payload as canonical contract. Events do not replace Current owner proof.

Attempt-bound Confirmation and Protection belong to Order Commitment Proof Set, not pre-attempt Order Acceptance Decision Bundle (ADR-0021). Order owns commit/closure; Availability promise; Fulfillment execution. Every operation has its Permission/scope; relation management is distinct from reserve/read, high-risk correction/recovery has stronger governance and Permission never changes fact authority. History, Privacy Owner Contract adoption and safe operational visibility follow #812; no direct customer-profile copy merely for reservations.

## Representative BDD

```gherkin
Feature: Inventory Launch invariants

  Scenario: A Customer Configuration cannot split its backend by location
    Given Customer Configuration C selects External Business System E
    When another Stock Location in C is configured to use OntOS-provided WMS instead
    Then the configuration is invalid
    And Inventory does not operate both as authoritative backends

  Scenario: Failed creation leaves recoverable effects but no partial valid Reservation
    Given Attempt A requires 10 piece
    And original create effect E holds only 6 piece before the whole creation fails
    When Inventory evaluates A
    Then no successful partial Inventory Reservation is reported
    And the 6 piece remain attributable to A and E as Reconciliation debt
    And they are not assumed reusable

  Scenario: In-time Protection is proven after expiry
    Given Confirmation C expires at T
    And original Protection P was established while C was valid before T
    But its success response was lost
    When recovery after T proves the authoritative establishment
    Then the same Protection P remains established
    And C expiry does not release its fence

  Scenario: Commit preserves one stock obligation
    Given Reservation R protects 5 piece for Attempt A
    When Order O is authoritatively proven committed
    Then the same obligation identity continues as COMMITTED_OBLIGATION for O
    And those 5 piece are not counted as two independent obligations
```

## Out of scope

Catalog/Product/Variant/Package/Set/Configuration ownership, commercial Quantity policy, Unit conversion/decomposition, Pricing/Tax/Payment semantics, customer-facing Availability, final Order orchestration, Fulfillment execution, generic integrations, provider-specific API/DB/locking implementation and full migration runbook. #862 is the acceptance TRACKING index; #882 owns executable Inventory step-11 acceptance.

## Children

- [x] #796 `INVENTORY_SCOPE_AND_AUTHORITY`
- [x] #798 `INVENTORY_STOCK_MODEL`
- [x] #801 `INVENTORY_CATALOG_TO_STOCK_REQUIREMENTS`
- [x] #804 `INVENTORY_OWNED_STOCK_CHANGES`
- [x] #806 `INVENTORY_EXTERNAL_STOCK_CONTRACTS`
- [x] #808 `INVENTORY_RESERVATION_LIFECYCLE`
- [x] #810 `INVENTORY_RESERVATION_CONSISTENCY_AND_RECOVERY`
- [x] #811 `INVENTORY_PUBLIC_CONTRACTS_AND_CONSUMERS`
- [x] #812 `INVENTORY_GOVERNANCE_AND_OPERATIONS`
- [x] #813 `INVENTORY_MIGRATION_AND_ACCEPTANCE`

## Canonical references and synchronization scope

`docs/contexts/inventory/CONTEXT.md`; shared `docs/contexts/ontos/CONTEXT.md` and `docs/contexts/commerce/CONTEXT.md`; ADR-0021, ADR-0023, ADR-0024, ADR-0026. ADR-0025 and #826 remain superseded discovery history. #253 is roadmap sequence only; Wayrepo is secondary discovery/integration evidence.

Body and substantive GOLD are synchronized to confirmed decisions through 2026-09-21. Repository documentation outside this issue tree still requires separately approved synchronization; this issue does not authorize writes outside #794. Issue updated_at is aggregate activity, not an isolated body-edit timestamp.