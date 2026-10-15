Parent: #626
Umbrella: #620

# Assortment Evidence: Trusted Operation Time and Consistent Currentness

## Trusted operation time

Every authoritative Assortment evaluation has one explicit trusted operation time `t`, used for business-time applicability such as Binding Create/End and Closed Assortment Boundary Create/End lifecycle facts.

**Shared `t` is not by itself a distributed snapshot proof.**

## Two independent proof classes

Authoritative evaluation requires both where material:

### Fact Currentness Evidence

Owner-verifiable proof that one exact material fact used by the evaluation remains Current through final publication.

### `Owner-Verifiable Set Completeness Evidence`

Owner-verifiable proof that an observed set is the complete Current result for one exact decision-relevant predicate/scope.

A set proof is required whenever another unseen or removed member could change applicability, maximality, specificity, conflict, admission, Candidate set or final outcome.

Individual resource fences never imply set completeness.

## Material Boundary evidence

For one Closed Assortment Boundary, material fact evidence includes exact immutable aggregate:

- Boundary identity;
- subject;
- Purpose;
- Commercial Scope;
- complete Admission Set;
- relevant lifecycle facts.

The Admission Set is one complete aggregate meaning, not independently-current whitelist rows.

Separately, Boundary applicability requires Owner-Verifiable Set Completeness Evidence over the material applicable-Boundary predicate before claiming:

- no Boundary applies;
- Boundary B is unique maximal;
- these are all maximal conflicting Boundaries.

## Other material sets

The same rule applies according to decision materiality to:

- Current Commerce Customer Group Memberships;
- ordinary Binding / Candidate-producing applicability facts;
- Catalog classification / ancestry used by material CATEGORY matching or Boundary coverage;
- any other owner set where missing/present member can change the exact decision.

## Predicate scope

Canonical contract does not require a global owner snapshot.

Completeness evidence may cover:

- the exact decision predicate; or
- a broader owner scope whose contract guarantees that every change capable of altering the exact predicate invalidates the proof.

An unrelated owner change outside a safely scoped predicate need not invalidate the decision. A broader owner collection revision is still valid if the owner chooses that contract.

## Transport is not business completeness

The following alone are insufficient:

- final page / `has_more=false`;
- successful query execution;
- known row count;
- empty response;
- cache miss;
- all returned rows individually Current;
- event silence.

They may describe transport/query behavior but do not prove that no additional Current material fact exists.

## Final revalidation

Before returning authoritative `ELIGIBLE` or `INELIGIBLE`:

1. resolve all material facts and material set-valued inputs;
2. obtain Fact Currentness Evidence for material exact facts;
3. obtain Owner-Verifiable Set Completeness Evidence for material set claims;
4. perform Boundary admission/no-Boundary/conflict determination;
5. perform ordinary Candidate resolution where applicable;
6. final-revalidate every material fact proof **and** every material set-completeness proof;
7. changed proof → discard the whole attempt and bounded retry;
8. unstable/unverifiable required proof after bounded retries → `INDETERMINATE` / typed currentness failure.

Retry must re-run the affected business resolution from new Current state. It must not union old/new members or retain a winner/maximal set from the discarded attempt.

## Positive and negative claims

Completeness is required for both directions:

- zero returned Boundaries does not prove no-Boundary;
- one returned Boundary does not prove unique maximal;
- returned ALLOW Candidates do not prove ELIGIBLE if unseen Candidate could change resolution;
- zero returned Candidates does not prove Missing Configuration;
- one known Membership does not prove the complete Membership set.

## Set mutations

A relevant insert, End/removal or material matching change must make the previous set-completeness proof unusable for authoritative publication, even if all previously returned resources themselves remain unchanged.

## Boundary conflict

Distinct equally-maximal or incomparable Current Boundaries are `Closed Assortment Boundary Configuration Conflict` only when the relevant maximal set is itself proven complete. Observing two conflicting Boundaries without complete-set proof still yields uncertainty; an unseen narrower Boundary could change the result.

## Evidence

Decision Evidence records trusted operation time plus identities/meaning of the successful Fact Currentness and Owner-Verifiable Set Completeness proofs needed for that exact validated attempt. It need not expose the owner's internal database/token implementation.

## Commitment

Assortment Commitment Confirmation may be issued only from `PURCHASE=ELIGIBLE` that passed complete material fact + set proof and final revalidation. Boundary/Membership/Candidate-producing/Catalog set completeness participates according to exact decision materiality.

Boundary and Set Completeness Evidence remain material source Decision Evidence, not the one covered Assortment Candidate.

## Acceptance

Trusted `t` never substitutes owner proof; Fact Currentness and Set Completeness are distinct; every material set-valued input needs owner-verifiable completeness; proof can be exact-predicate scoped or safely broader; pagination/query success is not completeness; inserts/removals can invalidate a set without changing returned rows; both positive and negative conclusions require completeness; final publication revalidates facts and sets; changed proof retries the whole affected decision; persistent inability to prove completeness is INDETERMINATE.