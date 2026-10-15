<!-- execution-status-park:start -->
## Execution status — PARK

**Why parked:** Approval Revalidation is the Approval-to-commitment handoff. It depends on the parked Purchasing Approval capability and its final attempt-bound phase also requires the later #329 Order Commitment Gate, so it must not be implemented as an isolated shortcut.

**Resume with:** Current #253 roadmap — step 32 activates Purchasing Approval integration; the real attempt-bound phase additionally waits for step 34 Order Commitment Gate + Bundle + Reconciliation (#329/#330/#331).

**Existing upstream contract:** #318 owns the immutable approved proposal, #319 the Approval Request lifecycle, #479 the Catalog evidence contract, and TAX keeps its accepted final/materiality semantics. #330 defines the future pre-attempt Bundle representation and #329 defines the future Attempt/Proof Set boundary; neither may be fabricated early.

**When resumed:** implement the Approval-owned compatibility/revalidation contract against the exact approved proposal and final purchase. Keep pre-Bundle compatibility distinct from the real attempt-bound `APPROVAL_VALID` proof, preserve single-use/concurrency rules and bind the final proof only to the real #329 Attempt + #330 Bundle.

**Do not now:**
- implement revalidation APIs, persistence, exclusive binding or consumption;
- fabricate a provisional Bundle hash, synthetic Attempt or dummy #329 API to make phase 2 callable;
- recompute or reinterpret TAX, Catalog, Pricing, Availability, Payment or other owner facts;
- let pre-Bundle compatibility authorize Order commit or bypass Current Permission/request checks.

**Activation:** only after explicit product-owner/HITL activation of the relevant #317/#329 handoff and execution-status label change.
<!-- execution-status-park:end -->

Parent: #317 `P2_PURCHASING_APPROVAL`

# Approval Revalidation

<!-- tax-907-downstream-boundary:start -->
## Boundary vůči TAX #907

#907 je upstream TAX owner implementace. Tento issue a větev Purchasing Approval je **downstream** a **není součástí implementačního scope ani readiness gate stromu #907**.

- Owner-local implementace TAX musí být proveditelná bez implementace tohoto issue a bez dummy/provisional downstream API.
- Tento issue později spotřebuje canonical public TAX contracts a owner-issued Tax meanings; neurčuje ani nepřepisuje TAX ownership, Tax Decision/Tax Result, Tax Rounding, Tax-Relevant Time ani Accepted Tax Terms.
- Neexistující nebo nedokončený runtime tohoto issue znamená **pending downstream integration**, nikoli nehotovou implementaci TAX.
- Pokud downstream implementace později odhalí skutečný defect ve veřejném TAX contractu, musí být popsán jako konkrétní contract defect. Samotná absence downstream kódu není důvod znovu otevírat již přijatou TAX business semantics.
- Execution status tohoto issue neovlivňuje execution readiness owner-local práce ve stromu #907.

<!-- tax-907-downstream-boundary:end -->

## Purpose and authority

Prove that a Current approved Purchase Approval Request can support the exact Purchase Proposal Revision and final purchase presented to #329. Approval consumes owner-issued decisions and does not become their System of Record or edit the proposal to make it pass.

#318 owns the immutable proposal; #330 owns the final Bundle; #479 owns the Catalog evidence contract; #943/#944 define final TAX materiality and determination. #329–#331 are downstream planning contracts, not authority to override these owner semantics. This issue remains planning; no execution-status or PARK activation is implied.

## Two distinct phases under the same Approval owner

### 1. Pre-Bundle compatibility

Before final Bundle creation, evaluate whether the exact approved proposal can support the exact frozen submission candidate and its already finalized owner meanings, including final TAX for that submission's Order Commitment Time.

Inputs identify the approved request/proposal/hash, exact candidate/submission and old/new owner-issued meaning/materiality evidence. **A final Bundle hash, Order Commitment Attempt and attempt-bound commitment correlation are not prerequisites.**

This check:

- determines preserved approved meaning, material change requiring new proposal/reapproval, or an explicit invalid/indeterminate condition;
- preserves exact candidate/proposal/evidence binding;
- does not issue an attempt-bound `APPROVAL_VALID` proof;
- does not reserve, exclusively bind or consume approval;
- does not guarantee that Current Permission, request lifecycle or other acceptance conditions will still hold later.

### 2. Attempt-bound Approval Revalidation

Only after #330 Bundle and the #329 Attempt exist, issue the real final revalidation proof for the exact Bundle hash/version + Attempt/commitment correlation. Recheck Current request/profile/Permission/policy conditions at the actual trusted use time and establish exclusive binding under the commitment owner.

The proof belongs to the Order Commitment Proof Set, never the pre-attempt Bundle hash. Pre-Bundle compatibility alone cannot authorize commit or bypass single-use/expiry/concurrency checks. Checking that the final Bundle contains the assessed Tax result and exact materiality evidence does not recompute TAX from Current rules.

No provisional/dummy Bundle hash or synthetic Attempt may be fabricated to run phase 1 through phase 2's API.

## Preconditions

The request is APPROVED, not consumed, cancelled, expired or superseded, and references the exact approved proposal. Purchasing Subject, Buyer, Counterparty, Selling Legal Entity, Storefront and Customer Configuration match approved scope. Required levels were completed under recorded hierarchy/route versions. No other Order consumed the approval; no competing unresolved commitment has an active binding to it.

Material inputs satisfy their owning contracts for the specific phase. Final Launch TAX is frozen under #944; it is not subject to a later Current-Tax refresh. Other required Current permissions/lifecycle/owner proofs remain mandatory at their actual validation boundary.

## Material change

A material change requires a new proposal, Current Purchase Limit Evaluation/other approval trigger, hierarchy/route resolution and approval. At minimum:

- Purchasing Subject, Counterparty, Selling Legal Entity, Buyer or Storefront scope;
- exact Catalog Selection: Product/Variant, independently selected Package Option, material package contents or Set composition, Product Configuration target/values/meaning/admissibility;
- Quantity, Unit, material normalization or Commerce Quantity Resolution and rule/assignment basis;
- proposed prices, discounts, fees, delivery charges, Tax, totals or currency;
- material Pricing inputs or Customer Price Group Resolution;
- Payment Term, Invoice Recipient or Delivery Destination;
- Purchase Value, Effective Purchase Limit Policy, comparable-value/FX evidence or limit result;
- applicable Customer Commerce Policy/approval policy and other owner-declared material fields.

Inherited attributes, Product Type, Unit or component changes can matter without a direct Variant edit. Only Catalog can establish its relevant evidence. SKU/name/direct timestamp equality is insufficient. Unavailable required owner evidence is indeterminate, not equivalent.

## Non-material change and evidence hashes

1. Only the owning contract can classify a source change as non-material for this candidate and attest preserved meaning/admissibility. Display-only changes are not automatically material, but an explicit consuming rule can make them relevant.
2. Preserve original approved proposal and Decisions. Record separate compatibility/revalidation evidence relating them to exact candidate/source evidence; do not mutate approved values or hash.
3. Changed included source evidence produces an honestly distinct #330 representation/hash. It need not trigger human reapproval when every relevant owner proves non-material equivalence and other conditions hold.
4. Replacement is not free reuse across Attempts. Before binding replacement evidence, #329/#331 must prove the previous Attempt definitively uncommitted, close it against late commit, and reconcile/retire provisional effects and binding sufficiently to prevent competing effects.
5. Retain predecessor/binding history. A fresh governed binding names the exact new Bundle and Attempt. An active/unknown old commit, unresolved consumption or materially changed intent prohibits this route. Proven commit returns the same Order.
6. Renewal of a legitimate same-Attempt owner proof is not Bundle replacement. Changing Bundle content is never disguised as proof renewal.

## Current Permission, time and lifecycle

Check Current Buyer Permission and Active purchasing profile where final Buyer-dependent acceptance requires them. Historical Approver Permission need not remain Current merely to consume a completed valid approval unless an explicit security/business rule requires it; revocation never rewrites the recorded Decision.

Request/profile/policy expiry, cancellation, supersession or explicit Current operational denial prevents consumption. A retention-only Legal Hold is not an invented purchasing denial; operational holds need their own declared effect. Session/context selection does not substitute for Permission and subject validation.

Use actual trusted operation/check time for these Current/lifecycle conditions. The submission's fixed Order Commitment Time is a Tax/business instant, not permission to backdate approval validity, proof issuance or expiry. Preserve both time meanings in safe evidence.

## Final TAX and customer confirmation

An approved proposal may contain prospective Tax values. At final submission, TAX produces the authoritative final Tax meaning for the exact candidate and its T. #943 compares it with the approved prospective meaning during phase 1.

A material difference prevents that candidate becoming a final Bundle under the old approval. A new human/proposal cycle is followed by a **new final submission, new T and new final TAX**; the old pre-reapproval T is not resumed. Owner-attested non-material evidence may preserve approval under the above rules.

After final TAX finalization, phase 2 verifies exact Bundle/evidence linkage without refreshing TAX for that same submission/Bundle. Ordinary later Tax rule/source changes do not invalidate the frozen Tax meaning. If TAX governance authoritatively confirms the frozen meaning was already wrong for its own T and no Order is proven committed, #930 requires reconciliation, closure of the predecessor and corrected resubmission; a material corrected meaning uses the normal reapproval path before the new final submission.

Customer confirmation is independent of Purchasing Approval. #944/#330 require a visible change notification and renewed submission for changed proposed price/Tax/payable terms, including B2C/Guest/Within Limit paths. An approver's old decision or a notification delivered after commit does not authorize silently changed customer terms.

## Availability, Inventory and Payment

Run required final Availability, Inventory Reservation/Commitment Protection, Payment and other owner checks according to their actual contracts. A changed Availability outcome can refuse commitment without rewriting the approved proposal. Resolving it by changing selection, Quantity, price, delivery charge, Payment Term, destination or other material terms needs new proposal/reapproval.

Expired/unverifiable proofs are not Current. Earlier Catalog reads or delayed events do not prove validity through commit. #329 owns coordination, not those source facts. Do not generalize Assortment/Pricing renewal into Inventory: Launch Reservation Confirmation is non-renewable under its owner contract.

## Single-use, binding and retry

1. One approved request/revision supports at most one committed Order. Order-owned durable commitment references enforce this even while consumed-status projection is delayed.
2. Final binding names exact request/proposal/Attempt/Bundle. Concurrent or unknown old binding cannot be bypassed with a new idempotency key.
3. Exact bound-Attempt retry retains identity and representation. Resolve unknown outcomes before fresh effects. Current non-TAX requirements still apply before a new commit.
4. Proven commit returns the same authorized Order and reconciles consumption, never another Order.
5. Different material candidate cannot reuse approval. Evidence-only replacement uses the explicit non-material and closed-uncommitted predecessor procedure.
6. Definite pre-commit failure does not erase approval. Reuse remains conditional on request/proposal validity and proper same-Attempt retry or governed replacement; no owner proof is renewed contrary to its contract.
7. Phase 1 compatibility can be repeated/recovered without consuming approval; it is not a competing reservation or commitment identity.

## Typed outcomes and evidence

Retain final `APPROVAL_VALID`, `ALREADY_CONSUMED` with authorized Order reference, `REQUEST_NOT_APPROVED`, `REQUEST_EXPIRED_OR_CANCELLED`, `REQUEST_SUPERSEDED`, `PROPOSAL_REVISION_MISMATCH`, `MATERIAL_INPUT_CHANGED`, `BUYER_PERMISSION_DENIED`, `PROFILE_NOT_ACTIVE`, `POLICY_OR_ROUTE_NO_LONGER_VALID`, `OWNER_CONFIRMATION_EXPIRED`, `COMMITMENT_CONFLICT`, `CURRENT_STATE_INDETERMINATE` and typed retryable failures.

Phase 1 distinguishes compatible candidate, material-change/reapproval-required and explicit invalid/indeterminate results. Do not encode phase 1 as a fabricated final `APPROVAL_VALID`.

Evidence retains request/proposal, phase, exact candidate binding; in phase 2, exact Bundle/hash version and Attempt; hierarchy/route/Decisions; source/materiality/equivalence evidence; actual trusted check time and safe lineage. No secrets or credentials. No non-valid result is promoted to success.

## Implementation handoff — existing main contract

`app/verticals/commerce-customer-context/shared/domain/purchasing-approval.ts` currently exposes `RevalidatePurchaseApprovalInputSchema` requiring `decisionBundleHash`, `decisionBundleVersion` and `commitmentCorrelationId`. Retain that exact final-binding seam; add or refactor a separately typed pre-Bundle compatibility operation inside the same Approval owner rather than supplying dummy values or weakening final requirements.

Preserve `expectedProposalHash` as the approved-proposal binding, not a substitute for final Bundle hash. Preserve the Order-owned consume/reconciliation seam requiring exact proposal/Bundle/commitment and proven Order reference. This is required implementation work, not a claim that the runtime already supports both phases. Closed owner issues remain read-only.

## Acceptance

- Pre-Bundle comparison works without Bundle hash/Attempt and cannot bind/consume approval.
- Final proof requires a real exact Bundle/Attempt and stays outside Bundle hash.
- Changed Variant/package/Quantity/component or material Tax is rejected despite equal display/total.
- Non-material evidence updates preserve approval only with owner proof and honest distinct hash.
- Human reapproval causes fresh submission/T, not resumption of an old one.
- Current buyer revocation, lifecycle expiry and required owner outage fail at actual use time, not historical T.
- Same-Bundle retry does not trigger fresh TAX.
- Two concurrent Attempts cannot consume one approval; unknown predecessor blocks rebinding; proven commit returns the same Order despite projection lag.
- Customer notification/confirmation is not bypassed by absence or presence of B2B Approval.

## Out of scope

Owner fact recalculation, editing historical Decisions/routes/proposal or Cart to pass validation, guaranteeing an Order, rewriting Accepted history, another approval owner, a second authorization system or a distributed transaction framework.

<!-- payment-term-335-upstream-link:start -->
## Upstream Payment Term Catalog — #335 / roadmap step 15

#335 `B15_PAYMENT_TERM_CATALOG` is the upstream owner for reusable Payment Term identity, contractual semantics, semantic/revision meaning, lifecycle, historical addressability and owner-issued deterministic due-date semantics/evaluation.

This issue is a **downstream consumer** of that owner contract. When this issue's own roadmap step is activated, it must consume the canonical #335 public contract and preserve the exact Payment Term definition/revision relevant to its purchase representation or revalidation. It must not copy, reinterpret or become a second owner of Payment Term semantics.

The existence of this cross-link does **not** authorize work on this issue. Its current `status:park` remains authoritative. Do not implement this issue, add provisional runtime dependencies to #335, or require #335 to fabricate this downstream runtime as an acceptance prerequisite.
<!-- payment-term-335-upstream-link:end -->