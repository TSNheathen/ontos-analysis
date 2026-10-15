Parent: #627
Umbrella: #620

# Assortment Batch / Filter Contract for Listing

## Canonical listing contract

Listing/Search may use a batch/filter Assortment projection for many Products only in one exact bounded request context:

- `Guest Purchase Context`; or
- identified Purchasing Subject + exact Commercial Scope/audience context.

Guest is not a Purchasing Subject.

Product inclusion is a disclosure act. Listing/Search may include a Product only under the Assortment-owned `Assortment Discovery Disclosure Contract` for that exact request context. The projection remains derived and is not authoritative Assortment eligibility.

## Assortment Discovery Disclosure Contract

The contract is one-way and conservative:

```text
contract establishes disclosure-safe inclusion
  -> Product may be listed

contract cannot establish inclusion
  -> omit Product
```

The contract owns the business meaning of derived disclosure safety. Listing/Search must not invent or broaden it locally from cache/index/transport state.

A stale, uncertain, unverifiable or wrong-scope projection entry is omitted rather than optimistically exposed. Omission is not authoritative `VISIBILITY=INELIGIBLE`, does not create DENY, Missing Configuration or Assortment Decision Evidence.

Known invalidation ends use of the old positive entry until the Disclosure Contract is established again for replacement projection state.

TTL, cache age, projection timestamp, index revision/hash, completed pagination, complete shard/build status, processed event offset or event silence do not by themselves establish continued disclosure safety.

## Projection basis and scope

Projection may derive from canonical Rule Revision / Applicability Binding / Closed Boundary / Catalog / context facts according to projection strategy, but remains a rebuildable read model.

Projection partitioning must respect all dimensions material to the Disclosure Contract, including as applicable Guest/subject, Selling Legal Entity, Channel, Market, Storefront, audience dimensions and Catalog classification basis.

Cross-subject/cross-scope reuse requires `Assortment Discovery Disclosure Equivalence` established by the Assortment contract. Consumer-inferred equivalence from matching Product IDs, Tenant, cache keys or broader shared state is insufficient.

A broader SHARED/Guest projection is therefore not a fallback for an uncertain narrower SUBJECT/GROUP/Boundary-sensitive slice unless Disclosure Equivalence for the exact request is established.

## Partial Assortment Discovery Result

When uncertainty is localized, Listing/Search may internally retain the remaining Products whose inclusion is covered as a `Partial Assortment Discovery Result`.

Example:

```text
A covered
B covered
C inclusion not established
D covered

=> internal result contains A, B, D and is Partial
```

A Partial Assortment Discovery Result means the discovery flow knows it omitted one or more Products/slices within the requested discovery scope because safe disclosure could not be established.

It is an internal Assortment-owned discovery/result-set state. It does not claim canonical visibility completeness and is not automatically part of the public Listing/Search response.

The converse is also forbidden: a result that is not internally Partial still does not become a complete canonical set of visible Products merely because projection processing succeeded.

If inclusion cannot be established for any Product in the requested discovery scope, an empty internal Partial Assortment Discovery Result is valid without implying that every Product is `VISIBILITY=INELIGIBLE`.

Temporary false-negative omission is permitted. Uncertainty-driven false-positive disclosure is not.

## Public representation of Partial state

Whether the public Storefront/Search surface exposes Partial or generic incomplete/degraded metadata is governed by that consumer surface's information-disclosure contract.

Unless that public contract explicitly permits the metadata, the external response returns only safely includable Products and does not expose:

- a Partial indicator;
- omitted Product count;
- omitted Product identities;
- Assortment omission reasons or policy paths.

The public information-disclosure contract may restrict metadata exposure but may not broaden Product inclusion beyond the Assortment Discovery Disclosure Contract.

Absence of a public Partial/degradation indicator never means the returned set is canonically complete.

## Authoritative completeness boundary

Projection completeness is not `Owner-Verifiable Set Completeness Evidence` merely because:

- every requested Product received a projection response;
- pagination ended;
- index/shard/build reports complete;
- cache has revision/hash;
- every projected row is individually fresh;
- a known event offset was processed.

Authoritative VISIBILITY/PURCHASE uses owner-verifiable Fact Currentness + Set Completeness according to #626/#694 for all material decision inputs.

Projection may carry markers required by the Discovery Disclosure Contract for invalidation/rebuild, but neither Listing/Search nor those markers become authoritative decision/set-completeness proof.

## Authoritative boundary

Product detail/protected direct access uses authoritative Current Product-level VISIBILITY with complete material Boundary/Membership/Candidate/Catalog proof according to relevance.

Checkout/PURCHASE uses its own authoritative exact-selection evaluation.

A previous Listing/Search hit creates no entitlement to protected detail or PURCHASE. A Product may be safely disclosed by projection at one moment and later fail authoritative Current VISIBILITY after a source change.

Projection must not leak protected SUBJECT/GROUP/Boundary applicability or governed business reasons.

## Events/currentness

Event receipt may invalidate an affected projection entry/slice under the Discovery Disclosure Contract, but does not determine the replacement Assortment outcome.

Event silence is neither Currentness/completeness proof nor an independent disclosure guarantee.

## Acceptance

- Listing/Search inclusion is governed by the Assortment-owned Discovery Disclosure Contract for one exact context.
- projection hit is not authoritative ELIGIBLE; omission is not authoritative INELIGIBLE.
- stale/uncertain/unverifiable/wrong-scope inclusion is omitted without fabricated business outcome.
- localized uncertainty may internally produce a `Partial Assortment Discovery Result` containing only covered Products.
- internal Partial means known omission but is not automatically public response metadata.
- public Partial/degradation metadata appears only when the public consumer surface explicitly permits it; otherwise no Partial indicator, omitted count, omitted identity or Assortment reason is exposed.
- absence of a public or internal Partial indicator never implies canonical completeness.
- broader/shared fallback requires Assortment Discovery Disclosure Equivalence.
- projection/cache/index/event/transport metadata never become Owner-Verifiable Set Completeness Evidence.
- authoritative detail and PURCHASE use their authoritative owner-verifiable contracts.