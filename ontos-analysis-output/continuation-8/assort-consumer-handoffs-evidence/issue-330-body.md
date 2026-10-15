<!-- execution-status-park:start -->
## Execution status — PARK

**Why parked:** Order Acceptance Decision Bundle is the pre-attempt representation owned by the parked #329 Order Commitment Gate and belongs to current #253 roadmap step 34.

**Resume with:** Current #253 roadmap — step 34, Order Commitment Gate + Order Acceptance Decision Bundle + Reconciliation (#329 / #330 / #331).

**Existing upstream contract:** the exact customer submission/candidate and owner-issued Catalog, Pricing, TAX, Assortment, policy, Approval and other material decisions/evidence remain authoritative in their owning capabilities. #944 owns final TAX semantics; #318/#323 own Approval proposal/revalidation semantics; #479 owns Catalog selection/evidence. This issue only defines how already-authoritative pre-attempt meaning is represented together.

**When resumed:** implement one immutable, versioned, canonical-hashable pre-attempt Bundle for the exact candidate, with deterministic identity/canonicalization and strict separation between Bundle content and later Attempt-bound Proof Set items.

**Do not now:**
- implement Bundle persistence, hashing/canonicalization runtime, migrations or APIs;
- recalculate, normalize away or reinterpret owner-issued business decisions/evidence;
- include Attempt identity, Payment Authorization, Inventory protection, Approval final proof or other attempt-bound proofs in the Bundle hash;
- fabricate a provisional Bundle merely to unblock #323 or other parked consumers.

**Activation:** only after explicit product-owner/HITL activation of #329 / roadmap step 34 and execution-status label change.
<!-- execution-status-park:end -->

Parent: #329

# Order Acceptance Decision Bundle

<!-- tax-907-downstream-boundary:start -->
## Boundary vůči TAX #907

#907 je upstream TAX owner implementace. Tento issue a větev Order Commitment je **downstream** a **není součástí implementačního scope ani readiness gate stromu #907**.

- Owner-local implementace TAX musí být proveditelná bez implementace tohoto issue a bez dummy/provisional downstream API.
- Tento issue později spotřebuje canonical public TAX contracts a owner-issued Tax meanings; neurčuje ani nepřepisuje TAX ownership, Tax Decision/Tax Result, Tax Rounding, Tax-Relevant Time ani Accepted Tax Terms.
- Neexistující nebo nedokončený runtime tohoto issue znamená **pending downstream integration**, nikoli nehotovou implementaci TAX.
- Pokud downstream implementace později odhalí skutečný defect ve veřejném TAX contractu, musí být popsán jako konkrétní contract defect. Samotná absence downstream kódu není důvod znovu otevírat již přijatou TAX business semantics.
- Execution status tohoto issue neovlivňuje execution readiness owner-local práce ve stromu #907.

<!-- tax-907-downstream-boundary:end -->

## Purpose and authority

Capture one immutable, versioned, canonical-hashable **pre-attempt** representation of an exact final purchase candidate and the owner-issued decisions/evidence defining it.

This is a downstream planning specification. Explicit PO decisions, canonical owner vocabulary and accepted ADRs govern it; #329–#331 do not override Catalog, TAX, Pricing, Inventory, Assortment or Approval contracts. TAX follows ADR-0027 and #942–#944. Catalog contributes through #479; Approval through #318/#323.

The Bundle is prospective until Order commit. It is not an Order, Attempt, shared transaction, universal cache, owner of source facts or guarantee that all later gates succeed. It proves that its represented owner decisions concern the same exact purchase.

## Acyclic construction and pre-Bundle recovery

```text
trusted customer submission / governed replacement candidate
  -> durable submission/candidate identity + frozen intent + Order Commitment Time T
  -> final Tax Decision/Result for that exact candidate @ T
  -> customer-terms compatibility + pre-Bundle approval compatibility where required
  -> immutable Order Acceptance Decision Bundle
  -> Order Commitment Attempt
  -> Order Commitment Proof Set
  -> Gate -> Order / non-commit
```

The submission/candidate recovery record is not an Order Commitment Attempt and needs no final Bundle hash. #331 owns the handoff/recovery requirements; #944 owns final TAX idempotency. Do not create an Attempt early or fabricate a Bundle hash to close the pre-Bundle recovery gap.

Only evidence whose meaning can exist independently of an exact Attempt belongs in the Bundle. Attempt-bound Approval Revalidation, Assortment/Pricing Commitment Confirmations, Inventory Reservation Confirmation/Commitment Protection and Payment Authorization remain in the Proof Set, outside the Bundle hash. This prevents Bundle hash -> Attempt -> proof -> changed Bundle hash recursion.

## Customer-confirmed terms before final Bundle

- Bind finalization to the exact backend-issued representation the customer submitted, not untrusted client arithmetic.
- Compare final proposed prices, fees/Shipping, Tax, currency and composed Purchase Payable Amount with those confirmed terms. Commerce owns composition under #921; Pricing remains pre-Tax; TAX does not own payable composition.
- A change of customer-facing proposed terms produces a visible change notification and revised authoritative terms. Do not commit those changed terms under the old click, including price decreases. Renewed customer submission gets new T/final TAX.
- This applies to B2C, Guest and B2B, including Within Limit/no-approval paths. Purchasing Approval is not a substitute for customer confirmation.
- If approval applies, #323 phase 1 consumes #943's exact old/new Tax materiality evidence without requiring a final Bundle hash or Attempt. This compatibility check does not issue final `APPROVAL_VALID`, bind or consume approval.
- Material approval change requires the prescribed new proposal/reapproval path. After human reapproval start a new final submission/T; do not hold the original T through a long human cycle.
- Pure owner-attested non-material evidence differences are not silently treated as price changes. Retained consent/approval must still concern exactly the same confirmed business terms.

## Required identity and scope

- Tenant and explicit Selling Legal Entity;
- B2C/B2B Channel, Storefront, Commerce Market, locale and one trusted Order Commitment Time T;
- concrete Retail Customer Profile, Counterparty Purchasing Profile or permitted Guest Purchase Context;
- acting Principal and required Retail Portal Profile Binding/Counterparty Commerce Permissions, or trusted Guest correlation;
- source Cart ResourceRef/revision where applicable;
- exact Purchase Demand Occurrence identities;
- canonical Bundle schema/hash version and hash;
- safe linkage to the durable submission/candidate and customer-confirmed representation.

The Attempt identity is excluded. It is created later and binds permanently to this exact Bundle hash/version. Do not treat the whole Commerce Purchasing Context as an opaque TAX invalidation blob; #937 owns Tax-material versus traceability-only meaning.

## Exact Catalog content

Each occurrence preserves canonical **Catalog Selection + Quantity + Unit**, never loosely related IDs:

1. Product and exact Variant ResourceRefs, validated relation and Tenant scope. Product alone is not an exact target.
2. Independently selected Package Option and exact Package Content Revision where applicable. A Package Option is the selectable role of Package Definition, not another registry.
3. Complete Product Configuration as an immutable value of the exact target, stable choices/values/units; definition Resource and exact Definition Revision remain separate evidence. No mandatory fabricated Configuration ResourceRef.
4. For a Set Product, pinned Set Composition Revision and fixed required component selections/quantities/units, including packaged Sets. No parallel Set registry, live latest composition or invented component Price/stock decomposition.
5. Requested/resulting Quantity, explicit Quantity Normalization, conversion basis and Current #333 Commerce Quantity Resolution. Normalization and presentation of a changed quantity precede Pricing/approval/finalization.
6. Catalog Selection Evidence with material direct/indirect lifecycle/type/inherited/component/configuration/unit revisions and declared validity. A direct Variant edit is not the only invalidation source.

Package-count entry convenience resolves to the Variant and exact converted quantity with conversion revision; it does not fabricate independently selected packaging. Equal-valued Purchase Demand Occurrences remain distinct. Catalog admissibility and commercial quantity policy are separate outcomes. No reference means implicit latest.

## Other required pre-attempt content

- Final frozen line prices, discounts, commercial fees, Shipping/Delivery charges, totals/currency and source attribution as exact Monetary Amounts; no double inclusion of a Pricing Fee already in Pricing total.
- Final purchase-scoped `Tax Decision` + `Tax Result`, exact Taxable Supply Unit mapping, Tax rounding and source/rule evidence for this candidate's T.
- Customer Price Group Resolution and material Pricing/Tax source references actually used.
- Purchase Value, Effective Purchase Limit Policy, comparable-value/FX evidence where needed and limit result. Purchase Value remains pre-Tax and distinct from payable.
- Resolved Payment Term values/definition/resolution sources, Invoice Recipient and Delivery Destination values/references.
- Assortment Decision Evidence, material Fact Currentness and owner-verifiable Set Completeness evidence.
- For Set purchase, complete Assortment Purchase Constituent identity set from the pinned composition, exact constituent evidence actually established, and composed outcome.
- Availability/other prospective eligibility evidence where part of purchase meaning before Attempt creation.
- Exact approved proposal/request, completed route/Decisions and pre-Bundle compatibility evidence where required, not later attempt-bound Approval Revalidation.
- Declarations of required later owner proofs and their owner-defined validity/expiry requirements.

Independent owners retain authority. The assembler does not infer loose-piece substitutions, Set component price sums, stock decomposition or unspecified defaults.

## Set Assortment invariants

The one-selection evaluation unit is `Assortment Purchase Constituent`, not `Assortment Candidate`. For a Set, preserve the top-level selection plus all required exact non-set component identities. Each evaluated constituent retains its independent Boundary path and ordinary participating/maximal Candidate set; never flatten them into one resolver.

```text
any constituent INELIGIBLE -> Set INELIGIBLE
otherwise any required constituent INDETERMINATE -> Set INDETERMINATE
all required constituents ELIGIBLE -> Set ELIGIBLE
```

An authoritative deny may short-circuit; do not fabricate unevaluated sibling outcomes. Pin the complete required constituent identity set even when outcome evidence is partial due to that valid short-circuit. Positive Set commitment requires actual positive coverage for every required constituent; neither top-level Set ALLOW nor component ALLOW bypasses another constituent.

## Canonicalization and hashing

1. Decode canonical business values, trusted scope, exact source references and contract/schema versions. Raw client JSON is not authority.
2. Version object-key order, exact-decimal encoding, currency precision, timestamps, optional/null handling and arrays. Ordered components and unordered sets follow owner semantics, not transport order.
3. Exclude trace IDs, cookies, credentials, tokens, volatile transport metadata, display-only text and secrets. Safe business submission/confirmation linkage is not a license to hash arbitrary transport headers.
4. Exclude Attempt identity and Proof Set. They do not yet exist as pre-attempt content.
5. Incompatible canonicalization requires a new version and explicit compatibility handling.
6. Same complete canonical purchase plus included pre-attempt evidence under the same versions yields the same hash. Different material purchase meaning must not be deliberately collapsed.
7. Changed included evidence/source revision produces a new representation/hash even when owners attest semantic equivalence. Do not mutate the old Bundle or fabricate an unchanged hash.
8. Legitimate same-Attempt proof renewal does not change the hash merely because proof ID/observation/expiry changes.
9. Changed Set composition, component selection, required constituent identity set or included Assortment evidence changes the represented Bundle.
10. T and exact final TAX are part of the represented business meaning. Retry recovers them; it does not generate a new timestamp/hash.

## TAX business time versus actual gate time

T is captured once for this candidate and selects its final Launch TAX. It is not the clock used to validate every later proof or Current Permission.

Retain actual Tax Evaluation Time and other owners' issuance/check/expiry times. At proof use, #329 applies the actual trusted owner-defined boundary, not historical T. A proof issued after T is not rejected merely because its issuance follows T; an expired proof is not revived by comparing expiry with T. Preserve actual Order persistence/recording time separately from business acceptance time.

The broad sentence in `docs/contexts/commerce/CONTEXT.md` saying every commitment-time decision uses the same instant needs corresponding documentation clarification. It must not be implemented as backdating all non-TAX checks; #329 records the exact required upstream documentation handoff.

## Frozen TAX and owner-specific changes

- TAX finalization follows #944 and is durably recoverable before Bundle persistence. Finalization is one canonical business result, not physical exactly-once CPU execution.
- TAX contributes no attempt-bound Confirmation, TTL, renewal or post-finalization source validation. Same-Bundle retry uses the original result.
- Ordinary later Current Tax changes do not rewrite/invalidate that frozen Tax meaning or by themselves force replacement Bundle.
- Other owners keep their own actual-time validity/expiry/reservation semantics. No universal consistency or renewal model is inferred.
- If another owner's required fresh validation exposes changed Bundle-contained evidence/meaning, use #331 replacement semantics rather than patching the Attempt. A genuinely replacement candidate has its own durable identity, new trusted T and final TAX for its exact source binding; this is not recomputation of the old Bundle.
- Evidence-only governed replacement can retain approval/customer confirmation only with owner-attested preserved business terms and safe predecessor closure. If its new final terms change, notify/reconfirm and reapprove where required. No permission to change keys merely to bypass an unknown predecessor is introduced.
- #930 now selects the exceptional wrong-at-T policy: reconcile unknown commit first; if non-commit is proven, close the old path and require corrected resubmission. Immutability preserves the old evidence; it does not authorize that known-wrong uncommitted Bundle to proceed.

## Commitment and recovery

#329 creates/resolves Attempt only after this final immutable Bundle exists, then acquires exact-bound proofs in a separate Proof Set. Required Inventory/Payment/Pricing/Assortment/Approval contracts remain independent. Inventory has one Reservation per Attempt and its Launch Confirmation is not renewable; generic wording here does not override it.

Different content cannot reuse one Attempt/idempotency identity as a retry. Unknown old commit blocks competing effects. For Set Assortment, a Confirmation covers one exact Candidate for one constituent; coverage of the Set and all required components cannot be replaced by a single top-level Confirmation.

## Historical handoff and privacy

On successful commit, Order owns immutable accepted selections/quantities/commercial values/source evidence and safe references to the exact Proof Set used, without inserting proofs into the original Bundle hash.

Retain actual package/Set/configuration meaning and pinned document/source versions, not live latest references. Set history keeps complete constituent identity set, actually established independent evidence, composed outcome and exact accepted proof instances.

Accepted Tax Terms preserve the final result used. For supported returns, the authoritative baseline is the original authoritative accepted purchase document/record: an accepted B2C Order Snapshot when that is the final purchase record, or the relevant accepted Billing Document/invoice when one exists. Reading that historical baseline does not call live Catalog, Inventory, Pricing or Current TAX to reconstruct it.

Retain only necessary authorized business/audit data. Apply owner-specific minimization, encryption, retention and visibility. Never store raw Payment instruments, credentials, tokens, invitation/recovery/claim secrets or unrestricted provider payloads.

## Acceptance

Tests cover pre-Bundle crash recovery; customer notification and new submission for changed upward/downward price or Tax/payable; approval comparison without a hash cycle; deterministic canonicalization; package 10->8 without silent conversion; exact occurrence identities; indirect Catalog changes; Set denial/indeterminate/complete-positive composition and short-circuit evidence; same-values/different-included-evidence hashes; source change during preparation; no TAX recomputation on same-Bundle retry; actual proof time distinct from T; owner-allowed proof renewal without hash recursion; terminal Inventory Confirmation expiry; binding rejection across Attempts/constituents; unknown predecessor blocking replacement; preserved Accepted Bundle + exact Proof Set history.

The business exception in #930 is resolved. No claim of full runtime/cross-owner readiness is made while the named implementation/upstream documentation handoffs remain unresolved.

<!-- tax-domain-isolation:start -->
## TAX domain isolation — Bundle-owned representation decisions

#330 owns the representation/canonicalization of the cross-owner Order Acceptance Decision Bundle. These are **not TAX-domain questions**.

TAX supplies an exact typed Tax Decision/Tax Result plus the Tax-owned evidence/bindings required by #936–#944. #330 decides how that already-authoritative TAX meaning is embedded in the Bundle and how the whole cross-owner object is versioned/canonicalized/hashed.

Implementation must keep these identities distinct:

- TAX Decision/Result identity and TAX evidence identity;
- #330 Order Acceptance Decision Bundle hash/version;
- Order Commitment Attempt identity;
- Attempt-bound Proof Set identities;
- Purchasing Approval's existing `approval-decision-bundle.v1` hash/version.

Current `main` already uses `decisionBundleHash` / `approval-decision-bundle.v1` inside Purchasing Approval for an Approval-owned decision snapshot. That value is **not** the future #330 Order Acceptance Decision Bundle hash and must not be silently reinterpreted as one. Any rename/migration/dual-field compatibility work belongs to the downstream Approval/Order implementation handoff.

Likewise, #330 canonical serialization, ordering, versioning and hash mechanics are Bundle-owner implementation decisions. They must preserve TAX values exactly but do not belong to TAX.
<!-- tax-domain-isolation:end -->


<!-- payment-term-335-upstream-link:start -->
## Upstream Payment Term Catalog — #335 / roadmap step 15

#335 `B15_PAYMENT_TERM_CATALOG` is the upstream owner for reusable Payment Term identity, contractual semantics, semantic/revision meaning, lifecycle, historical addressability and owner-issued deterministic due-date semantics/evaluation.

This issue is a **downstream consumer** of that owner contract. When this issue's own roadmap step is activated, it must consume the canonical #335 public contract and preserve the exact Payment Term definition/revision relevant to its purchase representation or revalidation. It must not copy, reinterpret or become a second owner of Payment Term semantics.

The existence of this cross-link does **not** authorize work on this issue. Its current `status:park` remains authoritative. Do not implement this issue, add provisional runtime dependencies to #335, or require #335 to fabricate this downstream runtime as an acceptance prerequisite.
<!-- payment-term-335-upstream-link:end -->

<!-- promotion-1160-crosslink:start -->
## C18 Promotion cross-link

Promotion planning root: #1160; identity/revision #1165; allocation #1169; proof contract #1171.

Promotion monetary effect je v Accepted candidate reprezentován přes authoritative Pricing result/contribution pouze jednou. Bundle nesmí přidat druhou peněžní kopii Promotion. Současně musí později zachovat tolik exact Promotion identity/revision/evidence, kolik final C18 contract vyžaduje pro reprodukovatelnost a customer-terms compatibility.

Tento PARK issue nesmí předem rozhodnout, že usage proof patří do Bundle hash nebo mimo něj; to se uzavře podle C18 semantics a #329 boundary.
<!-- promotion-1160-crosslink:end -->
