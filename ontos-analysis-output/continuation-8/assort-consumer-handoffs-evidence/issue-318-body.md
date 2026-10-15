<!-- execution-status-park:start -->
## Execution status — PARK

**Why parked:** Purchase Proposal Revision is part of the parked Purchasing Approval capability and is scheduled with current #253 roadmap step 32, not the current implementation scope.

**Resume with:** Current #253 roadmap — step 32, Purchasing Limits + Purchasing Approval integration (#263 / #317).

**Existing upstream contract:** the exact submitted purchase candidate remains owned by Cart/Checkout and its source owners; #263 supplies the approval trigger, #479 supplies exact Catalog Selection semantics, and Pricing/TAX/customer-policy/quantity/address and other owners supply their own typed decisions/evidence. This issue may preserve how those meanings must later be frozen without becoming their owner.

**When resumed:** implement one immutable, versioned, canonical proposal representation bound to the exact source candidate and approval trigger, including the material owner-issued evidence needed by the Approval workflow.

**Do not now:**
- implement proposal persistence, canonical hashing, APIs or migrations;
- mutate Cart or recalculate/own Catalog, Price, TAX, Availability, Payment or policy facts here;
- reserve stock, authorize Payment, create an Order or fabricate #330 Bundle / Order Commitment Attempt identities;
- add upstream runtime dependencies solely for this parked issue.

**Activation:** only after explicit product-owner/HITL activation of #317 and execution-status label change.
<!-- execution-status-park:end -->

Parent: #317 `P2_PURCHASING_APPROVAL`

# Purchase Proposal Revision

<!-- tax-907-downstream-boundary:start -->
## Boundary vůči TAX #907

#907 je upstream TAX owner implementace. Tento issue a větev Purchasing Approval je **downstream** a **není součástí implementačního scope ani readiness gate stromu #907**.

- Owner-local implementace TAX musí být proveditelná bez implementace tohoto issue a bez dummy/provisional downstream API.
- Tento issue později spotřebuje canonical public TAX contracts a owner-issued Tax meanings; neurčuje ani nepřepisuje TAX ownership, Tax Decision/Tax Result, Tax Rounding, Tax-Relevant Time ani Accepted Tax Terms.
- Neexistující nebo nedokončený runtime tohoto issue znamená **pending downstream integration**, nikoli nehotovou implementaci TAX.
- Pokud downstream implementace později odhalí skutečný defect ve veřejném TAX contractu, musí být popsán jako konkrétní contract defect. Samotná absence downstream kódu není důvod znovu otevírat již přijatou TAX business semantics.
- Execution status tohoto issue neovlivňuje execution readiness owner-local práce ve stromu #907.

<!-- tax-907-downstream-boundary:end -->

## Purpose

Create one immutable, canonical-hashable **prospective representation** of the exact Current Cart candidate submitted for Purchasing Approval. Approvers review this revision, not a mutable Cart or an implicit latest Catalog view. It is not an Accepted Order Snapshot, Reservation Confirmation, Price quotation, Payment Authorization, Permission or mutable approval copy.

Vocabulary follows [Commerce CONTEXT.md](https://github.com/TechsioCZ/ontos/blob/main/docs/contexts/commerce/CONTEXT.md); #479 defines Catalog Selection and #330 the separate final decision bundle.

## Creation preconditions

A trusted Commerce Purchasing Context; exact Current Counterparty Buyer submit Permission; purchasing-eligible Counterparty Role and Active Commerce Counterparty Purchasing Profile; usable Current source Cart revision; complete required choices/resolutions; `APPROVAL_REQUIRED` Purchase Limit Evaluation or another explicit approval-policy trigger; and all mandatory owner decisions available and consistent.

## Required immutable content

### Identity and scope

Tenant, explicit Selling Legal Entity, Channel, Storefront, Commerce Market, locale, decision time, Counterparty and Commerce Counterparty Purchasing Profile ResourceRefs, acting Buyer Principal, source Cart ResourceRef/revision, proposal identity/sequence, canonical schema/hash version and proposal hash.

### Exact purchase intent

Each line uses **Catalog Selection plus Quantity** as defined by #479:

- Product and exact Variant ResourceRefs;
- optional Package Option reference and exact Package Content Revision;
- complete Product Configuration **value**, with its definition Resource/revision in evidence, not a fabricated per-configuration ResourceRef;
- exact Set Composition Revision and required component selections, quantities and units for a Set Product, including a packaged Set;
- explicit Unit and quantity meaning, requested/resulting Quantity where normalization occurred, and Current Commerce Quantity Resolution with applicable #333 rule/assignment revisions;
- owner-issued Catalog Selection Evidence including material indirect dependencies such as Product Type, inherited values, units and component facts.

A proposal never follows latest package contents or Set composition. A different Variant with equal configuration text is a different selection. Required Quantity Normalization and presentation of a changed quantity occur **before** submission of this revision, not while approval is consumed.

### Commercial candidate and trigger

Candidate prices, discounts, fees, delivery charges, Tax, totals and currency are exact Monetary Amounts. Retain Customer Price Group Resolution, material Pricing/Tax sources, Purchase Value, Effective Purchase Limit Policy, comparable-value/FX result where used, Purchase Limit Evaluation, explicit/resolved Payment Term and definition revision, Invoice Recipient, Delivery Destination and material delivery method, and material Customer Commerce Policy decisions/revisions.

Retain exact approval trigger and hierarchy/route inputs for #319–#321, decision validity/expiry, and safe purchase-order reference, cost center or instructions only where explicitly supported. Approval does not itself reserve stock, guarantee Price/Availability or authorize Payment; any such guarantee requires its own explicit owner-issued contract.

## Canonicalization and immutability

1. Decode canonical business values and trusted scope. Raw client JSON, formatting or transport metadata are not authority.
2. Version deterministic decimal/currency/time/null/array/object canonicalization. Distinguish ordered composition from semantically unordered data under the owner contract.
3. Exclude credentials, traces, sessions, cookies, tokens and provider secrets from business payload/hash.
4. No field changes after creation. Buyer changes create a new revision; previous evidence stays historically addressable.
5. Equivalent retries with the same Cart revision and idempotency identity return the same stored proposal. A different candidate or evidence payload under that same identity conflicts; resolve uncertain original creation before trying a new one.
6. Retain exact reviewed values and source revisions. A mutable Product, profile, policy or document reference cannot replace their recorded meaning.
7. The hash identifies this exact versioned representation. Owner-attested semantic equivalence to new source evidence does not rewrite the original representation/hash.

## Lineage and Current revalidation

A new proposal after return, edit or material change has a new immutable identity/hash and retains predecessor/request references where useful. Only one revision is Current for a submission attempt; supersession never erases previous Decisions.

Every new material revision requires Current limits/approval-trigger and route resolution; prior approval does not transfer implicitly. Material differences include subject, Buyer, scope, Catalog Selection, Quantity, package/set contents, configuration meaning or admissibility, commercial amounts, currency, Payment Term, destinations, Purchase Value and applicable policy.

Source changes are non-material only with owner-issued evidence for the exact target, meaning and required admissibility. #323 may record such revalidation without mutating this approved proposal; a new #330 evidence representation still has its own hash. Catalog or another owner being unavailable does not permit guessing equivalence or accepting stale data. Final Availability, reservation and Payment checks remain mandatory.

## Authorization, privacy and evidence

Creation requires exact Buyer submit Permission and authorized source reads. Approver reads expose only permitted decision-relevant fields. Personal/billing/address information is minimized, classified, encrypted and retained under owning policies. Raw credentials, authentication/invitation/recovery/claim secrets, Payment instruments and unrestricted provider payloads are forbidden. Record Buyer, source revisions, trigger, trusted time and audit/Data Access evidence.

## Typed outcomes

`PROPOSAL_REVISION_CREATED`, `PROPOSAL_REVISION_ALREADY_EXISTS`, `BUYER_PERMISSION_DENIED`, `COUNTERPARTY_ROLE_OR_PROFILE_NOT_ACTIVE`, `CART_REVISION_STALE_OR_CONFLICTING`, `APPROVAL_NOT_REQUIRED`, `REQUIRED_CURRENT_DECISION_MISSING`, `BROKEN_OR_INCONSISTENT_CONFIGURATION`, `CANONICALIZATION_OR_IDEMPOTENCY_CONFLICT`, and typed retryable/indeterminate owner failure.

No incomplete or invalid candidate is represented as reviewable. Failure does not silently edit the Cart, substitute a product, round a committing quantity or create an Order.

## Acceptance

Tests cover a simple, configured, independently packaged and fixed Set selection; exact composition/history after change; two Variants with identical configuration labels; Quantity Normalization before submission; an indirect Catalog change; source outage; equivalent creation retry; conflicting candidate reuse; material supersession; and owner-attested non-material revalidation without mutation. Every approver and final commitment can prove what was actually submitted.

## Out of scope

Cart mutation, stock reservation, Price guarantees, Payment authorization, choosing/deciding an Approver, Order commitment and rewriting earlier revisions or Accepted Orders remain with their owners.

<!-- payment-term-335-upstream-link:start -->
## Upstream Payment Term Catalog — #335 / roadmap step 15

#335 `B15_PAYMENT_TERM_CATALOG` is the upstream owner for reusable Payment Term identity, contractual semantics, semantic/revision meaning, lifecycle, historical addressability and owner-issued deterministic due-date semantics/evaluation.

This issue is a **downstream consumer** of that owner contract. When this issue's own roadmap step is activated, it must consume the canonical #335 public contract and preserve the exact Payment Term definition/revision relevant to its purchase representation or revalidation. It must not copy, reinterpret or become a second owner of Payment Term semantics.

The existence of this cross-link does **not** authorize work on this issue. Its current `status:park` remains authoritative. Do not implement this issue, add provisional runtime dependencies to #335, or require #335 to fabricate this downstream runtime as an acceptance prerequisite.
<!-- payment-term-335-upstream-link:end -->