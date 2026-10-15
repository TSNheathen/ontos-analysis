Parent: #624
Umbrella: #620

# Assortment Binding Audience Specificity

## Canonical ordinary model

All ordinary resolver candidates use one `Assortment Applicability Binding` resource + exact immutable Rule Revision.

Binding kinds remain exactly:

- `SHARED`;
- `COMMERCE_CUSTOMER_GROUP`;
- `SUBJECT`.

## Ordinary subject rank

After Catalog specificity and Binding Commercial Scope specificity:

```text
SHARED < COMMERCE_CUSTOMER_GROUP < SUBJECT
```

Broad SUBJECT Binding does not beat narrower Catalog candidate and does not break higher-axis incomparability.

## Closed Assortment Boundary is not audience rank

`Closed Assortment Boundary` for exact identified subject is a separate managed pre-resolution admission resource, not SUBJECT rank or ordinary Candidate.

One Boundary has exact subject, Purpose, Commercial Scope, complete Admission Set and own lifecycle.

Boundary applicability uses Commercial Scope partial order before admission:

- no Boundary → ordinary candidates;
- unique maximal Boundary → use its whole Admission Set;
- strictly narrower Boundary replaces broader admission meaning;
- equal/incomparable maximal Boundaries → `Closed Assortment Boundary Configuration Conflict` → `INDETERMINATE`;
- no union/intersection or technical winner.

After successful admission, ordinary `SHARED < COMMERCE_CUSTOMER_GROUP < SUBJECT` rank remains unchanged.

Therefore `SUBJECT ALL=DENY` is not closed whitelist and the Closed Assortment Boundary model does not introduce `SUBJECT > Catalog`.

## Lifecycle separation

Each ordinary Binding pins exact immutable Rule Revision and uses Binding Create/End/Replace lifecycle.

Closed Boundary has its own explicit Create/End/atomic Replace lifecycle and own `boundary.create` / `boundary.end` authority. Boundary lifecycle is not inferred from ordinary Binding lifecycle or existence of SUBJECT ALLOW rules.

Rule Revision creation/retirement never changes Boundary automatically; Boundary changes never retarget ordinary Bindings.

## Broken state

Dangling/incompatible/unverifiable Binding or pinned Revision is broken explicit ordinary configuration, not absence.

Broken/unverifiable Boundary aggregate/applicable-set state is likewise uncertainty; valid Boundary exclusion remains known INELIGIBLE.

## Acceptance

Ordinary audience kinds/rank remain exactly SHARED/GROUP/SUBJECT; Closed Boundary is separate immutable managed resource; unique-maximal scope semantics apply before ordinary audience rank; no union/intersection or audience-first precedence; Binding and Boundary lifecycle/authority remain separate.