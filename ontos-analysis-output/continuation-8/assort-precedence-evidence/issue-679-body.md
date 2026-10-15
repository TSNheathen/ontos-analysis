Parent: #624
Umbrella: #620

# Deterministic Assortment Resolution — No Technical Tie-Break

## Canonical invariant

Stejný **complete semantic Current business state** musí vždy vést ke stejnému `Assortment Decision Outcome` bez ohledu na technické pořadí načtení, persistence nebo message delivery.

Resolver pracuje nad complete material state proven by the canonical fact-currentness and set-completeness contract, ne pouze nad rows, které se technicky podařilo načíst.

## Forbidden tie-breaks

Pokud canonical specificity model neumí určit winnera, nesmí rozhodovat:

- database row order;
- numeric/lexical Rule Revision, Binding nebo Boundary ID;
- `created_at` / `updated_at`;
- import/event arrival order;
- cache order;
- last-write-wins;
- first match returned by query;
- group list order;
- pagination order;
- „přísnější“ effect bez explicitního business contractu.

## Completeness before determinism

Determinism requires not only stable ordering rules, but complete material input sets.

An observed Candidate/Boundary set is not the semantic Current state unless relevant `Owner-Verifiable Set Completeness Evidence` is valid.

Examples:

- one returned Boundary cannot become winner merely because no second row was returned;
- two observed conflicting Boundaries are not necessarily the complete conflict set;
- returned all-ALLOW Candidates do not prove ELIGIBLE if an unseen Candidate can change maximality/conflict;
- zero Candidates do not prove Missing Configuration without complete Candidate-producing state.

## Required ordinary behavior

1. Canonical order is Catalog specificity → Binding Commercial Scope specificity → Binding subject specificity.
2. Higher-axis incomparability stops precedence; lower axis cannot break it.
3. Opposing maximal Candidates over complete relevant state = `Assortment Configuration Conflict` → `INDETERMINATE`.
4. Broken/unverifiable explicit state = uncertainty/configuration failure, not technical fallback.

## Required Boundary behavior

For Closed Boundaries:

- unique maximality/no-Boundary/conflict is asserted only from complete relevant Boundary state;
- narrower Boundary replaces broader admission meaning;
- equal/incomparable complete maximal set is Boundary Configuration Conflict;
- no union/intersection/ID/time/order winner.

## Currentness and retry

Authoritative result final-revalidates material Fact Currentness + Set Completeness Evidence according to #626/#694.

Changed material proof → discard whole attempt + bounded retry. Retry must recompute winner/maximal/conflict from new Current state; previous technical/semantic winner cannot be retained across attempts.

Persistent inability to establish complete stable state → `INDETERMINATE`.

## Events/concurrency

Concurrent writes use authoritative write-basis/conflict semantics, not LWW. Out-of-order events do not create owner truth, set completeness or resurrect old projection state.

## Explainability

Decision Evidence explains complete material input proof plus Catalog rank, Commercial Scope partial order, subject rank or exact incomparability/conflict without reference to technical order.

## Acceptance

Randomized row/event/import/pagination order never changes business outcome; same complete semantic state has same result; incomplete observed state never manufactures winner/no-match/conflict; higher-axis incomparability remains; changed set proof retries full affected resolution; every winner/conflict is explainable only by canonical business facts + complete-state evidence.