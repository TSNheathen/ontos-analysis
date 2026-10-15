<!-- execution-status-park:start -->
## Execution status — PARK

**Why parked:** Order Commitment Gate is a known Launch capability, but Roadmap #253 places it in P2 roadmap step 34, after Purchasing Approval and the required commercial/availability/payment owner contracts. The detailed contract is preserved for downstream handoff but is not implementation authorization.

**Resume with:** Current #253 roadmap — step 34, Order Commitment Gate + Order Acceptance Decision Bundle + Reconciliation (#329 / #330 / #331).

**Existing upstream contract:** Checkout supplies the exact final submitted purchase candidate; Purchasing Approval supplies its accepted proposal/request/revalidation semantics where applicable; Catalog, #333 policy, Pricing, TAX, Assortment, Availability/Inventory, Payment, identity and Permission owners retain authority over their own decisions, evidence, guarantees and validity. #329 later coordinates those public contracts without becoming their owner.

**When resumed:** implement the durable Order Commitment Attempt, exact Proof Set coordination, at-most-one Order commit boundary, Current proof/Permission use at owner-defined times, failure/unknown-outcome handling and the public handoff to Order plus #331 reconciliation.

**Do not now:**
- implement Gate runtime, persistence, workers, orchestration or cross-owner calls;
- add runtime dependencies or provisional APIs to upstream owners solely for this parked capability;
- create a shared business transaction/generic distributed coordinator or duplicate owner facts;
- fabricate #330 Bundle hashes/Attempts early, backdate owner validity checks to TAX time, or reinterpret upstream accepted contracts;
- implement Order/Fulfillment/Payment/Inventory/TAX ownership inside this tree.

**Activation:** only after explicit product-owner/HITL activation of current #253 roadmap step 34 and execution-status label change from `status:park`.
<!-- execution-status-park:end -->

# Order Commitment Gate

<!-- tax-907-downstream-boundary:start -->
## Boundary vůči TAX #907

#907 je upstream TAX owner implementace. Tento issue a větev Order Commitment je **downstream** a **není součástí implementačního scope ani readiness gate stromu #907**.

- Owner-local implementace TAX musí být proveditelná bez implementace tohoto issue a bez dummy/provisional downstream API.
- Tento issue později spotřebuje canonical public TAX contracts a owner-issued Tax meanings; neurčuje ani nepřepisuje TAX ownership, Tax Decision/Tax Result, Tax Rounding, Tax-Relevant Time ani Accepted Tax Terms.
- Neexistující nebo nedokončený runtime tohoto issue znamená **pending downstream integration**, nikoli nehotovou implementaci TAX.
- Pokud downstream implementace později odhalí skutečný defect ve veřejném TAX contractu, musí být popsán jako konkrétní contract defect. Samotná absence downstream kódu není důvod znovu otevírat již přijatou TAX business semantics.
- Execution status tohoto issue neovlivňuje execution readiness owner-local práce ve stromu #907.

<!-- tax-907-downstream-boundary:end -->

## Planning disposition and authority

Launch final consistency boundary before an Order becomes the durable Accepted purchase. This is a **downstream planning specification**, not authority over explicit PO decisions, canonical owner contracts or accepted ADRs. #330 defines Bundle representation; #331 defines recovery. TAX follows ADR-0027/#942–#944; Inventory follows its accepted single-Reservation/Commitment Protection contract; Assortment and Pricing retain their own guarantees.

Execution labels and parked peer integrations are unchanged. Closed issues are read-only. #930's previously open wrong-at-T frozen-Tax disposition is now resolved by PO decision A; implementation readiness still depends on the explicit code/documentation handoffs below.

## Canonical purpose

Accept one exact customer-confirmed purchase, with valid Purchasing Approval where required, and commit at most one Order for its commitment identity. Required Permissions, policy, Catalog evidence, commercial meanings, reservation/Payment/other owner proofs and approval must cover that exact purchase under their own contracts.

Order owns commit. The Gate coordinates public owner contracts; it never reads private foreign tables, shares module business transactions or becomes owner of identity, Catalog, Price, Tax, stock, Payment, Permission or approval.

## Identity sequence and pre-Bundle boundary

```text
trusted final submission / authorized governed replacement candidate
  -> durable candidate identity + exact frozen intent + Order Commitment Time T
  -> final TAX and customer/proposal compatibility
  -> #330 immutable pre-attempt Bundle
  -> Order Commitment Attempt
  -> Order Commitment Proof Set
  -> Gate
  -> Order / non-commit outcome
```

Commerce retains a submission/candidate recovery anchor before final TAX/Bundle work; it is not an early Order Commitment Attempt and requires no fabricated Bundle hash. #331 supplies the failure/recovery contract. The actual Attempt exists only after a final Bundle and binds permanently to its exact hash/schema version.

Attempt-bound Approval Revalidation, Assortment/Pricing Confirmations, Inventory Reservation Confirmation/Commitment Protection and Payment Authorization stay outside the Bundle hash. Proof renewal never recursively changes the Bundle that created the Attempt. Changed included business content/evidence requires a new Bundle and governed replacement, not rebinding the same Attempt.

## Customer terms and approved/direct paths

Before Bundle finalization, Checkout verifies that final authoritative customer terms match the exact terms submitted. Price/Tax/payable changes produce a visible notification and revised terms; the changed purchase cannot be committed under the old click. Both increases and decreases preserve #795's reconfirmation rule. Renewed submission receives a new T/final TAX. Administrative expectations about when prices are edited are not correctness guarantees.

**Direct path:** permitted Retail Customer/Guest or exact Counterparty Buyer; approval not applicable, Within Limit, or explicit Unlimited Purchase Limit Policy; no other Current approval policy requires approval. Missing configuration is not Unlimited. This path still requires customer-terms validation.

**Approved path:** exact approved proposal/request and completed route/Decisions. #323 phase 1 checks compatibility before Bundle, consuming #943 Tax materiality evidence without a final hash/Attempt and without binding/consumption. Material difference requires new proposal/reapproval and then a new final submission/T. Phase 2 runs after Attempt creation and issues the real exact-bound `APPROVAL_VALID` proof in the Proof Set. Preflight compatibility does not replace it.

## Time semantics — do not backdate other owners

`Order Commitment Time T` is the trusted fixed business instant for the submitted candidate and its final TAX. If commit succeeds it is retained as the business acceptance time. It is not the browser clock, database completion timestamp, statutory DUZP by definition or a universal time argument for every later owner validation.

Current Permissions/profile/request lifecycle, proof issuance, expiry, Payment and Inventory protection must be checked at the **actual trusted operation/use boundary required by their owners**. Retain those real times separately. For a simple expiring proof, the relevant condition is `issued_at <= actual_proof_use_time < expires_at`, not a comparison with historical T. Preserve stronger owner guarantees/fences where required through actual Order commit.

Example: T=10:00:00; a proof issued at 10:00:02 may be valid when used at 10:00:03. It is not rejected because T precedes issuance. Conversely, a later retry cannot revive an expired proof by using T as its clock. Tax remains fixed for T in both cases.

### Required upstream documentation alignment

`docs/contexts/commerce/CONTEXT.md` currently says every commitment-time decision uses the same instant. Narrow that wording to the frozen purchase/Tax business instant and explicitly preserve owner-specific actual operation/proof-use times. Preserve separate actual Order recording time. Align the TAX glossary/ADR explanation only as needed; do not change ADR-0027's frozen TAX/no-TTL decision, Inventory cardinality/protection or Assortment/Pricing validity.

This is an explicit documentation handoff, not a claim that main was changed by editing this issue. The implementation must reconcile that overbroad sentence with owner contracts before use; do not silently implement backdated checks.

## Required exact evidence

- Trusted Tenant, Selling Legal Entity, Channel, Storefront, Commerce Market, Purchasing Subject, Principal/Guest and actual operation time.
- Current purchasing-eligible Counterparty role where needed, Active concrete profile, profile/Auth bindings and exact Permissions.
- Source Cart/revision where applicable, stable submission/commitment idempotency identities and exact Bundle hash/version.
- Exact Purchase Demand Occurrences and #479 Catalog Selections/Quantity/Unit: Variant, optional independent Package Option/pinned contents, complete configuration value, pinned Set composition; material direct/indirect revisions and #333 quantity resolution.
- Exact pre-Tax Pricing, discounts/fees, separate Shipping/Delivery, currency, Price Group resolution, Purchase Value and owner-issued payable composition.
- The final Tax Decision/Result already in Bundle for T, with exact unit/source bindings. Verifying that binding does not call live TAX again.
- For a Set, the complete Assortment Purchase Constituent identities, each constituent's actually established independent evidence, composed result and exact caller-selected Candidate where Confirmation is requested.
- Payment Term from #286/#335, Invoice Recipient #342 and Delivery Destination #343.
- Current limits/independent approval triggers and purpose-specific FX #344 where applicable.
- Exact approved proposal/request/route/Decisions and final attempt-bound revalidation when needed.
- Availability and Inventory's one exact Reservation, required Reservation Confirmation and Commitment Protection under its owner contract.
- Payment Authorization or authoritative proof that the Payment Term does not require it before commit; other owner proofs required for this purchase.

No missing owner fact is fabricated from cache, amount equality, SKU/name, event silence or direct-row timestamps. Historical Tax binding is not a universal exemption from non-TAX gates.

## Gate sequence

1. Resolve trusted context and the durable submission/candidate record. Recover any previous result/Bundle/Attempt before capturing new time or issuing competing work. Changed intent under the same identity is a conflict.
2. Require completed customer-terms compatibility and, if needed, pre-Bundle proposal compatibility. If terms changed, return the notification/reconfirmation path rather than entering a final Attempt for unconfirmed terms.
3. Resolve/create one durable Attempt permanently bound to the already finalized #330 Bundle. Unknown previous commit must be reconciled first.
4. Recheck required identity, role, profile, lifecycle and exact Permission at actual use time.
5. Establish the non-TAX owner decisions/proofs required by their actual contracts and compare their exact bindings with the Bundle. Changed included meaning/evidence uses the replacement path; do not silently normalize, substitute selection or reprice. Final TAX is not rerun.
6. Re-run required limits/independent approval triggers. Under #323 phase 2, establish final approval validity and an exclusive durable request/proposal-to-Attempt binding. Record the proof outside Bundle hash. Competing/unknown binding blocks reuse.
7. Acquire/verify the required attempt-bound owner proofs with stable owner-scoped idempotency identities. Inventory uses the Attempt's one Reservation. Pricing/Assortment/Payment remain separate; a Set proof cannot cover missing constituent proofs.
8. Establish owner-verifiable validity through the actual commitment boundary. Preserve each owner's precise issuance/expiry/revocation/renewal/protection semantics, not a generic timestamp or change-stream check. Include material races during preparation. Insufficient coverage produces typed stale/indeterminate/refusal, not a fabricated cross-owner atomic snapshot.
9. Commit exactly one Order, immutable Accepted Snapshot and authoritative Attempt commit marker atomically inside the **Order owner's** transaction. Enforce unique approval consumption reference there, not only in an eventually consistent consumed projection.
10. Publish owner-linked events/outbox work for Payment, Fulfillment, Billing, communication, approval consumption and other post-commit work. They do not extend the Order transaction.
11. Resolve uncertain/partial outcomes through #331 before fresh effects, successor bindings or claims of rollback.

## Launch TAX specialization

#944 finalizes TAX once for the exact frozen candidate/T with complete material evidence under #942. Its successful result is durably recoverable even before Bundle persistence. No successful final result means no commit-ready Bundle with guessed Tax.

Same submission/Bundle retry reuses that result. Ordinary later Current rule/source changes do not trigger Tax recomputation, conditional source revalidation, Tax proof issuance/expiry/renewal or new Bundle by themselves. This exemption applies only to frozen TAX, not other owners' gates.

A different exact replacement candidate receives its own new T and final TAX; it cannot substitute different Pricing/Catalog/Shipping evidence into the old Tax binding. Changed customer terms require notification/reconfirmation; changed approved meaning requires reapproval. Unknown predecessor prevents competing replacement.

If a finalized Tax result is authoritatively confirmed materially wrong for its own T before any Order is proven committed, apply #930: reconcile unknown commit first; on proven non-commit close the candidate/Attempt against late commit, preserve evidence, reconcile provisional effects, notify corrected terms and require a new submission/T/final TAX (and reapproval when required). The old Bundle is never patched. This explicit exception is not a universal Tax fence or continuous source monitor.

## Set Assortment composition and Candidate selection

For a Set, preserve the top-level Set selection plus every required exact non-set component from the pinned composition. Each constituent resolves its own Closed Boundary and ordinary Candidate sets under the same trusted purchasing context. They are never flattened, merged or assigned cross-selection technical precedence.

`any INELIGIBLE -> Set INELIGIBLE; otherwise any required INDETERMINATE -> Set INDETERMINATE; all required ELIGIBLE -> Set ELIGIBLE`.

Authoritative denial may short-circuit without invented sibling outcomes, but complete required identities remain pinned. Positive commitment requires coverage for every required constituent. Set ALLOW cannot bypass a disallowed component; eligible components cannot override a disallowed Set.

When Confirmation is needed, trusted orchestration explicitly selects one exact Binding + immutable Rule Revision from **that constituent's** final-revalidated maximal ALLOW set and submits it with the same constituent, Attempt and Bundle context. Assortment validates that exact selection against the same Current positive decision. It may not silently substitute another Candidate.

Several same-effect maximal ALLOW Candidates do not create a technical winner: the choice names the guaranteed Candidate only. Preserve the complete participating/maximal set. Repeat selection/coverage independently for each required constituent.

## Assortment bounded guarantee

#699's exact constituent + Candidate + Attempt + Bundle Confirmation has a maximum 30-second half-open validity interval, tested at actual proof use, not T.

After correct issuance, ordinary Boundary Create/End/Replace, Binding lifecycle, group membership, Catalog classification/ancestry or other ordinary Candidate-set changes do not revoke an unexpired exact-bound Confirmation. They affect fresh evaluations. Covered Candidate must be Current/maximal ALLOW at issuance, not throughout the window.

Binding mismatch across Attempt, Bundle, Candidate, constituent or material context is outside scope, not revocation. Events neither revoke nor extend Confirmation.

At expiry the proof is unusable; do not extend it in place. Renewal is a new immutable Confirmation following a new complete Current `PURCHASE=ELIGIBLE` evaluation with required fact/set evidence, the same requested maximal ALLOW Candidate and compatible exact Bundle meaning. Renewal is per constituent. Changed included evidence uses #331 replacement, not same-Attempt renewal. Overlapping valid proofs are not technical winners; accepted history records the exact instance used. No valid Assortment proof overrides another failing mandatory gate.

## Inventory, Pricing and Payment guardrails

Inventory's accepted owner contract remains authoritative: one configured backend/one Reservation for the Attempt, one Reservation Confirmation, no renewal/successor Confirmation after pre-Protection expiry or definitive revocation, and its actual Commitment Protection/recovery boundary. Assortment's renewal model is not copied into Inventory. Do not reserve a Set whole and components twice.

Pricing retains pre-Tax Quotation/Confirmation semantics, quoted-term protection and its own validity. Tax-only changes do not redefine a Pricing guarantee. Payment retains exact amount/currency/Attempt binding and authorization/capture/refund ownership. No owner promise is recreated from a local timestamp or another owner's success.

## Changed evidence, replacement and recovery invariants

Material changes to subject/Buyer/scope, selection/configuration/packaging/Set composition, Quantity/Unit, commercial terms/Tax/currency/FX, Payment Term, addresses, Purchase Value or policy require a new Bundle and required customer/approval steps.

Owner-proven evidence-only changes may preserve approved/customer business meaning, but require a distinct representation when included evidence changes. Before a replacement Attempt: prove old non-commit, close it against late commit, safely reconcile effects/binding and preserve exact predecessor lineage. No rebinding while outcome is unknown; proven commit returns the original Order. The replacement candidate has its own durable identity/T/final TAX under #330/#331; it is not a retry of the old Bundle.

Owner-permitted proof renewal for an unchanged Attempt/Bundle/constituent is not replacement. No union of proofs from different Attempts or constituents. No replacement payload under the old idempotency key. Unknown provider/database outcome is neither rejection nor success. Definite pre-commit compensation is owner-specific and idempotent; unresolved compensation is visible debt.

After proven Order commit, never erase it or compensate as if it did not exist. Current changes cannot rewrite selections, quantities, commercial values, accepted Tax, proof references or pinned documents. Ordinary returns use the original authoritative accepted purchase document/record under #947/#948 — including an accepted B2C Order Snapshot when that is the final authoritative purchase record, or the relevant accepted Billing Document when one exists — never live purchase recomputation.

## Typed outcomes and safe evidence

Preserve explicit committed/already-committed, approval-required/invalid, permission/profile/policy denial, customer-terms-changed/reconfirmation-required, owner rejection/stale/unavailable/indeterminate, commitment identity conflict and reconciliation-required meanings. Provider errors are not guessed business outcomes. `ORDER_COMMITTED` and `ORDER_ALREADY_COMMITTED` require authoritative Order proof; `APPROVAL_REQUIRED` and `APPROVAL_STALE_OR_INVALID` do not silently proceed. The concrete public contract must retain distinct actionable outcomes rather than generic ERROR or successful zero.

Every effect and Actor has safe exact correlation/audit evidence. Do not retain credentials, Payment instruments, tokens, recovery/invitation secrets or unrestricted provider payloads.

## Acceptance and implementation handoff

Required tests include:

- crash before final TAX, after durable TAX and before Bundle/Attempt; same submission recovers original T/result;
- changed customer terms notify and block old-confirmation commit, including B2C/Guest and both price directions;
- approval preflight has no Bundle/Attempt cycle; final proof cannot be forged from preflight;
- actual proof issuance/use/expiry distinct from T; revoked Current Buyer Permission is not backdated;
- no TAX recomputation on same-Bundle retry or ordinary later rule change;
- same-Attempt proof renewal only where owner allows; terminal Inventory Confirmation expiry is not renewed;
- Set constituent positive/negative/indeterminate composition, complete positive coverage, no sibling proof reuse, no merged Candidate sets;
- Assortment ordinary changes preserve unexpired guarantees; expiry rejects; renewal requires a new complete evaluation; Bundle-changing evidence takes replacement path;
- concurrent exact retries, different content under one key, unknown predecessor blocking replacement, late old work after closure, single approval consumption despite projection lag;
- lost commit response, failed compensation and post-commit outbox/owner debt with immutable history.

Implementation must name concrete public owner contracts establishing actual boundary validity and demonstrate their race tests. Merely saying 'revalidate before commit' is insufficient. Main documentation alignment remains an explicit implementation prerequisite for claiming the full cross-owner handoff ready. #930's business disposition is now selected; no Closed issue or PARK integration is activated by this planning update.

<!-- tax-domain-isolation:start -->
## TAX domain isolation — downstream implementation ownership

TAX business/domain decisions are owned by #907 and its TAX leaves. This Order Commitment planning issue **must not turn downstream orchestration choices back into TAX questions**.

For TAX, the commitment-side contract is already fixed:

- Commerce supplies one exact frozen purchase candidate and its one trusted Order Commitment Time T;
- TAX performs one complete authoritative finalization for that exact purchase/T and returns its Tax Decision/Tax Result/evidence under #942–#944;
- same finalized submission/Bundle does not trigger live TAX recomputation, Tax TTL, Tax Confirmation, renewal or a Tax-specific commitment fence;
- a known-wrong-at-T finalized result follows #930's selected stop/close-and-resubmit exception after commit-state reconciliation;
- other owners retain their own actual-time validity and proof contracts.

The following are **downstream Commerce/Order/Approval implementation choices**, not TAX-domain decisions:

- durable pre-Bundle submission/candidate recovery identity;
- representation of customer-confirmed terms and notification/reconfirmation flow;
- Purchase Payable Amount composition implementation;
- pre-Bundle Purchasing Approval compatibility orchestration versus final Attempt-bound Approval proof;
- Order Commitment Attempt/Proof Set sequencing;
- concrete public outcome/API shape of the final Gate.

When these are implemented, they must consume the TAX contract as specified rather than requesting TAX to own their identity, lifecycle, customer consent or recovery state.
<!-- tax-domain-isolation:end -->


<!-- payment-term-335-upstream-link:start -->
## Upstream Payment Term Catalog — #335 / roadmap step 15

#335 `B15_PAYMENT_TERM_CATALOG` is the upstream owner for reusable Payment Term identity, contractual semantics, semantic/revision meaning, lifecycle, historical addressability and owner-issued deterministic due-date semantics/evaluation.

This issue is a **downstream consumer** of that owner contract. When this issue's own roadmap step is activated, it must consume the canonical #335 public contract and preserve the exact Payment Term definition/revision relevant to its purchase representation or revalidation. It must not copy, reinterpret or become a second owner of Payment Term semantics.

The existence of this cross-link does **not** authorize work on this issue. Its current `status:park` remains authoritative. Do not implement this issue, add provisional runtime dependencies to #335, or require #335 to fabricate this downstream runtime as an acceptance prerequisite.
<!-- payment-term-335-upstream-link:end -->

<!-- promotion-1160-crosslink:start -->
## C18 Promotion cross-link

Promotion planning root: #1160; usage/concurrency contract #1168; owner proof contract #1171; acceptance/handoff #1174.

Až bude tento commitment strom aktivován, musí pro aktivované usage-limited Promotion scénáře koordinovat exact owner evidence/consume semantics bez dvojího použití nebo tichého přepočtu. C18 určuje Promotion business význam; #329 pouze koordinuje veřejné owner contracts spolu s ostatními gates.

Tento cross-link **neaktivuje** #329 ani C18 downstream orchestration. Placement Promotion evidence mezi pre-Bundle meaning a attempt-bound Proof Set se nesmí odhadnout před final C18 contractem.
<!-- promotion-1160-crosslink:end -->
