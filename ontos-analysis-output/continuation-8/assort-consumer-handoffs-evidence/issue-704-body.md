Parent: #627
Umbrella: #620

# Assortment Checkout Consumer Contract

## Canonical Checkout contract

Checkout evaluates Current `PURCHASE` through `Assortment Purchase Constituent` decisions in one exact trusted Commerce Purchasing Context. Each constituent evaluates exactly one exact Catalog Selection. Old Cart/listing/search evidence is not purchase authority.

Non-Set purchase has exactly one constituent. For a Set Product, Checkout uses the complete constituent identity set from the pinned `Set Composition Revision`: the top-level Set constituent plus every required exact non-set component constituent.

`Assortment Purchase Constituent` is distinct from `Assortment Candidate`; the former identifies the exact Catalog Selection being evaluated and the latter is one Binding+Revision pair inside that constituent's ordinary resolver.

## Set Product composition

For one Set purchase:

```text
any constituent INELIGIBLE
  -> Set PURCHASE = INELIGIBLE

no constituent INELIGIBLE,
but at least one required constituent INDETERMINATE
  -> Set PURCHASE = INDETERMINATE

all required constituents ELIGIBLE
  -> Set PURCHASE = ELIGIBLE
```

Each constituent uses its own Boundary path and ordinary Candidate set. Checkout must not merge component Candidates into the Set resolver or treat top-level Set ALLOW as proof that components are purchase-eligible.

An authoritative constituent INELIGIBLE is sufficient to prove the conjunction false, so Checkout need not fabricate outcomes for unevaluated siblings after that point. Positive Set ELIGIBLE still requires authoritative ELIGIBLE for every required constituent.

A Set cannot bypass a restriction on a required component. Likewise component ELIGIBLE results cannot override an ineligible Set constituent. This composition is PURCHASE-only; VISIBILITY remains Product-level.

## Current proof requirement

Checkout may treat one Assortment Purchase Constituent as authoritative `ELIGIBLE`/`INELIGIBLE` only when the source evaluation passed:

- material Fact Currentness Evidence;
- every required `Owner-Verifiable Set Completeness Evidence`;
- final revalidation of both proof classes.

Material sets podle exact decision relevance zahrnují zejména:

- applicable Closed Boundaries;
- Commerce Customer Group Memberships;
- ordinary Candidate-producing Binding/applicability state;
- Catalog classification/ancestry used by matching.

Current returned rows alone are insufficient.

For Set ELIGIBLE, this full contract must hold independently for every required constituent.

## Identified-subject Boundary path

For exact identified Purchasing Subject and each Assortment Purchase Constituent actually evaluated:

- authoritative complete Boundary set empty → ordinary PURCHASE resolution;
- one proven unique maximal immutable Boundary → exact selection checked against complete Admission Set;
- complete maximal equal/incomparable set → Boundary configuration conflict → `INDETERMINATE`;
- non-admitted selection → `INELIGIBLE`;
- admitted selection → ordinary resolution.

Strictly narrower Boundary replaces broader admission meaning. Admission Sets are not unioned/intersected. Outside SHARED/GROUP ALLOW cannot reopen non-admitted selection.

Zero/one observed Boundary without set-completeness proof is not authoritative absence/uniqueness.

For Set purchase, admission of the Set constituent does not imply component admission. A required component excluded by its own applicable Boundary makes the composed Set outcome INELIGIBLE.

## Ordinary resolution

After admission/no-Boundary, Checkout requires ordinary result over complete material Candidate-producing state.

- observed all-ALLOW subset without completeness → not ELIGIBLE;
- zero returned Candidates without completeness → not Missing Configuration;
- incomplete Membership/Catalog matching state → uncertainty, not fallback.

For Set purchase, this ordinary resolver runs independently for every Assortment Purchase Constituent actually evaluated. Candidate sets are never merged and component order never becomes precedence.

If any required constituent is authoritatively `INELIGIBLE`, Checkout must not proceed as Set ELIGIBLE. If no constituent is known INELIGIBLE but any required constituent is `INDETERMINATE`, Checkout must not proceed as Set ELIGIBLE.

## Changed proof behavior

If final revalidation shows changed material fact/set proof, the affected constituent evaluation attempt is discarded and bounded retried. Checkout must not combine old Decision Evidence with new rows or preserve previous winner/maximal Candidate set.

Persistent inability to establish complete Current state is constituent INDETERMINATE.

For Set ELIGIBLE, all required constituent decisions must be authoritative after final revalidation.

## Commitment preparation

Checkout preserves exact Decision Evidence for each evaluated Assortment Purchase Constituent, including according to materiality:

- exact Assortment Purchase Constituent / Catalog Selection;
- immutable Boundary aggregate + complete applicability/maximality/admission/no-Boundary/conflict path;
- material Membership/Catalog fact+set evidence;
- full participating/maximal ordinary Candidate set;
- identities/meaning of material Fact Currentness and Set Completeness Evidence.

For a Set line, Checkout additionally pins the exact Set Composition Revision and complete constituent identity set and preserves each constituent Decision Evidence actually established plus the composed Set outcome. It must not flatten constituent Candidate sets or fabricate sibling outcomes after authoritative deny.

For #329, trusted commitment orchestration explicitly identifies one exact covered ordinary Candidate from one Assortment Purchase Constituent's same final-revalidated maximal ALLOW set and requests Confirmation for exact Attempt.

Assortment validates that requested Candidate belongs to the same Current constituent `PURCHASE=ELIGIBLE` decision that passed the complete fact-currentness and set-completeness contract. Invalid/non-maximal/non-ALLOW request is rejected without substitution.

For Set purchase, this Candidate selection/Confirmation request happens independently for every required constituent carried through the bounded guarantee path. A single Set-level Confirmation is not proof for required components.

Boundary admission and Set Completeness Evidence remain source Decision Evidence, not covered Candidate.

## Confirmation validity

Confirmation is a bounded Assortment owner guarantee for exact Candidate + exact Assortment Purchase Constituent + Attempt + #330 Bundle/purchase meaning.

It may only originate from a complete Current positive constituent decision.

Canonical validity is:

```text
issued_at <= commitment_time < expires_at
```

with maximum 30 seconds.

Ordinary Assortment source changes after issuance — including Boundary/Binding/Membership/Catalog/Candidate-set changes — do **not** revoke an unexpired exact-bound Confirmation. They affect new Current evaluations and make old ordinary evidence stale, but the Confirmation remains usable for its exact bound constituent commitment intent until expiry.

Covered Candidate must be Current/maximal ALLOW at issuance; it need not remain Current for the full validity window.

Binding mismatch is not revocation: different Attempt/Bundle/Candidate/Assortment Purchase Constituent/context is outside proof scope.

Events do not revoke Confirmation.

At `expires_at` and later, Checkout/#329 cannot use the proof. Expiry is never extended in place.

Renewal is a new Confirmation issuance from a new Current evaluation of the same Assortment Purchase Constituent that passes the complete fact-currentness and set-completeness contract and again resolves `PURCHASE=ELIGIBLE`. The same Candidate must again be maximal ALLOW and the evaluation must remain compatible with the same exact constituent + Attempt + #330 Bundle/purchase meaning. For Set purchase, renewal is independent per constituent proof. Bundle-changing evidence follows #331 rather than same-Attempt renewal.

Checkout must not locally manufacture, extend, revoke, merge or reuse Confirmation instances across constituents.

## Gate boundary

Checkout never converts Product visibility, stale Cart result, Search projection, Boundary admission alone, technical query completion or another gate's success into purchase entitlement. Assortment never replaces Pricing, Availability, Permission, Payment or other #329 requirements.

For Set purchase, top-level Set Assortment success alone is not sufficient; required component Assortment coverage is part of the same gate.

A valid Assortment Confirmation never forces Order commit if another mandatory gate fails.

## Acceptance

Checkout uses `Assortment Purchase Constituent` as the one-selection Current PURCHASE evaluation unit; Non-Set purchase has one constituent and Set purchase pins the complete Set+required-component identity set; complete material fact-currentness and set-completeness proof is required before authoritative constituent outcome; any authoritative constituent INELIGIBLE makes the Set INELIGIBLE and may short-circuit without fabricated sibling outcomes; no-known-deny plus an INDETERMINATE required constituent prevents Set ELIGIBLE; all required constituents must be ELIGIBLE for Set ELIGIBLE; Candidate sets are never merged; commitment uses Current or bounded per-constituent proof coverage; one Confirmation never covers the whole Set composition; unexpired exact-bound Confirmation survives ordinary Assortment source changes until expiry; expiry is terminal and renewal is new complete Current issuance per constituent.