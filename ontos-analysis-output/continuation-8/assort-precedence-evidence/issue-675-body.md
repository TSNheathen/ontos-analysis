Parent: #624
Umbrella: #620

# Multiple Commerce Customer Groups in Assortment

## Canonical input

One Commerce Customer Profile may have several concurrent Current `Commerce Customer Group Memberships`. Assortment consumes the **complete material Membership set** and matches first-class `Assortment Applicability Bindings(kind=COMMERCE_CUSTOMER_GROUP)`.

Commerce Customer Group capability provides membership facts only; it owns no Assortment priority/effect.

## Completeness requirement

Whenever another unseen or removed Membership could change applicable Group Bindings, maximal Candidate set, conflict or final outcome, Group resolution requires `Owner-Verifiable Set Completeness Evidence` for the relevant Membership predicate.

Returned Current Memberships are not automatically a complete set. Zero returned memberships are likewise not authoritative absence without completeness proof.

Completeness may be exact-predicate scoped or safely broader according to the Membership owner's contract.

## Resolution rules

1. Matching `COMMERCE_CUSTOMER_GROUP` Binding references one exact immutable Rule Revision and one exact Commerce Customer Group.
2. Group name, ID, Membership order, created time, UI order or event order create no priority.
3. `COMMERCE_CUSTOMER_GROUP` candidates use subject rank between `SHARED` and `SUBJECT`, but only after Catalog and Commercial Scope axes tie without incomparability.
4. Two equally maximal Group candidates with same effect may support the same outcome.
5. Opposing equally maximal effects produce `Assortment Configuration Conflict` → `INDETERMINATE`.
6. Launch has no universal deny-overrides among groups.
7. `SUBJECT` Binding can outrank Group only after earlier axes have tied/comparably resolved.
8. Same-effect or opposing maximal Candidate claims are authoritative only after material Membership and Candidate-producing sets are proven complete.

## Positive-result safety

Observed Memberships that happen to produce only ALLOW do not prove ELIGIBLE if an unseen Membership could introduce another relevant Candidate.

Assortment must not treat a partial Group Membership set as the whole subject context simply because all observed Membership facts are individually Current.

## Currentness

Material individual Membership facts require Fact Currentness Evidence. The material Membership set requires Owner-Verifiable Set Completeness Evidence.

Both are final-revalidated before authoritative outcome.

- changed fact or set proof → discard attempt + bounded retry;
- persistent inability to establish complete Membership state → `INDETERMINATE`.

Owner outage is not an empty Membership set.

## History

Historical Decision Evidence preserves the exact material Membership facts and the completeness evidence supporting the validated attempt. Later Membership changes do not rewrite Accepted history.

## Acceptance

All material Current memberships are evaluated without hidden group priority; Membership completeness is owner-verifiable and required for positive as well as negative group conclusions; one/zero returned Memberships never prove the whole set by themselves; opposing maximal Group effects conflict; changed completeness retries; unverifiable completeness is INDETERMINATE.