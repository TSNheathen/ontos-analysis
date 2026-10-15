Parent: #626
Umbrella: #620

# Assortment Owner-Verifiable Validity Through Order Commitment

## Canonical purpose

Point-in-time `PURCHASE=ELIGIBLE` is not sufficient proof for #329. Assortment may issue `Assortment Commitment Confirmation` only from one Current `Assortment Purchase Constituent` decision that passed both exact-fact currentness and all material set-completeness requirements and resolved `PURCHASE=ELIGIBLE`.

Confirmation is a bounded Assortment owner guarantee for one exact ordinary `Assortment Candidate`, one exact `Assortment Purchase Constituent`, one exact `Order Commitment Attempt` and one exact bound #330 Bundle/purchase meaning through an explicit validity window.

`Assortment Purchase Constituent` is the one-exact-Catalog-Selection PURCHASE evaluation unit. `Assortment Candidate` remains exactly `(Current Applicable Applicability Binding, exact immutable Rule Revision)` inside that constituent's ordinary resolver. They are not synonyms.

Boundary admission and set-completeness evidence are material source Decision Evidence, not the covered Candidate.

## Set Product constituent boundary

For PURCHASE of a Set Product, the pinned Set Composition Revision defines the complete Assortment Purchase Constituent identity set:

1. the top-level Set constituent; and
2. every required exact non-set component constituent.

Each constituent has its own Boundary path, ordinary Candidate set, currentness/completeness proof and typed outcome. Their Candidates are never merged.

The composed Set outcome is conjunctive:

```text
any constituent INELIGIBLE -> Set INELIGIBLE
no constituent INELIGIBLE + any required constituent INDETERMINATE -> Set INDETERMINATE
all constituents ELIGIBLE -> Set ELIGIBLE
```

An authoritative constituent INELIGIBLE may short-circuit the conjunction; no outcome is fabricated for unevaluated siblings. Set ELIGIBLE requires authoritative positive outcomes for the complete required constituent identity set.

A Confirmation is always constituent-scoped. One Confirmation does **not** guarantee the whole Set composition. Complete bounded Set coverage requires a separate valid Confirmation for every required constituent carried through the guarantee path, all bound to the same Attempt + Bundle, or authoritative Current proof for any constituent not using Confirmation.

## Issuance prerequisite

Confirmation may be issued only after one authoritative Current Assortment Purchase Constituent evaluation has:

- complete applicable Closed Boundary set proof for exact subject/Purpose/context;
- authoritative no-Boundary or one unique maximal immutable Boundary;
- exact Boundary admission when applicable;
- complete material Commerce Customer Group Membership set when Group applicability can affect resolution;
- complete material ordinary Candidate-producing applicability state;
- complete material Catalog classification/ancestry state when matching depends on it;
- ordinary full material Candidate set resolved to `PURCHASE=ELIGIBLE`;
- final revalidation of all material Fact Currentness and `Owner-Verifiable Set Completeness Evidence`.

A non-admitted target, Boundary conflict, incomplete Membership/Candidate/Catalog set, torn/unverifiable Boundary aggregate or any other unproven material set can never be Confirmation basis.

For a Set, a positive top-level Set constituent never authorizes issuance on behalf of a component without that component's own Current ELIGIBLE constituent decision.

## Positive subset is insufficient

Observed maximal ALLOW Candidates do not establish a Confirmation-ready ELIGIBLE result unless the material Candidate-producing state for that exact Assortment Purchase Constituent is complete. An unseen Candidate that could change maximality or conflict invalidates the positive basis even if every observed Candidate is individually Current.

## Covered Candidate selection

Caller/#329 explicitly identifies one exact Candidate from the same final-revalidated maximal ordinary `ALLOW` set of one Assortment Purchase Constituent decision.

Assortment validates that requested Candidate:

1. is exact Binding+Revision pair;
2. belongs to the same final-revalidated Current constituent PURCHASE evaluation;
3. the same evaluation passed all required fact/set-completeness proofs;
4. the same evaluation passed exact Boundary admission or authoritative no-Boundary proof;
5. is maximal ordinary Candidate supporting ELIGIBLE;
6. has `ALLOW` effect;
7. matches the exact Assortment Purchase Constituent/Catalog Selection, context and Order Commitment Attempt.

Invalid selection is rejected without substitution/rerank/technical winner.

For Set purchase, selection happens independently for every required constituent using the bounded Confirmation path. Candidate selected for one constituent never supplies proof for another.

## Source Decision Evidence binding

Confirmation-source Decision Evidence preserves according to materiality:

- exact Assortment Purchase Constituent / Catalog Selection;
- exact immutable Boundary identity/Admission Set/lifecycle/admission evidence;
- Boundary applicability set-completeness evidence;
- relevant Membership set-completeness evidence;
- ordinary Candidate-producing completeness evidence;
- material Catalog set-completeness evidence;
- full participating/maximal ordinary Candidate set;
- exact fact evidence used by successful attempt.

These proofs explain the Current source decision but do not become the one covered Candidate.

For Set purchase, pre-attempt #330 evidence separately pins the Set Composition Revision and complete Assortment Purchase Constituent identity set and preserves the constituent outcomes/evidence actually established to explain the composed outcome. It does not fabricate sibling outcomes after an authoritative deny.

## Confirmation binding

Confirmation is bound to:

- one caller-selected/Assortment-validated covered Candidate;
- one exact Assortment Purchase Constituent / Catalog Selection;
- one exact Order Commitment Attempt;
- exact #330 Bundle / prospective purchase meaning;
- trusted Commerce context;
- subject/group evidence;
- relevant material Boundary and currentness/completeness source evidence;
- resolution evidence proving covered Candidate participated in Current ELIGIBLE;
- issuance time + expiry.

It is not reusable for another Candidate, Assortment Purchase Constituent, Attempt, Bundle or materially different bound context/evidence.

A mismatch with this binding is **not revocation**. The Confirmation simply never applied to that different commitment intent or sibling constituent.

## Maximum validity and expiry boundary

Expiry is no later than 30 seconds after issuance. Shorter validity is allowed; longer is not.

Canonical validity interval is:

```text
issued_at <= commitment_time < expires_at
```

At `expires_at` and later, the Confirmation is no longer usable.

Expiry is terminal for that proof instance. Its `expires_at` is never mutated or extended in place.

## Bounded guarantee semantics

Once correctly issued, an unexpired Confirmation remains usable for its exact bound Assortment Purchase Constituent + Attempt + Bundle/purchase meaning even when ordinary Assortment source state changes after issuance.

Ordinary source changes invalidate prospective Current Decision Evidence according to #698, but they do **not** revoke an already-issued unexpired Confirmation.

This includes according to materiality:

- Closed Assortment Boundary Create/End/Replace;
- change in unique-maximal Boundary meaning;
- Applicability Binding Create/End/Replace;
- emergence/removal of another ordinary Candidate;
- Commerce Customer Group Membership Create/End;
- material Catalog classification/ancestry change affecting matching;
- another Assortment source/set change that would alter a new Current PURCHASE evaluation.

Therefore a new prospective evaluation after such a change may be `INELIGIBLE` or `INDETERMINATE`, while an earlier unexpired Confirmation remains a valid bounded Assortment proof for its exact bound constituent + Attempt.

The covered Candidate needs to be Current/maximal ALLOW at issuance. It does not need to remain Current for the entire Confirmation validity window.

## No Assortment-side ordinary-change revocation

The Launch Confirmation lifecycle contract introduces no ordinary-source-change `REVOKED` lifecycle state for Assortment Commitment Confirmation.

Events, source invalidation signals or ordinary currentness changes do not revoke the proof. Event receipt and event silence are not Confirmation authority.

Launch Assortment still has no emergency/manual revocation mechanism. Zero-stale immediate stop belongs to another mandatory commitment owner/gate.

A valid Confirmation never forces Order commitment; all other mandatory #329 gates remain independent.

For Set purchase, a valid Confirmation for one constituent likewise does not compensate for a missing, expired, INELIGIBLE or INDETERMINATE sibling constituent proof.

## Renewal / reissue

Renewal is always **new Confirmation issuance**, never in-place extension of an existing proof.

For the same exact Attempt + #330 Bundle + Assortment Purchase Constituent, Assortment may issue a new Confirmation only after a new authoritative Current evaluation of that constituent that again:

- passes all material Fact Currentness requirements;
- passes all material Owner-Verifiable Set Completeness requirements;
- resolves to `PURCHASE=ELIGIBLE`;
- contains the requested covered Candidate again in the maximal ordinary ALLOW set;
- remains compatible with the same exact #330 Bundle/purchase meaning.

The renewed proof has a new Confirmation identity/correlation, new issuance time and new expiry. The old proof remains immutable and retains its own validity/history.

For Set purchase, renewal is independent per Assortment Purchase Constituent. Renewing the Set proof does not renew any component proof; renewing one component does not renew the Set or sibling components.

If the fresh Current evaluation changes source evidence/business meaning that belongs in #330 — including Set composition or Bundle-contained constituent evidence — same-Attempt renewal is not permitted. The change follows ADR-0021/#331 replacement-Bundle/reconciliation semantics instead.

If the fresh evaluation requires a different covered Candidate and that changes Bundle-contained Assortment evidence, this is likewise not renewal of the old Attempt's proof meaning.

Several Confirmation instances for the same unchanged Attempt+Bundle+constituent may overlap in time. One does not implicitly supersede another; the successful Order preserves which exact proof instances were actually used.

## Source-change versus commitment race

If a relevant Assortment source change occurs after Confirmation issuance but before commitment, #329 may still use the Confirmation provided:

- the presented proof is authentic/verifiable;
- it matches the exact bound Attempt + Bundle/purchase meaning + Candidate + Assortment Purchase Constituent/context;
- commitment occurs strictly before `expires_at`.

The ordering of ordinary source change versus commit does not itself revoke the Confirmation.

For a Set, #329 must perform this validation for every constituent Confirmation on which the commitment depends.

## Proof verifiability

Source changes do not revoke Confirmation, but #329 must still be able to establish the proof's own identity/authenticity, exact Assortment Purchase Constituent/Attempt/Bundle binding and validity window.

An expired, unverifiable, mismatched or out-of-scope Confirmation is unusable. This is not ordinary-source revocation.

## ADR-0021 placement

Confirmation is attempt-bound proof and belongs to #329 `Order Commitment Proof Set`, not to #330 Bundle/hash.

Renewal/reissue changes Proof Set state but does not mutate #330 when the exact Bundle/purchase meaning remains unchanged.

For a Set, the Proof Set may contain multiple Assortment Confirmation instances, each for one required Assortment Purchase Constituent. Accepted Order preserves the exact #330 Bundle plus safe references/meaning for the exact constituent proof instances accepted.

## Failure semantics

No usable Assortment commitment proof exists for an Assortment Purchase Constituent when:

- Confirmation is expired;
- Confirmation cannot be owner-verifiably authenticated/validated;
- presented Attempt/Bundle/Candidate/constituent/context does not match its exact binding;
- source decision at issuance lacked required set-completeness/currentness proof;
- source decision failed Boundary admission;
- requested Candidate was outside validated maximal ALLOW set;
- renewal is requested but the new Current evaluation is INELIGIBLE/INDETERMINATE;
- renewal requires a different #330 Bundle.

For Set commitment, no positive bounded Assortment proof exists while any required constituent lacks authoritative Current proof or a usable Confirmation. A valid proof for another constituent does not fill that gap.

#329 obtains a new Current proof/new Confirmation or fails according to its commitment contract.

## Accepted history

Later Boundary/Binding/Membership/Catalog/component/composition changes, expiry or later Confirmation renewal never rewrite a Confirmation already used by a committed Order.

Historical evidence preserves:

- exact issuance basis;
- exact Assortment Purchase Constituent;
- exact Candidate/Attempt/Bundle binding;
- issuance/expiry;
- exact proof instances accepted by #329.

## Acceptance

- Confirmation is issued only from one Assortment Purchase Constituent with `PURCHASE=ELIGIBLE` proven over complete material Boundary/Membership/Candidate-producing/Catalog inputs plus final fact+set revalidation.
- One exact caller-selected Candidate + one exact Assortment Purchase Constituent remains the coverage unit.
- One Confirmation never implicitly covers the whole Set or a sibling component.
- Set commitment using bounded proof requires complete per-constituent coverage or authoritative Current proof for uncovered constituents.
- Confirmation is a bounded owner guarantee for exact constituent+Attempt+Bundle/purchase meaning.
- Ordinary Assortment source changes after issuance do not revoke an unexpired Confirmation.
- New prospective decisions immediately use changed Current source state.
- Binding mismatch is outside-scope use, not revocation.
- Validity is `[issued_at, expires_at)` with max 30 seconds.
- Expiry is never extended in place.
- Renewal creates a new Confirmation only from a new Current positive evaluation of the same Assortment Purchase Constituent that passes the complete fact-currentness and set-completeness contract for the same unchanged Attempt+Bundle meaning and covered Candidate.
- Constituent proofs renew independently.
- Bundle-changing evidence uses #331 replacement path, not proof renewal.
- Events do not revoke Confirmation.
- Other mandatory #329 gates remain independent.
- Accepted history preserves the exact constituent proof instances used.