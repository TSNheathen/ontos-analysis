<!-- execution-status-park:start -->
## Execution status — PARK

**Why parked:** Order Commitment Reconciliation is the recovery path for the parked #329 commitment boundary and is intentionally deferred to current #253 roadmap step 34.

**Resume with:** Current #253 roadmap — step 34, Order Commitment Gate + Order Acceptance Decision Bundle + Reconciliation (#329 / #330 / #331).

**Existing upstream contract:** #330 defines the exact immutable pre-attempt Bundle contract; TAX, Approval, Inventory/Availability, Pricing, Assortment and Payment owners define their own idempotency, validity, renewal/protection and recovery semantics. Order remains authority for whether a purchase actually committed.

**When resumed:** implement durable recovery of one submission/Bundle/Attempt lineage, explicit unknown outcomes, owner-specific retry/compensation/reconciliation, safe replacement-Bundle rules and post-commit recovery without duplicating accepted business effects.

**Do not now:**
- implement reconciliation workers, compensation flows, persistence or operator Actions;
- introduce a generic cross-owner transaction or generic exactly-once framework;
- treat timeout/event silence as rejection/non-commit, generate fresh identities to escape unknown outcomes, or union proofs across Attempts;
- change TAX, Approval, Inventory, Pricing, Assortment, Payment or Order semantics to simplify recovery.

**Activation:** only after explicit product-owner/HITL activation of #329 / roadmap step 34 and execution-status label change.
<!-- execution-status-park:end -->

Parent: #329

# Order Commitment Reconciliation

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

Recover the same submitted purchase through pre-Bundle finalization and one exact Order Commitment Attempt without duplicating Tax finalizations, Orders, reservations, authorizations, captures, approval consumption or communications.

This is a downstream planning contract. PO decisions and owner contracts govern it; #329–#331 are not authority to change TAX, Inventory, Pricing, Assortment, Approval or Payment semantics. #330 defines representation; #944 final TAX; #323 approval; #479 Catalog evidence. No cross-owner transaction or new distributed exactly-once framework is assumed. PARK integrations and execution labels remain unchanged.

## Identity chain

```text
Commerce submission/candidate recovery identity + exact intent + T
  -> durably finalized Tax Decision/Result and pre-Bundle compatibility
  -> immutable #330 Bundle
  -> Order Commitment Attempt
  -> Order Commitment Proof Set
  -> Order / definite non-commit / unresolved outcome
```

A submission recovery anchor is not an Attempt and needs no final Bundle hash. An Attempt is created only after Bundle finalization and is permanently bound to one exact Bundle hash/version. Attempt-bound proofs never enter that Bundle hash, including when legitimately renewed.

## Pre-Bundle recovery — close the earlier gap

1. Commerce durably associates trusted Tenant/Selling Legal Entity/subject/Actor or Guest, exact server-resolved submitted candidate, source Cart/revision where applicable, customer-confirmed representation, stable submission identity and one trusted Order Commitment Time T before invoking retryable final TAX work.
2. Concurrent exact submission retries resolve that record rather than choosing new T values. Same identity with changed material intent is a conflict. A new key is not a workaround for an unresolved existing submission/commitment.
3. TAX finalization uses a stable owner-scoped invocation derived from the submission/candidate, not a not-yet-existing Attempt. #944 supplies at most one canonical successful final Decision/Result for that identity and exact intent.
4. Before known finalization, retry may repeat computation for the same candidate/T with complete authoritative evidence. A known successful durable TAX finalization is recovered verbatim. Unknown outcome must be resolved at the TAX owner before competing publication.
5. Lost response after TAX finalized but before Commerce stored Bundle/Attempt recovers the exact original result and T. No live Tax refresh is allowed merely because no Bundle was persisted yet.
6. If final TAX was never durably finalized and the required exact input state cannot be authoritatively established, keep an explicit failure/indeterminate outcome. Do not substitute changed intent under the same identity or fabricate a historical final result from an uncommitted temporary calculation.
7. Persist/link one final Bundle to that exact candidate after customer-terms and applicable pre-Bundle approval compatibility. Concurrent assembly cannot attach incompatible Bundles or silently overwrite a finalized association.
8. If Bundle exists but Attempt creation failed or its response was lost, resolve/create the one Attempt for that exact Bundle and stable commitment identity before owner preparation. No second Attempt is fabricated by generating another hash/time.
9. A candidate diverted to customer notification/reconfirmation or human reapproval is not a committed Order. Preserve its evidence. A renewed submission has new candidate identity/T/final TAX; late old work must not bypass its terminal disposition.
10. Pre-Bundle approval compatibility has no exclusive binding or consumption. Final attempt-bound revalidation/consumption remains with #323 and the Order-owned commitment seam.

These guarantees concern one durable business outcome, not physical exactly-once arithmetic. Use existing owner-local transactions, uniqueness, expected-current checks and idempotency/recovery evidence. Do not introduce a generic cross-owner coordinator inside TAX.

## Durable Attempt

Before external attempt-bound preparation, Order durably records Tenant/Selling Legal Entity, exact Bundle hash/schema version, submission/predecessor linkage, caller commitment identity, subject/Actor or Guest, exact proposal/request where needed, safe owner correlations and recovery state.

Suggested lifecycle remains RECEIVED -> PREPARING -> READY_TO_COMMIT -> COMMITTED with COMPENSATING, FAILED, INDETERMINATE and RECONCILIATION_REQUIRED exceptions. State names do not replace evidence. Distinguish terminal closed non-commit from safely retryable non-commit and still-unknown outcome.

Bundle preserves exact occurrence/Catalog/Quantity/commercial/evidence meanings. For Sets it pins composition and the complete required Assortment constituent identity set with independently established evidence; never substitute latest composition/configuration/component facts or insert later proofs into the Bundle.

## Before proven Order commit

- Every owner effect uses stable owner-scoped idempotency bound to this Attempt and exact intent; retry preserves that identity.
- Distinguish definite success/rejection, retryable failure and indeterminate result. Timeout/missing callback is not rejection or non-commit.
- Definite preparation failure cannot report Order success. Release/void provisional effects only when safe under the actual owner contract.
- Compensation is idempotent and owner-specific; failures remain visible debt, not fictitious clean rollback.
- Caller retry resolves the durable submission/Attempt and outstanding correlations before fresh work. Another key, hash or timestamp is not recovery.
- Preserve proof validity/expiry/protection/revocation according to each owner. An outage does not make retained stale evidence valid again.
- A proof may be reissued for the same unchanged Attempt/Bundle only if its owner explicitly permits it. New proof identity alone does not mutate Bundle. Inventory's Launch Reservation Confirmation is explicitly non-renewable.
- If required fresh owner validation exposes changed included business meaning or source evidence, the old Attempt cannot absorb a new Bundle. Use governed replacement below.

## Actual operation time versus frozen TAX time

Retain the original business T for the candidate and final TAX. Use actual trusted owner-defined proof-use/operation time for Current permissions, request lifecycle, issuance, expiry, Payment and Inventory protection. Do not revive an expired proof or revoked Permission by checking against old T, and do not reject a later-issued proof merely because issuance follows T.

Retain actual proof-check and Order recording/commit evidence separately from the fixed business acceptance time. Stronger owner protection through commit is not weakened into a simple local clock comparison. The overbroad Commerce glossary wording is an explicit upstream documentation handoff in #329.

## Launch TAX recovery

Final Tax Decision/Result are immutable pre-attempt business content, not a renewable Proof Set item.

- Same submission/Attempt/Bundle recovers the same finalized TAX and T.
- Ordinary Current rule/source changes after finalization neither refresh TAX nor alone force replacement.
- Unknown TAX-finalization or Order-commit outcome never authorizes a competing result for the same candidate/Bundle.
- Proven Order commit retains that exact result as Accepted Tax Terms.
- New edited/resubmitted or governed replacement candidate has its own new identity/T/final TAX and honest source binding; it is never a patch to the old Bundle.
- Changed customer terms require notification and renewed confirmation; material approved-meaning change requires the prescribed approval path. After human reapproval do not resume the old T.
- For a finalized Tax result authoritatively confirmed wrong for its original T, recovery first proves actual Order outcome. If commit is proven, preserve historical truth and hand off to the separately owned post-acceptance correction/remediation path. If non-commit is proven, #930 requires terminal closure of the old candidate/Attempt against late commit, safe reconciliation of provisional effects, customer notification and a new corrected submission/T/final TAX (plus reapproval where required). No Tax fence/refresh is invented.

## Set Assortment recovery

The Bundle's conjunctive result covers the top-level Set selection and every required exact non-set component from the pinned composition. Each constituent retains an independent Boundary/ordinary Candidate resolution; never merge Candidate sets.

`any INELIGIBLE -> Set INELIGIBLE; otherwise any required INDETERMINATE -> Set INDETERMINATE; all required ELIGIBLE -> Set ELIGIBLE`.

Positive commitment requires actual coverage for all required constituents. A valid Set Confirmation cannot hide an expired/missing/denied component proof. One Confirmation covers one exact constituent + requested Candidate; never repurpose it for a sibling or the whole Set. Authoritative denial may short-circuit without fabricating unevaluated outcomes, while preserving complete required identities.

## Assortment-specific guarantee and renewal

#699 preserves its bounded non-revocable guarantee for ordinary source changes. An unexpired correctly issued exact-bound Confirmation survives ordinary Boundary Create/End/Replace, Binding lifecycle, group-membership, Catalog classification/ancestry and ordinary Candidate-set changes. They affect fresh evaluations, not that existing guarantee.

Validity is `[issued_at, expires_at)`, maximum 30 seconds, tested at actual use. Another Attempt/Bundle/Candidate/constituent/material context is binding mismatch, not revocation. Events neither revoke nor extend the proof. Expiry is terminal for that instance; never extend it in place.

Renewal is new immutable issuance after a new complete Current `PURCHASE=ELIGIBLE` evaluation with material fact/set evidence, the same requested maximal ALLOW Candidate and compatibility with the unchanged Bundle. Retain new proof ID/issuance/expiry and immutable predecessor. Renew each constituent independently; Set renewal does not renew its components. Overlapping valid instances are not technical winners; accepted history records the actual instance used.

If new evaluation changes Bundle-contained evidence/meaning, same-Attempt renewal is forbidden. Follow replacement; do not mutate the Bundle or pretend new evidence has the old hash.

## Inventory/Pricing/Payment constraints

Inventory keeps one selected backend and one Reservation for the Attempt, with its Reservation Confirmation and Commitment Protection semantics. Do not introduce Confirmation renewal/successors after pre-Protection expiry or definitive revocation. A protected/unknown-outcome Reservation follows Inventory's actual recovery contract; ordinary compensation must not release protected stock while commit remains unresolved. No whole-Set plus component double reservation.

Pricing retains pre-Tax Quotation/Confirmation validity and permitted renewal; fresh quotation-backed validation preserves usable exact quoted terms rather than silently repricing. Payment retains its own exact amount/currency/Attempt correlation, authorization/void/capture/settlement/refund lifecycle. Assortment renewal does not generalize these owner contracts.

## Proving Order commit

1. The Order-owned committed record and Attempt commit marker are authoritative. A lost commit response is indeterminate, not proof of failure.
2. Resolve outstanding work/transactions under owner contracts and look up stable commitment references. `Not found` while commit can still execute is not definitive non-commit.
3. Proven Order existence returns the same authorized Order and resumes only missing post-commit work. Current read authorization still applies.
4. Proven non-commit permits same-Attempt retry only while the original unchanged Bundle and owner contracts permit it. Re-establish valid Proof Set coverage; do not renew a non-renewable Inventory Confirmation.
5. Owner-permitted renewal can change preparation proof instances, not selection, quantity, Price, final TAX, Payment Term, approval or included evidence.
6. A changed Bundle requires a new governed candidate/Attempt; do not blindly move provider effects or reinterpret the old hash as a new purchase.

## Replacement Bundle, submission lineage and approval binding

Before a replacement may create competing owner effects:

1. Prove predecessor non-commit and close the old candidate/Attempt against all future commit, including late responses/work.
2. Resolve or safely retire provisional effects and exclusive approval binding according to their owners; unresolved effects remain explicitly attributed to the predecessor.
3. Preserve exact predecessor/successor candidate, Bundle, Attempt and invocation lineage. A fresh key alone is never proof of a safe successor.
4. Freeze the replacement's exact new source representation, durably capture its new trusted T, and perform its own final TAX under #944. Do not rebind the predecessor's Tax result to different source evidence.
5. If evidence-only changes are owner-attested non-material, customer confirmation and human approval can remain usable only for the exact preserved business terms under #323/#330. Different evidence hashes remain different.
6. If replacement final TAX or other terms change the customer-confirmed meaning, notify and require renewed submission. If approved meaning changes materially, use new proposal/reapproval and then a new final submission/T.
7. Establish at most one active binding and at most one committed Order for the approval/competing commitment lineage. Never rely solely on consumed-status projections.

Unknown old commit, unresolved competing binding or inability to safely retire old effects prohibits replacement. Proven commit returns the original Order. Late old work cannot reopen a closed Attempt; unresolved late provider effects are reconciliation debt for that original Attempt.

Owner-permitted proof renewal for the same exact Bundle is not this replacement path. Ordinary TAX changes alone do not initiate it. Ordinary Assortment changes likewise do not force it while the required existing guarantees remain usable; changed included evidence discovered in required fresh validation does.

## Proof Set recovery evidence

Retain owning capability, exact Attempt, Bundle/hash version or equivalent owner-qualified purchase binding, exact constituent/selection, proof identity/correlation, declared scope, actual issuance/observation/check times, expiry/validity/protection meaning, owner-defined Current/expired/rejected/indeterminate status and legitimate predecessor/successor proof relation.

Never union proof instances across Attempts or constituents. Arrival order does not choose authority. Incomplete required coverage leaves explicit non-ready/indeterminate/reconciliation status. A historical proof remains historical even when the same business candidate has another permissible proof instance.

## After proven commit

Never erase an Order or compensate it as if it never existed. Missing capture, Reservation completion, Fulfillment, Billing, communication or approval consumption is owner-specific operational debt recovered through durable owner-linked/outbox work.

The accepted Snapshot preserves the exact Bundle and safe meaning/references of the proof instances actually accepted. Later Current source changes, expiry or renewal do not rewrite history. One approval supports at most one committed Order despite projection lag.

A broken post-commit promise becomes an explicit Order/Payment/Fulfillment/Aftercare exception, not a swapped-in later proof. Supported returns read the authoritative original accepted purchase document/record and accepted correction sequence under #947/#948 — including the accepted B2C Order Snapshot when it is the final purchase record, or the relevant accepted Billing Document when one exists. Recovery never recalculates original Tax from live Catalog, Inventory, Pricing or Current Tax Rules.

## Worker and operations

Use bounded batches/leased work, public owner contracts and recorded attempts, next retry, stable failure meaning, safe correlations and last proven state. Operator inspect/retry/resolve Actions require exact Permissions and audit/reason where appropriate. Never log credentials, Payment instruments, unrestricted payloads, tokens or unnecessary personal data.

Expose and alert on stalled pre-Bundle finalization, expired preparation, unknown commit, repeated compensation failure and committed Orders with unresolved owner work. An operator retry is subject to the same immutable identity/outcome rules.

## Required scenarios and acceptance

Cover crashes before/after submission persistence, TAX durable finalization, Bundle persistence and Attempt creation; concurrent exact retries; changed intent under the same key; lost TAX result response recovered without recalculation; customer notification/reconfirmation and long approval cycles; normal later TAX changes with same-Bundle replay; actual proof expiry versus old T; Reservation success/Payment failure and safe release debt; Payment success/non-commit and void debt; protected/unknown Inventory recovery; lost commit response with existing Order; late old work after terminal closure; post-commit outbox/capture/Fulfillment/approval failures; non-material replacement while old commit unknown versus proven safely closed; double approval consumption despite projection lag; immutable Set constituent coverage, guarantee expiry and per-constituent renewal; honest new hashes on included evidence changes; no live original-Tax recomputation for historical reads/returns.

At every boundary prove actual durable state before claiming success, non-commit or safe replacement. No fake rollback, changed-intent retry or invented Tax proof. #930's exceptional business disposition is selected. The remaining handoff gap is the upstream documentation/implementation alignment recorded in #329/#323; specification of the stop/resubmit exception itself is no longer open.

<!-- tax-domain-isolation:start -->
## TAX domain isolation — recovery ownership

#331 owns recovery across Commerce submission, Bundle, Attempt, Proof Set and Order outcomes. TAX owns only its own canonical finalization/recovery boundary.

TAX guarantees:

- exact frozen candidate + T identify the final TAX use;
- a durably finalized TAX outcome is recovered as the same canonical business result;
- proven non-finalization may safely retry owner-local TAX work for the same candidate/T;
- unknown TAX finalization outcome is resolved before a competing TAX publication;
- ordinary later Current TAX changes do not refresh the same frozen result;
- #930 governs the exceptional wrong-at-T case.

The following remain **#331/downstream concerns**, not TAX questions:

- durable identity/recovery before Bundle/Attempt exists;
- how a transport retry finds the same submission;
- predecessor/successor candidate lineage;
- Attempt creation/recovery;
- late-work closure and prevention of a second Order;
- reconciliation/compensation of Inventory, Payment, Approval or other owner effects;
- customer resubmission after notification/reapproval.

Do not solve these by adding a TAX TTL, Tax Confirmation, universal TAX fence, cross-owner transaction or by making TAX the coordinator.
<!-- tax-domain-isolation:end -->


<!-- payment-term-335-upstream-link:start -->
## Upstream Payment Term Catalog — #335 / roadmap step 15

#335 `B15_PAYMENT_TERM_CATALOG` is the upstream owner for reusable Payment Term identity, contractual semantics, semantic/revision meaning, lifecycle, historical addressability and owner-issued deterministic due-date semantics/evaluation.

This issue is a **downstream consumer** of that owner contract. When this issue's own roadmap step is activated, it must consume the canonical #335 public contract and preserve the exact Payment Term definition/revision relevant to its purchase representation or revalidation. It must not copy, reinterpret or become a second owner of Payment Term semantics.

The existence of this cross-link does **not** authorize work on this issue. Its current `status:park` remains authoritative. Do not implement this issue, add provisional runtime dependencies to #335, or require #335 to fabricate this downstream runtime as an acceptance prerequisite.
<!-- payment-term-335-upstream-link:end -->

<!-- promotion-1160-crosslink:start -->
## C18 Promotion cross-link

Promotion planning root: #1160; usage/concurrency #1168; proof/currentness #1171; owner acceptance #1174.

Order Commitment Reconciliation musí u aktivovaných Promotion scénářů obnovit tentýž již rozhodnutý owner outcome a nesmí retryem spotřebovat usage podruhé, vytvořit konkurenční application nebo přepočítat historickou contribution. Unknown Promotion consume/outcome se řeší podle Promotion owner recovery contractu, ne novým Cart/Checkout pokusem pod stejnou identitou.

Execution status tohoto issue zůstává PARK.
<!-- promotion-1160-crosslink:end -->
